"""NHGRI-EBI GWAS Catalog structured-database source.

Ingests one GWAS Catalog **study** (a ``GCST…`` accession) into
``references_cache/GCST_<accession>.md`` so a disease entry can cite the
Catalog record itself and quote a single association row as an evidence
``snippet:``, the same flat-file-row pattern used by the Orphanet, ClinGen,
ICEES and ICTRP sources.

Why the Catalog and not only the paper
--------------------------------------
For a classical GWAS the paper and the Catalog say the same thing, and either
can be cited. For a biobank phenome-wide scan they do not: the Million Veteran
Program atlas behind rosacea's ``GCST90476178`` reports 2,068 traits and never
names rosacea in its text, so the per-trait loci exist only in the Catalog
record (issue #11247). The Catalog is also where a study's loci appear as one
uniform table, which is what a curator quoting a locus row needs.

What each association row says, and what it does not
-----------------------------------------------------
Every row carries two gene columns, and they are different claims:

- **Reported gene(s)**: the gene(s) the study's authors named for the locus,
  as curated by the Catalog from the paper. Often absent for recent
  large-scale studies.
- **Mapped gene(s)**: assigned by the Catalog from genomic position
  (overlapping or nearest Ensembl genes). It changes when the gene build
  changes, and it is frequently not the gene the literature implicates: the
  1p36.12 endometriosis signal near WNT4 is mapped to CDC42.

Neither column establishes the causal gene. A row supports "an association
signal lies at or near X"; a claim that X is the susceptibility gene still
needs fine-mapping, colocalization or functional evidence.

No bulk file
------------
The Catalog publishes bulk downloads, but one study is a few kilobytes of JSON
over a stable REST API, so records are fetched **per accession** on demand, the
ICTRP posture. ``identifiers()`` reports what is already cached, which is what
``rebuild gwas-catalog`` without ``--id`` refreshes. Each file is stamped with
the Catalog data release it was read from (``source_snapshot``), so a rebuild
changes a file only when the Catalog has published a new release.

The legacy (v1) REST API at ``/gwas/rest/api/studies`` was retired and answers
``410 Gone``; this module uses the v2 API.
"""

from __future__ import annotations

import logging
import re
import time
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, ClassVar

import httpx

from dismech.structured_sources.base import (
    ReferenceCacheEntry,
    StructuredSource,
)

logger = logging.getLogger(__name__)

API_BASE = "https://www.ebi.ac.uk/gwas/rest/api/v2"
STUDY_PAGE_URL = "https://www.ebi.ac.uk/gwas/studies/{accession}"

#: Conventional genome-wide significance threshold. Rows at or below it go in
#: the first association table; the rest in the second.
GENOME_WIDE_P = 5e-8

#: Page size for the associations endpoint. The API accepts 200 and the largest
#: single studies in the KB's diseases carry a few hundred associations.
_PAGE_SIZE = 200

_ACCESSION_RE = re.compile(r"^GCST\d{6,}$")

#: Rendered when a cell has no value. ``NR`` ("not reported") is the Catalog's
#: own convention for an absent field.
_EMPTY = "NR"


class StudyNotFound(KeyError):
    """Raised when the GWAS Catalog has no study for the requested accession."""


# ----- records -----


@dataclass
class Association:
    """One association row of a GWAS Catalog study."""

    association_id: int
    variants: list[str]
    pvalue_mantissa: float
    pvalue_exponent: int
    pvalue_description: str = ""
    or_value: str = ""
    beta: str = ""
    ci_range: str = ""
    risk_frequency: str = ""
    reported_genes: list[str] = field(default_factory=list)
    mapped_genes: list[str] = field(default_factory=list)
    locations: list[str] = field(default_factory=list)
    snp_interaction: bool = False

    @property
    def p_value(self) -> float:
        return float(self.pvalue_mantissa) * 10.0 ** int(self.pvalue_exponent)

    @property
    def is_genome_wide(self) -> bool:
        return self.p_value <= GENOME_WIDE_P

    @property
    def variant_text(self) -> str:
        joiner = " x " if self.snp_interaction else "; "
        return joiner.join(self.variants) or _EMPTY

    @property
    def p_text(self) -> str:
        text = f"{_num(self.pvalue_mantissa)}e{int(self.pvalue_exponent)}"
        if self.pvalue_description:
            text = f"{text} {self.pvalue_description}"
        return text

    @property
    def effect_text(self) -> str:
        parts = []
        if self.or_value:
            parts.append(f"OR {self.or_value}")
        if self.beta:
            parts.append(f"beta {self.beta}")
        return "; ".join(parts) or _EMPTY

    def cells(self) -> tuple[str, ...]:
        return (
            self.variant_text,
            self.p_text,
            self.effect_text,
            self.ci_range or _EMPTY,
            self.risk_frequency or _EMPTY,
            ", ".join(self.reported_genes) or _EMPTY,
            ", ".join(self.mapped_genes) or _EMPTY,
            "; ".join(self.locations) or _EMPTY,
            str(self.association_id),
        )


ASSOCIATION_HEADERS = [
    "Variant and risk allele",
    "P-value",
    "Effect",
    "95% CI",
    "Risk allele frequency",
    "Reported gene(s)",
    "Mapped gene(s)",
    "Location (GRCh38)",
    "Association ID",
]


@dataclass
class Study:
    """One parsed GWAS Catalog study with its associations."""

    accession: str
    disease_trait: str
    efo_traits: list[tuple[str, str]] = field(default_factory=list)
    background_traits: list[tuple[str, str]] = field(default_factory=list)
    pubmed_id: str = ""
    first_author: str = ""
    publication_title: str = ""
    publication_journal: str = ""
    publication_date: str = ""
    initial_sample_size: str = ""
    replication_sample_size: str = ""
    discovery_ancestry: list[str] = field(default_factory=list)
    replication_ancestry: list[str] = field(default_factory=list)
    genotyping_technologies: list[str] = field(default_factory=list)
    platforms: str = ""
    full_summary_stats_available: bool = False
    full_summary_stats: str = ""
    terms_of_license: str = ""
    associations: list[Association] = field(default_factory=list)
    release_date: str = ""
    gene_build: str = ""

    @property
    def year(self) -> str | None:
        match = re.match(r"(\d{4})", self.publication_date or "")
        return match.group(1) if match else None

    @property
    def title(self) -> str:
        return f"GWAS Catalog {self.accession}: {self.disease_trait}"

    def sorted_associations(self) -> list[Association]:
        return sorted(
            self.associations,
            key=lambda a: (a.p_value, a.variant_text, a.association_id),
        )


# ----- parsing (pure; tested offline against saved JSON) -----


def _num(value: Any) -> str:
    """Render a number without float noise: ``1.14`` not ``1.1399999``."""
    if isinstance(value, bool):
        return str(value)
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        return f"{value:g}"
    return str(value).strip()


def _clean(value: Any) -> str:
    """A string field with the Catalog's placeholders (``-``, ``NA``) blanked."""
    if value is None:
        return ""
    text = _num(value)
    return "" if text in {"", "-", "NA", "NR"} else text


def _trait_pairs(traits: Iterable[dict] | None) -> list[tuple[str, str]]:
    pairs = []
    for trait in traits or []:
        curie = str(trait.get("efo_id", "")).replace("_", ":", 1)
        pairs.append((str(trait.get("efo_trait", "")).strip(), curie))
    return pairs


def reported_genes_from_loci(loci_json: dict) -> list[str]:
    """Author-reported gene names from an association's ``/loci`` resource."""
    names: list[str] = []
    for locus in (loci_json.get("_embedded") or {}).get("loci", []):
        for gene in locus.get("author_reported_genes") or []:
            name = str(gene.get("gene_name", "")).strip()
            if name and name not in names:
                names.append(name)
    return names


def parse_association(record: dict, reported_genes: list[str] | None = None) -> Association:
    """Parse one v2 ``associations`` record."""
    return Association(
        association_id=int(record.get("association_id", 0)),
        variants=[str(v) for v in record.get("snp_effect_allele") or []],
        pvalue_mantissa=record.get("pvalue_mantissa", 0),
        pvalue_exponent=int(record.get("pvalue_exponent", 0)),
        pvalue_description=_clean(record.get("pvalue_description")),
        or_value=_clean(record.get("or_value")),
        beta=_clean(record.get("beta")),
        ci_range=_clean(record.get("range")),
        risk_frequency=_clean(record.get("risk_frequency")),
        reported_genes=list(reported_genes or []),
        mapped_genes=[str(g) for g in record.get("mapped_genes") or []],
        locations=[str(loc) for loc in record.get("locations") or []],
        snp_interaction=bool(record.get("snp_interaction")),
    )


def parse_study(
    study_json: dict,
    associations: list[Association],
    *,
    publication_json: dict | None = None,
    metadata_json: dict | None = None,
    first_author: str = "",
) -> Study:
    """Assemble a :class:`Study` from the v2 study, publication and metadata records."""
    publication = publication_json or {}
    metadata = metadata_json or {}
    authors = publication.get("authors") or []
    if not first_author and authors:
        first_author = str(authors[0].get("full_name", "")).strip()
    return Study(
        accession=str(study_json["accession_id"]),
        disease_trait=str(study_json.get("disease_trait", "")).strip(),
        efo_traits=_trait_pairs(study_json.get("efo_traits")),
        background_traits=_trait_pairs(study_json.get("bg_efo_traits")),
        pubmed_id=_clean(study_json.get("pubmed_id")),
        first_author=first_author,
        publication_title=str(publication.get("title", "")).strip(),
        publication_journal=str(publication.get("journal", "")).strip(),
        publication_date=str(publication.get("publication_date", "")).strip(),
        initial_sample_size=_clean(study_json.get("initial_sample_size")),
        replication_sample_size=_clean(study_json.get("replication_sample_size")),
        discovery_ancestry=[str(a) for a in study_json.get("discovery_ancestry") or []],
        replication_ancestry=[
            str(a) for a in study_json.get("replication_ancestry") or []
        ],
        genotyping_technologies=[
            str(t) for t in study_json.get("genotyping_technologies") or []
        ],
        platforms=_clean(study_json.get("platforms")),
        full_summary_stats_available=bool(study_json.get("full_summary_stats_available")),
        full_summary_stats=_clean(study_json.get("full_summary_stats")),
        terms_of_license=_clean(study_json.get("terms_of_license")),
        associations=associations,
        release_date=_clean(metadata.get("data_release_date")),
        gene_build=_clean(metadata.get("gene_build")),
    )


# ----- HTTP -----


class GWASCatalogClient:
    """Thin JSON client over the GWAS Catalog REST API v2, with retries.

    The API occasionally stalls on a single request, and it rate-limits a
    burst with ``429 Too Many Requests``. A study needs one ``/loci`` call per
    association, so the client spaces its requests (``min_interval``) and
    retries a timeout, a 429 or a 5xx with backoff, honouring ``Retry-After``.
    """

    def __init__(
        self,
        timeout: float = 120.0,
        retries: int = 6,
        min_interval: float = 0.35,
    ) -> None:
        self.timeout = timeout
        self.retries = retries
        self.min_interval = min_interval
        self._client: httpx.Client | None = None
        self._last_request = 0.0

    def _http(self) -> httpx.Client:
        if self._client is None:
            self._client = httpx.Client(
                timeout=self.timeout,
                follow_redirects=True,
                headers={"Accept": "application/json"},
            )
        return self._client

    def close(self) -> None:
        if self._client is not None:
            self._client.close()
            self._client = None

    def get(self, path: str, params: dict | None = None) -> dict | None:
        """GET ``API_BASE + path``; ``None`` on 404, raise on other failures."""
        url = f"{API_BASE}{path}"
        last_exc: Exception | None = None
        for attempt in range(1, self.retries + 1):
            wait = self.min_interval - (time.monotonic() - self._last_request)
            if wait > 0:
                time.sleep(wait)
            retry_after = 0.0
            try:
                response = self._http().get(url, params=params)
            except httpx.TransportError as exc:  # timeouts, resets
                last_exc = exc
            else:
                if response.status_code == 404:
                    return None
                if response.status_code != 429 and response.status_code < 500:
                    response.raise_for_status()
                    return response.json()
                retry_after = _retry_after_seconds(response.headers.get("Retry-After"))
                last_exc = httpx.HTTPStatusError(
                    f"{response.status_code} from {url}",
                    request=response.request,
                    response=response,
                )
            finally:
                self._last_request = time.monotonic()
            if attempt < self.retries:
                time.sleep(max(retry_after, 2.0 * 2 ** (attempt - 1)))
        assert last_exc is not None
        raise last_exc

    # ----- resources -----

    def study(self, accession: str) -> dict | None:
        return self.get(f"/studies/{accession}")

    def associations(self, accession: str) -> list[dict]:
        records: list[dict] = []
        page = 0
        while True:
            data = self.get(
                "/associations",
                {"accession_id": accession, "size": _PAGE_SIZE, "page": page},
            )
            if not data:
                break
            records.extend((data.get("_embedded") or {}).get("associations", []))
            total_pages = int((data.get("page") or {}).get("totalPages", 0))
            page += 1
            if page >= total_pages:
                break
        return records

    def loci(self, association_id: int) -> dict:
        return self.get(f"/associations/{association_id}/loci") or {}

    def publication(self, pubmed_id: str) -> dict:
        return self.get(f"/publications/{pubmed_id}") or {}

    def metadata(self) -> dict:
        return self.get("/metadata") or {}


# ----- source -----


class GWASCatalogSource(StructuredSource):
    """Per-accession reference source over the GWAS Catalog REST API v2."""

    prefix: ClassVar[str] = "GCST"
    id_pattern: ClassVar[re.Pattern] = re.compile(r"GCST\d{6,}")

    def __init__(
        self,
        data_dir: Path,
        cache_dir: Path | None = None,
        client: GWASCatalogClient | None = None,
        fetch_reported_genes: bool = True,
    ) -> None:
        super().__init__(data_dir)
        self.cache_dir = cache_dir
        self.client = client or GWASCatalogClient()
        self.fetch_reported_genes = fetch_reported_genes
        self._metadata: dict | None = None

    # ----- indexing -----

    def build_index(self) -> dict[str, object]:
        """No bulk file: studies are fetched per accession on demand."""
        return {}

    def identifiers(self) -> Iterable[str]:
        """Accessions already present in the reference cache."""
        if self.cache_dir is None or not self.cache_dir.is_dir():
            return []
        found = set()
        for path in self.cache_dir.glob("GCST_*.md"):
            reference_id = _reference_id_from_cache(path)
            if reference_id:
                found.add(reference_id)
        return sorted(found)

    # ----- fetching -----

    def fetch(self, accession: str) -> Study:
        """Fetch one study, its associations, publication and release stamp."""
        try:
            study_json = self.client.study(accession)
        except httpx.HTTPError as exc:  # pragma: no cover - network dependent
            raise KeyError(f"GWAS Catalog fetch failed for {accession}: {exc}") from exc
        if study_json is None:
            raise StudyNotFound(
                f"the GWAS Catalog has no study {accession!r}. Check the accession "
                f"at {STUDY_PAGE_URL.format(accession=accession)}"
            )
        try:
            raw = self.client.associations(accession)
            associations = []
            first_author = ""
            for record in raw:
                first_author = first_author or str(record.get("first_author", ""))
                genes = (
                    reported_genes_from_loci(self.client.loci(record["association_id"]))
                    if self.fetch_reported_genes and record.get("association_id")
                    else []
                )
                associations.append(parse_association(record, genes))
            pubmed_id = _clean(study_json.get("pubmed_id"))
            publication = self.client.publication(pubmed_id) if pubmed_id else {}
            if self._metadata is None:
                self._metadata = self.client.metadata()
        except httpx.HTTPError as exc:  # pragma: no cover - network dependent
            raise KeyError(f"GWAS Catalog fetch failed for {accession}: {exc}") from exc
        return parse_study(
            study_json,
            associations,
            publication_json=publication,
            metadata_json=self._metadata,
            first_author=first_author,
        )

    # ----- serialization -----

    def serialize(self, identifier: str) -> ReferenceCacheEntry:
        accession = normalize_identifier(identifier)
        study = self.fetch(accession)
        return entry_for_study(study)


def entry_for_study(study: Study) -> ReferenceCacheEntry:
    """Build the cache entry for an already-parsed study."""
    body = "\n".join(render_body(study)) + "\n"
    extra: dict[str, object] = {"database": "NHGRI-EBI GWAS Catalog"}
    if study.year:
        extra["year"] = study.year
    if study.terms_of_license:
        extra["license"] = study.terms_of_license
    if study.release_date:
        extra["source_snapshot"] = study.release_date
    return ReferenceCacheEntry(
        reference_id=f"GCST:{study.accession}",
        title=study.title,
        body=body,
        content_type="structured_record",
        extra_frontmatter=extra,
    )


def render_body(study: Study) -> Iterator[str]:
    """Deterministic markdown body for one study."""
    yield f"# GCST:{study.accession}  {study.disease_trait}"
    yield ""
    source = f"PMID:{study.pubmed_id}" if study.pubmed_id else "an unpublished submission"
    author = f"{study.first_author} et al. " if study.first_author else ""
    year = f"{study.year} " if study.year else ""
    release = (
        f", GWAS Catalog data release {study.release_date}" if study.release_date else ""
    )
    yield (
        f"**{study.accession}**: NHGRI-EBI GWAS Catalog study of "
        f"*{study.disease_trait}*, curated from {author}{year}({source}){release}."
    )
    yield ""

    associations = study.sorted_associations()
    genome_wide = [a for a in associations if a.is_genome_wide]
    other = [a for a in associations if not a.is_genome_wide]

    yield "## Study"
    yield ""
    rows: list[tuple[str, str]] = [("Accession", study.accession)]
    rows.append(("Reported trait", study.disease_trait or _EMPTY))
    if study.efo_traits:
        rows.append(("Mapped trait(s)", _trait_text(study.efo_traits)))
    if study.background_traits:
        rows.append(("Background trait(s)", _trait_text(study.background_traits)))
    if study.pubmed_id:
        publication = f"PMID:{study.pubmed_id}"
        details = "; ".join(
            part
            for part in (
                study.first_author and f"{study.first_author} et al.",
                study.publication_title.rstrip("."),
                study.publication_journal,
                study.publication_date,
            )
            if part
        )
        rows.append(("Publication", f"{publication} ({details})" if details else publication))
    rows.append(("Initial sample size", study.initial_sample_size or _EMPTY))
    if study.replication_sample_size:
        rows.append(("Replication sample size", study.replication_sample_size))
    if study.discovery_ancestry:
        rows.append(("Discovery ancestry", "; ".join(study.discovery_ancestry)))
    if study.replication_ancestry:
        rows.append(("Replication ancestry", "; ".join(study.replication_ancestry)))
    if study.genotyping_technologies:
        rows.append(("Genotyping technology", "; ".join(study.genotyping_technologies)))
    if study.platforms:
        rows.append(("Platform (SNPs passing QC)", study.platforms))
    if study.full_summary_stats_available:
        stats = "available"
        if study.full_summary_stats.startswith(("http://", "https://")):
            stats = f"available at {study.full_summary_stats}"
        rows.append(("Full summary statistics", stats))
    else:
        rows.append(("Full summary statistics", "not available"))
    rows.append(
        (
            "Associations",
            f"{len(associations)} ({len(genome_wide)} at p <= 5e-8)",
        )
    )
    yield from _md_table(["Field", "Value"], rows)
    yield ""

    yield "## Associations at genome-wide significance (p <= 5e-8)"
    yield ""
    if genome_wide:
        yield from _md_table(ASSOCIATION_HEADERS, [a.cells() for a in genome_wide])
    else:
        yield "None reported."
    yield ""

    if other:
        yield "## Other reported associations (p > 5e-8)"
        yield ""
        yield from _md_table(ASSOCIATION_HEADERS, [a.cells() for a in other])
        yield ""

    yield "## Source"
    yield ""
    build = f", gene build {study.gene_build}" if study.gene_build else ""
    yield (
        "NHGRI-EBI GWAS Catalog REST API v2 record for "
        f"**{study.accession}**"
        + (f", data release {study.release_date}{build}." if study.release_date else ".")
    )
    yield ""
    yield (
        "Reported gene(s) are the genes the study's authors named for the locus, as "
        "curated by the Catalog. Mapped gene(s) are assigned by the Catalog from "
        "genomic position (overlapping or nearest genes) and change with the gene "
        "build. Neither column establishes the causal gene. Effect and 95% CI are "
        "the odds ratio or beta and the interval as the Catalog records them for "
        "the listed variant and allele, with any square brackets around the "
        "interval removed so a quoted row can be verified. P-values are the "
        "Catalog's stored mantissa "
        "and exponent, so the split between the two association tables follows the "
        "Catalog's rounding and is not a re-analysis. The Catalog can hold more than "
        "one association for the same variant (separate analyses in the same "
        "study); the Association ID is the Catalog's own key for each row."
    )
    yield ""
    yield f"[GWAS Catalog study page]({STUDY_PAGE_URL.format(accession=study.accession)})"


# ----- helpers -----


def normalize_identifier(identifier: str) -> str:
    """Return the bare ``GCST…`` accession for a ``GCST:``-prefixed or bare id.

    Accepts ``GCST:GCST90476178``, ``GCST90476178`` and ``GCST:90476178``.
    Raises :class:`StudyNotFound` (a ``KeyError``) for anything else, so the
    rebuild command reports it as skipped rather than crashing.
    """
    text = identifier.strip()
    if text.upper().startswith("GCST:"):
        text = text[len("GCST:") :].strip()
    text = text.upper()
    if text.isdigit():
        text = f"GCST{text}"
    if not _ACCESSION_RE.match(text):
        raise StudyNotFound(
            f"{identifier!r} is not a GWAS Catalog study accession "
            "(expected GCST followed by digits, e.g. GCST:GCST90476178)"
        )
    return text


def _retry_after_seconds(value: str | None) -> float:
    """Seconds from a ``Retry-After`` header given in seconds; 0 otherwise."""
    try:
        return max(0.0, min(float(value), 120.0)) if value else 0.0
    except ValueError:
        return 0.0


def _trait_text(pairs: list[tuple[str, str]]) -> str:
    return "; ".join(f"{label} ({curie})" if curie else label for label, curie in pairs)


def _reference_id_from_cache(path: Path) -> str | None:
    """Recover the accession from a cache file's ``reference_id``."""
    for line in path.read_text(encoding="utf-8").splitlines()[:20]:
        match = re.match(r'\s*reference_id:\s*"?GCST:([^"\s]+)"?\s*$', line)
        if match:
            return match.group(1)
    return None


def _unbracket(text: str) -> str:
    """Remove square brackets from a cell so a quote through it can verify.

    The reference validator reads ``[...]`` in a snippet as an editorial
    insertion and strips it before matching, so a row carrying the Catalog's
    bracketed CI (``[1.14-1.26]``) or SNP count (``Illumina [407632]``) could not
    be quoted across that cell. A wholly bracketed value loses its brackets;
    brackets inside a longer value become parentheses.
    """
    if text.startswith("[") and text.endswith("]") and text.count("[") == 1:
        return text[1:-1]
    return text.replace("[", "(").replace("]", ")")


def _md_table(headers: list[str], rows: Iterable[tuple[str, ...]]) -> Iterator[str]:
    """Emit a markdown table whose rows are stable quotable substrings."""
    yield "| " + " | ".join(_unbracket(header) for header in headers) + " |"
    yield "|" + "|".join(["---"] * len(headers)) + "|"
    for row in rows:
        cells = [
            _unbracket(" ".join(str(cell).split())).replace("|", r"\|") for cell in row
        ]
        yield "| " + " | ".join(cells) + " |"
