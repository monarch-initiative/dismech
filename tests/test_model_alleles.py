"""Tests for scripts/check_model_alleles.py (animal_models allele_terms / repository_stocks)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_gene_namespaces  # noqa: E402
import check_model_alleles as cma  # noqa: E402

KCNJ10_ALLELE = {
    "curie": "MGI:2182467",
    "label": "Kcnj10<tm1Lst>",
    "category": "biolink:SequenceVariant",
    "taxon": "NCBITaxon:10090",
    "source_label": "Kcnj10<sup>tm1Lst</sup>",
    "retrieved_at": "2026-12-09T00:00:00",
}
KCNJ10_GENE = dict(KCNJ10_ALLELE, curie="MGI:1194504", label="Kcnj10", category="biolink:Gene", source_label="Kcnj10")
ALLELES = {r["curie"]: r for r in (KCNJ10_ALLELE, KCNJ10_GENE)}
STOCKS = {
    "MMRRC:000209-UNC": {
        "stock": "MMRRC:000209-UNC",
        "provider": "MMRRC",
        "designation": "B6.129S1-Kcnj10tm1Lst/Mmnc",
        "alleles": "MGI:2182467",
        "states": "archived;embryo;sperm",
        "retrieved_at": "2026-12-09T00:00:00",
    },
    "MMRRC:099999-UCD": {
        "stock": "MMRRC:099999-UCD",
        "provider": "MMRRC",
        "designation": "some other line",
        "alleles": "MGI:1",
        "states": "sperm",
        "retrieved_at": "2026-12-09T00:00:00",
    },
}


def model(**overrides):
    m = {
        "name": "Kcnj10 knockout mouse",
        "species": "Mouse",
        "genes": [{"preferred_term": "Kcnj10", "term": {"id": "MGI:1194504", "label": "Kcnj10"}}],
        "allele_terms": [{"term": {"id": "MGI:2182467", "label": "Kcnj10<tm1Lst>"}}],
        "repository_stocks": ["MMRRC:000209-UNC"],
    }
    m.update(overrides)
    return {"animal_models": [m]}


def kinds(data):
    return [f.kind for f in cma.check_document(Path("x.yaml"), data, ALLELES, STOCKS)]


def test_valid_model_has_no_findings():
    assert kinds(model()) == []


def test_gene_id_in_allele_terms_is_not_an_allele():
    data = model(allele_terms=[{"term": {"id": "MGI:1194504", "label": "Kcnj10"}}], repository_stocks=[])
    assert kinds(data) == ["NOT_AN_ALLELE"]


def test_label_must_be_normalized_symbol():
    data = model(allele_terms=[{"term": {"id": "MGI:2182467", "label": "Kcnj10 tm1Lst"}}])
    assert "LABEL_MISMATCH" in kinds(data)


def test_uncached_allele_and_stock():
    data = model(allele_terms=[{"term": {"id": "MGI:42", "label": "X<y>"}}], repository_stocks=["JAX:000001"])
    assert kinds(data) == ["UNCACHED", "STOCK_UNCACHED"]


def test_allele_of_another_gene():
    data = model(genes=[{"term": {"id": "MGI:9", "label": "Kcnj16"}}])
    assert kinds(data) == ["ALLELE_GENE_MISMATCH"]


def test_allele_gene_check_skipped_without_mod_genes():
    data = model(genes=[{"term": {"id": "hgnc:6256", "label": "KCNJ10"}}])
    assert kinds(data) == []


def test_stock_needs_an_allele():
    data = model(allele_terms=[])
    assert kinds(data) == ["STOCK_WITHOUT_ALLELE"]


def test_stock_must_carry_a_model_allele():
    data = model(repository_stocks=["MMRRC:099999-UCD"])
    assert kinds(data) == ["STOCK_ALLELE_MISMATCH"]


def test_duplicates():
    a = {"term": {"id": "MGI:2182467", "label": "Kcnj10<tm1Lst>"}}
    data = model(allele_terms=[a, a], repository_stocks=["MMRRC:000209-UNC", "MMRRC:000209-UNC"])
    assert kinds(data) == ["DUPLICATE", "DUPLICATE"]


@pytest.mark.parametrize(
    ("label", "symbol"),
    [("Kcnj10<tm1Lst>", "Kcnj10"), ("Tg(Ptch1-EGFP)EZ56Gsat", None), ("ti282a", None)],
)
def test_allele_gene_symbol(label, symbol):
    assert cma.allele_gene_symbol(label) == symbol


def test_gene_namespace_gate_exempts_allele_terms_only():
    data = model()
    data["animal_models"][0]["notes_term"] = {"term": {"id": "MGI:2182467", "label": "Kcnj10<tm1Lst>"}}
    findings = check_gene_namespaces.check_document(Path("x.yaml"), data)
    locations = [f.location for f in findings if f.kind == "NON_HUMAN_OUTSIDE_MODEL"]
    assert locations and all("allele_terms" not in loc for loc in locations)


def test_committed_kb_passes():
    findings = cma.scan_repo()
    assert findings == [], [f"{f.path}: {f.location}: {f.kind}: {f.detail}" for f in findings]


def test_schema_slots_on_animal_model():
    schema = yaml.safe_load((ROOT / "src/dismech/schema/dismech.yaml").read_text())
    slots = schema["classes"]["AnimalModel"]["slots"]
    assert {"allele_terms", "repository_stocks", "alleles", "background"} <= set(slots)
    assert schema["slots"]["allele_terms"]["range"] == "AlleleDescriptor"
