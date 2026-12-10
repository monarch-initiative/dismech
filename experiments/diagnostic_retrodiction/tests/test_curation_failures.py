"""Curation: failure classes, resume, set-aside folders, the own-output audit rule, superseded records.
No model calls: curate_once and the CLI are stubbed."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import audit_transcript  # noqa: E402
import provenance  # noqa: E402
import run_all  # noqa: E402


@pytest.fixture
def tmp_runs(tmp_path, monkeypatch):
    monkeypatch.setattr(run_all, "RUNS", tmp_path)
    monkeypatch.setattr(provenance, "RUNS", tmp_path)
    monkeypatch.setattr(provenance, "RUN_ID", "run-test")
    return tmp_path


def plan():
    return run_all.load_plan("dev", {"C044"})


def test_curation_failure_uses_the_call_cli_classes():
    usage = {"is_error": True, "result_event": {"result": "Claude AI usage limit reached|1765400000"}}
    assert run_all.curation_failure(usage, 1, "") == "usage_cap"
    rate = {"is_error": True, "result_event": {"result": "API Error: 429", "api_error_status": 429}}
    assert run_all.curation_failure(rate, 1, "") == "rate_limit"
    auth = {"is_error": True, "result_event": {"result": "Invalid API key · Please run /login"}}
    assert run_all.curation_failure(auth, 1, "") == "auth"
    assert run_all.curation_failure({"is_error": False, "result_event": {}}, 0, "") is None


def test_usage_cap_is_not_an_attempt_and_stops_the_stage(tmp_runs, monkeypatch):
    calls = []

    def fake(pl, u, r, attempt):
        calls.append((r, attempt))
        return ("usage_cap" if r == 1 else "passed"), tmp_runs / "x"
    monkeypatch.setattr(run_all, "curate_once", fake)
    with pytest.raises(SystemExit, match="usage_cap"):
        run_all.stage_curation(plan(), workers=1)
    assert calls == [(1, 1)]  # r2 never starts; r1 attempt 1 was not counted (no attempt 2 run)


@pytest.mark.parametrize("cls", ["rate_limit", "auth"])
def test_rate_limit_and_auth_also_stop(tmp_runs, monkeypatch, cls):
    monkeypatch.setattr(run_all, "curate_once", lambda pl, u, r, a: (cls, tmp_runs / "x"))
    with pytest.raises(SystemExit, match=cls):
        run_all.stage_curation(plan(), workers=1)


def test_failed_checks_count_as_attempts_and_rerun_skips_done_replicates(tmp_runs, monkeypatch):
    p = plan()
    unit = next(iter(p.units))
    (run_all.replicate_dir("dev", unit, 1)).mkdir(parents=True)
    (run_all.replicate_dir("dev", unit, 1) / "entry.yaml").write_text("name: done\n")
    calls = []
    seq = iter(["failed", "passed"])
    monkeypatch.setattr(run_all, "curate_once", lambda pl, u, r, a: (calls.append((r, a)), (next(seq), tmp_runs))[1])
    run_all.stage_curation(p, workers=1)
    assert calls == [(2, 1), (2, 2)]  # r1 skipped (passing entry.yaml); r2: attempt 1 failed, attempt 2 ran


def test_unfinished_replicate_is_set_aside_and_its_records_superseded(tmp_runs):
    p = plan()
    unit = next(iter(p.units))
    old = run_all.replicate_dir("dev", unit, 2) / "attempt1"
    old.mkdir(parents=True)
    (old / "checks.json").write_text("{}")
    provenance.RUN_ID = "run-old"
    provenance.record("dev", stage="curation", custom_id=f"{unit}|r2", attempt=1, status="ok",
                      output_path=f"curation/{unit}/r2/attempt1/transcript.jsonl")
    provenance.RUN_ID = "run-test"
    dest = run_all.set_aside_replicate("dev", unit, 2)
    assert dest == tmp_runs / "dev" / "curation" / unit / "superseded_run1" / "r2"
    assert (dest / "attempt1" / "checks.json").exists() and not run_all.replicate_dir("dev", unit, 2).exists()
    rec = provenance.read("dev")[0]
    assert rec["superseded"] and "superseded_run1/r2" in rec["superseded_reason"] and rec["run_id"] == "run-old"
    assert rec["output_path"] == f"curation/{unit}/superseded_run1/r2/attempt1/transcript.jsonl"
    assert rec["original_output_path"] == f"curation/{unit}/r2/attempt1/transcript.jsonl"
    assert provenance.active(provenance.read("dev")) == []
    md = provenance.models_used_md("dev")
    assert "1 superseded records excluded" in md and "Superseded records" in md


def test_entry_path_is_not_the_excluded_current_entry():
    c = plan().cases[0]
    path = run_all.curation_entry_path(c)
    assert path != c.kb_file and path.startswith("kb/disorders/")
    import fnmatch
    assert not fnmatch.fnmatch(path, c.kb_file + "**")


def _tool(name, **inp):
    return json.dumps({"type": "assistant", "message": {"role": "assistant",
                                                        "content": [{"type": "tool_use", "name": name, "input": inp}]}})


EXCL = ["kb/disorders/X.yaml**", "references_cache/**"]


def test_own_output_is_exempt_only_after_its_first_write():
    wt = "/w/runs/dev/worktrees/u__r1__a1"
    lines = [_tool("Bash", command="cat kb/disorders/X.yaml"),          # before writing: an event
             _tool("Write", file_path=f"{wt}/kb/disorders/X.yaml", content="x"),
             _tool("Bash", command="just validate kb/disorders/X.yaml"),  # its own output: allowed
             _tool("Grep", pattern="name", path="kb/disorders/X.yaml"),
             _tool("Bash", command="ls references_cache")]                 # still an event
    ev = audit_transcript.audit(lines, set(), [], EXCL, worktree=wt, own_output="kb/disorders/X.yaml")
    assert [(e.line, e.detail) for e in ev] == [(1, "Bash names kb/disorders/X.yaml"),
                                                (5, "Bash names references_cache")]
    strict = audit_transcript.audit(lines, set(), [], EXCL, worktree=wt)  # without --own-output: all flagged
    assert len(strict) == 5


def test_absolute_paths_outside_the_worktree_are_events_except_cli_tool_results():
    wt = "/w/runs/dev/worktrees/u__r1__a1"
    lines = [_tool("Read", file_path="/w/kb/disorders/X.yaml"),
             _tool("Read", file_path=f"{wt}/packet/packet.tsv"),
             _tool("Read", file_path="/h/.claude/projects/-w-u/abc-123/tool-results/b1.txt")]
    ev = audit_transcript.audit(lines, set(), [], EXCL, worktree=wt)
    assert [e.line for e in ev] == [1] and "outside the worktree" in ev[0].detail


def test_audit_report_never_records_an_absolute_home_path(tmp_path):
    assert not audit_transcript.shown_path(tmp_path / "transcript.jsonl").startswith("/")
    inside = HERE / "runs" / "dev" / "x" / "transcript.jsonl"
    assert audit_transcript.shown_path(inside) == "runs/dev/x/transcript.jsonl"
