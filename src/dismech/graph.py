"""
Build causal graphs from disorder data and generate Mermaid diagrams and
interactive D3.js pathograph JSON.

This module extracts nodes (named elements) and edges (downstream/sequelae/readout
relationships) from disorder YAML data, performs referential integrity checks, and
generates Mermaid flowchart code and pathograph JSON for visualization.
"""

import json
import sys
from collections import defaultdict
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, NamedTuple

from dismech.yaml_io import safe_load


@dataclass
class NodeInfo:
    """Information about a node in the causal graph."""

    name: str
    node_type: str  # pathophysiology, phenotype, environmental, genetic, treatment, biochemical, experimental_model, computational_model
    description: str | None = None


@dataclass
class Edge:
    """An edge in the causal graph."""

    source: str
    target: str
    predicate: str  # causes, leads_to
    source_type: str
    description: str | None = None
    relationship: str | None = None
    direction: str | None = None
    endpoint_context: str | None = None
    fidelity: str | None = None
    limitations: str | None = None
    hypothesis_groups: list[str] = field(default_factory=list)
    causal_link_type: str | None = None
    intermediate_mechanisms: list[str] = field(default_factory=list)


@dataclass
class CausalGraph:
    """A causal graph with nodes, edges, and integrity issues."""

    nodes: dict[str, NodeInfo] = field(default_factory=dict)
    edges: list[Edge] = field(default_factory=list)
    # targets with no matching node
    orphan_targets: set[str] = field(default_factory=set)
    integrity_issues: list[str] = field(default_factory=list)


# Node type to Mermaid fill color mapping
NODE_COLORS = {
    "pathophysiology": "#dbeafe",  # blue-100
    "phenotype": "#fef3c7",  # amber-100
    "environmental": "#dcfce7",  # green-100
    "genetic": "#f3e8ff",  # purple-100
    "treatment": "#fce7f3",  # pink-100
    "biochemical": "#e0e7ff",  # indigo-100
    "experimental_model": "#ccfbf1",  # teal-100
    "animal_model": "#ede9fe",  # violet-100
    "computational_model": "#ecfccb",  # lime-100
    "orphan": "#fee2e2",  # red-100 for unmatched targets
}

# EnvironmentalEffectEnum value to pathograph edge predicate. A protective or
# merely predisposing exposure must not be drawn as if it triggered the
# mechanism, so the effect is carried in the predicate itself.
ENVIRONMENTAL_EFFECT_PREDICATES = {
    "TRIGGERS": "triggers",
    "EXACERBATES": "exacerbates",
    "PREDISPOSES": "predisposes_to",
    "PROTECTS_AGAINST": "protects_against",
    "MODULATES": "modulates",
}

# Used when environmental_effect is absent: a direction-neutral link, so an
# unqualified exposure is never silently asserted to be causative.
DEFAULT_ENVIRONMENTAL_PREDICATE = "influences"

# Every predicate an environmental edge can carry, for consumers that reason
# about them as a group (export styling, QC coverage) rather than one at a time.
ENVIRONMENTAL_PREDICATES: frozenset[str] = frozenset(
    ENVIRONMENTAL_EFFECT_PREDICATES.values()
) | {DEFAULT_ENVIRONMENTAL_PREDICATE}

# ModelMechanismRelationshipEnum value to pathograph edge predicate, following
# the same principle as ENVIRONMENTAL_EFFECT_PREDICATES: the predicate carries
# the semantics. A model curated as NOT reproducing a mechanism must not be
# drawn as an ordinary "models" arrow, which would invert the curated claim.
MODEL_RELATIONSHIP_PREDICATES = {
    "RECAPITULATES": "models",
    "PARTIALLY_RECAPITULATES": "partially_models",
    "FAILS_TO_RECAPITULATE": "fails_to_model",
    "PERTURBS": "perturbs",
    "MEASURES": "measures",
    "RESCUES": "rescues",
}

# Used when `relationship` is absent, which is every model link curated before
# the slot existed. Keeps those edges exactly as they were.
DEFAULT_MODEL_PREDICATE = "models"


def model_edge_predicate(relationship: Any) -> str:
    """Map a ModelMechanismLink relationship onto its edge predicate."""
    if isinstance(relationship, str):
        return MODEL_RELATIONSHIP_PREDICATES.get(
            relationship.upper(), DEFAULT_MODEL_PREDICATE
        )
    return DEFAULT_MODEL_PREDICATE


# TreatmentEffectEnum value to pathograph edge predicate. Only the two negative
# values change the predicate: a treatment curated as not working, or as making
# the node worse, must not be drawn as a "targets" arrow (#10151). The five
# therapeutic values stay on "targets" and are told apart by export styling.
# "worsens" rather than "exacerbates" because the latter is in
# qc_plugins.CAUSAL_PREDICATES: a drug must not count as the mechanism that
# explains a phenotype.
NEGATIVE_TREATMENT_EFFECT_PREDICATES = {
    "NO_EFFECT": "no_effect_on",
    "EXACERBATES": "worsens",
}

DEFAULT_TREATMENT_PREDICATE = "targets"


def treatment_edge_predicate(treatment_effect: Any) -> str:
    """Map a target_mechanisms link's treatment_effect onto its edge predicate."""
    if isinstance(treatment_effect, str):
        return NEGATIVE_TREATMENT_EFFECT_PREDICATES.get(
            treatment_effect, DEFAULT_TREATMENT_PREDICATE
        )
    return DEFAULT_TREATMENT_PREDICATE


def negated_treatment_targets(treatment: dict[str, Any]) -> set[str]:
    """Targets whose every link from this treatment is a negative claim.

    A ``target_phenotypes`` row resolving to one of these would draw a "treats"
    arrow the entry itself denies, so the graph omits it.
    """
    negative: set[str] = set()
    other: set[str] = set()
    for link in treatment.get("target_mechanisms", []) or []:
        if not isinstance(link, dict) or "target" not in link:
            continue
        is_negative = (
            treatment_edge_predicate(link.get("treatment_effect"))
            != DEFAULT_TREATMENT_PREDICATE
        )
        (negative if is_negative else other).add(link["target"])
    return negative - other


def _sanitize_node_id(name: str) -> str:
    """Convert a node name to a valid Mermaid node ID."""
    # Replace problematic characters with underscores
    sanitized = (
        name.replace(" ", "_").replace("-", "_").replace("(", "").replace(")", "")
    )
    sanitized = sanitized.replace(",", "").replace("/", "_").replace("'", "")
    # Ensure it starts with a letter
    if sanitized and not sanitized[0].isalpha():
        sanitized = "N_" + sanitized
    return sanitized


def _escape_label(name: str) -> str:
    """Escape a node label for Mermaid."""
    # Escape quotes and other special characters in labels
    return name.replace('"', "'")


def _normalize_lookup_key(value: Any) -> str | None:
    """Normalize a lookup key for cross-section matching."""
    text = str(value).strip().lower() if value is not None else ""
    return text or None


def _descriptor_lookup_keys(descriptor: Any) -> set[str]:
    """Collect normalized lookup keys from a descriptor-like object."""
    if not isinstance(descriptor, dict):
        return set()

    term = descriptor.get("term")
    values = [descriptor.get("preferred_term")]
    if isinstance(term, dict):
        values.extend([term.get("label"), term.get("id")])

    keys = set()
    for value in values:
        key = _normalize_lookup_key(value)
        if key:
            keys.add(key)
    return keys


def _name_lookup_key(value: Any) -> set[str]:
    """Use compact, gene-like names as lookup keys when no structured term exists."""
    if not isinstance(value, str):
        return set()
    name = value.strip()
    if not name:
        return set()
    if len(name) > 20 or not all(ch.isalnum() or ch in {"-", "_"} for ch in name):
        return set()
    key = _normalize_lookup_key(name)
    return {key} if key else set()


def _gene_lookup_keys(
    item: dict[str, Any],
    *,
    allow_name_fallback: bool = False,
    include_genetic_context: bool = False,
) -> set[str]:
    """Collect structured gene identifiers from an item.

    ``include_genetic_context`` also reads the gene a pathophysiology node
    records under ``genetic_context`` (issue #11999).
    """
    keys: set[str] = set()

    keys.update(_descriptor_lookup_keys(item.get("gene")))
    keys.update(_descriptor_lookup_keys(item.get("gene_term")))

    for gene in item.get("genes", []) or []:
        keys.update(_descriptor_lookup_keys(gene))

    genetic_context = item.get("genetic_context")
    if include_genetic_context and isinstance(genetic_context, dict):
        keys.update(_descriptor_lookup_keys(genetic_context.get("gene")))
        for gene in genetic_context.get("genes", []) or []:
            keys.update(_descriptor_lookup_keys(gene))

    # An explicitly regional record can have a short gene-like name (e.g. ZRS).
    # Its name alone does not become a gene identifier; real descriptors above
    # still work when a gene record also describes an affected subregion.
    if allow_name_fallback and not keys and not item.get("affected_regions"):
        keys.update(_name_lookup_key(item.get("name")))

    return keys


def _coerce_string_list(value: Any) -> list[str]:
    """Normalize schema values that may be absent, scalar, or multivalued."""
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item) for item in value if item is not None and str(item).strip()]
    if isinstance(value, str):
        return [value] if value.strip() else []
    return [str(value)]


_NON_CONTRIBUTING_RELATIONSHIP_TYPES = {
    "BIOMARKER",
    "DISPUTED",
    "MODIFIER",
    "PROTECTIVE",
    "REFUTED",
    "UNKNOWN",
}
_NON_CONTRIBUTING_ASSOCIATION_WORDS = {
    "biomarker",
    "disputed",
    "modifier",
    "protective",
    "refuted",
    "unknown",
}


def _genetic_item_infers_mechanism_edges(item: dict[str, Any]) -> bool:
    """Return whether a genetic item should auto-link to matching mechanisms."""
    relationship_type = item.get("relationship_type")
    if isinstance(relationship_type, str):
        return relationship_type.upper() not in _NON_CONTRIBUTING_RELATIONSHIP_TYPES

    association = item.get("association")
    if not isinstance(association, str):
        return True

    words = {
        word.strip().lower()
        for word in association.replace("-", " ").replace("_", " ").split()
    }
    return not bool(words & _NON_CONTRIBUTING_ASSOCIATION_WORDS)


def _build_section_lookup(
    items: list[Any], descriptor_key: str | None = None
) -> dict[str, str]:
    """Build a normalized lookup from labels/term IDs to a canonical item name."""
    lookup: dict[str, str] = {}

    for item in items:
        if not isinstance(item, dict):
            continue
        name = item.get("name")
        if not name:
            continue

        keys: set[str] = set()
        name_key = _normalize_lookup_key(name)
        if name_key:
            keys.add(name_key)
        if descriptor_key:
            keys.update(_descriptor_lookup_keys(item.get(descriptor_key)))

        for key in keys:
            lookup.setdefault(key, name)

    return lookup


def _resolve_descriptor_target(
    descriptor: dict[str, Any], lookup: dict[str, str]
) -> str | None:
    """Resolve a descriptor to a canonical named item if possible."""
    for key in _descriptor_lookup_keys(descriptor):
        if key in lookup:
            return lookup[key]
    return None


def iter_variant_items(
    disorder: dict[str, Any],
) -> list[tuple[str | None, dict[str, Any]]]:
    """Iterate over disease-level and gene-nested variants.

    Public because it is the parity contract between the pathograph and the
    HTML renderer: both must walk exactly the same variants or a variant node
    ends up with no card (see issues #8037, #8032).
    """
    items: list[tuple[str | None, dict[str, Any]]] = []

    for variant in disorder.get("variants", []) or []:
        if isinstance(variant, dict):
            items.append((None, variant))

    for genetic_item in disorder.get("genetic", []) or []:
        if not isinstance(genetic_item, dict):
            continue
        parent_name = genetic_item.get("name")
        for variant in genetic_item.get("variants", []) or []:
            if isinstance(variant, dict):
                items.append((parent_name, variant))

    return items


# Sections that contribute named elements as graph nodes.
NODE_SECTIONS: tuple[tuple[str, str], ...] = (
    ("pathophysiology", "pathophysiology"),
    ("phenotypes", "phenotype"),
    ("environmental", "environmental"),
    ("genetic", "genetic"),
    ("treatments", "treatment"),
    ("biochemical", "biochemical"),
    ("experimental_models", "experimental_model"),
    ("computational_models", "computational_model"),
)


class GraphNodeRow(NamedTuple):
    """One YAML row that becomes a pathograph node, before name-keying.

    ``source`` is the section the row came from (``animal_models`` and
    ``variants`` included). ``subtype`` is the row's ``subtype:`` value, or
    ``None``. Kept so :func:`find_name_collisions` can say *which* rows a
    shared name merged, which :func:`collect_graph_nodes` cannot: its dict
    keeps only the last one.
    """

    name: str
    node_type: str
    source: str
    subtype: str | None
    description: str | None


def iter_graph_node_rows(disorder: dict[str, Any]) -> Iterator[GraphNodeRow]:
    """Every row that becomes a pathograph node, in insertion order.

    The single definition of "which rows are nodes", shared by
    :func:`collect_graph_nodes` and :func:`find_name_collisions` so the two
    cannot drift apart (the drift :func:`collect_graph_nodes` documents
    already happened once between the graph and ``check_causal_targets``).
    """
    for section_key, node_type in NODE_SECTIONS:
        for item in disorder.get(section_key, []) or []:
            if isinstance(item, dict) and "name" in item:
                yield GraphNodeRow(
                    name=item["name"],
                    node_type=node_type,
                    source=section_key,
                    subtype=item.get("subtype"),
                    description=item.get("description"),
                )

    # Animal models cannot ride the loop above: `name` is optional on
    # AnimalModel, so their node identity comes from animal_model_label(), which
    # falls back to genotype/species. As with the other model sections, a model
    # only becomes a node if some edge uses it -- i.e. if it declares
    # `modeled_mechanisms` -- so entries without mechanism links stay out of the
    # graph entirely.
    for item in disorder.get("animal_models", []) or []:
        if not isinstance(item, dict):
            continue
        label = animal_model_label(item)
        if not label:
            continue
        yield GraphNodeRow(
            name=label,
            node_type="animal_model",
            source="animal_models",
            subtype=None,
            description=item.get("description"),
        )

    for _parent_name, variant in iter_variant_items(disorder):
        name = variant.get("name")
        if not name:
            continue
        yield GraphNodeRow(
            name=name,
            node_type="genetic",
            source="variants",
            subtype=variant.get("subtype"),
            description=variant.get("description"),
        )


def collect_graph_nodes(disorder: dict[str, Any]) -> dict[str, NodeInfo]:
    """Every name that can be the target of a bare-name pathograph edge.

    Split out of :func:`build_causal_graph` so that the CI gate over bare
    targets (``scripts/check_causal_targets.py``) resolves against exactly the
    node set the graph builds, rather than a hand-copied subset of it. That
    duplication had already drifted: the gate mirrored the eight
    :data:`NODE_SECTIONS` but not the two sources below, leaving 1,813 real node
    names KB-wide invisible to it, so a bare target legitimately naming an
    animal model or a variant would have been reported as dangling.

    Keyed on ``name``, so two rows sharing a name become one node and the last
    row wins (issue #15443). :func:`find_name_collisions` reports where that
    happens.
    """
    nodes: dict[str, NodeInfo] = {}
    for row in iter_graph_node_rows(disorder):
        nodes[row.name] = NodeInfo(
            name=row.name,
            node_type=row.node_type,
            description=row.description,
        )
    return nodes


class NameCollision(NamedTuple):
    """Several node rows sharing one ``name``, up to capitalisation.

    Rows spelling it identically render as one node, so all but the last are
    dropped; rows differing only in case render as one node each, so one
    feature is drawn twice (#21687). ``case_differing`` tells those apart.

    ``kind`` says why, because the three have different fixes:

    ``UNSTRATIFIED``
        Rows in one section that are not told apart by ``subtype:`` (no
        subtype on at least one row, or two rows with the same subtype).
        Usually an accident: the rows should be merged or renamed.
    ``STRATIFIED``
        Rows in one section, each with a different ``subtype:``, which is the
        stratification CLAUDE.md asks for. Where the rows spell the name
        identically the flat name namespace cannot show them as separate
        nodes; that is a limit of the graph, not a curation defect.
    ``CROSS_SECTION``
        Rows in different sections (most often a pathophysiology node and a
        phenotype with the same name). Where the rows spell the name
        identically that is also one node, and an edge between the two becomes
        a self-loop.

    ``name`` is the first colliding row's name. Rows are grouped case
    insensitively (issue #21687), so when ``case_differing`` is true the other
    rows spell it differently; ``names`` lists every spelling.
    """

    name: str
    kind: str
    rows: tuple[GraphNodeRow, ...]

    @property
    def lost_rows(self) -> int:
        """Rows beyond the first sharing this name.

        This is the raw row count and is **not** the number the graph drops --
        a group holding both an exact repeat and a differing spelling splits
        between the two consequences. Use ``rows_merged_away`` and
        ``extra_nodes_drawn``, which separate them (#21687); this stays for the
        TSV column of the same name.
        """
        return len(self.rows) - 1

    @property
    def rows_merged_away(self) -> int:
        """Rows the graph drops: repeats *within* one spelling.

        Each distinct spelling is its own node id, so only the rows sharing a
        spelling collapse into one another.
        """
        return len(self.rows) - len(self.names)

    @property
    def extra_nodes_drawn(self) -> int:
        """Nodes beyond the first that one feature is drawn as.

        Zero when every row spells the name identically. Otherwise the graph
        keeps one node per spelling, so a reader sees the same feature repeated
        with its edges split between the copies.
        """
        return len(self.names) - 1

    @property
    def names(self) -> tuple[str, ...]:
        """Each distinct spelling, in the order the rows were read."""
        seen: dict[str, None] = {}
        for row in self.rows:
            seen.setdefault(row.name, None)
        return tuple(seen)

    @property
    def case_differing(self) -> bool:
        """True when the rows do not spell the shared name identically.

        These were invisible until #21687: ``dismech.graph`` keys on the
        literal ``name``, so ``Short Stature`` and ``Short stature`` are two
        nodes and the edge between them draws an arrow between what a reader
        sees as one concept written twice -- while
        ``list-disconnected-phenotypes`` counts the phenotype as *connected*,
        because an edge does point at it.
        """
        return len(self.names) > 1


def find_name_collisions(disorder: dict[str, Any]) -> list[NameCollision]:
    """Every name more than one node row shares, classified (issue #15443).

    Rows are first grouped by section, so a name can yield more than one
    collision: two unstratified phenotype rows that also share their name with
    a pathophysiology node are reported as ``UNSTRATIFIED`` (the phenotype
    pair) *and* ``CROSS_SECTION`` (all three rows). Classifying the name as a
    whole would let the cross-section match hide the gated within-section one.

    Names are grouped case insensitively (issue #21687), and such a group goes
    in the same classes rather than a new one, because a reader of the page
    cannot tell the spellings apart either way. The *consequence* differs from
    an exact match and is not interchangeable with it: the graph keys on the
    literal string, so rows differing only in capitalisation stay separate
    nodes and nothing is dropped -- one feature is drawn twice, its edges split
    between them. ``case_differing`` tells the two apart; a group can hold
    both, so ``rows_merged_away`` and ``extra_nodes_drawn`` give one count
    each rather than splitting ``lost_rows`` between them.
    """
    by_name: dict[str, list[GraphNodeRow]] = {}
    for row in iter_graph_node_rows(disorder):
        by_name.setdefault(row.name.casefold(), []).append(row)
    collisions: list[NameCollision] = []
    for rows in by_name.values():
        if len(rows) < 2:
            continue
        name = rows[0].name
        by_source: dict[str, list[GraphNodeRow]] = {}
        for row in rows:
            by_source.setdefault(row.source, []).append(row)
        for section_rows in by_source.values():
            if len(section_rows) < 2:
                continue
            subtypes = [row.subtype for row in section_rows]
            distinct = all(subtypes) and len(set(subtypes)) == len(subtypes)
            kind = "STRATIFIED" if distinct else "UNSTRATIFIED"
            collisions.append(
                NameCollision(
                    name=section_rows[0].name, kind=kind, rows=tuple(section_rows)
                )
            )
        if len(by_source) > 1:
            collisions.append(
                NameCollision(name=name, kind="CROSS_SECTION", rows=tuple(rows))
            )
    return collisions


def build_causal_graph(disorder: dict[str, Any]) -> CausalGraph:
    """
    Build a causal graph from disorder data.

    Collects nodes from named elements in various sections and edges from
    downstream/sequelae relationships. Checks referential integrity.

    Args:
        disorder: Parsed disorder YAML data

    Returns:
        CausalGraph with nodes, edges, and any integrity issues
    """
    graph = CausalGraph()
    graph.nodes.update(collect_graph_nodes(disorder))

    phenotype_lookup = _build_section_lookup(
        disorder.get("phenotypes", []) or [], descriptor_key="phenotype_term"
    )

    # Two gene indexes over pathophysiology nodes. A `genetic` record is a
    # gene-level claim, so it also matches a node that records its gene under
    # `genetic_context`. A variant is one event; `genetic_context` usually
    # describes one specific lesion, so matching a variant against it by gene
    # alone would wire it to every same-gene lesion node (two MEF2C-AS1
    # breakpoint nodes, for example). Variants keep the narrower index.
    pathophysiology_by_gene_key: dict[str, set[str]] = defaultdict(set)
    pathophysiology_by_gene_key_with_context: dict[str, set[str]] = defaultdict(set)
    for item in disorder.get("pathophysiology", []) or []:
        if not isinstance(item, dict):
            continue
        source = item.get("name")
        if not source:
            continue
        for key in _gene_lookup_keys(item):
            pathophysiology_by_gene_key[key].add(source)
        for key in _gene_lookup_keys(item, include_genetic_context=True):
            pathophysiology_by_gene_key_with_context[key].add(source)

    genetic_nodes_by_gene_key: dict[str, set[str]] = defaultdict(set)
    for item in disorder.get("genetic", []) or []:
        if not isinstance(item, dict):
            continue
        source = item.get("name")
        if not source:
            continue
        for key in _gene_lookup_keys(item, allow_name_fallback=True):
            genetic_nodes_by_gene_key[key].add(source)

    # Collect edges from pathophysiology downstream
    for item in disorder.get("pathophysiology", []) or []:
        if not isinstance(item, dict):
            continue
        source = item.get("name")
        if not source:
            continue

        downstream = item.get("downstream", []) or []
        for edge_item in downstream:
            if isinstance(edge_item, dict) and "target" in edge_item:
                target = edge_item["target"]
                graph.edges.append(
                    Edge(
                        source=source,
                        target=target,
                        predicate="causes",
                        source_type="pathophysiology",
                        description=edge_item.get("description"),
                        hypothesis_groups=_coerce_string_list(
                            edge_item.get("hypothesis_groups")
                        ),
                        causal_link_type=edge_item.get("causal_link_type"),
                        intermediate_mechanisms=_coerce_string_list(
                            edge_item.get("intermediate_mechanisms")
                        ),
                    )
                )

    # Collect edges from phenotype sequelae
    for item in disorder.get("phenotypes", []) or []:
        if not isinstance(item, dict):
            continue
        source = item.get("name")
        if not source:
            continue

        sequelae = item.get("sequelae", []) or []
        for edge_item in sequelae:
            if isinstance(edge_item, dict) and "target" in edge_item:
                target = edge_item["target"]
                graph.edges.append(
                    Edge(
                        source=source,
                        target=target,
                        predicate="leads_to",
                        source_type="phenotype",
                        description=edge_item.get("description"),
                        hypothesis_groups=_coerce_string_list(
                            edge_item.get("hypothesis_groups")
                        ),
                        causal_link_type=edge_item.get("causal_link_type"),
                        intermediate_mechanisms=_coerce_string_list(
                            edge_item.get("intermediate_mechanisms")
                        ),
                    )
                )

    # Collect edges from environmental factors to the mechanisms they act on
    for item in disorder.get("environmental", []) or []:
        if not isinstance(item, dict):
            continue
        source = item.get("name")
        if not source:
            continue

        for link in item.get("influences_mechanisms", []) or []:
            if not isinstance(link, dict) or "target" not in link:
                continue
            graph.edges.append(
                Edge(
                    source=source,
                    target=str(link["target"]),
                    predicate=ENVIRONMENTAL_EFFECT_PREDICATES.get(
                        link.get("environmental_effect"),
                        DEFAULT_ENVIRONMENTAL_PREDICATE,
                    ),
                    source_type="environmental",
                    description=link.get("description"),
                    causal_link_type=link.get("causal_link_type"),
                )
            )

    # Collect edges from treatment links
    for item in disorder.get("treatments", []) or []:
        if not isinstance(item, dict):
            continue
        source = item.get("name")
        if not source:
            continue

        for target_item in item.get("target_mechanisms", []) or []:
            if isinstance(target_item, dict) and "target" in target_item:
                graph.edges.append(
                    Edge(
                        source=source,
                        target=target_item["target"],
                        predicate=treatment_edge_predicate(
                            target_item.get("treatment_effect")
                        ),
                        source_type="treatment",
                        description=target_item.get("description"),
                    )
                )

        negated_targets = negated_treatment_targets(item)
        for descriptor in item.get("target_phenotypes", []) or []:
            if not isinstance(descriptor, dict):
                continue
            target = _resolve_descriptor_target(descriptor, phenotype_lookup)
            if not target or target in negated_targets:
                continue
            graph.edges.append(
                Edge(
                    source=source,
                    target=target,
                    predicate="treats",
                    source_type="treatment",
                )
            )

    # Collect edges from experimental model links
    for item in disorder.get("experimental_models", []) or []:
        if not isinstance(item, dict):
            continue
        source = item.get("name")
        if not source:
            continue

        for link in item.get("modeled_mechanisms", []) or []:
            if isinstance(link, dict) and "target" in link:
                graph.edges.append(
                    Edge(
                        source=source,
                        target=link["target"],
                        predicate=model_edge_predicate(link.get("relationship")),
                        source_type="experimental_model",
                        description=link.get("description"),
                        relationship=link.get("relationship"),
                        fidelity=link.get("fidelity"),
                        limitations=link.get("limitations"),
                    )
                )

    # Collect edges from animal model links
    for item in disorder.get("animal_models", []) or []:
        if not isinstance(item, dict):
            continue
        source = animal_model_label(item)
        if not source:
            continue

        for link in item.get("modeled_mechanisms", []) or []:
            if isinstance(link, dict) and "target" in link:
                graph.edges.append(
                    Edge(
                        source=source,
                        target=link["target"],
                        predicate=model_edge_predicate(link.get("relationship")),
                        source_type="animal_model",
                        description=link.get("description"),
                        relationship=link.get("relationship"),
                        fidelity=link.get("fidelity"),
                        limitations=link.get("limitations"),
                    )
                )

    # Collect edges from computational model links
    for item in disorder.get("computational_models", []) or []:
        if not isinstance(item, dict):
            continue
        source = item.get("name")
        if not source:
            continue

        for link in item.get("modeled_mechanisms", []) or []:
            if isinstance(link, dict) and "target" in link:
                graph.edges.append(
                    Edge(
                        source=source,
                        target=link["target"],
                        predicate=model_edge_predicate(link.get("relationship")),
                        source_type="computational_model",
                        description=link.get("description"),
                        relationship=link.get("relationship"),
                        fidelity=link.get("fidelity"),
                        limitations=link.get("limitations"),
                    )
                )

    # Collect observational biomarker readout links
    for item in disorder.get("biochemical", []) or []:
        if not isinstance(item, dict):
            continue
        biomarker_name = item.get("name")
        if not biomarker_name:
            continue

        for readout in item.get("readouts", []) or []:
            if not isinstance(readout, dict) or "target" not in readout:
                continue
            graph.edges.append(
                Edge(
                    source=str(readout["target"]),
                    target=biomarker_name,
                    predicate="readout",
                    source_type="biochemical",
                    description=readout.get("description")
                    or readout.get("interpretation"),
                    relationship=readout.get("relationship"),
                    direction=readout.get("direction"),
                    endpoint_context=readout.get("endpoint_context"),
                )
            )

    # Collect observational phenotype readout links (investigation/test-result
    # phenotypes reporting on an underlying mechanism, e.g. an abnormal ERG).
    for item in disorder.get("phenotypes", []) or []:
        if not isinstance(item, dict):
            continue
        phenotype_name = item.get("name")
        if not phenotype_name:
            continue

        for readout in item.get("reports_on", []) or []:
            if not isinstance(readout, dict) or "target" not in readout:
                continue
            graph.edges.append(
                Edge(
                    source=str(readout["target"]),
                    target=phenotype_name,
                    predicate="readout",
                    source_type="phenotype",
                    description=readout.get("description")
                    or readout.get("interpretation"),
                    relationship=readout.get("relationship"),
                    direction=readout.get("direction"),
                    endpoint_context=readout.get("endpoint_context"),
                )
            )

    # Collect edges from genetic factors to linked mechanisms
    for item in disorder.get("genetic", []) or []:
        if not isinstance(item, dict):
            continue
        source = item.get("name")
        if not source:
            continue
        if not _genetic_item_infers_mechanism_edges(item):
            continue

        targets: set[str] = set()
        for key in _gene_lookup_keys(item, allow_name_fallback=True):
            targets.update(pathophysiology_by_gene_key_with_context.get(key, set()))

        for target in sorted(targets):
            graph.edges.append(
                Edge(
                    source=source,
                    target=target,
                    predicate="contributes_to",
                    source_type="genetic",
                )
            )

    # Collect edges from variants to their genes or directly linked mechanisms
    for parent_name, variant in iter_variant_items(disorder):
        source = variant.get("name")
        if not source:
            continue

        genetic_targets: set[str] = set()
        # An explicit regulatory target need not overlap the variant sequence.
        # Nesting under that gene is an association, not a sequence-overlap claim.
        if parent_name and not variant.get("regulatory_target_gene"):
            genetic_targets.add(parent_name)
        for key in _gene_lookup_keys(variant):
            genetic_targets.update(genetic_nodes_by_gene_key.get(key, set()))

        if genetic_targets:
            for target in sorted(genetic_targets):
                graph.edges.append(
                    Edge(
                        source=source,
                        target=target,
                        predicate="variant_of",
                        source_type="genetic",
                    )
                )
        mechanism_targets: set[str] = set()
        if not genetic_targets:
            for key in _gene_lookup_keys(variant):
                mechanism_targets.update(pathophysiology_by_gene_key.get(key, set()))

        regulatory_keys = _descriptor_lookup_keys(variant.get("regulatory_target_gene"))
        regulatory_targets: set[str] = set()
        for key in regulatory_keys:
            regulatory_targets.update(genetic_nodes_by_gene_key.get(key, set()))
        if regulatory_targets:
            for target in sorted(regulatory_targets):
                graph.edges.append(
                    Edge(
                        source=source,
                        target=target,
                        predicate="has_regulatory_target",
                        source_type="genetic",
                    )
                )
        else:
            for key in regulatory_keys:
                mechanism_targets.update(pathophysiology_by_gene_key.get(key, set()))

        for target in sorted(mechanism_targets):
            graph.edges.append(
                Edge(
                    source=source,
                    target=target,
                    predicate="contributes_to",
                    source_type="genetic",
                )
            )

    # Check referential integrity
    for edge in graph.edges:
        if edge.source not in graph.nodes:
            graph.integrity_issues.append(
                f"Source '{edge.source}' (for edge to '{edge.target}') not found in named elements"
            )
        if edge.target not in graph.nodes:
            graph.orphan_targets.add(edge.target)
            graph.integrity_issues.append(
                f"Target '{edge.target}' (from '{edge.source}') not found in named elements"
            )

    return graph


def generate_mermaid(graph: CausalGraph) -> str:
    """
    Generate Mermaid flowchart code from a causal graph.

    Args:
        graph: CausalGraph with nodes and edges

    Returns:
        Mermaid diagram code as a string
    """
    if not graph.edges:
        return ""

    lines = ["graph LR"]

    # Track which nodes are actually used in edges
    used_nodes: set[str] = set()
    for edge in graph.edges:
        used_nodes.add(edge.source)
        used_nodes.add(edge.target)

    # Generate node definitions for used nodes
    node_ids: dict[str, str] = {}
    for name in used_nodes:
        node_id = _sanitize_node_id(name)
        node_ids[name] = node_id
        label = _escape_label(name)
        lines.append(f'    {node_id}["{label}"]')

    lines.append("")

    # Generate edges
    for edge in graph.edges:
        source_id = node_ids[edge.source]
        target_id = node_ids[edge.target]
        # Use dashed line for edges to orphan targets
        if edge.target in graph.orphan_targets or edge.predicate == "readout":
            lines.append(f"    {source_id} -.-> {target_id}")
        elif edge.predicate in NEGATIVE_TREATMENT_EFFECT_PREDICATES.values():
            # Mermaid styles links by position; a label says it outright.
            label = edge.predicate.replace("_", " ")
            lines.append(f"    {source_id} -.->|{label}| {target_id}")
        else:
            lines.append(f"    {source_id} --> {target_id}")

    lines.append("")

    # Generate styles
    for name in used_nodes:
        node_id = node_ids[name]
        if name in graph.orphan_targets:
            color = NODE_COLORS["orphan"]
            lines.append(
                f"    style {node_id} fill:{color},stroke:#dc2626,stroke-dasharray: 5 5"
            )
        elif name in graph.nodes:
            node_type = graph.nodes[name].node_type
            color = NODE_COLORS.get(node_type, "#f3f4f6")
            lines.append(f"    style {node_id} fill:{color}")

    return "\n".join(lines)


def _extract_node_metadata(item: dict[str, Any]) -> dict[str, Any]:
    """Extract rich metadata from a disorder section item for pathograph tooltips."""
    meta: dict[str, Any] = {}

    # Evidence count
    evidence = item.get("evidence", []) or []
    if evidence:
        meta["evidence_count"] = len(evidence)

    # Cell types
    cell_types = item.get("cell_types", []) or []
    if cell_types:
        meta["cell_types"] = [
            label
            for ct in cell_types
            if isinstance(ct, dict)
            if (
                label := ct.get("preferred_term")
                or (ct.get("term", {}) or {}).get("label", "")
            )
        ]

    # Biological processes
    processes = item.get("biological_processes", []) or []
    if processes:
        meta["biological_processes"] = [
            label
            for bp in processes
            if isinstance(bp, dict)
            if (
                label := bp.get("preferred_term")
                or (bp.get("term", {}) or {}).get("label", "")
            )
        ]

    # Molecular functions
    molecular_functions = item.get("molecular_functions", []) or []
    if molecular_functions:
        meta["molecular_functions"] = [
            label
            for mf in molecular_functions
            if isinstance(mf, dict)
            if (
                label := mf.get("preferred_term")
                or (mf.get("term", {}) or {}).get("label", "")
            )
        ]

    gene_labels: list[str] = []
    gene_terms: list[dict[str, str]] = []

    def add_gene_descriptor(descriptor: Any) -> dict[str, str] | None:
        if not isinstance(descriptor, dict):
            return None
        term = descriptor.get("term")
        term = term if isinstance(term, dict) else {}
        label = descriptor.get("preferred_term") or term.get("label", "")
        term_id = term.get("id", "")
        modifier = descriptor.get("modifier", "")
        if label:
            gene_labels.append(label)
        entry = {
            key: value
            for key, value in {
                "label": label,
                "id": term_id,
                "modifier": modifier,
            }.items()
            if value
        }
        if entry and entry not in gene_terms:
            gene_terms.append(entry)
        return entry or None

    # Genes
    add_gene_descriptor(item.get("gene"))

    genes = item.get("genes", []) or []
    if genes:
        for gene_descriptor in genes:
            add_gene_descriptor(gene_descriptor)

    add_gene_descriptor(item.get("gene_term"))
    regulatory_target = add_gene_descriptor(item.get("regulatory_target_gene"))
    if regulatory_target:
        meta["regulatory_target_gene"] = regulatory_target

    if gene_labels:
        meta["genes"] = list(dict.fromkeys(gene_labels))
    if gene_terms:
        meta["gene_terms"] = gene_terms

    genetic_context = item.get("genetic_context")
    if isinstance(genetic_context, dict):
        context_gene_terms: list[dict[str, str]] = []

        def add_context_gene(descriptor: Any) -> None:
            if not isinstance(descriptor, dict):
                return
            term = descriptor.get("term")
            term = term if isinstance(term, dict) else {}
            label = descriptor.get("preferred_term") or term.get("label", "")
            term_id = term.get("id", "")
            entry = {
                key: value
                for key, value in {"label": label, "id": term_id}.items()
                if value
            }
            if entry and entry not in context_gene_terms:
                context_gene_terms.append(entry)

        add_context_gene(genetic_context.get("gene"))
        for gene_descriptor in genetic_context.get("genes", []) or []:
            add_context_gene(gene_descriptor)

        context_meta = {
            key: genetic_context[key]
            for key in (
                "allele_type",
                "variant_type",
                "variant_origin",
                "allelic_hit_role",
                "zygosity",
                "functional_impact",
                "functional_impact_category",
                "complementation_group",
                "description",
            )
            if genetic_context.get(key)
        }
        allelic_events = _coerce_string_list(genetic_context.get("allelic_events"))
        if allelic_events:
            context_meta["allelic_events"] = allelic_events
        genomic_contexts = _coerce_string_list(genetic_context.get("genomic_contexts"))
        if genomic_contexts:
            context_meta["genomic_contexts"] = genomic_contexts
        if genetic_context.get("affected_regions"):
            # Positional landmarks are metadata, never causal gene annotations.
            context_meta["affected_regions"] = genetic_context["affected_regions"]
        if context_gene_terms:
            context_meta["gene_terms"] = context_gene_terms
        if context_meta:
            meta["genetic_context"] = context_meta

    # Subtype applicability
    subtype_labels: list[str] = []
    subtype = item.get("subtype")
    if subtype:
        subtype_labels.append(str(subtype))
    subtypes = item.get("subtypes", []) or []
    if subtypes:
        subtype_labels.extend(str(value) for value in subtypes if value)
    if subtype_labels:
        meta["subtypes"] = list(dict.fromkeys(subtype_labels))

    # Role (pathophysiology)
    if item.get("role"):
        meta["role"] = item["role"]

    # Frequency
    if item.get("frequency"):
        meta["frequency"] = item["frequency"]

    # Biochemical marker details
    if item.get("presence"):
        meta["presence"] = item["presence"]
    if item.get("specificity"):
        meta["specificity"] = item["specificity"]
    biomarker_term = item.get("biomarker_term")
    if isinstance(biomarker_term, dict):
        term = biomarker_term.get("term")
        if isinstance(term, dict) and term.get("id"):
            meta["term_id"] = term["id"]
            if term.get("label"):
                meta["term_label"] = term["label"]
    readouts = item.get("readouts", []) or []
    if readouts:
        meta["readouts"] = [
            {
                k: readout[k]
                for k in (
                    "target",
                    "relationship",
                    "direction",
                    "endpoint_context",
                    "regulatory_endpoint_refs",
                    "_regulatory_endpoints",
                    "interpretation",
                    "description",
                )
                if k in readout and readout[k] is not None
            }
            for readout in readouts
            if isinstance(readout, dict) and readout.get("target")
        ]
    reports_on = item.get("reports_on", []) or []
    if reports_on:
        meta["reports_on"] = [
            {
                k: readout[k]
                for k in (
                    "target",
                    "relationship",
                    "direction",
                    "endpoint_context",
                    "interpretation",
                    "description",
                )
                if k in readout and readout[k] is not None
            }
            for readout in reports_on
            if isinstance(readout, dict) and readout.get("target")
        ]

    # Severity (phenotypes)
    if item.get("severity"):
        meta["severity"] = item["severity"]

    # Phenotype term
    pt = item.get("phenotype_term")
    if isinstance(pt, dict):
        term = pt.get("term")
        if isinstance(term, dict) and term.get("id"):
            meta["term_id"] = term["id"]

    # Locations
    locations = item.get("locations", []) or []
    if locations:
        meta["locations"] = [
            label
            for loc in locations
            if isinstance(loc, dict)
            if (
                label := loc.get("preferred_term")
                or (loc.get("term", {}) or {}).get("label", "")
            )
        ]

    # PDB structures (treatments)
    pdb_structures = item.get("pdb_structures", []) or []
    if pdb_structures:
        meta["pdb_structures"] = [
            {
                k: s[k]
                for k in (
                    "pdb_id",
                    "description",
                    "resolution_angstrom",
                    "method",
                    "ligand",
                    "target_protein",
                )
                if k in s and s[k] is not None
            }
            for s in pdb_structures
            if isinstance(s, dict) and s.get("pdb_id")
        ]

    # Treatment agents
    treatment_term = item.get("treatment_term")
    if isinstance(treatment_term, dict):
        therapeutic_agents = treatment_term.get("therapeutic_agent", []) or []
        if therapeutic_agents:
            meta["therapeutic_agents"] = [
                label
                for agent in therapeutic_agents
                if isinstance(agent, dict)
                if (
                    label := agent.get("preferred_term")
                    or (agent.get("term", {}) or {}).get("label", "")
                )
            ]
        dietary_modifications = treatment_term.get("dietary_modifications", []) or []
        if dietary_modifications:
            meta["dietary_modifications"] = [
                f"{action} {label}".strip()
                for dietary_item in dietary_modifications
                if isinstance(dietary_item, dict)
                if (
                    label := (
                        (dietary_item.get("food", {}) or {}).get("preferred_term")
                        or (
                            (
                                (dietary_item.get("food", {}) or {}).get("term", {})
                                or {}
                            ).get("label", "")
                        )
                    )
                )
                if (action := str(dietary_item.get("action") or ""))
            ]

    # Experimental model metadata
    if item.get("experimental_model_type"):
        meta["model_type"] = item["experimental_model_type"]
    elif item.get("model_type"):
        meta["model_type"] = item["model_type"]
    if item.get("namo_type"):
        meta["namo_type"] = item["namo_type"]
    if item.get("model_software"):
        meta["model_software"] = item["model_software"]
    if item.get("model_format"):
        meta["model_format"] = item["model_format"]
    conditions = item.get("conditions", []) or []
    if conditions:
        meta["conditions"] = [str(condition) for condition in conditions if condition]
    if item.get("publication"):
        meta["publication"] = item["publication"]

    # Genetic/variant metadata
    if item.get("association"):
        meta["association"] = item["association"]
    if item.get("relationship_type"):
        meta["relationship_type"] = item["relationship_type"]
    if item.get("variant_origin"):
        meta["variant_origin"] = item["variant_origin"]
    variants = item.get("variants", []) or []
    if variants:
        meta["variant_count"] = len(variants)
    variant_type = item.get("variant_type") or item.get("type")
    if variant_type:
        meta["variant_type"] = variant_type
    if item.get("variant_type") and item.get("type"):
        # The legacy field may carry useful detail beyond the static class.
        legacy_type = str(item["type"]).replace("_", " ").strip().lower()
        if legacy_type != str(item["variant_type"]).replace("_", " ").strip().lower():
            meta["variant_type_detail"] = item["type"]
    if item.get("genomic_contexts"):
        meta["genomic_contexts"] = item["genomic_contexts"]
    if item.get("affected_regions"):
        meta["affected_regions"] = item["affected_regions"]
    if item.get("clinical_significance"):
        meta["clinical_significance"] = item["clinical_significance"]
    if item.get("regulatory_category"):
        meta["regulatory_category"] = item["regulatory_category"]
    if item.get("mechanism_confidence"):
        meta["mechanism_confidence"] = item["mechanism_confidence"]

    return meta


def _collect_experimental_model_links(
    disorder: dict[str, Any],
) -> dict[str, list[dict[str, Any]]]:
    """Collect experimental model links keyed by target pathophysiology node name."""
    links_by_target: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for model in disorder.get("experimental_models", []) or []:
        if not isinstance(model, dict):
            continue
        model_name = model.get("name")
        if not model_name:
            continue

        for link in model.get("modeled_mechanisms", []) or []:
            if not isinstance(link, dict):
                continue
            target = link.get("target")
            if not target:
                continue

            link_data: dict[str, Any] = {"name": model_name}
            if model.get("experimental_model_type"):
                link_data["model_type"] = model["experimental_model_type"]
            if model.get("namo_type"):
                link_data["namo_type"] = model["namo_type"]
            for link_key in ("relationship", "fidelity", "description"):
                if link.get(link_key):
                    link_data[link_key] = link[link_key]
            links_by_target[str(target)].append(link_data)

    return links_by_target


def animal_model_label(model: dict[str, Any]) -> str | None:
    """Return a display label for an animal model.

    `name` is optional on AnimalModel, so fall back to a genotype/species
    label for the 400-odd entries curated before the slot existed. The fallback
    is not stable across edits and can collide within one file, which is why
    `name` is recommended once a model carries `modeled_mechanisms`.
    """
    # str() before strip(): a genotype like `2` parses as an int from YAML, and
    # calling .strip() on it directly would raise rather than degrade.
    name = str(model.get("name") or "").strip()
    if name:
        return name
    parts = [
        str(model.get(key)).strip()
        for key in ("genotype", "species")
        if str(model.get(key) or "").strip()
    ]
    return " ".join(parts) or None


def _collect_animal_model_links(
    disorder: dict[str, Any],
) -> dict[str, list[dict[str, Any]]]:
    """Collect animal model links keyed by target pathophysiology node name."""
    links_by_target: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for model in disorder.get("animal_models", []) or []:
        if not isinstance(model, dict):
            continue
        model_name = animal_model_label(model)
        if not model_name:
            continue

        for link in model.get("modeled_mechanisms", []) or []:
            if not isinstance(link, dict):
                continue
            target = link.get("target")
            if not target:
                continue

            link_data: dict[str, Any] = {"name": model_name}
            for model_key in ("species", "genotype", "background", "category"):
                if model.get(model_key):
                    link_data[model_key] = model[model_key]
            for link_key in ("relationship", "fidelity", "description"):
                if link.get(link_key):
                    link_data[link_key] = link[link_key]
            links_by_target[str(target)].append(link_data)

    return links_by_target


def _collect_computational_model_links(
    disorder: dict[str, Any],
) -> dict[str, list[dict[str, Any]]]:
    """Collect computational model links keyed by target pathophysiology node name."""
    links_by_target: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for model in disorder.get("computational_models", []) or []:
        if not isinstance(model, dict):
            continue
        model_name = model.get("name")
        if not model_name:
            continue

        for link in model.get("modeled_mechanisms", []) or []:
            if not isinstance(link, dict):
                continue
            target = link.get("target")
            if not target:
                continue

            link_data: dict[str, Any] = {"name": model_name}
            if model.get("model_type"):
                link_data["model_type"] = model["model_type"]
            if model.get("model_software"):
                link_data["model_software"] = model["model_software"]
            if model.get("model_format"):
                link_data["model_format"] = model["model_format"]
            for link_key in ("relationship", "fidelity", "description"):
                if link.get(link_key):
                    link_data[link_key] = link[link_key]
            links_by_target[str(target)].append(link_data)

    return links_by_target


def _collect_histopathology_links(
    disorder: dict[str, Any],
) -> dict[str, list[dict[str, Any]]]:
    """Collect histopathology term mappings keyed by normalized lookup values.

    A finding left deliberately unbound (no ``finding_term.term``) still
    attaches to a node by its ``name``; it just carries no term id/label
    (dismech#13083).
    """
    links_by_key: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for finding in disorder.get("histopathology", []) or []:
        if not isinstance(finding, dict):
            continue

        keys = set()
        name_key = _normalize_lookup_key(finding.get("name"))
        if name_key:
            keys.add(name_key)

        finding_term = finding.get("finding_term")
        if not isinstance(finding_term, dict):
            finding_term = {}
        term = finding_term.get("term")
        if not isinstance(term, dict):
            term = {}

        link_data: dict[str, Any] = {}
        if finding.get("name"):
            link_data["name"] = finding["name"]
        if finding_term.get("preferred_term"):
            link_data["preferred_term"] = finding_term["preferred_term"]
        if term.get("id"):
            link_data["term_id"] = term["id"]
        if term.get("label"):
            link_data["term_label"] = term["label"]

        if not link_data:
            continue

        if term:
            keys.update(_descriptor_lookup_keys(finding_term))

        for key in keys:
            if link_data not in links_by_key[key]:
                links_by_key[key].append(link_data)

    return links_by_key


def _node_lookup_keys(name: str, raw_item: dict[str, Any] | None) -> set[str]:
    """Collect lookup keys for a graph node when matching external annotations."""
    keys: set[str] = set()
    name_key = _normalize_lookup_key(name)
    if name_key:
        keys.add(name_key)

    if not isinstance(raw_item, dict):
        return keys

    for descriptor_key in (
        "phenotype_term",
        "finding_term",
        "biomarker_term",
        "exposure_term",
        "gene",
        "gene_term",
        "treatment_term",
    ):
        keys.update(_descriptor_lookup_keys(raw_item.get(descriptor_key)))

    return keys


def graph_to_json(graph: CausalGraph, disorder: dict[str, Any]) -> str:
    """
    Serialize a causal graph to JSON for the D3.js pathograph visualization.

    Enriches nodes with metadata from the disorder data (evidence counts,
    cell types, biological processes, genes, etc.) for interactive tooltips.

    Args:
        graph: CausalGraph with nodes and edges
        disorder: Full parsed disorder YAML data

    Returns:
        JSON string with {nodes: [...], edges: [...], orphan_targets: [...]}
    """
    if not graph.edges:
        return ""

    # Build a lookup from item name -> raw item dict for metadata extraction
    section_keys = [
        "pathophysiology",
        "phenotypes",
        "environmental",
        "genetic",
        "treatments",
        "biochemical",
        "experimental_models",
        "computational_models",
        "variants",
    ]
    item_lookup: dict[str, dict[str, Any]] = {}
    for section_key in section_keys:
        for item in disorder.get(section_key, []) or []:
            if isinstance(item, dict) and "name" in item:
                item_lookup[item["name"]] = item
    for _parent_name, variant in iter_variant_items(disorder):
        if "name" in variant:
            item_lookup[variant["name"]] = variant
    model_links_by_target = _collect_experimental_model_links(disorder)
    animal_model_links_by_target = _collect_animal_model_links(disorder)
    computational_model_links_by_target = _collect_computational_model_links(disorder)
    histopathology_links_by_key = _collect_histopathology_links(disorder)

    # Build node list (only nodes used in edges)
    used_nodes: set[str] = set()
    for edge in graph.edges:
        used_nodes.add(edge.source)
        used_nodes.add(edge.target)

    nodes_json = []
    for name in sorted(used_nodes):
        node_info = graph.nodes.get(name)
        is_orphan = name in graph.orphan_targets
        node_type = (
            node_info.node_type if node_info else ("orphan" if is_orphan else "unknown")
        )
        description = node_info.description if node_info else None

        node_data: dict[str, Any] = {
            "id": name,
            "node_type": node_type,
            "color": NODE_COLORS.get(node_type, "#f3f4f6"),
            "is_orphan": is_orphan,
        }
        if description:
            node_data["description"] = description

        # Enrich with metadata from the raw disorder item
        raw_item = item_lookup.get(name)
        if raw_item:
            meta = _extract_node_metadata(raw_item)
            if meta:
                node_data["meta"] = meta

        histopathology_terms: list[dict[str, Any]] = []
        for key in _node_lookup_keys(name, raw_item):
            histopathology_terms.extend(histopathology_links_by_key.get(key, []))
        if histopathology_terms:
            unique_histopathology_terms: list[dict[str, Any]] = []
            for term in histopathology_terms:
                if term not in unique_histopathology_terms:
                    unique_histopathology_terms.append(term)
            node_data.setdefault("meta", {})["histopathology_terms"] = (
                unique_histopathology_terms
            )
        if name in model_links_by_target:
            node_data.setdefault("meta", {})["experimental_models"] = (
                model_links_by_target[name]
            )
        if name in animal_model_links_by_target:
            node_data.setdefault("meta", {})["animal_models"] = (
                animal_model_links_by_target[name]
            )
        if name in computational_model_links_by_target:
            node_data.setdefault("meta", {})["computational_models"] = (
                computational_model_links_by_target[name]
            )

        nodes_json.append(node_data)

    edges_json = []
    for edge in graph.edges:
        edge_data: dict[str, Any] = {
            "source": edge.source,
            "target": edge.target,
            "predicate": edge.predicate,
            "is_orphan": edge.target in graph.orphan_targets,
        }
        if edge.description:
            edge_data["description"] = edge.description
        if edge.relationship:
            edge_data["relationship"] = edge.relationship
        if edge.direction:
            edge_data["direction"] = edge.direction
        if edge.endpoint_context:
            edge_data["endpoint_context"] = edge.endpoint_context
        if edge.fidelity:
            edge_data["fidelity"] = edge.fidelity
        if edge.limitations:
            edge_data["limitations"] = edge.limitations
        if edge.hypothesis_groups:
            edge_data["hypothesis_groups"] = edge.hypothesis_groups
        if edge.causal_link_type:
            edge_data["causal_link_type"] = edge.causal_link_type
        if edge.intermediate_mechanisms:
            edge_data["intermediate_mechanisms"] = edge.intermediate_mechanisms
        edges_json.append(edge_data)

    return json.dumps(
        {
            "nodes": nodes_json,
            "edges": edges_json,
            "orphan_targets": sorted(graph.orphan_targets),
        }
    )


def validate_all_disorders(input_dir: Path) -> dict[str, list[str]]:
    """
    Validate causal graph integrity for all disorder files.

    Args:
        input_dir: Directory containing disorder YAML files

    Returns:
        Dict mapping disorder name to list of integrity issues
    """
    issues: dict[str, list[str]] = {}

    for yaml_path in sorted(input_dir.glob("*.yaml")):
        if yaml_path.name.endswith(".history.yaml"):
            continue
        with open(yaml_path) as f:
            disorder = safe_load(f)

        graph = build_causal_graph(disorder)
        if graph.integrity_issues:
            issues[disorder.get("name", yaml_path.stem)] = graph.integrity_issues

    return issues


def main():
    """CLI entry point for graph validation."""
    import argparse

    parser = argparse.ArgumentParser(description="Validate causal graph integrity")
    parser.add_argument(
        "--validate", "-v", metavar="DIR", help="Validate all disorders in directory"
    )
    parser.add_argument(
        "--show", "-s", metavar="FILE", help="Show Mermaid diagram for a single file"
    )

    args = parser.parse_args()

    if args.validate:
        input_dir = Path(args.validate)
        issues = validate_all_disorders(input_dir)

        if issues:
            print(f"Found integrity issues in {len(issues)} disorders:\n")
            for disorder_name, disorder_issues in issues.items():
                print(f"{disorder_name}:")
                for issue in disorder_issues:
                    print(f"  - {issue}")
                print()
            sys.exit(1)
        else:
            print("All disorders have valid causal graphs.")

    elif args.show:
        yaml_path = Path(args.show)
        with open(yaml_path) as f:
            disorder = safe_load(f)

        graph = build_causal_graph(disorder)
        mermaid_code = generate_mermaid(graph)

        if mermaid_code:
            print(mermaid_code)
            if graph.integrity_issues:
                print("\nIntegrity issues:")
                for issue in graph.integrity_issues:
                    print(f"  - {issue}")
        else:
            print("No causal relationships found in this disorder.")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
