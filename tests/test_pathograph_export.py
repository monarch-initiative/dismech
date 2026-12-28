"""Tests for the Mondo-keyed pathograph exporter."""

import json
import tempfile
from pathlib import Path

from dismech.export.pathograph_export import (
    PathographExporter,
    _disorder_term_id,
    _iter_gene_ids,
    slugify,
)


def test_disorder_term_id_uppercases_and_handles_missing():
    assert (
        _disorder_term_id({"disease_term": {"term": {"id": "mondo:0010200"}}})
        == "MONDO:0010200"
    )
    assert _disorder_term_id({}) is None
    assert _disorder_term_id({"disease_term": {"term": {}}}) is None


def test_iter_gene_ids_collects_nested_and_skips_idless():
    node = {
        "meta": {
            "gene_terms": [
                {"label": "ATP7B", "id": "hgnc:870"},
                {"label": "NoId"},  # no id -> skipped
            ],
            "genetic_context": {
                "gene_terms": [{"label": "AHR", "id": "hgnc:348"}],
            },
        }
    }
    assert sorted(_iter_gene_ids(node)) == ["hgnc:348", "hgnc:870"]


def test_export_skips_disorders_without_mondo_or_edges():
    """A disorder with no Mondo id, and one with a Mondo but no edges, are skipped."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        inp = tmp_path / "in"
        inp.mkdir()
        # No disease_term -> no Mondo
        (inp / "no_mondo.yaml").write_text("name: No Mondo\n")
        # Has Mondo but no pathophysiology/edges -> empty graph
        (inp / "no_edges.yaml").write_text(
            "name: No Edges\ndisease_term:\n  term:\n    id: MONDO:9999999\n"
        )

        stats = PathographExporter().export(
            sorted(inp.glob("*.yaml")), tmp_path / "out"
        )

        assert stats["pathographs"] == 0
        assert stats["skipped_no_mondo"] == 1
        assert stats["skipped_no_graph"] == 1
        index = json.loads((tmp_path / "out" / "index.json").read_text())
        assert index == {}


def _gene_disorder(name: str, mondo: str, symbol: str, hgnc: str) -> str:
    """One causal edge, one HGNC-bound gene and two evidence items."""
    gene = f"{{preferred_term: {symbol}, term: {{id: {hgnc}, label: {symbol}}}}}"
    return (
        f"{_synthetic_disorder(name, mondo)}"
        f"- name: {symbol} Dysfunction\n"
        f"  gene: {gene}\n"
        "  downstream:\n"
        "  - target: Upstream Lesion\n"
        "  evidence:\n"
        "  - {reference: PMID:1, supports: SUPPORT, snippet: first quote}\n"
        "  - {reference: PMID:2, supports: SUPPORT, snippet: second quote}\n"
        "genetic:\n"
        f"- name: {symbol}\n"
        f"  gene_term: {gene}\n"
    )


def test_export_is_lossless_and_indexes_genes(tmp_path):
    """Every indexed file exists, and gene links are reverse-indexed."""
    inp, out = tmp_path / "in", tmp_path / "out"
    inp.mkdir()
    (inp / "a.yaml").write_text(
        _gene_disorder("Copper Disorder", "MONDO:0010200", "ATP7B", "hgnc:870")
    )
    (inp / "b.yaml").write_text(
        _gene_disorder("Lipid Disorder", "MONDO:0018150", "GBA1", "hgnc:4177")
    )
    stats = PathographExporter().export(sorted(inp.glob("*.yaml")), out)

    index = json.loads((out / "index.json").read_text())
    by_gene = json.loads((out / "by_gene.json").read_text())

    # Every file referenced by the index exists on disk (no clobbering).
    for entries in index.values():
        for entry in entries:
            assert (out / entry["file"]).exists()

    graph = json.loads((out / index["MONDO:0010200"][0]["file"]).read_text())
    assert graph["edges"]
    assert by_gene == {"hgnc:870": ["MONDO:0010200"], "hgnc:4177": ["MONDO:0018150"]}
    assert stats["pathographs"] == 2


def test_nodes_carry_evidence_references(tmp_path):
    """Nodes re-attach the evidence references (not just the count)."""
    inp, out = tmp_path / "in", tmp_path / "out"
    inp.mkdir()
    (inp / "a.yaml").write_text(
        _gene_disorder("Copper Disorder", "MONDO:0010200", "ATP7B", "hgnc:870")
    )
    PathographExporter().export([inp / "a.yaml"], out)
    index = json.loads((out / "index.json").read_text())
    graph = json.loads((out / index["MONDO:0010200"][0]["file"]).read_text())

    meta = next(n for n in graph["nodes"] if n["id"] == "ATP7B Dysfunction")["meta"]
    assert [e["reference"] for e in meta["evidence"]] == ["PMID:1", "PMID:2"]
    assert meta["evidence_count"] == 2


def _synthetic_disorder(name: str, mondo: str) -> str:
    """A minimal disorder with one causal edge, so the exporter emits a pathograph."""
    return (
        f"name: {name}\n"
        "disease_term:\n"
        "  term:\n"
        f"    id: {mondo}\n"
        "pathophysiology:\n"
        "- name: Upstream Lesion\n"
        "  downstream:\n"
        "  - target: Downstream Consequence\n"
        "- name: Downstream Consequence\n"
    )


def test_colliding_mondo_ids_get_distinct_files():
    """Two distinct disorders sharing a Mondo id each get their own file.

    The fixture is synthetic on purpose. This used to export two live kb entries
    that both bound ``MONDO:0001056``, which made a *defect* the premise of the
    test: a shared ``disease_term`` that does not say how it is shared is what
    ``just check-shared-disease-terms`` gates. Re-anchoring either entry — which
    is the fix for that defect — left one entry under the id and broke this test
    for a change that had nothing to do with the exporter (#13465, #13029).
    """
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        inp = tmp_path / "in"
        inp.mkdir()
        out = tmp_path / "out"
        shared = "MONDO:0001056"
        for stem, label in (("first", "First Disorder"), ("second", "Second Disorder")):
            (inp / f"{stem}.yaml").write_text(
                _synthetic_disorder(label, shared), encoding="utf-8"
            )

        PathographExporter().export(sorted(inp.glob("*.yaml")), out)
        index = json.loads((out / "index.json").read_text())

        entries = index[shared]
        assert len(entries) == 2
        files = {e["file"] for e in entries}
        assert len(files) == 2  # distinct, not clobbered
        for f in files:
            assert (out / f).exists()


def test_slugify():
    assert slugify("22q11.2 Deletion (Syndrome)/X") == "22q11.2_Deletion_Syndrome_X"
