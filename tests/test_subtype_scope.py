"""Subtype scoping shared by the KGX, synthetic-patient and tabular exporters."""

import csv
from pathlib import Path

import pytest
import yaml

from dismech.export.kgx_export import iter_edges_with_evidence
from dismech.export.subtype_scope import (
    for_one_subtype,
    for_whole_disease,
    subtype_scopes,
)
from dismech.export.synthvae_export import disease_prior
from dismech.export.tabular_export import TabularExporter

PARENT, A, B = "MONDO:0000001", "MONDO:0000011", "MONDO:0000012"


def _entry(**sections):
    return {
        "name": "Example",
        "disease_term": {"term": {"id": PARENT, "label": "example"}},
        "has_subtypes": [
            {"name": "A", "subtype_term": {"term": {"id": A, "label": "a"}}},
            {"name": "B", "subtype_term": {"term": {"id": B, "label": "b"}}},
            {"name": "Unbound"},
            {"name": "Same", "subtype_term": {"term": {"id": PARENT, "label": "example"}}},
        ],
        **sections,
    }


def _seizure(**extra):
    return {
        "name": "Seizure",
        "phenotype_term": {"term": {"id": "HP:0001250", "label": "Seizure"}},
        "evidence": [{"reference": "PMID:1", "supports": "SUPPORT", "snippet": "x"}],
        **extra,
    }


def _kgx(phenotype):
    edges = [e for e in iter_edges_with_evidence(_entry(phenotypes=[phenotype]))]
    return [
        (e.association.subject, e.association.frequency_qualifier)
        for e in edges
        if e.section == "phenotypes"
    ]


def test_scopes_accept_either_slot_or_both():
    assert subtype_scopes({"subtype": "A"}) == ["A"]
    assert subtype_scopes({"subtype": "A", "subtypes": ["A", "B"]}) == ["A", "B"]
    assert subtype_scopes({"subtypes": "A"}) == ["A"]
    assert subtype_scopes({"subtype": None, "subtypes": None}) == []


def test_pooled_item_keeps_only_always_and_never():
    pooled = {"subtypes": ["A", "B"], "description": "40% of A"}
    assert for_one_subtype({**pooled, "frequency": "FREQUENT"}) == {"subtypes": ["A", "B"]}
    for value in ("OBLIGATE", "EXCLUDED", "HP_0040280"):
        assert for_one_subtype({**pooled, "frequency": value})["frequency"] == value


def test_whole_disease_view_leaves_unscoped_items_alone():
    item = {"frequency": "FREQUENT"}
    assert for_whole_disease(item) is item


# --- KGX ---------------------------------------------------------------------


@pytest.mark.parametrize(
    ("scope", "frequency", "expected"),
    [
        # No subtype: the disease, as curated.
        ({}, "FREQUENT", [(PARENT, "HP:0040282")]),
        # One subtype, in either slot: that subtype, as curated.
        ({"subtype": "A"}, "FREQUENT", [(A, "HP:0040282")]),
        ({"subtypes": ["A"]}, "FREQUENT", [(A, "HP:0040282")]),
        # Several: one edge each, none on the parent, no pooled frequency.
        ({"subtypes": ["A", "B"]}, "FREQUENT", [(A, None), (B, None)]),
        ({"subtypes": ["A", "B"]}, "OBLIGATE", [(A, "HP:0040280"), (B, "HP:0040280")]),
        # A subtype that can carry the edge takes it; the parent does not also.
        ({"subtypes": ["A", "Unbound"]}, "FREQUENT", [(A, None)]),
        # Nothing can carry it: the parent, never with the subtype's frequency.
        ({"subtype": "Unbound"}, "VERY_FREQUENT", [(PARENT, None)]),
        ({"subtype": "Unbound"}, "OBLIGATE", [(PARENT, None)]),
        ({"subtype": "Same"}, "FREQUENT", [(PARENT, None)]),
        ({"subtype": "Undeclared"}, "FREQUENT", [(PARENT, None)]),
        # Absent from one subtype is not a feature of the disease.
        ({"subtype": "Unbound"}, "EXCLUDED", []),
    ],
)
def test_kgx_phenotype_subject_and_frequency(scope, frequency, expected):
    assert _kgx(_seizure(frequency=frequency, **scope)) == expected


def test_kgx_copies_evidence_and_keeps_edge_ids_distinct():
    record = _entry(phenotypes=[_seizure(subtypes=["A", "B"])])
    edges = [e for e in iter_edges_with_evidence(record) if e.section == "phenotypes"]
    assert [e.association.publications for e in edges] == [["PMID:1"], ["PMID:1"]]
    assert len({e.association.id for e in edges}) == 2


def test_kgx_biomarker_goes_to_each_named_subtype():
    marker = {
        "name": "Marker",
        "subtypes": ["A", "B"],
        "biomarker_term": {"term": {"id": "CHEBI:1", "label": "marker"}},
    }
    edges = iter_edges_with_evidence(_entry(biochemical=[marker]))
    assert [e.association.subject for e in edges if e.section == "biochemical"] == [A, B]


def test_kgx_does_not_export_subtype_notes_as_disease_frequency():
    note = {"subtype": "Unbound", "frequency": "FREQUENT"}
    assert _kgx(_seizure(phenotype_contexts=[note])) == [(PARENT, None)]


# --- subtype contexts (phenotype_contexts[].subtype) ----------------------------


def _context_edges(phenotype, **entry):
    """(subject, frequency fields, publications, section) for every phenotype edge."""
    record = _entry(phenotypes=[phenotype], **entry)
    out = []
    for e in iter_edges_with_evidence(record):
        if not e.section.startswith("phenotypes"):
            continue
        a = e.association
        out.append(
            (
                a.subject,
                (a.frequency_qualifier, a.has_count, a.has_total, a.has_percentage),
                a.publications,
                e.section,
            )
        )
    return out


def _ctx(subtype, frequency=None, ref=None, **extra):
    context = {"subtype": subtype, **extra}
    if frequency is not None:
        context["frequency"] = frequency
    if ref:
        context["evidence"] = [{"reference": ref, "supports": "SUPPORT", "snippet": "y"}]
    return context


def test_kgx_multi_context_phenotype_gets_an_edge_per_subtype():
    """Ataxia on the parent, with counts for A and an enum band for B."""
    phenotype = _seizure(
        frequency="FREQUENT",
        phenotype_contexts=[_ctx("A", "3/8", "PMID:2"), _ctx("B", "Very frequent", "PMID:3")],
    )
    assert _context_edges(phenotype) == [
        (PARENT, ("HP:0040282", None, None, None), ["PMID:1"], "phenotypes"),
        (A, (None, 3, 8, 37.5), ["PMID:2"], "phenotypes.phenotype_contexts"),
        (B, ("HP:0040281", None, None, None), ["PMID:3"], "phenotypes.phenotype_contexts"),
    ]


def test_kgx_context_without_mondo_subtype_adds_nothing():
    phenotype = _seizure(
        frequency="FREQUENT",
        phenotype_contexts=[_ctx("Unbound", "3/8"), _ctx("Same", "2/2"), _ctx("Undeclared", "1/1")],
    )
    assert _context_edges(phenotype) == [
        (PARENT, ("HP:0040282", None, None, None), ["PMID:1"], "phenotypes"),
    ]


def test_kgx_context_on_an_already_scoped_phenotype_is_not_a_second_edge():
    """The phenotype names A and B, so its edges carry no frequency; the context's goes on A's."""
    phenotype = _seizure(
        subtypes=["A", "B"],
        frequency="FREQUENT",
        phenotype_contexts=[_ctx("A", "8/8", "PMID:2")],
    )
    assert _context_edges(phenotype) == [
        (A, (None, 8, 8, 100.0), ["PMID:1", "PMID:2"], "phenotypes"),
        (B, (None, None, None, None), ["PMID:1"], "phenotypes"),
    ]


def test_kgx_context_does_not_overwrite_a_scoped_phenotypes_own_frequency():
    phenotype = _seizure(subtype="A", frequency="OCCASIONAL", phenotype_contexts=[_ctx("A", "8/8")])
    assert _context_edges(phenotype) == [
        (A, ("HP:0040283", None, None, None), ["PMID:1"], "phenotypes"),
    ]


def test_kgx_context_repeating_another_rows_subtype_statement_is_not_a_second_edge():
    record = _entry(phenotypes=[
        _seizure(frequency="FREQUENT", phenotype_contexts=[_ctx("A", "3/8", "PMID:2")]),
        _seizure(subtype="A", frequency="OBLIGATE"),
    ])
    edges = [
        (e.association.subject, e.association.frequency_qualifier, e.section)
        for e in iter_edges_with_evidence(record)
        if e.section.startswith("phenotypes")
    ]
    assert edges == [
        (PARENT, "HP:0040282", "phenotypes"),
        (A, "HP:0040280", "phenotypes"),
    ]


@pytest.mark.parametrize(
    "contexts, expected",
    [
        # Stratified by sex: the subtype has the phenotype, at no stated frequency.
        ([_ctx("A", "FREQUENT", sex="MALE")], (None, None, None, None)),
        # Two studies that disagree: neither count is chosen.
        ([_ctx("A", "3/8"), _ctx("A", "8/8")], (None, None, None, None)),
        # Two that agree.
        ([_ctx("A", "82%"), _ctx("A", "82%")], (None, None, None, 82.0)),
        # A zero count from another study disagrees: edge kept, no frequency.
        ([_ctx("A", "0/5"), _ctx("A", "3/8")], (None, None, None, None)),
        # A count with its percentage after it.
        ([_ctx("A", "14/16 (88%)")], (None, 14, 16, 87.5)),
        # Free text is not parsed into a frequency.
        ([_ctx("A", "about half")], (None, None, None, None)),
    ],
)
def test_kgx_context_frequency(contexts, expected):
    edges = _context_edges(_seizure(phenotype_contexts=contexts))
    assert [(s, f) for s, f, _, sec in edges if sec.endswith("contexts")] == [(A, expected)]


@pytest.mark.parametrize("absent", ["EXCLUDED", "0/5", "0%", "0/5 confirmed", "0/12 (0%)"])
def test_kgx_context_saying_absent_writes_no_edge(absent):
    edges = _context_edges(_seizure(phenotype_contexts=[_ctx("A", absent)]))
    assert [s for s, *_ in edges] == [PARENT]


def test_kgx_gene_context_repeating_the_subtypes_gene_keeps_the_frequency():
    gene = {"term": {"id": "hgnc:1", "label": "G1"}}
    entry = _entry()
    entry["has_subtypes"][0]["genes"] = [gene]
    record = {**entry, "phenotypes": [_seizure(phenotype_contexts=[
        _ctx("A", "3/8", genetic_context={"gene": gene}),
        _ctx("B", "2/8", genetic_context={"genes": [{"term": {"id": "hgnc:9", "label": "G9"}}]}),
    ])]}
    record["has_subtypes"][1]["genes"] = [gene]
    edges = {
        e.association.subject: e.association.has_count
        for e in iter_edges_with_evidence(record)
        if e.section == "phenotypes.phenotype_contexts"
    }
    assert edges == {A: 3, B: None}


# --- synthetic-patient priors -------------------------------------------------


def _prior(tmp_path: Path, *phenotypes):
    path = tmp_path / "Example.yaml"
    path.write_text(yaml.safe_dump(_entry(phenotypes=list(phenotypes)), sort_keys=False))
    return disease_prior(path, tmp_path)


def test_prior_records_a_pooled_phenotype_under_each_subtype(tmp_path):
    prior = _prior(
        tmp_path, _seizure(subtypes=["A", "Unbound"], description="Seen in 40%.")
    )
    # A subtype needs no ontology term here: the prior keys on its name.
    assert prior["subtypes"] == ["A", "Unbound"]
    assert [(p["subtype"], p["probability"]) for p in prior["phenotypes"]] == [
        ("A", None),
        ("Unbound", None),
    ]


def test_prior_keeps_one_subtypes_own_frequency(tmp_path):
    prior = _prior(tmp_path, _seizure(subtypes=["A"], description="Seen in 40%."))
    assert [(p["subtype"], p["probability"]) for p in prior["phenotypes"]] == [("A", 0.4)]


def test_prior_exclusion_names_its_subtype(tmp_path):
    prior = _prior(
        tmp_path, _seizure(), _seizure(subtypes=["A", "B"], frequency="EXCLUDED")
    )
    assert [e["subtype"] for e in prior["excluded"]] == ["A", "B"]


# --- tabular ------------------------------------------------------------------


def test_tabular_subtype_column_lists_every_subtype(tmp_path):
    kb = tmp_path / "kb"
    kb.mkdir()
    phenotypes = [
        _seizure(),
        _seizure(subtype="A"),
        _seizure(subtypes=["A", "B"]),
        _seizure(subtype="A", subtypes=["B"]),
    ]
    (kb / "Example.yaml").write_text(yaml.safe_dump(_entry(phenotypes=phenotypes)))
    exporter = TabularExporter()
    out = tmp_path / "out"
    exporter.export(exporter.discover_disorder_files(kb), output_dir=out)
    with (out / "assertions.tsv").open(encoding="utf-8") as stream:
        rows = [r for r in csv.DictReader(stream, delimiter="\t") if r["section"] == "phenotypes"]
    assert [r["subtype"] for r in rows] == ["", "A", "A; B", "A; B"]
