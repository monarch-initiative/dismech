"""Structural linting and membership evaluation for disease groupings.

A grouping (``kb/groupings/*.yaml``, validating against the ``Grouping`` class)
carries one or more ``membership_criteria`` blocks. Each block holds an optional
nested boolean ``logic`` expression built from ``LogicalCriterion`` nodes, plus a
``criteria_semantics`` marker recording the OWL-style direction relating the
criteria to membership:

- ``NECESSARY``   (member => criteria): audit listed members for violations.
- ``SUFFICIENT``  (criteria => member): classify non-members as candidates.
- ``NECESSARY_AND_SUFFICIENT`` (member <=> criteria): both.

This module provides two tiers of tooling:

1. **Structural lint** (:func:`lint_criterion`) — classifies every node as a
   BRANCH or LEAF and checks well-formedness (operator<->operands,
   predicate<->payload, ``NOT`` arity). This is cheap, deterministic, and is
   enforced as a hard check in the test suite.

2. **Membership evaluation** (:func:`evaluate_grouping`) — three-valued
   evaluation of a criteria expression against a member's parsed disease entry,
   returning SATISFIED / NOT_SATISFIED / UNKNOWN per leaf and per branch.
   Term-valued leaves (HP, GO) are evaluated over the ontology's subsumption
   closure, so a member annotated with a descendant of the criterion term
   satisfies it (see :func:`term_closure`). The closure is read from the
   committed ``cache/closure/<prefix>.csv`` files first; a criterion term with
   no cached closure evaluates to UNKNOWN rather than being downgraded to an
   exact match, because an exact match against a parent-level criterion term
   is a *different* criterion and reports false contradictions. This is
   advisory: criteria are often aspirational (a member may not yet declare a
   ``conforms_to`` edge the criteria require), so the CLI reports rather than
   gates unless ``--strict`` is given.

   A phenotype the entry records as *absent* is not a phenotype the entry
   has. ``frequency: EXCLUDED`` on the phenotype record and ``modifier: ABSENT``
   on its descriptor both say the feature was looked for and is not part of
   the disease, so :func:`extract_disease_facts` leaves such records out of
   the phenotype facts rather than letting an exclusion satisfy a
   ``HAS_PHENOTYPE`` leaf. The case that found this was
   ``Mucopolysaccharidosis type X``, which records ``Dysostosis multiplex`` as
   EXCLUDED precisely because the Mucopolysaccharidoses criterion names it.

   A NOT_SATISFIED result for a listed member under NECESSARY criteria is
   reported as such, without interpretation. It is a contradiction between two
   curated assertions — "D is a member of G" and "members of G satisfy C" — and
   resolving it may mean annotating the entry, loosening the criteria, or
   dropping the member. The tooling surfaces it; the curator decides which.

   Dropping it is no answer when a SUFFICIENT block also makes D a member. Then
   the criteria contradict each other and no member list satisfies them, so
   :func:`find_criteria_conflicts` reports D separately, listed or not.

   ``CONFORMS_TO_MODULE`` is deliberately matched on the module **stem** only,
   even though most criteria name a ``#Node`` anchor. Honouring the anchor as a
   verdict would flip live results, and some of those flips are criteria bugs
   rather than curation gaps, so the anchor is reported as an **advisory**
   instead: :attr:`MemberEvaluation.anchor_misses` lists the criteria whose
   member conforms to the named module but not at the named node. Advisories
   never change ``result`` and never gate. See issue #9403.

3. **Overlap reporting** (:func:`compute_grouping_overlaps`) — all-vs-all
   comparison of grouping disease-member sets, expanding nested ``GROUPING``
   members to concrete disease entries.

4. **Nesting reporting** (:func:`compute_nesting_report`) — the declared
   grouping-of-grouping forest (``member_type: GROUPING`` members) next to the
   *undeclared* containments: pairs where every expanded disease member of one
   grouping is also a member of another and no declared nesting connects them. A
   containment is a lead, not a ruling — two groupings can deliberately cut the
   same diseases along different axes (a shared organelle versus a shared
   malformation), and the report says so rather than gating.
"""

from __future__ import annotations

import argparse
import csv
import glob
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from enum import Enum
from functools import cache
from pathlib import Path
from typing import Any

from dismech.conformance import iter_conforms_to, module_stem
from dismech.repo_root import LazyRepoPaths
from dismech.yaml_io import safe_load

# Resolved from the working directory when read, not from this file's location,
# so a worktree sharing the primary checkout's virtualenv checks and writes its
# own tree (#15109). OAK_CONFIG_PATH and CLOSURE_CACHE_DIR are declared here
# too and described further down, beside the closure code that reads them.
_PATHS = LazyRepoPaths(
    __name__,
    ROOT_DIR=lambda root: root,
    DISORDERS_DIR=lambda root: root / "kb" / "disorders",
    MODULES_DIR=lambda root: root / "kb" / "modules",
    GROUPINGS_DIR=lambda root: root / "kb" / "groupings",
    OAK_CONFIG_PATH=lambda root: root / "conf" / "oak_config.yaml",
    CLOSURE_CACHE_DIR=lambda root: root / "cache" / "closure",
)
__getattr__ = _PATHS.module_getattr

BRANCH_OPERATORS = {"AND", "OR", "NOT"}

# Free-text nosology slots folded into a disease's classification tags,
# alongside the structured `classifications:` block. Shared so the advisory in
# lint_criterion_advisories() names exactly the slots _classification_tags()
# reads, and the two cannot drift apart.
FREE_TEXT_TAG_SLOTS = ("parents", "categories")

# Map each leaf predicate to the payload slot(s) it requires. ``None`` means the
# constraint is carried in free text (``description``) and has no structured
# payload to evaluate.
#
# HAS_INHERITANCE is listed as ``None`` because its payload is OPTIONAL, not
# absent: a leaf carrying an ``inheritance_term`` is evaluated against the
# member's curated inheritance blocks, while a leaf carrying only a
# ``description`` (e.g. "hereditary, i.e. germline rather than acquired", which
# no single HPO term names) stays free text and evaluates to UNKNOWN. Requiring
# the payload here would invalidate the latter, which is a legitimate use.
PREDICATE_PAYLOAD = {
    "HAS_PHENOTYPE": "phenotype_term",
    "HAS_GENE": "gene",
    "CONFORMS_TO_MODULE": "module",
    "HAS_BIOLOGICAL_PROCESS": "biological_processes",
    "HAS_MOLECULAR_FUNCTION": "molecular_functions",
    "HAS_CLASSIFICATION": "classification",
    "HAS_INHERITANCE": None,
    "HAS_MAPPING": None,
    "OTHER": None,
}

# Frequency bands, strongest first. Used for ``min_frequency`` (">=") checks.
FREQUENCY_ORDER = [
    "OBLIGATE",
    "VERY_FREQUENT",
    "FREQUENT",
    "OCCASIONAL",
    "VERY_RARE",
]
FREQUENCY_RANK = {name: i for i, name in enumerate(FREQUENCY_ORDER)}


class NodeKind(str, Enum):
    BRANCH = "BRANCH"
    LEAF = "LEAF"
    INVALID = "INVALID"


class Satisfaction(str, Enum):
    SATISFIED = "SATISFIED"
    NOT_SATISFIED = "NOT_SATISFIED"
    UNKNOWN = "UNKNOWN"

    def negate(self) -> Satisfaction:
        if self is Satisfaction.SATISFIED:
            return Satisfaction.NOT_SATISFIED
        if self is Satisfaction.NOT_SATISFIED:
            return Satisfaction.SATISFIED
        return Satisfaction.UNKNOWN


# --------------------------------------------------------------------------- #
# Node classification + structural lint (Tier 1)
# --------------------------------------------------------------------------- #


def classify_node(node: Any) -> NodeKind:
    """Classify a LogicalCriterion node as a BRANCH, LEAF, or INVALID.

    A BRANCH sets ``operator``; a LEAF sets ``criterion_predicate``. A node that
    sets both, or neither, is INVALID.
    """
    if not isinstance(node, dict):
        return NodeKind.INVALID
    has_operator = node.get("operator") is not None
    has_predicate = node.get("criterion_predicate") is not None
    if has_operator and not has_predicate:
        return NodeKind.BRANCH
    if has_predicate and not has_operator:
        return NodeKind.LEAF
    return NodeKind.INVALID


def lint_criterion(node: Any, path: str = "logic") -> list[str]:
    """Return a list of structural errors for a (possibly nested) expression.

    An empty list means the expression is well-formed.
    """
    errors: list[str] = []
    if node is None:
        return errors  # logic is optional
    if not isinstance(node, dict):
        return [f"{path}: node is not a mapping ({type(node).__name__})"]

    kind = classify_node(node)
    if kind is NodeKind.INVALID:
        if node.get("operator") and node.get("criterion_predicate"):
            errors.append(f"{path}: node sets both operator and criterion_predicate")
        else:
            errors.append(f"{path}: node sets neither operator nor criterion_predicate")
        return errors

    if kind is NodeKind.BRANCH:
        operator = node["operator"]
        if operator not in BRANCH_OPERATORS:
            errors.append(f"{path}: unknown operator {operator!r}")
        if node.get("negated"):
            # Read on leaves only, so here it would be ignored.
            errors.append(f"{path}: negated on a branch; use a NOT operator instead")
        operands = node.get("operands") or []
        if not operands:
            errors.append(f"{path}: branch node {operator!r} has no operands")
        if node.get("operands") is not None and not isinstance(node["operands"], list):
            errors.append(f"{path}: operands must be a list")
            operands = []
        for i, child in enumerate(operands):
            errors.extend(lint_criterion(child, f"{path}.operands[{i}]"))
    else:  # LEAF
        predicate = node["criterion_predicate"]
        if predicate not in PREDICATE_PAYLOAD:
            errors.append(f"{path}: unknown criterion_predicate {predicate!r}")
        else:
            required = PREDICATE_PAYLOAD[predicate]
            if required and node.get(required) is None:
                errors.append(f"{path}: predicate {predicate} requires '{required}'")
        if node.get("operands"):
            errors.append(f"{path}: leaf node must not have operands")
    return errors


def lint_criterion_advisories(
    node: Any, path: str = "logic", negated_context: bool = False
) -> list[str]:
    """Return non-gating style advisories for a criteria expression.

    Distinct from :func:`lint_criterion`, whose findings are structural errors
    and gate CI. These are conventions worth steering toward but which existing
    curated groupings legitimately do not follow, so flagging them as errors
    would turn correct files red.

    Currently one advisory: a positive ``HAS_CLASSIFICATION`` leaf whose value
    carries no ``<slot>:`` prefix. ``_classification_tags()`` also emits
    bare-value tags and folds in the free-text ``parents:``/``categories:``
    slots, so a bare value matches a tag in *any* slot -- fine when the tag is
    unique KB-wide (as for ``RASopathy``), but a latent false positive when two
    nosology schemes share a string. The keyed form pins the slot.

    Negated leaves are deliberately exempt. For an exclusion the slot-agnostic
    reading is the *stronger* one -- "not classified there, whichever slot says
    so" -- and keying it would narrow the exclusion, admitting a member tagged
    under a different slot. Advising the keyed form there would be backwards.

    The schema offers two ways to negate, and the exemption covers both: a leaf
    marked ``negated: true``, and a leaf sitting under an ``operator: NOT``
    branch. ``negated_context`` carries the second down the recursion, flipping
    at each NOT so a doubly-negated leaf is treated as positive again. No KB
    grouping uses the NOT-operator form today, so this closes a latent
    inconsistency rather than a live false positive.
    """
    advisories: list[str] = []
    if not isinstance(node, dict):
        return advisories
    excluded = bool(node.get("negated")) ^ negated_context
    if (
        classify_node(node) is NodeKind.LEAF
        and node.get("criterion_predicate") == "HAS_CLASSIFICATION"
        and not excluded
    ):
        value = node.get("classification")
        if isinstance(value, str) and ":" not in value:
            # Name the slots the extractor actually reads, so the advice is
            # actionable without the curator going to look them up. The
            # structured `classifications:` keys vary per entry, so those are
            # described rather than enumerated.
            slots = " or ".join(f"'{slot}:{value}'" for slot in FREE_TEXT_TAG_SLOTS)
            advisories.append(
                f"{path}: HAS_CLASSIFICATION {value!r} is unkeyed, so it matches "
                f"that tag in any slot; prefer {slots}, or "
                f"'<classifications-key>:{value}' (e.g. "
                f"'iuis_category:{value}'), to pin which slot it reads"
            )
    child_context = negated_context ^ (node.get("operator") == "NOT")
    for i, child in enumerate(node.get("operands", []) or []):
        advisories.extend(
            lint_criterion_advisories(child, f"{path}.operands[{i}]", child_context)
        )
    return advisories


def iter_nodes(node: Any) -> Iterable[dict]:
    """Yield every node in a (possibly nested) criteria expression."""
    if not isinstance(node, dict):
        return
    yield node
    for child in node.get("operands", []) or []:
        yield from iter_nodes(child)


def iter_leaves(grouping: dict) -> Iterable[tuple[str, dict]]:
    """Yield ``(path, leaf)`` for every leaf across a grouping's criteria."""
    for ci, criteria in enumerate(grouping.get("membership_criteria", []) or []):
        for node in iter_nodes(criteria.get("logic")):
            if classify_node(node) is NodeKind.LEAF:
                yield f"membership_criteria[{ci}].logic", node


def _split_module_ref(ref: Any) -> tuple[str, str] | None:
    """``"stem#Node Name"`` -> ``("stem", "Node Name")``; anchor may be empty."""
    if isinstance(ref, str) and ref:
        stem, _, node = ref.partition("#")
        return stem.strip(), node.strip()
    return None


def _lint_module_ref(
    ref: Any, where: str, module_nodes: Mapping[str, set[str]]
) -> str | None:
    """One dangling-module-reference message, or ``None`` when it resolves.

    Checks the stem against ``kb/modules/`` and the optional ``#Node`` anchor
    against that module's ``pathophysiology[].name`` set, the same two checks
    ``check_grouping_module_references`` in the test suite makes. The anchor
    matters here because the evaluator matches on the stem alone (#9403): a
    mistyped node would otherwise pass this lint and still be SATISFIED.
    """
    parts = _split_module_ref(ref)
    if parts is None:
        return None
    stem, node = parts
    if stem not in module_nodes:
        return f"{where}={ref!r}: no kb/modules/{stem}.yaml"
    if node and node not in module_nodes[stem]:
        return f"{where}={ref!r}: module {stem!r} has no pathophysiology node {node!r}"
    return None


def lint_grouping_references(
    grouping: dict,
    *,
    disease_names: set[str],
    grouping_names: set[str],
    module_nodes: Mapping[str, set[str]],
) -> list[str]:
    """Return dangling foreign keys: members, and module refs (stem and
    ``#Node`` anchor) in criteria and differentiating mechanisms.

    ``module_nodes`` maps each module stem to its pathophysiology node names
    (see :func:`module_node_names`). Mirrors
    ``test_grouping_member_foreign_keys`` and
    ``test_grouping_module_references`` so the CLI can gate a grouping-only PR,
    which the ``kb_data`` pytest lane does not run for.
    """
    errors: list[str] = []
    for i, member in enumerate(grouping.get("members", []) or []):
        ref = member.get("member")
        mtype = member.get("member_type", "DISEASE")
        if not ref:
            errors.append(f"members[{i}]: no member name")
            continue
        if mtype in ("DISEASE", "SUBTYPE"):
            # SUBTYPE members still name their parent Disease entry.
            if ref not in disease_names:
                errors.append(f"members[{i}].member={ref!r}: no such disease ({mtype})")
        elif mtype == "GROUPING":
            if ref not in grouping_names:
                errors.append(f"members[{i}].member={ref!r}: no such grouping")
        else:
            errors.append(f"members[{i}].member_type={mtype!r}: unknown member type")
        for j, mech in enumerate(member.get("differentiating_mechanisms", []) or []):
            err = _lint_module_ref(
                mech.get("module"),
                f"members[{i}].differentiating_mechanisms[{j}].module",
                module_nodes,
            )
            if err:
                errors.append(err)
    for path, leaf in iter_leaves(grouping):
        err = _lint_module_ref(leaf.get("module"), f"{path}: module", module_nodes)
        if err:
            errors.append(err)
    return errors


def module_node_names(modules_dir: Path | None = None) -> dict[str, set[str]]:
    """Map each module stem under ``kb/modules/`` to its pathophysiology node
    names, the set a ``module_stem#Node Name`` anchor is resolved against."""
    nodes: dict[str, set[str]] = {}
    for fp in glob.glob(str((modules_dir or _PATHS.get("MODULES_DIR")) / "*.yaml")):
        with open(fp) as f:
            data = safe_load(f)
        if not isinstance(data, dict):
            continue
        nodes[Path(fp).stem] = {
            node.get("name")
            for node in data.get("pathophysiology") or []
            if isinstance(node, dict) and node.get("name")
        }
    return nodes


def criterion_closure_terms(grouping: dict) -> set[str]:
    """Every HP/GO term a grouping's criteria leaves are evaluated over."""
    terms: set[str] = set()
    for _, leaf in iter_leaves(grouping):
        for slot in ("phenotype_term", "inheritance_term"):
            tid = _term_id(leaf.get(slot))
            if tid:
                terms.add(tid)
        terms |= _term_ids(leaf.get("biological_processes"))
        terms |= _term_ids(leaf.get("molecular_functions"))
    return {t for t in terms if t.split(":", 1)[0] in CLOSURE_PREFIXES}


def uncached_closure_terms(grouping: dict) -> list[str]:
    """Criterion terms with no row in ``cache/closure/`` (sorted)."""
    return sorted(
        t for t in criterion_closure_terms(grouping) if cached_closure(t) is None
    )


# --------------------------------------------------------------------------- #
# Ontology closure
# --------------------------------------------------------------------------- #
#
# A criteria leaf asserting "has P" is satisfied by a member annotated with any
# is_a/part_of DESCENDANT of P, not only by P itself. Without this a grouping
# whose criteria cite high-level anatomical terms reads as violated by every
# member that curated a more specific child term.
#
# The closure is computed over the criteria terms (a small, bounded set: ~140
# distinct terms across all of kb/groupings/) rather than over the far larger
# set of curated disease terms. It is read cache-first from the committed
# ``cache/closure/<prefix>.csv`` files (one ``term,descendant`` row per pair,
# including the reflexive ``term,term`` row so a leaf term with no descendants
# is still recorded as known), then from the configured OAK adapter for a term
# the cache does not hold, unless live lookups are disabled.
#
# Both configured adapters for HP and GO are network services (OLS), which is
# why the cache exists: a closure fetched live is neither offline nor
# deterministic, and an unreachable ontology used to degrade silently to exact
# matching. Exact matching is not a weaker closure -- a criterion stated at a
# parent term so that closure admits the members' child terms reports every
# such member as a contradiction under exact matching. A term with no known
# closure therefore evaluates to UNKNOWN, never to a fabricated verdict.

# Prefixes whose subsumption hierarchy is meaningful for membership criteria.
# HGNC is deliberately excluded: its "hierarchy" is gene-group membership, not
# subsumption, so a gene criterion stays an exact match.
CLOSURE_PREFIXES = {"HP", "GO"}

# OAK_CONFIG_PATH (conf/oak_config.yaml) and CLOSURE_CACHE_DIR (cache/closure/)
# are lazy module attributes declared in `_PATHS` at the top of this module.
CLOSURE_CACHE_HEADER = ("term", "descendant")

# Fallback adapters if conf/oak_config.yaml is unreadable. Both OLS, matching
# that file: a `sqlite:obo:` fallback would download a multi-hundred-MB build
# on the one code path that is only ever reached when the config is broken.
_DEFAULT_ADAPTERS = {"HP": "ols:hp", "GO": "ols:go"}

_live_lookup_enabled = True


def set_live_lookup_enabled(enabled: bool) -> None:
    """Allow or forbid fetching an uncached closure from the ontology.

    With live lookups disabled (``--offline``), a criterion term absent from
    ``cache/closure/`` has no closure and its leaf evaluates to UNKNOWN. Clears
    the per-term memo so a toggle cannot return a result computed under the
    previous setting.
    """
    global _live_lookup_enabled
    if enabled != _live_lookup_enabled:
        term_closure.cache_clear()
    _live_lookup_enabled = enabled


def reset_closure_caches() -> None:
    """Drop every in-process closure memo (for tests that repoint the cache)."""
    term_closure.cache_clear()
    _load_closure_cache.cache_clear()


def closure_cache_path(prefix: str, cache_dir: Path | None = None) -> Path:
    return (cache_dir or _PATHS.get("CLOSURE_CACHE_DIR")) / f"{prefix.lower()}.csv"


def read_closure_cache(path: Path) -> dict[str, frozenset[str]]:
    """Parse one ``cache/closure/<prefix>.csv`` into term -> closure.

    The reflexive row makes a term with no descendants a recorded fact rather
    than a lookup miss, so a term is "known" exactly when it appears as a key.
    """
    closures: dict[str, set[str]] = {}
    if not path.is_file():
        return {}
    with open(path, newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if tuple(header or ()) != CLOSURE_CACHE_HEADER:
            raise ValueError(
                f"{path}: expected header {','.join(CLOSURE_CACHE_HEADER)}, "
                f"got {','.join(header or [])!r}"
            )
        for row in reader:
            if len(row) != 2:
                raise ValueError(f"{path}: malformed row {row!r}")
            term, descendant = row
            closures.setdefault(term, set()).add(descendant)
    return {term: frozenset(members) for term, members in closures.items()}


def write_closure_cache(path: Path, closures: dict[str, Iterable[str]]) -> None:
    """Write term -> closure as sorted ``term,descendant`` rows.

    Sorted output makes the file deterministic across refreshes so a diff shows
    only real ontology change. Every term gets its reflexive row.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    rows: set[tuple[str, str]] = set()
    for term, members in closures.items():
        rows.add((term, term))
        rows.update((term, m) for m in members)
    with open(path, "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(CLOSURE_CACHE_HEADER)
        writer.writerows(sorted(rows))


@cache
def _load_closure_cache(path: Path) -> dict[str, frozenset[str]]:
    return read_closure_cache(path)


def cached_closure(term_id: str) -> frozenset[str] | None:
    """Return the committed closure for ``term_id``, or None if uncached."""
    prefix = term_id.split(":", 1)[0]
    return _load_closure_cache(closure_cache_path(prefix)).get(term_id)


@cache
def _adapter_for_prefix(prefix: str) -> str | None:
    """Resolve an ontology prefix to an OAK adapter string via oak_config.yaml."""
    adapters = dict(_DEFAULT_ADAPTERS)
    try:
        with open(_PATHS.get("OAK_CONFIG_PATH")) as f:
            conf = safe_load(f) or {}
        configured = conf.get("ontology_adapters") or {}
        if isinstance(configured, dict):
            adapters.update(
                {k: v for k, v in configured.items() if isinstance(v, str) and v}
            )
    except Exception:
        pass
    return adapters.get(prefix)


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


def fetch_closure(term_id: str) -> frozenset[str] | None:
    """Fetch ``term_id`` plus its is_a/part_of descendants from the ontology.

    Returns None when the prefix has no configured adapter, the adapter cannot
    be built, or the lookup raises -- the caller decides what "unknown" means.
    """
    prefix = term_id.split(":", 1)[0]
    adapter_str = _adapter_for_prefix(prefix)
    if not adapter_str:
        return None
    adapter = _get_oak_adapter(adapter_str)
    if adapter is None:
        return None
    try:
        from oaklib.datamodels.vocabulary import IS_A, PART_OF

        descendants = {
            d
            for d in adapter.descendants([term_id], predicates=[IS_A, PART_OF])
            if isinstance(d, str) and d.startswith(f"{prefix}:")
        }
    except Exception:
        return None
    return frozenset(descendants | {term_id})


@cache
def term_closure(term_id: str) -> frozenset[str] | None:
    """Return ``term_id`` plus its is_a/part_of descendants, or None if unknown.

    Resolution order: a prefix outside :data:`CLOSURE_PREFIXES` is its own
    closure (exact match, e.g. HGNC); otherwise the committed cache; otherwise
    a live ontology lookup, if enabled. None means the closure is not known,
    which the evaluator reports as UNKNOWN. It is never silently narrowed to
    ``{term_id}``: that would evaluate a different, stricter criterion than
    the one the curator wrote.
    """
    if not isinstance(term_id, str) or ":" not in term_id:
        return None
    prefix = term_id.split(":", 1)[0]
    if prefix not in CLOSURE_PREFIXES:
        return frozenset({term_id})
    cached = cached_closure(term_id)
    if cached is not None:
        return cached
    if not _live_lookup_enabled:
        return None
    return fetch_closure(term_id)


@dataclass
class ClosureCacheBuild:
    """What one :func:`build_closure_cache` run did, per prefix."""

    written: dict[str, int] = field(default_factory=dict)  # prefix -> terms written
    fetched: list[str] = field(default_factory=list)
    failed: list[str] = field(default_factory=list)
    dropped: list[str] = field(default_factory=list)  # cached but no longer cited


def build_closure_cache(
    grouping_paths: Iterable[str | Path],
    *,
    cache_dir: Path | None = None,
    refresh: bool = False,
    prune: bool = False,
) -> ClosureCacheBuild:
    """Populate ``cache/closure/`` for every criterion term in the groupings.

    Append-only by default, like the term caches: only terms with no cached
    closure are fetched. ``refresh`` re-fetches every cited term (an ontology
    release moved); ``prune`` drops rows for terms none of ``grouping_paths``
    cites, so it is only meaningful over the whole of ``kb/groupings/`` -- the
    CLI refuses it with explicit paths for that reason. A term whose fetch
    fails is left out and reported, never written as an empty closure, so a
    transient outage cannot masquerade as "no descendants".
    """
    cache_dir = cache_dir or _PATHS.get("CLOSURE_CACHE_DIR")
    cited: set[str] = set()
    for path in grouping_paths:
        with open(path) as f:
            grouping = safe_load(f)
        if isinstance(grouping, dict):
            cited |= criterion_closure_terms(grouping)

    report = ClosureCacheBuild()
    by_prefix: dict[str, set[str]] = {}
    for term in cited:
        by_prefix.setdefault(term.split(":", 1)[0], set()).add(term)

    for prefix in sorted(CLOSURE_PREFIXES):
        path = closure_cache_path(prefix, cache_dir)
        existing = read_closure_cache(path)
        wanted = by_prefix.get(prefix, set())
        closures: dict[str, frozenset[str]] = {}
        for term, members in existing.items():
            if term in wanted or not prune:
                closures[term] = members
            else:
                report.dropped.append(term)
        for term in sorted(wanted):
            if term in closures and not refresh:
                continue
            fetched = fetch_closure(term)
            if fetched is None:
                report.failed.append(term)
                continue
            closures[term] = fetched
            report.fetched.append(term)
        if closures or path.is_file():
            write_closure_cache(path, closures)
            report.written[prefix] = len(closures)
    reset_closure_caches()
    return report


# --------------------------------------------------------------------------- #
# Disease entry indexing (for Tier 2 evaluation)
# --------------------------------------------------------------------------- #


@dataclass
class DiseaseFacts:
    """Flattened, queryable facts extracted from one disease entry."""

    name: str
    gene_ids: set[str] = field(default_factory=set)
    go_ids: set[str] = field(default_factory=set)
    module_stems: set[str] = field(default_factory=set)
    # Whole `conforms_to` strings, anchor included, normalized by
    # _normalize_module_ref(). `module_stems` drives the CONFORMS_TO_MODULE
    # verdict; this set only powers the anchor advisory, so the two must not be
    # collapsed into one.
    module_refs: set[str] = field(default_factory=set)
    # HP mode-of-inheritance ids from curated `inheritance_term` blocks. Kept
    # separate from `phenotype_freq` because an inheritance term is a statement
    # about the entry's genetic architecture, not a phenotype it manifests.
    inheritance_ids: set[str] = field(default_factory=set)
    # HP id -> best (strongest) known frequency band, if any.
    phenotype_freq: dict[str, str | None] = field(default_factory=dict)
    # HP ids with a record that gives no band (blank, or text such as "6/7"), which
    # `phenotype_freq` does not show when another record of the same term has one.
    unbanded_phenotypes: set[str] = field(default_factory=set)
    # Normalized nosology/classification tags this disease carries. Holds both
    # the bare value ("combined immunodeficiency") and the keyed form
    # ("iuis_category:combined immunodeficiency") so a criterion may cite
    # either. See _classification_tags().
    classification_tags: set[str] = field(default_factory=set)


def _walk(obj: Any) -> Iterable[Any]:
    """Recursively yield every mapping and list element in a nested structure."""
    if isinstance(obj, dict):
        yield obj
        for v in obj.values():
            yield from _walk(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _walk(v)


def _norm_tag(value: str) -> str:
    """Normalize a classification tag for comparison (case/whitespace-insensitive)."""
    return " ".join(value.lower().split())


def _normalize_module_ref(ref: str) -> str:
    """Normalize a ``module_stem#Node Name`` reference for comparison.

    Whitespace around the stem and the anchor is stripped; an empty anchor
    collapses to the bare stem, so ``"fibrotic_response#"`` and
    ``"fibrotic_response"`` compare equal. Case is preserved — module stems and
    node names are both case-sensitive elsewhere (``conforms_to`` foreign keys
    are checked verbatim by ``test_conforms_to_module_node_references``), and
    folding here would let the advisory disagree with the FK check.
    """
    stem, _, node = ref.partition("#")
    stem, node = stem.strip(), node.strip()
    return f"{stem}#{node}" if node else stem


def _classification_tags(data: dict) -> set[str]:
    """Collect the nosology tags a disease entry carries.

    DisMech has no single canonical nosology slot, so three slots count:

    * the structured ``classifications:`` block — every
      ``<key>.classification_value``, contributed both bare and as
      ``<key>:<value>`` so a criterion can disambiguate when the same string
      appears under two schemes;
    * the free-text ``parents:`` and ``categories:`` lists, which is where
      tags such as ``RASopathy`` live.

    Plural/singular is not normalized away: a criterion citing ``RASopathy``
    does not match an entry tagged ``RASopathies``. Keeping the match literal
    means a normalization drift shows up as UNKNOWN/NOT_SATISFIED in the audit
    rather than being silently papered over.
    """
    tags: set[str] = set()

    classifications = data.get("classifications")
    if isinstance(classifications, dict):
        for key, assignment in classifications.items():
            items = assignment if isinstance(assignment, list) else [assignment]
            for item in items:
                if not isinstance(item, dict):
                    continue
                value = item.get("classification_value")
                if isinstance(value, str) and value.strip():
                    tags.add(_norm_tag(value))
                    tags.add(f"{_norm_tag(str(key))}:{_norm_tag(value)}")

    for slot in FREE_TEXT_TAG_SLOTS:
        values = data.get(slot)
        if isinstance(values, str):
            values = [values]
        if isinstance(values, list):
            for value in values:
                if isinstance(value, str) and value.strip():
                    tags.add(_norm_tag(value))
                    tags.add(f"{_norm_tag(slot)}:{_norm_tag(value)}")

    return tags


def extract_disease_facts(name: str, data: dict) -> DiseaseFacts:
    """Extract genes, GO terms, module conformance, phenotypes, classifications."""
    facts = DiseaseFacts(name=name)
    facts.classification_tags = _classification_tags(data)
    # The only records with a frequency slot. A phenotype_term elsewhere, such as
    # on a reference-range band, says nothing about how often the feature occurs.
    frequency_records = {
        id(record)
        for section in ("phenotypes", "imaging_findings")
        for record in data.get(section) or []
    }

    for node in _walk(data):
        if not isinstance(node, dict):
            continue

        # conforms_to lives on pathophysiology nodes; collect the module stems.
        for conforms in iter_conforms_to(node):
            facts.module_stems.add(module_stem(conforms))
            facts.module_refs.add(_normalize_module_ref(conforms))

        # Any term with an id contributes to the appropriate id set.
        term = node.get("term")
        if isinstance(term, dict) and isinstance(term.get("id"), str):
            tid = term["id"]
            if tid.lower().startswith("hgnc:"):
                facts.gene_ids.add(tid.lower())
            elif tid.startswith("GO:"):
                facts.go_ids.add(tid)

        # Inheritance: capture the HPO mode-of-inheritance id. The walk reaches
        # every `inheritance` block in the entry - disease level, has_subtypes,
        # and the per-gene blocks under `genetic` - which is what the criteria
        # mean: a disorder qualifies if ANY curated branch of it does. The
        # gene-level path is deliberate and pinned by a test; no entry uses it
        # for a multi-locus term today, but a per-gene digenic assertion is a
        # reasonable place to make one and must not be silently ignored.
        it = node.get("inheritance_term")
        if isinstance(it, dict):
            inheritance_term = it.get("term") or {}
            ihp = (
                inheritance_term.get("id")
                if isinstance(inheritance_term, dict)
                else None
            )
            if isinstance(ihp, str) and ihp.startswith("HP:"):
                facts.inheritance_ids.add(ihp)

        # Phenotypes: capture HP id + (strongest) frequency band. A record
        # the entry marks as absent (see _phenotype_is_excluded) carries no
        # presence fact and is skipped rather than folded in as present.
        pt = node.get("phenotype_term")
        if isinstance(pt, dict) and not _phenotype_is_excluded(node, pt):
            pterm = pt.get("term") or {}
            hp = pterm.get("id") if isinstance(pterm, dict) else None
            if isinstance(hp, str) and hp.startswith("HP:"):
                facts.phenotype_freq[hp] = _stronger_freq(
                    facts.phenotype_freq.get(hp), node.get("frequency")
                )
                if (
                    id(node) in frequency_records
                    and node.get("frequency") not in FREQUENCY_RANK
                ):
                    facts.unbanded_phenotypes.add(hp)
    return facts


def _phenotype_is_excluded(node: dict, descriptor: dict) -> bool:
    """True when a phenotype record asserts the feature is absent.

    Two curated spellings say the same thing: ``frequency: EXCLUDED`` on the
    phenotype record (the HPO frequency band for a feature looked for and not
    found) and ``modifier: ABSENT`` on its ``phenotype_term`` descriptor. Either
    one is an assertion of absence, not presence, so the record must not
    satisfy a ``HAS_PHENOTYPE`` leaf naming that term or any of its ancestors.
    """
    if node.get("frequency") == "EXCLUDED":
        return True
    return descriptor.get("modifier") == "ABSENT"


def _stronger_freq(a: str | None, b: str | None) -> str | None:
    """Return the stronger (higher-frequency) of two frequency bands."""
    ranks = [f for f in (a, b) if f in FREQUENCY_RANK]
    if not ranks:
        return a or b
    return min(ranks, key=lambda f: FREQUENCY_RANK[f])


def load_disease_index(
    disorders_dir: Path | None = None,
) -> dict[str, DiseaseFacts]:
    """Build a name -> DiseaseFacts index over kb/disorders/ (cached)."""
    return _load_disease_index(disorders_dir or _PATHS.get("DISORDERS_DIR"))


@cache
def _load_disease_index(disorders_dir: Path) -> dict[str, DiseaseFacts]:
    # Memoised on the resolved directory, so a process that changes its working
    # directory does not keep the first checkout's index.
    index: dict[str, DiseaseFacts] = {}
    for fp in glob.glob(str(disorders_dir / "*.yaml")):
        if fp.endswith(".history.yaml"):
            continue
        with open(fp) as f:
            data = safe_load(f)
        if isinstance(data, dict) and data.get("name"):
            index[data["name"]] = extract_disease_facts(data["name"], data)
    return index


# --------------------------------------------------------------------------- #
# Membership evaluation (Tier 2)
# --------------------------------------------------------------------------- #


def _eval_leaf(
    node: dict, facts: DiseaseFacts, *, anchor_exact: bool = False
) -> Satisfaction:
    """Evaluate one leaf.

    ``anchor_exact`` switches ``CONFORMS_TO_MODULE`` from stem matching to
    matching the whole ``module#Node`` reference. It exists to answer "what
    would the verdict be if the anchor were honoured?" for the advisory and the
    audit script; it is **not** the live semantics and defaults off.
    """
    predicate = node.get("criterion_predicate")
    result = Satisfaction.UNKNOWN

    if predicate == "HAS_GENE":
        gid = _term_id(node.get("gene"))
        if gid:
            result = (
                Satisfaction.SATISFIED
                if gid.lower() in facts.gene_ids
                else Satisfaction.NOT_SATISFIED
            )
    elif predicate in ("HAS_BIOLOGICAL_PROCESS", "HAS_MOLECULAR_FUNCTION"):
        # Both read facts.go_ids, which holds every GO term the entry curates.
        # The closure follows part_of as well as is_a, and GO makes some
        # activities part_of a process (MAP kinase kinase activity is part_of
        # MAPK cascade), so a BP criterion can be satisfied by an MF term.
        ids = _term_ids(node.get(PREDICATE_PAYLOAD[predicate]))
        if ids:
            # A match under any listed term satisfies; with no match, an
            # unknown closure for any term leaves the verdict open.
            closure: set[str] = set()
            unknown = False
            for gid in ids:
                c = term_closure(gid)
                if c is None:
                    unknown = True
                else:
                    closure |= c
            if closure & facts.go_ids:
                result = Satisfaction.SATISFIED
            elif not unknown:
                result = Satisfaction.NOT_SATISFIED
    elif predicate == "CONFORMS_TO_MODULE":
        ref = node.get("module")
        if ref:
            # Stem-only on purpose; the `#Node` anchor is reported by
            # leaf_anchor_miss() rather than enforced here. See module docstring.
            normalized = _normalize_module_ref(ref)
            if anchor_exact and "#" in normalized:
                # An anchor-free criterion keeps stem semantics even here:
                # there is no node named, so there is nothing to tighten.
                matched = normalized in facts.module_refs
            else:
                matched = normalized.split("#", 1)[0] in facts.module_stems
            result = Satisfaction.SATISFIED if matched else Satisfaction.NOT_SATISFIED
    elif predicate == "HAS_INHERITANCE":
        # Optional payload: only a leaf that names a term can be checked.
        hp = _term_id(node.get("inheritance_term"))
        if hp:
            # Closure, as for HAS_PHENOTYPE: a member curating a descendant of
            # the criterion term satisfies it. Note the three non-Mendelian
            # modes are HPO SIBLINGS under HP:0001426, so digenic does not
            # subsume oligogenic (or vice versa) - a grouping that means either
            # must say so with an OR, as Digenic_and_Oligogenic_Disorders does.
            closure = term_closure(hp)
            if closure is not None:
                result = (
                    Satisfaction.SATISFIED
                    if closure & facts.inheritance_ids
                    else Satisfaction.NOT_SATISFIED
                )
    elif predicate == "HAS_PHENOTYPE":
        hp = _term_id(node.get("phenotype_term"))
        closure = term_closure(hp) if hp else None
        if closure is not None:
            # A member annotated with any descendant of the criterion term
            # satisfies the criterion (e.g. HP:0007354 amyotrophic lateral
            # sclerosis satisfies HP:0007373 motor neuron atrophy).
            matched = closure & set(facts.phenotype_freq)
            min_freq = node.get("min_frequency")
            if not matched:
                result = Satisfaction.NOT_SATISFIED
            elif not min_freq:
                result = Satisfaction.SATISFIED
            else:
                # One match that is frequent enough settles it. Without one, a
                # match with no recorded band could still be, so the leaf fails
                # only when every match is recorded as too rare.
                ranks = {FREQUENCY_RANK.get(facts.phenotype_freq[t]) for t in matched}
                if any(r is not None and r <= FREQUENCY_RANK[min_freq] for r in ranks):
                    result = Satisfaction.SATISFIED
                elif None in ranks or matched & facts.unbanded_phenotypes:
                    result = Satisfaction.UNKNOWN
                else:
                    result = Satisfaction.NOT_SATISFIED
    elif predicate == "HAS_CLASSIFICATION":
        wanted = node.get("classification")
        if isinstance(wanted, str) and wanted.strip():
            result = (
                Satisfaction.SATISFIED
                if _norm_tag(wanted) in facts.classification_tags
                else Satisfaction.NOT_SATISFIED
            )
    # HAS_MAPPING / OTHER, any payload-less HAS_INHERITANCE leaf, and any
    # term-valued leaf whose closure is not known -> UNKNOWN.

    if node.get("negated"):
        result = result.negate()
    return result


def _eval_node(
    node: dict, facts: DiseaseFacts, *, anchor_exact: bool = False
) -> Satisfaction:
    kind = classify_node(node)
    if kind is NodeKind.LEAF:
        return _eval_leaf(node, facts, anchor_exact=anchor_exact)
    if kind is NodeKind.INVALID:
        return Satisfaction.UNKNOWN

    operator = node["operator"]
    child_results = [
        _eval_node(c, facts, anchor_exact=anchor_exact)
        for c in node.get("operands", []) or []
    ]

    if operator == "NOT":
        # NOT over the conjunction of its operands.
        inner = _combine_and(child_results)
        return inner.negate()
    if operator == "AND":
        return _combine_and(child_results)
    if operator == "OR":
        return _combine_or(child_results)
    return Satisfaction.UNKNOWN


def _combine_and(results: list[Satisfaction]) -> Satisfaction:
    if not results:
        return Satisfaction.UNKNOWN
    if any(r is Satisfaction.NOT_SATISFIED for r in results):
        return Satisfaction.NOT_SATISFIED
    if any(r is Satisfaction.UNKNOWN for r in results):
        return Satisfaction.UNKNOWN
    return Satisfaction.SATISFIED


def _combine_or(results: list[Satisfaction]) -> Satisfaction:
    if not results:
        return Satisfaction.UNKNOWN
    if any(r is Satisfaction.SATISFIED for r in results):
        return Satisfaction.SATISFIED
    if any(r is Satisfaction.UNKNOWN for r in results):
        return Satisfaction.UNKNOWN
    return Satisfaction.NOT_SATISFIED


def _term_id(descriptor: Any) -> str | None:
    if isinstance(descriptor, dict):
        term = descriptor.get("term")
        if isinstance(term, dict):
            return term.get("id")
    return None


def _term_ids(descriptors: Any) -> set[str]:
    ids: set[str] = set()
    for d in descriptors or []:
        tid = _term_id(d)
        if tid:
            ids.add(tid)
    return ids


def leaf_anchor_miss(node: dict, facts: DiseaseFacts) -> str | None:
    """Return the criterion's module ref when the member matches only its stem.

    A ``CONFORMS_TO_MODULE`` leaf that names ``module#Node`` is matched today
    by any ``conforms_to`` on that module, at any node. When the member has no
    ``conforms_to`` at the *named* node, this returns the criterion's ref so
    callers can report it; otherwise ``None``. That includes a negated leaf,
    where the stem match makes the member fail rather than pass.

    This is strictly advisory. In particular a miss under an ``OR`` usually just
    says which arm of a disjunction the member is on, which is the disjunction
    working as designed — not a pending contradiction. Callers must keep it
    visually distinct from ``NOT_SATISFIED``.
    """
    if node.get("criterion_predicate") != "CONFORMS_TO_MODULE":
        return None
    ref = node.get("module")
    if not isinstance(ref, str):
        return None
    normalized = _normalize_module_ref(ref)
    if "#" not in normalized:
        # No anchor named (including the empty `"module#"` form), so there is
        # nothing the criterion could be missing.
        return None
    stem = normalized.split("#", 1)[0]
    if stem not in facts.module_stems:
        return None  # honouring the anchor could not change this leaf
    if normalized in facts.module_refs:
        return None
    return normalized


@dataclass
class MemberEvaluation:
    member: str
    member_type: str
    criteria_index: int
    semantics: str | None
    result: Satisfaction
    leaves: list[tuple[str, Satisfaction]]  # (leaf description, result)
    # Criteria refs whose module this member conforms to, but not at the `#Node`
    # the criterion names. Advisory: never folded into `result`.
    anchor_misses: list[str] = field(default_factory=list)
    # The verdict this block would get if every `#Node` anchor were honoured,
    # set only when it differs from `result`. This is the actionable subset of
    # `anchor_misses`: a miss on one arm of an OR whose sibling is satisfied
    # leaves the block verdict alone and is not a pending contradiction.
    anchor_exact_result: Satisfaction | None = None
    #: Name of the nested ``member_type: GROUPING`` member through which this
    #: disease belongs to the grouping; ``None`` for a directly listed member.
    via: str | None = None


def _default_groupings_by_name() -> dict[str, dict]:
    return load_groupings_by_name(
        sorted(glob.glob(str(_PATHS.get("GROUPINGS_DIR") / "*.yaml")))
    )


def iter_disease_targets(
    grouping: dict,
    groupings_by_name: dict[str, dict] | None = None,
    *,
    _stack: tuple[str, ...] = (),
) -> Iterable[tuple[str, str, str | None]]:
    """Yield ``(disease_name, member_type, via)`` for every disease a grouping
    holds, directly or through nested ``GROUPING`` members.

    ``via`` names the *immediate* nested grouping the disease is reached
    through (``None`` for a direct member), so a parent page can say "member
    via Mucopolysaccharidoses" rather than "not listed". A disease reachable
    more than once is yielded once, direct membership winning. Nesting cycles
    are cut rather than raised: the tree renderer flags them.
    """
    name = str(grouping.get("name") or "<anonymous>")
    members = grouping.get("members", []) or []
    nested_refs = [
        str(m.get("member"))
        for m in members
        if m.get("member") and m.get("member_type") == "GROUPING"
    ]
    if nested_refs and groupings_by_name is None:
        groupings_by_name = _default_groupings_by_name()

    seen: set[str] = set()
    for member in members:
        ref = member.get("member")
        mtype = member.get("member_type", "DISEASE")
        if ref and mtype in ("DISEASE", "SUBTYPE") and ref not in seen:
            seen.add(ref)
            yield ref, mtype, None
    for ref in nested_refs:
        nested = (groupings_by_name or {}).get(ref)
        if nested is None or ref in _stack or ref == name:
            continue
        for disease, mtype, _via in iter_disease_targets(
            nested, groupings_by_name, _stack=(*_stack, name)
        ):
            if disease not in seen:
                seen.add(disease)
                yield disease, mtype, ref


def nested_disease_members(
    grouping: dict, groupings_by_name: dict[str, dict] | None = None
) -> dict[str, str]:
    """Map each disease reached only through a nested grouping to that
    grouping's name (the ``via`` of :func:`iter_disease_targets`)."""
    return {
        disease: via
        for disease, _mtype, via in iter_disease_targets(grouping, groupings_by_name)
        if via is not None
    }


def evaluate_grouping(
    grouping: dict,
    index: dict[str, DiseaseFacts],
    groupings_by_name: dict[str, dict] | None = None,
) -> list[MemberEvaluation]:
    """Evaluate each NECESSARY / N&S criteria block against each member.

    Returns one MemberEvaluation per (member, criteria block). SUFFICIENT-only
    blocks are skipped here (they constrain non-members, not members). A
    disease held through a nested ``GROUPING`` member is a member too — "every
    member of G satisfies C" binds it just as much — so it is evaluated with
    ``via`` set to the nested grouping it arrived through.
    """
    evaluations: list[MemberEvaluation] = []
    criteria_blocks = grouping.get("membership_criteria", []) or []
    targets = list(iter_disease_targets(grouping, groupings_by_name))
    for ci, criteria in enumerate(criteria_blocks):
        semantics = criteria.get("criteria_semantics")
        if semantics == "SUFFICIENT":
            continue  # audits members only for necessary conditions
        logic = criteria.get("logic")
        if logic is None:
            continue
        for ref, mtype, via in targets:
            if ref not in index:
                continue
            facts = index[ref]
            leaf_nodes = [
                leaf
                for leaf in iter_nodes(logic)
                if classify_node(leaf) is NodeKind.LEAF
            ]
            leaves = [
                (
                    leaf.get("description") or leaf.get("criterion_predicate", "?"),
                    _eval_leaf(leaf, facts),
                )
                for leaf in leaf_nodes
            ]
            anchor_misses = [
                miss
                for leaf in leaf_nodes
                if (miss := leaf_anchor_miss(leaf, facts)) is not None
            ]
            result = _eval_node(logic, facts)
            anchor_exact_result: Satisfaction | None = None
            if anchor_misses:
                strict = _eval_node(logic, facts, anchor_exact=True)
                if strict is not result:
                    anchor_exact_result = strict
            evaluations.append(
                MemberEvaluation(
                    member=ref,
                    member_type=mtype,
                    criteria_index=ci,
                    semantics=semantics,
                    result=result,
                    leaves=leaves,
                    anchor_misses=anchor_misses,
                    anchor_exact_result=anchor_exact_result,
                    via=via,
                )
            )
    return evaluations


def _accepted_diseases(
    grouping: dict, index: dict[str, DiseaseFacts], *, anchor_exact: bool = False
) -> Iterable[tuple[str, list[int], list[int]]]:
    """Yield each disease that a SUFFICIENT or N&S block makes a member, with the
    indexes of the blocks that accept it and of the blocks that reject it."""
    accepting: list[tuple[int, dict]] = []
    rejecting: list[tuple[int, dict]] = []
    for ci, criteria in enumerate(grouping.get("membership_criteria", []) or []):
        semantics, logic = criteria.get("criteria_semantics"), criteria.get("logic")
        if logic is None:
            continue
        if semantics in ("SUFFICIENT", "NECESSARY_AND_SUFFICIENT"):
            accepting.append((ci, logic))
        if semantics != "SUFFICIENT":
            rejecting.append((ci, logic))
    if not accepting:
        return
    for name, facts in sorted(index.items()):
        accepted_by = [
            ci
            for ci, logic in accepting
            if _eval_node(logic, facts, anchor_exact=anchor_exact)
            is Satisfaction.SATISFIED
        ]
        if accepted_by:
            rejected_by = [
                ci
                for ci, logic in rejecting
                if _eval_node(logic, facts, anchor_exact=anchor_exact)
                is Satisfaction.NOT_SATISFIED
            ]
            yield name, accepted_by, rejected_by


def find_criteria_conflicts(
    grouping: dict, index: dict[str, DiseaseFacts], *, anchor_exact: bool = False
) -> dict[str, tuple[list[int], list[int]]]:
    """Find disorders that one criteria block accepts and another rejects.

    Maps each to the indexes of the blocks it satisfies (SUFFICIENT / N&S) and of
    those it fails (NECESSARY / N&S). Listing the disease contradicts the second
    and leaving it out contradicts the first, so the criteria or the entry has to
    change, not the member list.

    ``anchor_exact`` honours ``#Node`` anchors, as in :func:`_eval_node`. A conflict
    found only without it may come from ignoring them (dismech#9403).
    """
    accepted = _accepted_diseases(grouping, index, anchor_exact=anchor_exact)
    return {
        name: (accepted_by, rejected_by)
        for name, accepted_by, rejected_by in accepted
        if rejected_by
    }


def find_candidate_members(
    grouping: dict,
    index: dict[str, DiseaseFacts],
    groupings_by_name: dict[str, dict] | None = None,
) -> list[str]:
    """For SUFFICIENT / N&S criteria, find disorders satisfying them that are
    not already listed as direct or nested members (candidate additions).

    One that another block rejects is left to :func:`find_criteria_conflicts`.
    """
    if groupings_by_name is None:
        groupings_by_name = load_groupings_by_name(
            sorted(glob.glob(str(_PATHS.get("GROUPINGS_DIR") / "*.yaml")))
        )
        if grouping.get("name"):
            groupings_by_name[str(grouping["name"])] = grouping
    listed = grouping_disease_members(grouping, groupings_by_name)
    return [
        name
        for name, _accepted_by, rejected_by in _accepted_diseases(grouping, index)
        if name not in listed and not rejected_by
    ]


# --------------------------------------------------------------------------- #
# Grouping-overlap reporting
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class GroupingOverlap:
    """Pairwise overlap between two grouping disease-member sets."""

    grouping_a: str
    grouping_b: str
    member_count_a: int
    member_count_b: int
    shared_members: tuple[str, ...]

    @property
    def overlap_count(self) -> int:
        return len(self.shared_members)

    @property
    def relation(self) -> str:
        if self.overlap_count == 0:
            return "DISJOINT"
        if (
            self.overlap_count == self.member_count_a
            and self.overlap_count == self.member_count_b
        ):
            return "EQUAL"
        if self.overlap_count == self.member_count_a:
            return "A_SUBSET_B"
        if self.overlap_count == self.member_count_b:
            return "A_SUPERSET_B"
        return "PARTIAL_OVERLAP"


def load_groupings_by_name(paths: Iterable[str | Path]) -> dict[str, dict]:
    """Load grouping YAML files keyed by their `name`."""
    groupings: dict[str, dict] = {}
    for path in paths:
        with open(path) as f:
            data = safe_load(f)
        if isinstance(data, dict) and data.get("name"):
            groupings[str(data["name"])] = data
    return groupings


def grouping_disease_members(
    grouping: str | dict,
    groupings_by_name: dict[str, dict],
    *,
    expand_nested: bool = True,
    _stack: tuple[str, ...] = (),
) -> set[str]:
    """Return DISEASE/SUBTYPE members for a grouping.

    Nested `member_type: GROUPING` references are expanded by default so the
    result is the set of concrete DisMech disease entries represented by the
    grouping.
    """
    if isinstance(grouping, str):
        name = grouping
        if name not in groupings_by_name:
            raise KeyError(f"Unknown grouping {name!r}")
        data = groupings_by_name[name]
    else:
        data = grouping
        name = str(data.get("name") or "<anonymous>")

    if name in _stack:
        cycle = " -> ".join((*_stack, name))
        raise ValueError(f"Grouping nesting cycle detected: {cycle}")

    members: set[str] = set()
    for member in data.get("members", []) or []:
        ref = member.get("member")
        if not ref:
            continue
        mtype = member.get("member_type", "DISEASE")
        if mtype in ("DISEASE", "SUBTYPE"):
            members.add(ref)
        elif expand_nested and mtype == "GROUPING":
            members.update(
                grouping_disease_members(
                    ref,
                    groupings_by_name,
                    expand_nested=expand_nested,
                    _stack=(*_stack, name),
                )
            )
    return members


def compute_grouping_overlaps(
    groupings_by_name: dict[str, dict],
    *,
    selected_names: Iterable[str] | None = None,
    include_zero: bool = False,
    expand_nested: bool = True,
) -> list[GroupingOverlap]:
    """Compute all pairwise overlaps among grouping disease-member sets."""
    names = sorted(selected_names if selected_names is not None else groupings_by_name)
    member_sets = {
        name: grouping_disease_members(
            name, groupings_by_name, expand_nested=expand_nested
        )
        for name in names
    }

    overlaps: list[GroupingOverlap] = []
    for i, grouping_a in enumerate(names):
        members_a = member_sets[grouping_a]
        for grouping_b in names[i + 1 :]:
            members_b = member_sets[grouping_b]
            shared = tuple(sorted(members_a & members_b))
            if shared or include_zero:
                overlaps.append(
                    GroupingOverlap(
                        grouping_a=grouping_a,
                        grouping_b=grouping_b,
                        member_count_a=len(members_a),
                        member_count_b=len(members_b),
                        shared_members=shared,
                    )
                )
    return overlaps


# --------------------------------------------------------------------------- #
# Grouping nesting (grouping-of-grouping) reporting
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class NestingCandidate:
    """A ``child`` grouping whose expanded disease members (mostly) sit inside
    ``parent``'s, with no declared nesting between the two."""

    parent: str
    child: str
    parent_count: int
    child_count: int
    shared_members: tuple[str, ...]
    missing_members: tuple[str, ...]  # child members the parent does not hold
    equal_sets: bool = False

    @property
    def fraction(self) -> float:
        return len(self.shared_members) / self.child_count if self.child_count else 0.0

    @property
    def is_containment(self) -> bool:
        return not self.missing_members


@dataclass(frozen=True)
class NestingReport:
    """Declared nesting forest plus undeclared containment candidates."""

    children_by_parent: dict[str, tuple[str, ...]]
    parents_by_child: dict[str, tuple[str, ...]]
    containments: tuple[NestingCandidate, ...]
    near_containments: tuple[NestingCandidate, ...]
    standalone: tuple[str, ...]
    unresolved: tuple[tuple[str, str], ...]  # (parent, dangling GROUPING ref)

    @property
    def edge_count(self) -> int:
        return sum(len(c) for c in self.children_by_parent.values())


def expanded_disease_members(name: str, groupings_by_name: dict[str, dict]) -> set[str]:
    """Disease members of a grouping expanded through nesting, cycle-tolerant.

    :func:`grouping_disease_members` raises on a nesting cycle; a report that
    exists to show curators the nesting must survive one and let the tree flag
    it, so this walks :func:`iter_disease_targets`, which cuts cycles instead.
    """
    return {
        disease
        for disease, _mtype, _via in iter_disease_targets(
            groupings_by_name[name], groupings_by_name
        )
    }


def declared_nestings(
    groupings_by_name: dict[str, dict],
) -> tuple[dict[str, tuple[str, ...]], tuple[tuple[str, str], ...]]:
    """Return ``{parent: (child, ...)}`` for every ``member_type: GROUPING``
    member that resolves, plus the ``(parent, ref)`` pairs that do not."""
    children: dict[str, tuple[str, ...]] = {}
    unresolved: list[tuple[str, str]] = []
    for parent in sorted(groupings_by_name, key=str.casefold):
        refs: list[str] = []
        for member in groupings_by_name[parent].get("members", []) or []:
            if member.get("member_type") != "GROUPING" or not member.get("member"):
                continue
            ref = str(member["member"])
            if ref in groupings_by_name:
                refs.append(ref)
            else:
                unresolved.append((parent, ref))
        if refs:
            children[parent] = tuple(sorted(refs, key=str.casefold))
    return children, tuple(unresolved)


def nested_pairs(
    children_by_parent: Mapping[str, Iterable[str]],
) -> set[tuple[str, str]]:
    """Every two groupings that declared nesting connects, at any depth, as a pair
    in each order."""
    pairs: set[tuple[str, str]] = set()
    for top in children_by_parent:
        below: set[str] = set()
        queue = [top]
        while queue:
            for child in children_by_parent.get(queue.pop(), ()):
                if child not in below:
                    below.add(child)
                    queue.append(child)
        pairs |= {(top, name) for name in below} | {(name, top) for name in below}
    return pairs


def compute_nesting_report(
    groupings_by_name: dict[str, dict],
    *,
    threshold: float = 0.5,
) -> NestingReport:
    """Compare every grouping's expanded disease-member set with every other.

    A pair ``(parent, child)`` is a **containment** when every disease the
    child holds is also held by the parent; a **near-containment** when at
    least ``threshold`` of them are. Two groupings with identical member sets
    are reported once, as ``equal_sets``, in name order — neither is obviously
    the parent. A pair that declared nesting already connects is left out: at
    any depth, because the containment follows from it, and in either
    direction, because declaring the reverse too would make a cycle.
    """
    children_by_parent, unresolved = declared_nestings(groupings_by_name)
    declared = nested_pairs(children_by_parent)
    parents_by_child: dict[str, list[str]] = {}
    for parent, kids in children_by_parent.items():
        for child in kids:
            parents_by_child.setdefault(child, []).append(parent)

    names = sorted(groupings_by_name, key=str.casefold)
    member_sets = {
        name: expanded_disease_members(name, groupings_by_name) for name in names
    }

    containments: list[NestingCandidate] = []
    near: list[NestingCandidate] = []
    for parent in names:
        parent_set = member_sets[parent]
        for child in names:
            if child == parent or (parent, child) in declared:
                continue
            child_set = member_sets[child]
            if not child_set or not parent_set:
                continue
            shared = child_set & parent_set
            if not shared:
                continue
            equal = child_set == parent_set
            if equal and child.casefold() < parent.casefold():
                continue  # reported once, from the other direction
            if len(parent_set) < len(child_set):
                continue  # the smaller set cannot be the parent
            candidate = NestingCandidate(
                parent=parent,
                child=child,
                parent_count=len(parent_set),
                child_count=len(child_set),
                shared_members=tuple(sorted(shared)),
                missing_members=tuple(sorted(child_set - parent_set)),
                equal_sets=equal,
            )
            if candidate.is_containment:
                containments.append(candidate)
            elif candidate.fraction >= threshold:
                near.append(candidate)

    connected = set(children_by_parent) | set(parents_by_child)
    return NestingReport(
        children_by_parent=children_by_parent,
        parents_by_child={
            child: tuple(sorted(parents, key=str.casefold))
            for child, parents in sorted(parents_by_child.items())
        },
        containments=tuple(containments),
        near_containments=tuple(
            sorted(
                near,
                key=lambda c: (-c.fraction, c.parent.casefold(), c.child.casefold()),
            )
        ),
        standalone=tuple(name for name in names if name not in connected),
        unresolved=unresolved,
    )


def _report_nesting(paths: list[str], threshold: float) -> int:
    groupings_by_name, selected_names = _load_groupings_for_report(paths)
    report = compute_nesting_report(groupings_by_name, threshold=threshold)
    selected = set(selected_names)

    def wanted(*names: str) -> bool:
        return not paths or any(n in selected for n in names)

    print(
        f"Declared nesting: {len(report.children_by_parent)} parent grouping(s), "
        f"{report.edge_count} nested relation(s), "
        f"{len(report.parents_by_child)} nested grouping(s)"
    )
    for parent, kids in report.children_by_parent.items():
        if not wanted(parent, *kids):
            continue
        print(f"  {parent}")
        for child in kids:
            size = len(expanded_disease_members(child, groupings_by_name))
            print(f"    - {child} ({size})")
    for parent, ref in report.unresolved:
        if wanted(parent):
            print(f"  ! {parent}: GROUPING member {ref!r} does not resolve")

    shown = [c for c in report.containments if wanted(c.parent, c.child)]
    print(
        f"\nUndeclared containment ({len(shown)}): every expanded disease member of "
        "the first grouping is also a member of the second, and no declared "
        "nesting connects them. A lead, not a ruling — read both rationales."
    )
    for c in shown:
        rel = "=" if c.equal_sets else "⊆"
        print(f"  {c.child} ({c.child_count}) {rel} {c.parent} ({c.parent_count})")

    shown = [c for c in report.near_containments if wanted(c.parent, c.child)]
    print(f"\nNear-containment (>= {threshold:.0%} of the smaller set): {len(shown)}")
    for c in shown:
        missing = ", ".join(c.missing_members)
        print(
            f"  {c.fraction:.0%} {c.child} ({c.child_count}) in {c.parent} "
            f"({c.parent_count}); not in parent: {missing}"
        )

    standalone = [n for n in report.standalone if wanted(n)]
    print(f"\nStandalone (neither a parent nor nested): {len(standalone)}")
    for name in standalone:
        print(f"  {name}")
    return 0


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #


def _load_groupings_for_report(paths: list[str]) -> tuple[dict[str, dict], list[str]]:
    """Load all groupings for nested expansion and select report targets."""
    all_paths = sorted(glob.glob(str(_PATHS.get("GROUPINGS_DIR") / "*.yaml")))
    if not paths:
        groupings = load_groupings_by_name(all_paths)
        return groupings, sorted(groupings)

    groupings = load_groupings_by_name([*all_paths, *paths])
    selected = sorted(load_groupings_by_name(paths))
    return groupings, selected


def _report_overlaps(paths: list[str], show_zero_overlaps: bool) -> int:
    groupings_by_name, selected_names = _load_groupings_for_report(paths)
    if len(selected_names) < 2:
        print("Need at least two grouping files to compute overlaps.")
        return 0

    all_overlaps = compute_grouping_overlaps(
        groupings_by_name, selected_names=selected_names, include_zero=True
    )
    nonzero = [o for o in all_overlaps if o.overlap_count]
    rows = all_overlaps if show_zero_overlaps else nonzero

    print("\n=== Grouping disease-member overlaps ===")
    print(
        f"  groupings: {len(selected_names)}; pairs checked: {len(all_overlaps)}; "
        f"non-zero overlaps: {len(nonzero)}"
    )

    if not rows:
        print("  no disease-member overlaps")
        return 0

    print(
        "  overlap_count\trelation\tgrouping_a\tmember_count_a\t"
        "grouping_b\tmember_count_b\tshared_members"
    )
    for overlap in sorted(
        rows,
        key=lambda o: (
            -o.overlap_count,
            o.relation,
            o.grouping_a.casefold(),
            o.grouping_b.casefold(),
        ),
    ):
        shared = "; ".join(overlap.shared_members) if overlap.shared_members else "-"
        print(
            f"  {overlap.overlap_count}\t{overlap.relation}\t"
            f"{overlap.grouping_a}\t{overlap.member_count_a}\t"
            f"{overlap.grouping_b}\t{overlap.member_count_b}\t{shared}"
        )
    return 0


def _report(paths: list[str], strict: bool) -> int:
    index = load_disease_index()
    groupings_by_name, _selected = _load_groupings_for_report(paths)
    module_nodes = module_node_names()
    exit_code = 0
    for path in paths:
        with open(path) as f:
            grouping = safe_load(f)
        name = grouping.get("name", Path(path).stem)
        print(f"\n=== {name} ({Path(path).name}) ===")

        # Tier 1: structural lint and foreign keys (always gating under
        # --strict). A grouping-only PR runs no pytest lane, so the FK checks
        # the test suite also makes are repeated here where CI can reach them.
        lint_errors: list[str] = []
        for ci, criteria in enumerate(grouping.get("membership_criteria", []) or []):
            lint_errors.extend(
                lint_criterion(
                    criteria.get("logic"), f"membership_criteria[{ci}].logic"
                )
            )
        lint_errors.extend(
            lint_grouping_references(
                grouping,
                disease_names=set(index),
                grouping_names=set(groupings_by_name),
                module_nodes=module_nodes,
            )
        )
        # A criterion term with no committed closure evaluates to UNKNOWN,
        # which under --strict is a gap the audit cannot see through: the
        # cache must be built before a NECESSARY criterion can be audited.
        uncached = uncached_closure_terms(grouping)
        if uncached and strict:
            lint_errors.append(
                "closure cache missing "
                + ", ".join(uncached)
                + " (run `just build-grouping-closure-cache` and commit cache/closure/)"
            )
        if lint_errors:
            exit_code = 1
            print("  STRUCTURAL ERRORS:")
            for e in lint_errors:
                print(f"    - {e}")
        else:
            print("  structure: OK")
        if uncached and not strict:
            print(
                "  closure cache missing (leaves evaluate UNKNOWN): "
                + ", ".join(uncached)
            )

        advisories: list[str] = []
        for ci, criteria in enumerate(grouping.get("membership_criteria", []) or []):
            advisories.extend(
                lint_criterion_advisories(
                    criteria.get("logic"), f"membership_criteria[{ci}].logic"
                )
            )
        if advisories:
            # Never gating, including under --strict: these are conventions,
            # not errors, and existing groupings legitimately do not follow them.
            print("  advisories:")
            for a in advisories:
                print(f"    ~ {a}")

        # Tier 2: advisory membership audit.
        conflicts = find_criteria_conflicts(grouping, index)
        for ev in evaluate_grouping(grouping, index, groupings_by_name):
            via = f" (via {ev.via})" if ev.via else ""
            failed = ev.result is Satisfaction.NOT_SATISFIED
            note = ""
            if failed and ev.member in conflicts:
                note = " (criteria conflict, see below)"
            print(
                f"  [criteria {ev.criteria_index} {ev.semantics or '-'}] "
                f"{ev.member}{via}: {ev.result.value}{note}"
            )
            for desc, res in ev.leaves:
                if res is not Satisfaction.SATISFIED:
                    print(f"      - {res.value}: {desc}")
            for miss in ev.anchor_misses:
                # Never gating, including under --strict: an OR-sibling miss is
                # the disjunction working as designed, not a contradiction.
                print(f"      ~ CONFORMS_ELSEWHERE_IN_MODULE: {miss}")
            if ev.anchor_exact_result is not None:
                print(
                    f"      ~ block verdict would be "
                    f"{ev.anchor_exact_result.value} if the #Node anchors were "
                    f"honoured (see #9403)"
                )
            if strict and failed:
                exit_code = 1

        if conflicts:
            exact = find_criteria_conflicts(grouping, index, anchor_exact=True)
            print(
                "  criteria conflicts (no member list satisfies both blocks; change "
                "the criteria or the entry):"
            )
            for name, (accepted_by, rejected_by) in conflicts.items():
                print(
                    f"    ! {name}: satisfies criteria {', '.join(map(str, accepted_by))}, "
                    f"fails criteria {', '.join(map(str, rejected_by))}"
                )
                if name not in exact:
                    print(
                        "      ~ no conflict if the #Node anchors were honoured "
                        "(see #9403)"
                    )
            if strict and conflicts.keys() & exact.keys():
                exit_code = 1

        candidates = find_candidate_members(grouping, index, groupings_by_name)
        if candidates:
            print("  candidate members (satisfy sufficient criteria, not listed):")
            for c in candidates:
                print(f"    + {c}")
    return exit_code


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Lint and audit disease grouping membership criteria."
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="Grouping YAML files (default: all of kb/groupings/).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help=(
            "Exit non-zero on structural errors, NOT_SATISFIED members or "
            "criteria that conflict."
        ),
    )
    parser.add_argument(
        "--overlaps",
        action="store_true",
        help=(
            "Compute all pairwise overlaps between grouping disease-member sets. "
            "Nested GROUPING members are expanded."
        ),
    )
    parser.add_argument(
        "--show-zero-overlaps",
        action="store_true",
        help="With --overlaps, include disjoint pairs in the report.",
    )
    parser.add_argument(
        "--nesting",
        action="store_true",
        help=(
            "Report the declared grouping-of-grouping forest and the undeclared "
            "containments between grouping disease-member sets (advisory)."
        ),
    )
    parser.add_argument(
        "--nesting-threshold",
        type=float,
        default=0.5,
        help=(
            "With --nesting, also list pairs where at least this fraction of the "
            "smaller grouping's members sit inside the larger one (default 0.5)."
        ),
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help=(
            "Never contact an ontology: read term closures from cache/closure/ "
            "only. A criterion term absent from the cache evaluates to UNKNOWN "
            "(and is a structural error under --strict). Deterministic; what CI runs."
        ),
    )
    parser.add_argument(
        "--build-closure-cache",
        action="store_true",
        help=(
            "Fetch the is_a/part_of closure of every HP/GO criterion term in the "
            "given groupings (default: all) and write cache/closure/<prefix>.csv. "
            "Append-only: only uncached terms are fetched unless --refresh."
        ),
    )
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="With --build-closure-cache, re-fetch every cited term.",
    )
    parser.add_argument(
        "--prune",
        action="store_true",
        help=(
            "With --build-closure-cache, drop cached terms no grouping cites. "
            "Only valid without explicit paths: pruning against a subset would "
            "drop closures the other groupings still need."
        ),
    )
    args = parser.parse_args(argv)
    if args.prune and args.paths:
        parser.error(
            "--prune walks all of kb/groupings/ to decide what is still cited; "
            "drop the explicit paths"
        )
    set_live_lookup_enabled(not args.offline)
    if args.overlaps:
        return _report_overlaps(args.paths, args.show_zero_overlaps)
    if args.nesting:
        return _report_nesting(args.paths, args.nesting_threshold)

    paths = args.paths or sorted(glob.glob(str(_PATHS.get("GROUPINGS_DIR") / "*.yaml")))
    if not paths:
        print("No grouping files found.")
        return 0
    if args.build_closure_cache:
        return _build_closure_cache_cli(paths, refresh=args.refresh, prune=args.prune)
    return _report(paths, args.strict)


def _build_closure_cache_cli(paths: list[str], *, refresh: bool, prune: bool) -> int:
    if not _live_lookup_enabled:
        print("--build-closure-cache needs ontology access; drop --offline.")
        return 2
    report = build_closure_cache(paths, refresh=refresh, prune=prune)
    for prefix, count in sorted(report.written.items()):
        print(f"{closure_cache_path(prefix)}: {count} terms")
    print(
        f"fetched {len(report.fetched)}, failed {len(report.failed)}, "
        f"dropped {len(report.dropped)}"
    )
    if report.failed:
        print("could not fetch a closure for:")
        for term in report.failed:
            print(f"  - {term}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
