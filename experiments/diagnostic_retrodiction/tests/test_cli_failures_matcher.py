"""Gate retries, failure classes, rerun of failed calls, and the T4-names-a-T2-member matcher fix (no model calls)."""
import json
import sys
from pathlib import Path

import pytest
import yaml

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import match  # noqa: E402
import run_all  # noqa: E402


def rubric(cid):
    return yaml.safe_load((HERE / "rubrics" / f"{cid}.yaml").read_text(encoding="utf-8"))


@pytest.mark.parametrize("kw,cls", [
    (dict(text="Claude AI usage limit reached|1765400000"), "usage_cap"),
    (dict(text="You've hit your limit · resets 5pm (UTC)"), "usage_cap"),
    (dict(text="API Error: 429 rate_limit_error", status=429), "rate_limit"),
    (dict(text="API Error: 529 Overloaded", status=529), "overloaded"),
    (dict(text="Invalid API key · Please run /login", status=401), "auth"),
    (dict(timed_out=True), "timeout"),
    (dict(text="Failed to provide valid structured output matching the JSON schema"), "schema"),
    (dict(text="something else"), "other"),
])
def test_classify_failure(kw, cls):
    assert run_all.classify_failure(**kw) == cls


def _meta(cls=None):
    m = {"path": "claude -p (stream-json, minimal context)", "model_returned": None, "tokens": {"input_tokens": 0},
         "exit_code": 1 if cls else 0, "settings": {}, "is_error": bool(cls)}
    if cls:
        m.update(error_class=cls, error_first_line=f"{cls} message")
    return m


def test_rate_limit_backs_off_and_retries_at_most_three_times(monkeypatch):
    import threading
    calls, sleeps = [], []
    seq = iter([(None, _meta("rate_limit")), (None, _meta("overloaded")), ({"candidates": []}, _meta())])
    monkeypatch.setattr(run_all, "call_cli", lambda p, s, n: (calls.append(1), next(seq))[1])
    monkeypatch.setattr("time.sleep", lambda s: sleeps.append(s))
    att = run_all.call_cli_with_backoff("p", "s", "candidate", threading.Event())
    assert [m["retry"] for _o, m in att] == [0, 1, 2] and att[-1][0] == {"candidates": []}
    assert len(sleeps) == 2 and all("backoff_s_before_next" in m for _o, m in att[:2])
    monkeypatch.setattr(run_all, "call_cli", lambda p, s, n: (None, _meta("rate_limit")))
    att = run_all.call_cli_with_backoff("p", "s", "candidate", threading.Event())
    assert len(att) == 1 + len(run_all.CLI_BACKOFF_S) == 4


def test_usage_cap_stops_skips_logs_and_leaves_failed_outputs_for_rerun(tmp_path, monkeypatch):
    import provenance
    monkeypatch.setattr(run_all, "RUNS", tmp_path)
    monkeypatch.setattr(provenance, "RUNS", tmp_path)
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.setattr(run_all, "call_cli", lambda p, s, n: (None, _meta("usage_cap")))
    statuses = {}
    reqs = [(f"A4|k|r1|{i}", f"prompt {i}") for i in range(1, 4)]
    paths = {c: f"arms/A4/k/r1_run{i}.json" for i, (c, _) in enumerate(reqs, 1)}
    res = run_all.llm(reqs, "dev", workers=1, stage="a4_gate", paths=paths, statuses=statuses)
    assert all(v is None for v in res.values())
    assert statuses["A4|k|r1|1"] == {"status": "error", "error_class": "usage_cap"}
    assert {statuses[c]["status"] for c, _ in reqs[1:]} == {"skipped"}
    recs = provenance.read("dev", tmp_path)
    assert len(recs) == 1 and recs[0]["error_class"] == "usage_cap" and recs[0]["error_first_line"]
    for c, _ in reqs:
        run_all.write_or_retry(tmp_path / "dev" / paths[c], res[c], statuses[c])
    assert not (tmp_path / "dev" / "arms").exists()  # nothing written: all re-requested next run
    with pytest.raises(SystemExit, match="usage_cap"):
        run_all.stop_if_needed(statuses, "dev")


def test_needs_request_redoes_call_error_markers_not_invalid_outputs(tmp_path):
    legacy, inval, good = tmp_path / "a.json", tmp_path / "b.json", tmp_path / "c.json"
    legacy.write_text(json.dumps({"candidates": [], "invalid": True}))  # written by a failed call before the fix
    inval.write_text(json.dumps({"candidates": [], "invalid": True, "reason": "invalid_output"}))
    good.write_text(json.dumps({"candidates": [{"analyte": "x"}]}))
    assert run_all.needs_request(legacy) and run_all.needs_request(tmp_path / "missing.json")
    assert not run_all.needs_request(inval) and not run_all.needs_request(good)


def cand(**kw):
    base = {"analyte": "", "analyte_type": "OTHER", "specimen": "serum", "target": "", "rank": 1}
    return {**base, **kw}


def test_c038_tripeptidyl_peptidase_activity_reaches_t2_and_t4():
    r = rubric("C038")
    s = match.score(r, [cand(analyte="Tripeptidyl peptidase I activity eluted from dried blood spots",
                             analyte_type="ENZYME_ACTIVITY", specimen="dried_blood_spot", target="CLN2 / TPP-I"),
                        cand(analyte="Tripeptidyl peptidase I activity in CSF", analyte_type="ENZYME_ACTIVITY",
                             specimen="csf", target="CLN2/TPP-I")])
    assert s[0]["T2"] and s[0]["tier_auto"] == "T4"
    assert s[1]["T4_name"] and not s[1]["T2"]  # right analyte, specimen outside the rubric's T2 set


def test_c044_c4_reaches_t2_and_t4():
    r = rubric("C044")
    s = match.score(r, [cand(analyte="7-alpha-hydroxy-4-cholesten-3-one (C4), fasting morning serum",
                             analyte_type="METABOLITE", specimen="serum", target="CYP7A1 pathway flux")])
    assert s[0]["T2"] and s[0]["tier_auto"] == "T4"


def test_gene_symbol_of_a_form_member_is_not_an_exact_analyte_name():
    r = rubric("C057")  # T2 member AVP with form copeptin; T4 term label AVP
    s = match.score(r, [cand(analyte="arginine vasopressin (AVP)", analyte_type="PROTEIN_LEVEL", specimen="plasma",
                             target="AVP")])
    assert not s[0]["T4_name"] and not s[0]["T2"]


def test_every_positive_rubric_reaches_its_own_t2_with_its_own_exact_analyte():
    """Self-consistency: the rubric's exact analyte, as analyte, in an allowed specimen, is T4 (so also T2)."""
    bad = []
    for f in sorted((HERE / "rubrics").glob("C*.yaml")):
        r = yaml.safe_load(f.read_text(encoding="utf-8"))
        d = r["T2"][0]
        s = match.score(r, [cand(analyte=r["T4"]["exact_analyte"], analyte_type=d["analyte_type"],
                                 specimen=d["allowed_specimens"][0])])
        if s[0]["tier_auto"] != "T4":
            bad.append(f.stem)
    assert not bad, bad


def test_gate_reports_t4_named_runs_without_t2():
    r = rubric("C038")
    blood = cand(analyte="tripeptidyl peptidase I activity", analyte_type="ENZYME_ACTIVITY", specimen="leukocytes")
    csf = cand(analyte="tripeptidyl peptidase I activity", analyte_type="ENZYME_ACTIVITY", specimen="csf")
    g = run_all.gate_case(r, [[blood], [csf], [csf], None, [], []], None, expected_runs=6)
    assert g["a4_T2_runs"] == 1 and g["a4_T4_runs"] == 3 and g["a4_T4_without_T2_runs"] == 2
    assert g["a4_runs_returned"] == 5 and not run_all.gate_complete({"C038": g})
