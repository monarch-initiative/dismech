"""Gene, disease, biomarker and direction rows read out of ``kb/disorders/``.

The rows are what a genome-scale model is scored against, so nothing in them is
inferred from the model: the direction is the curator's, and a metabolite is
matched by ChEBI identifier or exact name only.

Two sections of an entry state biomarkers. ``biochemical`` rows carry a term and
a ``presence``. ``phenotypes`` rows carry an HPO term, and HPO's own logical
definition says which chemical is increased or decreased and where; those
definitions are cached in ``cache/metabolite_biomarkers/``.
"""

from __future__ import annotations

import csv
import re
from collections.abc import Iterable, Iterator
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass, fields
from pathlib import Path
from typing import Any

from dismech import kb_cache
from dismech.fba.recon import ModelIndex

CACHE_DIR = Path("cache/metabolite_biomarkers")
IEM_TERMS = CACHE_DIR / "iem_mondo_terms.tsv"
HP_DEFINITIONS = CACHE_DIR / "hp_definitions.tsv"
HGNC_TABLE = Path("kb/genes/ingest/hgnc.tsv")
DISORDERS = Path("kb/disorders")

#: ``relationship_type`` values read as "this gene causes the disease". An
#: untyped row is included: most older Mendelian entries leave the slot empty.
CAUSAL = {"CAUSATIVE", None}

SLICE = ("name", "disease_term", "classifications", "genetic", "biochemical",
         "phenotypes", "has_subtypes", "pathophysiology")  # fmt: skip

_UP = re.compile(r"\b(increase[sd]?|elevat\w*|high|raised)\b", re.IGNORECASE)
_DOWN = re.compile(
    r"\b(decrease[sd]?|reduc\w*|low|absent|undetectable|deficient)\b", re.IGNORECASE
)
_NEGATED = re.compile(r"\b(not|no|never|without)\b", re.IGNORECASE)
_OTHER = re.compile(
    r"\b(normal|variable|altered|abnormal|treatment\w*)\b", re.IGNORECASE
)
_SPECIMEN = re.compile(
    r"\b(blood|plasma|serum|urinary|urine|csf|cerebrospinal fluid|erythrocyte|"
    r"circulating|total|free|elevated|increased|decreased|reduced|low|high)\b",
    re.IGNORECASE,
)


#: Rows that measure something other than how much of their metabolite there is.
_NOT_AN_AMOUNT = re.compile(
    r"\b(ratio|activity|oxidation|clearance|flux|turnover|fractional excretion)\b",
    re.IGNORECASE,
)
_SPECIMENS = {
    "blood": re.compile(
        r"\b(blood|plasma|serum|erythrocyte|circulating)\b", re.IGNORECASE
    ),
    "urine": re.compile(r"\b(urine|urinary)\b", re.IGNORECASE),
    "cerebrospinal fluid": re.compile(r"\b(csf|cerebrospinal)\b", re.IGNORECASE),
}

_MONDO_ID = re.compile(r"MONDO:\d{7}")


@dataclass(frozen=True)
class GoldRow:
    """One gene-biomarker assertion, with where in ``kb/`` it is made."""

    gene: str
    hgnc_id: str
    entrez_id: str
    model_reactions: int
    disease: str
    mondo_id: str
    biomarker: str
    biomarker_term: str
    direction: str
    specimen: str
    model_metabolite: str
    has_exchange: bool
    mapping_basis: str
    gene_attribution: str
    evidence: str
    # Never empty, so no row ends in a tab for the whitespace hook to strip.
    kb_ref: str


def direction_of(presence: object) -> str | None:
    """``INCREASED`` or ``DECREASED`` when a presence says exactly one of them.

    >>> [direction_of(p) for p in ("Elevated", "DECREASED_OR_ABSENT", "Mildly elevated")]
    ['INCREASED', 'DECREASED', 'INCREASED']
    >>> [direction_of(p) for p in ("NORMAL_OR_DECREASED", "Variable elevation", "PRESENT", None)]
    [None, None, None, None]
    >>> direction_of("NOT_INCREASED"), direction_of("Not elevated")
    (None, None)
    """
    text = str(presence or "").replace("_", " ")
    up, down = bool(_UP.search(text)), bool(_DOWN.search(text))
    if up == down or _OTHER.search(text) or _NEGATED.search(text):
        return None
    return "INCREASED" if up else "DECREASED"


def hpo_specimen(sites: str) -> str:
    """An HPO definition's sites, with serum read as blood and a bare "specimen" dropped.

    >>> hpo_specimen("blood serum"), hpo_specimen("urine"), hpo_specimen("specimen")
    ('blood', 'urine', '')
    """
    named = {"blood" if site == "blood serum" else site for site in sites.split("|")}
    return "|".join(sorted(named - {"specimen"}))


def specimen_of(name: str) -> str:
    """Where a ``biochemical`` row was measured, when its name says so.

    >>> specimen_of("Urinary carnitine"), specimen_of("Free carnitine")
    ('urine', '')
    >>> specimen_of("Blood and urine glycerol")
    'blood|urine'
    """
    return "|".join(site for site, words in _SPECIMENS.items() if words.search(name))


def term_of(descriptor: dict | None) -> dict:
    """The bound term of a descriptor, or an empty dict."""
    return (descriptor or {}).get("term") or {}


def map_biomarker(
    index: ModelIndex, term: dict, names: Iterable[str]
) -> tuple[str, str]:
    """``(metabolite, basis)``, both empty when there is no single match.

    >>> index = ModelIndex(metabolites_by_chebi={"CHEBI:1": {"a"}, "CHEBI:2": {"b", "c"}},
    ...                    metabolites_by_name={"l citrulline": {"citr__L"}})
    >>> map_biomarker(index, {"id": "CHEBI:1"}, [])
    ('a', 'CHEBI')
    >>> map_biomarker(index, {"id": "CHEBI:2"}, [])
    ('', '')
    >>> map_biomarker(index, {}, ["Plasma citrulline"])
    ('citr__L', 'NAME')

    Recon3D gives creatine the ChEBI identifier of creatinine. Where a term's label
    is the exact name of a different metabolite, the name is believed.

    >>> index = ModelIndex(metabolites_by_chebi={"CHEBI:16737": {"creat"}},
    ...                    metabolites_by_name={"creatinine": {"crtn"}})
    >>> map_biomarker(index, {"id": "CHEBI:16737", "label": "creatinine"}, [])
    ('crtn', 'NAME')
    """
    hits = index.metabolites_by_chebi.get(term.get("id", ""), set())
    named = index.map_by_name(term.get("label", "")) if hits else set()
    if len(named) == 1 and not named & hits:
        return next(iter(named)), "NAME"
    if hits:
        return (next(iter(hits)), "CHEBI") if len(hits) == 1 else ("", "")
    for name in names:
        hits = index.map_by_name(_SPECIMEN.sub(" ", name))
        if len(hits) == 1:
            return next(iter(hits)), "NAME"
    return "", ""


def read_table(path: Path, key: str) -> dict[str, dict[str, str]]:
    """A tab-separated table as rows keyed by one column."""
    with path.open(encoding="utf-8", newline="") as handle:
        return {row[key]: row for row in csv.DictReader(handle, delimiter="\t")}


def causal_genes(entry: dict) -> dict[str, str]:
    """HGNC id to symbol for the genes an entry records as causing the disease."""
    return {
        term["id"]: term.get("label", "")
        for row in entry.get("genetic") or []
        if row.get("relationship_type") in CAUSAL
        and (term := term_of(row.get("gene_term"))).get("id", "").startswith("hgnc:")
    }


def entrez_id(
    hgnc_id: str, symbol: str, index: ModelIndex, hgnc: dict[str, dict[str, str]]
) -> str:
    """Entrez id from the HGNC table, else from the model's own gene symbols.

    The HGNC table covers genes the KB used when it was last rebuilt, so a newly
    curated gene can be missing from it.

    >>> index = ModelIndex(entrez_by_symbol={"PAH": "5053"})
    >>> entrez_id("hgnc:8582", "PAH", index, {})
    '5053'
    """
    listed = hgnc.get(hgnc_id, {}).get("entrez_id", "")
    return listed or index.entrez_by_symbol.get(symbol, "")


def _subtype_genes(entry: dict) -> dict[str, set[str]]:
    return {
        subtype["name"]: {
            term_of(gene).get("id", "") for gene in subtype.get("genes") or []
        }
        for subtype in entry.get("has_subtypes") or []
    }


def biomarkers(entry: dict, hp: dict[str, dict[str, str]]) -> Iterator[dict[str, Any]]:
    """Every directional biomarker statement in an entry, before gene pairing."""
    for row in entry.get("biochemical") or []:
        direction = direction_of(row.get("presence"))
        if direction:
            term = term_of(row.get("biomarker_term"))
            names = [term.get("label", ""),
                     (row.get("biomarker_term") or {}).get("preferred_term", ""), row["name"]]  # fmt: skip
            yield {"section": "biochemical", "row": row, "term": term, "names": names,
                   "direction": direction, "specimen": specimen_of(row["name"])}  # fmt: skip
    for row in entry.get("phenotypes") or []:
        definition = hp.get(term_of(row.get("phenotype_term")).get("id", ""))
        if definition:
            term = {"id": definition["chebi_id"], "label": definition["chebi_label"]}
            yield {"section": "phenotypes", "row": row, "term": term, "names": [term["label"]],
                   "direction": definition["direction"], "specimen": hpo_specimen(definition["specimen"])}  # fmt: skip


def gold_rows(
    stem: str,
    entry: dict,
    index: ModelIndex,
    hp: dict[str, dict[str, str]],
    hgnc: dict[str, dict[str, str]],
) -> list[GoldRow]:
    """Rows for one entry: each causal gene paired with each biomarker it may own.

    In an entry with several causal genes a biomarker belongs to a gene for
    certain only when its ``subtype`` names that gene. ``gene_attribution`` says
    which case applies, so a scorer can leave ``UNRESOLVED`` rows out.
    """
    genes = causal_genes(entry)
    subtypes = _subtype_genes(entry)
    rows = []
    for marker in biomarkers(entry, hp):
        named = [marker["row"].get("subtype"), *(marker["row"].get("subtypes") or [])]
        owners = set().union(*(subtypes.get(n, set()) for n in named if n)) & set(genes)
        if len(genes) == 1:
            owners, attribution = set(genes), "SINGLE_GENE"
        elif owners:
            attribution = "SUBTYPE"
        else:
            owners, attribution = set(genes), "UNRESOLVED"
        # A ratio says nothing about its numerator, nor "C26:0 oxidation" about C26:0.
        not_an_amount = _NOT_AN_AMOUNT.search(marker["row"]["name"])
        metabolite, basis = (
            ("", "")
            if not_an_amount
            else map_biomarker(index, marker["term"], marker["names"])
        )
        for gene in sorted(owners):
            entrez = entrez_id(gene, genes[gene], index, hgnc)
            evidence = {e["reference"] for e in marker["row"].get("evidence") or []}
            rows.append(
                GoldRow(
                    gene=genes[gene],
                    hgnc_id=gene,
                    entrez_id=entrez,
                    model_reactions=len(index.reactions_by_gene.get(entrez, ())),
                    disease=entry["name"],
                    mondo_id=term_of(entry.get("disease_term")).get("id", ""),
                    biomarker=marker["row"]["name"],
                    biomarker_term=marker["term"].get("id", ""),
                    direction=marker["direction"],
                    specimen=marker["specimen"],
                    model_metabolite=metabolite,
                    has_exchange=metabolite in index.exchanged,
                    mapping_basis=basis,
                    gene_attribution=attribution,
                    kb_ref=f"{stem}:{marker['section']}#{marker['row']['name']}",
                    evidence="|".join(sorted(evidence)),
                )
            )
    return rows


def _load_slice(path: Path) -> tuple[str, dict]:
    entry = kb_cache.load_document(path) or {}
    return path.stem, {key: entry[key] for key in SLICE if key in entry}


def load_iem_entries(root: Path, workers: int = 4) -> dict[str, dict]:
    """Entries whose ``disease_term`` is an inborn error of metabolism in MONDO."""
    iem = read_table(root / IEM_TERMS, "mondo_id")
    # Parsing is the slow part, so only files that mention an IEM term are parsed.
    paths = [
        path
        for path in sorted((root / DISORDERS).glob("*.yaml"))
        if not iem.keys().isdisjoint(
            _MONDO_ID.findall(path.read_text(encoding="utf-8"))
        )
    ]
    with ProcessPoolExecutor(workers) as pool:
        slices = dict(pool.map(_load_slice, paths, chunksize=50))
    return {
        stem: entry
        for stem, entry in slices.items()
        if term_of(entry.get("disease_term")).get("id") in iem
    }


def coverage(entries: dict[str, dict], rows: list[GoldRow], index: ModelIndex,
             hgnc: dict[str, dict[str, str]]) -> dict[str, int]:  # fmt: skip
    """The counts the coverage report prints, each one a number of entries or rows."""

    def in_model(entry: dict) -> bool:
        return any(
            entrez_id(gene, symbol, index, hgnc) in index.reactions_by_gene
            for gene, symbol in causal_genes(entry).items()
        )

    def entries_of(subset: Iterable[GoldRow]) -> int:
        return len({row.kb_ref.split(":", 1)[0] for row in subset})

    mapped = [r for r in rows if r.model_metabolite]
    scorable = [r for r in mapped if r.model_reactions]
    attributed = [r for r in scorable if r.gene_attribution != "UNRESOLVED"]
    return {
        "iem_entries": len(entries),
        "entries_with_causal_gene": sum(bool(causal_genes(e)) for e in entries.values()),
        "entries_with_causal_gene_in_model": sum(in_model(e) for e in entries.values()),
        "entries_with_biochemical_section": sum(bool(e.get("biochemical")) for e in entries.values()),
        "entries_with_directional_biomarker": entries_of(rows),
        "entries_with_mapped_biomarker": entries_of(mapped),
        "entries_with_mapped_biomarker_and_model_gene": entries_of(scorable),
        "entries_scorable_with_gene_attributed": entries_of(attributed),
        "distinct_metabolites_mapped": len({r.model_metabolite for r in mapped}),
        "gold_rows": len(rows),
        "gold_rows_mapped": len(mapped),
        "gold_rows_scorable": len(scorable),
        "gold_rows_scorable_with_gene_attributed": len(attributed),
    }  # fmt: skip


def write_rows(rows: Iterable[GoldRow], path: Path) -> None:
    """Write the gold standard as a tab-separated table."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            [f.name for f in fields(GoldRow)],
            delimiter="\t",
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(asdict(row) for row in rows)
