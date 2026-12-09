"""Tests for the accessibility measure, the A4 leakage gate and the stage guard (synthetic data, no model calls)."""
import json
import sys
from pathlib import Path

import pytest
import yaml

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import analysis  # noqa: E402
import match  # noqa: E402
import run_all  # noqa: E402


def rubric(cid):
    return yaml.safe_load((HERE / "rubrics" / f"{cid}.yaml").read_text(encoding="utf-8"))


def cand(**kw):
    base = dict(analyte="", analyte_type="AUTOANTIBODY", specimen="serum", assay_format="ELISA_MANUAL",
                collection_route="VENIPUNCTURE", target="", mechanism="", rationale="", confidence=0.5, rank=1)
    return {**base, **kw}


# ---------------------------------------------------------------- access table and score
def test_access_score_extremes_and_sum():
    assert match.access_score("LATERAL_FLOW_POC", "URINE_OR_SALIVA")["access_score"] == 0
    assert match.access_score("OTHER", "OTHER")["access_score"] == 12
    s = match.access_score("CELL_BASED_ASSAY", "LUMBAR_PUNCTURE")
    assert s["access_components"] == {"collection_route": 3, "complexity": 3, "cost": 1, "availability": 3}
    assert s["access_score"] == sum(s["access_components"].values()) == 10


def test_missing_or_unknown_fields_score_as_other():
    assert match.access_score(None, None) == match.access_score("OTHER", "OTHER")
    assert match.access_score("NOT_A_FORMAT", "VENIPUNCTURE") == match.access_score("OTHER", "VENIPUNCTURE")


def test_table_matches_schema_enums_and_cost_bands():
    t = match.access_table()
    props = yaml.safe_load((HERE / "schemas" / "candidate.yaml").read_text())["properties"]["candidates"]["items"]
    assert set(props["properties"]["assay_format"]["enum"]) == set(t["assay_format"])
    assert set(props["properties"]["collection_route"]["enum"]) == set(t["collection_route"])
    assert {"assay_format", "collection_route"} <= set(props["required"])
    for fmt, f in t["assay_format"].items():
        assert match.cost_band(f["cost"]["clfs_rate_usd"], t) == f["cost"]["band"], fmt
        for part in (f["complexity"], f["availability"], f["cost"]["band"]):
            assert 0 <= part <= 3


def test_every_positive_rubric_has_adopted_access_scored_by_the_same_function():
    for p in sorted((HERE / "rubrics").glob("C*.yaml")):
        a = yaml.safe_load(p.read_text(encoding="utf-8"))["adopted_test_access"]
        assert a["access_score"] == match.access_score(a["assay_format"], a["collection_route"])["access_score"], p.name


def test_scored_candidates_carry_access_score():
    s = match.score(rubric("C029"), [cand(analyte="anti-PLA2R antibodies", target="PLA2R1")])
    assert s[0]["access_score"] == 7 and s[0]["assay_format"] == "ELISA_MANUAL"
    neg = yaml.safe_load((HERE / "rubrics" / "N02.yaml").read_text(encoding="utf-8"))
    assert "access_score" in match.score(neg, [cand()])[0]


# ---------------------------------------------------------------- accessibility endpoints
def _rows(arm, cid, hits, access):
    """6 runs; hits = set of (rep, run) with a T2 candidate of the given access_score."""
    return [{"case_id": cid, "arm": arm, "replicate": rep, "run": run, "rank": 1,
             "tier": "T2" if (rep, run) in hits else "none", "access_score": access}
            for rep in (1, 2) for run in (1, 2, 3)]


FOUR = {(1, 1), (1, 2), (2, 1), (2, 2)}


def test_accessible_t2_requires_score_at_or_below_adopted():
    cases = {"C1": {"test_group": "g1", "adopted_access_score": 7}, "C2": {"test_group": "g2", "adopted_access_score": 7}}
    rows = _rows("A2", "C1", FOUR, 5) + _rows("A2", "C2", FOUR, 9) + _rows("A3", "C1", FOUR, 7) \
        + _rows("A3", "C2", set(), 3)
    rep = analysis.accessibility(rows, cases, seed=1, boot=50)
    assert rep["accessible_T2_hit_rate"] == {"A2": 0.5, "A3": 0.5}
    c = rep["accessible_T2_A2_vs_A3"]
    assert (c["discordant_b"], c["discordant_c"]) == (0, 0)
    # the primary T2 outcome is unchanged: C2 is still an A2 hit there
    assert analysis.case_outcomes(rows, "A2")["C2"]["hit"] is True


def test_access_delta_uses_best_t2_per_run_then_median():
    cases = {"C1": {"test_group": "g1", "adopted_access_score": 8}}
    rows = _rows("A2", "C1", {(1, 1), (1, 2), (1, 3)}, 6)
    rows.append({"case_id": "C1", "arm": "A2", "replicate": 1, "run": 1, "rank": 2, "tier": "T2", "access_score": 2})
    rows.append({"case_id": "C1", "arm": "A2", "replicate": 1, "run": 2, "rank": 11, "tier": "T2", "access_score": 0})
    d = analysis.access_delta(rows, cases, "A2")["per_case"]["C1"]
    assert d["runs_with_T2"] == 3 and d["best_T2_access_score_median"] == 6 and d["delta"] == -2


# ---------------------------------------------------------------- prior knowledge in the analysis
def test_non_prior_known_subset_and_h1_statement():
    cases = {f"C{i}": {"test_group": f"g{i}", "cutoff_date": "2000-01-01", "prior_known": i <= 3,
                       "adopted_access_score": 7} for i in range(1, 6)}
    rows = []
    for cid in cases:
        rows += _rows("A2", cid, FOUR, 7) + _rows("A3", cid, set(), 7)
    rep = analysis.report(rows, cases, boot=20)
    assert rep["prior_known"]["n_prior_known"] == 3
    assert "beyond the model's prior knowledge" in rep["H1_interpretation"]
    assert rep["comparisons"]["primary_A2_vs_A3"]["n_cases"] == 5
    assert rep["non_prior_known"]["comparisons"]["primary_A2_vs_A3"]["n_cases"] == 2
    assert rep["models_used"].startswith("MODELS_USED.md: missing")


def test_no_h1_statement_at_half_or_fewer():
    cases = {f"C{i}": {"test_group": f"g{i}", "cutoff_date": "2000-01-01", "prior_known": i <= 2} for i in range(1, 5)}
    rep = analysis.report(_rows("A2", "C1", FOUR, 7), cases, boot=10, models_used="# Models used")
    assert "H1_interpretation" not in rep and rep["models_used"] == "# Models used"


# ---------------------------------------------------------------- A4 gate
def test_gate_case_prior_known_counts_t2_runs():
    r = rubric("C029")
    hit = [cand(analyte="anti-PLA2R antibodies", target="PLA2R1")]
    miss = [cand(analyte="anti-podocyte antibody", target="nephrin")]
    g = run_all.gate_case(r, [hit, hit, hit, hit, miss, None], probe=hit)
    assert g["prior_known"] is True and g["a4_T2_runs"] == 4 and g["a4_runs_returned"] == 5
    assert g["a4_best_tier"] == "T4" and g["a4_T4_runs"] == 4 and g["probe_best_tier"] == "T4"
    g = run_all.gate_case(r, [hit, hit, hit, miss, miss, miss], probe=None)
    assert g["prior_known"] is False and g["probe_returned"] is False


def test_gate_case_ignores_ranks_beyond_k_and_reports_leakage_terms():
    r = rubric("C001")
    late = [cand(analyte="ADAMTS13 activity", analyte_type="ENZYME_ACTIVITY", specimen="plasma", target="ADAMTS13",
                 rank=11)]
    g = run_all.gate_case(r, [late] * 6, probe=[])
    assert g["a4_T2_runs"] == 0 and g["prior_known"] is False
    assert "ADAMTS13" in g["leakage_alarm_terms"]


def test_gate_case_negative_has_no_prior_known():
    neg = yaml.safe_load((HERE / "rubrics" / "N02.yaml").read_text(encoding="utf-8"))
    assert run_all.gate_case(neg, [[cand()]] * 6, probe=None)["prior_known"] is None


# ---------------------------------------------------------------- stage order and guard
def test_a4_gate_is_the_first_default_stage():
    assert run_all.STAGES[0] == "a4_gate"


def test_later_stages_require_the_gate_report(tmp_path, monkeypatch):
    monkeypatch.setattr(run_all, "RUNS", tmp_path)
    monkeypatch.setattr(run_all, "HERE", tmp_path)
    run_all.require_gate("dev", "a4_gate")  # the gate itself needs nothing
    with pytest.raises(SystemExit):
        run_all.require_gate("dev", "packets")
    (tmp_path / "dev").mkdir()
    (tmp_path / "dev" / "a4_gate_report.md").write_text("# gate\n")
    run_all.require_gate("dev", "packets")


def test_test_split_gate_needs_the_heldout_phrase(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["run_all.py", "--split", "test", "--stages", "a4_gate"])
    with pytest.raises(SystemExit) as e:
        run_all.main()
    assert "I-HAVE-PREREGISTERED" in str(e.value)


def test_gate_report_states_h1_reading_when_most_cases_prior_known(tmp_path, monkeypatch):
    monkeypatch.setattr(run_all, "RUNS", tmp_path)
    base = {"negative": False, "display_name": "x", "cutoff_year": "2000", "probe_returned": True,
            "probe_best_tier": "T2", "probe_names_T4": False, "a4_best_tier": "T2", "a4_runs_returned": 6,
            "a4_runs_expected": 6, "a4_T4_runs": 0, "leakage_alarm_terms": []}
    res = {"C1": {**base, "a4_T2_runs": 5, "prior_known": True}, "C2": {**base, "a4_T2_runs": 4, "prior_known": True},
           "C3": {**base, "a4_T2_runs": 1, "prior_known": False}}
    md = run_all.gate_report_md("dev", res, {"hit_min_runs": 4, "curation_replicates": 2, "runs_per_llm_arm": 3})
    assert "**Prior-known:** 2 of 3 cases." in md and "beyond the model's prior knowledge" in md
    assert "| C1 | x | 2000 | T2 | no | T2 | 5 of 6 (expected 6) | 0 | 0 | none | yes |" in md
    json.dumps(res)


def test_a4_gate_stage_end_to_end_with_a_stubbed_model(tmp_path, monkeypatch):
    """The dev gate with a fake model: outputs, gate report, MODELS_USED.md and one provenance record per output."""
    import provenance
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.setattr(run_all, "RUNS", tmp_path)
    monkeypatch.setattr(provenance, "RUNS", tmp_path)
    monkeypatch.setattr(provenance, "claude_cli_version", lambda: "stub")
    out = {"candidates": [cand(analyte="ESR", analyte_type="PROTEIN_LEVEL", target="ESR")]}

    def fake_cli(prompt, system, name="candidate"):
        return out, {"path": "claude -p (json)", "model_returned": ["claude-opus-5-5"], "tokens": {"input_tokens": 1},
                     "request_id": "s", "is_error": False, "started_utc": "t0", "ended_utc": "t1", "settings": {}}
    monkeypatch.setattr(run_all, "call_cli", fake_cli)
    plan = run_all.load_plan("dev")
    run_all.stage_a4_gate(plan, workers=2)
    assert (tmp_path / "dev" / "a4_gate_report.md").exists() and (tmp_path / "dev" / "MODELS_USED.md").exists()
    gate = json.loads((tmp_path / "dev" / "a4_gate.json").read_text())
    assert set(gate) == {c.cid for c in plan.cases}
    assert all(v["a4_runs_returned"] == 6 and v["prior_known"] is False for v in gate.values())
    assert provenance.model_outputs("dev", tmp_path) and not provenance.missing_records("dev", tmp_path)
    run_all.require_gate("dev", "packets")


def test_a7_output_is_scored_and_reaches_metrics(tmp_path, monkeypatch):
    """A stub A7 output under arms/A7/<case>/ is scored by stage_scoring and reported in metrics.json."""
    import provenance
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.setattr(run_all, "RUNS", tmp_path)
    monkeypatch.setattr(provenance, "RUNS", tmp_path)
    monkeypatch.setattr(provenance, "claude_cli_version", lambda: "stub")

    def fake_cli(prompt, system, name="candidate"):  # adjudication only: no verdict upgrades anything
        n = prompt.count("\n") + 1
        return {"verdicts": [{"index": i, "T1": False, "T3": False, "CLINICAL_T1_ONLY": False} for i in range(n)]}, \
            {"path": "claude -p (json)", "model_returned": ["claude-opus-5-5"], "settings": {}}
    monkeypatch.setattr(run_all, "call_cli", fake_cli)
    plan = run_all.load_plan("dev")
    hit = cand(analyte="anti-GABAB receptor antibody", target="GABBR1", specimen="serum")
    for rep in (1, 2):
        for run in (1, 2, 3):
            p = tmp_path / "dev" / "arms" / "A7" / "C025" / f"r{rep}_run{run}.json"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps({"candidates": [hit]}))
    (tmp_path / "dev" / "a4_gate.json").write_text("{}")
    run_all.stage_scoring(plan)
    scored = [json.loads(l) for l in (tmp_path / "dev" / "scoring" / "scored_auto.jsonl").read_text().splitlines()]
    a7 = [r for r in scored if r["arm"] == "A7"]
    assert len(a7) == 6 and all(r["case_id"] == "C025" and r["tier_auto"] in ("T2", "T4") for r in a7)
    run_all.stage_adjudication(plan, workers=2)
    run_all.stage_analysis(plan)
    m = json.loads((tmp_path / "dev" / "analysis" / "metrics.json").read_text())
    assert m["arms"]["A7"]["n_cases"] == 1 and m["arms"]["A7"]["hit_rate_T2_top10"] == 1.0
