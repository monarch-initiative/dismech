"""Reproducibility, mapping precision and actual-reasoner boundary checks."""

import copy
import json
import os
import sys
from pathlib import Path

import pytest
import yaml

SCRIPTS = Path(__file__).resolve().parents[1] / "analyses/boomer/scripts"
sys.path.insert(0, str(SCRIPTS))
import phenotype_series_mapping as experiment


def projection(case):
    return json.loads((experiment.OUT / case / "projection.json").read_text())


@pytest.mark.parametrize(
    ("case", "phase"),
    [("scid", "before"), ("scid", "after"), ("alport", "after"), ("d2hga", "after")],
)
def test_frozen_inputs_and_result_provenance(case, phase):
    kb, audit = experiment.build_model(projection(case), phase)
    folder = experiment.OUT / case / phase
    content = (folder / "kb.yaml").read_bytes()
    assert content == yaml.safe_dump(kb, sort_keys=False, allow_unicode=True).encode()
    assert audit == json.loads((folder / "audit.json").read_text())
    for filename in ("result.json", "enumeration.json", "certificate.json"):
        result = json.loads((folder / filename).read_text())
        assert result["input_sha256"] == experiment.pilot.sha(content)
        assert result["boomer_commit"] == "744038e30741009930f57919ca2f03c6473ed198"
    result = json.loads((folder / "result.json").read_text())
    # Preserve incomplete search status even where a separate proof is available.
    assert result["status"] == "TIMED_OUT"
    assert result["search_config"]["max_pfacts_per_clique"] is None


def test_scope_correction_removes_only_series_equivalence():
    p = projection("scid")
    before, _ = experiment.build_model(p, "before")
    after, audit = experiment.build_model(p, "after")
    expected = {
        "fact": {
            "fact_type": "EquivalentTo",
            "sub": "dismech:Severe_Combined_Immunodeficiency",
            "equivalent": "OMIMPS:601457",
        },
        "prob": 0.95,
    }
    assert expected in before["pfacts"]
    assert [p for p in before["pfacts"] if p != expected] == after["pfacts"]
    assert before["facts"] == after["facts"]
    mappings = audit["mapping_assertions"]
    assert any(m.get("predicate") == "skos:relatedMatch" for m in mappings)
    # RAG1/RAG2 was already enumerated; the explicit IL7R secondary mapping counts.
    coverage = p["snapshots"]["after"]["coverage"]
    assert coverage["OMIM:601457"]["mondo_exact_matches"] == ["MONDO:0011086"]
    assert (
        coverage["OMIM:608971"]["scoped_mappings_in_series"][0]["term"]
        == "MONDO:0012163"
    )


@pytest.mark.parametrize(("case", "size"), [("scid", 14), ("alport", 4), ("d2hga", 2)])
def test_complete_member_inventory_and_qualified_external_mappings(case, size):
    p = projection(case)
    assert len(p["series_members"]) == size
    coverage = p["snapshots"]["after"]["coverage"]
    assert set(coverage) == set(p["series_members"])
    assert all(
        c["curated_candidates"] or c["scoped_mappings_in_series"]
        for c in coverage.values()
    )
    kb, audit = experiment.build_model(p, "after")
    facts = [f["fact"] for f in kb["pfacts"]]
    for decision in audit["external_mapping_decisions"]:
        if decision["decision"] in {"EXCLUDE_UNQUALIFIED", "EXCLUDE_OBSOLETE"}:
            assert {
                "fact_type": "EquivalentTo",
                "sub": decision["subject"],
                "equivalent": decision["target"],
            } not in facts
    assert set(audit["model_subjects"]) == set(p["subjects"])


@pytest.fixture
def boomer():
    source = os.environ.get("BOOMER_SRC")
    if not source:
        pytest.skip("Set BOOMER_SRC for actual-reasoner checks")
    sys.path.insert(0, source)
    from boomer import model, search

    return model, search.get_reasoner(model.SearchConfig().reasoner_class)


def satisfiable(boomer, data, assignment):
    model, reasoner = boomer
    return reasoner.reason(
        model.KB.model_validate(data), list(enumerate(assignment))
    ).satisfiable


def test_il7r_conflict_depends_on_distinct_id_assumption(boomer):
    full, _ = experiment.build_model(projection("scid"), "after")
    witness = experiment.il7r_witness(full)
    folder = experiment.OUT / "scid/il7r-witness"
    content = (folder / "kb.yaml").read_bytes()
    assert (
        content == yaml.safe_dump(witness, sort_keys=False, allow_unicode=True).encode()
    )
    for filename in ("result.json", "enumeration.json", "certificate.json"):
        assert json.loads((folder / filename).read_text())[
            "input_sha256"
        ] == experiment.pilot.sha(content)
    assert not satisfiable(boomer, witness, [True, True])
    assert satisfiable(boomer, witness, [True, False])
    assert satisfiable(boomer, witness, [False, True])
    relaxed = copy.deepcopy(witness)
    relaxed["facts"] = []
    assert satisfiable(boomer, relaxed, [True, True])
    assert relaxed["pfacts"] == witness["pfacts"]


@pytest.mark.parametrize("case", ["alport", "d2hga"])
def test_optimal_assignment_certificates_with_actual_reasoner(case, boomer):
    model, reasoner = boomer
    data, _ = experiment.build_model(projection(case), "after")
    result = experiment.pilot.certify_assignment(
        model.KB.model_validate(data), reasoner
    )
    saved = json.loads((experiment.OUT / case / "after/certificate.json").read_text())
    for key, value in result.items():
        assert saved[key] == value
    assert result["status"] == "CERTIFIED"


def test_d2hga_family_cannot_collapse_into_first_member(boomer):
    data, _ = experiment.build_model(projection("d2hga"), "after")
    assert satisfiable(boomer, data, [True] * len(data["pfacts"]))
    data["pfacts"].append(
        {
            "fact": {
                "fact_type": "EquivalentTo",
                "sub": "OMIMPS:600721",
                "equivalent": "OMIM:600721",
            },
            "prob": 0.95,
        }
    )
    assert not satisfiable(boomer, data, [True] * len(data["pfacts"]))


def test_editorial_hierarchy_replaces_old_sql_hierarchy():
    p = projection("scid")
    for term in p["subjects"]:
        assert p["ontology"][term]["parents"] == p["current_mondo"][term]["parents"]
        assert p["ontology"][term]["label"] == p["current_mondo"][term]["label"]
    assert experiment.ancestor_closure("a", {"a": ["b"], "b": ["c"], "c": ["a"]}) == [
        "b",
        "c",
    ]
