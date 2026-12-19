"""Regression checks for source scope and reproducible PS boundary evidence."""

import json
import os
import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analyses/boomer/scripts"))
import omimps_batch as experiment


def projection(case):
    return json.loads((experiment.OUT / case / "projection.json").read_text())


@pytest.mark.parametrize("case", experiment.CASES)
@pytest.mark.parametrize("variant", experiment.VARIANTS)
def test_saved_inputs_and_results_are_reproducible(case, variant):
    kb, audit = experiment.build_variant(projection(case), variant)
    folder = experiment.OUT / case / variant
    content = (folder / "kb.yaml").read_bytes()
    assert content == yaml.safe_dump(kb, sort_keys=False, allow_unicode=True).encode()
    assert audit == json.loads((folder / "audit.json").read_text())
    result = json.loads((folder / "result.json").read_text())
    enumeration = json.loads((folder / "enumeration.json").read_text())
    assert (
        result["input_sha256"]
        == enumeration["input_sha256"]
        == experiment.pilot.sha(content)
    )
    assert (
        result["boomer_commit"]
        == enumeration["boomer_commit"]
        == "744038e30741009930f57919ca2f03c6473ed198"
    )
    assert enumeration["status"] in {"VERIFIED", "EXHAUSTIVELY_ENUMERATED"}


def test_related_series_and_bare_icd_do_not_become_equivalences():
    kb, audit = experiment.build_variant(projection("lfs"), "all")
    assert any(
        a["predicate"] == "skos:relatedMatch" and a["target"] == "OMIMPS:151623"
        for a in audit["mapping_assertions"]
    )
    assert not any(p["fact"].get("equivalent") == "OMIMPS:151623" for p in kb["pfacts"])
    assert not any("MONDO:0012233" in p["fact"].values() for p in kb["pfacts"])
    assert any(
        d["target"] == "ICD10CM:D48.9" and d["decision"].startswith("EXCLUDE")
        for d in audit["external_mapping_decisions"]
    )
    assert not any("ICD10CM:D48.9" in p["fact"].values() for p in kb["pfacts"])
    # Proposed missing CHEK2 crosswalk stays absent until source adoption.
    assert not any(
        p["fact"].get("sub") == "MONDO:0700271"
        and p["fact"].get("equivalent") == "OMIM:609265"
        for p in kb["pfacts"]
    )


def test_actual_reasoner_preserves_hypercalcemia_family_member_boundary():
    source = os.environ.get("BOOMER_SRC")
    if not source:
        pytest.skip("Set BOOMER_SRC for the actual reasoner check")
    sys.path.insert(0, source)
    from boomer import model, search

    data, _ = experiment.build_variant(projection("hypercalcemia"), "all")
    kb = model.KB.model_validate(data)
    reasoner = search.get_reasoner(model.SearchConfig().reasoner_class)
    assert reasoner.reason(kb, list(enumerate([True] * len(kb.pfacts)))).satisfiable
    data["pfacts"].append(
        {
            "fact": {
                "fact_type": "EquivalentTo",
                "sub": "OMIMPS:143880",
                "equivalent": "OMIM:143880",
            },
            "prob": 0.95,
        }
    )
    collapsed = model.KB.model_validate(data)
    assert not reasoner.reason(
        collapsed, list(enumerate([True] * len(collapsed.pfacts)))
    ).satisfiable
