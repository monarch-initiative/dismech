"""
Render disorder YAML files to HTML pages using Jinja2 templates.
"""

import datetime
import hashlib
import html
import json
import os
import re
from collections import defaultdict
from collections.abc import Callable, Collection
from functools import cache, lru_cache
from pathlib import Path
from typing import TypedDict

import markdown as markdown_lib
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

from dismech import hierarchy_cache, kb_cache, oak_db, pathograph_stats
from dismech.conformance import iter_conforms_to, module_stem
from dismech.entity_refs import (
    DISEASE_KIND,
    SECTION_KEYS,
    SINGLETON_SECTIONS,
    canonical_kind,
    section_items,
)
from dismech.export import browser_export
from dismech.export.browser_export import HPO_TOP_LEVEL_CATEGORIES
from dismech.export.utils import RESEARCH_REPORT_PATTERN, slugify
from dismech.full_text_requests import reference_availability
from dismech.graph import (
    animal_model_label,
    build_causal_graph,
    generate_mermaid,
    graph_to_json,
    iter_variant_items,
)
from dismech.model_links import EXPERIMENT_MODEL_SLOTS
from dismech.model_pages import render_all_model_pages
from dismech.model_registry import BROWSER_RUNNER_NAME, SPEC_NAME, model_dir
from dismech.module_collections import (
    build_module_collection_tree,
    load_module_collections,
    module_collection_reference_errors,
)
from dismech.ontology_changes import registry_record
from dismech.page_assets import (
    TEMPLATE_ASSETS,
    compact_html_whitespace,
    render_page_to_file,
    strip_line_end_whitespace,
    write_page_assets,
)
from dismech.page_sections import section_index
from dismech.pathograph_thumbnail import render_thumbnail
from dismech.perturb.results_export import load_results as load_model_run_results
from dismech.perturb.results_export import threshold_kind
from dismech.repo_root import LazyRepoPaths
from dismech.research_reports import strip_run_suffix
from dismech.term_labels import label_restates_title
from dismech.term_tooltips import sample_type_descriptor, term_tooltip
from dismech.treatment_platform import treatment_platform_label
from dismech.yaml_io import safe_load, safe_load_path

# Module-local alias kept so existing call sites read unchanged. The
# libyaml-vs-pure-Python loader choice now lives in dismech.yaml_io
# (introduced in issue #5198, consolidated in #7502).
_fast_yaml_load = safe_load


#: Non-canonical entity-reference prefixes, mapped to the schema slot name.
#: Handed to the templates so client-side code canonicalises a prefix the same
#: way :func:`dismech.entity_refs.canonical_kind` does.
ENTITY_REF_KIND_ALIASES: dict[str, str] = {
    kind: canonical_kind(kind) for kind in SECTION_KEYS if canonical_kind(kind) != kind
}


@lru_cache(maxsize=8)
def _get_shared_env(template_dir_str: str) -> Environment:
    """Return a cached Jinja Environment for a template directory.

    Rendering ~1,700 pages per build previously rebuilt an Environment and
    recompiled the templates on every page. Jinja caches compiled templates
    per-Environment, so sharing one Environment per template directory compiles
    each template once. ``auto_reload=False`` skips a per-render mtime stat;
    templates never change mid-build. Per-page filters are (re)assigned by each
    caller before rendering, which is safe because rendering is sequential.
    """
    env = Environment(
        loader=FileSystemLoader(template_dir_str),
        autoescape=select_autoescape(["html", "j2"]),
        auto_reload=False,
    )
    # Ontology-pill hover text (issue #8310). A global rather than a per-page
    # filter: it depends only on the descriptor and its slot, never on which
    # page is being rendered.
    env.globals["term_tooltip"] = term_tooltip
    env.globals["sample_type_descriptor"] = sample_type_descriptor
    # Whether a bound term's label restates the card title it sits beside
    # (issue #8402). A global for the same reason: it depends only on the two
    # strings, never on which page is being rendered.
    env.globals["label_restates_title"] = label_restates_title
    # Whether a curated free-text identifier is CURIE-shaped, so it can be
    # rendered as a resolver chip instead of dead text (issue #8044). Also
    # depends only on its argument.
    env.globals["is_curie"] = is_curie
    # Whether a reference (PMID/DOI) is a preprint, so the UI can flag it as not
    # peer-reviewed. A global for the same reason: it depends only on the
    # reference identifier, never on which page is being rendered.
    env.globals["is_preprint"] = _reference_is_preprint
    # Full-text availability badge ("abstract only · green OA · CC-BY"), worked
    # out from the reference's cache entry and never stored in the KB, so it
    # cannot go stale (mechmaker#122). A global for the same reason.
    env.globals["full_text_availability"] = reference_availability
    # Alias -> schema-slot map for the pathograph's jump-to-card fallback
    # (issue #9394). A card advertises its section in the singular
    # (`data-dismech-type="phenotype"`), while a normalised reference carries
    # the schema slot (`phenotypes#Name`), so the JS has to canonicalise both
    # sides before comparing them or the section-preference step silently
    # degrades to a name-only match. Derived from SECTION_KEYS so the JS cannot
    # drift from the resolver. Page-independent, hence a global.
    env.globals["entity_ref_kind_aliases"] = ENTITY_REF_KIND_ALIASES
    # Display labels for the enum-backed treatment-platform slots. A global, and
    # in Python rather than a per-template Jinja map, because both
    # disorder.html.j2 and module.html.j2 render these chips and a drifting map
    # would describe the same treatment differently on the two pages.
    env.globals["treatment_platform_label"] = treatment_platform_label
    # Hover text for the `quote_role` badge, read from the enum's own
    # `description` in the schema (#10262). Sourced there rather than written
    # into the template so the vocabulary and its prose stay in one place, the
    # same rule `module_categories` follows.
    env.globals["quote_role_tooltip"] = quote_role_tooltip
    # The ontology_changes/ record a binding is waiting on, so a page can say
    # "new HPO term requested (not filed)" beside a deliberately broader term
    # without the request being restated in the entry. Page-independent.
    env.globals["ontology_change_record"] = registry_record
    # Enum values shown on a page (#16531). `title` would lowercase an acronym
    # (MRI -> Mri), so labels come from the schema instead. Registered here for
    # the same reason as `basename` below: _evidence.html.j2 is compiled into
    # module pages too.
    env.filters["enum_label"] = enum_label
    env.globals["enum_tooltip"] = enum_tooltip
    # File name of an evidence artifact image, for its caption. Registered here
    # rather than by the disorder renderer because the evidence partial
    # (_evidence.html.j2) is compiled into module pages too (#10329), and a
    # missing filter fails at compile time even when no evidence has images.
    env.filters["basename"] = lambda p: Path(p).name
    return env


# Checkout paths, resolved through `dismech.repo_root` when read rather than
# frozen at import (#15109): the checkout at or above the working directory,
# falling back to the tree this package was loaded from, so rendering from a
# directory outside any checkout behaves as it did when these were resolved
# from `__file__`. The HPO category cache is shared with `browser_export`,
# which writes it and reads it back as its seed, so writer and both readers
# agree on one path; the pathograph statistics likewise come from
# `pathograph_stats`. A value assigned onto the module (as tests do) wins.
_PATHS = LazyRepoPaths(
    __name__,
    _HPO_CATEGORY_CACHE_PATH=lambda root: browser_export.HPO_CATEGORY_CACHE_PATH,
    _PATHOGRAPH_STATS_PATH=lambda root: pathograph_stats.PATHOGRAPH_STATS_PATH,
    #: Committed dismech-perturb run artifacts and the model folders.
    MODEL_RUNS_DIR=lambda root: root / "exports" / "model_runs",
    MODELS_ROOT=lambda root: root / "models",
    # Anchored to the checkout rather than taken relative to the CWD: render is
    # called from many working directories, and a CWD-relative path would
    # silently drop every preprint badge (the OSError in
    # `_reference_is_preprint` would swallow the miss).
    _REFERENCES_CACHE_DIR=lambda root: root / "references_cache",
)
__getattr__ = _PATHS.module_getattr
_FDA_SURROGATE_ENDPOINTS_RELATIVE_PATH = Path(
    "surrogate_endpoints/fda_surrogate_endpoints.yaml"
)
_LITERATURE_START_PATTERNS = (
    re.compile(r"(?m)^# .+\bReport\s*$"),
    re.compile(r"(?m)^Disease (?:Pathophysiology|Characteristics) Research Report\s*$"),
    re.compile(r"(?m)^## Executive Summary\s*$"),
    re.compile(r"(?m)^## Key Findings\s*$"),
    re.compile(r"(?m)^## Pathophysiology [Dd]escription\b.*$"),
    re.compile(r"(?m)^Pathophysiology [Dd]escription\b.*$"),
    re.compile(r"(?m)^## \d+\. Core Pathophysiology\b.*$"),
    re.compile(r"(?m)^## \d+\. Disease Information\b.*$"),
    re.compile(r"(?m)^## Disease Information\b.*$"),
    re.compile(r"(?m)^### Disorder\s*$"),
)
_RELATIVE_URL_ATTR_PATTERN = re.compile(
    r'(?P<attr>\b(?:src|href))=(?P<quote>["\'])(?P<url>[^"\']+)(?P=quote)',
    re.IGNORECASE,
)

# Canonical display order for phenotype categories (matches HPO_TOP_LEVEL_CATEGORIES)
_CATEGORY_ORDER = list(HPO_TOP_LEVEL_CATEGORIES.values())


def _load_hpo_category_cache() -> dict[str, list[str]]:
    """Load the HP-term-to-category cache written by browser_export."""
    return _read_hpo_category_cache(_PATHS.get("_HPO_CATEGORY_CACHE_PATH"))


@lru_cache(maxsize=8)
def _read_hpo_category_cache(cache_path: Path) -> dict[str, list[str]]:
    """Keyed on the resolved path, so a later checkout is not served the first one's file."""
    if cache_path.exists():
        return json.loads(cache_path.read_text())
    return {}


def _phenotype_primary_category(hp_id: str | None) -> str | None:
    """Return the HPO broad category a phenotype card is filed under, if any."""
    if not hp_id:
        return None
    categories = _load_hpo_category_cache().get(hp_id) or []
    return categories[0] if categories else None


@lru_cache(maxsize=8)
def _pathograph_mean_edge_count(disorders_dir: Path) -> int | None:
    """Mean pathograph edge count the page compares itself against (#14539).

    Read from the committed ``cache/pathograph_stats.json``, which the page
    build rewrites, so a single-file render does not build every disorder's
    causal graph. Only when that file is absent is the mean computed by walking
    ``disorders_dir``.
    """
    stats = pathograph_stats.read_stats(_PATHS.get("_PATHOGRAPH_STATS_PATH"))
    if stats is not None and "mean_edge_count" in stats:
        return stats["mean_edge_count"]
    return pathograph_stats.compute_mean_edge_count(disorders_dir)


def _add_pathograph_grouping_context(
    pathograph_data: str, disorder: dict, mean_edge_count: int | None
) -> str:
    """Attach the keys the client-side "Group by" control groups on.

    Each node gains ``group_keys`` (a phenotype's HPO broad category, the
    module stems a pathophysiology node conforms to), and the payload gains
    ``grouping.mean_edge_count``. Nothing is collapsed here: grouping happens
    in the page script, so the node and edge lists stay as graph.py built them.
    """
    if not pathograph_data:
        return pathograph_data
    data = json.loads(pathograph_data)
    modules_by_name: dict[str, list[str]] = {}
    for item in disorder.get("pathophysiology") or []:
        if not isinstance(item, dict) or not item.get("name"):
            continue
        stems = [module_stem(ref) for ref in iter_conforms_to(item)]
        if stems:
            modules_by_name[item["name"]] = list(dict.fromkeys(stems))
    for node in data.get("nodes", []):
        keys: dict[str, object] = {}
        if node.get("node_type") == "phenotype":
            category = _phenotype_primary_category(
                (node.get("meta") or {}).get("term_id")
            )
            if category:
                keys["phenotype_system"] = category
        elif (
            node.get("node_type") == "pathophysiology" and node["id"] in modules_by_name
        ):
            keys["modules"] = modules_by_name[node["id"]]
        if keys:
            node["group_keys"] = keys
    data["grouping"] = {"mean_edge_count": mean_edge_count}
    return json.dumps(data)


def _group_phenotypes_by_category(
    phenotypes: list[dict],
) -> list[tuple[str, list[dict]]]:
    """Group phenotypes by their HPO broad category, returning (category, phenotypes) pairs.

    Phenotypes without an HP term go into an "Other" group at the end.
    """
    cache = _load_hpo_category_cache()
    groups: dict[str, list[dict]] = defaultdict(list)
    seen: set[int] = set()

    for i, pheno in enumerate(phenotypes):
        hp_id = None
        pt = pheno.get("phenotype_term")
        if pt:
            term = pt.get("term")
            if term:
                hp_id = term.get("id")

        if hp_id and hp_id in cache:
            categories = cache[hp_id]
            if categories:
                # Assign to the first (most specific) category
                groups[categories[0]].append(pheno)
                seen.add(i)

    # Anything not resolved goes to "Other"
    for i, pheno in enumerate(phenotypes):
        if i not in seen:
            groups["Other"].append(pheno)

    # Sort by canonical order
    result = []
    for cat in _CATEGORY_ORDER:
        if cat in groups:
            result.append((cat, groups[cat]))
    if "Other" in groups:
        result.append(("Other", groups["Other"]))
    return result


STRICT_HIERARCHIES = {
    "ICD10CM": {
        "adapter": "sqlite:obo:icd10cm",
        "root": "ICD10CM:ICD-10-CM",
        "label": "ICD-10-CM",
    },
    "NCIT": {
        "adapter": "sqlite:obo:ncit",
        "root": "NCIT:C7057",
        "label": "NCIT",
    },
}


@lru_cache(maxsize=1)
def _load_prefix_map() -> dict:
    schema_path = Path(__file__).parent / "schema" / "dismech.yaml"
    try:
        prefixes = _fast_yaml_load(schema_path.read_text()).get("prefixes", {})
    except FileNotFoundError:
        return {}
    return {
        prefix: base
        for prefix, base in prefixes.items()
        if isinstance(prefix, str) and isinstance(base, str)
    }


_CURIE_RE = re.compile(r"^[A-Za-z][A-Za-z0-9._-]*:[^\s]+$")


def is_curie(value: object) -> bool:
    """Whether a string is CURIE-shaped, so it is worth handing to a resolver.

    Used for identifiers curated as free text -- an ``ExternalAssertion``'s
    ``external_id`` is ``ORPHA:558`` on one record and an opaque ClinGen
    ``assertion_<uuid>-<timestamp>`` on the next, and only the former should
    become a resolver link.

    Shape is all this can promise. ``curie_to_url`` never fails: a prefix the
    schema map does not carry (``ORPHA``, ``OMIM`` and ``CGGV`` are all absent)
    falls through to ``https://bioregistry.io/{curie}``, which resolves for a
    registered prefix and 404s otherwise. That is the same treatment these
    identifiers already get as evidence references elsewhere on the page.
    """
    return bool(value) and bool(_CURIE_RE.match(str(value)))


def curie_to_url(curie: str) -> str:
    """Convert a CURIE to a resolvable URL."""
    if not curie:
        return "#"

    if curie.startswith(("http://", "https://")):
        return curie

    if ":" not in curie:
        return "#"

    prefix, local_id = curie.split(":", 1)
    prefix_map = _load_prefix_map()
    base = prefix_map.get(prefix)
    if base:
        if "{id}" in base:
            return base.format(id=local_id)
        return f"{base}{local_id}"

    return f"https://bioregistry.io/{curie}"


_strip_line_end_whitespace = strip_line_end_whitespace
_compact_html_whitespace = compact_html_whitespace


def write_disorder_assets(
    assets_dir: Path,
    template_dir: Path | None = None,
) -> dict[str, str]:
    """Write shared disorder CSS/JS assets to ``assets_dir`` if missing or changed."""
    if template_dir is None:
        template_dir = Path(__file__).parent / "templates"
    env = _get_shared_env(str(template_dir))
    # Pass a synthetic path under ``assets_dir.parent / "disorders"`` so
    # ``write_page_assets`` resolves directly to ``assets_dir``.
    _, versions = write_page_assets(
        assets_dir.parent / "disorders" / "_assets.html",
        TEMPLATE_ASSETS["disorder.html.j2"],
        env=env,
    )
    return versions


def _prune_orphan_pages(
    output_dir: Path,
    rendered: list[Path],
    *,
    label: str,
    keep_names: tuple[str, ...] = ("index.html",),
) -> list[Path]:
    """Delete ``*.html`` pages in ``output_dir`` that a *full* build did not write.

    Page filenames come from ``slugify(name)`` rather than the source YAML stem,
    so renaming an entry silently forks its page: the new slug gets rendered and
    the old one is left behind forever as a stale, publicly served snapshot
    (issue #7426). After a full build the rendered set is authoritative, so any
    other HTML file directly in the output directory has no KB source and is
    removed.

    Only ever call this from a full build. On an incremental build (``only=`` /
    ``--changed``) the rendered set is a small subset by design (issue #5507),
    and pruning would delete every page that simply was not rebuilt.

    Args:
        output_dir: Directory holding the generated pages.
        rendered: Page paths written by this build.
        label: Noun used in log lines (e.g. ``"disorder"``).
        keep_names: Filenames never pruned, for pages generated elsewhere.

    Returns:
        List of deleted page paths.
    """
    if not output_dir.is_dir():
        return []

    # An empty rendered set is never authoritative: a full build that wrote
    # nothing means the *input* was missing (e.g. a mistyped input directory),
    # not that every existing page is an orphan. Without this, one bad path
    # argument would delete the entire output directory.
    if not rendered:
        return []

    keep = {path.resolve() for path in rendered}
    # A case-only slug difference (``Holt-Oram_Syndrome`` vs
    # ``Holt-Oram_syndrome``) is two distinct pages on Linux but one file on a
    # case-insensitive filesystem, where deleting the "orphan" would throw away
    # the page just rendered. Fall back to a same-file check before unlinking.
    keep_by_folded_name: dict[str, list[Path]] = defaultdict(list)
    for path in rendered:
        keep_by_folded_name[path.name.casefold()].append(path)

    removed: list[Path] = []
    for page in sorted(output_dir.glob("*.html")):
        if page.name in keep_names or page.resolve() in keep:
            continue
        if any(
            page.samefile(candidate)
            for candidate in keep_by_folded_name.get(page.name.casefold(), ())
            if candidate.exists()
        ):
            continue
        page.unlink()
        removed.append(page)
        print(f"Pruned orphan {label} page: {page}")

    if removed:
        print(f"Pruned {len(removed)} orphan {label} page(s) from {output_dir}")
    return removed


def _normalize_disorder_lookup(value: str | None) -> str:
    """Normalize disease names/slugs for tolerant internal-link lookup."""
    if not value:
        return ""
    normalized = re.sub(r"[^a-z0-9]+", " ", str(value).casefold())
    return " ".join(normalized.split())


def _extract_disorder_term_id(disorder: dict) -> str | None:
    """Extract MONDO/ontology term id from a disorder model if present."""
    disease_term = disorder.get("disease_term")
    if not isinstance(disease_term, dict):
        return None
    term = disease_term.get("term")
    if not isinstance(term, dict):
        return None
    term_id = term.get("id")
    if not term_id:
        return None
    return str(term_id)


def _resolve_local_disorder_href(
    curie: str | None,
    by_term: dict[str, str],
    *,
    local_prefix: str = "",
    excluded_term_ids: set[str] | None = None,
) -> str | None:
    """Resolve MONDO CURIEs to local disorder-page hrefs when available."""
    if not isinstance(curie, str) or not curie:
        return None
    term_id = curie.upper()
    if not term_id.startswith("MONDO:"):
        return None
    if excluded_term_ids and term_id in excluded_term_ids:
        return None
    page_filename = by_term.get(term_id)
    if not page_filename:
        return None
    return f"{local_prefix}{page_filename}"


def _build_dismech_page_url_filter(
    disorders_dir: Path,
    *,
    local_prefix: str = "",
    excluded_term_ids: set[str] | None = None,
) -> Callable[[str], str | None]:
    """Build a filter that resolves MONDO CURIEs to local DisMech page hrefs."""
    by_term, _ = _build_disorder_page_index(str(disorders_dir.resolve()))
    excluded = {
        term_id.upper()
        for term_id in (excluded_term_ids or set())
        if isinstance(term_id, str) and term_id
    }

    def _curie_to_dismech_url(curie: str) -> str | None:
        return _resolve_local_disorder_href(
            curie,
            by_term,
            local_prefix=local_prefix,
            excluded_term_ids=excluded,
        )

    return _curie_to_dismech_url


def _build_gene_page_url_filter(disorders_dir: Path) -> Callable[[str], str | None]:
    """Resolve an HGNC CURIE to its ``pages/genes/`` page, if the gene has one.

    Uses the gene-page rule itself (``dismech.genes.render.gene_page_ids``), so
    a disorder page links exactly the genes the gene build writes pages for.
    """
    from dismech.genes.render import gene_page_ids, gene_page_name
    from dismech.genes.slice import normalize_hgnc_id

    kb_root = str(disorders_dir.resolve().parent)

    def _gene_page_url(curie: str) -> str | None:
        hgnc_id = normalize_hgnc_id(curie)
        # Resolved on first use, not when the filter is built, so a page
        # with no gene chip never pays for the KB walk. Memoised per KB root.
        if hgnc_id is None or hgnc_id not in gene_page_ids(kb_root):
            return None
        return f"../genes/{gene_page_name(hgnc_id)}"

    return _gene_page_url


def _build_has_local_disorder_filter(
    disorders_dir: Path,
) -> Callable[[str], bool]:
    """Build a filter that reports whether a MONDO CURIE resolves to a local page."""
    by_term, _ = _build_disorder_page_index(str(disorders_dir.resolve()))

    def _has_local_disorder_page(curie: str) -> bool:
        return _resolve_local_disorder_href(curie, by_term) is not None

    return _has_local_disorder_page


def _resolve_local_disorder_slug_href(
    slug: str | None,
    by_name: dict[str, str],
    *,
    local_prefix: str = "",
) -> str | None:
    """Resolve a disorder slug/name token to a local disorder-page href."""
    if not isinstance(slug, str) or not slug:
        return None
    page_filename = by_name.get(_normalize_disorder_lookup(slug))
    if not page_filename:
        return None
    return f"{local_prefix}{page_filename}"


def _build_dismech_slug_page_url_filter(
    disorders_dir: Path,
    *,
    local_prefix: str = "",
) -> Callable[[str], str | None]:
    """Build a filter that resolves disorder slug/name tokens to local page hrefs."""
    _, by_name = _build_disorder_page_index(str(disorders_dir.resolve()))

    def _slug_to_dismech_url(slug: str) -> str | None:
        return _resolve_local_disorder_slug_href(
            slug,
            by_name,
            local_prefix=local_prefix,
        )

    return _slug_to_dismech_url


def _build_has_local_disorder_slug_filter(
    disorders_dir: Path,
) -> Callable[[str], bool]:
    """Build a filter that reports whether a disorder slug/name token resolves locally."""
    _, by_name = _build_disorder_page_index(str(disorders_dir.resolve()))

    def _has_local_disorder_slug_page(slug: str) -> bool:
        return _resolve_local_disorder_slug_href(slug, by_name) is not None

    return _has_local_disorder_slug_page


# MODEL_RUNS_DIR and MODELS_ROOT are lazy module attributes; see `_PATHS` above.


def _make_anchor_id(prefix: str, value: str) -> str:
    """Build a stable HTML anchor ID for an in-page object."""
    slug = re.sub(r"[^a-z0-9]+", "-", str(value).casefold()).strip("-")
    return f"{prefix}-{slug or 'item'}"


def _claim_anchor_id(base_id: str, used: set[str]) -> str:
    """Return an unused anchor ID derived from base_id, recording the claim.

    Probes past any suffix a differently-named sibling already took, so
    "Foo", "Foo", and "Foo 2" cannot all land on the same ID.
    """
    anchor_id = base_id
    occurrence = 1
    while anchor_id in used:
        occurrence += 1
        anchor_id = f"{base_id}-{occurrence}"
    used.add(anchor_id)
    return anchor_id


# Sections whose cards are reachable as pathograph nodes. The second element
# must match the node_type emitted by dismech.graph (see graph.NODE_COLORS), so
# the pathograph click handler can resolve a node to its card via the
# data-dismech-node / data-dismech-type attribute pair.
_CARD_ANCHOR_SECTIONS: tuple[tuple[str, str], ...] = (
    ("phenotypes", "phenotype"),
    ("environmental", "environmental"),
    ("genetic", "genetic"),
    ("treatments", "treatment"),
    ("biochemical", "biochemical"),
)


def _annotate_card_anchors(disorder: dict) -> None:
    """Attach in-page anchor IDs to the cards a pathograph node can point at.

    Pathophysiology, hypothesis, and model cards already get anchors elsewhere;
    this fills the remaining sections so every pathograph node type has a
    jump target. IDs are de-duplicated within a section because two items may
    slugify to the same value.
    """
    for section_key, node_type in _CARD_ANCHOR_SECTIONS:
        items = disorder.get(section_key) or []
        if not isinstance(items, list):
            continue
        used: set[str] = set()
        for item in items:
            if not isinstance(item, dict):
                continue
            name = item.get("name")
            if not name:
                continue
            item["_anchor_id"] = _claim_anchor_id(
                _make_anchor_id(node_type, str(name)), used
            )


def _annotate_variant_anchors(disorder: dict) -> None:
    """Attach anchor IDs to variant entries so pathograph nodes can reach them.

    Variants are drawn as ``genetic`` pathograph nodes but live in their own
    blocks (disease-level ``variants:`` and per-gene ``genetic[].variants:``),
    so they take a ``variant-`` prefix that cannot collide with a gene's own
    anchor. Iteration order matches ``graph.iter_variant_items``.
    """
    used: set[str] = set()
    for _parent_name, variant in iter_variant_items(disorder):
        name = variant.get("name")
        if not name:
            continue
        variant["_anchor_id"] = _claim_anchor_id(
            _make_anchor_id("variant", str(name)), used
        )


# Sections that are the *target* of a hash-anchor entity reference
# (`attaches_to`, `would_support`, `would_refute`, perturbation/readout
# `target`) but are not pathograph nodes, so their cards carry no
# `data-dismech-node` pair -- the anchor exists purely so a reference chip can
# link to the card (issue #9193). The second element is the anchor-ID prefix;
# the third names the slots an entity reference matches on, mirroring
# `entity_refs.SECTION_KEYS` for these sections.
#
# Only sections the disorder template actually renders are listed. `diagnosis`,
# `prevalence`, `progression`, `imaging_findings`, `epidemiology`,
# `transmission`, `infectious_agent` and `stages` are referenced in content but
# have no card on the page at all, so there is nothing to link to; those refs
# stay plain chips until the page renders them.
#: Section slot -> the `id` its card already carries in the template, for
#: resolving a whole-section reference (`treatments#`). Only sections the page
#: actually renders a card for appear here; `prevalence`, `progression`,
#: `diagnosis`, `clinical_burden` and friends have no card, so a whole-section
#: reference to them stays a plain chip (issue #9394).
_SECTION_CARD_ANCHORS: dict[str, str] = {
    "definitions": "definitions",
    "inheritance": "inheritance",
    "has_subtypes": "subtypes",
    "mechanistic_hypotheses": "mechanistic-hypotheses",
    "discussions": "discussions",
    "pathophysiology": "pathophysiology",
    "histopathology": "histopathology",
    "phenotypes": "phenotypes",
    "genetic": "genetic",
    "variants": "variants",
    "external_assertions": "external-assertions",
    "treatments": "treatments",
    "differential_diagnoses": "differentials",
    "datasets": "datasets",
    "clinical_trials": "trials",
    # These two have *dedicated* anchor divs immediately above their cards --
    # `<div id="experimental-models"></div>` and `<div id="animal-models"></div>`
    # -- each inside `{% if <section> %}`, exactly the guard below. Prefer them
    # over the `models` id the cards also carry: that one is shared, and lands
    # on whichever model card renders first (`{% if not experimental_models %}`
    # on the animal card, and likewise for computational), so it is not a
    # per-section anchor at all.
    "experimental_models": "experimental-models",
    "animal_models": "animal-models",
    # Cards added in #9505.
    "clinical_burden": "clinical-burden",
    "diagnosis": "diagnosis",
    "imaging_findings": "imaging-findings",
    "progression": "progression",
    "stages": "stages",
    "prevalence": "prevalence",
    "epidemiology": "epidemiology",
    "infectious_agent": "infectious-agent",
    "transmission": "transmission",
    # `computational_models` has no dedicated anchor -- only the shared,
    # conditional `models` id -- so there is nothing a per-section guard can
    # safely point at, and pointing it at a card showing *other* models would be
    # a wrong target rather than a missing one. `comorbidities` is absent
    # because it is not a Disease slot and so never appears in SECTION_KEYS.
}

#: HTML id on the page header, the target of a `disease#<name>` reference.
_DISEASE_ANCHOR_ID = "disease-entry"

_REF_TARGET_ANCHOR_SECTIONS: tuple[tuple[str, str], ...] = (
    ("definitions", "definition"),
    ("inheritance", "inheritance"),
    ("has_subtypes", "subtype"),
    ("histopathology", "histopathology"),
    ("differential_diagnoses", "differential-diagnosis"),
    ("datasets", "dataset"),
    ("clinical_trials", "clinical-trial"),
    # Sections the page gained cards for in #9505. Their key slot is not always
    # `name` -- `progression` is keyed on `phase` and `prevalence` on
    # `population` -- but `_section_key_slots` reads that from `SECTION_KEYS`
    # rather than restating it.
    ("diagnosis", "diagnosis"),
    ("imaging_findings", "imaging-finding"),
    ("progression", "progression"),
    ("stages", "stage"),
    ("prevalence", "prevalence"),
    ("epidemiology", "epidemiology"),
    ("infectious_agent", "infectious-agent"),
    ("transmission", "transmission"),
)


def _section_key_slots(section_key: str) -> tuple[str, ...]:
    """The slots an entity reference matches on, per ``SECTION_KEYS``.

    Read out of that map rather than restated here: two maps that must agree
    eventually disagree, and `SECTION_KEYS` being the single source of truth is
    the whole point of `entity_refs`.
    """
    for slot, key_slots in SECTION_KEYS.values():
        if slot == section_key:
            return key_slots
    return ("name",)


def _annotate_ref_target_anchors(disorder: dict) -> None:
    """Attach anchor IDs to cards that entity references point at.

    The ID is derived from the first key slot the item actually carries, so a
    dataset referenced by accession and one referenced by title both land on
    their own card. IDs are de-duplicated within a section because two items
    may slugify to the same value.
    """
    for section_key, prefix in _REF_TARGET_ANCHOR_SECTIONS:
        key_slots = _section_key_slots(section_key)
        items = disorder.get(section_key) or []
        if not isinstance(items, list):
            continue
        used: set[str] = set()
        for item in items:
            if not isinstance(item, dict):
                continue
            value = next(
                (
                    item.get(k)
                    for k in key_slots
                    if isinstance(item.get(k), str) and item.get(k)
                ),
                None,
            )
            if not value:
                continue
            item["_anchor_id"] = _claim_anchor_id(
                _make_anchor_id(prefix, str(value)), used
            )


def _annotate_external_assertion_anchors(disorder: dict) -> None:
    """Attach anchor IDs to disease-level external assertions (issue #8044).

    These are not pathograph nodes -- ``dismech.graph`` emits none -- so the
    cards carry no ``data-dismech-node`` pair; the anchor exists so the section
    can be deep-linked and so future cross-references have a target. IDs are
    de-duplicated because two registry records may slugify to the same value.
    """
    assertions = disorder.get("external_assertions") or []
    if not isinstance(assertions, list):
        return
    used: set[str] = set()
    for assertion in assertions:
        if not isinstance(assertion, dict):
            continue
        name = assertion.get("name") or assertion.get("external_id")
        if not name:
            continue
        assertion["_anchor_id"] = _claim_anchor_id(
            _make_anchor_id("external-assertion", str(name)), used
        )


def _build_semantic_ref_index(disorder: dict) -> dict[str, str]:
    """Resolve YAML semantic refs to in-page HTML fragment links.

    Driven by ``entity_refs.SECTION_KEYS`` -- the same map the foreign-key test
    resolves against -- so a reference that the test says points at a real
    object becomes a live in-page link rather than a dead chip (issue #9193).
    Both the singular and plural spelling of a section resolve, because content
    uses both.

    A section whose cards carry no ``_anchor_id`` is skipped: the page has no
    target for it, and emitting a link to an anchor that does not exist is
    worse than leaving the chip plain. Call this after the ``_annotate_*``
    anchor passes.
    """
    ref_index: dict[str, str] = {}

    # `disease#<name>` is a virtual whole-entry anchor rather than a section, so
    # it is absent from SECTION_KEYS by design (see entity_refs) and has to be
    # indexed on its own. It points at the page header.
    disease_name = disorder.get("name")
    if isinstance(disease_name, str) and disease_name:
        ref_index[f"{DISEASE_KIND}#{disease_name}"] = f"#{_DISEASE_ANCHOR_ID}"
    # `disease#` with an empty anchor is the same target.
    ref_index[f"{DISEASE_KIND}#"] = f"#{_DISEASE_ANCHOR_ID}"

    # Whole-section references (`treatments#`), for the sections that have a
    # card to jump to. Both spellings of a section resolve to the same card.
    #
    # Note this is deliberately stricter than *resolution*: `treatments#`
    # resolves in an entry curating no treatments (that is the point -- a
    # KNOWLEDGE_GAP attached to a section because it is empty), but the card is
    # only rendered when the section has content, so linking to `#treatments`
    # there would point at an anchor that does not exist on the page. Resolution
    # answers "is this a real section"; the link answers "is there somewhere to
    # jump to", and they are not the same question.
    for kind, (section_key, _keys) in SECTION_KEYS.items():
        card = _SECTION_CARD_ANCHORS.get(section_key)
        if card and disorder.get(section_key):
            ref_index.setdefault(f"{kind}#", f"#{card}")

    # Singleton sections are absent from SECTION_KEYS by design -- they carry no
    # `name` to key on, so `clinical_burden#` is the only form they take (see
    # entity_refs). They still get a card, so index the whole-section form here
    # rather than leaving the one reference shape they have unlinked.
    for section_key in SINGLETON_SECTIONS:
        card = _SECTION_CARD_ANCHORS.get(section_key)
        if card and disorder.get(section_key):
            ref_index.setdefault(f"{section_key}#", f"#{card}")

    for kind, (section_key, key_slots) in SECTION_KEYS.items():
        for item in section_items(disorder, section_key):
            if not isinstance(item, dict):
                continue
            if section_key == "pathophysiology":
                # The only section whose anchor is derivable without an
                # annotate pass, and the one every other page feature already
                # assumes is present.
                name = item.get("name")
                if not name:
                    continue
                item.setdefault(
                    "_anchor_id", _make_anchor_id("pathophysiology", str(name))
                )
            elif section_key == "discussions":
                # Discussion cards use the raw discussion_id as their HTML id.
                item.setdefault("_anchor_id", item.get("discussion_id"))
            anchor_id = item.get("_anchor_id")
            if not anchor_id:
                continue
            for key in key_slots:
                value = item.get(key)
                if isinstance(value, str) and value:
                    ref_index.setdefault(f"{kind}#{value}", f"#{anchor_id}")

    return ref_index


@lru_cache(maxsize=8)
def _build_disorder_page_index(
    disorders_dir: str,
) -> tuple[dict[str, str], dict[str, str]]:
    """Build indexes for resolving disorder pages by term ID or name."""
    root = Path(disorders_dir)
    by_term_candidates: dict[str, set[str]] = defaultdict(set)
    by_name_candidates: dict[str, set[str]] = defaultdict(set)

    for disorder_path in sorted(root.glob("*.yaml")):
        if disorder_path.name.endswith(".history.yaml"):
            continue
        try:
            disorder = load_disorder_shared(disorder_path) or {}
        except Exception:
            continue
        disorder_name = disorder.get("name") or disorder_path.stem
        page_filename = f"{slugify(str(disorder_name))}.html"

        term_id = _extract_disorder_term_id(disorder)
        if term_id:
            by_term_candidates[term_id.upper()].add(page_filename)

        for candidate in (disorder_name, disorder_path.stem):
            lookup_key = _normalize_disorder_lookup(
                str(candidate) if candidate else None
            )
            if lookup_key:
                by_name_candidates[lookup_key].add(page_filename)

    by_term = {
        term_id: next(iter(page_names))
        for term_id, page_names in by_term_candidates.items()
        if len(page_names) == 1
    }
    by_name = {
        lookup_key: next(iter(page_names))
        for lookup_key, page_names in by_name_candidates.items()
        if len(page_names) == 1
    }
    return by_term, by_name


def _annotate_internal_differential_links(
    disorder: dict,
    current_page_filename: str,
    disorders_dir: Path,
) -> None:
    """Attach local DisMech page hrefs to differential entries when resolvable."""
    differential_items = disorder.get("differential_diagnoses") or []
    if isinstance(differential_items, dict):
        entries = differential_items.values()
    elif isinstance(differential_items, list):
        entries = differential_items
    else:
        return

    by_term, by_name = _build_disorder_page_index(str(disorders_dir.resolve()))
    default_current_page = f"{slugify(str(disorder.get('name') or ''))}.html"
    for diff in entries:
        if not isinstance(diff, dict):
            continue
        diff.pop("dismech_page_href", None)

        href = None
        disease_term = diff.get("disease_term")
        if isinstance(disease_term, dict):
            term = disease_term.get("term")
            if isinstance(term, dict):
                term_id = term.get("id")
                if term_id:
                    href = by_term.get(str(term_id).upper())

        if not href:
            href = by_name.get(_normalize_disorder_lookup(diff.get("name")))

        if href and href not in {current_page_filename, default_current_page}:
            diff["dismech_page_href"] = href


def _annotate_model_links(
    disorder: dict, *, node_anchor_prefix: str = "pathophysiology"
) -> None:
    """Attach in-page anchors and bidirectional model-to-pathophysiology links.

    Used for disorder and module pages alike, since both carry the same model
    sections (#13123). ``node_anchor_prefix`` is the prefix the page uses for
    its pathophysiology anchors: module pages anchor nodes as
    ``module-pathophysiology-*`` so that a link resolves to the node's card.
    """
    pathophysiology_items = disorder.get("pathophysiology") or []
    if not isinstance(pathophysiology_items, list):
        return

    patho_by_name: dict[str, dict] = {}
    for item in pathophysiology_items:
        if not isinstance(item, dict):
            continue
        name = item.get("name")
        if not name:
            continue
        item["_anchor_id"] = _make_anchor_id(node_anchor_prefix, name)
        item["_experimental_model_links"] = []
        item["_animal_model_links"] = []
        item["_computational_model_links"] = []
        patho_by_name[str(name)] = item

    experimental_models = disorder.get("experimental_models") or []
    if isinstance(experimental_models, list):
        for model in experimental_models:
            if not isinstance(model, dict):
                continue
            model_name = model.get("name")
            if not model_name:
                continue

            model["_anchor_id"] = _make_anchor_id("experimental-model", model_name)
            resolved_links: list[dict] = []

            for link in model.get("modeled_mechanisms") or []:
                if not isinstance(link, dict):
                    continue
                target = link.get("target")
                if not target:
                    continue

                resolved_link = dict(link)
                target_item = patho_by_name.get(str(target))
                if target_item is None:
                    continue

                resolved_link["_target_anchor"] = target_item["_anchor_id"]
                resolved_links.append(resolved_link)
                target_item["_experimental_model_links"].append(
                    {
                        "model_name": model_name,
                        "model_anchor": model["_anchor_id"],
                        "description": link.get("description"),
                        "experimental_model_type": model.get("experimental_model_type"),
                        "namo_type": model.get("namo_type"),
                    }
                )

            model["_modeled_mechanisms_resolved"] = resolved_links

    # Animal models reach the pathograph through the same link object. Their
    # `name` is optional, so fall back to a genotype/species label rather than
    # dropping the model the way the name-keyed loops above do.
    animal_models = disorder.get("animal_models") or []
    if isinstance(animal_models, list):
        for model in animal_models:
            if not isinstance(model, dict):
                continue
            model_name = animal_model_label(model)
            if not model_name:
                continue

            model["_display_name"] = model_name
            model["_anchor_id"] = _make_anchor_id("animal-model", model_name)
            resolved_links = []

            for link in model.get("modeled_mechanisms") or []:
                if not isinstance(link, dict):
                    continue
                target = link.get("target")
                if not target:
                    continue

                resolved_link = dict(link)
                target_item = patho_by_name.get(str(target))
                if target_item is None:
                    continue

                resolved_link["_target_anchor"] = target_item["_anchor_id"]
                resolved_links.append(resolved_link)
                target_item["_animal_model_links"].append(
                    {
                        "model_name": model_name,
                        "model_anchor": model["_anchor_id"],
                        "description": link.get("description"),
                        "relationship": link.get("relationship"),
                        "fidelity": link.get("fidelity"),
                        "species": model.get("species"),
                        "genotype": model.get("genotype"),
                    }
                )

            model["_modeled_mechanisms_resolved"] = resolved_links

    computational_models = disorder.get("computational_models") or []
    if isinstance(computational_models, list):
        for model in computational_models:
            if not isinstance(model, dict):
                continue
            model_name = model.get("name")
            if not model_name:
                continue

            model["_anchor_id"] = _make_anchor_id("computational-model", model_name)

            # Tag each phenotype threshold with the same discriminator the run
            # artifact publishes, so the template never re-derives the rule.
            # `below` thresholds are ratios of baseline, `above` are absolute
            # readings; the template renders the "x baseline" suffix off this.
            # That is dismech-perturb's evaluation rule. A repository-authored
            # model (models/<id>/spec.yaml) runs its own comparison, which is
            # absolute in both directions, so the ratio suffix would misstate it.
            model_id = model.get("model_id")
            authored = (
                bool(model_id)
                and (
                    model_dir(str(model_id), _PATHS.get("MODELS_ROOT")) / SPEC_NAME
                ).is_file()
            )
            for variable in model.get("variables") or []:
                if not isinstance(variable, dict):
                    continue
                for mapping in variable.get("mappings_list") or []:
                    if isinstance(mapping, dict) and mapping.get("threshold_direction"):
                        mapping["_threshold_kind"] = (
                            "absolute"
                            if authored
                            else threshold_kind(str(mapping["threshold_direction"]))
                        )

            # Attach the committed dismech-perturb run, when the model has one.
            # Results are derived (regenerated by `just gen-model-results`), so
            # they live in exports/model_runs/ rather than in the KB YAML.
            # A model whose files live in models/<model_id>/ has a generated page
            # of its own (pages/models/<model_id>.html, see dismech.model_pages).
            if (
                model_id
                and model_dir(str(model_id), _PATHS.get("MODELS_ROOT")).is_dir()
            ):
                model["_model_page_href"] = f"../models/{model_id}.html"
                model["_model_runs_in_browser"] = (
                    model_dir(str(model_id), _PATHS.get("MODELS_ROOT"))
                    / BROWSER_RUNNER_NAME
                ).is_file()
            # Anchored to the repo root, not the CWD: with a relative default,
            # rendering from anywhere else silently drops the results block
            # instead of failing.
            run_results = (
                load_model_run_results(str(model_id), _PATHS.get("MODEL_RUNS_DIR"))
                if model_id
                else None
            )
            if run_results:
                # Resolve each scenario's causal_root to an in-page anchor, so a
                # result row links to the mechanism node it drives.
                for scenario in run_results.get("scenarios") or []:
                    root = scenario.get("causal_root")
                    target_item = patho_by_name.get(str(root)) if root else None
                    scenario["_causal_root_anchor"] = (
                        target_item.get("_anchor_id") if target_item else None
                    )
                model["_run_results"] = run_results

            resolved_links: list[dict] = []

            for link in model.get("modeled_mechanisms") or []:
                if not isinstance(link, dict):
                    continue
                target = link.get("target")
                if not target:
                    continue

                resolved_link = dict(link)
                target_item = patho_by_name.get(str(target))
                if target_item is None:
                    continue

                resolved_link["_target_anchor"] = target_item["_anchor_id"]
                resolved_links.append(resolved_link)
                target_item["_computational_model_links"].append(
                    {
                        "model_name": model_name,
                        "model_anchor": model["_anchor_id"],
                        "description": link.get("description"),
                        "model_type": model.get("model_type"),
                        "model_software": model.get("model_software"),
                        "model_format": model.get("model_format"),
                    }
                )

            model["_modeled_mechanisms_resolved"] = resolved_links

    _annotate_proposed_experiment_model_links(disorder, patho_by_name)


def _annotate_proposed_experiment_model_links(
    disorder: dict, patho_by_name: dict[str, dict]
) -> None:
    """Resolve pathograph-link anchors for model systems inside a *proposed* experiment.

    A ``Discussion.proposed_experiments`` entry may declare ``model_systems``
    with ``modeled_mechanisms``, carrying the same ``ModelMechanismLink`` — and
    so the same ``fidelity``, ``model_scale``, ``limitations`` and typed
    ``divergences`` — as a curated model. Without this, those caveats are in the
    YAML and in the exports but invisible on the page, which makes recording a
    limitation structurally *worse* for a reader than writing it as prose.

    Deliberately resolves the anchor only, and does **not** append to the node's
    ``_experimental_model_links``. That back-link draws the "models informing
    this mechanism" crosslink on a pathophysiology card, and a model system that
    exists solely inside a proposal has not informed anything: listing it there
    would present a hypothetical as curated evidence. The experiment is reached
    from the discussion that proposes it, which is the honest route to it.
    """
    discussions = disorder.get("discussions") or []
    if not isinstance(discussions, list):
        return

    for discussion in discussions:
        if not isinstance(discussion, dict):
            continue
        for experiment in discussion.get("proposed_experiments") or []:
            if not isinstance(experiment, dict):
                continue
            # The experiment carries three model lists; each control carries
            # model systems with the same shape.
            model_lists = [experiment.get(slot) for slot in EXPERIMENT_MODEL_SLOTS]
            model_lists.extend(
                control.get("model_systems")
                for control in experiment.get("controls") or []
                if isinstance(control, dict)
            )
            for models in model_lists:
                if not isinstance(models, list):
                    continue
                for model in models:
                    if not isinstance(model, dict):
                        continue
                    resolved_links: list[dict] = []
                    for link in model.get("modeled_mechanisms") or []:
                        if not isinstance(link, dict):
                            continue
                        target = link.get("target")
                        if not target:
                            continue
                        target_item = patho_by_name.get(str(target))
                        if target_item is None:
                            continue
                        resolved_link = dict(link)
                        resolved_link["_target_anchor"] = target_item["_anchor_id"]
                        resolved_links.append(resolved_link)
                    if resolved_links:
                        model["_modeled_mechanisms_resolved"] = resolved_links


def _coerce_string_list(value: object) -> list[str]:
    """Normalize schema values that may be absent, scalar, or multivalued."""
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item) for item in value if item is not None and str(item).strip()]
    if isinstance(value, str):
        return [value] if value.strip() else []
    return [str(value)]


#: Order in which evidence-balance chips are shown on a hypothesis box.
_HYPOTHESIS_EVIDENCE_ORDER = (
    "SUPPORT",
    "REFUTE",
    "NO_EVIDENCE",
)


def _hypothesis_evidence_tally(hypothesis: dict) -> list[dict]:
    """Count a hypothesis's evidence items by ``supports`` value.

    A DEPRECATED hypothesis often still carries more supporting than refuting
    citations, because the supporting literature accumulated over decades before
    the refutation landed. Surfacing the split makes that asymmetry visible
    instead of letting a reader infer standing from citation volume.
    """
    evidence = hypothesis.get("evidence") or []
    if not isinstance(evidence, list):
        return []
    counts: dict[str, int] = defaultdict(int)
    for item in evidence:
        if not isinstance(item, dict):
            continue
        supports = str(item.get("supports") or "").strip().upper()
        if supports:
            counts[supports] += 1
    ordered = [key for key in _HYPOTHESIS_EVIDENCE_ORDER if key in counts]
    ordered += sorted(key for key in counts if key not in _HYPOTHESIS_EVIDENCE_ORDER)
    return [{"supports": key, "count": counts[key]} for key in ordered]


def _annotate_hypothesis_group_links(disorder: dict) -> None:
    """Attach anchors and visible cross-links for mechanistic hypothesis groups."""
    hypotheses = disorder.get("mechanistic_hypotheses") or []
    pathophysiology_items = disorder.get("pathophysiology") or []
    if not isinstance(hypotheses, list):
        hypotheses = []
    if not isinstance(pathophysiology_items, list):
        pathophysiology_items = []

    hypotheses_by_id: dict[str, dict] = {}
    for hypothesis in hypotheses:
        if not isinstance(hypothesis, dict):
            continue
        hypothesis_id = str(hypothesis.get("hypothesis_group_id") or "").strip()
        if not hypothesis_id:
            continue
        hypothesis["_anchor_id"] = _make_anchor_id("hypothesis", hypothesis_id)
        hypothesis["_pathograph_links"] = []
        hypothesis["_research_reports"] = []
        hypothesis["_evidence_tally"] = _hypothesis_evidence_tally(hypothesis)
        hypotheses_by_id.setdefault(hypothesis_id, hypothesis)

    pathophysiology_by_name: dict[str, dict] = {}
    for item in pathophysiology_items:
        if not isinstance(item, dict):
            continue
        name = item.get("name")
        if not name:
            continue
        item.setdefault("_anchor_id", _make_anchor_id("pathophysiology", str(name)))
        item["_hypothesis_links"] = []
        pathophysiology_by_name[str(name)] = item

    seen_hypothesis_edges: dict[str, set[tuple[str, str]]] = defaultdict(set)

    def link_payload(hypothesis_id: str) -> dict:
        hypothesis = hypotheses_by_id.get(hypothesis_id)
        return {
            "hypothesis_id": hypothesis_id,
            "hypothesis_label": (
                hypothesis.get("hypothesis_label")
                if hypothesis
                else hypothesis_id.replace("_", " ")
            ),
            "status": hypothesis.get("status") if hypothesis else None,
            "anchor_id": hypothesis.get("_anchor_id") if hypothesis else None,
        }

    for item in pathophysiology_items:
        if not isinstance(item, dict):
            continue
        source = item.get("name")
        if not source:
            continue
        item_links: dict[str, dict] = {}

        downstream = item.get("downstream") or []
        if not isinstance(downstream, list):
            continue
        for edge in downstream:
            if not isinstance(edge, dict):
                continue
            target = edge.get("target")
            hypothesis_ids = _coerce_string_list(edge.get("hypothesis_groups"))
            if not target or not hypothesis_ids:
                continue

            edge_links = []
            for hypothesis_id in hypothesis_ids:
                payload = link_payload(hypothesis_id)
                edge_links.append(payload)
                item_links.setdefault(hypothesis_id, payload)

                hypothesis = hypotheses_by_id.get(hypothesis_id)
                if hypothesis is None:
                    continue
                edge_key = (str(source), str(target))
                if edge_key in seen_hypothesis_edges[hypothesis_id]:
                    continue
                seen_hypothesis_edges[hypothesis_id].add(edge_key)
                target_item = pathophysiology_by_name.get(str(target))
                hypothesis["_pathograph_links"].append(
                    {
                        "source": source,
                        "target": target,
                        "source_anchor": item.get("_anchor_id"),
                        "target_anchor": (
                            target_item.get("_anchor_id") if target_item else None
                        ),
                        "description": edge.get("description"),
                        "causal_link_type": edge.get("causal_link_type"),
                        "intermediate_mechanisms": _coerce_string_list(
                            edge.get("intermediate_mechanisms")
                        ),
                    }
                )

            edge["_hypothesis_links"] = edge_links

        item["_hypothesis_links"] = sorted(
            item_links.values(),
            key=lambda link: (
                str(link.get("hypothesis_label") or "").casefold(),
                str(link.get("hypothesis_id") or "").casefold(),
            ),
        )


def _annotate_hypothesis_research_links(
    disorder: dict, hypothesis_research_links: list[dict]
) -> None:
    """Attach collected report links to their disease-level hypothesis entries."""
    hypotheses = disorder.get("mechanistic_hypotheses") or []
    if not isinstance(hypotheses, list):
        return

    reports_by_hypothesis_id = {
        str(section.get("hypothesis_id")): section.get("reports") or []
        for section in hypothesis_research_links
        if isinstance(section, dict) and section.get("hypothesis_id")
    }
    for hypothesis in hypotheses:
        if not isinstance(hypothesis, dict):
            continue
        hypothesis_id = str(hypothesis.get("hypothesis_group_id") or "").strip()
        hypothesis["_research_reports"] = reports_by_hypothesis_id.get(
            hypothesis_id, []
        )


def _resolve_fda_surrogate_endpoints_path(yaml_path: Path) -> Path:
    """Resolve the FDA surrogate endpoint source table relative to a disease file."""
    nearby_kb_path = yaml_path.parent.parent / _FDA_SURROGATE_ENDPOINTS_RELATIVE_PATH
    if nearby_kb_path.exists():
        return nearby_kb_path
    return Path("kb") / _FDA_SURROGATE_ENDPOINTS_RELATIVE_PATH


@lru_cache(maxsize=8)
def _load_fda_surrogate_endpoint_index(source_path: str) -> dict[str, dict]:
    """Load source-level FDA surrogate endpoint rows by stable row_id."""
    path = Path(source_path)
    if not path.exists():
        return {}
    data = _fast_yaml_load(path.read_text()) or {}
    rows = data.get("surrogate_endpoints") or []
    return {
        str(row["row_id"]): row
        for row in rows
        if isinstance(row, dict) and row.get("row_id")
    }


def _summarize_regulatory_endpoint(row: dict) -> dict:
    """Return the row fields needed for compact disease-page display."""
    fields = (
        "row_id",
        "source_table",
        "disease_or_use",
        "patient_population",
        "surrogate_endpoint",
        "approval_type",
        "drug_mechanism_of_action",
        "age_range",
        "endpoint_validation_level",
        "clinical_benefit_linkage",
        "context_of_use",
        "source_url",
    )
    return {field: row[field] for field in fields if row.get(field) is not None}


def _annotate_regulatory_endpoint_refs(disorder: dict, yaml_path: Path) -> None:
    """Resolve biomarker readout FDA row refs for rendering without duplicating curation."""
    source_path = _resolve_fda_surrogate_endpoints_path(yaml_path)
    endpoint_index = _load_fda_surrogate_endpoint_index(str(source_path.resolve()))
    if not endpoint_index:
        return

    for biomarker in disorder.get("biochemical") or []:
        if not isinstance(biomarker, dict):
            continue
        for readout in biomarker.get("readouts") or []:
            if not isinstance(readout, dict):
                continue
            refs = readout.get("regulatory_endpoint_refs") or []
            if isinstance(refs, str):
                refs = [refs]
                readout["regulatory_endpoint_refs"] = refs
            if not isinstance(refs, list):
                continue

            resolved = []
            missing = []
            for ref in refs:
                row = endpoint_index.get(str(ref))
                if row is None:
                    missing.append(str(ref))
                else:
                    resolved.append(_summarize_regulatory_endpoint(row))
            if resolved:
                readout["_regulatory_endpoints"] = resolved
            if missing:
                readout["_missing_regulatory_endpoint_refs"] = missing


def load_disorder(yaml_path: Path) -> dict:
    """Load a disorder YAML file as a fresh, private copy.

    ``render_disorder`` decorates the document in place (page hrefs, anchor ids,
    resolved regulatory endpoints), so it needs its own parse. The read-only
    corpus walks that only build indexes use :func:`load_disorder_shared`.
    """
    with open(yaml_path) as f:
        return _fast_yaml_load(f)


def load_disorder_shared(yaml_path: Path) -> dict:
    """Load a disorder through the process-wide parsed-document cache.

    For index-building walks over kb/disorders/ that never modify what they
    load. See :mod:`dismech.kb_cache` for the read-only contract; rendering a
    single page used to re-parse the whole corpus for these (#11003).
    """
    return kb_cache.load_document(yaml_path)


def load_comorbidity(yaml_path: Path) -> dict:
    """Load a comorbidity YAML file."""
    with open(yaml_path) as f:
        return _fast_yaml_load(f)


# Module-category pill hues are generated, not hand-picked: each category takes
# the next step of the golden angle around the colour wheel, so the palette
# spreads itself and nobody has to choose or maintain a hex value. Stepping by
# an irrational fraction of a turn means appending a category to the end of
# ModuleCategoryEnum leaves every existing hue untouched — only reordering or
# removing a value reshuffles. A plain hash of the key would also be
# maintenance-free but does not spread: it put Oncology and Infectious disease
# three degrees apart, which is one colour with two names.
_CATEGORY_HUE_STEP = 137.508
_CATEGORY_HUE_OFFSET = 15.0
_UNKNOWN_CATEGORY_PALETTE = {
    "hue": "",
    "background": "var(--gray-100, #f1f5f9)",
    "border": "var(--gray-300, #cbd5e1)",
    "text": "var(--gray-600, #475569)",
}


def _category_palette(index: int) -> dict[str, str]:
    """Build the pill colours for the category at ``index`` in the enum.

    Saturation and lightness are held fixed across every category, which is what
    keeps nine independently generated hues reading as one family rather than as
    nine unrelated stickers. The fixed pair also settles legibility for any
    category added later: the worst contrast ratio between this text and this
    background over all 360 hues is 5.4:1, clearing WCAG AA by construction
    rather than by luck (the yellow-green band near hue 60 is the weak spot).
    """
    hue = round((_CATEGORY_HUE_OFFSET + index * _CATEGORY_HUE_STEP) % 360)
    return {
        "hue": str(hue),
        "background": f"hsl({hue}, 68%, 96%)",
        "border": f"hsl({hue}, 52%, 78%)",
        "text": f"hsl({hue}, 62%, 26%)",
    }


@lru_cache(maxsize=1)
def _module_category_display() -> dict[str, dict]:
    """Map each ModuleCategoryEnum key to its display label, blurb, and colours.

    Labels and descriptions come from the enum's own ``title``/``description``
    in ``schema/dismech.yaml``, so the vocabulary has exactly one home and a
    category cannot be renamed on a page without being renamed in the schema.
    """
    permissible_values = (_load_schema().get("enums") or {}).get(
        "ModuleCategoryEnum", {}
    ).get("permissible_values") or {}
    display: dict[str, dict] = {}
    for index, (key, meta) in enumerate(permissible_values.items()):
        meta = meta if isinstance(meta, dict) else {}
        key_text = str(key)
        display[key_text] = {
            "key": key_text,
            "label": str(meta.get("title") or key_text.replace("_", " ").title()),
            "description": _collapse_whitespace(meta.get("description")),
            **_category_palette(index),
        }
    return display


def _collapse_whitespace(value: object) -> str:
    """Flatten a folded YAML block to a single line for use in a tooltip."""
    if not value:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def _resolve_module_categories(module: dict) -> list[dict]:
    """Resolve a module's ``module_categories`` values to display records.

    An unrecognized value is still rendered — dropping it would hide a curation
    error behind a page that looks fine — but it gets a neutral label derived
    from the key and no blurb, so it is visibly not part of the vocabulary.
    """
    display = _module_category_display()
    resolved: list[dict] = []
    seen: set[str] = set()
    for raw in module.get("module_categories") or []:
        key = str(raw).strip()
        if not key or key in seen:
            continue
        seen.add(key)
        resolved.append(
            display.get(key)
            or {
                "key": key,
                "label": key.replace("_", " ").title(),
                "description": "",
                **_UNKNOWN_CATEGORY_PALETTE,
            }
        )
    # Pills follow the enum's declaration order rather than the order a curator
    # typed them, so a category always appears in the same slot across modules
    # and in the same order as the index legend. Values outside the vocabulary
    # sort last.
    order = {key: index for index, key in enumerate(display)}
    resolved.sort(key=lambda record: order.get(record["key"], len(order)))
    return resolved


def _parse_module_reference(value: str | None) -> tuple[str, str] | None:
    """Split a conforms_to reference into (module_id, module_node_name)."""
    if not isinstance(value, str) or "#" not in value:
        return None
    module_id, module_node_name = value.split("#", 1)
    module_id = module_id.strip()
    module_node_name = module_node_name.strip()
    if not module_id or not module_node_name:
        return None
    return module_id, module_node_name


def _descriptor_display_label(descriptor: dict) -> str:
    """Build a display label for ontology-backed descriptors."""
    if not isinstance(descriptor, dict):
        return ""
    term = descriptor.get("term")
    if not isinstance(term, dict):
        term = {}
    return str(
        descriptor.get("preferred_term")
        or term.get("label")
        or term.get("id")
        or descriptor.get("name")
        or ""
    ).strip()


def _collect_unique_descriptors(
    pathophysiology_items: list[dict],
    slot_name: str,
) -> list[dict]:
    """Collect unique descriptors across a module's pathophysiology nodes."""
    unique_descriptors: list[dict] = []
    seen: set[tuple[str, str]] = set()

    for node in pathophysiology_items:
        if not isinstance(node, dict):
            continue
        for descriptor in node.get(slot_name) or []:
            if not isinstance(descriptor, dict):
                continue
            term = descriptor.get("term")
            if not isinstance(term, dict):
                term = {}

            label = _descriptor_display_label(descriptor)
            term_id = str(term.get("id") or "").strip()
            modifier = str(descriptor.get("modifier") or "").strip()
            laterality = str(descriptor.get("laterality") or "").strip()
            spatial_extent = str(descriptor.get("spatial_extent") or "").strip()
            temporality = str(descriptor.get("temporality") or "").strip()
            clinical_course = str(descriptor.get("clinical_course") or "").strip()
            severity = str(descriptor.get("severity") or "").strip()
            onset = descriptor.get("onset")
            onset_key = ""
            if isinstance(onset, dict):
                onset_key = json.dumps(onset, sort_keys=True)

            key = (
                term_id or label,
                modifier,
                laterality,
                spatial_extent,
                temporality,
                clinical_course,
                severity,
                onset_key,
            )
            if not key[0] or key in seen:
                continue

            seen.add(key)
            unique_descriptors.append(
                {
                    "label": label or term_id,
                    "id": term_id or None,
                    "modifier": modifier or None,
                    "laterality": laterality or None,
                    "spatial_extent": spatial_extent or None,
                    "temporality": temporality or None,
                    "clinical_course": clinical_course or None,
                    "severity": severity or None,
                    "onset": onset if isinstance(onset, dict) else None,
                }
            )

    return unique_descriptors


def _collect_module_usage(
    disorders_dir: Path = Path("kb/disorders"),
) -> dict[str, list[dict]]:
    """Index which disorder entries reference each shared module."""
    usage_by_module: dict[str, list[dict]] = defaultdict(list)

    for yaml_path in sorted(disorders_dir.glob("*.yaml")):
        if yaml_path.name.endswith(".history.yaml"):
            continue

        try:
            disorder = load_disorder_shared(yaml_path) or {}
        except Exception:
            continue

        pathophysiology_items = disorder.get("pathophysiology") or []
        if not isinstance(pathophysiology_items, list):
            continue

        disorder_name = str(disorder.get("name") or yaml_path.stem)
        disorder_slug = slugify(disorder_name)
        matches_by_module: dict[str, list[dict]] = defaultdict(list)
        seen_matches: dict[str, set[tuple[str, str]]] = defaultdict(set)

        for patho in pathophysiology_items:
            if not isinstance(patho, dict):
                continue

            for reference in iter_conforms_to(patho):
                parsed_reference = _parse_module_reference(reference)
                if parsed_reference is None:
                    continue

                module_id, module_node_name = parsed_reference
                disorder_node_name = str(patho.get("name") or module_node_name)
                match_key = (module_node_name, disorder_node_name)
                if match_key in seen_matches[module_id]:
                    continue

                seen_matches[module_id].add(match_key)
                matches_by_module[module_id].append(
                    {
                        "module_node_name": module_node_name,
                        "disorder_node_name": disorder_node_name,
                    }
                )

        for module_id, matches in matches_by_module.items():
            usage_by_module[module_id].append(
                {
                    "name": disorder_name,
                    "slug": disorder_slug,
                    "href": f"../disorders/{disorder_slug}.html",
                    "matches": matches,
                }
            )

    return {
        module_id: sorted(
            usages,
            key=lambda usage: (
                str(usage.get("name") or "").casefold(),
                str(usage.get("slug") or "").casefold(),
            ),
        )
        for module_id, usages in usage_by_module.items()
    }


def _annotate_module_usage(module: dict, disorder_usage: list[dict]) -> None:
    """Attach per-node disorder cross-references to a module payload."""
    pathophysiology_items = module.get("pathophysiology") or []
    if not isinstance(pathophysiology_items, list):
        return

    nodes_by_name: dict[str, dict] = {}
    for node in pathophysiology_items:
        if not isinstance(node, dict):
            continue
        node_name = str(node.get("name") or "").strip()
        if not node_name:
            continue
        node["_anchor_id"] = _make_anchor_id("module-pathophysiology", node_name)
        node["_disorder_links"] = []
        nodes_by_name[node_name] = node

    for usage in disorder_usage:
        for match in usage.get("matches") or []:
            if not isinstance(match, dict):
                continue
            node = nodes_by_name.get(str(match.get("module_node_name") or "").strip())
            if node is None:
                continue
            node["_disorder_links"].append(
                {
                    "name": usage.get("name"),
                    "href": usage.get("href"),
                    "disorder_node_name": match.get("disorder_node_name"),
                }
            )

    for node in nodes_by_name.values():
        node["_disorder_links"] = sorted(
            node["_disorder_links"],
            key=lambda item: (
                str(item.get("name") or "").casefold(),
                str(item.get("disorder_node_name") or "").casefold(),
            ),
        )


def _load_module_context(
    yaml_path: Path,
    *,
    disorders_dir: Path = Path("kb/disorders"),
    usage_index: dict[str, list[dict]] | None = None,
) -> tuple[dict, list[dict]]:
    """Load a module and decorate it with derived summary data."""
    module = load_disorder(yaml_path) or {}
    pathophysiology_items = module.get("pathophysiology") or []
    if not isinstance(pathophysiology_items, list):
        pathophysiology_items = []

    module_id = yaml_path.stem
    disorder_usage = (usage_index or _collect_module_usage(disorders_dir)).get(
        module_id, []
    )

    _annotate_module_usage(module, disorder_usage)

    # Modules validate against the same Disease class, so they carry the same
    # model sections. Resolve them exactly as a disorder page does -- anchors in
    # the scheme the models browser deep-links to, pathograph links, variable
    # thresholds and any committed run -- so the module card is not a thinner
    # copy of the disorder one (#13123).
    _annotate_model_links(module, node_anchor_prefix="module-pathophysiology")

    module["_module_id"] = module_id
    module["_categories"] = _resolve_module_categories(module)
    module["_pathophysiology_count"] = len(
        [node for node in pathophysiology_items if isinstance(node, dict)]
    )
    module["_cell_types"] = _collect_unique_descriptors(
        pathophysiology_items,
        "cell_types",
    )
    module["_biological_processes"] = _collect_unique_descriptors(
        pathophysiology_items,
        "biological_processes",
    )
    module["_used_by_disorders"] = disorder_usage

    return module, disorder_usage


def _build_module_summary(module: dict) -> dict:
    """Build a compact row payload for the module index page."""
    module_id = str(module.get("_module_id") or "")
    used_by_disorders = module.get("_used_by_disorders") or []
    return {
        "id": module_id,
        "name": module.get("name") or module_id,
        "description": module.get("description"),
        "href": f"{module_id}.html",
        "categories": module.get("_categories") or [],
        "pathophysiology_count": module.get("_pathophysiology_count") or 0,
        "cell_type_count": len(module.get("_cell_types") or []),
        "biological_process_count": len(module.get("_biological_processes") or []),
        "disorder_count": len(used_by_disorders),
        "used_by_disorders": used_by_disorders,
        "collections": module.get("_module_collections") or [],
    }


def _build_module_collection_context(
    collections_dir: Path,
    module_summaries_by_id: dict[str, dict],
) -> tuple[list[dict], dict[str, list[dict]]]:
    """Resolve collection members and build module-to-collection backlinks."""
    collections: list[dict] = []
    reverse: dict[str, list[dict]] = defaultdict(list)

    for yaml_path, data in load_module_collections(collections_dir):
        name = str(data.get("name") or yaml_path.stem)
        page_name = f"{slugify(name)}.html"
        members: list[dict] = []
        for member in data.get("module_members") or []:
            if not isinstance(member, dict):
                continue
            module_id = str(member.get("module") or "").strip()
            module_summary = module_summaries_by_id.get(module_id, {})
            resolved = {
                "id": module_id,
                "name": module_summary.get("name") or module_id,
                "href": f"../modules/{module_id}.html",
                "description": member.get("description"),
                "framework_terms": member.get("framework_terms") or [],
                "pathophysiology_count": module_summary.get("pathophysiology_count", 0),
                "disorder_count": module_summary.get("disorder_count", 0),
            }
            members.append(resolved)
            reverse[module_id].append(
                {
                    "name": name,
                    "display_name": data.get("display_name"),
                    "collection_type": data.get("collection_type"),
                    "href": f"../module-collections/{page_name}",
                    "framework_terms": resolved["framework_terms"],
                }
            )

        collections.append(
            {
                "name": name,
                "display_name": data.get("display_name"),
                "description": data.get("description"),
                "collection_type": data.get("collection_type"),
                "creation_date": data.get("creation_date"),
                "evidence": data.get("evidence") or [],
                "notes": data.get("notes"),
                "members": members,
                "module_count": len(members),
                "framework_term_count": sum(
                    len(member["framework_terms"]) for member in members
                ),
                "child_collection_names": data.get("child_collections") or [],
                "href": f"../module-collections/{page_name}",
                "page_name": page_name,
                "source_file": (
                    "https://github.com/monarch-initiative/dismech/blob/main/"
                    f"kb/module_collections/{yaml_path.name}"
                ),
            }
        )

    for memberships in reverse.values():
        memberships.sort(
            key=lambda item: str(
                item.get("display_name") or item.get("name") or ""
            ).casefold()
        )
    collections.sort(
        key=lambda item: str(
            item.get("display_name") or item.get("name") or ""
        ).casefold()
    )
    return collections, dict(reverse)


def _build_comorbidity_summary(
    yaml_path: Path,
    disorder_pages_by_name: dict[str, str],
) -> dict:
    """Build a compact card payload for the comorbidity index page."""
    data = load_comorbidity(yaml_path) or {}
    disease_a = data.get("disease_a") or {}
    disease_b = data.get("disease_b") or {}
    disease_a_slug = disease_a.get("slug")
    disease_b_slug = disease_b.get("slug")

    return {
        "name": data.get("name") or yaml_path.stem,
        "href": f"{yaml_path.stem}.html",
        "disease_a": {
            "label": _format_condition_label(disease_a),
            "href": _resolve_local_disorder_slug_href(
                disease_a_slug,
                disorder_pages_by_name,
                local_prefix="../disorders/",
            ),
        },
        "disease_b": {
            "label": _format_condition_label(disease_b),
            "href": _resolve_local_disorder_slug_href(
                disease_b_slug,
                disorder_pages_by_name,
                local_prefix="../disorders/",
            ),
        },
        "directionality": data.get("directionality") or "UNKNOWN",
        "curation_status": data.get("curation_status") or "UNKNOWN",
    }


def render_comorbidity_index(
    comorbidities: list[dict],
    output_path: Path = Path("pages/comorbidities/index.html"),
) -> Path:
    """Render the comorbidity landing page."""
    template_dir = Path(__file__).parent / "templates"
    env = _get_shared_env(str(template_dir))
    template = env.get_template("comorbidity_index.html.j2")

    return render_page_to_file(
        template,
        output_path,
        comorbidities=sorted(
            comorbidities,
            key=lambda comorbidity: (
                str(comorbidity.get("disease_a", {}).get("label") or "").casefold(),
                str(comorbidity.get("disease_b", {}).get("label") or "").casefold(),
            ),
        ),
    )


def _format_condition_label(condition: dict) -> str:
    slug = condition.get("slug")
    if slug:
        return slug.replace("_", " ")
    composition = condition.get("composition")
    components = condition.get("components", []) or []
    component_slugs = [c.get("slug") for c in components if c.get("slug")]
    if composition and component_slugs:
        readable = ", ".join(s.replace("_", " ") for s in component_slugs)
        return f"{composition.title()} of {readable}"
    if component_slugs:
        return ", ".join(s.replace("_", " ") for s in component_slugs)
    return "Unknown"


def _extract_condition_slugs(condition: dict) -> list[str]:
    slugs: list[str] = []
    slug = condition.get("slug")
    if slug:
        slugs.append(slug)
    components = condition.get("components", []) or []
    for component in components:
        comp_slug = component.get("slug")
        if comp_slug:
            slugs.append(comp_slug)
    return slugs


@lru_cache(maxsize=4)
def _load_all_comorbidities(comorbidity_dir_str: str) -> tuple[tuple[Path, dict], ...]:
    """Parse every comorbidity YAML once per build.

    ``_collect_comorbidity_links`` is called once per disorder page (~1,500
    times), and previously re-globbed and re-parsed all comorbidity files on
    every call. Caching the parsed set collapses that to a single parse pass.
    """
    comorbidity_dir = Path(comorbidity_dir_str)
    if not comorbidity_dir.exists():
        return ()
    parsed: list[tuple[Path, dict]] = []
    for yaml_path in sorted(comorbidity_dir.glob("*.yaml")):
        try:
            parsed.append((yaml_path, load_comorbidity(yaml_path)))
        except Exception:
            continue
    return tuple(parsed)


def _collect_comorbidity_links(
    disorder_slug: str,
    comorbidity_dir: Path = Path("kb/comorbidities"),
    comorbidity_pages_dir: Path = Path("pages/comorbidities"),
) -> list[dict]:
    if not comorbidity_dir.exists():
        return []
    links: list[dict] = []
    for yaml_path, data in _load_all_comorbidities(str(comorbidity_dir)):
        disease_a = data.get("disease_a", {}) or {}
        disease_b = data.get("disease_b", {}) or {}
        a_slugs = _extract_condition_slugs(disease_a)
        b_slugs = _extract_condition_slugs(disease_b)
        if disorder_slug not in a_slugs and disorder_slug not in b_slugs:
            continue
        page_path = comorbidity_pages_dir / f"{yaml_path.stem}.html"
        if not page_path.exists():
            continue
        role_label = None
        if disorder_slug in a_slugs:
            role_label = "Disease A"
            if disease_a.get("slug") != disorder_slug:
                role_label = "Component of Disease A"
        elif disorder_slug in b_slugs:
            role_label = "Disease B"
            if disease_b.get("slug") != disorder_slug:
                role_label = "Component of Disease B"
        title = f"{_format_condition_label(disease_a)} <-> {_format_condition_label(disease_b)}"
        links.append(
            {
                "href": f"../comorbidities/{yaml_path.stem}.html",
                "title": title,
                "role_label": role_label,
                "directionality": data.get("directionality"),
                "curation_status": data.get("curation_status"),
            }
        )
    return links


def _resolve_nearby_dir(start: Path, dirname: str) -> Path:
    """Find the nearest sibling directory named dirname by walking upward."""
    for parent in (start, *start.parents):
        candidate = parent / dirname
        if candidate.exists():
            return candidate
    return Path(dirname)


def _split_front_matter(text: str) -> tuple[dict, str]:
    """Split YAML front matter from markdown content when present."""
    normalized = text.replace("\r\n", "\n")
    lines = normalized.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, normalized
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            metadata = _fast_yaml_load("\n".join(lines[1:index])) or {}
            if not isinstance(metadata, dict):
                metadata = {}
            return metadata, "\n".join(lines[index + 1 :])
    return {}, normalized


def _normalize_embedded_markdown(text: str) -> str:
    """Remove wrapper indentation commonly found in embedded agent transcripts."""
    normalized = text.strip("\n")
    indented_lines = [
        line
        for line in normalized.splitlines()
        if line.strip() and line.startswith("        ")
    ]
    if len(indented_lines) >= 3:
        normalized = re.sub(r"(?m)^ {8}", "", normalized)
    return normalized.strip()


def _extract_literature_body(text: str) -> tuple[dict, str]:
    """Extract the summary portion from a deep-research markdown artifact."""
    metadata, body = _split_front_matter(text)
    output_chunks = re.split(r"(?m)^## Output\s*$", body)
    if len(output_chunks) > 1:
        body = output_chunks[-1]
    body = _normalize_embedded_markdown(body)
    starts = [
        match.start()
        for pattern in _LITERATURE_START_PATTERNS
        for match in [pattern.search(body)]
        if match
    ]
    if starts:
        body = body[min(starts) :]
    return metadata, _normalize_embedded_markdown(body)


def _extract_display_title(text: str, fallback: str) -> str:
    """Extract a short display title from markdown content."""
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("## "):
            return stripped[3:].strip()
        if stripped.startswith("### "):
            return stripped[4:].strip()
        if (
            stripped
            and len(stripped) <= 120
            and not stripped.startswith(("-", "|", "```"))
        ):
            return stripped
    return fallback


# ---------------------------------------------------------------------------
# Deep-research provider registry — single source of truth (dismech#4765)
# ---------------------------------------------------------------------------
# One ordered entry per known deep-research provider. Every consumer derives
# from this list, so adding or renaming a provider means editing exactly one
# place:
#   * ``_humanize_provider``       — per-report label on disorder pages
#   * ``_display_name_from_provider`` — canonical browse category for the index
#   * ``provider_options``         — filter-chip key/name pairs (index page)
#   * ``research_index.html.j2``   — pill colors + legend entries
#
# Per-entry fields:
#   key          normalized category key (CSS class suffix + filter key)
#   name         canonical category display name
#   match_keys   dash-normalized report-filename slugs that collapse into this
#                category (drives ``_display_name_from_provider`` grouping)
#   humanize     per-slug overrides for ``_humanize_provider`` keyed by the raw
#                lower-cased slug; slugs not listed fall back to title-casing,
#                so only labels that title-casing cannot reproduce (e.g.
#                "OpenAI") or legacy slugs that keep their own name (e.g.
#                "falcon" -> "Falcon") need an entry here
#   url          legend link target, or None for catch-all/non-product entries
#   prefix       legend/pill prefix (e.g. the fallback warning glyph)
#   description  legend descriptive text
#   pill         pill colors {"border", "background", "color"}
class _ProviderPill(TypedDict):
    """Pill colors for a provider category."""

    border: str
    background: str
    color: str


class _ProviderEntry(TypedDict):
    """One deep-research provider category in the registry."""

    key: str
    name: str
    match_keys: tuple[str, ...]
    humanize: dict[str, str]
    url: str | None
    prefix: str
    description: str
    pill: _ProviderPill


DEEP_RESEARCH_PROVIDERS: list[_ProviderEntry] = [
    {
        "key": "edison",
        "name": "Edison",
        "match_keys": ("edison", "falcon"),
        "humanize": {"falcon": "Falcon"},
        "url": "https://platform.edisonscientific.com/",
        "prefix": "",
        "description": (
            "Formerly Falcon in report filenames; deep research generated via "
            "Edison Scientific."
        ),
        "pill": {"border": "#c7d2fe", "background": "#eef2ff", "color": "#4338ca"},
    },
    {
        "key": "asta",
        "name": "Asta",
        "match_keys": ("asta",),
        "humanize": {"asta": "Asta"},
        "url": "https://asta.allen.ai/",
        "prefix": "",
        "description": "Literature citations and snippets provided by Ai2 Asta.",
        "pill": {"border": "#d9f99d", "background": "#f7fee7", "color": "#3f6212"},
    },
    {
        "key": "openai",
        "name": "OpenAI",
        "match_keys": ("openai", "codex"),
        "humanize": {"openai": "OpenAI"},
        "url": "https://openai.com/",
        "prefix": "",
        "description": "Deep research generated using OpenAI models.",
        "pill": {"border": "#bfdbfe", "background": "#eff6ff", "color": "#1d4ed8"},
    },
    {
        "key": "cyberian",
        "name": "Cyberian",
        "match_keys": ("cyberian", "cyberian-codex"),
        "humanize": {"cyberian-codex": "Cyberian Codex"},
        "url": "https://github.com/monarch-initiative/deep-research-client",
        "prefix": "",
        "description": "Includes both Cyberian and Cyberian Codex reports.",
        "pill": {"border": "#fed7aa", "background": "#fff7ed", "color": "#9a3412"},
    },
    {
        "key": "perplexity",
        "name": "Perplexity",
        "match_keys": ("perplexity",),
        "humanize": {"perplexity": "Perplexity"},
        "url": "https://www.perplexity.ai/",
        "prefix": "",
        "description": (
            "Deep research generated using Perplexity search/reasoning workflows."
        ),
        "pill": {"border": "#ddd6fe", "background": "#f5f3ff", "color": "#6d28d9"},
    },
    {
        "key": "claude-code",
        "name": "Claude Code",
        "match_keys": ("claude-code", "claudecode"),
        "humanize": {"claude_code": "Claude Code"},
        "url": "https://claude.com/claude-code",
        "prefix": "",
        "description": (
            "Web-grounded agentic deep research run via the local Claude Code CLI "
            "(WebSearch/WebFetch only); no separate API key required."
        ),
        "pill": {"border": "#f3c2b3", "background": "#fdf2ee", "color": "#b8451f"},
    },
    {
        "key": "antigravity",
        "name": "Antigravity",
        "match_keys": ("antigravity",),
        "humanize": {},
        "url": "https://antigravity.google/",
        "prefix": "",
        "description": (
            "Web-grounded agentic deep research run via the local Google "
            "Antigravity CLI (agy); no separate API key required."
        ),
        "pill": {"border": "#99f6e4", "background": "#f0fdfa", "color": "#0f766e"},
    },
    {
        "key": "unsloth-studio",
        "name": "Unsloth Studio",
        "match_keys": ("unsloth",),
        "humanize": {},
        "url": "https://unsloth.ai/",
        "prefix": "",
        "description": (
            "Deep research run on a local, open model through the Deep Research "
            "feature of Unsloth Studio; the report frontmatter names the model."
        ),
        "pill": {"border": "#fde68a", "background": "#fffbeb", "color": "#92400e"},
    },
    {
        "key": "toxindex",
        "name": "ToxIndex",
        "match_keys": ("toxindex",),
        "humanize": {},
        "url": "https://toxindex.com/",
        "prefix": "",
        "description": (
            "Ranked documents and matched passages from the ToxIndex toxicology "
            "literature and regulatory document index; a search result, not a "
            "written report."
        ),
        "pill": {"border": "#fbcfe8", "background": "#fdf2f8", "color": "#9d174d"},
    },
    {
        "key": "elicit",
        "name": "Elicit",
        "match_keys": ("elicit",),
        "humanize": {"elicit": "Elicit"},
        "url": "https://elicit.com/",
        "prefix": "",
        "description": (
            "Elicit research report: a literature-grounded summary with study "
            "tables, citing papers by DOI."
        ),
        "pill": {"border": "#a5f3fc", "background": "#ecfeff", "color": "#155e75"},
    },
    {
        "key": "fallback",
        "name": "Fallback",
        "match_keys": ("fallback",),
        "humanize": {},
        "url": None,
        "prefix": "⚠️ ",
        "description": (
            "Not a true deep research run; produced by fallback extraction logic."
        ),
        "pill": {"border": "#fca5a5", "background": "#fef2f2", "color": "#b91c1c"},
    },
    {
        "key": "openscientist",
        "name": "OpenScientist",
        "match_keys": ("openscientist", "openscientist-review"),
        "humanize": {"openscientist": "OpenScientist"},
        "url": "https://www.openscientist.io/",
        "prefix": "",
        "description": "Includes OpenScientist and OpenScientist Review reports.",
        "pill": {"border": "#c4b5fd", "background": "#f5f3ff", "color": "#5b21b6"},
    },
    {
        "key": "other",
        "name": "Other",
        "match_keys": (),
        "humanize": {},
        "url": None,
        "prefix": "",
        "description": "All providers outside the standard categories listed here.",
        "pill": {"border": "#d1d5db", "background": "#f3f4f6", "color": "#374151"},
    },
]

# Catch-all category key/name for slugs not matched by any registry entry.
_PROVIDER_FALLBACK_CATEGORY = "Other"

# Derived lookups (built once from the registry above).
_PROVIDER_HUMANIZE_OVERRIDES: dict[str, str] = {
    slug: label
    for entry in DEEP_RESEARCH_PROVIDERS
    for slug, label in entry["humanize"].items()
}
_PROVIDER_CATEGORY_BY_MATCH_KEY: dict[str, str] = {
    match_key: entry["name"]
    for entry in DEEP_RESEARCH_PROVIDERS
    for match_key in entry["match_keys"]
}
_PROVIDER_PREFIX_BY_KEY: dict[str, str] = {
    entry["key"]: entry["prefix"] for entry in DEEP_RESEARCH_PROVIDERS
}


def _normalize_provider_key(value: str | None) -> str:
    """Dash-normalize a provider token (lowercase, non-alphanumeric -> '-')."""
    return re.sub(r"[^a-z0-9]+", "-", (value or "").strip().casefold()).strip("-")


def _humanize_provider(value: str | None) -> str | None:
    """Convert a provider slug into a readable per-report label."""
    if not value:
        return None
    normalized = str(value).strip().lower()
    if normalized in _PROVIDER_HUMANIZE_OVERRIDES:
        return _PROVIDER_HUMANIZE_OVERRIDES[normalized]
    return " ".join(
        part.capitalize() for part in re.split(r"[-_]+", normalized) if part
    )


# Marker comments bounding the registry-generated providers table inside the
# hand-maintained docs page at ``details/index.html``. The text between these
# markers is fully regenerated from ``DEEP_RESEARCH_PROVIDERS``; everything else
# on the page stays hand-edited.
DETAILS_PROVIDER_BLOCK_BEGIN = (
    "<!-- BEGIN GENERATED: deep-research-providers "
    "(regenerate with `just gen-provider-docs`) -->"
)
DETAILS_PROVIDER_BLOCK_END = "<!-- END GENERATED: deep-research-providers -->"


def render_provider_docs_table(indent: str = " " * 12) -> str:
    """Render the deep-research provider registry as an HTML docs table.

    The table mirrors the provider categories (name, description, and product
    link) shown in the deep-research index legend, so the docs page stays in
    sync with the registry that drives the index. Generated for embedding in
    ``details/index.html`` between the provider block markers.
    """
    inner = indent + "    "
    row_indent = inner + "    "
    cell_indent = row_indent + "    "

    lines = [f"{indent}<table>"]
    lines.append(f"{inner}<thead>")
    lines.append(f"{row_indent}<tr>")
    lines.append(f"{cell_indent}<th>Provider</th>")
    lines.append(f"{cell_indent}<th>What it contributes</th>")
    lines.append(f"{cell_indent}<th>More information</th>")
    lines.append(f"{row_indent}</tr>")
    lines.append(f"{inner}</thead>")
    lines.append(f"{inner}<tbody>")

    for entry in DEEP_RESEARCH_PROVIDERS:
        name = html.escape(entry["name"])
        prefix = html.escape(entry["prefix"])
        description = html.escape(entry["description"])
        if entry["url"]:
            url = html.escape(entry["url"], quote=True)
            link_cell = (
                f'<a href="{url}" target="_blank" '
                f'rel="noopener noreferrer">{name} site</a>'
            )
        else:
            link_cell = "&mdash;"
        lines.append(f"{row_indent}<tr>")
        lines.append(f"{cell_indent}<td>{prefix}{name}</td>")
        lines.append(f"{cell_indent}<td>{description}</td>")
        lines.append(f"{cell_indent}<td>{link_cell}</td>")
        lines.append(f"{row_indent}</tr>")

    lines.append(f"{inner}</tbody>")
    lines.append(f"{indent}</table>")
    return "\n".join(lines)


def update_details_provider_docs(
    details_path: Path = Path("details/index.html"),
) -> Path:
    """Regenerate the provider table in ``details/index.html`` from the registry.

    Replaces the text between the provider block markers with a freshly
    rendered table. Raises if the markers are missing so a malformed docs page
    fails loudly rather than silently skipping the update.
    """
    text = details_path.read_text()

    begin_idx = text.find(DETAILS_PROVIDER_BLOCK_BEGIN)
    end_idx = text.find(DETAILS_PROVIDER_BLOCK_END)
    if begin_idx == -1 or end_idx == -1 or end_idx < begin_idx:
        raise SystemExit(
            f"Provider block markers not found in {details_path}; expected "
            f"{DETAILS_PROVIDER_BLOCK_BEGIN!r} ... {DETAILS_PROVIDER_BLOCK_END!r}"
        )

    # Preserve the indentation that precedes the begin marker for the table body.
    line_start = text.rfind("\n", 0, begin_idx) + 1
    indent = text[line_start:begin_idx]

    table = render_provider_docs_table(indent=indent)
    block = (
        f"{DETAILS_PROVIDER_BLOCK_BEGIN}\n{table}\n{indent}{DETAILS_PROVIDER_BLOCK_END}"
    )

    new_text = (
        text[:begin_idx] + block + text[end_idx + len(DETAILS_PROVIDER_BLOCK_END) :]
    )
    details_path.write_text(new_text)
    return details_path


def _rebase_relative_html_urls(html_doc: str, base_prefix: str) -> str:
    """Prefix relative src/href URLs so embedded report assets resolve from the page."""
    if not html_doc or base_prefix in {"", "."}:
        return html_doc

    def _replace(match: re.Match[str]) -> str:
        url = match.group("url")
        if re.match(r"^(?:[a-z][a-z0-9+.-]*:|/|#|\?)", url, re.IGNORECASE):
            return match.group(0)
        rebased = f"{base_prefix.rstrip('/')}/{url.lstrip('./')}"
        return (
            f"{match.group('attr')}={match.group('quote')}"
            f"{rebased}{match.group('quote')}"
        )

    return _RELATIVE_URL_ATTR_PATTERN.sub(_replace, html_doc)


def collect_reports(
    disorder_slug: str,
    reports_root: Path = Path("reports"),
    output_dir: Path | None = None,
) -> list[dict]:
    """Collect markdown report files for a disorder and convert to HTML.

    Args:
        disorder_slug: The slugified disorder name (matching a subdirectory under reports_root).
        reports_root: Root directory containing per-disorder report subdirectories.

    Returns:
        List of dicts with keys 'title', 'html', 'filename', sorted by filename.
    """
    report_dir = reports_root / disorder_slug
    if not report_dir.is_dir():
        return []
    md = markdown_lib.Markdown(extensions=["tables", "fenced_code"])
    results = []
    for md_path in sorted(report_dir.glob("*.md")):
        text = md_path.read_text()
        md.reset()
        html = md.convert(text)
        if output_dir is not None:
            base_prefix = os.path.relpath(
                md_path.parent.resolve(), output_dir.resolve()
            )
            html = _rebase_relative_html_urls(html, base_prefix)
        title = md_path.stem
        for line in text.splitlines():
            stripped = line.strip()
            if stripped.startswith("# ") and not stripped.startswith("##"):
                title = stripped[2:].strip()
                break
        results.append({"title": title, "html": html, "filename": md_path.name})
    return results


def collect_literature_summaries(
    disorder_slug: str,
    research_root: Path = Path("research"),
    output_dir: Path | None = None,
    *,
    include_html: bool = True,
) -> list[dict]:
    """Collect deep-research markdown summaries for a disorder.

    When ``include_html`` is ``True`` (the default for backwards compatibility),
    each report's markdown body is converted to HTML. Disorder pages pass
    ``include_html=False`` and lazy-load the body from the standalone page in
    ``pages/research/`` instead of duplicating it across HTML files.
    """
    if not research_root.is_dir():
        return []
    md = (
        markdown_lib.Markdown(extensions=["tables", "fenced_code"])
        if include_html
        else None
    )
    results = []
    for md_path in sorted(research_root.glob(f"{disorder_slug}-deep-research-*.md")):
        if md_path.name.endswith(".citations.md"):
            continue
        metadata, body = _extract_literature_body(md_path.read_text())
        if not body:
            continue
        html: str | None = None
        if include_html and md is not None:
            md.reset()
            html = md.convert(body)
            if output_dir is not None:
                base_prefix = os.path.relpath(
                    md_path.parent.resolve(), output_dir.resolve()
                )
                html = _rebase_relative_html_urls(html, base_prefix)
        title = _humanize_provider(metadata.get("provider")) or _extract_display_title(
            body, md_path.stem
        )
        subtitle = _extract_display_title(body, "")
        if subtitle.casefold() in {"", "disorder", title.casefold()}:
            subtitle = None
        results.append(
            {
                "title": title,
                "subtitle": subtitle,
                "html": html,
                "report_href": f"../research/{_research_report_output_name(md_path)}",
                "source_url": _github_blob_url(Path("research") / md_path.name),
                "filename": md_path.name,
                "provider": metadata.get("provider"),
                "model": metadata.get("model"),
                "citation_count": metadata.get("citation_count"),
                "end_time": metadata.get("end_time") or metadata.get("start_time"),
            }
        )
    return results


def collect_research_reviews(
    disorder: dict,
    slugs: list[str],
    research_root: Path,
    history_root: Path,
) -> list[dict]:
    """Expose existing research commentary without assigning a review verdict.

    Free-text notes have no structured report link, so include only notes that
    explicitly mention deep research or a report filename. Separate syntheses
    have a stable filename convention and already have their own HTML pages.
    """
    research_mention = re.compile(
        r"(?i:deep[-\s]+research)"
        # Keep DR uppercase (not Dr. Smith) and require research context:
        # a bare word boundary also matches HLA-DR and 'DQ rather than DR'.
        r"|(?<![\w-])DR[-\s]+(?:report|provider|tool|run|artifact|section|content"
        r"|prose|citation|provenance|suggested|proposed|sourced|surfaced"
        r"|summary|summaries|bibliography|query|queries)s?\b"
    )
    reviews = []
    for field, title in (
        ("review_notes", "Record review notes"),
        ("notes", "Record notes"),
    ):
        text = disorder.get(field)
        if text and research_mention.search(text):
            reviews.append({"title": title, "text": text})
    for slug in dict.fromkeys(slugs):
        for suffix in ("yaml", "md"):
            path = research_root / f"{slug}-research-synthesis.{suffix}"
            if path.is_file():
                reviews.append(
                    {
                        "title": "Cross-provider assessment",
                        "href": (
                            f"../research/{_synthesis_output_name(slug)}"
                            if suffix == "yaml"
                            else _github_blob_url(Path("research") / path.name)
                        ),
                    }
                )
                break  # Prefer the structured synthesis when both formats exist.
        for path in sorted((history_root / slug).glob("*.yaml"), reverse=True):
            data = safe_load_path(path) or {}
            for event in data.get("events") or []:
                details = event.get("details") or ""
                if research_mention.search(details):
                    reviews.append(
                        {
                            "title": event.get("summary") or "Curation history notes",
                            "text": details,
                            "date": (data.get("session") or {}).get("timestamp"),
                            "href": _github_blob_url(
                                Path("history") / history_root.name / slug / path.name
                            ),
                        }
                    )
    return reviews


def _github_blob_url(relative_path: Path) -> str:
    """Return the post-merge GitHub page for a repository-relative file."""
    return (
        "https://github.com/monarch-initiative/dismech/blob/main/"
        f"{relative_path.as_posix()}"
    )


def collect_hypothesis_research_links(
    disorder_slug: str,
    hypotheses: list[dict],
    hypotheses_root: Path = Path("kb/hypotheses"),
) -> list[dict]:
    """Collect hypothesis-level deep-research outputs as compact GitHub links."""
    disorder_dir = hypotheses_root / disorder_slug
    if not disorder_dir.is_dir():
        return []

    hypothesis_lookup = {
        str(hypothesis.get("hypothesis_group_id")): hypothesis
        for hypothesis in hypotheses
        if isinstance(hypothesis, dict) and hypothesis.get("hypothesis_group_id")
    }
    hypothesis_order = {
        str(hypothesis.get("hypothesis_group_id")): index
        for index, hypothesis in enumerate(hypotheses)
        if isinstance(hypothesis, dict) and hypothesis.get("hypothesis_group_id")
    }

    sections = []
    for hypothesis_dir in sorted(
        path for path in disorder_dir.iterdir() if path.is_dir()
    ):
        reports = []
        for md_path in sorted(hypothesis_dir.glob("*.md")):
            if md_path.name.endswith(".citations.md"):
                continue
            metadata, _ = _split_front_matter(md_path.read_text(encoding="utf-8"))
            provider = str(metadata.get("provider") or md_path.stem)
            rel_report = (
                Path("kb/hypotheses")
                / disorder_slug
                / hypothesis_dir.name
                / md_path.name
            )
            citations_path = Path(f"{md_path}.citations.md")
            rel_citations = (
                Path("kb/hypotheses")
                / disorder_slug
                / hypothesis_dir.name
                / citations_path.name
            )
            reports.append(
                {
                    "provider": provider,
                    "provider_label": _humanize_provider(provider) or provider,
                    "href": _github_blob_url(rel_report),
                    "filename": md_path.name,
                    "citations_href": _github_blob_url(rel_citations)
                    if citations_path.exists()
                    else None,
                    "citation_count": metadata.get("citation_count"),
                    "end_time": metadata.get("end_time") or metadata.get("start_time"),
                }
            )
        if not reports:
            continue

        hypothesis = hypothesis_lookup.get(hypothesis_dir.name, {})
        sections.append(
            {
                "hypothesis_id": hypothesis_dir.name,
                "hypothesis_label": hypothesis.get("hypothesis_label")
                or hypothesis_dir.name.replace("_", " "),
                "status": hypothesis.get("status"),
                "reports": reports,
                "_sort": hypothesis_order.get(
                    hypothesis_dir.name, len(hypothesis_order)
                ),
            }
        )

    return sorted(
        sections, key=lambda section: (section["_sort"], section["hypothesis_id"])
    )


def render_disorder(
    yaml_path: Path,
    output_path: Path | None = None,
    template_path: Path | None = None,
) -> Path:
    """
    Render a single disorder YAML file to HTML.

    Args:
        yaml_path: Path to the disorder YAML file
        output_path: Optional output path. Defaults to pages/disorders/{name}.html
        template_path: Optional custom template path

    Returns:
        Path to the generated HTML file
    """
    # Load the disorder data
    disorder = load_disorder(yaml_path)
    _augment_mapping_hierarchies(disorder)
    _annotate_regulatory_endpoint_refs(disorder, yaml_path)

    # Read raw YAML for display
    yaml_content = yaml_path.read_text()

    # Determine output path early so we can resolve local page links relative to it.
    if output_path is None:
        disorder_name = disorder.get("name") or yaml_path.stem
        output_path = Path("pages/disorders") / f"{slugify(disorder_name)}.html"
    else:
        output_path = Path(output_path)

    _annotate_internal_differential_links(
        disorder=disorder,
        current_page_filename=output_path.name,
        disorders_dir=yaml_path.parent,
    )
    _annotate_model_links(disorder)
    _annotate_card_anchors(disorder)
    _annotate_variant_anchors(disorder)
    _annotate_external_assertion_anchors(disorder)
    _annotate_ref_target_anchors(disorder)
    _annotate_hypothesis_group_links(disorder)
    semantic_ref_index = _build_semantic_ref_index(disorder)

    # Set up Jinja2 environment
    if template_path is None:
        template_dir = Path(__file__).parent / "templates"
        template_name = "disorder.html.j2"
    else:
        template_dir = template_path.parent
        template_name = template_path.name

    env = _get_shared_env(str(template_dir))

    # Register custom filters
    current_term_id = _extract_disorder_term_id(disorder)
    env.filters["curie_to_url"] = curie_to_url
    env.filters["semantic_ref_href"] = lambda ref: (
        semantic_ref_index.get(str(ref), "") if ref is not None else ""
    )
    env.filters["dismech_page_url"] = _build_dismech_page_url_filter(
        yaml_path.parent,
        excluded_term_ids={current_term_id} if current_term_id else None,
    )
    env.filters["has_local_disorder_page"] = _build_has_local_disorder_filter(
        yaml_path.parent,
    )
    env.filters["gene_page_url"] = _build_gene_page_url_filter(yaml_path.parent)

    # Load and render template
    template = env.get_template(template_name)

    # Build GitHub source URL and lazy-load YAML URLs
    source_file = f"https://github.com/monarch-initiative/dismech/blob/main/kb/disorders/{yaml_path.name}"
    yaml_url = f"../../kb/disorders/{yaml_path.name}"
    yaml_raw_url = f"https://raw.githubusercontent.com/monarch-initiative/dismech/main/kb/disorders/{yaml_path.name}"

    # Build causal graph and generate Mermaid code + pathograph JSON
    graph = build_causal_graph(disorder)
    mermaid_code = generate_mermaid(graph)
    pathograph_data = _add_pathograph_grouping_context(
        graph_to_json(graph, disorder),
        disorder,
        _pathograph_mean_edge_count(yaml_path.parent.resolve()),
    )
    pathograph_node_count = len(
        {node_name for edge in graph.edges for node_name in (edge.source, edge.target)}
    )
    comorbidity_links = _collect_comorbidity_links(yaml_path.stem)
    reports_root = _resolve_nearby_dir(yaml_path.parent, "reports")
    research_root = _resolve_nearby_dir(yaml_path.parent, "research")
    hypotheses_root = _resolve_nearby_dir(yaml_path.parent, "kb/hypotheses")
    disorder_slug = slugify(disorder.get("name") or yaml_path.stem)
    file_stem = yaml_path.stem
    report_sections = collect_reports(
        disorder_slug,
        reports_root=reports_root,
        output_dir=output_path.parent,
    )
    literature_sections = collect_literature_summaries(
        disorder_slug,
        research_root=research_root,
        output_dir=output_path.parent,
        include_html=False,
    )
    # Research files are named after the YAML file stem, which may differ from
    # the slugified disorder name.  Fall back to the file stem when needed.
    if not literature_sections and file_stem != disorder_slug:
        literature_sections = collect_literature_summaries(
            file_stem,
            research_root=research_root,
            output_dir=output_path.parent,
            include_html=False,
        )
    if not report_sections and file_stem != disorder_slug:
        report_sections = collect_reports(
            file_stem,
            reports_root=reports_root,
            output_dir=output_path.parent,
        )
    hypothesis_research_links = collect_hypothesis_research_links(
        file_stem,
        disorder.get("mechanistic_hypotheses") or [],
        hypotheses_root=hypotheses_root,
    )
    if not hypothesis_research_links and file_stem != disorder_slug:
        hypothesis_research_links = collect_hypothesis_research_links(
            disorder_slug,
            disorder.get("mechanistic_hypotheses") or [],
            hypotheses_root=hypotheses_root,
        )
    hypothesis_research_count = sum(
        len(section.get("reports") or []) for section in hypothesis_research_links
    )
    _annotate_hypothesis_research_links(disorder, hypothesis_research_links)
    page_sections = section_index(
        disorder,
        {
            "comorbidities": len(comorbidity_links),
            "reports": len(report_sections),
            "literature": len(literature_sections),
            "hypothesis_reports": hypothesis_research_count,
        },
    )
    pathograph_thumbnail = render_thumbnail(graph) if graph.edges else None

    # Group phenotypes by HPO broad category
    phenotype_groups = _group_phenotypes_by_category(disorder.get("phenotypes") or [])

    # OpenScientist integration context
    yaml_revision = hashlib.sha256(yaml_content.encode()).hexdigest()[:12]
    disease_term = disorder.get("disease_term") or {}
    disease_term_term = disease_term.get("term") or {}
    openscientist_proxy_url = os.environ.get(
        "OPENSCIENTIST_PROXY_URL",
        "https://dismech-openscientist.bbop.workers.dev",
    )

    # Relative path from the output page directory to research root, so that
    # artifact image <img src="..."> paths resolve correctly in the HTML.
    research_root_rel = os.path.relpath(
        research_root.resolve(), output_path.parent.resolve()
    )

    return render_page_to_file(
        template,
        output_path,
        disorder=disorder,
        classification_spec=_classification_display_spec(),
        yaml_content=yaml_content,
        yaml_url=yaml_url,
        yaml_raw_url=yaml_raw_url,
        source_file=source_file,
        mermaid_code=mermaid_code,
        pathograph_data=pathograph_data,
        pathograph_node_count=pathograph_node_count,
        graph_issues=graph.integrity_issues,
        comorbidity_links=comorbidity_links,
        phenotype_groups=phenotype_groups,
        report_sections=report_sections,
        literature_sections=literature_sections,
        research_reviews=collect_research_reviews(
            disorder,
            [file_stem, disorder_slug],
            research_root,
            _resolve_nearby_dir(yaml_path.parent, f"history/{yaml_path.parent.name}"),
        )
        if literature_sections
        else [],
        hypothesis_research_links=hypothesis_research_links,
        hypothesis_research_count=hypothesis_research_count,
        page_sections=page_sections,
        pathograph_thumbnail=pathograph_thumbnail,
        research_root_rel=research_root_rel,
        # OpenScientist integration
        disorder_slug=disorder_slug,
        yaml_revision=yaml_revision,
        mondo_id=disease_term_term.get("id", ""),
        openscientist_proxy_url=openscientist_proxy_url,
    )


def _build_condition_graphs(
    condition: dict,
    disorders_dir: Path = Path("kb/disorders"),
) -> list[dict]:
    """Build causal graphs for a comorbidity condition (handles composites)."""
    graphs: list[dict] = []
    slugs: list[tuple[str, str]] = []
    slug = condition.get("slug")
    if slug:
        slugs.append((slug, slug.replace("_", " ")))
    for comp in condition.get("components", []) or []:
        if comp.get("slug"):
            slugs.append((comp["slug"], comp["slug"].replace("_", " ")))
    for s, label in slugs:
        path = disorders_dir / f"{s}.yaml"
        if path.exists():
            disorder = load_disorder(path)
            graph = build_causal_graph(disorder)
            mermaid = generate_mermaid(graph)
            if mermaid:
                graphs.append({"label": label, "mermaid_code": mermaid})
    return graphs


def _resolve_comorbidity_disorders_dir(yaml_path: Path) -> Path:
    """Resolve disorders directory for a comorbidity file, preferring nearby kb layout."""
    candidate = yaml_path.parent.parent / "disorders"
    if candidate.exists():
        return candidate
    return Path("kb/disorders")


def render_comorbidity(
    yaml_path: Path,
    output_path: Path | None = None,
    template_path: Path | None = None,
) -> Path:
    """
    Render a single comorbidity YAML file to HTML.

    Args:
        yaml_path: Path to the comorbidity YAML file
        output_path: Optional output path. Defaults to pages/comorbidities/{name}.html
        template_path: Optional custom template path

    Returns:
        Path to the generated HTML file
    """
    comorbidity = load_comorbidity(yaml_path)
    yaml_content = yaml_path.read_text()
    disorders_dir = _resolve_comorbidity_disorders_dir(yaml_path)

    if template_path is None:
        template_dir = Path(__file__).parent / "templates"
        template_name = "comorbidity.html.j2"
    else:
        template_dir = template_path.parent
        template_name = template_path.name

    env = _get_shared_env(str(template_dir))
    env.filters["curie_to_url"] = curie_to_url
    env.filters["dismech_page_url"] = _build_dismech_page_url_filter(
        disorders_dir,
        local_prefix="../disorders/",
    )
    env.filters["has_local_disorder_page"] = _build_has_local_disorder_filter(
        disorders_dir,
    )
    env.filters["dismech_slug_page_url"] = _build_dismech_slug_page_url_filter(
        disorders_dir,
        local_prefix="../disorders/",
    )
    env.filters["has_local_disorder_slug_page"] = _build_has_local_disorder_slug_filter(
        disorders_dir,
    )

    template = env.get_template(template_name)

    source_file = f"https://github.com/monarch-initiative/dismech/blob/main/kb/comorbidities/{yaml_path.name}"
    yaml_url = f"../../kb/comorbidities/{yaml_path.name}"
    yaml_raw_url = f"https://raw.githubusercontent.com/monarch-initiative/dismech/main/kb/comorbidities/{yaml_path.name}"

    disease_a = comorbidity.get("disease_a", {}) or {}
    disease_b = comorbidity.get("disease_b", {}) or {}

    disease_a_graphs = _build_condition_graphs(disease_a, disorders_dir=disorders_dir)
    disease_b_graphs = _build_condition_graphs(disease_b, disorders_dir=disorders_dir)

    if output_path is None:
        output_dir = Path("pages/comorbidities")
        output_dir.mkdir(parents=True, exist_ok=True)
        comorbidity_name = comorbidity.get("name") or yaml_path.stem
        output_path = output_dir / f"{slugify(comorbidity_name)}.html"
    else:
        output_path = Path(output_path)

    return render_page_to_file(
        template,
        output_path,
        comorbidity=comorbidity,
        yaml_content=yaml_content,
        yaml_url=yaml_url,
        yaml_raw_url=yaml_raw_url,
        source_file=source_file,
        disease_a_label=_format_condition_label(disease_a),
        disease_b_label=_format_condition_label(disease_b),
        disease_a_slug=disease_a.get("slug") or "",
        disease_b_slug=disease_b.get("slug") or "",
        disease_a_graphs=disease_a_graphs,
        disease_b_graphs=disease_b_graphs,
    )


def render_module(
    yaml_path: Path,
    output_path: Path | None = None,
    template_path: Path | None = None,
    *,
    disorders_dir: Path = Path("kb/disorders"),
    usage_index: dict[str, list[dict]] | None = None,
    collections: list[dict] | None = None,
) -> Path:
    """Render a single shared module YAML file to HTML."""
    module, disorder_usage = _load_module_context(
        yaml_path,
        disorders_dir=disorders_dir,
        usage_index=usage_index,
    )
    if collections is None:
        _, reverse = _build_module_collection_context(
            yaml_path.parent.parent / "module_collections",
            {yaml_path.stem: _build_module_summary(module)},
        )
        collections = reverse.get(yaml_path.stem, [])
    module["_module_collections"] = collections
    # Module hypothesis boxes show the same support/refute balance as disorder
    # pages. Only the tally is computed here: modules do not render hypothesis
    # chips on pathophysiology nodes, so the rest of
    # _annotate_hypothesis_group_links has nothing to attach to.
    for hypothesis in module.get("mechanistic_hypotheses") or []:
        if isinstance(hypothesis, dict):
            hypothesis["_evidence_tally"] = _hypothesis_evidence_tally(hypothesis)
    yaml_content = yaml_path.read_text()

    if template_path is None:
        template_dir = Path(__file__).parent / "templates"
        template_name = "module.html.j2"
    else:
        template_dir = template_path.parent
        template_name = template_path.name

    env = _get_shared_env(str(template_dir))
    env.filters["curie_to_url"] = curie_to_url
    template = env.get_template(template_name)

    source_file = (
        "https://github.com/monarch-initiative/dismech/blob/main/"
        f"kb/modules/{yaml_path.name}"
    )
    graph = build_causal_graph(module)
    pathograph_data = graph_to_json(graph, module)
    pathograph_node_count = len(
        {node_name for edge in graph.edges for node_name in (edge.source, edge.target)}
    )

    if output_path is None:
        output_path = Path("pages/modules") / f"{yaml_path.stem}.html"
    else:
        output_path = Path(output_path)

    # Evidence artifact images resolve against research/, as on disorder pages
    # (render_disorder); the evidence partial is shared (#10329).
    research_root = _resolve_nearby_dir(yaml_path.parent, "research")
    research_root_rel = os.path.relpath(
        research_root.resolve(), output_path.parent.resolve()
    )

    return render_page_to_file(
        template,
        output_path,
        module=module,
        module_id=yaml_path.stem,
        disorder_usage=disorder_usage,
        pathograph_data=pathograph_data,
        pathograph_node_count=pathograph_node_count,
        graph_issues=graph.integrity_issues,
        yaml_content=yaml_content,
        source_file=source_file,
        research_root_rel=research_root_rel,
    )


def render_module_index(
    modules: list[dict],
    output_path: Path = Path("pages/modules/index.html"),
    *,
    collections: list[dict] | None = None,
) -> Path:
    """Render the shared-module index page."""
    template_dir = Path(__file__).parent / "templates"
    env = _get_shared_env(str(template_dir))
    template = env.get_template("module_index.html.j2")

    sorted_modules = sorted(
        modules,
        key=lambda module: str(module.get("name") or "").casefold(),
    )
    sorted_collections = sorted(
        collections or [],
        key=lambda item: str(
            item.get("display_name") or item.get("name") or ""
        ).casefold(),
    )
    # The legend lists only categories actually used by the rendered modules.
    categories_in_use = {
        category["key"]: category
        for module in sorted_modules
        for category in module.get("categories") or []
    }
    return render_page_to_file(
        template,
        output_path,
        modules=sorted_modules,
        collections=sorted_collections,
        collection_tree=build_module_collection_tree(sorted_collections),
        collected_module_count=sum(
            1 for module in sorted_modules if module.get("collections")
        ),
        category_legend=[
            categories_in_use[key]
            for key in _module_category_display()
            if key in categories_in_use
        ],
    )


def render_module_collection(
    collection: dict,
    output_path: Path,
    template_path: Path | None = None,
) -> Path:
    """Render one curated module-collection page."""
    if template_path is None:
        template_dir = Path(__file__).parent / "templates"
        template_name = "module_collection.html.j2"
    else:
        template_dir = template_path.parent
        template_name = template_path.name
    env = _get_shared_env(str(template_dir))
    env.filters["curie_to_url"] = curie_to_url
    return render_page_to_file(
        env.get_template(template_name),
        output_path,
        collection=collection,
    )


def render_module_collection_index(
    collections: list[dict],
    output_path: Path = Path("pages/module-collections/index.html"),
) -> Path:
    """Render the standalone module-collection index."""
    template_dir = Path(__file__).parent / "templates"
    env = _get_shared_env(str(template_dir))
    sorted_collections = sorted(
        collections,
        key=lambda item: str(
            item.get("display_name") or item.get("name") or ""
        ).casefold(),
    )
    return render_page_to_file(
        env.get_template("module_collection_index.html.j2"),
        output_path,
        collections=sorted_collections,
        collection_tree=build_module_collection_tree(sorted_collections),
    )


def _display_name_from_slug(slug: str) -> str:
    """Convert a disorder slug-like token to a human-readable label."""
    return re.sub(r"\s+", " ", slug.replace("_", " ")).strip()


def _display_name_from_provider(provider: str) -> str:
    """Normalize provider token to canonical deep-research browser categories."""
    provider_key = _normalize_provider_key(provider)
    return _PROVIDER_CATEGORY_BY_MATCH_KEY.get(
        provider_key, _PROVIDER_FALLBACK_CATEGORY
    )


# Shared with browser_export so the homepage report count and this index count
# the same files (issue #5567).
_RESEARCH_REPORT_PATTERN = RESEARCH_REPORT_PATTERN


def _research_report_output_name(report_path: Path) -> str:
    """Per-report HTML filename, e.g. ``Asthma-deep-research-falcon.md`` -> ``Asthma-falcon.html``."""
    return f"{report_path.stem.replace('-deep-research-', '-', 1)}.html"


def _format_report_date(value: object) -> str | None:
    """Reduce a report timestamp to a bare ``YYYY-MM-DD`` date, dropping the time."""
    if value is None:
        return None
    if isinstance(value, datetime.datetime):
        return value.date().isoformat()
    if isinstance(value, datetime.date):
        return value.isoformat()
    text = str(value).strip()
    if not text:
        return None
    # Split off any time component (ISO "T" separator or a plain space).
    date_part = re.split(r"[T ]", text, maxsplit=1)[0]
    return date_part or None


def _scan_research_reports(
    research_dir: Path,
    disorders_dir: Path,
) -> list[dict]:
    """Scan the research directory and return one metadata dict per deep-research report.

    Shared by both the index (aggregated per disorder) and the per-report pages,
    so the two views stay in lock-step. The report body is *not* rendered here —
    that is done lazily at report-page render time to avoid parsing every markdown
    file when only the index is needed.
    """
    if not research_dir.exists():
        return []

    _, disorder_pages_by_name = _build_disorder_page_index(str(disorders_dir.resolve()))

    disorder_meta_by_filename: dict[str, dict] = {}
    for yaml_path in sorted(disorders_dir.glob("*.yaml")):
        if yaml_path.name.endswith(".history.yaml"):
            continue
        disorder = load_disorder_shared(yaml_path) or {}
        disorder_name = disorder.get("name") or yaml_path.stem
        disorder_meta_by_filename[f"{slugify(str(disorder_name))}.html"] = {
            "name": str(disorder_name),
            "mondo_id": _extract_disorder_term_id(disorder),
        }

    reports: list[dict] = []
    for report_path in sorted(research_dir.glob("*.md")):
        match = _RESEARCH_REPORT_PATTERN.match(report_path.name)
        if not match:
            continue

        slug = match.group("slug")
        # A re-run beside an existing report carries the run date
        # (`Foo-deep-research-falcon-2026-10-08.md`, #12700); it is still falcon.
        provider_raw = strip_run_suffix(match.group("provider"))
        category = _display_name_from_provider(provider_raw)
        key = _normalize_provider_key(category)
        lookup = _normalize_disorder_lookup(_display_name_from_slug(slug))
        page_filename = disorder_pages_by_name.get(lookup)
        meta = disorder_meta_by_filename.get(page_filename) if page_filename else None

        reports.append(
            {
                "path": report_path,
                "slug": slug,
                "provider_raw": provider_raw,
                "provider_category": category,
                "provider_key": key,
                "provider_label": _humanize_provider(provider_raw) or category,
                "prefix": _PROVIDER_PREFIX_BY_KEY.get(key, ""),
                "disorder_name": (
                    meta["name"] if meta else _display_name_from_slug(slug)
                ),
                "disorder_page_filename": page_filename,
                "disorder_page_href": (
                    f"../disorders/{page_filename}#literature-summaries"
                    if page_filename
                    else None
                ),
                "mondo_id": meta["mondo_id"] if meta else None,
                "output_name": _research_report_output_name(report_path),
                "row_key": page_filename or slug,
            }
        )

    reports.sort(
        key=lambda report: (
            str(report["disorder_name"]).casefold(),
            str(report["provider_label"]).casefold(),
            report["path"].name.casefold(),
        )
    )
    return reports


def _index_rows_from_reports(reports: list[dict]) -> list[dict]:
    """Aggregate scanned reports into one index row per disorder."""
    rows: dict[str, dict] = {}
    for report in reports:
        row_key = report["row_key"]
        if row_key not in rows:
            rows[row_key] = {
                "name": report["disorder_name"],
                "slug": report["slug"],
                "mondo_id": report["mondo_id"],
                "href": report["disorder_page_href"],
                "report_count": 0,
                "provider_counts": defaultdict(int),
                "reports": [],
            }
        row = rows[row_key]
        row["report_count"] += 1
        row["provider_counts"][report["provider_category"]] += 1
        row["reports"].append(
            {
                "label": report["provider_label"],
                "key": report["provider_key"],
                "prefix": report["prefix"],
                "href": report["output_name"],
                "category": report["provider_category"],
            }
        )

    normalized_rows: list[dict] = []
    for row in rows.values():
        providers = []
        for provider_name, count in sorted(
            row["provider_counts"].items(),
            key=lambda item: item[0].casefold(),
        ):
            key = _normalize_provider_key(provider_name)
            providers.append(
                {
                    "name": provider_name,
                    "key": key,
                    "count": count,
                    "prefix": _PROVIDER_PREFIX_BY_KEY.get(key, ""),
                }
            )
        report_links = sorted(
            row["reports"],
            key=lambda item: str(item.get("label") or "").casefold(),
        )
        normalized_rows.append(
            {
                "name": row["name"],
                "slug": row["slug"],
                "mondo_id": row["mondo_id"],
                "mondo_url": _curie_url(row["mondo_id"]),
                "href": row["href"],
                "report_count": row["report_count"],
                "provider_count": len(providers),
                "providers": providers,
                "reports": report_links,
                "synthesis": None,
            }
        )

    normalized_rows.sort(key=lambda row: str(row.get("name") or "").casefold())
    return normalized_rows


def _collect_research_index_rows(
    research_dir: Path,
    disorders_dir: Path,
) -> list[dict]:
    """Collect report-count and provider metadata per disorder for index rendering."""
    return _index_rows_from_reports(_scan_research_reports(research_dir, disorders_dir))


def render_research_index(
    rows: list[dict],
    output_path: Path = Path("pages/research/index.html"),
) -> Path:
    """Render the deep-research disorder index page."""
    template_dir = Path(__file__).parent / "templates"
    env = _get_shared_env(str(template_dir))
    template = env.get_template("research_index.html.j2")

    provider_options = [
        {"key": entry["key"], "name": entry["name"]}
        for entry in DEEP_RESEARCH_PROVIDERS
    ]

    total_reports = sum(int(row.get("report_count") or 0) for row in rows)
    return render_page_to_file(
        template,
        output_path,
        asset_context={"provider_registry": DEEP_RESEARCH_PROVIDERS},
        disorders=rows,
        disorder_count=len(rows),
        total_reports=total_reports,
        provider_options=provider_options,
        provider_registry=DEEP_RESEARCH_PROVIDERS,
    )


# ---------------------------------------------------------------------------
# Report-body enrichment: identifier autolinking, citation cross-refs, tables
# ---------------------------------------------------------------------------
# OBO Foundry PURL prefixes we resolve to http://purl.obolibrary.org/obo/<ID>.
# Canonical namespace casing differs from the CURIE prefix only for NCBITaxon.
_OBO_CURIE_PREFIXES: dict[str, str] = {
    prefix: prefix
    for prefix in (
        "MONDO",
        "HP",
        "GO",
        "CL",
        "UBERON",
        "CHEBI",
        "DOID",
        "GENO",
        "NCIT",
        "PATO",
        "SO",
        "MP",
        "PR",
        "OBA",
        "UPHENO",
        "ECO",
        "RO",
        "BFO",
    )
}
_OBO_CURIE_PREFIXES["NCBITAXON"] = "NCBITaxon"

# Autolink target: a bare URL, a PMID, a DOI, or an OBO/other CURIE in prose.
_REPORT_AUTOLINK_RE = re.compile(
    r"(?P<url>https?://[^\s<>\"']+)"
    r"|(?P<pmid>PMID:?\s?\d+)"
    r"|(?P<doi>[Dd][Oo][Ii]:\s?10\.\d{4,9}/[^\s<>\"'),;]+)"
    r"|(?P<curie>[A-Z][A-Z0-9]{1,9}:\d{2,})"
)
_REPORT_AUTOLINK_SKIP_TAGS = {"a", "code", "pre", "script", "style"}

# Inline citation token, e.g. "russell2024theairwayepithelium pages 6-7".
_REPORT_CITE_TOKEN_RE = re.compile(
    r"[A-Za-z][A-Za-z0-9]*\d{4}[A-Za-z0-9]*\s+pages?\s+"
    r"[\dIVXLCivxlc]+(?:[-–][\dIVXLCivxlc]+)?"
)
# A numbered reference entry, e.g. "1. (russell2024... pages 6-7): ...".
_REPORT_REF_ENTRY_RE = re.compile(
    r"^(?P<pre>\s*\d+\.\s*)\((?P<tag>[^)]+)\)(?P<post>\s*:)",
    re.MULTILINE,
)
_REPORT_REFERENCES_HEADING_RE = re.compile(r"(?mi)^[ \t]*#{0,6}[ \t]*references[ \t]*$")


def _curie_url(curie: str | None) -> str | None:
    """Resolve a CURIE to a browsable URL (OBO PURL, PubMed, doi.org, or Bioregistry)."""
    if not curie or ":" not in curie:
        return None
    prefix, local = curie.split(":", 1)
    prefix, local = prefix.strip(), local.strip()
    if not prefix or not local:
        return None
    upper = prefix.upper()
    if upper == "PMID":
        return f"https://pubmed.ncbi.nlm.nih.gov/{local}/"
    if upper == "DOI":
        return f"https://doi.org/{local}"
    if upper == "ICTRP":
        # Bioregistry has no ICTRP prefix, and the trial identifier keeps its
        # own registry's punctuation (CTRI/2021/05/033585), so link the portal
        # record directly.
        return f"https://trialsearch.who.int/Trial2.aspx?TrialID={local}"
    if upper == "GCST":
        # GWAS Catalog study accessions carry their own GCST prefix in the
        # local part (GCST:GCST90476178); link the Catalog's study page.
        return f"https://www.ebi.ac.uk/gwas/studies/{local}"
    if upper in _OBO_CURIE_PREFIXES:
        return f"http://purl.obolibrary.org/obo/{_OBO_CURIE_PREFIXES[upper]}_{local}"
    return f"https://bioregistry.io/{prefix}:{local}"


# Preprint-server DOI patterns. Each is unambiguous: a bioRxiv/medRxiv work
# carries the dated `YYYY.MM.DD.` local part (Cold Spring Harbor *journal* DOIs
# under 10.1101 never do), and the other prefixes are single-purpose preprint
# servers. Used to flag "not peer-reviewed" in the UI even when a reference cache
# file predates the fetcher writing an `is_preprint` flag.
_PREPRINT_DOI_RE = re.compile(
    r"""^10\.(
        (1101|64898)/\d{4}\.\d{2}\.\d{2}\.   # bioRxiv / medRxiv (dated)
        | 21203/                              # Research Square
        | 20944/preprints                     # Preprints.org
        | 2139/ssrn                           # SSRN
    )
    | ^10\.48550/arxiv                        # arXiv
    """,
    re.IGNORECASE | re.VERBOSE,
)

# _REFERENCES_CACHE_DIR is a lazy module attribute; see `_PATHS` near the top.

#: Frontmatter key a research recipe writes to record which revision of the
#: prompt produced a report (issue #10183).
STAMP_KEY_TEMPLATE_SHA = "template_sha"


@lru_cache(maxsize=4096)
def _reference_is_preprint(reference: str | None) -> bool:
    """Whether a reference CURIE denotes a preprint (not peer-reviewed).

    Two signals, in order of cost. First, a DOI whose shape is a known
    preprint-server pattern (no I/O). Second, the reference's cache file
    frontmatter, which the fetcher stamps with ``is_preprint``/
    ``peer_review_status`` for records it fetched — the authoritative signal for
    anything the pattern misses (e.g. a preprint indexed only under a PMID).
    """
    if not reference or ":" not in reference:
        return False
    prefix, local = reference.split(":", 1)
    prefix, local = prefix.strip(), local.strip()
    if prefix.upper() == "DOI" and _PREPRINT_DOI_RE.match(local):
        return True
    cache_path = (
        _PATHS.get("_REFERENCES_CACHE_DIR")
        / f"{prefix.upper()}_{local.replace('/', '_')}.md"
    )
    try:
        with cache_path.open(encoding="utf-8") as handle:
            if handle.readline().strip() != "---":
                return False
            for line in handle:
                stripped = line.strip()
                if stripped == "---":
                    break
                if stripped in ("is_preprint: true", "peer_review_status: preprint"):
                    return True
    except OSError:
        return False
    return False


def _external_link(href: str, label: str) -> str:
    """Build an external anchor tag (labels are already HTML-escaped text nodes)."""
    return f'<a href="{href}" target="_blank" rel="noopener noreferrer">{label}</a>'


def _autolink_report_text(text: str) -> str:
    """Autolink URLs, PMIDs, DOIs, and CURIEs within a single HTML text node."""

    def _replace(match: re.Match[str]) -> str:
        kind = match.lastgroup
        token = match.group(0)
        trail = ""
        if kind in {"url", "doi"}:
            while token and token[-1] in ".,;:":
                trail = token[-1] + trail
                token = token[:-1]
            if token.endswith(")") and "(" not in token:
                trail = ")" + trail
                token = token[:-1]
        if kind == "url":
            href = token
        elif kind == "pmid":
            digits = re.search(r"\d+", token).group(0)
            href = f"https://pubmed.ncbi.nlm.nih.gov/{digits}/"
        elif kind == "doi":
            doi = re.sub(r"(?i)^doi:\s?", "", token)
            href = f"https://doi.org/{doi}"
        else:  # curie
            href = _curie_url(token) or token
        return _external_link(href, token) + trail

    return _REPORT_AUTOLINK_RE.sub(_replace, text)


def _autolink_report_html(html_doc: str) -> str:
    """Autolink identifiers in text nodes only, skipping links and code spans."""
    parts = re.split(r"(<[^>]+>)", html_doc)
    skip_depth = 0
    out: list[str] = []
    for part in parts:
        if part.startswith("<") and part.endswith(">"):
            name_match = re.match(r"</?\s*([a-zA-Z0-9]+)", part)
            name = name_match.group(1).lower() if name_match else ""
            if name in _REPORT_AUTOLINK_SKIP_TAGS:
                if part.startswith("</"):
                    skip_depth = max(0, skip_depth - 1)
                elif not part.endswith("/>"):
                    skip_depth += 1
            out.append(part)
        elif part and skip_depth == 0:
            out.append(_autolink_report_text(part))
        else:
            out.append(part)
    return "".join(out)


def _cite_slug(text: str) -> str:
    """Stable anchor slug shared by a citation token and its reference entry."""
    return re.sub(r"[^a-z0-9]+", "-", text.strip().lower()).strip("-")


def _link_report_citations(body_md: str) -> str:
    """Turn inline citation tokens into links to anchored reference entries.

    Reports carry a trailing ``References`` section whose entries are tagged
    ``N. (key pages X-Y): ...``. We anchor each entry and rewrite the matching
    inline ``key pages X-Y`` tokens (in the body above the section) into links
    to that anchor, preserving the visible text (including page numbers).
    """
    heading = _REPORT_REFERENCES_HEADING_RE.search(body_md)
    if not heading:
        return body_md

    main_md, refs_md = body_md[: heading.start()], body_md[heading.start() :]
    ref_slugs: set[str] = set()

    def _anchor(match: re.Match[str]) -> str:
        slug = _cite_slug(match.group("tag"))
        ref_slugs.add(slug)
        return (
            f'{match.group("pre")}<a id="ref-{slug}"></a>'
            f"({match.group('tag')}){match.group('post')}"
        )

    refs_md = _REPORT_REF_ENTRY_RE.sub(_anchor, refs_md)
    if not ref_slugs:
        return body_md

    def _link(match: re.Match[str]) -> str:
        token = match.group(0)
        slug = _cite_slug(token)
        return f"[{token}](#ref-{slug})" if slug in ref_slugs else token

    return _REPORT_CITE_TOKEN_RE.sub(_link, main_md) + refs_md


def _collapse_report_tables(html_doc: str) -> str:
    """Wrap each rendered table in a collapsed <details> so wide tables don't overflow."""

    def _wrap(match: re.Match[str]) -> str:
        return (
            '<details class="report-table">'
            "<summary>Table (click to expand)</summary>"
            f'<div class="report-table-scroll">{match.group(0)}</div>'
            "</details>"
        )

    return re.sub(r"(?is)<table\b.*?</table>", _wrap, html_doc)


def _render_report_body_html(body_md: str, base_prefix: str) -> str:
    """Convert a report's markdown body to enriched, self-contained HTML."""
    if not body_md:
        return ""
    md = markdown_lib.Markdown(extensions=["tables", "fenced_code"])
    body_html = md.convert(_link_report_citations(body_md))
    body_html = _rebase_relative_html_urls(body_html, base_prefix)
    body_html = _autolink_report_html(body_html)
    body_html = _collapse_report_tables(body_html)
    return body_html


def _research_report_template():
    """Load the per-report Jinja2 template (shared across a render batch)."""
    template_dir = Path(__file__).parent / "templates"
    env = _get_shared_env(str(template_dir))
    return env.get_template("research_report.html.j2")


def _prompt_provenance(metadata: dict) -> dict | None:
    """Describe the prompt revision a report records, for the report page.

    Args:
        metadata: The report's parsed YAML frontmatter.

    Returns:
        A dict with ``sha``, ``short``, ``name`` and ``url``, or ``None`` when
        the report carries no ``template_sha``.

    Note:
        Only a *stamped* hash is shown. Older reports predate stamping and their
        revision is inferable from ``start_time`` against the template's commit
        history, but inference is a reconstruction rather than a record -- see
        issue #10183 -- and a page chip has no room to say which it is showing.
        Displaying only what the generator recorded keeps the chip a fact.

        ``name`` links to the template at ``main``, which is the file's *current*
        content and so may differ from the revision the hash names. That is the
        point of showing the hash beside it; the tooltip carries the lookup that
        resolves it. The link can also 404 outright when a template has since
        been deleted -- two committed reports name
        ``disease_pathophysiology_research_scanner.md``, which no longer exists.
        Nothing better is available: GitHub's ``/blob/<ref>/<path>`` needs a
        commit-ish and a blob hash is not one, and the git-blobs API returns
        base64 JSON rather than a page.

        The unlinked branches are defensive rather than expected. ``stamp_report``
        declines unless ``template_file`` resolves to a file on disk, so a
        free-text label or an ephemeral ``/tmp`` path is never stamped by the
        pipeline; reaching them takes a hand-written stamp. They are handled
        anyway so that a hand-written one degrades to "shown but not linked"
        rather than to a 404 dressed up as provenance.
    """
    raw = metadata.get(STAMP_KEY_TEMPLATE_SHA)
    sha = raw.strip() if isinstance(raw, str) else ""
    if not sha:
        return None

    template_file = metadata.get("template_file")
    name = None
    url = None
    if isinstance(template_file, str) and template_file.strip():
        # Reports written on Windows record backslashes; they name the same file.
        normalized = template_file.strip().replace("\\", "/")
        # A free-text label (``manual_curation``) is not a path and gets no link.
        if normalized.startswith("templates/"):
            name = normalized.rsplit("/", 1)[-1]
            url = _github_blob_url(Path(normalized))
        else:
            name = normalized

    return {
        "sha": sha,
        "short": sha[:12],
        "name": name,
        "url": url,
    }


def render_research_report(
    report: dict,
    siblings: list[dict],
    prev_report: dict | None,
    next_report: dict | None,
    output_dir: Path = Path("pages/research"),
    template=None,
) -> Path:
    """Render a single deep-research markdown report to a standalone HTML page."""
    if template is None:
        template = _research_report_template()

    report_path: Path = report["path"]
    metadata, body = _extract_literature_body(report_path.read_text())

    base_prefix = os.path.relpath(report_path.parent.resolve(), output_dir.resolve())
    body_html = _render_report_body_html(body, base_prefix)

    subtitle = _extract_display_title(body, "")
    if subtitle.casefold() in {"", "disorder", str(report["disorder_name"]).casefold()}:
        subtitle = None

    context = dict(report)
    context.update(
        {
            "subtitle": subtitle,
            "body_html": body_html,
            "mondo_url": _curie_url(report.get("mondo_id")),
            "model": metadata.get("model"),
            "citation_count": metadata.get("citation_count"),
            "prompt": _prompt_provenance(metadata),
            "date": _format_report_date(
                metadata.get("end_time") or metadata.get("start_time")
            ),
            "source_url": _github_blob_url(Path("research") / report_path.name),
        }
    )

    output_path = output_dir / report["output_name"]
    return render_page_to_file(
        template,
        output_path,
        asset_context={"provider_registry": DEEP_RESEARCH_PROVIDERS},
        report=context,
        siblings=siblings,
        prev_report=prev_report,
        next_report=next_report,
        provider_registry=DEEP_RESEARCH_PROVIDERS,
    )


def render_all_research_reports(
    reports: list[dict],
    output_dir: Path = Path("pages/research"),
) -> list[Path]:
    """Render standalone HTML pages for every scanned deep-research report."""
    siblings_by_row: dict[str, list[dict]] = defaultdict(list)
    for report in reports:
        siblings_by_row[report["row_key"]].append(report)

    template = _research_report_template()
    output_paths: list[Path] = []
    for index, report in enumerate(reports):
        prev_report = reports[index - 1] if index > 0 else None
        next_report = reports[index + 1] if index + 1 < len(reports) else None
        output_paths.append(
            render_research_report(
                report,
                siblings=siblings_by_row[report["row_key"]],
                prev_report=prev_report,
                next_report=next_report,
                output_dir=output_dir,
                template=template,
            )
        )
    return output_paths


def render_research_index_page(
    research_dir: Path = Path("research"),
    disorders_dir: Path = Path("kb/disorders"),
    output_path: Path = Path("pages/research/index.html"),
) -> Path:
    """Collect and render the browsable index plus every per-report page."""
    reports = _scan_research_reports(research_dir, disorders_dir)
    rows = _index_rows_from_reports(reports)
    rendered_path = render_research_index(rows, output_path)
    report_pages = render_all_research_reports(reports, output_dir=output_path.parent)
    syntheses = _scan_research_syntheses(research_dir)
    synthesis_by_slug = {s["slug"]: s for s in syntheses}
    for row in rows:
        info = synthesis_by_slug.get(row.get("slug"))
        if info:
            row["synthesis"] = {
                "href": info["output_name"],
                "provider_count": len(info["providers"]),
                "finding_count": len(info["findings"]),
            }
    # Re-render the index now that synthesis links are attached.
    rendered_path = render_research_index(rows, output_path)
    synthesis_pages = render_all_research_syntheses(
        syntheses, output_dir=output_path.parent
    )
    print(
        f"Rendered research index -> {rendered_path} "
        f"({len(report_pages)} per-report pages, "
        f"{len(synthesis_pages)} cross-provider synthesis pages)"
    )
    return rendered_path


# ---------------------------------------------------------------------------
# Cross-provider research synthesis pages (research/*-research-synthesis.yaml)
# ---------------------------------------------------------------------------

_STANCE_KEYS = {
    "CONCORDANT": "concordant",
    "PARTIAL": "partial",
    "CONTRADICTORY": "contradictory",
    "SILENT": "silent",
}
_CONSENSUS_KEYS = {
    "UNANIMOUS": "unanimous",
    "MAJORITY": "majority",
    "SINGLE": "single",
    "CONFLICT": "conflict",
}


def _synthesis_output_name(slug: str) -> str:
    """Per-synthesis HTML filename, e.g. ``ALK_Rearranged_NSCLC`` -> ``ALK_Rearranged_NSCLC-synthesis.html``."""
    return f"{slug}-synthesis.html"


def _scan_research_syntheses(research_dir: Path) -> list[dict]:
    """Load every ``*-research-synthesis.yaml`` into a normalized render dict."""
    from dismech.research_synthesis import derive_consensus

    if not research_dir.exists():
        return []

    syntheses: list[dict] = []
    for path in sorted(research_dir.glob("*-research-synthesis.yaml")):
        try:
            data = safe_load_path(path) or {}
        except yaml.YAMLError:
            continue
        slug = data.get("disease") or path.name[: -len("-research-synthesis.yaml")]
        findings = []
        for finding in data.get("harmonized_findings") or []:
            consensus = derive_consensus(finding)
            supports = []
            for support in finding.get("provider_support") or []:
                stance = support.get("stance")
                score = support.get("score")
                supports.append(
                    {
                        "provider": support.get("provider"),
                        "stance": stance,
                        "stance_key": _STANCE_KEYS.get(stance, "silent"),
                        "score": score,
                        "score_pct": (
                            round(float(score) * 100) if score is not None else None
                        ),
                        "best_matching_text": support.get("best_matching_text"),
                        "explanation": support.get("explanation"),
                        "citations": support.get("citations") or [],
                    }
                )
            findings.append(
                {
                    "statement": finding.get("statement"),
                    "sections": finding.get("sections") or [],
                    "curation_status": finding.get("curation_status"),
                    "consensus": consensus,
                    "consensus_key": _CONSENSUS_KEYS.get(consensus, "single"),
                    "provider_support": supports,
                    "notes": finding.get("notes"),
                }
            )
        syntheses.append(
            {
                "slug": slug,
                "disease": slug,
                "display_name": _display_name_from_slug(slug),
                "mondo_id": data.get("mondo"),
                "mondo_url": _curie_url(data.get("mondo")),
                "generated": data.get("generated"),
                "providers": data.get("providers") or [],
                "findings": findings,
                "narrative": data.get("narrative") or {},
                "notes": data.get("notes"),
                "output_name": _synthesis_output_name(slug),
                "source_url": _github_blob_url(Path("research") / path.name),
            }
        )
    return syntheses


def render_research_synthesis(
    synthesis: dict,
    output_dir: Path = Path("pages/research"),
    template=None,
) -> Path:
    """Render one cross-provider synthesis dict to a standalone HTML page."""
    if template is None:
        template_dir = Path(__file__).parent / "templates"
        env = _get_shared_env(str(template_dir))
        template = env.get_template("research_synthesis.html.j2")

    disorder_page = f"{slugify(str(synthesis['disease']))}.html"
    output_path = output_dir / synthesis["output_name"]
    return render_page_to_file(
        template,
        output_path,
        synthesis=synthesis,
        disorder_page_href=f"../disorders/{disorder_page}",
    )


def render_all_research_syntheses(
    syntheses: list[dict],
    output_dir: Path = Path("pages/research"),
) -> list[Path]:
    """Render standalone HTML pages for every cross-provider synthesis."""
    if not syntheses:
        return []
    template_dir = Path(__file__).parent / "templates"
    env = _get_shared_env(str(template_dir))
    template = env.get_template("research_synthesis.html.j2")
    return [
        render_research_synthesis(s, output_dir=output_dir, template=template)
        for s in syntheses
    ]


def render_all_modules(
    input_dir: Path = Path("kb/modules"),
    output_dir: Path = Path("pages/modules"),
    template_path: Path | None = None,
    *,
    disorders_dir: Path = Path("kb/disorders"),
    collections_dir: Path | None = None,
    collections_output_dir: Path | None = None,
) -> list[Path]:
    """Render mechanism modules, their collections, and both index pages."""
    if not input_dir.exists():
        return []

    output_dir.mkdir(parents=True, exist_ok=True)
    usage_index = _collect_module_usage(disorders_dir)
    if collections_dir is None:
        collections_dir = input_dir.parent / "module_collections"
    if collections_output_dir is None:
        collections_output_dir = output_dir.parent / "module-collections"

    output_files: list[Path] = []
    module_contexts: dict[str, dict] = {}

    for yaml_path in sorted(input_dir.glob("*.yaml")):
        module, _ = _load_module_context(
            yaml_path,
            disorders_dir=disorders_dir,
            usage_index=usage_index,
        )
        module_contexts[yaml_path.stem] = module

    initial_summaries = {
        module_id: _build_module_summary(module)
        for module_id, module in module_contexts.items()
    }
    collection_records = load_module_collections(collections_dir)
    collection_errors = module_collection_reference_errors(
        collection_records,
        set(module_contexts),
    )
    if collection_errors:
        raise ValueError("Invalid module collections:\n" + "\n".join(collection_errors))
    collections, collections_by_module = _build_module_collection_context(
        collections_dir,
        initial_summaries,
    )

    module_summaries: list[dict] = []
    for yaml_path in sorted(input_dir.glob("*.yaml")):
        module = module_contexts[yaml_path.stem]
        module["_module_collections"] = collections_by_module.get(yaml_path.stem, [])
        output_path = output_dir / f"{yaml_path.stem}.html"
        render_module(
            yaml_path,
            output_path,
            template_path,
            disorders_dir=disorders_dir,
            usage_index=usage_index,
            collections=module["_module_collections"],
        )
        output_files.append(output_path)
        module_summaries.append(_build_module_summary(module))
        print(f"Rendered module: {yaml_path.stem} -> {output_path}")

    index_path = render_module_index(
        module_summaries,
        output_dir / "index.html",
        collections=collections,
    )
    output_files.append(index_path)
    print(f"Rendered module index -> {index_path}")
    _prune_orphan_pages(output_dir, output_files, label="module")

    collection_output_files: list[Path] = []
    for collection in collections:
        output_path = collections_output_dir / collection["page_name"]
        render_module_collection(collection, output_path)
        collection_output_files.append(output_path)
        print(f"Rendered module collection: {collection['name']} -> {output_path}")
    collection_index_path = render_module_collection_index(
        collections,
        collections_output_dir / "index.html",
    )
    collection_output_files.append(collection_index_path)
    print(f"Rendered module collection index -> {collection_index_path}")
    _prune_orphan_pages(
        collections_output_dir,
        collection_output_files,
        label="module collection",
    )
    output_files.extend(collection_output_files)
    return output_files


def render_all_comorbidities(
    input_dir: Path = Path("kb/comorbidities"),
    output_dir: Path = Path("pages/comorbidities"),
    template_path: Path | None = None,
) -> list[Path]:
    """
    Render all comorbidity YAML files to HTML pages.

    Args:
        input_dir: Directory containing comorbidity YAML files
        output_dir: Directory for output HTML files
        template_path: Optional custom template path

    Returns:
        List of generated HTML file paths
    """
    if not input_dir.exists():
        return []
    output_dir.mkdir(parents=True, exist_ok=True)
    disorders_dir = input_dir.parent / "disorders"
    _, disorder_pages_by_name = _build_disorder_page_index(str(disorders_dir.resolve()))

    yaml_files = sorted(input_dir.glob("*.yaml"))
    output_files = []
    comorbidity_summaries: list[dict] = []
    for yaml_path in yaml_files:
        output_path = output_dir / f"{yaml_path.stem}.html"
        render_comorbidity(yaml_path, output_path, template_path)
        output_files.append(output_path)
        comorbidity_summaries.append(
            _build_comorbidity_summary(yaml_path, disorder_pages_by_name)
        )
        print(f"Rendered comorbidity: {yaml_path.stem} -> {output_path}")

    index_path = render_comorbidity_index(
        comorbidity_summaries, output_dir / "index.html"
    )
    output_files.append(index_path)
    print(f"Rendered comorbidity index -> {index_path}")
    _prune_orphan_pages(output_dir, output_files, label="comorbidity")
    return output_files


# --------------------------------------------------------------------------- #
# Disease groupings
# --------------------------------------------------------------------------- #

EXACT_MATCH = "skos:exactMatch"


def load_grouping(yaml_path: Path) -> dict:
    """Load a grouping YAML file."""
    return _fast_yaml_load(yaml_path.read_text()) or {}


def _term_chip(descriptor: dict | None) -> dict | None:
    """Build a {label, id, url} chip from a descriptor's ontology term."""
    if not isinstance(descriptor, dict):
        return None
    term = descriptor.get("term")
    if not isinstance(term, dict) or not term.get("id"):
        return None
    label = descriptor.get("preferred_term") or term.get("label") or term.get("id")
    return {"label": label, "id": term.get("id"), "url": curie_to_url(term.get("id"))}


def _module_href(module_ref: str | None) -> dict | None:
    """Build a {stem, node, href} link for a module reference (with #anchor)."""
    if not module_ref:
        return None
    stem, _, node = module_ref.partition("#")
    stem = stem.strip()
    node = node.strip()
    if not stem:
        return None
    return {"stem": stem, "node": node, "href": f"../modules/{stem}.html"}


def _logic_view(node: dict | None) -> dict | None:
    """Build a template-friendly recursive view of a LogicalCriterion node."""
    if not isinstance(node, dict):
        return None
    from .groupings import NodeKind, classify_node

    kind = classify_node(node)
    view: dict = {
        "kind": kind.value,
        "description": node.get("description"),
        "negated": bool(node.get("negated")),
    }
    if kind is NodeKind.BRANCH:
        view["operator"] = node.get("operator")
        view["operands"] = [
            v for v in (_logic_view(child) for child in node.get("operands") or []) if v
        ]
    else:
        view["predicate"] = node.get("criterion_predicate")
        view["min_frequency"] = node.get("min_frequency")
        view["module"] = _module_href(node.get("module"))
        chips: list[dict] = []
        for slot in ("phenotype_term", "gene"):
            chip = _term_chip(node.get(slot))
            if chip:
                chips.append(chip)
        for slot in ("biological_processes", "molecular_functions"):
            for descriptor in node.get(slot) or []:
                chip = _term_chip(descriptor)
                if chip:
                    chips.append(chip)
        view["terms"] = chips
    return view


def _resolve_member_href(member: dict, by_name: dict[str, str]) -> str | None:
    """Resolve a grouping member to its page href."""
    mtype = member.get("member_type", "DISEASE")
    ref = member.get("member")
    if not ref:
        return None
    if mtype in ("DISEASE", "SUBTYPE"):
        page = by_name.get(_normalize_disorder_lookup(ref))
        return f"../disorders/{page}" if page else None
    if mtype == "GROUPING":
        return f"{slugify(ref)}.html"
    return None


def _grouping_mondo_mappings(grouping: dict) -> list[dict]:
    """Return template-friendly MONDO mappings declared by a grouping."""
    out: list[dict] = []
    mappings = (grouping.get("mappings") or {}).get("mondo_mappings") or []
    for mapping in mappings:
        if not isinstance(mapping, dict):
            continue
        term = mapping.get("term") or {}
        if not isinstance(term, dict):
            continue
        term_id = term.get("id")
        if not isinstance(term_id, str) or not term_id.startswith("MONDO:"):
            continue
        predicate = mapping.get("mapping_predicate") or ""
        out.append(
            {
                "id": term_id,
                "label": term.get("label") or term_id,
                "predicate": predicate,
                "source": mapping.get("mapping_source"),
                "url": curie_to_url(term_id),
                "is_exact": predicate == EXACT_MATCH,
            }
        )
    return out


def _leaf_term_ids(node: dict) -> list[str]:
    """Collect compact term ids for a criterion leaf."""
    ids: list[str] = []
    for slot in ("phenotype_term", "gene"):
        chip = _term_chip(node.get(slot))
        if chip:
            ids.append(chip["id"])
    for slot in ("biological_processes", "molecular_functions"):
        for descriptor in node.get(slot) or []:
            chip = _term_chip(descriptor)
            if chip:
                ids.append(chip["id"])
    return ids


def _grouping_criteria_columns(grouping: dict) -> list[dict]:
    """Flatten criteria leaves into table columns."""
    try:
        from .groupings import NodeKind, classify_node, iter_nodes
    except Exception:
        return []

    columns: list[dict] = []
    for ci, criteria in enumerate(grouping.get("membership_criteria") or []):
        logic = criteria.get("logic")
        if logic is None:
            continue
        leaf_index = 0
        for node in iter_nodes(logic):
            if classify_node(node) is not NodeKind.LEAF:
                continue
            description = node.get("description") or node.get(
                "criterion_predicate", "criterion"
            )
            term_ids = _leaf_term_ids(node)
            columns.append(
                {
                    "key": f"{ci}:{leaf_index}",
                    "short_label": f"C{ci + 1}.{leaf_index + 1}",
                    "label": description,
                    "predicate": node.get("criterion_predicate"),
                    "semantics": criteria.get("criteria_semantics"),
                    "term_ids": term_ids,
                    "title": " | ".join(
                        part
                        for part in (
                            criteria.get("criteria_semantics"),
                            node.get("criterion_predicate"),
                            description,
                            ", ".join(term_ids),
                        )
                        if part
                    ),
                }
            )
            leaf_index += 1
    return columns


def _primary_mondo_term(disorder: dict) -> dict | None:
    disease_term = disorder.get("disease_term")
    if not isinstance(disease_term, dict):
        return None
    term = disease_term.get("term")
    if not isinstance(term, dict):
        return None
    term_id = term.get("id")
    if not isinstance(term_id, str) or not term_id.startswith("MONDO:"):
        return None
    return {
        "id": term_id,
        "label": disease_term.get("preferred_term") or term.get("label") or term_id,
        "url": curie_to_url(term_id),
    }


def _top_level_mondo_mapping_terms(disorder: dict) -> list[dict]:
    terms: list[dict] = []
    mappings = (disorder.get("mappings") or {}).get("mondo_mappings") or []
    for mapping in mappings:
        if not isinstance(mapping, dict):
            continue
        term = mapping.get("term") or {}
        if not isinstance(term, dict):
            continue
        term_id = term.get("id")
        if not isinstance(term_id, str) or not term_id.startswith("MONDO:"):
            continue
        terms.append(
            {
                "id": term_id,
                "label": term.get("label") or term_id,
                "url": curie_to_url(term_id),
            }
        )
    return terms


@lru_cache(maxsize=8)
def _build_grouping_disorder_context(disorders_dir: str) -> dict:
    """Parse disorders once for all indexes needed by grouping rendering."""
    try:
        from .groupings import extract_disease_facts
    except Exception:
        extract_disease_facts = None

    root = Path(disorders_dir)
    page_by_name_candidates: dict[str, set[str]] = defaultdict(set)
    identity_by_name: dict[str, dict] = {}
    by_mondo: dict[str, list[dict]] = defaultdict(list)
    disease_index: dict[str, object] = {}

    for disorder_path in sorted(root.glob("*.yaml")):
        if disorder_path.name.endswith(".history.yaml"):
            continue
        try:
            disorder = load_disorder_shared(disorder_path) or {}
        except Exception:
            continue
        name = disorder.get("name") or disorder_path.stem
        name = str(name)
        display_name = disorder.get("display_name")
        page_filename = f"{slugify(name)}.html"
        href = f"../disorders/{page_filename}"

        for candidate in (name, disorder_path.stem):
            lookup_key = _normalize_disorder_lookup(
                str(candidate) if candidate else None
            )
            if lookup_key:
                page_by_name_candidates[lookup_key].add(page_filename)

        primary = _primary_mondo_term(disorder)
        identity_terms = (
            [primary] if primary else _top_level_mondo_mapping_terms(disorder)
        )
        entry = {
            "name": name,
            "display_name": display_name,
            "href": href,
            "mondo_terms": [t for t in identity_terms if t],
        }
        identity_by_name[_normalize_disorder_lookup(name)] = entry
        for term in entry["mondo_terms"]:
            by_mondo[term["id"]].append(entry)

        if extract_disease_facts is not None and disorder.get("name"):
            disease_index[name] = extract_disease_facts(name, disorder)

    page_by_name = {
        lookup_key: next(iter(page_names))
        for lookup_key, page_names in page_by_name_candidates.items()
        if len(page_names) == 1
    }
    return {
        "page_by_name": page_by_name,
        "identity_by_name": identity_by_name,
        "by_mondo": dict(by_mondo),
        "disease_index": disease_index,
    }


def _mondo_term(term_id: str, label: str | None = None) -> dict:
    return {
        "id": term_id,
        "label": label or term_id,
        "url": curie_to_url(term_id),
    }


MONDO_ADAPTER = "sqlite:obo:mondo"


@cache
def _mondo_adapter():
    """The MONDO adapter, but only when its build is already on disk.

    `get_adapter("sqlite:obo:mondo")` does not fail on a machine without the
    build — semsql fetches it, 588 MB uncompressed, with no error and no log
    line. So the three MONDO call sites below silently downloaded it on any
    runner that rendered a grouping, the fast test lane included (issue #11299).

    `local_build_present` is the guard #11251 established for exactly this: "did
    the adapter open?" answers whether the machine has network access, never
    whether the build was there. The callers already degrade on `None`, so an
    absent build takes a path they have rather than a new one.

    Page generation needs the real thing and fetches it deliberately
    (`just fetch-ontology-dbs mondo`) rather than tripping a lazy download
    mid-render.
    """
    if not oak_db.local_build_present(MONDO_ADAPTER):
        return None
    return _get_oak_adapter(MONDO_ADAPTER)


@lru_cache(maxsize=256)
def _cached_mondo_descendants(term_id: str) -> tuple[str, ...]:
    adapter = _mondo_adapter()
    if adapter is None:
        return ()
    try:
        from oaklib.datamodels.vocabulary import IS_A

        return tuple(
            sorted(
                d
                for d in adapter.descendants([term_id], predicates=[IS_A])
                if isinstance(d, str) and d.startswith("MONDO:") and d != term_id
            )
        )
    except Exception:
        return ()


@lru_cache(maxsize=2048)
def _cached_mondo_label(term_id: str) -> str:
    adapter = _mondo_adapter()
    if adapter is None:
        return term_id
    try:
        return adapter.label(term_id) or term_id
    except Exception:
        return term_id


def _exact_mondo_descendant_terms(
    root_ids: list[str], by_mondo: dict[str, list[dict]]
) -> tuple[dict[str, dict], set[str], set[str], str | None]:
    """Fetch visible exact-MONDO descendant terms for coverage rows.

    Descendants under an already-covered DisMech MONDO class are suppressed as
    finer ontology splits of a curated entry, matching the standalone gap report.
    """
    if not root_ids:
        return {}, set(), set(), None

    adapter = _mondo_adapter()
    if adapter is None:
        # The exact roots come from the grouping's own YAML, so they stay in
        # scope: only their descendants needed MONDO. Dropping them too (as this
        # branch used to) emptied the scope set and collapsed the coverage
        # figure to "not assessed" for a grouping whose coverage is computable
        # from the file alone. The failure branch below already kept them.
        return (
            {},
            set(root_ids),
            set(),
            (
                "MONDO descendant lookup unavailable: no local mondo.db build. "
                "Coverage counts the mapped exact-match terms only."
            ),
        )

    descendant_terms: dict[str, dict] = {}
    exact_scope_ids: set[str] = set(root_ids)
    shadowed_ids: set[str] = set()
    covered_ids = set(by_mondo)

    try:
        for root_id in root_ids:
            descendants = set(_cached_mondo_descendants(root_id))
            exact_scope_ids.update(descendants)
            covered_descendants = descendants & covered_ids
            for covered_id in covered_descendants:
                shadowed_ids.update(_cached_mondo_descendants(covered_id))
            for term_id in sorted(descendants):
                if term_id in shadowed_ids and term_id not in covered_ids:
                    continue
                descendant_terms[term_id] = _mondo_term(
                    term_id, _cached_mondo_label(term_id)
                )
    except Exception:
        return {}, set(root_ids), set(), "MONDO descendant lookup failed."

    return descendant_terms, exact_scope_ids, shadowed_ids, None


AUDIT_ORDER = {"NOT_SATISFIED": 0, "UNKNOWN": 1, "SATISFIED": 2}


def _coverage_conditions_cell(
    names: list[str],
    audit: dict[str, list[dict]],
    *,
    is_listed: bool,
    conflicts: Collection[str] = (),
) -> dict:
    """Aggregate a row's membership-criteria verdict into a single cell.

    ``evaluate_grouping`` only evaluates NECESSARY / NECESSARY_AND_SUFFICIENT
    blocks, so a NOT_SATISFIED verdict for an entry this grouping *lists* as a
    member is a contradiction between two curated assertions: "D is a member of
    G" and "every member of G satisfies C". The cell reports that contradiction
    without interpreting it — the resolution may be to annotate the entry, to
    loosen the criteria, or to drop the member, and that is a curator's call.

    For an entry in ``conflicts`` (see ``find_criteria_conflicts``) it is the
    criteria that disagree with each other, whether or not the entry is listed,
    so the cell says that instead.
    """
    entries = [
        (name, block) for name in names for block in audit.get(name, []) if block
    ]
    conflict = any(name in conflicts for name in names)
    if not entries and not conflict:
        return {
            "result": "",
            "label": "not evaluated",
            "contradiction": False,
            "conflict": False,
            "anchor_advisory": False,
            "anchor_title": "",
            "title": "No membership criteria were evaluated for this row.",
        }

    result = min(
        (block.get("result") or "UNKNOWN" for _name, block in entries),
        key=lambda verdict: AUDIT_ORDER.get(verdict, 1),
        default="NOT_SATISFIED",  # an unlisted conflict, which fails a block too
    )
    contradiction = is_listed and result == "NOT_SATISFIED" and not conflict
    if conflict:
        label = "criteria conflict"
    elif contradiction:
        label = "contradiction"
    else:
        label = result.replace("_", " ").lower()

    details = []
    if conflict:
        details.append(
            "Criteria conflict: one criteria block makes this a member and "
            "another rules it out, so the criteria or the entry must change."
        )
    anchor_misses: list[str] = []
    # Only a block whose *verdict* would change is badged. A leaf miss under an
    # OR whose sibling passes just says which arm the member is on, and badging
    # those would put 28 false alarms on the Ciliopathies page (dismech#9403).
    anchor_advisory = False
    for name, block in entries:
        verdict = (block.get("result") or "UNKNOWN").replace("_", " ").lower()
        semantics = (block.get("semantics") or "").replace("_", " ").lower()
        line = f"{name}: {verdict}"
        if semantics:
            line += f" ({semantics})"
        unmet = block.get("unmet") or []
        if unmet:
            line += " — unmet: " + "; ".join(unmet)
        details.append(line)
        for miss in block.get("anchor_misses") or []:
            if miss not in anchor_misses:
                anchor_misses.append(miss)
        if block.get("anchor_exact_result"):
            anchor_advisory = True
    if contradiction:
        details.append(
            "Contradiction: listed as a member but a necessary criterion is "
            "not satisfied."
        )

    anchor_title = ""
    if anchor_misses:
        anchor_title = (
            "Conforms to the named module but not at the node the criterion "
            "names: " + "; ".join(anchor_misses) + ". "
        )
        anchor_title += (
            "The verdict would change if the anchors were honoured."
            if anchor_advisory
            else "The verdict is the same either way, because the rest of the "
            "criteria decides it."
        )
        details.append(anchor_title)

    return {
        "result": result,
        "label": label,
        "contradiction": contradiction,
        "conflict": conflict,
        "anchor_advisory": anchor_advisory,
        "anchor_title": anchor_title,
        "title": " | ".join(details),
    }


def _coverage_criteria_cells(
    names: list[str],
    criteria_columns: list[dict],
    audit: dict[str, list[dict]],
) -> list[dict]:
    """Build criteria cells for one coverage row across one or more entries."""
    order = AUDIT_ORDER
    by_key: dict[str, list[dict]] = defaultdict(list)
    for name in names:
        for audit_entry in audit.get(name, []):
            for leaf in audit_entry.get("leaves", []):
                by_key[leaf["key"]].append(
                    {
                        "entry": name,
                        "result": leaf["result"],
                        "description": leaf["description"],
                    }
                )

    cells: list[dict] = []
    for column in criteria_columns:
        entries = by_key.get(column["key"], [])
        if not entries:
            cells.append({"result": "", "label": "", "title": column["title"]})
            continue
        worst = min(entries, key=lambda e: order.get(e["result"], 1))
        results = sorted({e["result"] for e in entries})
        title = "; ".join(
            f"{e['entry']}: {e['result'].replace('_', ' ').lower()}" for e in entries
        )
        cells.append(
            {
                "result": worst["result"],
                "label": "mixed" if len(results) > 1 else worst["result"],
                "title": title or column["title"],
            }
        )
    return cells


def _mondo_scope_state(row: dict, exact_scope_ids: set[str]) -> dict:
    """Describe whether this row falls inside the grouping's exact MONDO scope."""
    if not exact_scope_ids:
        return {
            "value": "not_assessed",
            "label": "not assessed",
            "class": "na",
            "title": "No exact MONDO grouping mapping is declared.",
        }
    if row["mondo"] is None:
        return {
            "value": "no_mondo",
            "label": "no MONDO ID",
            "class": "no",
            "title": "This DisMech row has no MONDO identity to test.",
        }
    if row["mondo"]["id"] in exact_scope_ids:
        return {
            "value": "yes",
            "label": "yes",
            "class": "yes",
            "title": "This MONDO concept is the exact grouping term or an is-a descendant.",
        }
    return {
        "value": "no",
        "label": "no",
        "class": "no",
        "title": "This MONDO concept is outside the exact grouping MONDO scope.",
    }


def _coverage_status(row: dict, exact_scope_ids: set[str]) -> tuple[str, str]:
    has_dismech = bool(row["dismech_entries"])
    has_mondo = row["mondo"] is not None
    states = {e["member_state"] for e in row["dismech_entries"]}
    # A disease held through a nested GROUPING member is a member of this
    # grouping too; it is "listed" for every status below, and the label says
    # "nested" only when no entry on the row is a direct member.
    is_listed = bool(states & {"listed", "nested"})
    nested_only = is_listed and "listed" not in states
    is_candidate = "candidate" in states
    is_not_listed = "not_listed" in states
    mondo_id = row["mondo"]["id"] if row["mondo"] else None
    has_exact_scope = bool(exact_scope_ids)

    def _label(text: str) -> str:
        return text.replace("listed", "nested", 1) if nested_only else text

    if (
        has_exact_scope
        and has_dismech
        and has_mondo
        and mondo_id not in exact_scope_ids
    ):
        if is_listed:
            return "outside_scope", _label("listed outside grouping MONDO")
        if is_candidate:
            return "outside_scope", "candidate outside grouping MONDO"
        if is_not_listed:
            return "outside_scope", "DisMech outside grouping MONDO"
        return "outside_scope", "outside grouping MONDO"
    if has_dismech and has_mondo and is_listed:
        if has_exact_scope:
            return "mapped", _label("listed in scope")
        return "mapped", _label("listed with MONDO ID")
    if has_dismech and has_mondo and is_candidate:
        if has_exact_scope:
            return "candidate", "candidate in scope"
        return "candidate", "DisMech candidate"
    if has_dismech and has_mondo and is_not_listed:
        if has_exact_scope:
            return "not_listed", "DisMech not listed"
        return "not_listed", "not listed, MONDO ID"
    if has_dismech and not has_mondo:
        return "dismech_only", "DisMech only"
    if has_mondo:
        return "mondo_gap", "MONDO gap"
    return "dismech_only", "DisMech only"


def _build_grouping_coverage_rows(
    grouping: dict,
    *,
    audit: dict[str, list[dict]],
    candidates: list[dict],
    criteria_columns: list[dict],
    identity_by_name: dict[str, dict],
    by_mondo: dict[str, list[dict]],
    nested_members: dict[str, dict] | None = None,
    conflicts: Collection[str] = (),
) -> tuple[list[dict], dict]:
    """Build a unified DisMech/MONDO coverage table for a grouping page.

    ``nested_members`` maps a disease held through a nested ``GROUPING``
    member to ``{"via": <grouping name>, "via_href": ..., "row": <the member
    row in that nested grouping>}``. Such a disease is a member of this
    grouping — it renders as ``nested`` (with the grouping it arrived
    through), counts toward coverage, and is never reported as ``not listed``.
    """
    nested_members = nested_members or {}
    mondo_mappings = _grouping_mondo_mappings(grouping)
    exact_roots = [m["id"] for m in mondo_mappings if m["is_exact"]]
    descendant_terms, exact_scope_ids, shadowed_ids, note = (
        _exact_mondo_descendant_terms(exact_roots, by_mondo)
    )

    listed_names = {
        m.get("member")
        for m in grouping.get("members") or []
        if isinstance(m, dict) and m.get("member")
    }
    candidate_names = {c["name"] for c in candidates if c.get("name")}

    member_by_name = {
        m.get("member"): m
        for m in grouping.get("members") or []
        if isinstance(m, dict) and m.get("member")
    }
    rows: dict[str, dict] = {}

    def ensure_row(key: str) -> dict:
        return rows.setdefault(
            key,
            {
                "key": key,
                "mondo": None,
                "dismech_entries": [],
                "criteria_cells": [],
                "conditions_cell": {},
                "status": "",
                "status_label": "",
                "is_leaf_gap": False,
            },
        )

    def add_mondo(term: dict) -> dict:
        row = ensure_row(f"mondo:{term['id']}")
        row["mondo"] = term
        return row

    def add_dismech(row: dict, entry: dict, member: dict | None = None) -> None:
        name = entry["name"]
        if any(existing["name"] == name for existing in row["dismech_entries"]):
            return
        nested = nested_members.get(name)
        if name in listed_names:
            state = "listed"
        elif nested is not None:
            state = "nested"
            member = member or nested.get("row")
        elif name in candidate_names:
            state = "candidate"
        else:
            state = "not_listed"
        row["dismech_entries"].append(
            {
                "name": name,
                "display_name": entry.get("display_name") or name,
                "href": entry.get("href"),
                "member_state": state,
                "member_type": (member or {}).get("member_type", "DISEASE"),
                "mechanisms": (member or {}).get("differentiating_mechanisms") or [],
                "via": (nested or {}).get("via") if state == "nested" else None,
                "via_href": (nested or {}).get("via_href")
                if state == "nested"
                else None,
            }
        )

    # Add exact-root descendants first, collapsed with any DisMech entry that
    # declares the same primary identity MONDO id.
    for term_id, term in sorted(
        descendant_terms.items(), key=lambda item: item[1]["label"]
    ):
        row = add_mondo(term)
        for entry in by_mondo.get(term_id, []):
            add_dismech(row, entry, member_by_name.get(entry["name"]))

    # Add exact roots themselves when a DisMech entry maps directly to the root.
    # For inexact mappings, the mapping target is diagnostic/provenance context,
    # not a scope whose DisMech entries should be pulled into this table.
    for mapping in mondo_mappings:
        if not mapping["is_exact"]:
            continue
        term = _mondo_term(mapping["id"], mapping["label"])
        for entry in by_mondo.get(mapping["id"], []):
            row = add_mondo(term)
            add_dismech(row, entry, member_by_name.get(entry["name"]))

    # Add all listed members, advisory candidates and criteria conflicts,
    # including DisMech-only or outside-MONDO-scope rows.
    for name in sorted(listed_names.union(candidate_names, nested_members, conflicts)):
        entry = identity_by_name.get(_normalize_disorder_lookup(name))
        if entry is None:
            entry = {
                "name": name,
                "display_name": name,
                "href": None,
                "mondo_terms": [],
            }
        terms = entry.get("mondo_terms") or []
        if terms:
            for term in terms:
                if term["id"] in exact_scope_ids:
                    row = add_mondo(term)
                else:
                    row = ensure_row(
                        f"dismech:{_normalize_disorder_lookup(name)}:mondo:{term['id']}"
                    )
                    row["mondo"] = term
                add_dismech(row, entry, member_by_name.get(name))
        else:
            row = ensure_row(f"dismech:{_normalize_disorder_lookup(name)}")
            add_dismech(row, entry, member_by_name.get(name))

    # Add criteria results and status labels.
    for row in rows.values():
        names = [entry["name"] for entry in row["dismech_entries"]]
        row["criteria_cells"] = _coverage_criteria_cells(names, criteria_columns, audit)
        row["conditions_cell"] = _coverage_conditions_cell(
            names,
            audit,
            is_listed=any(
                entry["member_state"] in ("listed", "nested")
                for entry in row["dismech_entries"]
            ),
            conflicts=conflicts,
        )
        row["mondo_scope"] = _mondo_scope_state(row, exact_scope_ids)
        status, status_label = _coverage_status(row, exact_scope_ids)
        row["status"] = status
        row["status_label"] = status_label

    status_order = {
        "mapped": 0,
        "candidate": 1,
        "not_listed": 2,
        "mondo_gap": 3,
        "outside_scope": 4,
        "dismech_only": 5,
    }
    sorted_rows = sorted(
        rows.values(),
        key=lambda row: (
            status_order.get(row["status"], 99),
            (row["mondo"] or {}).get("label")
            or ", ".join(e["display_name"] for e in row["dismech_entries"]),
        ),
    )
    scope_rows = [row for row in sorted_rows if row["mondo_scope"]["value"] == "yes"]
    scope_listed = sum(
        1
        for row in scope_rows
        if any(
            entry["member_state"] in ("listed", "nested")
            for entry in row["dismech_entries"]
        )
    )
    scope_dismech = sum(1 for row in scope_rows if row["dismech_entries"])
    scope_total = len(scope_rows)
    scope_percent = (
        round((scope_listed / scope_total) * 100, 1) if scope_total else None
    )
    coverage = {
        "note": note,
        "exact_roots": [m for m in mondo_mappings if m["is_exact"]],
        "shadowed_count": len(shadowed_ids - set(descendant_terms)),
        "completeness": {
            "available": bool(exact_roots and scope_total),
            "covered": scope_listed,
            "dismech_covered": scope_dismech,
            "total": scope_total,
            "percent": scope_percent,
            "label": (
                f"{scope_listed}/{scope_total} ({scope_percent:.1f}%)"
                if scope_percent is not None
                else None
            ),
        },
        "counts": {
            "rows": len(sorted_rows),
            "contradictions": sum(
                1 for r in sorted_rows if r["conditions_cell"].get("contradiction")
            ),
            "conflicts": sum(
                1 for r in sorted_rows if r["conditions_cell"].get("conflict")
            ),
            "mapped": sum(1 for r in sorted_rows if r["status"] == "mapped"),
            "mondo_gap": sum(1 for r in sorted_rows if r["status"] == "mondo_gap"),
            "not_listed": sum(1 for r in sorted_rows if r["status"] == "not_listed"),
            "nested": sum(
                1
                for r in sorted_rows
                if any(e["member_state"] == "nested" for e in r["dismech_entries"])
            ),
            "dismech_only": sum(
                1
                for r in sorted_rows
                if r["status"] in {"dismech_only", "outside_scope"}
            ),
        },
    }
    return sorted_rows, coverage


def _load_sibling_groupings(groupings_dir: Path) -> dict[str, dict]:
    """Load every grouping in ``groupings_dir`` keyed by name (for nesting)."""
    from .groupings import load_groupings_by_name

    if not groupings_dir.exists():
        return {}
    return load_groupings_by_name(sorted(groupings_dir.glob("*.yaml")))


def _grouping_hierarchy(
    grouping: dict, groupings_by_name: dict[str, dict]
) -> tuple[dict, dict[str, dict]]:
    """Describe where a grouping sits in the declared grouping-of-grouping tree.

    Returns the ``_hierarchy`` view (parents that list this grouping as a
    ``GROUPING`` member, the nested groupings it lists, and how many diseases
    arrive through them) plus the ``nested_members`` map consumed by the
    coverage table.
    """
    from .groupings import nested_disease_members

    name = str(grouping.get("name") or "")
    parents = [
        {"name": parent, "href": f"{slugify(parent)}.html"}
        for parent, data in sorted(
            groupings_by_name.items(), key=lambda kv: kv[0].casefold()
        )
        if parent != name
        and any(
            m.get("member_type") == "GROUPING" and m.get("member") == name
            for m in data.get("members") or []
        )
    ]
    children = []
    for member in grouping.get("members") or []:
        if member.get("member_type") != "GROUPING" or not member.get("member"):
            continue
        child = str(member["member"])
        child_data = groupings_by_name.get(child)
        children.append(
            {
                "name": child,
                "display_name": (child_data or {}).get("display_name") or child,
                "href": f"{slugify(child)}.html",
                "resolved": child_data is not None,
                "member_count": len((child_data or {}).get("members") or []),
            }
        )

    nested_members: dict[str, dict] = {}
    for disease, via in nested_disease_members(grouping, groupings_by_name).items():
        via_rows = {
            m.get("member"): m
            for m in (groupings_by_name.get(via) or {}).get("members") or []
            if isinstance(m, dict) and m.get("member")
        }
        nested_members[disease] = {
            "via": via,
            "via_href": f"{slugify(via)}.html",
            "row": via_rows.get(disease),
        }
    hierarchy = {
        "parents": parents,
        "children": children,
        "nested_member_count": len(nested_members),
    }
    return hierarchy, nested_members


def _annotate_grouping(
    grouping: dict,
    *,
    disorders_dir: Path = Path("kb/disorders"),
    groupings_by_name: dict[str, dict] | None = None,
) -> dict:
    """Decorate a grouping with member hrefs, criteria views, and an advisory
    membership audit, returning summary metadata used by the page templates.

    ``groupings_by_name`` is every grouping the nesting tree may reach (the
    sibling files of the one being rendered); it defaults to ``kb/groupings/``.
    """
    disorder_context = _build_grouping_disorder_context(str(disorders_dir.resolve()))
    by_name = disorder_context["page_by_name"]
    mondo_mappings = _grouping_mondo_mappings(grouping)
    criteria_columns = _grouping_criteria_columns(grouping)
    if groupings_by_name is None:
        from .groupings import GROUPINGS_DIR

        groupings_by_name = _load_sibling_groupings(GROUPINGS_DIR)
    groupings_by_name = dict(groupings_by_name)
    if grouping.get("name"):
        groupings_by_name[str(grouping["name"])] = grouping
    hierarchy, nested_members = _grouping_hierarchy(grouping, groupings_by_name)
    grouping["_hierarchy"] = hierarchy

    # Criteria views (recursive logic trees).
    for criteria in grouping.get("membership_criteria") or []:
        criteria["_logic_view"] = _logic_view(criteria.get("logic"))

    # Member hrefs + differentiating-mechanism chips.
    for member in grouping.get("members") or []:
        member["_href"] = _resolve_member_href(member, by_name)
        for mech in member.get("differentiating_mechanisms") or []:
            chips = []
            for slot in ("gene", "phenotype_term"):
                chip = _term_chip(mech.get(slot))
                if chip:
                    chips.append(chip)
            for bp in mech.get("biological_processes") or []:
                chip = _term_chip(bp)
                if chip:
                    chips.append(chip)
            mech["_chips"] = chips
            mech["_module"] = _module_href(mech.get("module"))

    # Advisory membership audit (never let this break rendering).
    audit: dict[str, list[dict]] = {}
    candidates: list[dict] = []
    conflicts: Collection[str] = ()
    try:
        from .groupings import (
            evaluate_grouping,
            find_candidate_members,
            find_criteria_conflicts,
        )

        index = disorder_context["disease_index"]
        for ev in evaluate_grouping(grouping, index, groupings_by_name):
            audit.setdefault(ev.member, []).append(
                {
                    "criteria_index": ev.criteria_index,
                    "semantics": ev.semantics,
                    "result": ev.result.value,
                    "leaves": [
                        {
                            "key": f"{ev.criteria_index}:{leaf_index}",
                            "description": description,
                            "result": result.value,
                        }
                        for leaf_index, (description, result) in enumerate(ev.leaves)
                    ],
                    "unmet": [d for d, r in ev.leaves if r.value != "SATISFIED"],
                    # Advisory only — see dismech#9403. `anchor_misses` lists
                    # criteria whose module the member conforms to, but not at
                    # the named node; `anchor_exact_result` is set only when
                    # honouring the anchors would change this block's verdict.
                    "anchor_misses": list(ev.anchor_misses),
                    "anchor_exact_result": (
                        ev.anchor_exact_result.value
                        if ev.anchor_exact_result is not None
                        else None
                    ),
                }
            )
        for name in find_candidate_members(grouping, index, groupings_by_name):
            page = by_name.get(_normalize_disorder_lookup(name))
            candidates.append(
                {"name": name, "href": f"../disorders/{page}" if page else None}
            )
        # Those that would stand with the `#Node` anchors honoured, too.
        conflicts = (
            find_criteria_conflicts(grouping, index).keys()
            & find_criteria_conflicts(grouping, index, anchor_exact=True).keys()
        )
    except Exception:
        audit = {}
        candidates = []
    grouping["_audit"] = audit
    grouping["_candidates"] = candidates
    grouping["_mondo_mappings"] = mondo_mappings
    grouping["_criteria_columns"] = criteria_columns
    try:
        coverage_rows, coverage = _build_grouping_coverage_rows(
            grouping,
            audit=audit,
            candidates=candidates,
            criteria_columns=criteria_columns,
            identity_by_name=disorder_context["identity_by_name"],
            by_mondo=disorder_context["by_mondo"],
            nested_members=nested_members,
            conflicts=conflicts,
        )
    except Exception:
        coverage_rows = []
        coverage = {
            "note": "Coverage table could not be built.",
            "exact_roots": [m for m in mondo_mappings if m["is_exact"]],
            "shadowed_count": 0,
            "completeness": {
                "available": False,
                "covered": 0,
                "dismech_covered": 0,
                "total": 0,
                "percent": None,
                "label": None,
            },
            "counts": {
                "rows": 0,
                "mapped": 0,
                "mondo_gap": 0,
                "not_listed": 0,
                "dismech_only": 0,
            },
        }
    grouping["_coverage_rows"] = coverage_rows
    grouping["_coverage"] = coverage

    from .groupings import grouping_disease_members

    member_count = len(grouping.get("members") or [])
    child_grouping_names = [
        str(member["member"])
        for member in grouping.get("members") or []
        if member.get("member_type") == "GROUPING" and member.get("member")
    ]
    try:
        disease_member_names = sorted(
            grouping_disease_members(grouping, groupings_by_name)
        )
    except (KeyError, ValueError):
        # A dangling GROUPING reference or a nesting cycle: fall back to the
        # direct members so the index still renders; the tree flags the cycle.
        disease_member_names = sorted(
            str(m["member"])
            for m in grouping.get("members") or []
            if m.get("member")
            and m.get("member_type", "DISEASE") in ("DISEASE", "SUBTYPE")
        )
    return {
        "id": slugify(str(grouping.get("name") or "")),
        "name": grouping.get("name"),
        "display_name": grouping.get("display_name"),
        "description": grouping.get("description"),
        "grouping_basis": grouping.get("grouping_basis") or [],
        "mondo_mappings": mondo_mappings,
        "coverage": coverage,
        "member_count": member_count,
        "child_grouping_names": child_grouping_names,
        "parent_grouping_names": [p["name"] for p in hierarchy["parents"]],
        "disease_member_names": disease_member_names,
        "nested_member_count": hierarchy["nested_member_count"],
        "criteria_count": len(grouping.get("membership_criteria") or []),
        "candidate_count": len(candidates),
        "href": f"{slugify(str(grouping.get('name') or ''))}.html",
    }


def _render_grouping_document(
    grouping: dict,
    summary: dict,
    yaml_path: Path,
    output_path: Path | None = None,
    template_path: Path | None = None,
) -> Path:
    """Render a loaded and annotated grouping to HTML."""
    yaml_content = yaml_path.read_text()

    if template_path is None:
        template_dir = Path(__file__).parent / "templates"
        template_name = "grouping.html.j2"
    else:
        template_dir = template_path.parent
        template_name = template_path.name

    env = _get_shared_env(str(template_dir))
    env.filters["curie_to_url"] = curie_to_url
    template = env.get_template(template_name)

    source_file = (
        "https://github.com/monarch-initiative/dismech/blob/main/"
        f"kb/groupings/{yaml_path.name}"
    )
    yaml_url = f"../../kb/groupings/{yaml_path.name}"
    yaml_raw_url = (
        "https://raw.githubusercontent.com/monarch-initiative/dismech/main/"
        f"kb/groupings/{yaml_path.name}"
    )

    if output_path is None:
        output_path = Path("pages/groupings") / f"{summary['id']}.html"
    else:
        output_path = Path(output_path)

    return render_page_to_file(
        template,
        output_path,
        grouping=grouping,
        summary=summary,
        yaml_content=yaml_content,
        yaml_url=yaml_url,
        yaml_raw_url=yaml_raw_url,
        source_file=source_file,
    )


def render_grouping(
    yaml_path: Path,
    output_path: Path | None = None,
    template_path: Path | None = None,
    *,
    disorders_dir: Path = Path("kb/disorders"),
) -> Path:
    """Render a single disease grouping YAML file to HTML."""
    grouping = load_grouping(yaml_path)
    summary = _annotate_grouping(
        grouping,
        disorders_dir=disorders_dir,
        groupings_by_name=_load_sibling_groupings(Path(yaml_path).parent),
    )
    return _render_grouping_document(
        grouping, summary, yaml_path, output_path, template_path
    )


def _undeclared_containments(
    groupings: list[dict], declared: set[tuple[str, str]]
) -> list[dict]:
    """Pairs where every expanded disease member of ``child`` is also held by
    ``parent`` and ``declared`` nesting does not already connect the two.

    Mirrors :func:`dismech.groupings.compute_nesting_report` over index
    summaries so the index can show the same advisory offline. Equal member
    sets are reported once, in name order, and flagged.
    """
    sets = {
        str(g["name"]): set(g.get("disease_member_names") or [])
        for g in groupings
        if g.get("name")
    }
    hrefs = {str(g["name"]): g.get("href") for g in groupings if g.get("name")}
    display = {
        str(g["name"]): g.get("display_name") or g["name"]
        for g in groupings
        if g.get("name")
    }
    names = sorted(sets, key=str.casefold)
    out: list[dict] = []
    for parent in names:
        parent_set = sets[parent]
        for child in names:
            child_set = sets[child]
            if child == parent or not child_set or (parent, child) in declared:
                continue
            if not child_set <= parent_set or len(parent_set) < len(child_set):
                continue
            equal = child_set == parent_set
            if equal and child.casefold() < parent.casefold():
                continue
            out.append(
                {
                    "parent": parent,
                    "parent_display_name": display[parent],
                    "parent_href": hrefs[parent],
                    "parent_count": len(parent_set),
                    "child": child,
                    "child_display_name": display[child],
                    "child_href": hrefs[child],
                    "child_count": len(child_set),
                    "equal_sets": equal,
                }
            )
    return out


def _build_grouping_tree(groupings: list[dict]) -> dict:
    """Build a forest from explicit GROUPING members on grouping summaries.

    Only a ``member_type: GROUPING`` member creates an edge; the tree is the
    curated nesting, nothing inferred. Because most groupings are deliberately
    orthogonal cross-cuts that nest in nothing, the result separates the roots
    that actually have children (``nested_roots``) from the ``standalone``
    groupings, and adds the offline containment advisory so an undeclared
    parent/child pair is visible next to the declared ones.
    """
    by_name = {str(g.get("name")): g for g in groupings if g.get("name")}
    children_by_parent: dict[str, list[str]] = {}
    parents_by_child: dict[str, list[str]] = defaultdict(list)

    for grouping in groupings:
        parent = grouping.get("name")
        if not parent:
            continue
        parent_name = str(parent)
        children: list[str] = []
        for child in grouping.get("child_grouping_names") or []:
            if child in by_name:
                children.append(child)
                parents_by_child[child].append(parent_name)
        children_by_parent[parent_name] = sorted(children, key=str.casefold)

    names = sorted(by_name, key=str.casefold)
    roots = [name for name in names if not parents_by_child.get(name)]
    if not roots and names:
        roots = names

    def make_node(name: str, stack: tuple[str, ...] = ()) -> dict:
        summary = by_name[name]
        cycle = name in stack
        child_names = [] if cycle else children_by_parent.get(name, [])
        return {
            "name": summary.get("name"),
            "display_name": summary.get("display_name"),
            "href": summary.get("href"),
            "member_count": summary.get("member_count", 0),
            "children": [make_node(child, (*stack, name)) for child in child_names],
            "parent_count": len(parents_by_child.get(name, [])),
            "is_shared": len(parents_by_child.get(name, [])) > 1,
            "cycle": cycle,
        }

    edge_count = sum(len(children) for children in children_by_parent.values())
    nested_count = len(parents_by_child)
    root_nodes = [make_node(name) for name in roots]
    nested_roots = [node for node in root_nodes if node["children"]]
    standalone = [node for node in root_nodes if not node["children"]]
    from .groupings import nested_pairs

    declared = nested_pairs(children_by_parent)
    return {
        "roots": root_nodes,
        "nested_roots": nested_roots,
        "standalone": standalone,
        "edge_count": edge_count,
        "nested_count": nested_count,
        "root_count": len(roots),
        "nested_root_count": len(nested_roots),
        "standalone_count": len(standalone),
        "undeclared_containments": _undeclared_containments(groupings, declared),
    }


def render_grouping_index(
    groupings: list[dict],
    output_path: Path = Path("pages/groupings/index.html"),
) -> Path:
    """Render the disease-grouping index page."""
    template_dir = Path(__file__).parent / "templates"
    env = _get_shared_env(str(template_dir))
    template = env.get_template("grouping_index.html.j2")
    sorted_groupings = sorted(
        groupings, key=lambda g: str(g.get("name") or "").casefold()
    )
    return render_page_to_file(
        template,
        output_path,
        groupings=sorted_groupings,
        grouping_tree=_build_grouping_tree(sorted_groupings),
    )


def render_all_groupings(
    input_dir: Path = Path("kb/groupings"),
    output_dir: Path = Path("pages/groupings"),
    template_path: Path | None = None,
    *,
    disorders_dir: Path = Path("kb/disorders"),
) -> list[Path]:
    """Render all disease groupings plus their index page."""
    if not input_dir.exists():
        return []
    output_dir.mkdir(parents=True, exist_ok=True)

    output_files: list[Path] = []
    summaries: list[dict] = []
    # Nesting (parents, nested members, containment) needs every sibling.
    groupings_by_name = _load_sibling_groupings(input_dir)
    for yaml_path in sorted(input_dir.glob("*.yaml")):
        # Load once per file so the index summary matches the rendered grouping.
        grouping = load_grouping(yaml_path)
        summary = _annotate_grouping(
            grouping, disorders_dir=disorders_dir, groupings_by_name=groupings_by_name
        )
        output_path = output_dir / summary["href"]
        _render_grouping_document(
            grouping, summary, yaml_path, output_path, template_path
        )
        output_files.append(output_path)
        summaries.append(summary)
        print(f"Rendered grouping: {yaml_path.stem} -> {output_path}")

    index_path = render_grouping_index(summaries, output_dir / "index.html")
    output_files.append(index_path)
    print(f"Rendered grouping index -> {index_path}")
    _prune_orphan_pages(output_dir, output_files, label="grouping")
    return output_files


# ---------------------------------------------------------------------------
# Project pages (curation projects under projects/*.md)
# ---------------------------------------------------------------------------

# Frontmatter keys whose values are lists of entities, mapped to the kind of
# local/external page each entity links to.
_PROJECT_ENTITY_KINDS = ("diseases", "modules", "groupings", "drugs", "phenotypes")

_NIH_TOPICS_ENUM_PATH = (
    Path(__file__).parent
    / "schema"
    / "classifications"
    / "nih_research_priorities.yaml"
)


@lru_cache(maxsize=1)
def _nih_topic_display() -> dict[str, dict]:
    """Map each NIHResearchPriorityEnum key to a display label + NIH topic URL.

    Parsed from the generated classification enum's permissible-value
    descriptions (format: ``"<title> (NIH Highlighted Topic <n>; ...). <url>"``)
    so project pages can render ``nih_topics`` frontmatter as linked chips.
    """
    if not _NIH_TOPICS_ENUM_PATH.exists():
        return {}
    with _NIH_TOPICS_ENUM_PATH.open(encoding="utf-8") as fh:
        doc = safe_load(fh) or {}
    pvs = (doc.get("enums") or {}).get("NIHResearchPriorityEnum", {}).get(
        "permissible_values"
    ) or {}
    out: dict[str, dict] = {}
    for key, meta in pvs.items():
        desc = (meta or {}).get("description", "") if isinstance(meta, dict) else ""
        label = desc.split(" (NIH Highlighted Topic", 1)[0].strip() or key
        href = None
        match = re.search(r"(https?://\S+)", desc)
        if match:
            href = match.group(1)
        out[str(key)] = {"key": str(key), "label": label, "href": href}
    return out


def _resolve_nih_topics(metadata: dict) -> list[dict]:
    """Resolve a project's ``nih_topics`` frontmatter list to display records."""
    display = _nih_topic_display()
    resolved: list[dict] = []
    for raw in metadata.get("nih_topics") or []:
        key = str(raw).strip()
        if not key:
            continue
        resolved.append(display.get(key, {"key": key, "label": key, "href": None}))
    return resolved


_PROJECT_STATUS_LABELS = {
    "PLANNED": "Planned",
    "IN_PROGRESS": "In progress",
    "ACTIVE": "Active",
    "COMPLETE": "Complete",
    "EVERGREEN": "Evergreen",
    "ARCHIVED": "Archived",
}


def _coerce_entity_entry(entry: object) -> dict | None:
    """Normalize a frontmatter entity entry (string slug or mapping) to a dict.

    Returns a dict with at least a ``token`` (the form written in the markdown
    body) plus an optional ``id`` (CURIE) and ``label``.
    """
    if isinstance(entry, str):
        token = entry.strip()
        if not token:
            return None
        return {"token": token, "id": None, "label": _display_name_from_slug(token)}
    if isinstance(entry, dict):
        token = entry.get("slug") or entry.get("name") or entry.get("id")
        token = str(token).strip() if token else ""
        if not token:
            return None
        curie = entry.get("id")
        label = (
            entry.get("label") or entry.get("name") or _display_name_from_slug(token)
        )
        return {
            "token": token,
            "id": str(curie) if curie else None,
            "label": str(label),
            "note": entry.get("note"),
        }
    return None


def _build_groupings_page_index(groupings_dir: Path) -> dict[str, str]:
    """Build a normalized name/stem -> grouping page filename index."""
    index: dict[str, str] = {}
    if not groupings_dir.exists():
        return index
    for grouping_path in sorted(groupings_dir.glob("*.yaml")):
        try:
            grouping = load_grouping(grouping_path) or {}
        except Exception:
            continue
        name = grouping.get("name") or grouping_path.stem
        page = f"{slugify(str(name))}.html"
        for candidate in (name, grouping_path.stem):
            key = _normalize_disorder_lookup(str(candidate) if candidate else None)
            if key:
                index[key] = page
    return index


def _resolve_project_entities(
    metadata: dict,
    *,
    by_name: dict[str, str],
    modules_dir: Path,
    groupings_by_name: dict[str, str],
) -> dict[str, list[dict]]:
    """Resolve frontmatter entity lists into render-ready records with hrefs.

    Disease/module/grouping slugs resolve to local page hrefs (relative to a
    project page in ``pages/projects/``); drugs/phenotypes resolve to external
    ontology browser URLs when an ``id`` CURIE is supplied. ``by_name`` and
    ``groupings_by_name`` are prebuilt page indexes so batch rendering avoids
    re-scanning the (large) disorder corpus per project.
    """
    resolved: dict[str, list[dict]] = {kind: [] for kind in _PROJECT_ENTITY_KINDS}
    for kind in _PROJECT_ENTITY_KINDS:
        for raw in metadata.get(kind, []) or []:
            entry = _coerce_entity_entry(raw)
            if entry is None:
                continue
            href: str | None = None
            local = False
            if kind == "diseases":
                href = _resolve_local_disorder_slug_href(
                    entry["token"], by_name, local_prefix="../disorders/"
                )
                local = href is not None
            elif kind == "modules":
                if (modules_dir / f"{entry['token']}.yaml").exists():
                    href = f"../modules/{entry['token']}.html"
                    local = True
            elif kind == "groupings":
                page = groupings_by_name.get(_normalize_disorder_lookup(entry["token"]))
                if page:
                    href = f"../groupings/{page}"
                    local = True
            if href is None and entry.get("id"):
                external = curie_to_url(entry["id"])
                if external:
                    href = external
            entry["href"] = href
            entry["local"] = local
            entry["unresolved"] = href is None
            resolved[kind].append(entry)
    return resolved


def _autolink_project_body(body: str, link_map: dict[str, tuple[str, str]]) -> str:
    """Wrap declared entity slug tokens in the markdown body with links.

    Only tokens declared in the project frontmatter (and resolving to a page)
    are linked, and only outside fenced/inline code and existing links.
    """
    if not link_map:
        return body

    tokens = sorted(link_map, key=len, reverse=True)
    # Boundaries reject word chars, existing-link/code delimiters, and a
    # trailing "." so filename references (e.g. Lynch_Syndrome.yaml) and anchor
    # paths are left untouched.
    pattern = re.compile(
        r"(?<![\w/\[`#.-])("
        + "|".join(re.escape(t) for t in tokens)
        + r")(?![\w`\]./-])"
    )

    def _sub(match: re.Match) -> str:
        href, label = link_map[match.group(1)]
        return f"[{label}]({href})"

    def _autolink_line(line: str) -> str:
        # Protect inline code spans from substitution.
        parts = re.split(r"(`[^`]*`)", line)
        for index, part in enumerate(parts):
            if part.startswith("`"):
                continue
            parts[index] = pattern.sub(_sub, part)
        return "".join(parts)

    out_lines: list[str] = []
    in_fence = False
    for line in body.split("\n"):
        stripped = line.lstrip()
        if stripped.startswith(("```", "~~~")):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        out_lines.append(line if in_fence else _autolink_line(line))
    return "\n".join(out_lines)


#: Path prefixes under ``docs/`` that MkDocs does not publish. Mirrors the
#: ``exclude_docs`` block in ``mkdocs.yml`` — keep the two in step. Links into
#: these resolve to a real repository file that has no published URL, so they
#: are rewritten to GitHub rather than to ``elements/``.
_DOCS_EXCLUDED_FROM_SITE = (
    "templates-linkml/",
    "elements/",
    "issues/",
    "todo/",
    "ntr/",
)

#: Matches an *inline* markdown link whose target is a repo-relative
#: ``../docs/`` path, capturing the path and any trailing ``#anchor``
#: separately. Titled, reference-style, and angle-bracket link forms are not
#: matched — no project file uses them for docs links today.
_PROJECT_DOCS_LINK_RE = re.compile(r"\]\(\.\./docs/([^)#\s]+)(#[^)\s]*)?\)")


def _project_docs_link_href(doc_rel: str, anchor: str, docs_dir: Path) -> str | None:
    """Map a ``docs/``-relative path to the URL a rendered project page should use.

    Project markdown links to documentation with repo-relative ``../docs/…``
    paths, which are correct when the file is read on GitHub but wrong once
    rendered to ``pages/projects/*.html`` — there, ``../docs/`` resolves to the
    nonexistent ``pages/docs/``. MkDocs publishes ``docs/`` into ``elements/``,
    and the project templates already reach the site root with ``../../``.

    Returns ``None`` when the link should be left exactly as written.
    """
    source = docs_dir / doc_rel
    if not source.is_file():
        # A genuinely broken source link. Leave it visibly broken rather than
        # silently rewriting it to a differently-broken URL.
        return None

    if doc_rel.startswith(_DOCS_EXCLUDED_FROM_SITE):
        # Real file, but excluded from the MkDocs build, so it has no published
        # URL. The repository copy is the only thing to point at. GitHub renders
        # markdown headings with the same slug style, so the anchor still works.
        return f"{_github_blob_url(Path('docs') / doc_rel)}{anchor}"

    if not doc_rel.endswith(".md"):
        # Non-markdown files are copied into the site verbatim.
        return f"../../elements/{doc_rel}{anchor}"

    # use_directory_urls (MkDocs default) publishes foo.md as foo/index.html,
    # foo/index.md as foo/, and the root index.md as the site root itself.
    stem = doc_rel.removesuffix(".md")
    stem = "" if stem == "index" else stem.removesuffix("/index")
    return f"../../elements/{f'{stem}/' if stem else ''}{anchor}"


def _rewrite_project_docs_links(body: str, docs_dir: Path) -> str:
    """Point ``../docs/`` links at their published URLs for the rendered page.

    See :func:`_project_docs_link_href`. Fenced code blocks are left alone so
    documentation *about* these paths is not rewritten.
    """

    def _sub(match: re.Match) -> str:
        href = _project_docs_link_href(match.group(1), match.group(2) or "", docs_dir)
        return match.group(0) if href is None else f"]({href})"

    out_lines: list[str] = []
    in_fence = False
    for line in body.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        out_lines.append(line if in_fence else _PROJECT_DOCS_LINK_RE.sub(_sub, line))
    return "\n".join(out_lines)


def _project_summary(
    md_path: Path,
    metadata: dict,
    body: str,
    entities: dict[str, list[dict]],
) -> dict:
    """Build the index-card summary for a single project."""
    title = (
        metadata.get("title")
        or _extract_display_title(body, md_path.stem)
        or _display_name_from_slug(md_path.stem)
    )
    status = str(metadata.get("status") or "").upper()
    counts = {kind: len(entities.get(kind, [])) for kind in _PROJECT_ENTITY_KINDS}
    return {
        "id": md_path.stem,
        "href": f"{md_path.stem}.html",
        "title": title,
        "description": metadata.get("description"),
        "status": status,
        "status_label": _PROJECT_STATUS_LABELS.get(status, status.title() or None),
        "tags": [str(tag) for tag in (metadata.get("tags") or [])],
        "nih_topics": _resolve_nih_topics(metadata),
        "counts": counts,
        "entity_total": sum(counts.values()),
    }


def _render_project_html(
    md_path: Path,
    metadata: dict,
    body: str,
    entities: dict[str, list[dict]],
    output_path: Path,
    template_path: Path | None,
) -> Path:
    """Render an already-parsed/resolved project to HTML and write it out.

    Split out so batch rendering can reuse the metadata/body/entities it has
    already computed instead of re-reading and re-resolving each file.
    """
    # Auto-link only entities that resolve to a page (local or external).
    link_map = {
        entry["token"]: (entry["href"], entry["label"])
        for kind in _PROJECT_ENTITY_KINDS
        for entry in entities[kind]
        if entry.get("href")
    }
    linked_body = _autolink_project_body(body, link_map)
    # docs/ is resolved from the project file itself (projects/X.md -> ../docs)
    # rather than the process CWD, so rendering works from any directory.
    linked_body = _rewrite_project_docs_links(
        linked_body, md_path.resolve().parent.parent / "docs"
    )

    md = markdown_lib.Markdown(
        extensions=["tables", "fenced_code", "toc", "sane_lists"]
    )
    body_html = md.convert(linked_body)

    summary = _project_summary(md_path, metadata, body, entities)

    if template_path is None:
        template_dir = Path(__file__).parent / "templates"
        template_name = "project.html.j2"
    else:
        template_dir = template_path.parent
        template_name = template_path.name

    env = _get_shared_env(str(template_dir))
    env.filters["curie_to_url"] = curie_to_url
    template = env.get_template(template_name)

    source_file = (
        "https://github.com/monarch-initiative/dismech/blob/main/"
        f"projects/{md_path.name}"
    )
    return render_page_to_file(
        template,
        output_path,
        project=summary,
        metadata=metadata,
        entities=entities,
        body_html=body_html,
        source_file=source_file,
    )


def render_project(
    md_path: Path,
    output_path: Path | None = None,
    template_path: Path | None = None,
    *,
    disorders_dir: Path = Path("kb/disorders"),
    modules_dir: Path = Path("kb/modules"),
    groupings_dir: Path = Path("kb/groupings"),
    by_name: dict[str, str] | None = None,
    groupings_by_name: dict[str, str] | None = None,
) -> Path:
    """Render a single curation-project markdown file to an HTML page.

    ``by_name`` (disorder page index) and ``groupings_by_name`` may be passed
    in by batch callers to avoid re-scanning the corpus for every project.
    """
    metadata, body = _split_front_matter(md_path.read_text())

    if by_name is None:
        _, by_name = _build_disorder_page_index(str(disorders_dir.resolve()))
    if groupings_by_name is None:
        groupings_by_name = _build_groupings_page_index(groupings_dir)

    entities = _resolve_project_entities(
        metadata,
        by_name=by_name,
        modules_dir=modules_dir,
        groupings_by_name=groupings_by_name,
    )

    if output_path is None:
        output_path = Path("pages/projects") / f"{md_path.stem}.html"
    else:
        output_path = Path(output_path)
    return _render_project_html(
        md_path, metadata, body, entities, output_path, template_path
    )


def render_project_index(
    projects: list[dict],
    output_path: Path = Path("pages/projects/index.html"),
) -> Path:
    """Render the curation-project index page."""
    template_dir = Path(__file__).parent / "templates"
    env = _get_shared_env(str(template_dir))
    template = env.get_template("project_index.html.j2")
    sorted_projects = sorted(
        projects, key=lambda project: str(project.get("title") or "").casefold()
    )
    all_tags = sorted({tag for project in projects for tag in project.get("tags", [])})
    return render_page_to_file(
        template,
        output_path,
        projects=sorted_projects,
        all_tags=all_tags,
    )


def render_all_projects(
    input_dir: Path = Path("projects"),
    output_dir: Path = Path("pages/projects"),
    template_path: Path | None = None,
    *,
    disorders_dir: Path = Path("kb/disorders"),
    modules_dir: Path = Path("kb/modules"),
    groupings_dir: Path = Path("kb/groupings"),
) -> list[Path]:
    """Render every top-level ``projects/*.md`` page plus the project index."""
    if not input_dir.exists():
        return []
    output_dir.mkdir(parents=True, exist_ok=True)

    # Build the (expensive) page indexes once and reuse for every project so the
    # disorder corpus is scanned a single time, and the index summaries resolve
    # groupings with the same index the per-project pages use.
    _, by_name = _build_disorder_page_index(str(disorders_dir.resolve()))
    groupings_by_name = _build_groupings_page_index(groupings_dir)

    output_files: list[Path] = []
    summaries: list[dict] = []
    for md_path in sorted(input_dir.glob("*.md")):
        # Parse and resolve once, then reuse for both the page and the index
        # summary (no second file read or entity resolution per project).
        metadata, body = _split_front_matter(md_path.read_text())
        entities = _resolve_project_entities(
            metadata,
            by_name=by_name,
            modules_dir=modules_dir,
            groupings_by_name=groupings_by_name,
        )
        output_path = _render_project_html(
            md_path,
            metadata,
            body,
            entities,
            output_dir / f"{md_path.stem}.html",
            template_path,
        )
        summaries.append(_project_summary(md_path, metadata, body, entities))
        output_files.append(output_path)
        print(f"Rendered project: {md_path.stem} -> {output_path}")

    index_path = render_project_index(summaries, output_dir / "index.html")
    output_files.append(index_path)
    print(f"Rendered project index -> {index_path}")
    return output_files


def _load_schema() -> dict:
    schema_path = Path(__file__).parent / "schema" / "dismech.yaml"
    try:
        return _fast_yaml_load(schema_path.read_text()) or {}
    except FileNotFoundError:
        return {}


@cache
def _get_oak_adapter(adapter_str: str):
    try:
        from oaklib import get_adapter
    except Exception:
        return None
    try:
        return get_adapter(adapter_str)
    except Exception:
        return None


def _compact_hierarchy_path(
    path: list[str | None], max_nodes: int = 6
) -> list[str | None]:
    if len(path) <= max_nodes:
        return path
    head = path[:2]
    tail = path[-3:]
    return head + [None] + tail


def _build_hierarchy_path(adapter, term_id: str, root_id: str) -> list[str | None]:
    path: list[str] = []
    current = term_id
    visited = set()
    while current and current not in visited:
        visited.add(current)
        path.append(current)
        if current == root_id:
            break
        try:
            parents = list(adapter.hierarchical_parents(current))
        except Exception:
            return []
        if not parents:
            break
        current = min(parents)
    return list(reversed(path))


@cache
def _resolve_hierarchy_path(prefix: str, term_id: str) -> tuple[tuple[str, str], ...]:
    """Return the root-to-term path as ``((curie, label), ...)``.

    Consults the committed `cache/<prefix>/hierarchy.csv` first and falls back to
    a live OAK walk on a miss. The result is memoised for the life of the
    process, which is what makes `render_all` cheap: one lookup per distinct
    CURIE rather than one per page that mentions it.

    An empty tuple means "no path available" and is cached too, so a term that
    OAK cannot resolve is not re-queried on every subsequent page.
    """
    cached = hierarchy_cache.lookup(prefix, term_id)
    if cached is not None:
        return cached

    hierarchy = STRICT_HIERARCHIES.get(prefix)
    if not hierarchy:
        return ()
    adapter = _get_oak_adapter(hierarchy["adapter"])
    if adapter is None:
        return ()
    path = _build_hierarchy_path(adapter, term_id, hierarchy["root"])
    if not path:
        return ()

    resolved = []
    for curie in path:
        try:
            label = adapter.label(curie) or curie
        except Exception:
            label = curie
        resolved.append((curie, label))
    return tuple(resolved)


def _augment_mapping_hierarchies(disorder: dict) -> None:
    mappings = disorder.get("mappings") or {}
    for mapping_list in mappings.values():
        if not isinstance(mapping_list, list):
            continue
        for mapping in mapping_list:
            if not isinstance(mapping, dict):
                continue
            term = mapping.get("term") or {}
            term_id = term.get("id")
            if not term_id or ":" not in term_id:
                continue
            prefix = term_id.split(":", 1)[0]
            if prefix not in STRICT_HIERARCHIES:
                continue
            resolved = _resolve_hierarchy_path(prefix, term_id)
            if not resolved:
                continue
            labels = dict(resolved)
            compacted = _compact_hierarchy_path([curie for curie, _ in resolved])
            labeled_path = []
            for curie in compacted:
                if curie is None:
                    labeled_path.append({"label": "...", "is_ellipsis": True})
                    continue
                labeled_path.append({"id": curie, "label": labels.get(curie, curie)})
            mapping["hierarchy_path"] = labeled_path


def _load_classification_enums() -> dict:
    classification_dir = Path(__file__).parent / "schema" / "classifications"
    enums: dict = {}
    if not classification_dir.exists():
        return enums
    for path in sorted(classification_dir.glob("*.yaml")):
        data = _fast_yaml_load(path.read_text()) or {}
        source_meta = {
            "source_id": data.get("id"),
            "source_name": data.get("name"),
            "title": data.get("title"),
            "description": data.get("description"),
        }
        for enum_name, enum_def in (data.get("enums") or {}).items():
            enums[enum_name] = {
                "definition": enum_def or {},
                **source_meta,
            }
    return enums


def _classification_display_spec(schema: dict | None = None) -> list[dict]:
    """Ordered display spec for the disorder page's Classifications card.

    Derived from ``DiseaseClassifications`` in the schema rather than hardcoded
    in the template, so a newly added classification slot renders without a
    template edit — the previous hardcoded list had silently drifted, leaving
    ICIMD, ISDS and NIH assignments curated but invisible.

    Labels come from each slot's LinkML ``title``. Slots that declare a
    ``slot_group`` are nested under that group, which is the one job LinkML
    slot groups are actually for ("slot groups do not change the semantics of a
    model but are a useful way of visually grouping related slots").
    """
    if schema is None:
        # Called once per rendered page; _load_schema re-parses ~270KB of YAML
        # (~61 ms), which is ~90 s over a full build, so memoize the derived
        # spec rather than the schema. Treat the result as read-only.
        return _default_classification_display_spec()
    slots = schema.get("slots") or {}
    classifications = (schema.get("classes") or {}).get("DiseaseClassifications") or {}

    def label_for(slot_name: str) -> str:
        slot_def = slots.get(slot_name) or {}
        return slot_def.get("title") or slot_name.replace("_", " ").title()

    spec: list[dict] = []
    group_index: dict[str, dict] = {}
    for slot_name in classifications.get("slots") or []:
        entry = {"slot": slot_name, "label": label_for(slot_name)}
        group_name = (slots.get(slot_name) or {}).get("slot_group")
        if not group_name:
            spec.append({"label": entry["label"], "members": [entry]})
            continue
        group = group_index.get(group_name)
        if group is None:
            group = {"label": label_for(group_name), "members": []}
            group_index[group_name] = group
            spec.append(group)
        group["members"].append(entry)
    return spec


@cache
def _default_classification_display_spec() -> list[dict]:
    """Memoized spec for the committed schema. Read-only; do not mutate."""
    return _classification_display_spec(_load_schema())


def _collect_exposure_classifications(disorder: dict) -> dict[str, list]:
    """Flatten ``environmental[].exposure_classifications`` into one dict.

    Exposure/agent classifications (IARC group, GHS class, route, …) hang off
    each ``environmental`` entry rather than off the disease, so they need
    gathering before they can go through the same slot-to-enum lookup as the
    disease-level ``classifications`` block. Several environmental entries on
    one disorder may carry the same slot, so values accumulate into a list.
    """
    collected: dict[str, list] = {}
    for entry in disorder.get("environmental") or []:
        if not isinstance(entry, dict):
            continue
        for slot_name, value in (entry.get("exposure_classifications") or {}).items():
            if value is None:
                continue
            items = value if isinstance(value, list) else [value]
            collected.setdefault(slot_name, []).extend(items)
    return collected


def _assignment_class_to_enum(schema: dict) -> dict[str, str]:
    mapping: dict[str, str] = {}
    classes = schema.get("classes") or {}
    for class_name, class_def in classes.items():
        slot_usage = class_def.get("slot_usage") or {}
        classification_usage = slot_usage.get("classification_value") or {}
        enum_name = classification_usage.get("range")
        if enum_name:
            mapping[class_name] = enum_name
    return mapping


def _classification_slot_to_enum(
    schema: dict, assignment_to_enum: dict[str, str]
) -> dict[str, str]:
    mapping: dict[str, str] = {}
    slots = schema.get("slots") or {}
    for slot_name, slot_def in slots.items():
        range_name = slot_def.get("range")
        if range_name in assignment_to_enum:
            mapping[slot_name] = assignment_to_enum[range_name]
    return mapping


_QUOTE_ROLE_PREAMBLE = "Where this quote sits in the cited paper's argument. "


@cache
def _quote_role_descriptions() -> dict[str, str]:
    """QuoteRoleEnum value -> its schema `description`, for badge hover text."""
    values = ((_load_schema().get("enums") or {}).get("QuoteRoleEnum") or {}).get(
        "permissible_values"
    ) or {}
    return {
        key: " ".join(str((meta or {}).get("description") or "").split())
        for key, meta in values.items()
    }


def quote_role_tooltip(value: str | None) -> str:
    """Hover text for a `quote_role` badge; the bare value if the enum is absent."""
    if not value:
        return ""
    description = _quote_role_descriptions().get(value)
    if not description:
        return str(value)
    return _QUOTE_ROLE_PREAMBLE + description


# Page labels for enums whose schema `title` cannot be the page label. A title on
# a value with a `meaning` must equal the ontology's label (`just
# validate-terms-schema`), and NCIT's "Single Photon Emission Computed Tomography"
# or "Therapeutic Procedure" is not how a pill should read. Acronyms stay acronyms
# here, and `enum_tooltip` spells them out. Everything else takes its label from
# the schema.
_ENUM_LABEL_OVERRIDES: dict[str, dict[str, str]] = {
    "ImagingModalityEnum": {
        "MRI": "MRI",
        "FUNCTIONAL_MRI": "Functional MRI",
        "CT": "CT",
        "MICRO_CT": "Micro-CT",
        "PET": "PET",
        "SPECT": "SPECT",
        "ULTRASOUND": "Ultrasound",
        "XRAY": "X-ray",
        "MAMMOGRAPHY": "Mammography",
        "ANGIOGRAPHY": "Angiography",
        "OCT": "OCT",
        "OTHER": "Other",
    },
    "RegulatoryVariantCategoryEnum": {
        "LOE": "LOE",
        "mLOE": "mLOE",
        "GOE": "GOE",
        "LOF": "LOF",
        "GOF": "GOF",
        "DN": "DN",
    },
    "MedicalActionCategoryEnum": {
        "THERAPEUTIC": "Therapeutic",
        "DIAGNOSTIC": "Diagnostic",
        "SCREENING": "Screening",
        "MONITORING": "Monitoring",
        "COUNSELING_INFORMATIONAL": "Counseling / Informational",
    },
}


@cache
def _enum_permissible_values(enum_name: str) -> dict:
    """One enum's permissible values from the schema, or {} if it is absent."""
    enum_def = (_load_schema().get("enums") or {}).get(enum_name) or {}
    return enum_def.get("permissible_values") or {}


def enum_label(value: object, enum_name: str) -> str:
    """Display label for an enum value, keeping the casing the schema gives it.

    An unrecognized value still renders, because hiding it would hide a curation
    error behind a page that looks fine. It is only tidied, never title-cased.
    """
    if value is None or value == "":
        return ""
    key = str(value)
    override = _ENUM_LABEL_OVERRIDES.get(enum_name, {}).get(key)
    if override:
        return override
    meta = _enum_permissible_values(enum_name).get(key)
    title = meta.get("title") if isinstance(meta, dict) else None
    if title:
        return str(title)
    text = key.replace("_", " ")
    return text.capitalize() if text.isupper() else text


def enum_tooltip(value: object, enum_name: str) -> str:
    """Hover text for an enum pill, or empty for a value the schema does not have.

    A pill shortened from its schema title spells that title out (`MRI` shows
    "Magnetic Resonance Imaging"). Any other pill already reads as its title, so
    it shows the value's `description`.
    """
    key = str(value)
    meta = _enum_permissible_values(enum_name).get(key)
    if not isinstance(meta, dict):
        return ""
    title = meta.get("title")
    override = _ENUM_LABEL_OVERRIDES.get(enum_name, {}).get(key)
    if title and override and override != title:
        return str(title)
    return _collapse_whitespace(meta.get("description"))


def _find_enum_for_value(value: str, enums: dict) -> str | None:
    for enum_name, enum_info in enums.items():
        enum_def = enum_info.get("definition") or {}
        if value in (enum_def.get("permissible_values") or {}):
            return enum_name
    return None


def _build_enum_tree(enum_def: dict) -> tuple[list[dict], dict[str, dict]]:
    values = enum_def.get("permissible_values") or {}
    nodes: dict[str, dict] = {}
    for value, meta in values.items():
        nodes[value] = {
            "name": value,
            "title": meta.get("title"),
            "description": meta.get("description"),
            "meaning": meta.get("meaning"),
            "children": [],
            "disorders": [],
            "parent_ids": [],
        }
    for value, meta in values.items():
        parents = meta.get("is_a")
        if isinstance(parents, str):
            parents = [parents]
        elif not parents:
            parents = []
        for parent in parents:
            if parent in nodes:
                nodes[parent]["children"].append(nodes[value])
                nodes[value]["parent_ids"].append(parent)
    roots = [node for node in nodes.values() if not node["parent_ids"]]
    return roots, nodes


def _build_classification_summary(
    enum_name: str,
    enum_info: dict,
    disorders_by_value: dict[str, list[dict]],
) -> dict:
    """Build a compact card payload for the classification index page."""
    unique_disorders = {
        disorder.get("slug"): disorder
        for disorder_list in (disorders_by_value or {}).values()
        for disorder in disorder_list
        if isinstance(disorder, dict) and disorder.get("slug")
    }
    return {
        "enum_name": enum_name,
        "title": enum_info.get("title") or enum_name,
        "description": enum_info.get("description") or "",
        "href": f"{slugify(enum_name)}.html",
        "disorder_count": len(unique_disorders),
    }


def render_classification_index(
    classifications: list[dict],
    output_path: Path = Path("pages/classifications/index.html"),
) -> Path:
    """Render the classification landing page."""
    template_dir = Path(__file__).parent / "templates"
    env = _get_shared_env(str(template_dir))
    template = env.get_template("classification_index.html.j2")

    return render_page_to_file(
        template,
        output_path,
        classifications=sorted(
            classifications,
            key=lambda classification: str(
                classification.get("title") or classification.get("enum_name") or ""
            ).casefold(),
        ),
    )


def render_classification_pages(
    input_dir: Path = Path("kb/disorders"),
    output_dir: Path = Path("pages/classifications"),
    template_path: Path | None = None,
) -> list[Path]:
    enums = _load_classification_enums()
    if not enums:
        return []

    schema = _load_schema()
    assignment_to_enum = _assignment_class_to_enum(schema)
    slot_to_enum = _classification_slot_to_enum(schema, assignment_to_enum)

    disorders: list[dict] = []
    for yaml_path in sorted(input_dir.glob("*.yaml")):
        if yaml_path.name.endswith(".history.yaml"):
            continue
        disorder = load_disorder_shared(yaml_path) or {}
        name = disorder.get("name") or yaml_path.stem
        disorders.append(
            {
                "name": name,
                "slug": slugify(name),
                "classifications": disorder.get("classifications") or {},
                "exposure_classifications": _collect_exposure_classifications(disorder),
            }
        )

    disorders_by_enum_value: dict[str, dict[str, list[dict]]] = {
        name: {} for name in enums
    }
    for disorder in disorders:
        classifications = {
            **(disorder.get("classifications") or {}),
            **(disorder.get("exposure_classifications") or {}),
        }
        for slot_name, entry in classifications.items():
            if entry is None:
                continue
            entries = entry if isinstance(entry, list) else [entry]
            for item in entries:
                if isinstance(item, dict):
                    value = item.get("classification_value")
                else:
                    value = item
                if not value:
                    continue
                enum_name = slot_to_enum.get(slot_name) or _find_enum_for_value(
                    value, enums
                )
                if not enum_name:
                    continue
                disorders_by_enum_value.setdefault(enum_name, {}).setdefault(
                    value, []
                ).append(
                    {
                        "name": disorder["name"],
                        "slug": disorder["slug"],
                    }
                )

    if template_path is None:
        template_dir = Path(__file__).parent / "templates"
        template_name = "classification.html.j2"
    else:
        template_dir = template_path.parent
        template_name = template_path.name

    env = _get_shared_env(str(template_dir))
    env.filters["curie_to_url"] = curie_to_url
    env.filters["dismech_page_url"] = _build_dismech_page_url_filter(
        input_dir,
        local_prefix="../disorders/",
    )
    env.filters["has_local_disorder_page"] = _build_has_local_disorder_filter(
        input_dir,
    )
    template = env.get_template(template_name)

    output_dir.mkdir(parents=True, exist_ok=True)

    output_paths: list[Path] = []
    classification_summaries: list[dict] = []
    for enum_name, enum_info in enums.items():
        enum_def = enum_info.get("definition") or {}
        roots, nodes = _build_enum_tree(enum_def)
        for value, disorder_list in (
            disorders_by_enum_value.get(enum_name) or {}
        ).items():
            if value in nodes:
                nodes[value]["disorders"] = sorted(
                    disorder_list, key=lambda d: d["name"]
                )
        for node in nodes.values():
            node["is_leaf"] = len(node["children"]) == 0

        output_path = output_dir / f"{slugify(enum_name)}.html"
        render_page_to_file(
            template,
            output_path,
            enum_name=enum_name,
            enum_description=enum_def.get("description"),
            classification_title=enum_info.get("title"),
            classification_description=enum_info.get("description"),
            classification_id=enum_info.get("source_id"),
            roots=roots,
        )
        output_paths.append(output_path)
        classification_summaries.append(
            _build_classification_summary(
                enum_name,
                enum_info,
                disorders_by_enum_value.get(enum_name) or {},
            )
        )

    index_path = render_classification_index(
        classification_summaries,
        output_dir / "index.html",
    )
    output_paths.append(index_path)

    return output_paths


def render_all_disorders(
    input_dir: Path = Path("kb/disorders"),
    output_dir: Path = Path("pages/disorders"),
    template_path: Path | None = None,
    only: set[Path] | None = None,
    render_research: bool = True,
) -> list[Path]:
    """
    Render disorder YAML files to HTML pages.

    Args:
        input_dir: Directory containing disorder YAML files
        output_dir: Directory for output HTML files
        template_path: Optional custom template path
        only: If given, render individual disorder pages only for these disorder
            YAML paths (incremental mode); the disorder-dependent aggregate/index
            pages (comorbidities, modules, classification pages) are rendered
            regardless, so a page that lists disorders stays current. ``None``
            renders every disorder (full build).
        render_research: Whether to (re)render the research index and its
            per-report pages. This pass is expensive and essentially independent
            of disorder edits, so incremental builds skip it unless a research
            report actually changed; the daily full-rebuild backstop keeps the
            research index's disorder cross-links fresh.

    Returns:
        List of generated HTML file paths
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    render_all_comorbidities()
    render_all_modules(disorders_dir=input_dir)
    # One page per models/<model_id>/ folder (#13123). Cheap -- a handful of
    # models and one walk the parse cache has usually already paid for -- so it
    # runs on incremental builds too, like the module pages.
    render_all_model_pages(disorders_dir=input_dir)
    if render_research:
        render_research_index_page(disorders_dir=input_dir)

    yaml_files = [
        path
        for path in sorted(input_dir.glob("*.yaml"))
        if not path.name.endswith(".history.yaml")
    ]
    if only is not None:
        only_resolved = {path.resolve() for path in only}
        yaml_files = [path for path in yaml_files if path.resolve() in only_resolved]
    output_files = []

    # Each disorder should have a name,
    # but if not, we'll use the filename as a fallback
    for yaml_path in yaml_files:
        disorder = load_disorder_shared(yaml_path)
        disorder_name = disorder.get("name") or yaml_path.stem
        output_path = output_dir / f"{slugify(disorder_name)}.html"

        render_disorder(yaml_path, output_path, template_path)
        output_files.append(output_path)
        print(f"Rendered: {disorder_name} -> {output_path}")

    render_classification_pages(input_dir=input_dir)

    if only is None:
        # Full build only: the rendered set is authoritative, so drop pages left
        # behind by renamed/deleted entries (issue #7426).
        _prune_orphan_pages(output_dir, output_files, label="disorder")

    scope = "changed" if only is not None else "all"
    print(
        f"\nGenerated {len(output_files)} disorder HTML pages ({scope}) in {output_dir}"
    )
    return output_files


def main():
    """CLI entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Render disorder, comorbidity, and module pages"
    )
    parser.add_argument("path", nargs="?", help="Single YAML file or directory")
    parser.add_argument("--all", "-a", action="store_true", help="Render all disorders")
    parser.add_argument(
        "--comorbidity", action="store_true", help="Render comorbidity page(s)"
    )
    parser.add_argument("--module", action="store_true", help="Render module page(s)")
    parser.add_argument(
        "--grouping", action="store_true", help="Render grouping page(s)"
    )
    parser.add_argument("--research", action="store_true", help="Render research index")
    parser.add_argument(
        "--provider-docs",
        action="store_true",
        help="Regenerate the deep-research provider table in details/index.html",
    )
    parser.add_argument(
        "--project", action="store_true", help="Render curation-project page(s)"
    )
    parser.add_argument("--output", "-o", help="Output path (file or directory)")
    parser.add_argument("--template", "-t", help="Custom template path")
    parser.add_argument(
        "--changed",
        nargs="*",
        metavar="FILE",
        help=(
            "Incremental build: render individual disorder pages only for these "
            "changed kb/disorders/*.yaml files. The aggregate/index pages "
            "(comorbidities, modules, research index, classification pages) are "
            "always regenerated, so changed comorbidity/module/research files are "
            "picked up too. Use only when no global input (template, render.py, "
            "schema, styles) changed — those require a full --all build."
        ),
    )
    parser.add_argument(
        "--changed-from",
        metavar="FILE",
        help=(
            "Like --changed, but read the newline-delimited changed paths from "
            "FILE. Robust to any characters in filenames; used by the "
            "generate-pages workflow's incremental build."
        ),
    )

    args = parser.parse_args()

    template_path = Path(args.template) if args.template else None

    changed_values = args.changed
    if args.changed_from is not None:
        changed_file = Path(args.changed_from)
        changed_values = (
            [
                line.strip()
                for line in changed_file.read_text().splitlines()
                if line.strip()
            ]
            if changed_file.exists()
            else []
        )

    if changed_values is not None:
        disorders_dir = Path("kb/disorders")
        disorders_root = disorders_dir.resolve()
        research_root = Path("research").resolve()
        changed_paths = [Path(p) for p in changed_values]
        only = {
            path
            for path in changed_paths
            if path.resolve().parent == disorders_root
            and path.name.endswith(".yaml")
            and not path.name.endswith(".history.yaml")
        }
        # The research pass is expensive and disorder-independent; only run it
        # when a research report actually changed.
        research_changed = any(
            path.resolve().parent == research_root and path.name.endswith(".md")
            for path in changed_paths
        )
        render_all_disorders(
            input_dir=disorders_dir, only=only, render_research=research_changed
        )
        return

    if args.comorbidity:
        if args.path is None:
            raise SystemExit("Error: --comorbidity requires a file or directory path")
        input_path = Path(args.path)
        if input_path.is_dir():
            output_dir = (
                Path(args.output) if args.output else Path("pages/comorbidities")
            )
            render_all_comorbidities(input_path, output_dir, template_path)
        else:
            output_path = Path(args.output) if args.output else None
            result = render_comorbidity(input_path, output_path, template_path)
            print(f"Generated: {result}")
        return

    if args.module:
        if args.path is None:
            raise SystemExit("Error: --module requires a file or directory path")
        input_path = Path(args.path)
        if input_path.is_dir():
            output_dir = Path(args.output) if args.output else Path("pages/modules")
            render_all_modules(input_path, output_dir, template_path)
        else:
            output_path = Path(args.output) if args.output else None
            result = render_module(input_path, output_path, template_path)
            print(f"Generated: {result}")
        return

    if args.grouping:
        if args.path is None:
            raise SystemExit("Error: --grouping requires a file or directory path")
        input_path = Path(args.path)
        if input_path.is_dir():
            output_dir = Path(args.output) if args.output else Path("pages/groupings")
            render_all_groupings(input_path, output_dir, template_path)
        else:
            output_path = Path(args.output) if args.output else None
            result = render_grouping(input_path, output_path, template_path)
            print(f"Generated: {result}")
        return

    if args.project:
        input_path = Path(args.path) if args.path else Path("projects")
        if input_path.is_dir():
            output_dir = Path(args.output) if args.output else Path("pages/projects")
            render_all_projects(input_path, output_dir, template_path)
        else:
            output_path = Path(args.output) if args.output else None
            result = render_project(input_path, output_path, template_path)
            print(f"Generated: {result}")
        return

    if args.provider_docs:
        details_path = (
            Path(args.path)
            if args.path
            else (Path(args.output) if args.output else Path("details/index.html"))
        )
        result = update_details_provider_docs(details_path)
        print(f"Updated provider docs: {result}")
        return

    if args.research:
        research_dir = Path(args.path) if args.path else Path("research")
        output_path = (
            Path(args.output) if args.output else Path("pages/research/index.html")
        )
        result = render_research_index_page(
            research_dir=research_dir,
            disorders_dir=Path("kb/disorders"),
            output_path=output_path,
        )
        print(f"Generated: {result}")
        return

    if args.all or args.path is None:
        input_dir = Path(args.path) if args.path else Path("kb/disorders")
        output_dir = Path(args.output) if args.output else Path("pages/disorders")
        render_all_disorders(input_dir, output_dir, template_path)
    else:
        yaml_path = Path(args.path)
        output_path = Path(args.output) if args.output else None
        result = render_disorder(yaml_path, output_path, template_path)
        print(f"Generated: {result}")


if __name__ == "__main__":
    main()
