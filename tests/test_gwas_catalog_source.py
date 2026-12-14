"""Tests for the NHGRI-EBI GWAS Catalog structured-database source.

All tests run offline. ``tests/data/gwas_catalog/`` holds REST API v2
responses saved for GCST001720 (Nyholt et al. 2012, endometriosis): the study,
its associations, each association's ``/loci`` resource, the publication and
the API's ``/metadata`` release stamp. A fake client serves them.
"""

from __future__ import annotations

import json
from pathlib import Path

import httpx
import pytest

from dismech.reference_cache_frontmatter import check_cache_file
from dismech.structured_sources import gwas_catalog
from dismech.structured_sources.gwas_catalog import (
    GWASCatalogClient,
    GWASCatalogSource,
    StudyNotFound,
    normalize_identifier,
    parse_association,
    reported_genes_from_loci,
)

DATA_DIR = Path(__file__).parent / "data" / "gwas_catalog"


def _load(name: str) -> dict:
    return json.loads((DATA_DIR / name).read_text(encoding="utf-8"))


class FixtureClient(GWASCatalogClient):
    """Serves saved API responses; records every path requested."""

    def __init__(self) -> None:
        super().__init__(min_interval=0)
        self.requests: list[tuple[str, dict | None]] = []

    def get(self, path: str, params: dict | None = None) -> dict | None:
        self.requests.append((path, params))
        if path == "/studies/GCST001720":
            return _load("study_GCST001720.json")
        if path.startswith("/studies/"):
            return None
        if path == "/associations":
            if params and params.get("accession_id") == "GCST001720":
                return _load("associations_GCST001720.json")
            return {"page": {"size": 200, "totalElements": 0, "totalPages": 0}}
        if path.startswith("/associations/") and path.endswith("/loci"):
            association_id = path.split("/")[2]
            return _load(f"loci_{association_id}.json")
        if path == "/publications/23104006":
            return _load("publication_23104006.json")
        if path == "/metadata":
            return _load("metadata.json")
        raise AssertionError(f"unexpected request {path} {params}")


@pytest.fixture
def source(tmp_path):
    return GWASCatalogSource(tmp_path, cache_dir=tmp_path, client=FixtureClient())


@pytest.fixture
def entry(source):
    return source.serialize("GCST:GCST001720")


# ----- identifiers -----


@pytest.mark.parametrize(
    "identifier",
    ["GCST:GCST001720", "GCST001720", "gcst:gcst001720", " GCST:001720 ", "001720"],
)
def test_normalize_identifier_accepts_the_usual_spellings(identifier):
    assert normalize_identifier(identifier) == "GCST001720"


@pytest.mark.parametrize("identifier", ["", "GCST:", "PMID:23104006", "GCST12", "GCSTabc"])
def test_normalize_identifier_rejects_non_accessions(identifier):
    with pytest.raises(KeyError):
        normalize_identifier(identifier)


# ----- cache entry -----


def test_cache_entry_identity_and_frontmatter(entry):
    metadata = _load("metadata.json")
    assert entry.reference_id == "GCST:GCST001720"
    assert entry.filename() == "GCST_GCST001720.md"
    assert entry.title == "GWAS Catalog GCST001720: Endometriosis"
    assert entry.content_type == "structured_record"
    assert entry.extra_frontmatter["database"] == "NHGRI-EBI GWAS Catalog"
    assert entry.extra_frontmatter["year"] == "2012"
    # The release the rows were read from, so a quoted row can be aged.
    assert entry.extra_frontmatter["source_snapshot"] == metadata["data_release_date"]


def test_study_table_carries_publication_and_samples(entry):
    body = entry.body
    assert "| Accession | GCST001720 |" in body
    assert "| Mapped trait(s) | endometriosis (MONDO:0005133) |" in body
    assert "PMID:23104006 (Nyholt DR et al.;" in body
    assert "| Associations | 7 (6 at p <= 5e-8) |" in body


def test_association_row_is_a_quotable_substring(entry):
    """The row a curator quotes for the 12q22 locus, reported gene first."""
    assert (
        "| rs10859871-C | 5e-13 | OR 1.2 | 1.14-1.26 | 0.295 | VEZT | "
        "MIR3685, RNU6-735P | 12:95318100 |" in entry.body
    )


def test_reported_and_mapped_genes_are_kept_apart(entry):
    """The two gene columns are different claims and must not be merged."""
    row = next(line for line in entry.body.splitlines() if "rs10859871-C" in line)
    cells = [cell.strip() for cell in row.strip("|").split("|")]
    assert cells[5] == "VEZT"  # reported by the authors
    assert cells[6] == "MIR3685, RNU6-735P"  # mapped by position
    # A locus with no reported gene says so rather than borrowing the mapped one.
    row = next(line for line in entry.body.splitlines() if "rs7739264-T" in line)
    cells = [cell.strip() for cell in row.strip("|").split("|")]
    assert cells[5] == "NR"
    assert cells[6] == "LNC-LBCS"


def test_rows_split_at_genome_wide_significance(entry):
    body = entry.body
    genome_wide, other = body.split("## Other reported associations (p > 5e-8)")
    assert "rs4141819-C | 9e-8" in other
    assert "rs4141819-C" not in genome_wide
    assert "rs13394619-G | 6e-9" in genome_wide


def test_rows_are_ordered_by_p_value(entry):
    section = entry.body.split("## Associations at genome-wide significance")[1]
    section = section.split("##")[0]
    variants = [
        line.split("|")[1].strip()
        for line in section.splitlines()
        if line.startswith("| rs")
    ]
    assert variants[0] == "rs10859871-C"  # 5e-13
    assert variants[-1] == "rs13394619-G"  # 6e-9


def test_every_row_carries_the_catalog_association_id(entry):
    rows = [line for line in entry.body.splitlines() if line.startswith("| rs")]
    assert len(rows) == 7
    ids = {row.strip("|").split("|")[-1].strip() for row in rows}
    assert len(ids) == 7
    assert all(i.isdigit() for i in ids)


def test_rows_carry_no_square_brackets(entry):
    """A bracket in a snippet is read as an editorial insertion and stripped,
    so the Catalog's bracketed CI and SNP count must not reach a table row."""
    rows = [line for line in entry.body.splitlines() if line.startswith("|")]
    assert rows
    assert not any("[" in row or "]" in row for row in rows)
    assert "| Platform (SNPs passing QC) | Illumina (407632) |" in entry.body


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("[1.14-1.26]", "1.14-1.26"),
        ("1.12–1.19", "1.12–1.19"),
        ("Illumina [407632]", "Illumina (407632)"),
        ("Affymetrix,Illumina [up to 6979035] (imputed)", "Affymetrix,Illumina (up to 6979035) (imputed)"),
        ("[a] and [b]", "(a) and (b)"),
    ],
)
def test_unbracket(raw, expected):
    assert gwas_catalog._unbracket(raw) == expected


def test_serialization_is_deterministic(source):
    a = source.serialize("GCST001720").render()
    b = source.serialize("GCST:GCST001720").render()
    assert a == b


def test_written_file_meets_the_cache_contract(source, tmp_path):
    path = source.write_cache_file("GCST:GCST001720", tmp_path)
    assert path.name == "GCST_GCST001720.md"
    assert check_cache_file(path) is None
    assert list(source.identifiers()) == ["GCST001720"]


def test_unknown_study_raises_a_key_error(source):
    """A KeyError is what the rebuild command reports as a skipped id."""
    with pytest.raises(StudyNotFound) as excinfo:
        source.serialize("GCST:GCST99999999")
    assert "https://www.ebi.ac.uk/gwas/studies/GCST99999999" in str(excinfo.value)


def test_reported_genes_can_be_skipped(tmp_path):
    client = FixtureClient()
    source = GWASCatalogSource(
        tmp_path, cache_dir=tmp_path, client=client, fetch_reported_genes=False
    )
    body = source.serialize("GCST001720").body
    assert not any(path.endswith("/loci") for path, _ in client.requests)
    assert "| rs10859871-C | 5e-13 | OR 1.2 | 1.14-1.26 | 0.295 | NR |" in body


# ----- parsing details -----


def test_parse_association_blanks_catalog_placeholders():
    association = parse_association(
        {
            "association_id": 1,
            "snp_effect_allele": ["rs1-A"],
            "pvalue_mantissa": 2,
            "pvalue_exponent": -9,
            "or_value": None,
            "beta": "0.05 unit increase",
            "range": "[0.03-0.07]",
            "risk_frequency": "NR",
            "mapped_genes": [],
            "locations": [],
        }
    )
    assert association.cells() == (
        "rs1-A",
        "2e-9",
        "beta 0.05 unit increase",
        "[0.03-0.07]",
        "NR",
        "NR",
        "NR",
        "NR",
        "1",
    )
    assert association.is_genome_wide


def test_reported_genes_from_loci_deduplicates_in_order():
    loci = {
        "_embedded": {
            "loci": [
                {"author_reported_genes": [{"gene_name": "CDKN2A"}, {"gene_name": "CDKN2B"}]},
                {"author_reported_genes": [{"gene_name": "CDKN2A"}]},
            ]
        }
    }
    assert reported_genes_from_loci(loci) == ["CDKN2A", "CDKN2B"]


# ----- HTTP client -----


def test_client_pages_through_associations(monkeypatch):
    client = GWASCatalogClient(min_interval=0)
    pages = {
        0: {"_embedded": {"associations": [{"association_id": 1}]}, "page": {"totalPages": 2}},
        1: {"_embedded": {"associations": [{"association_id": 2}]}, "page": {"totalPages": 2}},
    }
    monkeypatch.setattr(client, "get", lambda path, params=None: pages[params["page"]])
    assert [r["association_id"] for r in client.associations("GCST1")] == [1, 2]


def test_client_retries_rate_limit_then_succeeds(monkeypatch):
    monkeypatch.setattr(gwas_catalog.time, "sleep", lambda seconds: None)
    responses = iter(
        [
            httpx.Response(429, headers={"Retry-After": "1"}),
            httpx.Response(503),
            httpx.Response(200, json={"accession_id": "GCST1"}),
        ]
    )
    client = GWASCatalogClient(min_interval=0)
    client._client = httpx.Client(
        transport=httpx.MockTransport(lambda request: next(responses))
    )
    assert client.get("/studies/GCST1") == {"accession_id": "GCST1"}


def test_client_returns_none_on_404_and_raises_after_retries(monkeypatch):
    monkeypatch.setattr(gwas_catalog.time, "sleep", lambda seconds: None)
    client = GWASCatalogClient(min_interval=0, retries=2)
    client._client = httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(404)))
    assert client.get("/studies/GCST1") is None
    client._client = httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(429)))
    with pytest.raises(httpx.HTTPStatusError):
        client.get("/studies/GCST1")


def test_legacy_v1_api_is_not_used():
    """The v1 REST API answers 410 Gone; every request must go to v2."""
    assert gwas_catalog.API_BASE.endswith("/gwas/rest/api/v2")
