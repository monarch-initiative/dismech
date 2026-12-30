"""FHH family/member boundaries, source precision and reproducible evidence."""

import json
import os
import sys
from pathlib import Path

import pytest
import yaml

SCRIPTS = Path(__file__).resolve().parents[1] / "analyses/boomer/scripts"
sys.path.insert(0, str(SCRIPTS))
import omimps_fhh as experiment


def projection():
    return json.loads((experiment.OUT / "projection.json").read_text())


@pytest.mark.parametrize("phase", ["before", "after"])
@pytest.mark.parametrize("variant", experiment.VARIANTS)
def test_reproducible_inputs_and_current_results(phase, variant):
    kb, audit = experiment.build_variant(projection(), variant, phase)
    folder = experiment.OUT / phase / variant
    content = (folder / "kb.yaml").read_bytes()
    assert content == yaml.safe_dump(kb, sort_keys=False, allow_unicode=True).encode()
    assert audit == json.loads((folder / "audit.json").read_text())
    result = json.loads((folder / "result.json").read_text())
    enumerated = json.loads((folder / "enumeration.json").read_text())
    assert (
        result["input_sha256"]
        == enumerated["input_sha256"]
        == experiment.pilot.sha(content)
    )
    assert (
        result["boomer_commit"]
        == enumerated["boomer_commit"]
        == "744038e30741009930f57919ca2f03c6473ed198"
    )
    assert enumerated["status"] in {"VERIFIED", "EXHAUSTIVELY_ENUMERATED"}
    assert enumerated["optimal_assignments"] == [[True] * len(kb["pfacts"])]
    assert enumerated["confidence"] == pytest.approx(0.9)


def test_complete_inventory_and_missing_member_are_independent_of_grouping():
    p = projection()
    assert p["series_members"] == ["OMIM:145980", "OMIM:145981", "OMIM:600740"]
    assert (
        p["snapshots"]["before"]["coverage"]["OMIM:600740"]["curated_candidates"] == []
    )
    candidates = p["snapshots"]["after"]["coverage"]["OMIM:600740"][
        "curated_candidates"
    ]
    assert [c["path"] for c in candidates] == [
        "kb/disorders/Familial_Hypocalciuric_Hypercalcemia_3.yaml"
    ]
    assert (
        sum(
            bool(c["curated_candidates"])
            for c in p["snapshots"]["before"]["coverage"].values()
        )
        == 2
    )
    assert (
        sum(
            bool(c["curated_candidates"])
            for c in p["snapshots"]["after"]["coverage"].values()
        )
        == 3
    )
    # The preexisting ungrounded NSHPT subsection was not a fourth grounded PS member.
    _, before = experiment.build_variant(p, "all", "before")
    assert not any("NSHPT" in node for node in before["nodes"])


def test_unqualified_icd10cm_is_audited_without_identity_entailment():
    baseline, _ = experiment.build_variant(projection(), "baseline")
    kb, audit = experiment.build_variant(projection(), "icd10cm")
    assert kb["pfacts"] == baseline["pfacts"]
    codes = [
        d
        for d in audit["external_mapping_decisions"]
        if d["target"].startswith("ICD10CM:")
    ]
    assert len(codes) == 4
    assert all(
        d["target"] == "ICD10CM:E83.5" and d["decision"] == "EXCLUDE_UNQUALIFIED"
        for d in codes
    )
    all_kb, _ = experiment.build_variant(projection(), "all")
    targets = {p["fact"].get("equivalent", "") for p in all_kb["pfacts"]}
    for prefix in ("DOID:", "ORDO:", "icd11f:", "OMIM:", "OMIMPS:"):
        assert any(t.startswith(prefix) for t in targets)


def test_actual_reasoner_keeps_family_distinct_from_first_member():
    source = os.environ.get("BOOMER_SRC")
    if not source:
        pytest.skip("Set BOOMER_SRC to run actual-reasoner boundary checks")
    sys.path.insert(0, source)
    from boomer import model, search

    data, _ = experiment.build_variant(projection(), "all")
    kb = model.KB.model_validate(data)
    reasoner = search.get_reasoner(model.SearchConfig().reasoner_class)
    assert reasoner.reason(kb, list(enumerate([True] * len(kb.pfacts)))).satisfiable
    # Same numeric suffix is not a license to equate the PS with OMIM:145980.
    data["pfacts"].append(
        {
            "fact": {
                "fact_type": "EquivalentTo",
                "sub": "OMIMPS:145980",
                "equivalent": "OMIM:145980",
            },
            "prob": 0.95,
        }
    )
    bad = model.KB.model_validate(data)
    assert not reasoner.reason(
        bad, list(enumerate([True] * len(bad.pfacts)))
    ).satisfiable
