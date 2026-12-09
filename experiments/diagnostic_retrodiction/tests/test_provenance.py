"""Provenance: every model output under runs/<split>/ must have a provenance record (no model calls here)."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import provenance  # noqa: E402


@pytest.mark.parametrize("split", ["dev", "test"])
def test_every_committed_or_local_output_has_a_provenance_record(split):
    """Fails if any model output in this checkout's runs/<split>/ lacks a provenance record."""
    missing = provenance.missing_records(split)
    assert not missing, f"{len(missing)} outputs without provenance, e.g. {missing[:3]}"


def _fake_run(tmp_path):
    base = tmp_path / "dev"
    for rel in ("arms/u1/r1/A2_run1.json", "arms/A4/k/r1_run1.json", "arms/probe/p/run1.json"):
        (base / rel).parent.mkdir(parents=True, exist_ok=True)
        (base / rel).write_text('{"candidates": []}')
    (base / "arms/u1/r1/A1.json").write_text('{"candidates": []}')  # graph-only, no model
    (base / "arms/u1/r1/A5_seed1_entry.yaml").write_text("name: x\n")
    t = base / "curation/u1/r1/attempt1/transcript.jsonl"
    t.parent.mkdir(parents=True)
    t.write_text("")
    (base / "scoring").mkdir()
    (base / "scoring/adjudication.json").write_text(json.dumps({"_index": {}, "abc": {"verdicts": []}}))
    return base


def test_missing_records_lists_unrecorded_model_outputs(tmp_path):
    base = _fake_run(tmp_path)
    outs = provenance.model_outputs("dev", tmp_path)
    assert set(outs) == {"arms/u1/r1/A2_run1.json", "arms/A4/k/r1_run1.json", "arms/probe/p/run1.json",
                         "curation/u1/r1/attempt1/transcript.jsonl", "scoring/adjudication.json#abc"}
    with open(base / "provenance.jsonl", "w") as f:
        for o in outs[:-1]:
            f.write(json.dumps({"output_path": o}) + "\n")
    assert provenance.missing_records("dev", tmp_path) == outs[-1:]


def test_record_has_required_fields_and_never_logs_keys(tmp_path, monkeypatch):
    monkeypatch.setattr(provenance, "RUNS", tmp_path)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-ant-api03-SECRETSECRETSECRET")
    monkeypatch.setenv("NCBI_API_KEY", "ncbi0123456789abcdef")
    provenance.record("dev", stage="arms", path="claude -p (json)", custom_id="u|r1|A2|1", attempt=1,
                      output_path="arms/u/r1/A2_run1.json", model_requested="claude-opus-5-5",
                      model_returned=["claude-opus-5-5"], claude_cli_version="2.1.340 (Claude Code)",
                      settings={"note": "leak sk-ant-api03-SECRETSECRETSECRET and ncbi0123456789abcdef"},
                      **provenance.input_hashes("sys", "prompt"), tokens={"input_tokens": 10, "output_tokens": 2},
                      request_id="s1", started_utc="2026-12-09T00:00:00+00:00", ended_utc="2026-12-09T00:00:01+00:00",
                      status="ok")
    text = (tmp_path / "dev" / "provenance.jsonl").read_text()
    assert "SECRET" not in text and "ncbi0123456789abcdef" not in text
    rec = json.loads(text)
    for k in ("provider", "model_requested", "model_returned", "claude_cli_version", "settings", "input_sha256",
              "tokens", "request_id", "started_utc", "ended_utc", "status", "git_sha", "run_config_sha256"):
        assert k in rec, k
    md = provenance.models_used_md("dev", tmp_path)
    assert "claude-opus-5-5" in md and "| arms | claude -p (json) |" in md


def test_cli_meta_reads_json_and_stream_json():
    single = json.dumps({"type": "result", "is_error": False, "session_id": "abc", "usage": {"input_tokens": 3},
                         "modelUsage": {"claude-opus-5-5": {}}})
    m = provenance.cli_meta(single)
    assert m["model_returned"] == ["claude-opus-5-5"] and m["request_id"] == "abc" and not m["is_error"]
    stream = "\n".join([json.dumps({"type": "system", "subtype": "init", "model": "claude-opus-5-5",
                                    "session_id": "s2"}), single])
    assert provenance.cli_meta(stream)["model_returned"] == ["claude-opus-5-5"]


def test_cli_calls_carry_run_config_effort(monkeypatch):
    """Every arm/probe/A4/adjudication `claude -p` call passes RUN_CONFIG effort by flag, env and settings."""
    import types

    import run_all
    seen = {}

    def fake_run(args, **kw):
        from pathlib import Path as P
        seen["args"], seen["env"], seen["cwd"] = args, kw.get("env") or {}, kw.get("cwd")
        seen["cwd_empty"] = not any(P(kw["cwd"]).iterdir())
        init = json.dumps({"type": "system", "subtype": "init", "cwd": kw["cwd"], "tools": ["StructuredOutput"],
                           "mcp_servers": [], "skills": [], "slash_commands": [], "plugins": [], "agents": [],
                           "model": "claude-opus-5-5"})
        out = json.dumps({"type": "result", "is_error": False, "session_id": "s", "modelUsage": {"claude-opus-5-5": {}},
                          "structured_output": {"candidates": []}})
        return types.SimpleNamespace(stdout=init + "\n" + out, stderr="", returncode=0)
    monkeypatch.setattr(run_all.subprocess, "run", fake_run)
    monkeypatch.setenv("CLAUDE_CODE_EFFORT_LEVEL", "low")  # a stray shell value must not win
    effort = run_all.run_config()["effort"]
    out, meta = run_all.call_cli("prompt", "system")
    a = seen["args"]
    assert out == {"candidates": []} and "error_class" not in meta
    assert a[a.index("--effort") + 1] == effort
    assert json.loads(a[a.index("--settings") + 1]) == {"effortLevel": effort}
    assert seen["env"]["CLAUDE_CODE_EFFORT_LEVEL"] == effort
    s = meta["settings"]
    assert s["effort_requested"] == effort and s["effort_applied"] is None and "--effort flag" in s["effort_mechanism"]
    # minimal context: empty temp cwd (removed after), no built-in tools, no MCP, no setting files, no skills
    assert seen["cwd_empty"] and not Path(seen["cwd"]).exists()
    assert a[a.index("--tools") + 1] == "" and a[a.index("--setting-sources") + 1] == ""
    assert "--strict-mcp-config" in a and "--disable-slash-commands" in a
    assert seen["env"]["CLAUDE_CODE_DISABLE_CLAUDE_MDS"] == "1" and seen["env"]["ENABLE_CLAUDEAI_MCP_SERVERS"] == "false"
    ctx = meta["context_loaded"]
    assert ctx["tools"] == ["StructuredOutput"] and ctx["mcp_servers"] == [] and ctx["skills"] == []
    assert ctx["cwd_still_empty_after_call"] is True and "account email reminder" in ctx["not_removable"]


def test_bad_run_config_effort_stops(monkeypatch):
    import run_all
    monkeypatch.setattr(run_all, "run_config", lambda: {"effort": "ultra"})
    with pytest.raises(SystemExit):
        run_all.cli_effort()


def test_cli_meta_reports_effort_fields():
    init = json.dumps({"type": "system", "subtype": "init", "model": "claude-opus-5-5", "per_turn_effort_active": True})
    m = provenance.cli_meta(init)
    assert m["effort_fields"] == {"system:init.per_turn_effort_active": True} and m["effort_reported"] is None
    res = json.dumps({"type": "result", "subtype": "success", "effort": "high", "modelUsage": {}})
    assert provenance.cli_meta(init + "\n" + res)["effort_reported"] == "high"


def test_record_redacts_emails_home_paths_and_auth(tmp_path, monkeypatch):
    """CLI error text and reported paths can carry the account e-mail or a home path; records never keep them."""
    monkeypatch.setattr(provenance, "RUNS", tmp_path)
    home = str(Path.home())
    provenance.record("dev", stage="arms", custom_id="u|r1|A2|1", attempt=1, output_path="arms/u/r1/A2_run1.json",
                      status="error", error_first_line=f"failed for someone@example.org in {home}/.claude/x",
                      stderr_first_line="Authorization: Bearer abc.def.ghi at /Users/alice/proj",
                      context_loaded={"cwd": f"{home}/repo", f"{home}/key": "x-api-key: k-123"})
    text = (tmp_path / "dev" / "provenance.jsonl").read_text()
    for leaked in ("someone@example.org", home, "/Users/alice", "abc.def.ghi", "k-123"):
        assert leaked not in text, leaked
    rec = json.loads(text)
    assert "<redacted>" in rec["error_first_line"] and rec["error_first_line"].count("<home>") == 1
    assert rec["context_loaded"]["cwd"] == "<home>/repo" and "<home>/key" in rec["context_loaded"]


@pytest.mark.parametrize("split", ["dev", "test"])
def test_committed_provenance_has_no_email_home_path_or_key(split):
    p = provenance.RUNS / split / "provenance.jsonl"
    if not p.exists():
        pytest.skip(f"no runs/{split}/provenance.jsonl")
    text = p.read_text(encoding="utf-8")
    assert provenance.scrub(text) == text
