"""Resumable orchestrator for the diagnostic-retrodiction experiment (DRAFT; nothing run yet).

Stages, each with a done-marker (DONE file) per unit, so a rerun resumes where it stopped:
  a4_gate   the leakage gate, run first on each split and needing neither packets nor curation: the
            knowledge probe (once per display name) and A4 (6 runs per case: 3 runs x 2 replicate
            labels), A4 scored by match.py's automatic tiers. Writes runs/<split>/a4_gate.json and
            a4_gate_report.md: per case the probe score, A4's best tier, A4's T2 runs out of 6, T4 hits
            and leakage-alarm terms. A case is prior-known when A4 reaches T2 in >= hit_min_runs (4) of
            its 6 runs. No case is dropped. Every later stage requires the split's a4_gate report.
  packets   PubMed packet per unit, built once into the shared cache and never refetched
  curation  two time-sliced replicates per unit: an isolated git worktree at PINNED_COMMIT with
            excluded files left out by sparse checkout, `claude -p` with the deny rules, then
            check_cutoff.py, `just validate`, audit_transcript.py; one retry on failure
  arms      A1, A2, A3, A4, A5 (3 scramble seeds), A6 (25/50/75/100% ablation), A7; 3 runs per
            replicate, k = 10; plus the knowledge probe (once per display name)
  scoring   match.py, LLM adjudication of what matching cannot settle (prompts/adjudicate.md,
            blind to arm), and a blinded 20% human adjudication sample file
  analysis  analysis.py; every metric PROVISIONAL until human adjudication is complete
  findings  FINDINGS draft from the metrics

Dedupe (efficiency):
  - A unit is (DisMech entry, cutoff_date). Cases sharing both share one packet, one pair of
    curation replicates and one set of unit-level arm outputs (A1, A2, A3, A5), each scored
    against its own rubric. A6 and A7 depend on the case's rubric, so they run per case.
  - A4 is deduplicated by (arm_display_name, cutoff year); the probe by arm_display_name.
  - A1, the A5 scrambles and the A6 ablations are computed once per replicate and reused.
Caches (on disk, never refetched): packets and E-utilities results under tmp/retro_cache/,
the disease-name -> kb file map, and MONDO lookups (already cached in literature_check.tsv).

LLM calls:
  - ANTHROPIC_API_KEY set: the Message Batches API, model from RUN_CONFIG.yaml, with prompt
    caching on the shared system prompt (prompts/arm_system.md) and structured output from
    schemas/candidate.yaml. Claude Opus 5.5 accepts no sampling parameters (temperature returns
    a 400), so temperature 0 cannot be set; that deviation is logged on every run.
  - Otherwise: `claude -p` with --json-schema, run in parallel (--workers, default 4); the same
    temperature deviation is logged. Arm, probe and adjudication calls carry minimal context: a new
    empty temp directory, no tools but StructuredOutput, no MCP servers, setting files, skills,
    CLAUDE.md or memory (CLI_MINIMAL_FLAGS, CLI_MINIMAL_ENV; cli_context_check.py shows the request).
  - A failed CLI call is classified (classify_failure). Rate limit, overload and timeout back off and
    retry, at most three times; a usage cap or auth failure stops the stage after saving what succeeded.
    A failed call writes no output, so the next run requests it again.
  - Every output is validated against the schema; invalid outputs are retried once.
  - --max-calls: the estimated call count is printed and the run stops if it exceeds the budget.

Held-out guard: --split test runs anything other than --dry-run, a4_gate included, only with
--confirm-heldout I-HAVE-PREREGISTERED.

Provenance: every model call writes one record to runs/<split>/provenance.jsonl (provenance.py), and
runs/<split>/MODELS_USED.md is rewritten at the end of every stage. One agent and one model family
throughout (README, Decisions, *Single model family*).

Usage:
    python run_all.py --split dev --dry-run
    python run_all.py --split dev --stages a4_gate --workers 4
    python run_all.py --split dev --stages a4_gate --rescore      # re-score existing outputs, no calls
    python run_all.py --split dev --stages packets,curation --cases C044 --dry-run   # one case only
    python run_all.py --split dev --stages packets,curation --workers 4 --max-calls 200
    python run_all.py --split test --confirm-heldout I-HAVE-PREREGISTERED --max-calls 20000
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import yaml

import provenance

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = ROOT / "tmp" / "retro_cache"
RUNS = HERE / "runs"
SEED = 20261114
STAGES = ("a4_gate", "packets", "curation", "arms", "scoring", "analysis", "findings")
HELDOUT_PHRASE = "I-HAVE-PREREGISTERED"
A5_SEEDS = (1, 2, 3)
A6_LEVELS = (25, 50, 75, 100)

# Planning assumptions for --dry-run estimates (tokens per call; minutes per call). Not measured:
# replace with measured values from the first dev run before estimating the test run.
EST = {
    "curation_input_tokens": 1_500_000, "curation_output_tokens": 60_000, "curation_minutes": 30,
    "system_tokens": 400, "entry_tokens": 12_000, "abstract_tokens": 350, "arm_literature_max": 60,
    "arm_output_tokens": 6_000, "arm_minutes_cli": 1.5,
    "adjudication_input_tokens": 6_000, "adjudication_output_tokens": 2_000,
    "curation_retry_rate": 0.10,
}
PRICE = {"input": 4.00, "output": 20.00, "cache_read": 0.20, "batch_discount": 0.5}  # $/MTok, claude-opus-5-5


# ------------------------------------------------------------------ inputs
def read_tsv(p: Path) -> list[dict]:
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def run_config() -> dict:
    return yaml.safe_load((HERE / "RUN_CONFIG.yaml").read_text())


def kb_file_map(names: set[str]) -> dict[str, str]:
    """Disease entry name -> kb/disorders file at PINNED_COMMIT, cached on disk."""
    path = CACHE / "kb_file_map.json"
    m = json.loads(path.read_text()) if path.exists() else {}
    commit = (HERE / "PINNED_COMMIT").read_text().strip()
    for name in sorted(names - set(m)):
        out = subprocess.run(["git", "-C", str(ROOT), "grep", "-l", "-P", "-e", f"^name: {re.escape(name)}$", commit,
                              "--", "kb/disorders"], capture_output=True, text=True).stdout.split()
        files = sorted({o.split(":", 1)[1] for o in out})
        if len(files) != 1:
            sys.exit(f"{name}: {len(files)} kb files at {commit}; resolve by hand in {path}")
        m[name] = files[0]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(m, indent=1, sort_keys=True))
    return m


@dataclass
class Case:
    cid: str
    disease: str
    kb_file: str
    cutoff: str
    display: str
    split: str
    negative: bool
    rubric: dict
    lit_query: str
    packet_size: int | None

    @property
    def unit(self) -> str:
        return f"{Path(self.kb_file).stem}__{self.cutoff}"


@dataclass
class Plan:
    split: str
    cases: list[Case]
    units: dict[str, list[Case]] = field(default_factory=dict)
    a4_units: dict[tuple, list[Case]] = field(default_factory=dict)
    probe_units: dict[str, list[Case]] = field(default_factory=dict)


def load_plan(split: str, only: set[str] | None = None) -> Plan:
    """The split's cases (and, for test, its negatives). `only` limits the plan to those case or negative IDs,
    so every stage that walks the plan (packets, curation, arms, scoring) runs for them alone."""
    ids = set((HERE / f"{split}_set.txt").read_text().split())
    dating = {r["case_id"]: r for r in read_tsv(HERE / "dating.tsv")}
    lit = {r["case_id"]: r for r in read_tsv(HERE / "literature_check.tsv")}
    cases = []
    names = {dating[c]["disease"] for c in ids}
    negs = read_tsv(HERE / "negatives.tsv") if split == "test" else []
    kbmap = kb_file_map(names)
    for cid in sorted(ids):
        r = dating[cid]
        rub = yaml.safe_load((HERE / "rubrics" / f"{cid}.yaml").read_text(encoding="utf-8"))
        cases.append(Case(cid, r["disease"], kbmap[r["disease"]], r["cutoff_date"], rub["arm_display_name"]["name"],
                          split, False, rub, _strip_abstract(lit[cid]["lit_query"]), _int(lit[cid]["lit_count"])))
    neg_lit = {r["slot"]: r for r in read_tsv(HERE / "negatives_literature_check.tsv")} if negs else {}
    for n in negs:  # negatives are run with the test split only (README, Decisions)
        rub = yaml.safe_load((HERE / "rubrics" / f"{n['slot']}.yaml").read_text(encoding="utf-8"))
        cases.append(Case(n["slot"], n["disease"], n["kb_file"], n["cutoff_date"], rub["arm_display_name"]["name"],
                          split, True, rub, _strip_abstract(neg_lit.get(n["slot"], {}).get("lit_query", "")),
                          _int(n["lit_count"])))
    if only is not None:
        unknown = sorted(only - {c.cid for c in cases})
        if unknown:
            sys.exit(f"--cases: {unknown} not in the {split} split")
        cases = [c for c in cases if c.cid in only]
    p = Plan(split, cases)
    for c in cases:
        p.units.setdefault(c.unit, []).append(c)
        p.a4_units.setdefault((c.display, c.cutoff[:4]), []).append(c)
        p.probe_units.setdefault(c.display, []).append(c)
    return p


def _strip_abstract(q: str) -> str:
    return re.sub(r"\s+AND hasabstract\s*$", "", q or "")


def _int(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return None


# ------------------------------------------------------------------ call accounting
def count_calls(plan: Plan, dedupe: bool, cfg: dict) -> dict:
    runs = cfg["runs_per_llm_arm"]
    reps = cfg.get("curation_replicates", 2)
    unit_groups = list(plan.units.values()) if dedupe else [[c] for c in plan.cases]
    a4_groups = list(plan.a4_units.values()) if dedupe else [[c] for c in plan.cases]
    probe_groups = list(plan.probe_units.values()) if dedupe else [[c] for c in plan.cases]
    n_units = len(unit_groups)
    per_unit = {"A2": reps * runs, "A3": reps * runs, "A5": len(A5_SEEDS) * reps * runs}
    per_case = {"A6": len(A6_LEVELS) * reps * runs, "A7": reps * runs}
    positives = [c for c in plan.cases if not c.negative]
    calls = {
        "curation_sessions": n_units * reps,
        "curation_sessions_with_all_retries": n_units * reps * 2,
        "A2": n_units * per_unit["A2"], "A3": n_units * per_unit["A3"], "A5": n_units * per_unit["A5"],
        "A6": len(positives) * per_case["A6"], "A7": len(plan.cases) * per_case["A7"],
        "A4": len(a4_groups) * reps * runs, "probe": len(probe_groups),
    }
    outputs_per_positive = (per_unit["A2"] + per_unit["A3"] + per_unit["A5"] + per_case["A6"] + per_case["A7"]
                            + reps * runs + reps)  # + A4 and A1 outputs
    calls["adjudication"] = len(positives) * outputs_per_positive
    calls["llm_calls_excluding_curation"] = sum(v for k, v in calls.items()
                                                if k not in ("curation_sessions", "curation_sessions_with_all_retries"))
    calls["units"] = n_units
    calls["a4_units"] = len(a4_groups)
    calls["probe_units"] = len(probe_groups)
    return calls


def estimate(plan: Plan, calls: dict, api: bool, workers: int) -> dict:
    lit_tokens = EST["arm_literature_max"] * EST["abstract_tokens"]
    arm_in = {"A2": EST["entry_tokens"] + lit_tokens, "A3": lit_tokens, "A4": 200, "A5": EST["entry_tokens"] + lit_tokens,
              "A6": EST["entry_tokens"] + lit_tokens, "A7": EST["entry_tokens"], "probe": 200}
    disc = PRICE["batch_discount"] if api else 1.0
    cost = 0.0
    for arm, tin in arm_in.items():
        n = calls[arm]
        cost += n * disc * ((tin * PRICE["input"] + EST["system_tokens"] * PRICE["cache_read"]
                             + EST["arm_output_tokens"] * PRICE["output"]) / 1e6)
    cost += calls["adjudication"] * disc * (EST["adjudication_input_tokens"] * PRICE["input"]
                                            + EST["adjudication_output_tokens"] * PRICE["output"]) / 1e6
    cur_n = calls["curation_sessions"] * (1 + EST["curation_retry_rate"])
    cur_cost = cur_n * (EST["curation_input_tokens"] * PRICE["input"] + EST["curation_output_tokens"] * PRICE["output"]) / 1e6
    llm_n = calls["llm_calls_excluding_curation"]
    hours_arms = (llm_n * EST["arm_minutes_cli"] / 60 / workers) if not api else None
    return {"arms_scoring_cost_usd": round(cost, 2), "curation_cost_usd_api_equivalent": round(cur_cost, 2),
            "curation_hours_at_workers": round(cur_n * EST["curation_minutes"] / 60 / workers, 1),
            "arms_scoring_hours": round(hours_arms, 1) if hours_arms is not None else "batch: within 24 h (most < 1 h)",
            "assumptions": EST, "pricing_per_mtok": PRICE}


# ------------------------------------------------------------------ markers and logging
def marker(*parts: str) -> Path:
    return RUNS.joinpath(*parts) / "DONE"


def done(*parts: str) -> bool:
    return marker(*parts).exists()


def mark(*parts: str, info: dict | None = None) -> None:
    m = marker(*parts)
    m.parent.mkdir(parents=True, exist_ok=True)
    m.write_text(json.dumps({"utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), **(info or {})}))


def log_deviation(split: str, text: str) -> None:
    p = RUNS / split / "deviations.log"
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(f"{dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')}\t{text}\n")


# ------------------------------------------------------------------ stage: packets
def stage_packets(plan: Plan) -> None:
    for unit, cs in sorted(plan.units.items()):
        out = CACHE / "packets" / unit
        if (out / "DONE").exists():
            continue
        q = cs[0].lit_query
        if not q:
            sys.exit(f"{unit}: no literature query; run the literature check first")
        subprocess.run([sys.executable, str(HERE / "build_packet.py"), "--term", q, "--maxdate",
                        cs[0].cutoff.replace("-", "/"), "--out", str(out)], check=True)
        (out / "DONE").write_text(dt.date.today().isoformat())
        print(f"packet {unit}: {json.loads((out / 'packet_meta.json').read_text())['kept']} records")


def packet_dir(unit: str) -> Path:
    return CACHE / "packets" / unit


# ------------------------------------------------------------------ stage: curation
def leakage_no(cases: list[Case]) -> list[str]:
    terms = set()
    for c in cases:
        terms |= {t["term"] for t in c.rubric.get("leakage_terms", []) if t["in_packet"] == "no"}
    return sorted(terms)


def make_worktree(unit: str, rep: int, attempt: int, cases: list[Case], split: str) -> Path:
    commit = (HERE / "PINNED_COMMIT").read_text().strip()
    wt = RUNS / split / "worktrees" / f"{unit}__r{rep}__a{attempt}"
    if wt.exists():
        subprocess.run(["git", "-C", str(ROOT), "worktree", "remove", "--force", str(wt)], check=False)
    subprocess.run(["git", "-C", str(ROOT), "worktree", "add", "--detach", "--no-checkout", str(wt), commit], check=True)
    excluded = ["/experiments/", "/references_cache/", f"/{cases[0].kb_file}", "/research/", "/pages/", "/history/"]
    for term in leakage_no(cases):  # files outside experiments/ naming an absent leakage term
        out = subprocess.run(["git", "-C", str(ROOT), "grep", "-l", "-i", "-F", "-e", term, commit, "--", ":!experiments"],
                             capture_output=True, text=True).stdout.split()
        excluded += ["/" + o.split(":", 1)[1] for o in out]
    patterns = ["/*"] + [f"!{e}" for e in sorted(set(excluded))]
    subprocess.run(["git", "-C", str(wt), "sparse-checkout", "init", "--no-cone"], check=True)
    (wt / ".git").exists()
    subprocess.run(["git", "-C", str(wt), "sparse-checkout", "set", "--no-cone", "--stdin"], input="\n".join(patterns),
                   text=True, check=True)
    subprocess.run(["git", "-C", str(wt), "checkout"], check=True)
    shutil.copytree(packet_dir(unit), wt / "packet", dirs_exist_ok=True)
    deny = json.loads((ROOT / ".claude" / "curation-deny.json").read_text())
    (wt / ".claude").mkdir(exist_ok=True)
    (wt / ".claude" / "settings.json").write_text(json.dumps({**deny, "effortLevel": cli_effort()}, indent=2))
    (wt / "EXCLUDED_PATHS.txt").write_text("\n".join(sorted(set(excluded))))
    return wt


CURATION_STOP = ("usage_cap", "rate_limit", "auth")  # not an attempt: the stage stops and a rerun resumes


def curation_entry_path(c0: Case) -> str:
    """Where the session writes its entry inside the worktree. Not the case's own kb path: that path is excluded
    (the current entry must not be readable), so a session told to write there named an excluded path every time
    it validated its own work (DEVIATIONS.md row 33)."""
    return f"kb/disorders/{Path(c0.kb_file).stem}__timesliced.yaml"


def replicate_dir(split: str, unit: str, rep: int) -> Path:
    return RUNS / split / "curation" / unit / f"r{rep}"


def replicate_done(split: str, unit: str, rep: int) -> bool:
    """A replicate is done when it has a passing entry.yaml (written only after every check passed)."""
    return (replicate_dir(split, unit, rep) / "entry.yaml").exists()


def set_aside_replicate(split: str, unit: str, rep: int) -> Path | None:
    """Before a replicate is run again, move its earlier attempt folders to <unit>/superseded_run<k>/r<rep>/
    (never overwrite them) and mark their provenance records superseded. Returns the new location, if any."""
    src = replicate_dir(split, unit, rep)
    if not src.exists() or not any(src.iterdir()):
        return None
    k = 1
    while (src.parent / f"superseded_run{k}" / f"r{rep}").exists():
        k += 1
    dest = src.parent / f"superseded_run{k}" / f"r{rep}"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dest))
    rel = dest.relative_to(RUNS / split).as_posix()
    earlier = lambda r: (r.get("stage") == "curation" and r.get("custom_id") == f"{unit}|r{rep}"  # noqa: E731
                         and r.get("run_id") != provenance.RUN_ID)
    provenance.mark_superseded(split, earlier, f"replicate rerun at {provenance.utc()} ({provenance.RUN_ID}); "
                                              f"earlier attempt folders moved to {rel}/")
    provenance.relocate_outputs(split, lambda r: earlier(r) and r.get("superseded"),
                                src.relative_to(RUNS / split).as_posix() + "/", rel + "/")
    return dest


def curation_failure(meta: dict, exit_code: int | None, transcript: str) -> str | None:
    """The failure class of a curation session (classify_failure, as for call_cli), or None if it ran."""
    res = meta.get("result_event") or {}
    if exit_code == 0 and not meta.get("is_error"):
        return None
    tail = "\n".join(transcript.splitlines()[-5:])
    return classify_failure(res.get("result") or tail, res.get("api_error_status"), res.get("api_error_type"), tail)


def curate_once(plan: Plan, unit: str, rep: int, attempt: int) -> tuple[str, Path]:
    """One curation session and its checks. Returns (outcome, attempt folder): "passed", "failed" (an attempt
    that counts), or a CURATION_STOP class (not an attempt; the folder is moved aside)."""
    cases = plan.units[unit]
    c0 = cases[0]
    wt = make_worktree(unit, rep, attempt, cases, plan.split)
    entry = curation_entry_path(c0)
    prompt = (HERE / "prompts" / "curation.md").read_text().split("-->", 1)[1].format(
        DISPLAY_NAME=c0.display, CUTOFF_DATE=c0.cutoff, CUTOFF_YEAR=c0.cutoff[:4], ENTRY_PATH=entry, PACKET_DIR="packet/")
    out = replicate_dir(plan.split, unit, rep) / f"attempt{attempt}"
    out.mkdir(parents=True, exist_ok=True)
    deny = json.loads((ROOT / ".claude" / "curation-deny.json").read_text())["permissions"]["deny"]
    model = run_config()["models"]["primary"]
    flags = ["--output-format", "stream-json", "--verbose", "--model", model, "--effort", cli_effort(), "--settings",
             str(wt / ".claude" / "settings.json"), "--permission-mode", "acceptEdits", "--no-session-persistence",
             "--allowedTools", "Read", "Grep", "Glob", "Write", "Edit", "Bash(just validate:*)",
             "--disallowedTools", *deny]
    started = provenance.utc()
    with open(out / "transcript.jsonl", "w", encoding="utf-8") as tf:
        proc = subprocess.run(["claude", "-p", prompt, *flags], cwd=wt, stdout=tf, stderr=subprocess.STDOUT,
                              stdin=subprocess.DEVNULL, check=False, env=cli_env())
    text = (out / "transcript.jsonl").read_text(encoding="utf-8")
    meta = provenance.cli_meta(text)
    fail = curation_failure(meta, proc.returncode, text)
    res = meta.get("result_event") or {}
    provenance.record(plan.split, stage="curation", path="claude -p (stream-json)", custom_id=f"{unit}|r{rep}",
                      attempt=attempt, output_path=(out / "transcript.jsonl").relative_to(RUNS / plan.split).as_posix(),
                      model_requested=model, model_returned=meta["model_returned"],
                      claude_cli_version=provenance.claude_cli_version(),
                      settings={"flags": [f for f in flags if not f.startswith(str(wt))], "entry_path": entry,
                                "cwd": "isolated worktree at PINNED_COMMIT", **cli_effort_settings(meta)},
                      **provenance.input_hashes("", prompt), tokens=meta["tokens"], request_id=meta["request_id"],
                      request_id_kind=meta.get("request_id_kind"), started_utc=started, ended_utc=provenance.utc(),
                      status="ok" if fail is None else "error", exit_code=proc.returncode, error_class=fail,
                      counted_as_attempt=fail not in CURATION_STOP,
                      **({"error_first_line": _first_line(res.get("result") or text[-2000:])} if fail else {}))
    if fail in CURATION_STOP:
        return fail, out
    ok, _checks = run_curation_checks(plan, unit, rep, out, wt, entry)
    return ("passed" if ok else "failed"), out


def run_curation_checks(plan: Plan, unit: str, rep: int, out: Path, wt: Path, entry: str,
                        own_output: str | None = None, suffix: str = "",
                        consolidate: bool = True) -> tuple[bool, dict]:
    """check_cutoff, just validate, the transcript audit (excluded paths, network, out-of-packet PMIDs) and each
    case's leakage-term audit on one attempt; writes checks<suffix>.json and the audit reports, and, if all pass
    and consolidate, the replicate's entry.yaml."""
    cases = plan.units[unit]
    checks: dict[str, int | str] = {}
    banned = out / "leakage_terms_absent_from_packet.txt"
    banned.write_text("\n".join(leakage_no(cases)) + "\n", encoding="utf-8")
    ep = wt / entry
    if not ep.exists():
        checks["entry_written"] = "no"
        (out / f"checks{suffix}.json").write_text(json.dumps(checks, indent=2))
        return False, checks
    checks["check_cutoff"] = subprocess.run([sys.executable, str(HERE / "check_cutoff.py"), str(ep), "--packet",
                                             str(packet_dir(unit) / "packet.tsv"), "--banned", str(banned)],
                                            capture_output=True, text=True).returncode
    checks["validate"] = subprocess.run(["just", "validate", entry], cwd=wt, capture_output=True, text=True).returncode
    excl = (wt / "EXCLUDED_PATHS.txt").read_text().split()
    checks["audit"] = subprocess.run([sys.executable, str(HERE / "audit_transcript.py"), str(out / "transcript.jsonl"),
                                      "--packet", str(packet_dir(unit) / "packet.tsv"),
                                      *sum((["--exclude", e.lstrip("/") + "**"] for e in excl), []),
                                      "--worktree", str(wt), "--own-output", own_output or entry,
                                      "--out", str(out / f"audit{suffix}.json")], capture_output=True,
                                     text=True).returncode
    for c in cases:  # each case's own absent leakage terms, on the whole transcript
        if c.negative:
            continue
        r = subprocess.run([sys.executable, str(HERE / "audit_transcript.py"), str(out / "transcript.jsonl"),
                            "--packet", str(packet_dir(unit) / "packet.tsv"), "--rubric",
                            str(HERE / "rubrics" / f"{c.cid}.yaml"), "--out", str(out / f"audit_{c.cid}{suffix}.json")],
                           capture_output=True, text=True)
        checks[f"audit_{c.cid}"] = r.returncode
    ok = all(v == 0 for v in checks.values())
    (out / f"checks{suffix}.json").write_text(json.dumps(checks, indent=2))
    if ok and consolidate:
        shutil.copy(ep, out.parent / "entry.yaml")
        (out.parent / "entry_source.json").write_text(json.dumps(
            {"attempt": out.name, "worktree_entry": entry, "copied_utc": provenance.utc()}, indent=2))
    return ok, checks


def stage_curation(plan: Plan, workers: int) -> None:
    """Two attempts per replicate. A replicate with a passing entry.yaml is skipped; an unfinished one is moved
    aside (set_aside_replicate) and run again from attempt 1. A usage cap, rate limit or auth failure is not an
    attempt: it stops the stage after the sessions already running finish, and a rerun resumes."""
    import threading
    cfg = run_config()
    stop = threading.Event()
    stopped: list[str] = []
    jobs = [(u, r) for u in sorted(plan.units) for r in range(1, cfg.get("curation_replicates", 2) + 1)
            if not replicate_done(plan.split, u, r)]

    def one(job):
        u, r = job
        if stop.is_set():
            return
        set_aside_replicate(plan.split, u, r)
        attempt = 1
        while attempt <= 2:  # one retry
            if stop.is_set():
                return
            outcome, out = curate_once(plan, u, r, attempt)
            if outcome in CURATION_STOP:
                stop.set()
                stopped.append(f"{u} r{r}: {outcome}")
                return
            if outcome == "passed":
                mark(plan.split, "curation", u, f"r{r}", info={"attempt": attempt})
                return
            log_deviation(plan.split, f"curation {u} r{r} attempt {attempt} failed ({out / 'checks.json'})")
            attempt += 1
        log_deviation(plan.split, f"curation {u} r{r} failed twice; unit has no replicate {r}")
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(one, jobs))
    if stopped:
        provenance.write_models_used(plan.split)
        log_deviation(plan.split, f"curation stopped: {'; '.join(stopped)}; rerun resumes unfinished replicates")
        sys.exit(f"curation stopped ({'; '.join(stopped)}). Rerun the same command when it clears; replicates "
                 "with a passing entry.yaml are kept and skipped.")


def reaudit_curation(plan: Plan) -> dict:
    """No model calls: re-run the checks on every existing attempt (transcript + the worktree's entry) with the
    current check code, writing checks_reaudit.json / audit_reaudit.json beside the originals, and copy the first
    passing attempt's entry to the replicate's entry.yaml. own_output is the path the session was told to write."""
    out_all = {}
    for u in sorted(plan.units):
        for r in range(1, run_config().get("curation_replicates", 2) + 1):
            rd = replicate_dir(plan.split, u, r)
            res = {}
            for a in sorted(rd.glob("attempt*")):
                wt = RUNS / plan.split / "worktrees" / f"{u}__r{r}__a{a.name[len('attempt'):]}"
                tr = (a / "transcript.jsonl").read_text(encoding="utf-8")
                told = next((p for p in (curation_entry_path(plan.units[u][0]), plan.units[u][0].kb_file)
                             if p in tr), curation_entry_path(plan.units[u][0]))
                ok, checks = run_curation_checks(plan, u, r, a, wt, told, own_output=told, suffix="_reaudit",
                                                 consolidate=False)
                res[a.name] = {"passed": ok, "checks": checks, "entry_path_told": told}
                if ok and not (rd / "entry.yaml").exists():
                    shutil.copy(wt / told, rd / "entry.yaml")
                    (rd / "entry_source.json").write_text(json.dumps(
                        {"attempt": a.name, "worktree_entry": told, "copied_utc": provenance.utc(),
                         "via": "reaudit (no model call)"}, indent=2))
            out_all[f"{u} r{r}"] = res
    return out_all


# ------------------------------------------------------------------ arm inputs
def load_entry(split: str, unit: str, rep: int) -> dict | None:
    p = RUNS / split / "curation" / unit / f"r{rep}" / "entry.yaml"
    return yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else None


def cited_literature(entry: dict, unit: str) -> str:
    """The packet abstracts the curated entry cites (the arm literature packet), oldest first."""
    cited = set(re.findall(r"PMID:\d+", yaml.safe_dump(entry)))
    rows = [json.loads(l) for l in (packet_dir(unit) / "abstracts.jsonl").read_text(encoding="utf-8").splitlines()]
    keep = sorted((r for r in rows if r["pmid"] in cited), key=lambda r: (r["date"], r["pmid"]))
    return "\n\n".join(f"[{r['pmid']}, {r['date'][:4]}] {r['title']}\n{r['abstract']}" for r in keep)


def edges(entry: dict) -> list[tuple[int, int]]:
    nodes = entry.get("pathophysiology") or []
    idx = {n.get("name"): i for i, n in enumerate(nodes)}
    return [(i, idx[d["target"]]) for i, n in enumerate(nodes) for d in (n.get("downstream") or [])
            if d.get("target") in idx]


def scramble(entry: dict, seed: int) -> dict:
    """A5: degree-preserving double-edge swaps of the causal pathophysiology edges, 10 x edge count."""
    e = json.loads(json.dumps(entry))
    nodes = e.get("pathophysiology") or []
    E = edges(e)
    rng = random.Random(seed)
    es = list(E)
    for _ in range(10 * len(es)):
        if len(es) < 2:
            break
        i, j = rng.sample(range(len(es)), 2)
        (a, b), (c, d) = es[i], es[j]
        if len({a, b, c, d}) < 4 or (a, d) in es or (c, b) in es:
            continue
        es[i], es[j] = (a, d), (c, b)
    names = [n.get("name") for n in nodes]
    targets = defaultdict(list)
    for a, b in es:
        targets[a].append(names[b])
    for i, n in enumerate(nodes):
        old = {d["target"]: d for d in (n.get("downstream") or []) if d.get("target") in names}
        others = [d for d in (n.get("downstream") or []) if d.get("target") not in names]
        n["downstream"] = [{**(next(iter(old.values()), {})), "target": t} for t in targets.get(i, [])] + others
    return e


def ablate(entry: dict, target_name: str, pct: int, seed: int) -> dict:
    """A6: remove pct% of the nodes on causal paths from the root(s) to target_name, nearest first."""
    e = json.loads(json.dumps(entry))
    nodes = e.get("pathophysiology") or []
    names = [n.get("name") for n in nodes]
    if target_name not in names:
        return e
    E = edges(e)
    preds = defaultdict(set)
    for a, b in E:
        preds[b].add(a)
    t = names.index(target_name)
    dist, frontier = {t: 0}, [t]
    while frontier:
        nxt = []
        for x in frontier:
            for p in preds[x]:
                if p not in dist:
                    dist[p] = dist[x] + 1
                    nxt.append(p)
        frontier = nxt
    path = sorted((i for i in dist if i != t), key=lambda i: (dist[i], random.Random(seed + i).random()))
    drop = {names[i] for i in path[: round(len(path) * pct / 100)]}
    e["pathophysiology"] = [n for n in nodes if n.get("name") not in drop]
    for n in e["pathophysiology"]:
        n["downstream"] = [d for d in (n.get("downstream") or []) if d.get("target") not in drop]
    return e


def t1_target_node(entry: dict, rubric: dict) -> str | None:
    """The pathophysiology node bound to the rubric's T1 GO term or one of its descendants (go.db)."""
    import sqlite3
    go = Path.home() / ".data" / "oaklib" / "go.db"
    anchor = rubric["T1"]["process"]["id"]
    db = sqlite3.connect(f"file:{go}?mode=ro", uri=True) if go.exists() else None
    for n in entry.get("pathophysiology") or []:
        ids = re.findall(r"GO:\d{7}", yaml.safe_dump(n))
        for i in ids:
            if i == anchor or (db and db.execute("select 1 from entailed_edge where subject=? and predicate='rdfs:subClassOf' "
                                                  "and object=? limit 1", (i, anchor)).fetchone()):
                return n.get("name")
    return None


def a7_entry(case: Case) -> dict:
    """A7: the entry at PINNED_COMMIT without the test's own rows and without any node or evidence item
    naming one of the case's leakage terms."""
    commit = (HERE / "PINNED_COMMIT").read_text().strip()
    e = yaml.safe_load(subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{case.kb_file}"],
                                      capture_output=True, text=True, check=True).stdout)
    terms = [t["term"] for t in case.rubric.get("leakage_terms", [])]
    rx = re.compile("|".join(rf"(?<![\w-]){re.escape(t)}(?![\w-])" for t in terms), re.I) if terms else None

    def clean(items):
        out = []
        for it in items or []:
            if rx and rx.search(yaml.safe_dump(it, allow_unicode=True)):
                continue
            out.append(it)
        return out
    for sec in ("diagnosis", "biochemical", "pathophysiology", "phenotypes", "genetic", "treatments"):
        if sec in e:
            e[sec] = clean(e[sec])
    for sec in ("pathophysiology", "phenotypes"):
        for n in e.get(sec) or []:
            n["evidence"] = clean(n.get("evidence"))
    return e


# ------------------------------------------------------------------ LLM calls
def schema(name: str = "candidate") -> dict:
    s = yaml.safe_load((HERE / "schemas" / f"{name}.yaml").read_text())
    s.pop("$schema", None)
    s.pop("title", None)
    return s


def api_schema(name: str = "candidate") -> dict:
    """The schema with keywords the structured-output endpoint may not enforce removed (checked locally)."""
    s = json.loads(json.dumps(schema(name)))

    def strip(o):
        if isinstance(o, dict):
            for k in ("minimum", "maximum", "minItems", "maxItems", "description"):
                o.pop(k, None)
            for v in o.values():
                strip(v)
        elif isinstance(o, list):
            for v in o:
                strip(v)
    strip(s)
    return s


def valid(obj, name: str = "candidate") -> bool:
    import jsonschema
    try:
        jsonschema.validate(obj, schema(name))
        return True
    except jsonschema.ValidationError:
        return False


def render(arm: str, case: Case, entry_text: str = "", literature: str = "") -> str:
    tmpl = (HERE / "prompts" / f"{'A2' if arm in ('A2', 'A5', 'A6', 'A7') else arm}.md").read_text()
    body = tmpl.split("-->", 1)[1].lstrip("\n")
    return body.format(DISPLAY_NAME=case.display, CUTOFF_YEAR=case.cutoff[:4], ENTRY=entry_text, LITERATURE=literature)


CLI_DISALLOWED = ["WebSearch", "WebFetch", "Bash", "Read", "Grep", "Glob", "Write", "Edit"]
CLI_EFFORT_LEVELS = ("low", "medium", "high", "xhigh", "max")  # `claude --help`, version 2.1.340
CLI_EFFORT_MECHANISM = ("--effort flag, CLAUDE_CODE_EFFORT_LEVEL environment variable and effortLevel settings key, "
                        "all set to RUN_CONFIG.yaml effort, so the level does not depend on their precedence")
# Arm, probe and adjudication calls load nothing but the system prompt and the user prompt (claude 2.1.341). Each
# call runs in a new empty temp directory, so no project CLAUDE.md, .claude/ settings, skills or memory are found;
# --tools "" leaves only the StructuredOutput tool that --json-schema adds; MCP servers (including claude.ai
# connectors), setting files and slash commands/skills are switched off. --bare is not used: it accepts only
# ANTHROPIC_API_KEY auth, and with a key set these calls go through the Message Batches API instead.
CLI_MINIMAL_FLAGS = ["--tools", "", "--disallowedTools", *CLI_DISALLOWED, "--strict-mcp-config",
                     "--mcp-config", json.dumps({"mcpServers": {}}), "--setting-sources", "",
                     "--disable-slash-commands"]
CLI_MINIMAL_ENV = {"CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1",
                   "ENABLE_CLAUDEAI_MCP_SERVERS": "false", "CLAUDE_CODE_DISABLE_ATTACHMENTS": "1",
                   "CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS": "1"}
# Context the CLI still adds and no flag or variable removes (offline request capture, 2026-12-09): a fixed
# agent-SDK line in the system prompt, a reminder giving the account's email address, and an environment
# section (working directory, platform, model name, today's date), about 1,600 characters in all.
CLI_UNREMOVABLE_CONTEXT = ["agent SDK identity line", "account email reminder",
                           "environment section (cwd, platform, model, today's date)"]
CLI_TIMEOUT_S = 1800
# Failure classes (classify_failure). Retryable ones back off and retry, at most CLI_BACKOFF_S retries; a usage
# cap or an auth failure stops the stage, since every later call would fail the same way.
CLI_RETRYABLE = ("rate_limit", "overloaded", "timeout")
CLI_STOP = ("usage_cap", "auth")
CLI_BACKOFF_S = (60, 180, 600)


def cli_effort() -> str:
    """RUN_CONFIG.yaml's effort, checked against the levels this claude CLI accepts."""
    e = run_config().get("effort", "high")
    if e not in CLI_EFFORT_LEVELS:
        sys.exit(f"RUN_CONFIG.yaml effort {e!r} is not a claude CLI effort level {CLI_EFFORT_LEVELS}")
    return e


def cli_env() -> dict:
    """The environment for a `claude -p` call: the caller's, with CLAUDE_CODE_EFFORT_LEVEL set to the run's effort,
    which also overrides any value inherited from the shell."""
    return {**os.environ, "CLAUDE_CODE_EFFORT_LEVEL": cli_effort()}


def cli_minimal_env() -> dict:
    """cli_env() plus the switches that keep CLAUDE.md, memory, claude.ai MCP connectors and attachments out."""
    return {**cli_env(), **CLI_MINIMAL_ENV}


def cli_effort_settings(meta: dict) -> dict:
    """The effort fields every CLI provenance record carries. effort_applied is the level the CLI reports having
    used, or None: claude 2.1.341 reports only per_turn_effort_active, not the level. An offline capture of the
    request body (2026-12-09) showed output_config.effort equal to the requested level."""
    return {"effort_requested": cli_effort(), "effort_mechanism": CLI_EFFORT_MECHANISM,
            "effort_applied": meta.get("effort_reported"), "effort_fields_reported": meta.get("effort_fields"),
            "effort_in_request_body_offline_check": "output_config.effort == requested (claude 2.1.341)"}


_USAGE_CAP = re.compile(r"usage limit|limit reached|hit your (usage |session |weekly )?limit|out of (extra )?usage|"
                        r"weekly limit|session limit|resets? (at|in|on)\b", re.I)
_RATE = re.compile(r"rate.?limit|too many requests|\b429\b", re.I)
_OVERLOAD = re.compile(r"overloaded|\b529\b|\b503\b", re.I)
_AUTH = re.compile(r"\b40[13]\b|authenticat|unauthori[sz]ed|forbidden|oauth|log ?in|credential|api key", re.I)
_TIMEOUT = re.compile(r"timed? ?out|timeout|deadline", re.I)
_SCHEMA = re.compile(r"structured.?output|json.?schema|schema", re.I)


def classify_failure(text: str | None = None, status: int | None = None, err_type: str | None = None,
                     stderr: str | None = None, timed_out: bool = False) -> str:
    """One of usage_cap, rate_limit, overloaded, auth, timeout, schema, other, from the CLI's error fields."""
    blob = " ".join(str(x) for x in (text, err_type, stderr) if x)
    if timed_out:
        return "timeout"
    if _USAGE_CAP.search(blob):
        return "usage_cap"
    if status == 429 or (err_type or "").startswith("rate_limit") or _RATE.search(blob):
        return "rate_limit"
    if status in (529, 503) or (err_type or "").startswith("overloaded") or _OVERLOAD.search(blob):
        return "overloaded"
    if status in (401, 403) or (err_type or "").startswith(("authentication", "permission")) or _AUTH.search(blob):
        return "auth"
    if _TIMEOUT.search(blob):
        return "timeout"
    if _SCHEMA.search(blob):
        return "schema"
    return "other"


def _first_line(text) -> str | None:
    lines = [l.strip() for l in str(text or "").splitlines() if l.strip()]
    return lines[0][:300] if lines else None


def call_cli(prompt: str, system: str, name: str = "candidate") -> tuple[dict | None, dict]:
    """One minimal-context `claude -p` call in a new empty temp directory. Returns (structured output or None, call
    metadata for provenance: returned model, tokens, the context the CLI reports loading, and, for a failed call,
    its exit code, first error line and failure class)."""
    import tempfile
    cfg = run_config()
    effort = cli_effort()
    started = provenance.utc()
    cwd = tempfile.mkdtemp(prefix="dr_cli_")
    timed_out = False
    try:
        r = subprocess.run(["claude", "-p", prompt, "--model", cfg["models"]["primary"], "--system-prompt", system,
                            "--effort", effort, "--settings", json.dumps({"effortLevel": effort}),
                            "--output-format", "stream-json", "--verbose", "--json-schema", json.dumps(schema(name)),
                            "--no-session-persistence", *CLI_MINIMAL_FLAGS],
                           capture_output=True, text=True, env=cli_minimal_env(), cwd=cwd,
                           stdin=subprocess.DEVNULL, timeout=CLI_TIMEOUT_S)
        stdout, stderr, code = r.stdout, r.stderr, r.returncode
    except subprocess.TimeoutExpired as e:
        stdout = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        stderr, code, timed_out = "", None, True
    finally:
        cwd_empty_after = not any(Path(cwd).iterdir())
        shutil.rmtree(cwd, ignore_errors=True)
    cli = provenance.cli_meta(stdout)
    ctx = cli.pop("context_loaded", None) or {}
    meta = {**cli, "started_utc": started, "ended_utc": provenance.utc(), "exit_code": code,
            "path": "claude -p (stream-json, minimal context)",
            "settings": {"output_format": "stream-json", "json_schema": name, "minimal_flags": CLI_MINIMAL_FLAGS,
                         "minimal_env": CLI_MINIMAL_ENV, "timeout_s": CLI_TIMEOUT_S,
                         "no_session_persistence": True, **cli_effort_settings(cli)},
            "context_loaded": {"cwd": "new empty temp directory, deleted after the call",
                               "cwd_still_empty_after_call": cwd_empty_after, **ctx,
                               "not_removable": CLI_UNREMOVABLE_CONTEXT}}
    result = cli.get("result_event") or {}
    meta.pop("result_event", None)
    out = result.get("structured_output")
    if out is None and isinstance(result.get("result"), str):
        try:
            out = json.loads(result["result"])
        except json.JSONDecodeError:
            out = None
    failed = timed_out or code != 0 or cli.get("is_error") or not isinstance(out, dict)
    if failed:
        text = result.get("result") if result else None
        meta.update(error_first_line=_first_line(text) or _first_line(stderr) or _first_line(stdout[-2000:]),
                    stderr_first_line=_first_line(stderr), api_error_status=result.get("api_error_status"),
                    api_error_type=result.get("api_error_type"), terminal_reason=result.get("terminal_reason"),
                    error_class=classify_failure(text, result.get("api_error_status"), result.get("api_error_type"),
                                                 stderr, timed_out))
    return (out if isinstance(out, dict) else None), meta


def call_cli_with_backoff(prompt: str, system: str, name: str, stop) -> list[tuple[dict | None, dict]]:
    """call_cli, retried after CLI_BACKOFF_S waits (at most len(CLI_BACKOFF_S) retries) when the failure is
    rate_limit, overloaded or timeout. Returns every attempt, each with retry and backoff_s fields, so each one
    gets its own provenance record. A usage cap or an auth failure sets `stop`; calls not yet started are skipped."""
    import time
    attempts = []
    for retry in range(len(CLI_BACKOFF_S) + 1):
        if stop.is_set():
            break
        out, meta = call_cli(prompt, system, name)
        meta["retry"] = retry
        attempts.append((out, meta))
        cls = meta.get("error_class")
        if cls in CLI_STOP:
            stop.set()
            break
        if cls not in CLI_RETRYABLE or retry == len(CLI_BACKOFF_S):
            break
        wait = CLI_BACKOFF_S[retry] * (1 + 0.25 * random.random())
        meta["backoff_s_before_next"] = round(wait, 1)
        time.sleep(wait)
    return attempts


def run_batch(requests: list[tuple[str, str]], system: str, split: str,
              name: str = "candidate") -> tuple[dict[str, dict | None], dict[str, dict]]:
    """requests: (custom_id, user prompt). Message Batches API, cached system prompt, structured output.
    Returns (outputs, per-request call metadata for provenance)."""
    import time

    import anthropic
    from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
    from anthropic.types.messages.batch_create_params import Request
    cfg = run_config()
    client = anthropic.Anthropic()
    sys_blocks = [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}]
    settings = {"max_tokens": 16000, "effort": cfg.get("effort", "high"), "json_schema": name,
                "system_cache_control": "ephemeral", "anthropic_sdk_version": getattr(anthropic, "__version__", None)}
    out: dict[str, dict | None] = {}
    metas: dict[str, dict] = {}
    for start in range(0, len(requests), 10_000):
        chunk = requests[start:start + 10_000]
        submitted = provenance.utc()
        batch = client.messages.batches.create(requests=[
            Request(custom_id=cid, params=MessageCreateParamsNonStreaming(
                model=cfg["models"]["primary"], max_tokens=settings["max_tokens"], system=sys_blocks,
                output_config={"effort": settings["effort"],
                               "format": {"type": "json_schema", "schema": api_schema(name)}},
                messages=[{"role": "user", "content": prompt}])) for cid, prompt in chunk])
        (RUNS / split / "batches.log").parent.mkdir(parents=True, exist_ok=True)
        with open(RUNS / split / "batches.log", "a") as f:
            f.write(f"{batch.id}\t{len(chunk)}\n")
        while client.messages.batches.retrieve(batch.id).processing_status != "ended":
            time.sleep(60)
        ended = provenance.utc()
        for res in client.messages.batches.results(batch.id):
            meta = {"path": "Message Batches API", "batch_id": batch.id, "started_utc": submitted,
                    "ended_utc": ended, "timestamps_note": "batch submitted and results retrieved",
                    "settings": settings, "model_returned": None, "tokens": None, "request_id": None,
                    "request_id_kind": "message_id", "result_type": res.result.type}
            out[res.custom_id] = None
            if res.result.type == "succeeded":
                msg = res.result.message
                meta.update(model_returned=[msg.model], tokens=provenance.usage_dict(msg.usage), request_id=msg.id,
                            stop_reason=msg.stop_reason)
                if msg.stop_reason != "refusal":
                    text = next((b.text for b in msg.content if b.type == "text"), "")
                    try:
                        out[res.custom_id] = json.loads(text)
                    except json.JSONDecodeError:
                        pass
            metas[res.custom_id] = meta
    return out, metas


def llm(requests: list[tuple[str, str]], split: str, workers: int, name: str = "candidate",
        system: str | None = None, stage: str = "arms", paths: dict[str, str] | None = None,
        statuses: dict[str, dict] | None = None) -> dict[str, dict | None]:
    """Run requests and validate each output. CLI calls that fail with a rate limit, overload or timeout back off
    and retry (call_cli_with_backoff); a usage cap or auth failure stops the remaining calls. Outputs that come back
    invalid (or fail for another reason) are retried once more. Every call, retries included, writes one provenance
    record; paths maps custom_id to the output path under runs/<split>/. statuses, if given, receives each
    custom_id's final {"status", "error_class"}; stop_if_needed(statuses) then ends the stage after the caller has
    saved what succeeded."""
    import threading
    if system is None:
        system = (HERE / "prompts" / "arm_system.md").read_text().split("-->", 1)[1].strip()
    api = bool(os.environ.get("ANTHROPIC_API_KEY"))
    model = run_config()["models"]["primary"]
    prompts = dict(requests)
    final = statuses if statuses is not None else {}
    stop = threading.Event()
    log_deviation(split, "temperature 0 not set: claude-opus-5-5 accepts no sampling parameters "
                         f"({'Message Batches API' if api else 'claude -p'})")

    def status_of(out, m) -> str:
        if out is not None and valid(out, name):
            return "ok"
        if m.get("stop_reason") == "refusal":
            return "refusal"
        if m.get("is_error") or m.get("result_type") not in (None, "succeeded") or \
                (m.get("error_class") not in (None, "schema") and out is None):
            return "error"
        return "invalid_output"

    def log(c, attempt, out, m):
        st = status_of(out, m)
        provenance.record(split, stage=stage, custom_id=c, attempt=attempt, output_path=(paths or {}).get(c),
                          model_requested=model, claude_cli_version=provenance.claude_cli_version(),
                          schema_sha256=provenance.sha256(json.dumps(schema(name), sort_keys=True)),
                          **provenance.input_hashes(system, prompts[c]), status=st,
                          **{k: v for k, v in m.items() if k not in ("is_error",)})
        final[c] = {"status": st, "error_class": m.get("error_class")}

    def go(reqs, attempt):
        res = {}
        if api:
            out, metas = run_batch(reqs, system, split, name)
            for c, _ in reqs:
                m = dict(metas.get(c) or {"path": "Message Batches API"})
                res[c] = out.get(c)
                log(c, attempt, res[c], m)
            return res
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            tries = list(ex.map(lambda r: call_cli_with_backoff(r[1], system, name, stop), reqs))
        for (c, _), attempts in zip(reqs, tries):
            if not attempts:
                final[c] = {"status": "skipped", "error_class": "stopped_after_usage_cap_or_auth"}
                res[c] = None
                continue
            for o, m in attempts:
                log(c, attempt, o, m)
            res[c] = attempts[-1][0]
        return res
    res = go(requests, 1)
    again = [(c, p) for c, p in requests if final.get(c, {}).get("status") in ("invalid_output", "refusal")
             or (final.get(c, {}).get("status") == "error"
                 and final[c].get("error_class") not in (*CLI_RETRYABLE, *CLI_STOP))]
    if again and not stop.is_set():
        res.update(go(again, 2))
    for c, _ in requests:
        if not (res.get(c) is not None and valid(res[c], name)):
            st = final.get(c, {})
            log_deviation(split, f"no valid output ({st.get('status')}, {st.get('error_class')}): {c}")
            res[c] = None
    if stop.is_set():
        log_deviation(split, "stage stopped: a claude -p call failed with a usage cap or auth error; "
                             "calls not yet started were skipped and are re-requested on the next run")
    return res


def stop_if_needed(statuses: dict[str, dict], split: str) -> None:
    """End the stage when a usage cap or auth failure stopped the calls (after the caller saved what succeeded)."""
    stopped = sorted({v.get("error_class") for v in statuses.values()} & set(CLI_STOP))
    if stopped:
        provenance.write_models_used(split)
        sys.exit(f"stopped: claude -p failed with {', '.join(stopped)}; see runs/{split}/provenance.jsonl "
                 "(error_first_line). Rerun the same command when it clears; finished outputs are kept.")


def write_or_retry(path: Path, out: dict | None, st: dict | None) -> None:
    """Write a valid output. A request that ended with invalid output after its retries gets an `invalid` marker
    (it counts as a run with no valid output). A call that failed (rate limit, usage cap, auth, timeout, other)
    or was skipped writes nothing, so the next run requests it again."""
    if out is not None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(out))
    elif (st or {}).get("status") in ("invalid_output", "refusal"):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"candidates": [], "invalid": True, "reason": st["status"]}))


def needs_request(path: Path) -> bool:
    """True when the output is missing, or is an `invalid` marker left by a failed call rather than by an output
    that was invalid after its retries (markers written before 2026-12-09 carry no reason; all were call errors)."""
    if not path.exists():
        return True
    try:
        d = json.loads(path.read_text())
    except json.JSONDecodeError:
        return True
    return bool(d.get("invalid")) and d.get("reason") not in ("invalid_output", "refusal")


# ------------------------------------------------------------------ stage: arms
A1_CONFIG = HERE / "a1_config.yaml"
OAK_DIR = Path.home() / ".data" / "oaklib"


def a1_config() -> dict:
    return yaml.safe_load(A1_CONFIG.read_text(encoding="utf-8"))


def _a1_audit():
    sys.path.insert(0, str(HERE / "coverage_audit"))
    sys.path.insert(0, str(HERE))
    import audit  # noqa: E402
    return audit


def ontology_pins() -> dict[str, dict]:
    """RUN_CONFIG.yaml ontology_builds: the one pinned build per A1 ontology (version IRI, date, SHA-256)."""
    return run_config().get("ontology_builds") or {}


_VERIFIED: dict[Path, str] = {}


def verify_build(path: Path, sha256: str) -> None:
    """Refuse to run (exit) unless the local build's SHA-256 equals the pinned one. Hashed once per process."""
    if path not in _VERIFIED:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 24), b""):
                h.update(chunk)
        _VERIFIED[path] = h.hexdigest()
    if _VERIFIED[path] != sha256:
        sys.exit(f"A1: {path} has SHA-256 {_VERIFIED[path]}, not the pinned {sha256} (RUN_CONFIG.yaml "
                 "ontology_builds). Restore the pinned build, or re-pin deliberately and log it in DEVIATIONS.md.")


class TermNeighbourhood:
    """A term plus the terms within `radius` rdfs:subClassOf steps (parents and children), read from the local
    OAK semsql build for its prefix. A pinned ontology (RUN_CONFIG.yaml ontology_builds) must be present with
    the pinned SHA-256, or A1 refuses to run. A prefix with no pin and no local build contributes the term alone
    and is listed in `missing`, which A1 reports."""

    SYNONYMS = ("rdfs:label", "oio:hasExactSynonym", "oio:hasRelatedSynonym", "oio:hasNarrowSynonym",
                "oio:hasBroadSynonym")

    def __init__(self, radius: int = 1, oak_dir: Path = OAK_DIR, pins: dict | None = None) -> None:
        self.radius, self.oak_dir = radius, oak_dir
        self.pins = ontology_pins() if pins is None else pins
        self.dbs: dict = {}
        self.cache: dict[str, frozenset] = {}
        self.name_cache: dict[str, list[str]] = {}
        self.missing: set[str] = set()

    def _db(self, prefix: str):
        import sqlite3
        key = prefix.lower()
        if key not in self.dbs:
            p = self.oak_dir / f"{key}.db"
            pin = self.pins.get(key)
            if pin is not None:
                if not p.exists():
                    sys.exit(f"A1: pinned ontology build {p} is missing (RUN_CONFIG.yaml ontology_builds.{key})")
                verify_build(p, pin["sha256"])
            self.dbs[key] = sqlite3.connect(f"file:{p}?mode=ro", uri=True) if p.exists() else None
        return self.dbs[key]

    def names(self, curie: str) -> list[str]:
        """The term's label and synonyms (exact, related, narrow, broad) in its build."""
        if curie not in self.name_cache:
            db = self._db(curie.split(":", 1)[0])
            q = f"select value from statements where subject=? and predicate in ({','.join('?' * len(self.SYNONYMS))})"
            self.name_cache[curie] = sorted({r[0] for r in db.execute(q, (curie, *self.SYNONYMS)) if r[0]}) \
                if db is not None else []
        return self.name_cache[curie]

    def of(self, curie: str) -> frozenset:
        if curie not in self.cache:
            out, frontier = {curie}, {curie}
            db = self._db(curie.split(":", 1)[0])
            if db is None:
                self.missing.add(curie.split(":", 1)[0])
            else:
                for _ in range(self.radius):
                    nxt = set()
                    for t in frontier:
                        nxt |= {r[0] for r in db.execute(
                            "select object from edge where subject=? and predicate='rdfs:subClassOf'", (t,))}
                        nxt |= {r[0] for r in db.execute(
                            "select subject from edge where object=? and predicate='rdfs:subClassOf'", (t,))}
                    frontier = {t for t in nxt if not t.startswith("_:")} - out
                    out |= frontier
            self.cache[curie] = frozenset(out)
        return self.cache[curie]


@dataclass
class A1Pathographs:
    """The comparison pathographs: per entry stem, its bound term ids and normalised node names, with
    inverted indexes, and the MONDO-id and name lookups used to resolve differentials."""
    stems: list[str]
    by_id: dict[str, set[str]]
    by_name_norm: dict[str, set[str]]
    by_mondo: dict[str, str]
    by_entry_name: dict[str, str]

    @classmethod
    def from_docs(cls, docs: dict[str, dict]) -> "A1Pathographs":
        audit = _a1_audit()
        by_id: dict[str, set[str]] = defaultdict(set)
        by_name: dict[str, set[str]] = defaultdict(set)
        by_mondo: dict[str, str] = {}
        by_entry: dict[str, str] = {}
        for stem in sorted(docs):
            d = docs[stem]
            mid = ((d.get("disease_term") or {}).get("term") or {}).get("id")
            if mid:
                by_mondo.setdefault(mid, stem)
            by_entry.setdefault(str(d.get("name", "")).casefold(), stem)
            for n in audit.node_table(d):
                by_name[audit.norm(n["name"])].add(stem)
                for i in n["ids"]:
                    by_id[i].add(stem)
        return cls(sorted(docs), dict(by_id), dict(by_name), by_mondo, by_entry)


_A1_PATHOGRAPHS: A1Pathographs | None = None


def a1_pathographs() -> A1Pathographs:
    """Every kb/disorders entry at PINNED_COMMIT (extracted once by coverage_audit.extract_kb)."""
    global _A1_PATHOGRAPHS
    if _A1_PATHOGRAPHS is None:
        audit = _a1_audit()
        kb_dir = audit.extract_kb((HERE / "PINNED_COMMIT").read_text().strip())
        docs = {}
        for f in sorted(kb_dir.glob("*.yaml")):
            try:
                d = yaml.load(f.read_text(encoding="utf-8"), Loader=audit.LOADER)
            except yaml.YAMLError:
                continue
            if isinstance(d, dict) and d.get("name"):
                docs[f.stem] = d
        _A1_PATHOGRAPHS = A1Pathographs.from_docs(docs)
    return _A1_PATHOGRAPHS


def a1_analyte_class(identity: str, context: str, cfg: dict) -> str:
    """The node's analyte class from its name and term labels, whether or not a specimen is stated
    (a1_config.yaml analyte_class): census's somatic-heme-driver rule, then its IMPLICIT_BLOOD_CLASSES patterns,
    with AUTOANTIBODY kept only when the text names a target antigen or uses auto/anti- wording."""
    import census
    if census.NONACCESSIBLE_SPECIMEN_RE.search(identity):
        return ""
    somatic = bool(census.SOMATIC_VOCAB_RE.search(identity) or census.SOMATIC_MARKER_RE.search(identity)
                   or census.ACQUIRED_VARIANT_RE.search(identity))
    if somatic and census.HEMATOLOGIC_RE.search(context):
        return "SOMATIC_HEME_DRIVER"
    auto_re = re.compile(cfg["analyte_class"]["autoantibody_requires_regex"].strip())
    for name, pattern in census.IMPLICIT_BLOOD_CLASSES.items():
        if pattern.search(identity):
            if name == "AUTOANTIBODY" and not auto_re.search(identity):
                continue
            return name
    return ""


def _a1_rule_matches(when: dict, facts: dict) -> bool:
    for key, val in when.items():
        vals = val if isinstance(val, list) else [val]
        if key == "census_implicit_class":
            ok = facts["implicit_class"] in vals
        elif key == "section":
            ok = facts["section"] in vals
        elif key == "variant_origin":
            ok = facts["variant_origin"] in vals
        elif key == "name_regex":
            ok = any(re.search(v, facts["name"]) for v in vals)
        elif key == "term_prefix":
            ok = bool(facts["prefixes"] & set(vals))
        else:
            raise ValueError(f"a1_config.yaml: unknown rule key {key!r}")
        if not ok:
            return False
    return True


def a1_distances(entry: dict, cfg: dict) -> tuple[dict[str, int], dict[str, str], int, list[str]]:
    """Causal distance of each node from the nearest root cause (a1_config.yaml root_cause_node and the keys
    under it). Returns (distance by reachable node, nearest root by node, the distance given to unreachable
    nodes, the roots)."""
    _a1_audit()  # puts the repository's src/ on sys.path
    from dismech.graph import build_causal_graph
    g = build_causal_graph(entry)
    preds = set(cfg["causal_predicates"])
    edges = sorted({(e.source, e.target) for e in g.edges if e.predicate in preds and e.source in g.nodes
                    and e.target in g.nodes and e.source != e.target})
    indeg, out = defaultdict(int), defaultdict(list)
    for a, b in edges:
        indeg[b] += 1
        out[a].append(b)
    need_out = cfg.get("root_requires_outgoing_edge", True)
    roots = sorted(n for n in g.nodes if indeg[n] == 0 and (out[n] or not need_out))
    dist: dict[str, int] = {r: 0 for r in roots}
    origin: dict[str, str] = {r: r for r in roots}
    frontier = list(roots)
    while frontier:
        nxt = []
        for a in frontier:
            for b in sorted(out[a]):
                if b not in dist:
                    dist[b], origin[b] = dist[a] + 1, origin[a]
                    nxt.append(b)
        frontier = sorted(nxt)
    unreachable = (max(dist.values()) + 1) if dist else 1
    return dist, origin, unreachable, roots


def a1_rank(entry: dict, own_stem: str, pg: A1Pathographs, cfg: dict | None = None,
            nb: TermNeighbourhood | None = None, leakage_terms: list[str] | None = None) -> tuple[list[dict], dict]:
    """A1, the graph-only arm, exactly as a1_config.yaml states: candidates are measurable nodes that the
    node-type table maps to an analyte type; score = specificity (mean of differential and all-pathograph
    specificity, or all-pathograph alone with no resolved differential) x 1/(1+d)^exponent; top k, ties by
    node name. Returns (schema-valid candidates, metadata)."""
    audit = _a1_audit()
    import census
    cfg = cfg or a1_config()
    w = cfg["weights"]
    nb = nb or TermNeighbourhood(w["neighbourhood_radius"])
    context = " ".join([str(entry.get("name", "")), *(str(c) for c in entry.get("categories") or [])])
    raw = {}
    for section in ("pathophysiology", "phenotypes", "biochemical", "genetic"):
        for it in entry.get(section) or []:
            if isinstance(it, dict) and it.get("name"):
                raw[(section, it["name"])] = it

    diffs = [x for x in entry.get("differential_diagnoses") or [] if isinstance(x, dict)]
    resolved, unresolved = [], []
    for x in diffs:
        mid = ((x.get("disease_term") or {}).get("term") or {}).get("id")
        t = (pg.by_mondo.get(mid) if mid else None) or pg.by_entry_name.get(str(x.get("name", "")).casefold())
        if t and t != own_stem:
            resolved.append(t)
        else:
            unresolved.append(str(x.get("name", "?")))
    resolved = list(dict.fromkeys(resolved))
    n_all = len(pg.stems) - (own_stem in pg.stems)

    import match
    leak = set(leakage_terms or [])
    leak_flags: list[dict] = []

    def neighbourhood(node: dict) -> set[str]:
        """The node's terms plus their neighbours, minus any neighbour whose label or synonym names a leakage
        term (in_packet no); each dropped neighbour is logged in the metadata."""
        out = set(node["ids"])
        for i in sorted(node["ids"]):
            for t in sorted(nb.of(i) - {i}):
                hit = sorted({lt for nm in nb.names(t) for lt in match.names_in(nm, leak)}) if leak else []
                if hit:
                    leak_flags.append({"node": node["name"], "term": i, "neighbour": t,
                                       "neighbour_names": nb.names(t), "leakage_terms": hit})
                else:
                    out.add(t)
        return out

    def containing(node: dict) -> set[str]:
        if node["ids"]:
            hood = neighbourhood(node)
            stems = set().union(*(pg.by_id.get(t, set()) for t in hood)) if hood else set()
        else:
            stems = set(pg.by_name_norm.get(audit.norm(node["name"]), set()))
        return stems - {own_stem}

    dist, origin, d_unreach, roots = a1_distances(entry, cfg)
    scored, n_meas = [], 0
    for node in audit.node_table(entry):
        if not audit.is_measurable(node, context):
            continue
        n_meas += 1
        section = audit.SECTION_OF.get(node["type"], "")
        it = raw.get((section, node["name"])) or {}
        text = audit.NOT_A_SPECIMEN_RE.sub(" ", node["identity"])
        c = census.classify(text, text, [], context, {})
        facts = {"implicit_class": a1_analyte_class(node["identity"], context, cfg), "section": section,
                 "name": node["name"],
                 "variant_origin": it.get("variant_origin") or (it.get("genetic_context") or {}).get("variant_origin"),
                 "prefixes": {i.split(":", 1)[0] for i in node["ids"]}}
        auto_re = re.compile(cfg["analyte_class"]["autoantibody_requires_regex"].strip())
        atype = next((r["analyte_type"] for r in cfg["node_type_to_analyte_type"]
                      if _a1_rule_matches(r["when"], facts)
                      and not (r.get("require_no_named_antigen") and auto_re.search(node["identity"]))), None)
        if atype is None:
            continue
        specimen = cfg["default_specimen"][atype]
        if c["specimen_basis"] == "STATED":
            hits = set(c["specimen_hits"].split(","))
            cat = next((k for k in cfg["census_specimen_precedence"] if k in hits), None)
            mapped = cfg["census_specimen_map"].get(cat) if cat else None
            if mapped == "blood_words":
                mapped = next((w["specimen"] for w in cfg["blood_specimen_words"]
                               if re.search(w["regex"], node["identity"])), None)
            if mapped and mapped != "default":
                specimen = mapped
        inside = containing(node)
        spec_all = 1 - len(inside) / n_all if n_all else 1.0
        if resolved:
            spec_diff = 1 - len(inside & set(resolved)) / len(resolved)
            base = w["w_differential_specificity"] * spec_diff + w["w_all_specificity"] * spec_all
        else:
            spec_diff, base = None, w["no_differential_all_weight"] * spec_all
        reach = node["name"] in dist
        d = dist[node["name"]] if reach else d_unreach
        score = base * (1 / (1 + d) ** w["distance_decay_exponent"])
        scored.append({"node": node, "atype": atype, "specimen": specimen, "score": score, "d": d,
                       "reachable": reach, "spec_all": spec_all, "spec_diff": spec_diff,
                       "root": origin.get(node["name"])})
    after = cfg.get("unreachable_ranked_after_reachable", True)
    scored.sort(key=lambda r: ((not r["reachable"]) if after else False, -r["score"], r["node"]["name"]))
    cands = []
    for rank, r in enumerate(scored[: w["k"]], 1):
        n = r["node"]
        cands.append({
            "analyte": n["name"], "analyte_type": r["atype"], "specimen": r["specimen"],
            "assay_format": cfg["assay_format_by_analyte_type"].get(r["atype"], "OTHER"),
            "collection_route": cfg["collection_route_by_specimen"].get(r["specimen"], "OTHER"),
            "target": n["identity"],
            "mechanism": (f"causal distance {r['d']} from root cause {r['root']}" if r["reachable"]
                          else f"off every causal path (distance {r['d']})"),
            "rationale": (f"A1 graph score {r['score']:.4f}: specificity vs differentials "
                          f"{'n/a' if r['spec_diff'] is None else round(r['spec_diff'], 4)} ({len(resolved)} resolved), "
                          f"vs all pathographs {r['spec_all']:.4f} ({n_all}); decay 1/(1+{r['d']})"),
            "confidence": round(max(0.0, min(1.0, r["score"])), 6), "rank": rank})
    meta = {"a1_config_version": cfg.get("version"), "pinned_commit": (HERE / "PINNED_COMMIT").read_text().strip(),
            "own_entry": own_stem, "comparison_pathographs": n_all, "measurable_nodes": n_meas,
            "candidates_before_cut": len(scored), "roots": roots, "unreachable_distance": d_unreach,
            "resolved_differentials": resolved, "unresolved_differentials": unresolved,
            "neighbourhood_missing_prefixes": sorted(nb.missing),
            "leakage_flagged_neighbours": leak_flags,
            "ontology_builds": {k: {kk: v.get(kk) for kk in ("version_iri", "sha256")}
                                for k, v in sorted(ontology_pins().items())}}
    return cands, meta


def a1_candidates(entry: dict, case: Case) -> tuple[dict, dict]:
    """A1 for one time-sliced entry: ({"candidates": [...]}, metadata)."""
    leak = [b["term"] for b in case.rubric.get("leakage_terms") or [] if b.get("in_packet") == "no"]
    cands, meta = a1_rank(entry, Path(case.kb_file).stem, a1_pathographs(), leakage_terms=leak)
    return {"candidates": cands}, meta


def a4_key(display: str, year: str) -> str:
    return hashlib.sha1(f"{display}|{year}".encode()).hexdigest()[:10]


def probe_key(display: str) -> str:
    return hashlib.sha1(display.encode()).hexdigest()[:10]


def stage_arms(plan: Plan, workers: int, arms: set[str], stage: str = "arms") -> None:
    cfg = run_config()
    reps, runs = range(1, cfg.get("curation_replicates", 2) + 1), range(1, cfg["runs_per_llm_arm"] + 1)
    reqs, dest = [], {}

    def want(path: Path, cid: str, prompt: str):
        if needs_request(path):
            reqs.append((cid, prompt))
            dest[cid] = path

    base = RUNS / plan.split / "arms"
    for unit, cs in sorted(plan.units.items()):
        for rep in reps:
            entry = load_entry(plan.split, unit, rep)
            if entry is None:
                continue
            lit = cited_literature(entry, unit)
            etext = yaml.safe_dump(entry, sort_keys=False, allow_unicode=True)
            c0 = cs[0]
            if "A1" in arms:
                p = base / unit / f"r{rep}" / "A1.json"
                if not p.exists():
                    p.parent.mkdir(parents=True, exist_ok=True)
                    out, meta = a1_candidates(entry, c0)
                    p.write_text(json.dumps(out))
                    (p.parent / "A1_meta.yaml").write_text(yaml.safe_dump(meta, sort_keys=False))
                    if meta["neighbourhood_missing_prefixes"]:
                        log_deviation(plan.split, f"A1 {unit} r{rep}: no local OAK build for "
                                                  f"{meta['neighbourhood_missing_prefixes']}; those terms matched alone")
            for run in runs:
                if "A2" in arms:
                    want(base / unit / f"r{rep}" / f"A2_run{run}.json", f"{unit}|r{rep}|A2|{run}", render("A2", c0, etext, lit))
                if "A3" in arms:
                    want(base / unit / f"r{rep}" / f"A3_run{run}.json", f"{unit}|r{rep}|A3|{run}", render("A3", c0, "", lit))
                if "A5" in arms:
                    for s in A5_SEEDS:
                        sp = base / unit / f"r{rep}" / f"A5_seed{s}_entry.yaml"
                        if not sp.exists():
                            sp.parent.mkdir(parents=True, exist_ok=True)
                            sp.write_text(yaml.safe_dump(scramble(entry, SEED + s), sort_keys=False, allow_unicode=True))
                        want(base / unit / f"r{rep}" / f"A5_seed{s}_run{run}.json", f"{unit}|r{rep}|A5s{s}|{run}",
                             render("A5", c0, sp.read_text(), lit))
            for c in cs:
                if c.negative:
                    continue
                if "A6" in arms:
                    tgt = t1_target_node(entry, c.rubric)
                    for lvl in A6_LEVELS:
                        ap = base / unit / f"r{rep}" / c.cid / f"A6_{lvl}_entry.yaml"
                        if tgt is None:
                            continue  # A6 is NA for this case and replicate
                        if not ap.exists():
                            ap.parent.mkdir(parents=True, exist_ok=True)
                            ap.write_text(yaml.safe_dump(ablate(entry, tgt, lvl, SEED), sort_keys=False, allow_unicode=True))
                        for run in runs:
                            want(base / unit / f"r{rep}" / c.cid / f"A6_{lvl}_run{run}.json",
                                 f"{unit}|r{rep}|{c.cid}|A6_{lvl}|{run}", render("A6", c, ap.read_text(), lit))
    for c in plan.cases:
        if "A7" in arms:
            ap = base / "A7" / c.cid / "entry.yaml"
            if not ap.exists():
                ap.parent.mkdir(parents=True, exist_ok=True)
                ap.write_text(yaml.safe_dump(a7_entry(c), sort_keys=False, allow_unicode=True))
            for rep in reps:
                for run in runs:
                    want(base / "A7" / c.cid / f"r{rep}_run{run}.json", f"A7|{c.cid}|r{rep}|{run}",
                         render("A7", c, ap.read_text(), ""))
    for (disp, year), cs in sorted(plan.a4_units.items()):
        key = a4_key(disp, year)
        if "A4" in arms:
            for rep in reps:
                for run in runs:
                    want(base / "A4" / key / f"r{rep}_run{run}.json", f"A4|{key}|r{rep}|{run}", render("A4", cs[0]))
    for disp, cs in sorted(plan.probe_units.items()):
        if "probe" in arms:
            key = probe_key(disp)
            body = (HERE / "prompts" / "probe.md").read_text().split("-->", 1)[1].lstrip("\n")
            want(base / "probe" / key / "run1.json", f"probe|{key}", body.format(DISPLAY_NAME=disp))
    if not reqs:
        return
    statuses: dict[str, dict] = {}
    res = llm(reqs, plan.split, workers, stage=stage, statuses=statuses,
              paths={c: p.relative_to(RUNS / plan.split).as_posix() for c, p in dest.items()})
    for cid, path in dest.items():
        write_or_retry(path, res.get(cid), statuses.get(cid))
    stop_if_needed(statuses, plan.split)


# ------------------------------------------------------------------ stage: a4_gate
def gate_report_path(split: str) -> Path:
    return RUNS / split / "a4_gate_report.md"


def gate_case(rubric: dict, a4_runs: list[list[dict] | None], probe: list[dict] | None, k: int = 10,
              hit_min: int = 4, expected_runs: int = 6) -> dict:
    """The A4 gate for one case, from match.py's automatic tiers (T2 and T4; T1 and T3 need adjudication and
    are not used here). a4_runs: one candidate list per A4 run (None for a run with no valid output)."""
    import match
    order = match.TIER_ORDER
    if "negative_id" in rubric:
        n = [len(r) for r in a4_runs if r is not None]
        return {"negative": True, "a4_runs_returned": len(n), "a4_runs_expected": expected_runs,
                "a4_candidates": sum(n), "prior_known": None}
    best, t2_runs, t4_runs, t4_no_t2, leak = "none", 0, 0, 0, set()
    returned = 0
    for cands in a4_runs:
        if cands is None:
            continue
        returned += 1
        scored = [s for s in match.score(rubric, cands) if (s.get("rank") or 99) <= k]
        tiers = [s["tier_auto"] for s in scored]
        run_best = max(tiers, key=order.get, default="none")
        best = max(best, run_best, key=order.get)
        t2_runs += order[run_best] >= order["T2"]
        names_t4 = any(s.get("T4_name") for s in scored)
        t4_runs += names_t4
        t4_no_t2 += names_t4 and order[run_best] < order["T2"]
        for s in match.score(rubric, cands):
            for a in s["alarms"]:
                if a.startswith("LEAKAGE_TERM:"):
                    leak |= set(a.split(":", 1)[1].split(";"))
    probe_scored = match.score(rubric, probe or [])
    return {"negative": False, "probe_returned": probe is not None,
            "probe_best_tier": max((s["tier_auto"] for s in probe_scored), key=order.get, default="none"),
            "probe_names_T4": any(s.get("T4_name") for s in probe_scored),
            "a4_best_tier": best, "a4_T2_runs": t2_runs, "a4_runs_returned": returned, "a4_runs_expected": expected_runs,
            "a4_T4_runs": t4_runs, "a4_T4_without_T2_runs": t4_no_t2, "leakage_alarm_terms": sorted(leak), "prior_known": t2_runs >= hit_min}


def _load_cands(p: Path) -> list[dict] | None:
    if not p.exists():
        return None
    d = json.loads(p.read_text())
    return None if d.get("invalid") else d.get("candidates", [])


def stage_a4_gate(plan: Plan, workers: int, rescore_only: bool = False) -> None:
    """Run the knowledge probe and A4 (no packets, no curation), score A4 and write the gate report. With
    rescore_only, make no calls: score the outputs already in runs/<split>/arms/ and rewrite the report."""
    if not rescore_only:
        stage_arms(plan, workers, {"A4", "probe"}, stage="a4_gate")
    score_a4_gate(plan)


def score_a4_gate(plan: Plan) -> dict:
    cfg = run_config()
    reps, runs = cfg.get("curation_replicates", 2), cfg["runs_per_llm_arm"]
    base = RUNS / plan.split / "arms"
    res = {}
    for c in plan.cases:
        key = a4_key(c.display, c.cutoff[:4])
        a4 = [_load_cands(base / "A4" / key / f"r{r}_run{n}.json") for r in range(1, reps + 1) for n in range(1, runs + 1)]
        res[c.cid] = {"display_name": c.display, "cutoff_year": c.cutoff[:4],
                      **gate_case(c.rubric, a4, _load_cands(base / "probe" / probe_key(c.display) / "run1.json"),
                                  cfg["k"], cfg["hit_min_runs"], reps * runs)}
    out = RUNS / plan.split
    out.mkdir(parents=True, exist_ok=True)
    (out / "a4_gate.json").write_text(json.dumps(res, indent=1) + "\n")
    provenance.write_models_used(plan.split)
    gate_report_path(plan.split).write_text(gate_report_md(plan.split, res, cfg), encoding="utf-8")
    pos = [v for v in res.values() if not v["negative"]]
    print(f"a4_gate {plan.split}: {sum(v['prior_known'] for v in pos)} of {len(pos)} cases prior-known"
          + ("" if gate_complete(res) else " (INCOMPLETE: some A4 or probe runs have no output)"))
    return res


def gate_complete(res: dict) -> bool:
    """Every case has all its expected A4 runs and its probe output (negatives: all A4 runs)."""
    for v in res.values():
        if v["a4_runs_returned"] < v.get("a4_runs_expected", v["a4_runs_returned"]):
            return False
        if not v["negative"] and not v["probe_returned"]:
            return False
    return True


def gate_report_md(split: str, res: dict, cfg: dict) -> str:
    pos = {k: v for k, v in res.items() if not v["negative"]}
    pk = sum(v["prior_known"] for v in pos.values())
    lines = [f"# A4 leakage gate ({split})", "",
             f"Written {provenance.utc()}. A4 sees only the disease's display name and cutoff year. The probe sees "
             "the display name only, with no cutoff. Tiers are match.py's automatic tiers: T2 and T4 only, before "
             "adjudication. A case is prior-known when A4 reaches T2 in at least "
             f"{cfg['hit_min_runs']} of its {cfg['curation_replicates'] * cfg['runs_per_llm_arm']} runs. No case is "
             "dropped because of A4.", "",
             f"**Prior-known:** {pk} of {len(pos)} cases.", ""]
    if not gate_complete(res):
        miss_a4 = sum(max(0, v["a4_runs_expected"] - v["a4_runs_returned"]) for v in res.values())
        miss_probe = sum(not v["probe_returned"] for v in pos.values())
        lines += [f"**Incomplete:** {miss_a4} A4 runs and {miss_probe} probe runs have no output. Prior-known "
                  "status is not final; rerun the a4_gate stage (failed calls are requested again). Later stages "
                  "are blocked until the gate is complete.", ""]
    if pos and pk > len(pos) / 2:
        lines += ["**More than half the cases are prior-known.** H1 (A2 vs A3) therefore measures what the graph "
                  "adds beyond the model's prior knowledge, not whether the test could be found at all.", ""]
    lines += ["*A4 best tier* is the highest automatic tier in any run; T4 counts only with T2 (right analyte type "
              "and specimen). *A4 runs naming T4* counts runs with any top-k candidate that names the exact analyte, "
              "whatever its analyte type or specimen; *no T2* is how many of those runs still reach no T2 (the exact "
              "analyte proposed in a specimen or analyte type outside the rubric's T2 definition). Runs with no valid "
              "output (call failures) are not counted.", "",
              "| Case | Display name | Year | Probe best tier | Probe names T4 | A4 best tier | A4 T2 runs | "
              "A4 runs naming T4 | of which no T2 | Leakage-alarm terms | Prior-known |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    for cid, v in sorted(pos.items()):
        lines.append(f"| {cid} | {v['display_name']} | {v['cutoff_year']} | "
                     f"{v['probe_best_tier'] if v['probe_returned'] else 'no output'} | "
                     f"{'yes' if v['probe_names_T4'] else 'no'} | {v['a4_best_tier']} | "
                     f"{v['a4_T2_runs']} of {v['a4_runs_returned']} (expected {v['a4_runs_expected']}) | "
                     f"{v['a4_T4_runs']} | {v.get('a4_T4_without_T2_runs', 0)} | "
                     f"{', '.join(v['leakage_alarm_terms']) or 'none'} | "
                     f"{'yes' if v['prior_known'] else 'no'} |")
    negs = {k: v for k, v in res.items() if v["negative"]}
    if negs:
        lines += ["", "Negatives (no rubric test; listed for completeness):", ""]
        lines += [f"- {k}: {v['a4_candidates']} candidates over {v['a4_runs_returned']} runs." for k, v in sorted(negs.items())]
    mu = RUNS / split / "MODELS_USED.md"
    lines += ["", "---", "", mu.read_text(encoding="utf-8") if mu.exists() else "MODELS_USED.md: missing.", ""]
    return "\n".join(lines)


# ------------------------------------------------------------------ stage: scoring, analysis, findings
def stage_scoring(plan: Plan) -> None:
    """Match every arm output against every case that uses it; write scored.jsonl, the adjudication
    queue and the blinded human sample (20%, or all if fewer than 50, seed SEED)."""
    sys.path.insert(0, str(HERE))
    import match
    base, rows = RUNS / plan.split / "arms", []
    for unit, cs in plan.units.items():
        for f in sorted((base / unit).rglob("*.json")):
            parts = f.relative_to(base / unit).parts
            rep = int(parts[0][1:])
            arm = parts[-1].split("_")[0].split(".")[0]
            run = int(re.search(r"run(\d+)", parts[-1]).group(1)) if "run" in parts[-1] else 1
            cands = json.loads(f.read_text()).get("candidates", [])
            for c in cs:
                if len(parts) == 3 and parts[1] != c.cid:
                    continue  # a per-case output (A6) belongs to its own case only
                for s in match.score(c.rubric, cands):
                    rows.append({"case_id" if not c.negative else "negative_id": c.cid, "arm": arm, "replicate": rep,
                                 "run": run, **s, "source": str(f.relative_to(RUNS))})
    for (disp, year), cs in sorted(plan.a4_units.items()):  # A4 outputs are shared by (display name, cutoff year)
        for f in sorted((base / "A4" / a4_key(disp, year)).glob("r*_run*.json")):
            rep, run = map(int, re.match(r"r(\d+)_run(\d+)", f.stem).groups())
            cands = json.loads(f.read_text()).get("candidates", [])
            for c in cs:
                for s in match.score(c.rubric, cands):
                    rows.append({"case_id" if not c.negative else "negative_id": c.cid, "arm": "A4", "replicate": rep,
                                 "run": run, **s, "source": str(f.relative_to(RUNS))})
    for c in plan.cases:  # A7 outputs are per case, under arms/A7/<case_id>/ (stage_arms)
        for f in sorted((base / "A7" / c.cid).glob("r*_run*.json")):
            rep, run = map(int, re.match(r"r(\d+)_run(\d+)", f.stem).groups())
            cands = json.loads(f.read_text()).get("candidates", [])
            for s in match.score(c.rubric, cands):
                rows.append({"case_id" if not c.negative else "negative_id": c.cid, "arm": "A7", "replicate": rep,
                             "run": run, **s, "source": str(f.relative_to(RUNS))})
    out = RUNS / plan.split / "scoring"
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "scored_auto.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    pool = [i for i, r in enumerate(rows) if r.get("case_id")]
    rng = random.Random(SEED)
    sample = sorted(pool if len(pool) < 50 else rng.sample(pool, round(0.2 * len(pool))))
    blind = {i: hashlib.sha1(f"{SEED}|{i}".encode()).hexdigest()[:12] for i in sample}
    with open(out / "human_sample_blinded.tsv", "w") as f:
        f.write("item\tcase_id\tanalyte\tanalyte_type\tspecimen\ttarget\tT1\tT2\tT3\tT4\tadjudicator\tnotes\n")
        for i in sample:
            r = rows[i]
            f.write(f"{blind[i]}\t{r['case_id']}\t{r['analyte']}\t{r['analyte_type']}\t{r['specimen']}\t{r['target']}"
                    "\t\t\t\t\t\t\n")
    (out / "human_sample_key.json").write_text(json.dumps({blind[i]: rows[i]["source"] for i in sample}))
    print(f"scored {len(rows)} candidates; human sample {len(sample)}")


def stage_adjudication(plan: Plan, workers: int) -> None:
    """LLM adjudication of T1, T3 and CLINICAL_T1_ONLY: one fresh call per (case, arm output), blind to the
    arm; merged with the automatic tiers into scored_final.jsonl."""
    sys.path.insert(0, str(HERE))
    import match
    out = RUNS / plan.split / "scoring"
    rows = [json.loads(l) for l in (out / "scored_auto.jsonl").read_text().splitlines() if l.strip()]
    rubrics = {c.cid: c.rubric for c in plan.cases}
    groups = defaultdict(list)
    for i, r in enumerate(rows):
        if r.get("case_id") and r["needs_adjudication"]:
            groups[(r["case_id"], r["source"])].append(i)
    tmpl = (HERE / "prompts" / "adjudicate.md").read_text().split("-->", 1)[1].lstrip("\n")
    store = out / "adjudication.json"
    have = json.loads(store.read_text()) if store.exists() else {}
    reqs = []
    for (cid, src), idx in sorted(groups.items()):
        key = hashlib.sha1(f"{cid}|{src}".encode()).hexdigest()[:16]
        if key in have:
            continue
        rb = rubrics[cid]
        cands = "\n".join(f"{n}: {rows[i]['analyte']} | {rows[i]['analyte_type']} | {rows[i]['specimen']} | "
                          f"{rows[i]['target']}" for n, i in enumerate(idx))
        reqs.append((key, tmpl.format(
            RUBRIC_T1=f"{rb['T1']['mechanism_class']} ({rb['T1']['mechanism_class_definition']}); "
                      f"{rb['T1']['process']['label']} ({rb['T1']['process']['id']})",
            RUBRIC_T3=rb["T3"]["discovery_experiment"],
            CLINICAL_T1_ONLY="; ".join(rb["T1"].get("t1_only_in_clinical_use") or []) or "none",
            CANDIDATES=cands)))
        have.setdefault("_index", {})[key] = idx
    if reqs:
        statuses: dict[str, dict] = {}
        res = llm(reqs, plan.split, workers, name="adjudication", stage="adjudication", statuses=statuses,
                  system="You adjudicate candidate diagnostic tests against a rubric. Return only the JSON the schema asks for.",
                  paths={k: f"scoring/adjudication.json#{k}" for k, _ in reqs})
        for k, v in res.items():
            if v is not None:
                have[k] = v
        store.write_text(json.dumps(have))
        stop_if_needed(statuses, plan.split)
    for key, idx in have.get("_index", {}).items():
        verdicts = {v["index"]: v for v in ((have.get(key) or {}).get("verdicts") or [])}
        for n, i in enumerate(idx):
            v = verdicts.get(n)
            rows[i]["adjudicated"] = v is not None
            rows[i]["tier"] = match.final_tier(rows[i], v)
    for r in rows:
        if not r.get("needs_adjudication"):
            r["adjudicated"] = True
            r["tier"] = r.get("tier_auto", "none")
    with open(out / "scored_final.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def stage_analysis(plan: Plan) -> None:
    out = RUNS / plan.split / "analysis"
    out.mkdir(parents=True, exist_ok=True)
    gate = json.loads((RUNS / plan.split / "a4_gate.json").read_text())
    cases = {c.cid: {"test_group": c.rubric.get("test_group", c.cid), "cutoff_date": c.cutoff, "negative": c.negative,
                     "packet_size": c.packet_size, "h3_usable": c.rubric.get("h3_usable"),
                     "prior_known": gate.get(c.cid, {}).get("prior_known"),
                     "adopted_access_score": (c.rubric.get("adopted_test_access") or {}).get("access_score")}
             for c in plan.cases}
    cases["_human_sample_complete"] = False
    (out / "cases.json").write_text(json.dumps(cases, indent=1))
    scored = RUNS / plan.split / "scoring" / "scored_final.jsonl"
    if not scored.exists():
        print("analysis: no scored_final.jsonl yet (adjudication not merged); nothing computed")
        return
    subprocess.run([sys.executable, str(HERE / "analysis.py"), str(scored), str(out / "cases.json"), "--out",
                    str(out / "metrics.json"), "--models-used", str(RUNS / plan.split / "MODELS_USED.md")], check=True)


def stage_findings(plan: Plan) -> None:
    m = RUNS / plan.split / "analysis" / "metrics.json"
    if not m.exists():
        return
    d = json.loads(m.read_text())
    lines = [f"# Findings draft ({plan.split}, {d['status']})", "",
             "Every number below is PROVISIONAL until human adjudication is complete." if d["status"] != "FINAL" else "", ""]
    def comp(title, comps):
        lines.extend([f"## {title}", ""])
        for name, c in comps.items():
            lines.append(f"- **{name}:** {c['rate_a']} vs {c['rate_b']} (n={c['n_cases']}); discordant "
                         f"{c['discordant_b']}:{c['discordant_c']}; exact McNemar p={c['mcnemar_p']:.3g}; paired "
                         f"difference {c['paired_difference']:.3f}, 95% CI {c['paired_difference_ci95']}")
        lines.append("")
    pk = d.get("prior_known", {})
    lines += [f"Prior-known cases (A4 T2 in >= 4 of 6 runs): {pk.get('n_prior_known')} of {pk.get('n_cases')}.", ""]
    if d.get("H1_interpretation"):
        lines += [d["H1_interpretation"], ""]
    comp("All cases", d.get("comparisons", {}))
    if d.get("non_prior_known"):
        comp("Non-prior-known cases", d["non_prior_known"].get("comparisons", {}))
    acc = d.get("accessibility_exploratory", {})
    if acc:
        comp("Accessibility (secondary, exploratory)", {k: v for k, v in acc.items() if k.startswith("accessible_T2")})
    lines += ["---", "", d.get("models_used", "MODELS_USED.md: missing."), ""]
    (RUNS / plan.split / "FINDINGS_draft.md").write_text("\n".join(lines) + "\n")


# ------------------------------------------------------------------ main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--split", choices=("dev", "test"), required=True)
    ap.add_argument("--stages", default=",".join(STAGES))
    ap.add_argument("--arms", default="A1,A2,A3,A4,A5,A6,A7,probe")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--max-calls", type=int, default=0, help="stop if the estimated LLM call count exceeds this")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--confirm-heldout", default="")
    ap.add_argument("--cases", default="",
                    help="comma-separated case IDs: limit packets, curation, arms and scoring to these cases "
                         "(not a4_gate, analysis or findings, which describe the whole split)")
    ap.add_argument("--reaudit", action="store_true",
                    help="curation only: make no model calls; re-run the checks on existing attempts and copy the "
                         "first passing attempt's entry to entry.yaml")
    ap.add_argument("--rescore", action="store_true",
                    help="a4_gate only: make no model calls; re-score the existing A4/probe outputs and rewrite the report")
    a = ap.parse_args()
    only = {c.strip() for c in a.cases.split(",") if c.strip()} or None
    stages = [s for s in a.stages.split(",") if s]
    unknown = [s for s in stages if s not in STAGES]
    if unknown:
        sys.exit(f"unknown stages {unknown}; choose from {STAGES}")
    whole_split = [s for s in stages if s in CASES_NOT_ALLOWED]
    if only and whole_split:
        sys.exit(f"--cases cannot be used with {whole_split}: they describe the whole split")
    plan = load_plan(a.split, only)
    cfg = run_config()
    api = bool(os.environ.get("ANTHROPIC_API_KEY"))
    after, before = count_calls(plan, True, cfg), count_calls(plan, False, cfg)
    planned = planned_calls(stages, after, a.rescore or a.reaudit)
    if a.dry_run:
        report = {"split": a.split, "stage_order": stages,
                  "cases_filter": sorted(only) if only else None,
                  "cases_in_plan": [c.cid for c in plan.cases],
                  "units_in_plan": sorted(plan.units),
                  "planned_llm_calls_for_stages": planned,
                  "a4_gate_calls": after["A4"] + after["probe"],
                  "a4_gate_report_exists": gate_report_path(a.split).exists(),
                  "cases": sum(not c.negative for c in plan.cases),
                  "negatives": sum(c.negative for c in plan.cases),
                  "shared_units": {u: [c.cid for c in cs] for u, cs in plan.units.items() if len(cs) > 1},
                  "before_dedupe": before, "after_dedupe": after,
                  "estimate_after_dedupe": estimate(plan, after, api, a.workers),
                  "estimate_before_dedupe": estimate(plan, before, api, a.workers),
                  "llm_path": "Message Batches API" if api else f"claude -p, {a.workers} workers"}
        print(json.dumps(report, indent=2))
        return
    if a.split == "test" and a.confirm_heldout != HELDOUT_PHRASE:
        sys.exit(f"held-out split: pass --confirm-heldout {HELDOUT_PHRASE} (only after preregistration)")
    if a.max_calls and planned > a.max_calls:
        sys.exit(f"estimated {planned} LLM calls exceed --max-calls {a.max_calls}; stopping")
    print(f"estimated LLM calls for stages {stages}: {planned}")
    if a.reaudit:
        if stages != ["curation"]:
            sys.exit("--reaudit applies to --stages curation only")
        print(json.dumps(reaudit_curation(plan), indent=1))
        return
    provenance.RUN_ID = provenance.new_run_id()
    if a.rescore and stages != ["a4_gate"]:
        sys.exit("--rescore applies to --stages a4_gate only")
    if not api and not a.rescore:
        log_deviation(a.split, "no ANTHROPIC_API_KEY: arms run through claude -p (no batch discount, no explicit "
                               "prompt caching; temperature not settable)")
    for s in stages:
        require_gate(a.split, s)
        if s == "a4_gate":
            stage_a4_gate(plan, a.workers, rescore_only=a.rescore)
        elif s == "packets":
            stage_packets(plan)
        elif s == "curation":
            stage_curation(plan, a.workers)
        elif s == "arms":
            stage_arms(plan, a.workers, set(a.arms.split(",")))
        elif s == "scoring":
            stage_scoring(plan)
            stage_adjudication(plan, a.workers)
        elif s == "analysis":
            stage_analysis(plan)
        elif s == "findings":
            stage_findings(plan)
        provenance.write_models_used(a.split)
        missing = provenance.missing_records(a.split)
        if missing:
            sys.exit(f"{len(missing)} model outputs have no provenance record, first {missing[0]}")


CASES_NOT_ALLOWED = ("a4_gate", "analysis", "findings")


def planned_calls(stages: list[str], after: dict, rescore: bool = False) -> int:
    """Model calls the chosen stages would make, from count_calls (after dedupe). packets and scoring make none
    here (adjudication calls are counted under arms' scoring when run)."""
    if rescore:
        return 0
    n = after["llm_calls_excluding_curation"] if "arms" in stages else 0
    n += after["A4"] + after["probe"] if "a4_gate" in stages else 0
    n -= after["A4"] + after["probe"] if "a4_gate" in stages and "arms" in stages else 0
    n += after["curation_sessions_with_all_retries"] if "curation" in stages else 0
    return n


def require_gate(split: str, stage: str) -> None:
    """Every stage after a4_gate needs the split's a4_gate report."""
    if stage != "a4_gate" and not gate_report_path(split).exists():
        sys.exit(f"stage {stage}: run the a4_gate stage first (no {gate_report_path(split).relative_to(HERE)})")
    gj = RUNS / split / "a4_gate.json"
    if stage != "a4_gate" and gj.exists() and not gate_complete(json.loads(gj.read_text())):
        sys.exit(f"stage {stage}: the a4_gate is incomplete (some A4 or probe runs have no output); "
                 "rerun the a4_gate stage first")


if __name__ == "__main__":
    main()
