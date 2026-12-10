"""Model-call provenance for the diagnostic-retrodiction runs (DRAFT, frozen with run_all.py).

Every model call (curation session, arm, knowledge probe, A4, adjudication) appends one JSON record to
runs/<split>/provenance.jsonl, with:
  provider, path (claude CLI or Message Batches API), stage, custom_id, attempt, output_path;
  model_requested and model_returned (the model the API or CLI reports having run);
  claude_cli_version (`claude --version`), settings (flags, effort, max_tokens, schema name and hash);
  input_sha256 (system prompt + user prompt), prompt_sha256, system_sha256;
  tokens (as the API or CLI reports them), request_id (and its kind), started_utc, ended_utc, status;
  git_sha (HEAD of this checkout) and run_config_sha256 (RUN_CONFIG.yaml bytes).
No environment variable, header or key is ever logged: records are built from explicit fields only, and
scrub() replaces any value of a secret-looking environment variable (and any Anthropic key pattern)
before a record is written. It also replaces every e-mail address with <redacted> and every home-directory
path (this user's home, and any /home/<name> or /Users/<name>) with <home>, since CLI error text and
reported paths can carry them.

At the end of each stage run_all.py writes runs/<split>/MODELS_USED.md from the log (models_used_md);
analysis.py and the A4 gate report include it. missing_records() lists every model output under
runs/<split>/ that has no provenance record; tests/test_provenance.py fails on any.
"""
from __future__ import annotations

import datetime as dt
import functools
import hashlib
import json
import os
import re
import subprocess
import threading
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
_LOCK = threading.Lock()
#: One id per run_all.py invocation (set by run_all.main), written into every record so runs are distinguishable.
RUN_ID: str | None = None
_SECRET_NAME = re.compile(r"KEY|TOKEN|SECRET|PASSWORD|CREDENTIAL", re.I)
_KEY_PATTERN = re.compile(r"sk-ant-[A-Za-z0-9_\-]+")
_AUTH_PATTERN = re.compile(r"(?i)\b(?:authorization\s*:?\s*)?(?:bearer|basic)\s+\S+"
                           r"|\b(?:authorization|x-api-key|api[_-]?key|access[_-]?token)\s*[:=]\s*\S+")
_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
_HOME_ANY = re.compile(r"/(?:home|Users)/[^/\s\"'<>]+")
# Non-model outputs under runs/<split>/arms: graph-only A1 rankings and the modified entries fed to arms.
NON_MODEL_OUTPUTS = re.compile(r"(^|/)A1\.json$|_entry\.yaml$|(^|/)entry\.yaml$")


def utc() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def sha256(text: str | bytes) -> str:
    return hashlib.sha256(text.encode("utf-8") if isinstance(text, str) else text).hexdigest()


def input_hashes(system: str, prompt: str) -> dict:
    return {"input_sha256": sha256(system + "\n\x00\n" + prompt), "prompt_sha256": sha256(prompt),
            "system_sha256": sha256(system)}


@functools.lru_cache(maxsize=1)
def git_sha() -> str:
    r = subprocess.run(["git", "-C", str(HERE), "rev-parse", "HEAD"], capture_output=True, text=True)
    return r.stdout.strip() or "unknown"


def run_config_sha256() -> str:
    return sha256((HERE / "RUN_CONFIG.yaml").read_bytes())


@functools.lru_cache(maxsize=1)
def claude_cli_version() -> str:
    try:
        r = subprocess.run(["claude", "--version"], capture_output=True, text=True, timeout=30)
        return r.stdout.strip() or "unknown"
    except (OSError, subprocess.TimeoutExpired):
        return "unavailable"


def scrub(obj):
    """Replace secret-looking environment values, Anthropic keys, auth headers, e-mail addresses (<redacted>)
    and home-directory paths (<home>) wherever they appear, in values and in keys."""
    secrets = [v for k, v in os.environ.items() if _SECRET_NAME.search(k) and v and len(v) >= 8]
    home = str(Path.home())

    def s(x):
        if isinstance(x, str):
            for v in secrets:
                x = x.replace(v, "[REDACTED]")
            x = _AUTH_PATTERN.sub("[REDACTED]", _KEY_PATTERN.sub("[REDACTED]", x))
            x = _EMAIL.sub("<redacted>", x)
            if home not in ("/", ""):
                x = x.replace(home, "<home>")
            return _HOME_ANY.sub("<home>", x)
        if isinstance(x, dict):
            return {s(k): s(v) for k, v in x.items()}
        if isinstance(x, list):
            return [s(v) for v in x]
        return x
    return s(obj)


def record(split: str, **fields) -> dict:
    """Append one call record to runs/<split>/provenance.jsonl (thread-safe)."""
    rec = {"provider": "anthropic", "git_sha": git_sha(), "run_config_sha256": run_config_sha256(),
           **({"run_id": RUN_ID} if RUN_ID else {}), **fields}
    rec = scrub(rec)
    p = RUNS / split / "provenance.jsonl"
    with _LOCK:
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False, sort_keys=True) + "\n")
    return rec


def new_run_id() -> str:
    return "run-" + dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def active(recs: list[dict]) -> list[dict]:
    """Records that count: every record not marked superseded."""
    return [r for r in recs if not r.get("superseded")]


def mark_superseded(split: str, which, reason: str, runs: Path | None = None) -> int:
    """Mark the records for which which(record) is true as superseded, with a reason. Records are never deleted;
    the file is rewritten in place under the lock. Returns how many records were newly marked."""
    runs = runs or RUNS
    p = runs / split / "provenance.jsonl"
    if not p.exists():
        return 0
    with _LOCK:
        recs = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
        n = 0
        for r in recs:
            if not r.get("superseded") and which(r):
                r["superseded"], r["superseded_reason"] = True, reason
                n += 1
        if n:
            tmp = p.with_suffix(".jsonl.tmp")
            tmp.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in recs),
                           encoding="utf-8")
            tmp.replace(p)
    return n


def relocate_outputs(split: str, which, old_prefix: str, new_prefix: str, runs: Path | None = None) -> int:
    """After output files move (a rerun setting attempt folders aside), point the matching records' output_path
    at the new location, keeping the original as original_output_path. Returns how many records changed."""
    runs = runs or RUNS
    p = runs / split / "provenance.jsonl"
    if not p.exists():
        return 0
    with _LOCK:
        recs = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
        n = 0
        for r in recs:
            op = r.get("output_path") or ""
            if which(r) and op.startswith(old_prefix):
                r.setdefault("original_output_path", op)
                r["output_path"] = new_prefix + op[len(old_prefix):]
                n += 1
        if n:
            tmp = p.with_suffix(".jsonl.tmp")
            tmp.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in recs),
                           encoding="utf-8")
            tmp.replace(p)
    return n


def read(split: str, runs: Path | None = None) -> list[dict]:
    runs = runs or RUNS
    p = runs / split / "provenance.jsonl"
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def cli_meta(stdout: str) -> dict:
    """Returned model(s), tokens and session id from `claude -p --output-format json` (or stream-json)."""
    events = []
    for line in stdout.splitlines() or [stdout]:
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    if not events:
        try:
            events = [json.loads(stdout)]
        except json.JSONDecodeError:
            return {"model_returned": None, "tokens": None, "request_id": None, "is_error": True}
    models, usage, sid, err, init, result = [], None, None, False, None, None
    for e in events:
        if not isinstance(e, dict):
            continue
        if e.get("type") == "system" and e.get("model"):
            models.append(e["model"])
        if e.get("type") == "system" and e.get("subtype") == "init" and init is None:
            init = e
        if e.get("type") == "result":
            models += list((e.get("modelUsage") or {}).keys())
            usage = e.get("usage")
            sid = e.get("session_id") or sid
            err = bool(e.get("is_error"))
            result = e
        sid = sid or e.get("session_id")
    fields = effort_fields(events)
    levels = sorted({v for v in fields.values() if isinstance(v, str)})
    return {"model_returned": sorted(set(models)) or None, "tokens": usage, "request_id": sid,
            "request_id_kind": "claude_cli_session_id", "is_error": err,
            "effort_fields": fields or None, "effort_reported": levels[0] if len(levels) == 1 else (levels or None),
            "context_loaded": context_loaded(init), "result_event": result}


def context_loaded(init: dict | None) -> dict | None:
    """What the CLI reports loading, from its stream-json init event: tools, MCP servers, skills, slash commands,
    plugins and agents (names only), and the working directory's name. None without an init event."""
    if not init:
        return None

    def names(v):
        return [x.get("name") if isinstance(x, dict) else x for x in (v or [])]
    return {"init_reported": True, "tools": names(init.get("tools")), "mcp_servers": names(init.get("mcp_servers")),
            "skills": names(init.get("skills")), "slash_commands": names(init.get("slash_commands")),
            "plugins": names(init.get("plugins")), "agents": names(init.get("agents")),
            "cwd_name": Path(init["cwd"]).name if init.get("cwd") else None,
            "claude_code_version": init.get("claude_code_version")}


def effort_fields(events: list) -> dict:
    """Every key containing "effort" in the CLI's init and result events, with its value. claude 2.1.340's init
    event carries only per_turn_effort_active (a boolean), so a level appears here only if a later version reports
    one; effort_reported is that level."""
    out = {}

    def walk(o, path):
        if isinstance(o, dict):
            for k, v in o.items():
                p = f"{path}.{k}" if path else k
                if "effort" in k.lower() and not isinstance(v, (dict, list)):
                    out[p] = v
                walk(v, p)
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f"{path}[{i}]")
    for e in events:
        if isinstance(e, dict) and e.get("type") in ("system", "result"):
            walk(e, f"{e.get('type')}:{e.get('subtype')}")
    return out


def usage_dict(u) -> dict | None:
    if u is None:
        return None
    if hasattr(u, "model_dump"):
        return u.model_dump(exclude_none=True)
    return dict(u)


def model_outputs(split: str, runs: Path | None = None) -> list[str]:
    """Every model output under runs/<split>/, as the output_path a provenance record must carry."""
    runs = runs or RUNS
    base = runs / split
    outs = []
    for f in sorted((base / "arms").rglob("*.json")) if (base / "arms").exists() else []:
        rel = f.relative_to(base).as_posix()
        if not NON_MODEL_OUTPUTS.search(rel):
            outs.append(rel)
    if (base / "curation").exists():
        outs += [f.relative_to(base).as_posix() for f in sorted((base / "curation").rglob("transcript.jsonl"))]
    adj = base / "scoring" / "adjudication.json"
    if adj.exists():
        outs += [f"scoring/adjudication.json#{k}" for k in json.loads(adj.read_text()) if k != "_index"]
    return outs


def missing_records(split: str, runs: Path | None = None) -> list[str]:
    runs = runs or RUNS
    have = {r.get("output_path") for r in read(split, runs)}
    return [o for o in model_outputs(split, runs) if o not in have]


def models_used_md(split: str, runs: Path | None = None) -> str:
    runs = runs or RUNS
    every = read(split, runs)
    recs = active(every)
    old = [r for r in every if r.get("superseded")]
    lines = [f"# Models used ({split})", "",
             f"Written {utc()} from `runs/{split}/provenance.jsonl` ({len(recs)} call records counted"
             + (f"; {len(old)} superseded records excluded, listed below" if old else "") + "). One model "
             "family and one agent (Claude Code) by design (README, Decisions, *Single model family*).", ""]
    if not recs:
        return "\n".join(lines + ["No counted model call has been recorded for this split.", ""] + _superseded_md(old))
    groups = defaultdict(lambda: {"calls": 0, "ok": 0, "in": 0, "out": 0, "first": None, "last": None})
    for r in recs:
        key = (r.get("stage"), r.get("path"), r.get("model_requested"),
               ", ".join(r.get("model_returned") or []) if isinstance(r.get("model_returned"), list)
               else str(r.get("model_returned")), r.get("claude_cli_version"))
        g = groups[key]
        g["calls"] += 1
        g["ok"] += r.get("status") == "ok"
        t = r.get("tokens") or {}
        g["in"] += int(t.get("input_tokens") or 0) + int(t.get("cache_read_input_tokens") or 0) \
            + int(t.get("cache_creation_input_tokens") or 0)
        g["out"] += int(t.get("output_tokens") or 0)
        for ts in (r.get("started_utc"), r.get("ended_utc")):
            if ts:
                g["first"] = min(g["first"] or ts, ts)
                g["last"] = max(g["last"] or ts, ts)
    lines += ["| Stage | Path | Model requested | Model returned | claude CLI | Calls | OK | Input tokens | "
              "Output tokens | First | Last |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for (stage, path, req, ret, cli), g in sorted(groups.items(), key=lambda kv: tuple(map(str, kv[0]))):
        lines.append(f"| {stage} | {path} | {req} | {ret} | {cli} | {g['calls']} | {g['ok']} | {g['in']} | "
                     f"{g['out']} | {g['first']} | {g['last']} |")
    shas = sorted({r.get("git_sha") for r in recs})
    cfgs = sorted({r.get("run_config_sha256") for r in recs})
    returned = sorted({m for r in recs for m in (r.get("model_returned") or [])
                       if isinstance(r.get("model_returned"), list)})
    lines += ["", f"- **Models returned:** {', '.join(returned) or 'none reported'}.",
              f"- **Git SHAs:** {', '.join(shas)}.", f"- **RUN_CONFIG.yaml SHA-256:** {', '.join(cfgs)}.",
              f"- **Outputs without a provenance record:** {len(missing_records(split, runs))}.", ""]
    if len(shas) > 1 or len(cfgs) > 1:
        lines.insert(-1, "- **Warning:** calls span more than one commit or run configuration.")
    return "\n".join(lines + _superseded_md(old))


def _superseded_md(old: list[dict]) -> list[str]:
    """Footnote listing superseded records by stage, run and reason."""
    if not old:
        return []
    lines = ["Superseded records (kept in provenance.jsonl, excluded from every count above):", ""]
    groups = defaultdict(list)
    for r in old:
        groups[(r.get("stage"), r.get("run_id"), r.get("superseded_reason"))].append(r)
    for (stage, rid, why), rs in sorted(groups.items(), key=lambda kv: tuple(map(str, kv[0]))):
        statuses = ", ".join(sorted({str(r.get("status")) for r in rs}))
        lines.append(f"- {stage}, {rid or 'no run_id'}: {len(rs)} records ({statuses}). {why}")
    return lines + [""]


def write_models_used(split: str, runs: Path | None = None) -> Path:
    runs = runs or RUNS
    p = runs / split / "MODELS_USED.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(models_used_md(split, runs), encoding="utf-8")
    return p
