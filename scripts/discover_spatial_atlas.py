#!/usr/bin/env python3
"""Find spatial transcriptomics datasets for a dismech disease in the Spatial
Transcriptomics Data Atlas.

The atlas (https://spatial.kilianmaire.com, annotations CC BY 4.0, by Kilian
Maire) indexes published spatial transcriptomics studies. A language-model agent
read each paper and recorded its tissue, platform and disease, and whether the
authors deposited spatial data, with links to those deposits. Its whole index is
one JSON file, so this script downloads it and matches locally, the way
``discover_ega.py`` does for EGA.

GEO search finds spatial series poorly: GEO's ``gdstype`` has no value for a
spatial assay, so a Visium series is filed as "Expression profiling by high
throughput sequencing" like any bulk RNA-seq series. The atlas knows the series
is spatial because it read the paper.

What the atlas does *not* guarantee
-----------------------------------
Every field was filled by a model, so nothing here is trusted on its own. A
spot check of 20 GEO links found that links the atlas marks as unverified were
wrong noticeably often (a bulk knockdown series and a genome-binding series
were both listed as raw spatial data, and GEO did not return a third). So:

* Only links the atlas marks as verified are read, unless
  ``--include-unverified``; unverified ones are never auto-approved.
* Every candidate is re-read from GEO. The record's title, organism and sample
  count come from GEO, never from the atlas; so does its publication, unless
  GEO lists none, when the notes say the PMID is the atlas's. A series GEO does
  not return is ``GEO_MISSING``, and one GEO could not be asked about (a rate
  limit, say) is ``GEO_UNREACHED``; neither is approved.
* The candidate is auto-approved only if GEO's own title or summary describes a
  spatial assay. A series the atlas calls spatial and GEO does not is reported
  as ``GEO_NOT_SPATIAL`` and left unapproved.

Matching
--------
The disease must be named by the GEO series title or the paper title, using the
same narrow matcher as the EGA, ArrayExpress and OmicsDI scripts
(:mod:`disease_title_match`), including the sibling-disease veto. That is
``TITLE_MATCH``. A study whose disease is named only in the atlas's own
disease field is ``DISEASE_FIELD``: listed for a person to read, never
approved, because that field is the model's reading of the paper.

A dataset existing still does not make it about the right disease. Relevance
triage remains a required manual step; see docs/dataset-curation.md.

Usage
-----
    uv run python scripts/discover_spatial_atlas.py --refresh
    uv run python scripts/discover_spatial_atlas.py Pancreatic_Ductal_Adenocarcinoma
    uv run python scripts/discover_spatial_atlas.py --all            # which entries have candidates
    uv run python scripts/discover_spatial_atlas.py --slugs-file x.txt --out proposals.json
    uv run python scripts/discover_spatial_atlas.py --all --tsv candidates.tsv   # full worklist
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_dataset_records import ORGANISMS, trim_summary
from discover_datasets import EUTILS, map_data_type, refine_data_type
from disease_title_match import compile_phrases, entry_phrases, match_title

from dismech import kb_cache

REPO_ROOT = Path(__file__).resolve().parents[1]
KB_DIR = REPO_ROOT / "kb" / "disorders"
DATA_DIR = REPO_ROOT / "data" / "spatial_atlas"
INDEX_PATH = DATA_DIR / "atlas.json"
ATLAS_URL = "https://spatial.kilianmaire.com/data/atlas.json"
ATLAS_SITE = "https://spatial.kilianmaire.com"
USER_AGENT = "dismech-dataset-discovery (https://github.com/monarch-initiative/dismech)"

# The atlas's data-availability values for "the authors deposited spatial data
# that can be downloaded". Re-analyses of public data, controlled access and
# "on request" are excluded: the first is somebody else's dataset, the other
# two cannot be checked against GEO.
DOWNLOADABLE = {"raw", "processed"}
SPATIAL_LINK_KINDS = {"spatial_raw", "spatial_processed"}
GSE_RE = re.compile(r"^GSE\d+$")

# "Alzheimer's disease" in a title against the entry "Alzheimer Disease": the
# shared matcher's word boundary does not bridge a possessive, which hid almost
# every Alzheimer study in the atlas. Possessives are dropped from both sides
# before matching. This is local to this script; disease_title_match is shared
# by the EGA, ArrayExpress and OmicsDI scripts and is left as it is.
POSSESSIVE_RE = re.compile(r"(?<=\w)['\u2019]s\b")

# GEO's ``gds`` database gives a series the uid 200000000 + its GSE number, so
# a GSE can be summarized without a search request first.
GDS_SERIES_OFFSET = 200_000_000

# A spatial assay named in GEO's own title or summary. Same wording as the
# SPATIAL_TRANSCRIPTOMICS pattern in discover_datasets.ASSAY_PATTERNS, extended
# with platforms the atlas indexes that GEO summaries name by brand.
GEO_SPATIAL_RE = re.compile(
    r"\b(spatial(?:ly)?(?:[- ]?(?:resolved|transcriptom\w*|gene expression|profil\w*)|"
    r"(?:\W+\w+){0,5}\W+transcriptom\w*)|visium|geomx|digital spatial profil\w*|"
    r"merfish|xenium|cosmx|slide[- ]?seq\w*|stereo[- ]?seq|seqfish\w*|starmap|"
    r"dbit[- ]?seq|curio|in situ sequencing|molecular cartography)\b",
    re.IGNORECASE,
)


@dataclass
class Candidate:
    accession: str  # GSE123
    atlas_ids: list[str] = field(default_factory=list)
    paper_titles: list[str] = field(default_factory=list)
    paper_pmids: list[str] = field(default_factory=list)
    paper_dois: list[str] = field(default_factory=list)
    atlas_diseases: list[str] = field(default_factory=list)
    atlas_platforms: list[str] = field(default_factory=list)
    link_verified: bool = False
    matched_in: list[str] = field(default_factory=list)  # paper_title / atlas_disease / geo_title
    matched_phrase: str = ""
    conflict: str = ""
    geo: dict | None = None
    # TITLE_MATCH / DISEASE_FIELD / CONFLICT / GEO_NOT_SPATIAL / GEO_MISSING / GEO_UNREACHED
    relevance: str = ""
    approved: bool = False


def http_json(url: str, retries: int = 3):
    last: Exception | None = None
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return json.loads(resp.read().decode("utf-8", "replace"))
        except Exception as exc:  # network errors of every kind are retried
            last = exc
            time.sleep(1.5 * (attempt + 1))
    print(f"WARN  request failed: {url} ({last})", file=sys.stderr)
    return None


def refresh_index() -> dict:
    data = http_json(ATLAS_URL)
    if not data or "studies" not in data:
        sys.exit(f"Could not download {ATLAS_URL}")
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    INDEX_PATH.write_text(json.dumps(data) + "\n")
    (DATA_DIR / "RETRIEVED").write_text(dt.datetime.now(dt.UTC).date().isoformat() + "\n")
    print(f"Wrote {INDEX_PATH}: {len(data['studies'])} studies, atlas snapshot {data.get('generated')}")
    return data


def load_index() -> dict:
    if not INDEX_PATH.exists():
        sys.exit(f"{INDEX_PATH} not found; run with --refresh first.")
    return json.loads(INDEX_PATH.read_text())


def spatial_gse_links(study: dict, include_unverified: bool) -> list[tuple[str, bool]]:
    """(GSE accession, verified) for each deposited spatial GEO series of a study.

    A link is ``[repository, accession, url, kind, verified]`` in the atlas JSON.
    """
    out = []
    for link in study.get("l") or []:
        if len(link) < 5:
            continue
        acc, kind, verified = (link[1] or "").strip(), link[3], bool(link[4])
        if kind not in SPATIAL_LINK_KINDS or not GSE_RE.match(acc):
            continue
        if verified or include_unverified:
            out.append((acc, verified))
    return out


def eligible_studies(atlas: dict, include_unverified: bool) -> list[tuple[dict, list[tuple[str, bool]]]]:
    rows = []
    for study in atlas.get("studies") or []:
        if study.get("s") not in DOWNLOADABLE:
            continue
        links = spatial_gse_links(study, include_unverified)
        if links:
            rows.append((study, links))
    return rows


def existing_accessions(entry: dict) -> set[str]:
    have = set()
    for ds in entry.get("datasets") or []:
        acc = str((ds or {}).get("accession") or "")
        have.add(acc.split(":", 1)[-1].upper())
    return have


def drop_possessives(text: str) -> str:
    return POSSESSIVE_RE.sub("", text)


def entry_patterns(entry: dict, slug: str):
    """Compiled title patterns and qualifier cores for one entry, possessives dropped."""
    phrases, cores = entry_phrases(entry, slug)
    phrases = list(dict.fromkeys(drop_possessives(p) for p in phrases))
    cores = [(drop_possessives(core), stripped) for core, stripped in cores]
    return compile_phrases(phrases), cores


def names_disease(text: str, patterns, cores) -> tuple[str, str]:
    return match_title(drop_possessives(text), patterns, cores)


def match_entry(entry: dict, slug: str, studies: list[tuple[dict, list[tuple[str, bool]]]]) -> list[Candidate]:
    """Atlas candidates for one entry, before GEO is consulted."""
    patterns, cores = entry_patterns(entry, slug)
    if not patterns:
        return []
    have = existing_accessions(entry)

    by_acc: dict[str, Candidate] = {}
    for study, links in studies:
        found = []
        for where, text in (("paper_title", study.get("t") or ""), ("atlas_disease", study.get("dd") or "")):
            matched, conflict = names_disease(text, patterns, cores)
            if matched:
                found.append((where, matched, conflict))
        if not found:
            continue
        for acc, verified in links:
            if acc.upper() in have:
                continue
            cand = by_acc.setdefault(acc, Candidate(accession=acc))
            cand.link_verified = cand.link_verified or verified
            if study.get("id") and study["id"] not in cand.atlas_ids:
                cand.atlas_ids.append(study["id"])
                cand.paper_titles.append(study.get("t") or "")
                if study.get("pmid"):
                    cand.paper_pmids.append(str(study["pmid"]))
                if study.get("doi"):
                    cand.paper_dois.append(study["doi"])
                if study.get("dd"):
                    cand.atlas_diseases.append(study["dd"])
                for p in study.get("dpl") or study.get("pl") or []:
                    if p not in cand.atlas_platforms:
                        cand.atlas_platforms.append(p)
            for where, matched, conflict in found:
                if where not in cand.matched_in:
                    cand.matched_in.append(where)
                if not cand.matched_phrase or (where == "paper_title" and not conflict):
                    cand.matched_phrase = matched
                cand.conflict = cand.conflict or conflict
    return list(by_acc.values())


def gse_uid(acc: str) -> str:
    return str(GDS_SERIES_OFFSET + int(acc[3:]))


def fetch_geo(accessions: list[str]) -> tuple[dict[str, dict], set[str]]:
    """GEO esummary for each GSE.

    Returns (records keyed by accession, accessions GEO could not be asked
    about). A series GEO answered for but did not return is in neither: it is
    missing from GEO. One whose request failed, for instance on HTTP 429, is in
    the second set, so a rate limit is never reported as a missing series.
    """
    out: dict[str, dict] = {}
    unreached: set[str] = set()
    accs = sorted(set(accessions))
    pause = 0.12 if os.environ.get("NCBI_API_KEY") else 0.4
    for i in range(0, len(accs), 50):
        chunk = accs[i : i + 50]
        params = {"db": "gds", "id": ",".join(gse_uid(a) for a in chunk), "retmode": "json"}
        if os.environ.get("NCBI_API_KEY"):
            params["api_key"] = os.environ["NCBI_API_KEY"]
        url = f"{EUTILS}/esummary.fcgi?{urllib.parse.urlencode(params)}"
        data = http_json(url)
        # A failed request (None) or a rate-limit reply (JSON with an "error"
        # and no "result") is retried with a longer wait each time.
        for attempt in range(4):
            if data is not None and "result" in data:
                break
            time.sleep(3.0 * 2**attempt)
            data = http_json(url)
        if data is None or "result" not in data:
            reason = "no response" if data is None else data.get("error")
            print(f"WARN  GEO could not be asked about {', '.join(chunk)}: {reason}", file=sys.stderr)
            unreached.update(chunk)
        else:
            result = data["result"]
            for uid in result.get("uids") or []:
                doc = result.get(uid) or {}
                acc = doc.get("accession") or ""
                if acc in chunk:
                    out[acc] = doc
        time.sleep(pause)
    return out, unreached


def classify(cand: Candidate, patterns, cores) -> None:
    """Set relevance and approval once GEO's record is attached."""
    if cand.geo is None:
        cand.relevance, cand.approved = "GEO_MISSING", False
        return
    geo_title = cand.geo.get("title") or ""
    matched, conflict = names_disease(geo_title, patterns, cores)
    if matched and "geo_title" not in cand.matched_in:
        cand.matched_in.insert(0, "geo_title")
        cand.matched_phrase = matched
    cand.conflict = cand.conflict or conflict

    if cand.conflict:
        cand.relevance = "CONFLICT"
    elif not GEO_SPATIAL_RE.search(f"{geo_title} {cand.geo.get('summary') or ''}"):
        cand.relevance = "GEO_NOT_SPATIAL"
    elif {"geo_title", "paper_title"} & set(cand.matched_in):
        cand.relevance = "TITLE_MATCH"
    else:
        cand.relevance = "DISEASE_FIELD"
    cand.approved = cand.relevance == "TITLE_MATCH" and cand.link_verified


def discover(entry: dict, slug: str, atlas: dict, include_unverified: bool, geo_cache: dict | None = None) -> list[Candidate]:
    studies = eligible_studies(atlas, include_unverified)
    cands = match_entry(entry, slug, studies)
    if not cands:
        return []
    patterns, cores = entry_patterns(entry, slug)
    geo_cache = {} if geo_cache is None else geo_cache
    missing = [c.accession for c in cands if c.accession not in geo_cache]
    unreached: set[str] = set()
    if missing:
        fetched, unreached = fetch_geo(missing)
        for acc in missing:
            if acc not in unreached:  # an unreached series is asked about again next time
                geo_cache[acc] = fetched.get(acc)
    for cand in cands:
        cand.geo = geo_cache.get(cand.accession)
        classify(cand, patterns, cores)
        if cand.accession in unreached:
            cand.relevance, cand.approved = "GEO_UNREACHED", False
    order = ["TITLE_MATCH", "DISEASE_FIELD", "GEO_NOT_SPATIAL", "CONFLICT", "GEO_MISSING", "GEO_UNREACHED"]
    cands.sort(key=lambda c: (order.index(c.relevance), not c.approved, c.accession))
    return cands


def to_record(cand: Candidate, snapshot: str, retrieved: str) -> dict:
    """A Dataset record whose facts come from GEO; the atlas supplies provenance only."""
    geo = cand.geo or {}
    rec: dict = {"accession": f"geo:{cand.accession}", "title": geo.get("title") or ""}
    summary = trim_summary(geo.get("summary") or "")
    if summary:
        rec["description"] = summary
    org = ORGANISMS.get((geo.get("taxon") or "").strip().lower())
    if org:
        pref, tid, label = org
        rec["organism"] = {"preferred_term": pref, "term": {"id": tid, "label": label}}
    gds_type = geo.get("gdsType") or geo.get("gdstype") or ""
    data_type = refine_data_type(gds_type, f"{geo.get('title', '')} {geo.get('summary', '')}",
                                 map_data_type(gds_type), geo.get("title") or "")
    rec["data_type"] = data_type if data_type in {"SPATIAL_TRANSCRIPTOMICS", "MULTI_OMICS"} else "SPATIAL_TRANSCRIPTOMICS"
    try:
        n = int(geo.get("n_samples") or 0)
    except (TypeError, ValueError):
        n = 0
    if n:
        rec["sample_count"] = n
    geo_pmids = [str(p) for p in (geo.get("pubmedids") or []) if p]
    if geo_pmids:
        rec["publication"] = f"PMID:{geo_pmids[0]}"
        pub_note = "The publication is GEO's own PubMed link."
    elif cand.paper_pmids:
        rec["publication"] = f"PMID:{cand.paper_pmids[0]}"
        pub_note = "GEO lists no PubMed link; the publication is the paper the atlas attributes the deposit to."
    else:
        pub_note = "Neither GEO nor the atlas gives a PubMed ID."

    where = {"geo_title": "the GEO series title", "paper_title": "the paper title",
             "atlas_disease": "the atlas's disease field"}
    named_by = " and ".join(where[w] for w in cand.matched_in if w in where)
    platforms = ", ".join(cand.atlas_platforms) or "unspecified"
    today = dt.datetime.now(dt.UTC).date().isoformat()
    rec["notes"] = (
        f"Listed as deposited spatial data in the Spatial Transcriptomics Data Atlas ({ATLAS_SITE}, "
        f"annotations CC BY 4.0, Kilian Maire; atlas record {', '.join(cand.atlas_ids)}, snapshot {snapshot}, "
        f"retrieved {retrieved}); atlas platform: {platforms}. Matched because {named_by} "
        f"{'names' if len(cand.matched_in) == 1 else 'name'} the disease "
        f"(\"{cand.matched_phrase}\"). Title, organism and sample count are GEO's own values, and GEO's title or "
        f"summary was confirmed to describe a spatial assay, via NCBI E-utilities on {today}. {pub_note} "
        f"Found with scripts/discover_spatial_atlas.py."
    )
    return rec


TSV_FIELDS = [
    "slug", "accession", "relevance", "approved", "atlas_link_verified", "matched_in", "matched_phrase",
    "conflict", "geo_title", "geo_organism", "geo_samples", "atlas_ids", "atlas_platforms", "atlas_diseases",
    "paper_pmids", "paper_dois",
]


def candidate_row(slug: str, c: Candidate) -> dict:
    """One worklist row. Text fields have tabs and newlines flattened."""
    geo = c.geo or {}

    def flat(value) -> str:
        return re.sub(r"\s+", " ", str(value or "")).strip()

    return {
        "slug": slug,
        "accession": f"geo:{c.accession}",
        "relevance": c.relevance,
        "approved": "yes" if c.approved else "no",
        "atlas_link_verified": "yes" if c.link_verified else "no",
        "matched_in": ",".join(c.matched_in),
        "matched_phrase": flat(c.matched_phrase),
        "conflict": flat(c.conflict),
        "geo_title": flat(geo.get("title")),
        "geo_organism": flat(geo.get("taxon")),
        "geo_samples": flat(geo.get("n_samples")),
        "atlas_ids": ",".join(c.atlas_ids),
        "atlas_platforms": ",".join(c.atlas_platforms),
        "atlas_diseases": flat("; ".join(c.atlas_diseases)),
        "paper_pmids": ",".join(c.paper_pmids),
        "paper_dois": ",".join(c.paper_dois),
    }


def iter_slugs(args) -> list[str]:
    if args.all:
        return sorted(p.stem for p in KB_DIR.glob("*.yaml") if not p.name.endswith(".history.yaml"))
    if args.disorder:
        return [args.disorder]
    if args.slugs_file:
        return [s.strip() for s in args.slugs_file.read_text().splitlines() if s.strip()]
    return []


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("disorder", nargs="?", help="KB entry slug, e.g. Pancreatic_Ductal_Adenocarcinoma")
    ap.add_argument("--slugs-file", type=Path)
    ap.add_argument("--all", action="store_true", help="every kb/disorders entry; prints a census")
    ap.add_argument("--out", type=Path, help="write a proposals file for build_dataset_records.py apply")
    ap.add_argument("--refresh", action="store_true", help="download the atlas index first")
    ap.add_argument("--include-unverified", action="store_true",
                    help="also read links the atlas marks unverified (never auto-approved)")
    ap.add_argument("--max-per-entry", type=int, default=5, help="approved records per entry in --out")
    ap.add_argument("--tsv", type=Path, help="write every candidate, approved or not, one row each")
    args = ap.parse_args()

    if args.refresh:
        atlas = refresh_index()
        if not (args.disorder or args.slugs_file or args.all):
            return 0
    else:
        atlas = load_index()
    kb_cache.default_off()
    snapshot = str(atlas.get("generated") or "unknown")
    retrieved_path = DATA_DIR / "RETRIEVED"
    retrieved = retrieved_path.read_text().strip() if retrieved_path.exists() else "unknown"

    slugs = iter_slugs(args)
    if not slugs:
        ap.error("pass a disorder slug, --slugs-file or --all")

    geo_cache: dict = {}
    proposals, census, rows = [], [], []
    tallies: dict[str, int] = {}
    for i, slug in enumerate(slugs, 1):
        path = KB_DIR / f"{slug}.yaml"
        if not path.exists():
            print(f"WARN  {path} not found", file=sys.stderr)
            continue
        entry = kb_cache.load_document(path) or {}
        cands = discover(entry, slug, atlas, args.include_unverified, geo_cache)
        for c in cands:
            tallies[c.relevance] = tallies.get(c.relevance, 0) + 1
        if not cands:
            continue
        approved = [c for c in cands if c.approved]
        census.append((slug, len(approved), len(cands)))
        rows.extend(candidate_row(slug, c) for c in cands)

        if args.out:
            if approved:
                proposals.append({
                    "slug": slug,
                    "disease_name": (entry.get("name") or slug).replace("_", " "),
                    "n_candidates": len(cands),
                    "records": [
                        {"approved": True, "matched_phrase": c.matched_phrase,
                         "record": to_record(c, snapshot, retrieved)}
                        for c in approved[: args.max_per_entry]
                    ],
                })
        elif not args.all:
            for c in cands:
                flag = "OK  " if c.approved else c.relevance[:4]
                title = ((c.geo or {}).get("title") or c.paper_titles[0])[:90]
                print(f"  [{flag}] {slug}: geo:{c.accession}  {title}")
                detail = f"named in {', '.join(c.matched_in)} (\"{c.matched_phrase}\"); atlas {', '.join(c.atlas_ids)}"
                if not c.link_verified:
                    detail += "; atlas link UNVERIFIED"
                print(f"          {c.relevance}: {detail}")
                if c.conflict:
                    print(f"          -> {c.conflict}")
        if len(slugs) > 50 and i % 250 == 0:
            print(f"  ...{i}/{len(slugs)}", file=sys.stderr, flush=True)

    if args.all and not args.out:
        census.sort(key=lambda r: (-r[1], -r[2], r[0]))
        print(f"{'entry':60} approved  candidates")
        for slug, n_ok, n in census:
            print(f"{slug[:60]:60} {n_ok:8}  {n:10}")
        print(f"\n{sum(1 for r in census if r[1])} entries with an approvable candidate, "
              f"{len(census)} with any candidate")
    if args.tsv:
        args.tsv.parent.mkdir(parents=True, exist_ok=True)
        with args.tsv.open("w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=TSV_FIELDS, delimiter="\t", lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        print(f"Wrote {args.tsv}: {len(rows)} candidates", file=sys.stderr)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(proposals, indent=2) + "\n")
        total = sum(len(p["records"]) for p in proposals)
        print(f"\nWrote {args.out}: {total} records across {len(proposals)} entries")
    summary = "   ".join(f"{k}: {v}" for k, v in sorted(tallies.items()))
    print(f"\n{summary or 'no candidates'}   (atlas snapshot {snapshot})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
