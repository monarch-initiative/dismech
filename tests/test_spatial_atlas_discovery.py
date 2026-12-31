"""Offline tests for scripts/discover_spatial_atlas.py.

Every input is built inline; nothing reads kb/ or the network.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import discover_spatial_atlas
from discover_spatial_atlas import (
    TSV_FIELDS,
    Candidate,
    candidate_row,
    classify,
    discover,
    eligible_studies,
    entry_patterns,
    gse_uid,
    match_entry,
    spatial_gse_links,
    to_record,
)

ALZHEIMER = {"name": "Alzheimer Disease", "disease_term": {"term": {"id": "MONDO:0004975", "label": "Alzheimer disease"}}}


def study(**kw):
    base = {
        "id": "STA-00001",
        "t": "A paper",
        "dd": None,
        "s": "raw",
        "pmid": "111",
        "doi": "10.1/x",
        "pl": ["Visium"],
        "l": [["GEO", "GSE100", "https://example.org", "spatial_raw", 1]],
    }
    base.update(kw)
    return base


def geo(title, summary="10x Visium spatial transcriptomics of brain sections.", **kw):
    doc = {"accession": "GSE100", "title": title, "summary": summary, "taxon": "Homo sapiens",
           "n_samples": "8", "gdsType": "Expression profiling by high throughput sequencing", "pubmedids": []}
    doc.update(kw)
    return doc


def test_gse_uid_uses_the_gds_series_offset():
    assert gse_uid("GSE202322") == "200202322"


def test_only_spatial_geo_links_are_read_and_unverified_ones_on_request():
    s = study(l=[
        ["GEO", "GSE1", "", "spatial_raw", 1],
        ["GEO", "GSE2", "", "spatial_processed", 0],
        ["GEO", "GSE3", "", "scrna", 1],
        ["Zenodo", "10.5281/zenodo.1", "", "spatial_raw", 1],
    ])
    assert spatial_gse_links(s, include_unverified=False) == [("GSE1", True)]
    assert spatial_gse_links(s, include_unverified=True) == [("GSE1", True), ("GSE2", False)]


def test_reanalysis_and_controlled_studies_are_not_eligible():
    atlas = {"studies": [study(s="public_reuse"), study(s="controlled"), study(id="STA-2", s="processed")]}
    assert [s["id"] for s, _ in eligible_studies(atlas, include_unverified=False)] == ["STA-2"]


def test_possessive_title_matches_entry_without_one():
    studies = eligible_studies({"studies": [study(t="Spatial transcriptomics of Alzheimer's disease cortex")]}, False)
    cands = match_entry(ALZHEIMER, "Alzheimer_Disease", studies)
    assert [c.accession for c in cands] == ["GSE100"]
    assert cands[0].matched_in == ["paper_title"]


def test_accession_already_in_the_entry_is_skipped():
    entry = dict(ALZHEIMER, datasets=[{"accession": "geo:GSE100"}])
    studies = eligible_studies({"studies": [study(t="Alzheimer disease spatial atlas")]}, False)
    assert match_entry(entry, "Alzheimer_Disease", studies) == []


def _classified(entry, slug, paper_title, dd, geo_doc, verified=True):
    s = study(t=paper_title, dd=dd, l=[["GEO", "GSE100", "", "spatial_raw", int(verified)]])
    [cand] = match_entry(entry, slug, eligible_studies({"studies": [s]}, include_unverified=True))
    cand.geo = geo_doc
    classify(cand, *entry_patterns(entry, slug))
    return cand


def test_title_match_with_spatial_geo_record_is_approved():
    cand = _classified(ALZHEIMER, "Alzheimer_Disease", "Plaque niches in Alzheimer disease", None, geo("Brain sections"))
    assert (cand.relevance, cand.approved) == ("TITLE_MATCH", True)


def test_disease_named_only_by_the_atlas_field_is_not_approved():
    cand = _classified(ALZHEIMER, "Alzheimer_Disease", "Plaque niches in dementia", "Alzheimer disease", geo("Brain"))
    assert (cand.relevance, cand.approved) == ("DISEASE_FIELD", False)


def test_series_geo_does_not_describe_as_spatial_is_not_approved():
    cand = _classified(ALZHEIMER, "Alzheimer_Disease", "Alzheimer disease study", None,
                       geo("Knockdown in cultured cells", summary="Bulk RNA-seq after siRNA knockdown."))
    assert (cand.relevance, cand.approved) == ("GEO_NOT_SPATIAL", False)


def test_unverified_atlas_link_is_never_approved():
    cand = _classified(ALZHEIMER, "Alzheimer_Disease", "Alzheimer disease study", None, geo("Brain"), verified=False)
    assert (cand.relevance, cand.approved) == ("TITLE_MATCH", False)


def test_series_missing_from_geo_is_dropped():
    cand = _classified(ALZHEIMER, "Alzheimer_Disease", "Alzheimer disease study", None, None)
    assert (cand.relevance, cand.approved) == ("GEO_MISSING", False)


def test_sibling_disease_qualifier_is_vetoed():
    entry = {"name": "Acquired Angioedema"}
    cand = _classified(entry, "Acquired_Angioedema", "Spatial profiling of hereditary angioedema skin", None,
                       geo("Skin sections"))
    assert cand.relevance == "CONFLICT"
    assert not cand.approved


def test_record_takes_its_facts_from_geo_and_cites_the_atlas():
    cand = Candidate(accession="GSE100", atlas_ids=["STA-00001"], paper_pmids=["111"], atlas_platforms=["Visium"],
                     matched_in=["geo_title"], matched_phrase="Alzheimer Disease", link_verified=True,
                     geo=geo("GEO's own title", pubmedids=["222"]))
    rec = to_record(cand, snapshot="2026-12-28", retrieved="2026-12-31")
    assert rec["accession"] == "geo:GSE100"
    assert rec["title"] == "GEO's own title"
    assert rec["publication"] == "PMID:222"
    assert rec["data_type"] == "SPATIAL_TRANSCRIPTOMICS"
    assert rec["organism"]["term"]["id"] == "NCBITaxon:9606"
    assert rec["sample_count"] == 8
    assert "STA-00001" in rec["notes"] and "CC BY 4.0" in rec["notes"]


def test_record_falls_back_to_the_atlas_pmid_and_says_so():
    cand = Candidate(accession="GSE100", atlas_ids=["STA-00001"], paper_pmids=["111"], matched_in=["paper_title"],
                     matched_phrase="Alzheimer Disease", geo=geo("t"))
    rec = to_record(cand, snapshot="s", retrieved="r")
    assert rec["publication"] == "PMID:111"
    assert "GEO lists no PubMed link" in rec["notes"]


def test_worklist_row_covers_every_column_and_flattens_text():
    cand = Candidate(accession="GSE100", atlas_ids=["STA-1", "STA-2"], matched_in=["paper_title"],
                     matched_phrase="Alzheimer Disease", relevance="DISEASE_FIELD",
                     geo=geo("A title\twith a tab\nand a newline"))
    row = candidate_row("Alzheimer_Disease", cand)
    assert list(row) == TSV_FIELDS
    assert row["geo_title"] == "A title with a tab and a newline"
    assert row["atlas_ids"] == "STA-1,STA-2"
    assert row["approved"] == "no"


def test_rate_limited_lookup_is_unreached_not_missing(monkeypatch):
    monkeypatch.setattr(discover_spatial_atlas, "fetch_geo", lambda accs: ({}, set(accs)))
    atlas = {"studies": [study(t="Alzheimer disease spatial atlas")]}
    cache: dict = {}
    [cand] = discover(ALZHEIMER, "Alzheimer_Disease", atlas, include_unverified=False, geo_cache=cache)
    assert (cand.relevance, cand.approved) == ("GEO_UNREACHED", False)
    assert "GSE100" not in cache  # asked about again next time
