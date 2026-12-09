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
