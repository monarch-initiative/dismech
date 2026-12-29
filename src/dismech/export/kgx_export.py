"""
KGX edge exporter for dismech.

Transforms disorder YAML files into KGX-format edges for the knowledge graph.
Each function extracts edges from a specific collection type within the disorder.
"""

import re
import uuid
from collections.abc import Iterator
from pathlib import Path
from typing import Any, NamedTuple

import koza
from biolink_model.datamodel.pydanticmodel_v2 import (
    AgentTypeEnum,
    AnatomicalEntity,
    Association,
    BiologicalProcess,
    Cell,
    CellularComponent,
    ChemicalEntity,
    ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation,
    ClinicalTrial,
    CorrelatedGeneToDiseaseAssociation,
    Dataset,
    Disease,
    DiseaseOrPhenotypicFeatureToGeneticInheritanceAssociation,
    DiseaseOrPhenotypicFeatureToLocationAssociation,
    DiseaseToPhenotypicFeatureAssociation,
    ExposureEvent,
    ExposureEventToOutcomeAssociation,
    Gene,
    GeneticInheritance,
    GeneToDiseaseAssociation,
    KnowledgeLevelEnum,
    MacromolecularComplex,
    MolecularActivity,
    MolecularEntity,
    NamedThing,
    OrganismTaxon,
    PathologicalProcess,
    Pathway,
    PhenotypicFeature,
    PhenotypicFeatureToPhenotypicFeatureAssociation,
    Procedure,
    Treatment,
)
from koza import KozaTransform

from dismech.clinical_trial_status import _resolve_nct_id
from dismech.export import sepio_export
from dismech.export.subtype_scope import (
    context_frequency,
    context_is_absent,
    for_one_subtype,
    for_whole_disease,
    subtype_contexts,
    subtype_scopes,
)
from dismech.export.utils import (
    pathophysiology_node_names,
    phenotype_is_upstream_risk_state,
)

# Knowledge source for all edges
KNOWLEDGE_SOURCE = "infores:dismech"

# Koza writers only know about nodes and edges, so the SEPIO statement stream is
# written to its own sidecar file. The handle lives in the transform state
# between the on_data_begin / on_data_end hooks.
_SEPIO_STATE_KEY = "sepio_sidecar_handle"
# Sidecar path -> the koza writer that last opened it. Koza builds a fresh
# transform context per input tag but reuses one writer for the whole run, so
# recording the writer instance lets the second tag of a run append while a
# genuinely new run (new writer) truncates — matching the node/edge files, which
# the writer itself rewrites from scratch each run.
_SEPIO_SIDECAR_WRITERS: dict[Path, Any] = {}
SEPIO_SIDECAR_SUFFIX = "_sepio.jsonl"

# Frequency enum to HP term mapping
FREQUENCY_TO_HP = {
    "OBLIGATE": "HP:0040280",
    "VERY_FREQUENT": "HP:0040281",
    "FREQUENT": "HP:0040282",
    "OCCASIONAL": "HP:0040283",
    "VERY_RARE": "HP:0040284",
}

# ModifierEnum to the CURIE emitted in an association's `qualifiers` list.
#
# Biolink declares that slot as `range: ontology class`, so every entry must be a
# CURIE naming a class -- not a free-text `key:value` string. The earlier
# `direction:increased` / `subject_direction:decreased` forms violated that twice
# over: they were not CURIEs, and their prefixes named namespaces that do not
# exist. A prefix before a colon is a namespace claim, and `direction:` was not
# one anybody could resolve.
#
# Values come from the schema rather than being invented here. `ModifierEnum`
# already binds four of its seven values to PATO, so those export as the bound
# term. The remaining three carry no `meaning:`, so they fall back to the dismech
# namespace -- `dismech:` is declared in the schema prefix map as
# https://w3id.org/monarch-initiative/dismech/ and is `default_prefix`, so these
# resolve into our own model rather than a fictional one.
#
# The schema records two *different* notes for these three, with different
# scopes: DYSREGULATED says "No PATO term exists -- verified via OAK 2026-06-26",
# while GAIN_OF_FUNCTION and LOSS_OF_FUNCTION say "No suitable ontology term
# found across PATO/GENO/GO/SO (verified 2026-06-26)". An OLS-wide recheck on
# 2026-08-20 confirmed the first and partly overturned the second:
#   - DYSREGULATED: confirmed unbound. Every "dysregulation" hit across PATO, GO,
#     NCIT, OGMS and MPATH is a disease entity, not a quality.
#   - GAIN_OF_FUNCTION / LOSS_OF_FUNCTION: candidate terms exist in PATO's
#     `functionality` branch, which the original four-ontology search did not
#     surface -- PATO:0001625 "increased functionality" and PATO:0001624
#     "decreased functionality". This contradicts the schema note above, which
#     says nothing suitable was found across PATO. Not adopted here: whether they
#     fit is a schema question (they would belong on the enum's `meaning:`, which
#     this exporter only reads), and the fit is imperfect, since ModifierEnum's
#     GAIN_OF_FUNCTION means escaping regulatory control rather than increased
#     ability. Tracked in #9136; the export follows whatever the schema binds.
#
# The fallback is qualified by its enum, not flat. 18 permissible-value names in
# this schema belong to more than one enum, and GAIN_OF_FUNCTION/LOSS_OF_FUNCTION
# are among them: they are also `FunctionalImpactEnum` values, where they mean the
# consequence of a specific variant rather than the activity state of a pathway.
# CLAUDE.md keeps those apart deliberately -- they can co-occur on one node -- so a
# flat `dismech:GAIN_OF_FUNCTION` would mint one IRI for two different claims. The
# `dismech:{Enum}#{VALUE}` form matches `SchemaView.get_uri(ModifierEnum)` and the
# fragment convention `sepio_export.pathophysiology_node_id` already uses.
#
# `test_modifier_curies_match_schema_meanings` pins this against
# src/dismech/schema/dismech.yaml so the two cannot drift.
MODIFIER_TO_CURIE = {
    "INCREASED": "PATO:0002300",       # increased quality
    "DECREASED": "PATO:0002301",       # decreased quality
    "ABNORMAL": "PATO:0000460",        # abnormal
    "ABSENT": "PATO:0000462",          # absent
    "DYSREGULATED": "dismech:ModifierEnum#DYSREGULATED",
    "GAIN_OF_FUNCTION": "dismech:ModifierEnum#GAIN_OF_FUNCTION",
    "LOSS_OF_FUNCTION": "dismech:ModifierEnum#LOSS_OF_FUNCTION",
}


def _format_evidence(
    evidence_items: list[dict[str, Any]] | None, indirect: bool = False
) -> tuple[list[str], list[str]]:
    """
    Format evidence items for KGX export.

    Each evidence item is formatted as a concatenated string that preserves
    the PMID, support status, snippet, and explanation together.

    Args:
        evidence_items: List of evidence dicts from dismech
        indirect: If True, flag as inherited from parent mechanism

    Returns:
        Tuple of (publications list, supporting_text list)
    """
    publications = []
    supporting_text = []

    for e in evidence_items or []:
        ref = e.get("reference", "")
        if ref:
            publications.append(ref)

        # Build concatenated supporting text
        # Format: [PMID:xxx] [INDIRECT EVIDENCE] [SUPPORT] snippet --- Explanation: explanation
        supports = e.get("supports", "SUPPORT")
        snippet = e.get("snippet", "")
        explanation = e.get("explanation", "")

        if snippet:
            indirect_flag = "[INDIRECT EVIDENCE] " if indirect else ""
            text = f"[{ref}] {indirect_flag}[{supports}] {snippet}"
            if explanation:
                text += f" --- Explanation: {explanation}"
            supporting_text.append(text)

    return publications, supporting_text


def _make_edge_id() -> str:
    """Generate a unique edge ID."""
    return f"urn:uuid:{uuid.uuid4()}"


def _get_term_id(obj: dict[str, Any] | None, path: list[str]) -> str | None:
    """
    Safely navigate a nested dict to extract a term ID.

    Args:
        obj: The object to navigate
        path: List of keys to traverse (e.g., ["term", "id"])

    Returns:
        The term ID string if found, None otherwise
    """
    if obj is None:
        return None
    current = obj
    for key in path:
        if not isinstance(current, dict) or key not in current:
            return None
        current = current[key]
    return current if isinstance(current, str) else None


def phenotype_to_edge(
    disease_id: str,
    phenotype: dict[str, Any],
    pathophysiology_names: set[str] | None = None,
) -> Association | None:
    """
    Convert a phenotype entry to a KGX edge.

    Args:
        disease_id: The disease term ID (e.g., "MONDO:0004979")
        phenotype: A phenotype dict from phenotypes[]
        pathophysiology_names: Names of the disorder's pathophysiology nodes,
            used to detect upstream risk-state phenotypes (see below).

    Returns:
        DiseaseToPhenotypicFeatureAssociation (``has_phenotype``) for a normal
        manifestation; a direction-neutral ``associated_with`` Association for an
        upstream risk-state phenotype; or None if phenotype_term.term.id is
        missing or refers to a MONDO concept (routed through
        disease_comorbidity_to_edge instead).

    Note the risk-state branch emits a plain ``Association``, which has no
    ``frequency_qualifier`` - a ``frequency:`` curated on such a node is dropped,
    since a manifestation frequency does not apply to an upstream driver.
    """
    term_id = _get_term_id(phenotype, ["phenotype_term", "term", "id"])
    if not term_id:
        return None
    # MONDO-typed objects describe a comorbid disease, not a phenotypic feature.
    # Asserting object_category=biolink:PhenotypicFeature on a Disease would be a
    # category lie; route to disease_comorbidity_to_edge instead.
    if term_id.startswith("MONDO:"):
        return None

    # Format evidence (direct - attached to phenotype)
    publications, supporting_text = _format_evidence(phenotype.get("evidence"), indirect=False)

    # An HP-typed "phenotype" that drives a pathophysiology node is an UPSTREAM
    # risk state (e.g. a nutritional deficiency), not a manifestation. Emitting
    # `<disease> has_phenotype <term>` would invert the curated causal direction,
    # so export a direction-neutral association instead (the HP object is still a
    # PhenotypicFeature - we just do not claim it is a feature *of* the disease).
    if pathophysiology_names and phenotype_is_upstream_risk_state(
        phenotype, pathophysiology_names
    ):
        return Association(
            id=_make_edge_id(),
            subject=disease_id,
            predicate="biolink:associated_with",
            object=term_id,
            subject_category="biolink:Disease",
            object_category="biolink:PhenotypicFeature",
            publications=publications if publications else None,
            supporting_text=supporting_text if supporting_text else None,
            primary_knowledge_source=KNOWLEDGE_SOURCE,
            knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
            agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
        )

    # Map frequency enum to HP term for qualifier
    frequency = phenotype.get("frequency")
    frequency_qualifier = FREQUENCY_TO_HP.get(frequency) if frequency else None

    predicate = "biolink:has_phenotype"
    return DiseaseToPhenotypicFeatureAssociation(
        id=_make_edge_id(),
        subject=disease_id,
        predicate=predicate,
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:PhenotypicFeature",
        frequency_qualifier=frequency_qualifier,
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def disease_comorbidity_to_edge(disease_id: str, phenotype: dict[str, Any]) -> Association | None:
    """
    Convert a phenotype entry whose object is a MONDO concept into a
    disease-to-disease association.

    Some dismech entries encode comorbidities, sequelae, or risk relationships as
    items in `phenotypes[]` but bind them to a MONDO disease term rather than a
    phenotypic-feature term (e.g., campylobacteriosis -> Guillain-Barre syndrome,
    Lynch syndrome -> colorectal cancer). Biolink models these as a disease-to-disease
    association rather than DiseaseToPhenotypicFeature, so we emit a generic
    Association with `biolink:associated_with` and Disease categories on both ends.

    Args:
        disease_id: The subject disease term ID
        phenotype: A phenotype dict from phenotypes[] whose phenotype_term.term.id
            starts with "MONDO:"

    Returns:
        Association or None if phenotype_term.term.id is missing or not MONDO-typed
    """
    term_id = _get_term_id(phenotype, ["phenotype_term", "term", "id"])
    if not term_id or not term_id.startswith("MONDO:"):
        return None

    publications, supporting_text = _format_evidence(phenotype.get("evidence"), indirect=False)

    return Association(
        id=_make_edge_id(),
        subject=disease_id,
        predicate="biolink:associated_with",
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:Disease",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def cell_type_to_edge(
    disease_id: str, cell_type: dict[str, Any], parent_evidence: list[dict[str, Any]] | None = None
) -> Association | None:
    """
    Convert a cell type entry to a KGX edge.

    Args:
        disease_id: The disease term ID
        cell_type: A cell type dict from pathophysiology[].cell_types[]
        parent_evidence: Evidence from parent pathophysiology mechanism (indirect)

    Returns:
        Association or None if term.id is missing
    """
    term_id = _get_term_id(cell_type, ["term", "id"])
    if not term_id:
        return None

    # Format evidence (indirect - inherited from parent mechanism)
    publications, supporting_text = _format_evidence(parent_evidence, indirect=True)

    predicate = "biolink:has_participant"
    return Association(
        id=_make_edge_id(),
        subject=disease_id,
        predicate=predicate,
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:Cell",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def location_to_edge(
    disease_id: str, location: dict[str, Any], parent_evidence: list[dict[str, Any]] | None = None
) -> DiseaseOrPhenotypicFeatureToLocationAssociation | None:
    """
    Convert a location entry to a KGX edge.

    Args:
        disease_id: The disease term ID
        location: A location dict from pathophysiology[].locations[]
        parent_evidence: Evidence from parent pathophysiology mechanism (indirect)

    Returns:
        DiseaseOrPhenotypicFeatureToLocationAssociation or None if term.id is missing
    """
    term_id = _get_term_id(location, ["term", "id"])
    if not term_id:
        return None

    # Format evidence (indirect - inherited from parent mechanism)
    publications, supporting_text = _format_evidence(parent_evidence, indirect=True)

    predicate = "biolink:disease_has_location"
    return DiseaseOrPhenotypicFeatureToLocationAssociation(
        id=_make_edge_id(),
        subject=disease_id,
        predicate=predicate,
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:AnatomicalEntity",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def biological_process_to_edge(
    disease_id: str, process: dict[str, Any], parent_evidence: list[dict[str, Any]] | None = None
) -> Association | None:
    """
    Convert a biological process entry to a KGX edge.

    Uses biolink:affects predicate. The modifier is emitted into the generic
    `qualifiers` list as the CURIE `MODIFIER_TO_CURIE` binds it to, since biolink
    has no typed qualifier field on a Disease→BiologicalProcess association.

    Args:
        disease_id: The disease term ID
        process: A process dict from pathophysiology[].biological_processes[]
        parent_evidence: Evidence from parent pathophysiology mechanism (indirect)

    Returns:
        Association or None if term.id is missing
    """
    term_id = _get_term_id(process, ["term", "id"])
    if not term_id:
        return None

    # The modifier becomes an ontology CURIE in the generic `qualifiers` list;
    # Association has no typed object_direction_qualifier. See MODIFIER_TO_CURIE.
    modifier = process.get("modifier")
    qualifier_curie = MODIFIER_TO_CURIE.get(modifier) if modifier else None

    # Format evidence (indirect - inherited from parent mechanism)
    publications, supporting_text = _format_evidence(parent_evidence, indirect=True)

    predicate = "biolink:affects"
    qualifiers = []
    if qualifier_curie:
        qualifiers.append(qualifier_curie)

    return Association(
        id=_make_edge_id(),
        subject=disease_id,
        predicate=predicate,
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:BiologicalProcess",
        qualifiers=qualifiers if qualifiers else None,
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def treatment_to_edge(disease_id: str, treatment: dict[str, Any]) -> ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation | None:
    """
    Convert a treatment entry to a KGX edge.

    Treatment → Disease using treats_or_applied_or_studied_to_treat.
    This is the safe/broad predicate since dismech doesn't capture
    evidence level to distinguish treats vs studied_to_treat.

    Args:
        disease_id: The disease term ID
        treatment: A treatment dict from treatments[]

    Returns:
        ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation or None if treatment_term.term.id is missing
    """
    treatment_id = _get_term_id(treatment, ["treatment_term", "term", "id"])
    if not treatment_id:
        return None

    # Format evidence (direct - attached to treatment)
    publications, supporting_text = _format_evidence(treatment.get("evidence"), indirect=False)

    predicate = "biolink:treats_or_applied_or_studied_to_treat"
    return ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation(
        id=_make_edge_id(),
        subject=treatment_id,
        predicate=predicate,
        object=disease_id,
        subject_category="biolink:Treatment",
        object_category="biolink:Disease",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


# `relationship_type` values that record a gene-disease claim the KB does NOT
# assert: DISPUTED says the claim is contested, REFUTED says the evidence
# contradicts it. Both rows exist so the locus is not re-nominated, and both
# cite the studies *against* the claim. Emitting `gene contributes_to disease`
# for them would put the refuted claim into the knowledge graph with the
# refutation as its supporting publication, so no edge is emitted (#16952).
_UNASSERTED_RELATIONSHIP_TYPES = frozenset({"DISPUTED", "REFUTED"})

#: Biolink predicate and association class for each asserted `relationship_type`
#: that is NOT a plain contribution claim (#12320). Values absent from this map
#: (CAUSATIVE, SOMATIC_DRIVER, COOPERATING, or no `relationship_type` at all) keep
#: the default `GeneToDiseaseAssociation` / `biolink:contributes_to`.
#:
#: The class matters because Biolink 4.4 constrains `GeneToDiseaseAssociation`'s
#: predicate to `contributes_to`, `associated_with` or `affects`. The likelihood
#: predicates are therefore carried on a generic `Association`, as the
#: disease-comorbidity edges already are, using the same strings the exposure
#: exporter emits for a polarised exposure (#2098). A biomarker gene uses
#: `CorrelatedGeneToDiseaseAssociation`, whose predicate range includes
#: `biomarker_for`.
_RELATIONSHIP_TYPE_EDGES: dict[str, tuple[str, type[Association]]] = {
    # Variants reduce risk or severity: the sign is the opposite of contributes_to.
    "PROTECTIVE": ("biolink:associated_with_decreased_likelihood_of", Association),
    # Raises risk without being necessary or sufficient.
    "RISK_FACTOR": ("biolink:associated_with_increased_likelihood_of", Association),
    "SUSCEPTIBILITY": ("biolink:associated_with_increased_likelihood_of", Association),
    # Changes severity, onset or expressivity of a disease it does not drive.
    "MODIFIER": ("biolink:affects", GeneToDiseaseAssociation),
    # Diagnostic/prognostic/predictive marker with no required causal role.
    "BIOMARKER": ("biolink:biomarker_for", CorrelatedGeneToDiseaseAssociation),
    # Not yet classified: say only that the two are associated.
    "UNKNOWN": ("biolink:associated_with", GeneToDiseaseAssociation),
}


def gene_to_edge(disease_id: str, gene: dict[str, Any]) -> Association | None:
    """
    Convert a genetic association entry to a KGX edge.

    Requires a curated gene_term.term.id (proper HGNC CURIE). Entries
    without one are skipped — see #2099. Entries whose `relationship_type`
    is DISPUTED or REFUTED are skipped too: the KB records those claims in
    order to say they are not established, and a contributes_to edge would
    assert the opposite. Other non-causal grades get their own predicate from
    `_RELATIONSHIP_TYPE_EDGES` (#12320).

    Args:
        disease_id: The disease term ID
        gene: A gene dict from genetic[]

    Returns:
        A gene-to-disease association (class and predicate chosen by
        `relationship_type`), or None if gene_term.term.id is absent or the
        relationship is DISPUTED/REFUTED
    """
    if not gene:
        return None

    # Require a curated gene_term.term.id; without it we can't safely emit a
    # Gene edge (the prior HGNC.SYMBOL:{name} fallback produced malformed
    # CURIEs for aneuploidies, disease classes, etc. — see #2099).
    gene_id = _get_term_id(gene, ["gene_term", "term", "id"])
    if not gene_id:
        return None

    if gene.get("relationship_type") in _UNASSERTED_RELATIONSHIP_TYPES:
        return None

    predicate, association_class = _RELATIONSHIP_TYPE_EDGES.get(
        gene.get("relationship_type"),
        ("biolink:contributes_to", GeneToDiseaseAssociation),
    )

    # Format evidence (direct - attached to genetic entry)
    publications, supporting_text = _format_evidence(gene.get("evidence"), indirect=False)

    return association_class(
        id=_make_edge_id(),
        subject=gene_id,
        predicate=predicate,
        object=disease_id,
        subject_category="biolink:Gene",
        object_category="biolink:Disease",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


# Protective-effect patterns. Matched against environmental[].effect to flip the
# predicate from contributes_to → associated_with_decreased_likelihood_of when the
# curated text indicates the exposure reduces disease risk (see #2098).
_PROTECTIVE_EFFECT_PATTERNS = (
    re.compile(r"\breduces?\s+risk\b", re.IGNORECASE),
    re.compile(r"\bdecreased?\s+(odds|risk|chance|incidence|likelihood)\b", re.IGNORECASE),
    re.compile(r"\bprotect(s|ive|ion)?\s+against\b", re.IGNORECASE),
    re.compile(r"\blower(s|ed)?\s+(odds|risk|chance|incidence|likelihood)\b", re.IGNORECASE),
)


#: Biolink predicate for each declared disease-level `disease_effect`. Every
#: value has its own counterpart; MODULATES is explicitly non-directional, so it
#: maps to the non-causal `associated_with` rather than to a causal predicate.
_DISEASE_EFFECT_PREDICATES = {
    "TRIGGERS": "biolink:causes",
    "EXACERBATES": "biolink:exacerbates_condition",
    "PREDISPOSES": "biolink:predisposes_to_condition",
    "PROTECTS_AGAINST": "biolink:associated_with_decreased_likelihood_of",
    "MODULATES": "biolink:associated_with",
}

#: `causal_role` values that disclaim a causal reading of the exposure.
_NON_CAUSAL_ROLES = frozenset({"ASSOCIATED_ONLY"})


def _exposure_predicate(
    effect: str | None,
    links: list[dict[str, Any]] | None = None,
    disease_effect: str | None = None,
    causal_role: str | None = None,
) -> str:
    """Map an environmental entry to a Biolink predicate.

    Three sources, most authoritative first.

    `disease_effect` wins outright when set. It is the curator's own statement
    about the disease, which is exactly what this edge asserts, so nothing
    downstream of it needs to be consulted or reconciled. Each value maps to its
    own predicate (`_DISEASE_EFFECT_PREDICATES`), except that a `causal_role` of
    `ASSOCIATED_ONLY` downgrades any direction other than protective to
    `biolink:associated_with`, because that role explicitly disclaims causation.

    Failing that, the `influences_mechanisms[].environmental_effect` enum: if the
    entry declares mechanism links and *every* one is `PROTECTS_AGAINST`, the
    exposure is read as protective. Requiring unanimity keeps the disease-level
    edge honest, since one exposure can protect against one mechanism while
    driving another; a mixed set falls through rather than picking a winner. This
    rule exists because there was no way to state the disease-level claim
    directly, and `disease_effect` is the replacement for it (issue #11112).

    Otherwise, returns `biolink:associated_with_decreased_likelihood_of` when the
    curated `effect` text matches one of the protective phrasings below
    (case-insensitive, word-boundary matched):

      - `reduces? risk`
      - `decreased? (odds|risk|chance|incidence|likelihood)`
      - `protect(s|ive|ion)? against`
      - `lower(s|ed)? (odds|risk|chance|incidence|likelihood)`

    Any other `effect` value (including `None`, causal phrasings such as
    "TRIGGERS" / "Increases risk", or text that mentions reduction of a
    non-risk noun like "reduced HDL") falls through to the default
    `biolink:contributes_to`. Curators adding new protective environmental
    entries should set `environmental_effect: PROTECTS_AGAINST` on the mechanism
    link, or failing that phrase the `effect` text to match one of the patterns
    above; see #2098 and #8033 for context."""
    if disease_effect in _DISEASE_EFFECT_PREDICATES:
        predicate = _DISEASE_EFFECT_PREDICATES[disease_effect]
        if causal_role in _NON_CAUSAL_ROLES and disease_effect != "PROTECTS_AGAINST":
            return "biolink:associated_with"
        return predicate

    declared_effects = [
        link.get("environmental_effect")
        for link in (links or [])
        if isinstance(link, dict) and link.get("environmental_effect")
    ]
    if declared_effects and all(e == "PROTECTS_AGAINST" for e in declared_effects):
        return "biolink:associated_with_decreased_likelihood_of"

    if effect and any(p.search(effect) for p in _PROTECTIVE_EFFECT_PATTERNS):
        return "biolink:associated_with_decreased_likelihood_of"
    return "biolink:contributes_to"


def exposure_to_edge(disease_id: str, environmental: dict[str, Any]) -> ExposureEventToOutcomeAssociation | None:
    """
    Convert an environmental exposure entry to a KGX edge.

    Exposure → Disease. Predicate is `biolink:contributes_to` by default;
    if `effect` indicates a protective relationship (e.g., "Reduces risk
    of X"), use `biolink:associated_with_decreased_likelihood_of` instead.
    See #2098.

    `exposure_term.modifier` is emitted into `qualifiers` as the CURIE
    `MODIFIER_TO_CURIE` binds it to. Without it a deficiency exposure exports
    inverted: `Anencephaly` curates `ECTO:9000123` (exposure to folic acid) with
    `modifier: DECREASED`, meaning *low* folate contributes to the defect, but
    the bare triple reads as "exposure to folic acid contributes to anencephaly"
    — the opposite claim. See #8468.

    The qualifier attaches to the subject here and to the object on the
    Disease→process edges, which the CURIE itself does not say. It is recoverable
    from the edge either way: a disease is never the end a `decreased quality`
    describes, so on an exposure edge it can only be the exposure and on a
    Disease→process edge only the process. Biolink's typed
    `subject_direction_qualifier`/`object_direction_qualifier` would state it
    outright, but neither is on `ExposureEventToOutcomeAssociation` or
    `Association` in the pinned bindings. See #9132.

    Args:
        disease_id: The disease term ID
        environmental: An environmental dict from environmental[]

    Returns:
        ExposureEventToOutcomeAssociation or None if exposure_term.term.id is missing
    """
    exposure_id = _get_term_id(environmental, ["exposure_term", "term", "id"])
    if not exposure_id:
        return None

    # Format evidence (direct - attached to environmental entry)
    publications, supporting_text = _format_evidence(environmental.get("evidence"), indirect=False)

    predicate = _exposure_predicate(
        environmental.get("effect"),
        environmental.get("influences_mechanisms"),
        environmental.get("disease_effect"),
        environmental.get("causal_role"),
    )

    exposure_term = environmental.get("exposure_term")
    modifier = exposure_term.get("modifier") if isinstance(exposure_term, dict) else None
    qualifier_curie = MODIFIER_TO_CURIE.get(modifier) if modifier else None
    qualifiers = [qualifier_curie] if qualifier_curie else None

    return ExposureEventToOutcomeAssociation(
        id=_make_edge_id(),
        subject=exposure_id,
        predicate=predicate,
        object=disease_id,
        subject_category="biolink:ExposureEvent",
        object_category="biolink:Disease",
        qualifiers=qualifiers,
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def molecular_function_to_edge(
    disease_id: str, mf: dict[str, Any], parent_evidence: list[dict[str, Any]] | None = None
) -> Association | None:
    """
    Convert a molecular function entry to a KGX edge.

    Same pattern as biological_process_to_edge: Disease affects GO molecular function,
    with the modifier emitted as a qualifier CURIE.

    Args:
        disease_id: The disease term ID
        mf: A molecular function dict from pathophysiology[].molecular_functions[]
        parent_evidence: Evidence from parent pathophysiology mechanism (indirect)

    Returns:
        Association or None if term.id is missing
    """
    term_id = _get_term_id(mf, ["term", "id"])
    if not term_id:
        return None

    modifier = mf.get("modifier")
    qualifier_curie = MODIFIER_TO_CURIE.get(modifier) if modifier else None

    publications, supporting_text = _format_evidence(parent_evidence, indirect=True)

    qualifiers = []
    if qualifier_curie:
        qualifiers.append(qualifier_curie)

    return Association(
        id=_make_edge_id(),
        subject=disease_id,
        predicate="biolink:affects",
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:MolecularActivity",
        qualifiers=qualifiers if qualifiers else None,
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def cellular_component_to_edge(
    disease_id: str, component: dict[str, Any], parent_evidence: list[dict[str, Any]] | None = None
) -> Association | None:
    """
    Convert a cellular component entry to a KGX edge.

    Args:
        disease_id: The disease term ID
        component: A cellular component dict from pathophysiology[].cellular_components[]
        parent_evidence: Evidence from parent pathophysiology mechanism (indirect)

    Returns:
        Association or None if term.id is missing
    """
    term_id = _get_term_id(component, ["term", "id"])
    if not term_id:
        return None

    publications, supporting_text = _format_evidence(parent_evidence, indirect=True)

    return Association(
        id=_make_edge_id(),
        subject=disease_id,
        predicate="biolink:has_participant",
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:CellularComponent",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def chemical_entity_to_edge(
    disease_id: str, chemical: dict[str, Any], parent_evidence: list[dict[str, Any]] | None = None
) -> Association | None:
    """
    Convert a chemical entity entry to a KGX edge.

    Args:
        disease_id: The disease term ID
        chemical: A chemical entity dict from pathophysiology[].chemical_entities[]
        parent_evidence: Evidence from parent pathophysiology mechanism (indirect)

    Returns:
        Association or None if term.id is missing
    """
    term_id = _get_term_id(chemical, ["term", "id"])
    if not term_id:
        return None

    publications, supporting_text = _format_evidence(parent_evidence, indirect=True)

    return Association(
        id=_make_edge_id(),
        subject=disease_id,
        predicate="biolink:has_participant",
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:ChemicalEntity",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def pathway_to_edge(
    disease_id: str, pathway: dict[str, Any], parent_evidence: list[dict[str, Any]] | None = None
) -> Association | None:
    """
    Convert a pathway entry to a KGX edge.

    Same pattern as biological_process_to_edge: Disease affects GO biological process
    (pathways are GO BP terms), with the modifier emitted as a qualifier CURIE.

    Args:
        disease_id: The disease term ID
        pathway: A pathway dict from pathophysiology[].pathways[]
        parent_evidence: Evidence from parent pathophysiology mechanism (indirect)

    Returns:
        Association or None if term.id is missing
    """
    term_id = _get_term_id(pathway, ["term", "id"])
    if not term_id:
        return None

    modifier = pathway.get("modifier")
    qualifier_curie = MODIFIER_TO_CURIE.get(modifier) if modifier else None

    publications, supporting_text = _format_evidence(parent_evidence, indirect=True)

    qualifiers = []
    if qualifier_curie:
        qualifiers.append(qualifier_curie)

    return Association(
        id=_make_edge_id(),
        subject=disease_id,
        predicate="biolink:affects",
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:Pathway",
        qualifiers=qualifiers if qualifiers else None,
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def protein_complex_to_edge(
    disease_id: str, complex_: dict[str, Any], parent_evidence: list[dict[str, Any]] | None = None
) -> Association | None:
    """
    Convert a protein complex entry to a KGX edge.

    Args:
        disease_id: The disease term ID
        complex_: A protein complex dict from pathophysiology[].protein_complexes[]
        parent_evidence: Evidence from parent pathophysiology mechanism (indirect)

    Returns:
        Association or None if term.id is missing
    """
    term_id = _get_term_id(complex_, ["term", "id"])
    if not term_id:
        return None

    publications, supporting_text = _format_evidence(parent_evidence, indirect=True)

    return Association(
        id=_make_edge_id(),
        subject=disease_id,
        predicate="biolink:has_participant",
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:MacromolecularComplex",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def inheritance_to_edge(
    disease_id: str, inheritance: dict[str, Any]
) -> DiseaseOrPhenotypicFeatureToGeneticInheritanceAssociation | None:
    """
    Convert an inheritance entry to a KGX edge.

    Args:
        disease_id: The disease term ID
        inheritance: An inheritance dict from inheritance[]

    Returns:
        DiseaseOrPhenotypicFeatureToGeneticInheritanceAssociation or None if
        inheritance_term.term.id is missing
    """
    term_id = _get_term_id(inheritance, ["inheritance_term", "term", "id"])
    if not term_id:
        return None

    publications, supporting_text = _format_evidence(inheritance.get("evidence"), indirect=False)

    return DiseaseOrPhenotypicFeatureToGeneticInheritanceAssociation(
        id=_make_edge_id(),
        subject=disease_id,
        predicate="biolink:has_mode_of_inheritance",
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:GeneticInheritance",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def infectious_agent_to_edge(
    disease_id: str, agent: dict[str, Any]
) -> Association | None:
    """
    Convert an infectious agent entry to a KGX edge.

    Organism → Disease using biolink:causes.

    Args:
        disease_id: The disease term ID
        agent: An infectious agent dict from infectious_agent[]

    Returns:
        Association or None if infectious_agent_term.term.id is missing
    """
    agent_id = _get_term_id(agent, ["infectious_agent_term", "term", "id"])
    if not agent_id:
        return None

    publications, supporting_text = _format_evidence(agent.get("evidence"), indirect=False)

    return Association(
        id=_make_edge_id(),
        subject=agent_id,
        predicate="biolink:causes",
        object=disease_id,
        subject_category="biolink:OrganismTaxon",
        object_category="biolink:Disease",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def histopathology_to_edge(
    disease_id: str, finding: dict[str, Any]
) -> DiseaseToPhenotypicFeatureAssociation | None:
    """
    Convert a histopathology finding to a KGX edge.

    Histopathological findings (NCIT morphologic findings) are treated as
    phenotypic features: Disease has_phenotype HistopathologyFinding.

    Args:
        disease_id: The disease term ID
        finding: A histopathology dict from histopathology[]

    Returns:
        DiseaseToPhenotypicFeatureAssociation or None if finding_term.term.id is missing
    """
    term_id = _get_term_id(finding, ["finding_term", "term", "id"])
    if not term_id:
        return None

    publications, supporting_text = _format_evidence(finding.get("evidence"), indirect=False)

    return DiseaseToPhenotypicFeatureAssociation(
        id=_make_edge_id(),
        subject=disease_id,
        predicate="biolink:has_phenotype",
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:PhenotypicFeature",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def biomarker_to_edge(
    disease_id: str, biochemical: dict[str, Any]
) -> Association | None:
    """
    Convert a biochemical/biomarker entry to a KGX edge.

    Disease has_biomarker ChemicalEntity/Biomarker.

    Args:
        disease_id: The disease term ID
        biochemical: A biochemical dict from biochemical[]

    Returns:
        Association or None if biomarker_term.term.id is missing
    """
    term_id = _get_term_id(biochemical, ["biomarker_term", "term", "id"])
    if not term_id:
        return None

    publications, supporting_text = _format_evidence(biochemical.get("evidence"), indirect=False)

    return Association(
        id=_make_edge_id(),
        subject=disease_id,
        predicate="biolink:has_biomarker",
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:MolecularEntity",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def therapeutic_agent_to_edge(
    disease_id: str, agent: dict[str, Any], parent_evidence: list[dict[str, Any]] | None = None
) -> ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation | None:
    """
    Convert a therapeutic agent (specific drug) to a KGX edge.

    TherapeuticAgent → Disease using treats_or_applied_or_studied_to_treat.
    These are specific drugs (NCIT/CHEBI) nested under treatment_term.therapeutic_agent[].

    Args:
        disease_id: The disease term ID
        agent: A therapeutic agent dict from treatments[].treatment_term.therapeutic_agent[]
        parent_evidence: Evidence from parent treatment (indirect)

    Returns:
        ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation or None if term.id is missing
    """
    agent_id = _get_term_id(agent, ["term", "id"])
    if not agent_id:
        return None

    publications, supporting_text = _format_evidence(parent_evidence, indirect=True)

    return ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation(
        id=_make_edge_id(),
        subject=agent_id,
        predicate="biolink:treats_or_applied_or_studied_to_treat",
        object=disease_id,
        subject_category="biolink:ChemicalEntity",
        object_category="biolink:Disease",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def treatment_target_phenotype_to_edge(
    disease_id: str, treatment_id: str, phenotype: dict[str, Any],
    parent_evidence: list[dict[str, Any]] | None = None
) -> ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation | None:
    """
    Convert a treatment's target phenotype to a KGX edge.

    Treatment → Phenotype with disease_context_qualifier linking back to the disease.
    This captures "treatment X treats phenotype Y in the context of disease Z".

    Args:
        disease_id: The disease term ID (used as disease_context_qualifier)
        treatment_id: The treatment term ID (NCIT)
        phenotype: A phenotype descriptor dict from treatments[].target_phenotypes[]
        parent_evidence: Evidence from parent treatment (indirect)

    Returns:
        ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation or None if term.id is missing
    """
    phenotype_id = _get_term_id(phenotype, ["term", "id"])
    if not phenotype_id:
        return None

    publications, supporting_text = _format_evidence(parent_evidence, indirect=True)

    return ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation(
        id=_make_edge_id(),
        subject=treatment_id,
        predicate="biolink:treats_or_applied_or_studied_to_treat",
        object=phenotype_id,
        subject_category="biolink:Treatment",
        object_category="biolink:PhenotypicFeature",
        disease_context_qualifier=disease_id,
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def differential_diagnosis_to_edge(
    disease_id: str, differential: dict[str, Any]
) -> Association | None:
    """
    Convert a differential diagnosis to a Disease -> Disease edge (#2100).

    Biolink 4.4 has no differential-diagnosis predicate (the
    ``disease_has_differential_diagnosis`` the issue hoped for does not exist).
    ``biolink:similar_to`` -- "holds between an entity and some other entity with
    similar features" -- is the closest canonical predicate: a differential is
    on the list because it presents like the disease, which is a claim about
    shared features and nothing stronger. It is symmetric, as a differential
    relationship is.

    Args:
        disease_id: The disease term ID
        differential: A dict from differential_diagnoses[]

    Returns:
        Association or None if disease_term.term.id is missing or names the
        disease itself
    """
    term_id = _get_term_id(differential, ["disease_term", "term", "id"])
    if not term_id or term_id == disease_id:
        return None

    publications, supporting_text = _format_evidence(differential.get("evidence"), indirect=False)

    return Association(
        id=_make_edge_id(),
        subject=disease_id,
        predicate="biolink:similar_to",
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:Disease",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def diagnosis_to_edge(disease_id: str, diagnosis: dict[str, Any]) -> Association | None:
    """
    Convert a diagnostic approach to a Disease -> Procedure edge (#2100).

    ``biolink:is_diagnosed_by`` is the only Biolink predicate from a disease to
    the thing that diagnoses it. Its declared range, ``diagnostic aid`` ("a
    device or substance"), is narrower than what ``diagnosis_term`` binds -- an
    NCIT procedure such as computed tomography -- so the object is typed by what
    the term is, ``biolink:Procedure``, rather than by the predicate's range.

    Args:
        disease_id: The disease term ID
        diagnosis: A dict from diagnosis[]

    Returns:
        Association or None if diagnosis_term.term.id is missing
    """
    term_id = _get_term_id(diagnosis, ["diagnosis_term", "term", "id"])
    if not term_id:
        return None

    publications, supporting_text = _format_evidence(diagnosis.get("evidence"), indirect=False)

    return Association(
        id=_make_edge_id(),
        subject=disease_id,
        predicate="biolink:is_diagnosed_by",
        object=term_id,
        subject_category="biolink:Disease",
        object_category="biolink:Procedure",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


# Accession prefixes that do not name a dataset node. A publication (PMID, DOI)
# is cited elsewhere as an edge's `publications`, so typing it `biolink:Dataset`
# would give one id two categories; a DOI can name a dataset, but nothing in the
# record says which kind this one is. A URL is not a CURIE. A trial is exported
# from `clinical_trials` as a `biolink:ClinicalTrial`.
NON_DATASET_ACCESSION_PREFIXES = frozenset(
    {"pmid", "pmc", "doi", "http", "https", "url", "clinicaltrials"}
)


def dataset_id(dataset: dict[str, Any]) -> str | None:
    """
    The KGX node id for a ``datasets[]`` entry: its accession, when it names a dataset.

    Accessions are CURIEs into a data repository (``geo:GSE…``, ``ega:EGAS…``).
    The prefix is lowercased, the KB's own convention, so ``GEO:GSE1`` and
    ``geo:GSE1`` are one node. A value with whitespace, no prefix, or a prefix in
    ``NON_DATASET_ACCESSION_PREFIXES`` is skipped.
    """
    accession = dataset.get("accession")
    if not isinstance(accession, str):
        return None
    accession = accession.strip()
    if ":" not in accession or any(ch.isspace() for ch in accession):
        return None
    prefix, local_id = accession.split(":", 1)
    prefix = prefix.lower()
    if prefix in NON_DATASET_ACCESSION_PREFIXES or not local_id:
        return None
    return f"{prefix}:{local_id}"


def dataset_to_edge(disease_id: str, dataset: dict[str, Any]) -> Association | None:
    """
    Convert a dataset record to a Dataset -> Disease edge (#2103).

    Biolink has no dataset-to-disease predicate. ``biolink:mentions`` is its
    pattern for an information content entity (``dataset`` is one) that refers to
    a named thing when the specific context is not modelled -- which is what a
    ``datasets[]`` entry asserts: this dataset is about this disease. The
    dataset's own ``publication`` is carried with the evidence references.

    Args:
        disease_id: The disease term ID
        dataset: A dict from datasets[]

    Returns:
        Association or None if the accession is not a CURIE
    """
    accession = dataset_id(dataset)
    if not accession:
        return None

    publications, supporting_text = _format_evidence(dataset.get("evidence"), indirect=False)
    publication = dataset.get("publication")
    if isinstance(publication, str) and publication and publication not in publications:
        publications.append(publication)

    return Association(
        id=_make_edge_id(),
        subject=accession,
        predicate="biolink:mentions",
        object=disease_id,
        subject_category="biolink:Dataset",
        object_category="biolink:Disease",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def clinical_trial_id(trial: dict[str, Any]) -> str | None:
    """
    The KGX node id for a ``clinical_trials[]`` entry.

    An NCT identifier (in ``name``, else in a ``clinicaltrials:`` evidence
    reference) becomes ``clinicaltrials:NCT…``. A trial on another registry is
    keyed on the ``ICTRP:`` record the entry cites -- the one whose identifier is
    the trial ``name``, else the only one cited. The exporter never derives a
    registry id from free text, so a trial named only by acronym and citing no
    registry record has no node.
    """
    nct_id = _resolve_nct_id(trial)
    if nct_id:
        return f"clinicaltrials:{nct_id}"

    ictrp_refs = []
    for item in trial.get("evidence") or []:
        reference = item.get("reference") if isinstance(item, dict) else None
        if (
            isinstance(reference, str)
            and reference.startswith("ICTRP:")
            and reference not in ictrp_refs
        ):
            ictrp_refs.append(reference)
    name = str(trial.get("name") or "").strip()
    if f"ICTRP:{name}" in ictrp_refs:
        return f"ICTRP:{name}"
    if len(ictrp_refs) == 1:
        return ictrp_refs[0]
    return None


def clinical_trial_to_edge(
    disease_id: str, trial_id: str, trial: dict[str, Any]
) -> Association:
    """
    Convert a clinical trial to a ClinicalTrial -> Disease edge (#2103).

    Biolink models a trial's conditions as a node property
    (``clinical_trial_conditions``), not an edge, and its trial predicates
    (``in_clinical_trials_for``) take a chemical as subject. The edge is
    therefore the generic ``biolink:related_to_at_instance_level``; the subject
    category says what kind of relation it is.

    Args:
        disease_id: The disease term ID
        trial_id: The trial's node id, from :func:`clinical_trial_id`
        trial: A dict from clinical_trials[]

    Returns:
        Association
    """
    publications, supporting_text = _format_evidence(trial.get("evidence"), indirect=False)

    return Association(
        id=_make_edge_id(),
        subject=trial_id,
        predicate="biolink:related_to_at_instance_level",
        object=disease_id,
        subject_category="biolink:ClinicalTrial",
        object_category="biolink:Disease",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def clinical_trial_target_phenotype_to_edge(
    trial_id: str, phenotype: dict[str, Any], parent_evidence: list[dict[str, Any]] | None = None
) -> Association | None:
    """
    Convert a trial's target phenotype to a ClinicalTrial -> PhenotypicFeature edge.

    Same predicate as :func:`clinical_trial_to_edge`; the evidence is the
    trial's, so it is flagged as inherited.

    Args:
        trial_id: The trial's node id, from :func:`clinical_trial_id`
        phenotype: A descriptor dict from clinical_trials[].target_phenotypes[]
        parent_evidence: Evidence from the parent trial (indirect)

    Returns:
        Association or None if term.id is missing
    """
    phenotype_id = _get_term_id(phenotype, ["term", "id"])
    if not phenotype_id:
        return None

    publications, supporting_text = _format_evidence(parent_evidence, indirect=True)

    return Association(
        id=_make_edge_id(),
        subject=trial_id,
        predicate="biolink:related_to_at_instance_level",
        object=phenotype_id,
        subject_category="biolink:ClinicalTrial",
        object_category=(
            "biolink:Disease" if phenotype_id.startswith("MONDO:") else "biolink:PhenotypicFeature"
        ),
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


# Mapping from category string to biolink node class
_CATEGORY_TO_NODE_CLASS: dict[str, type[NamedThing]] = {
    "biolink:Disease": Disease,
    "biolink:PhenotypicFeature": PhenotypicFeature,
    "biolink:Cell": Cell,
    "biolink:AnatomicalEntity": AnatomicalEntity,
    "biolink:BiologicalProcess": BiologicalProcess,
    "biolink:MolecularActivity": MolecularActivity,
    "biolink:CellularComponent": CellularComponent,
    "biolink:ChemicalEntity": ChemicalEntity,
    "biolink:Pathway": Pathway,
    "biolink:MacromolecularComplex": MacromolecularComplex,
    "biolink:Treatment": Treatment,
    "biolink:Gene": Gene,
    "biolink:GeneticInheritance": GeneticInheritance,
    "biolink:OrganismTaxon": OrganismTaxon,
    "biolink:MolecularEntity": MolecularEntity,
    "biolink:ExposureEvent": ExposureEvent,
    "biolink:PathologicalProcess": PathologicalProcess,
    "biolink:Procedure": Procedure,
    "biolink:Dataset": Dataset,
    "biolink:ClinicalTrial": ClinicalTrial,
}


def _make_node(node_id: str, name: str | None, category: str) -> NamedThing:
    """
    Create a biolink node of the appropriate type.

    Args:
        node_id: The CURIE identifier (e.g., "MONDO:0004979")
        name: Human-readable label
        category: Biolink category string (e.g., "biolink:Disease")

    Returns:
        A NamedThing subclass instance with the correct category
    """
    cls = _CATEGORY_TO_NODE_CLASS.get(category, NamedThing)
    return cls(id=node_id, name=name, provided_by=[KNOWLEDGE_SOURCE])


def subtype_disease_ids(record: dict[str, Any]) -> dict[str, tuple[str, str | None]]:
    """Map each `has_subtypes[].name` to its bound `subtype_term` (#12316).

    Only subtypes carrying a `subtype_term.term.id` appear; a subtype without
    one has no identifier to anchor an edge to, so items pointing only at such
    subtypes fall back to the parent disease (see `_edge_subjects`). The value
    is `(term id, term label)`.
    """
    out: dict[str, tuple[str, str | None]] = {}
    for subtype in record.get("has_subtypes") or []:
        if not isinstance(subtype, dict):
            continue
        name = subtype.get("name")
        term_id = _get_term_id(subtype, ["subtype_term", "term", "id"])
        if name and term_id:
            out[name] = (term_id, _get_term_id(subtype, ["subtype_term", "term", "label"]))
    return out


def _edge_subjects(
    item: dict[str, Any], disease_id: str, subtypes: dict[str, tuple[str, str | None]]
) -> list[tuple[str, dict[str, Any]]]:
    """The diseases an item's edges should name, each with the item as it holds there.

    An item scoped with `subtype:` or `subtypes:` is a claim about those
    subtypes, so it gets one edge per subtype term and none on the parent
    (#12316); the `subclass_of` edges already connect them. When it names
    several, the frequency is not known for any one of them and is left off.

    When no named subtype has a term of its own (unbound, undeclared, or bound
    to the parent's own term), the edge falls back to the parent `disease_term`
    without its frequency, which was measured in the subtype.
    """
    names = subtype_scopes(item)
    if not names:
        return [(disease_id, item)]
    targets = dict.fromkeys(subtypes[n][0] for n in names if n in subtypes)
    targets.pop(disease_id, None)
    if targets:
        scoped = for_one_subtype(item)
        return [(target, scoped) for target in targets]
    whole = for_whole_disease(item)
    return [(disease_id, whole)] if whole is not None else []


# Slots of a phenotype that describe it in the parent disease, not in a subtype.
_PARENT_ONLY_SLOTS = frozenset(
    {"frequency", "description", "subtype", "subtypes", "phenotype_contexts", "evidence"}
)
# "3/8", or "14/16 (88%)": a count, optionally followed by its percentage.
_RATIO_FREQUENCY = re.compile(r"^(\d+)\s*/\s*(\d+)(?:\s*\(\s*\d+(?:\.\d+)?\s*%\s*\))?$")
_PERCENT_FREQUENCY = re.compile(r"^(\d+(?:\.\d+)?)\s*%$")
_HP_FREQUENCY = re.compile(r"^HP[:_](\d{7})$")


def context_frequency_fields(frequency: str | None) -> dict[str, Any]:
    """Biolink frequency slots for a frequency written in a phenotype context.

    Contexts record a frequency as the enum (``FREQUENT``), an HPO frequency
    term, a count (``3/8``, or ``14/16 (88%)``) or a percentage (``82%``). The
    enum and the HPO term become ``frequency_qualifier``; a count becomes
    ``has_count`` / ``has_total`` / ``has_percentage`` (computed from the count,
    not the rounded figure written beside it), and a percentage
    ``has_percentage``. Anything else gives no frequency rather than a guessed one.

    >>> context_frequency_fields("3/8")
    {'has_count': 3, 'has_total': 8, 'has_percentage': 37.5}
    >>> context_frequency_fields("14/16 (88%)")
    {'has_count': 14, 'has_total': 16, 'has_percentage': 87.5}
    >>> context_frequency_fields("Frequent")
    {'frequency_qualifier': 'HP:0040282'}
    >>> context_frequency_fields("about half")
    {}
    """
    text = str(frequency or "").strip()
    if not text:
        return {}
    hp = _HP_FREQUENCY.match(text)
    if hp:
        return {"frequency_qualifier": f"HP:{hp.group(1)}"}
    key = re.sub(r"[\s\-]+", "_", text).upper()
    if key in FREQUENCY_TO_HP:
        return {"frequency_qualifier": FREQUENCY_TO_HP[key]}
    ratio = _RATIO_FREQUENCY.match(text)
    if ratio:
        count, total = int(ratio.group(1)), int(ratio.group(2))
        if 0 < total and count <= total:
            return {
                "has_count": count,
                "has_total": total,
                "has_percentage": round(100 * count / total, 2),
            }
        return {}
    percent = _PERCENT_FREQUENCY.match(text)
    if percent and float(percent.group(1)) <= 100:
        return {"has_percentage": float(percent.group(1))}
    return {}


def subtype_gene_ids(record: dict[str, Any]) -> dict[str, set[str]]:
    """Gene ids each ``has_subtypes[]`` row is defined by, keyed on its name."""
    out: dict[str, set[str]] = {}
    for subtype in record.get("has_subtypes") or []:
        if isinstance(subtype, dict) and subtype.get("name"):
            out[subtype["name"]] = {
                gid
                for gene in subtype.get("genes") or []
                if (gid := _get_term_id(gene, ["term", "id"]))
            }
    return out


def phenotype_context_claims(
    phenotype: dict[str, Any],
    disease_id: str,
    subtypes: dict[str, tuple[str, str | None]],
    subtype_genes: dict[str, set[str]],
) -> dict[str, tuple[str | None, list[dict[str, Any]]]]:
    """What a phenotype's ``phenotype_contexts`` say about each subtype term.

    Maps a subtype term to ``(frequency, evidence)``: the frequency the contexts
    give for that subtype (:func:`~dismech.export.subtype_scope.context_frequency`,
    ``None`` when they give none or disagree) and the contexts' own evidence.

    A subtype with no term of its own (or bound to the parent's term) is left
    out: there is nothing to name. So is one whose every context says the
    phenotype is absent.
    """
    by_term: dict[str, list[tuple[str, dict[str, Any]]]] = {}
    absent_terms: set[str] = set()
    for name, contexts in subtype_contexts(phenotype).items():
        if name not in subtypes:
            continue
        term_id = subtypes[name][0]
        if term_id == disease_id:
            continue
        for context in contexts:
            if context_is_absent(context):
                absent_terms.add(term_id)
            else:
                by_term.setdefault(term_id, []).append((name, context))

    out: dict[str, tuple[str | None, list[dict[str, Any]]]] = {}
    for term_id, named in by_term.items():
        # Two subtype names bound to one term: their contexts count together,
        # and a frequency only stands if every one of them gives it. A context
        # saying the phenotype is absent disagrees with any frequency, so the
        # edge is kept (another context saw it) but carries none.
        frequencies = {
            context_frequency([c for n, c in named if n == name], subtype_genes.get(name, set()))
            for name in dict.fromkeys(n for n, _ in named)
        }
        frequency = (
            frequencies.pop() if len(frequencies) == 1 and term_id not in absent_terms else None
        )
        evidence = [
            e for _, c in named for e in c.get("evidence") or [] if isinstance(e, dict)
        ]
        out[term_id] = (frequency, evidence)
    return out


def _has_frequency(edge: Association) -> bool:
    return any(
        getattr(edge, slot, None) is not None
        for slot in ("frequency_qualifier", "has_count", "has_total", "has_percentage")
    )


def _add_context(
    edge: Association, frequency: str | None, evidence: list[dict[str, Any]]
) -> None:
    """Put a context's frequency and evidence on an edge.

    The frequency is only set on a phenotype edge that has none of its own, so a
    frequency curated on the phenotype is never overwritten.
    """
    if isinstance(edge, DiseaseToPhenotypicFeatureAssociation) and not _has_frequency(edge):
        for slot, value in context_frequency_fields(frequency).items():
            setattr(edge, slot, value)
    publications, supporting_text = _format_evidence(evidence)
    if publications:
        edge.publications = list(dict.fromkeys([*(edge.publications or []), *publications]))
    if supporting_text:
        edge.supporting_text = [*(edge.supporting_text or []), *supporting_text]


def phenotype_edges(
    phenotypes: list[dict[str, Any]],
    disease_id: str,
    subtypes: dict[str, tuple[str, str | None]],
    subtype_genes: dict[str, set[str]],
    pathophysiology_names: set[str] | None = None,
) -> Iterator["EdgeWithEvidence"]:
    """All edges for an entry's ``phenotypes[]``, subtype contexts included.

    Each phenotype's own edges come from its ``subtype:``/``subtypes:`` scope
    (:func:`_edge_subjects`), as before. Each context naming a subtype with a
    term then puts the phenotype on that subtype, with the context's frequency
    and evidence. The parent edge is not changed.

    A context never writes a second edge for a subtype and phenotype term the
    entry already states:

    * when the phenotype itself is scoped to that subtype, the context's
      evidence is added to that edge, and its frequency too if the edge has
      none (the case when the phenotype names several subtypes, and so has no
      frequency for any one of them);
    * when another phenotype row already puts the same term on that subtype,
      that row is the curator's statement for the subtype, and the context
      adds nothing.
    """
    rows: list[tuple[dict[str, Any], list[tuple[str, Association]]]] = []
    stated: set[tuple[str, str]] = set()
    for phenotype in phenotypes:
        own: list[tuple[str, Association]] = []
        for target_id, scoped in _edge_subjects(phenotype, disease_id, subtypes):
            edge = phenotype_to_edge(
                target_id, scoped, pathophysiology_names
            ) or disease_comorbidity_to_edge(target_id, scoped)
            if edge:
                own.append((target_id, edge))
                stated.add((edge.subject, edge.object))
        rows.append((phenotype, own))

    context_edges: list[EdgeWithEvidence] = []
    for phenotype, own in rows:
        claims = phenotype_context_claims(phenotype, disease_id, subtypes, subtype_genes)
        own_targets = {target for target, _ in own}
        for target_id, edge in own:
            evidence = list(phenotype.get("evidence") or [])
            if target_id in claims:
                frequency, context_evidence = claims[target_id]
                _add_context(edge, frequency, context_evidence)
                evidence.extend(context_evidence)
            yield EdgeWithEvidence(edge, evidence or None, "phenotypes")

        # The phenotype as it holds in a subtype: its own frequency,
        # description, scope and evidence are about the parent, so they stay.
        base = {k: v for k, v in phenotype.items() if k not in _PARENT_ONLY_SLOTS}
        for target_id, (frequency, evidence) in claims.items():
            if target_id in own_targets:
                continue
            item = {**base, "evidence": evidence}
            edge = phenotype_to_edge(target_id, item, pathophysiology_names) or (
                disease_comorbidity_to_edge(target_id, item)
            )
            if edge is None or (edge.subject, edge.object) in stated:
                continue
            stated.add((edge.subject, edge.object))
            _add_context(edge, frequency, [])
            context_edges.append(
                EdgeWithEvidence(edge, evidence or None, "phenotypes.phenotype_contexts")
            )
    yield from context_edges


def subtype_evidence(record: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    """Evidence for each bound subtype term, keyed on the term id.

    Two subtypes bound to one term pool their `evidence:` lists, because they
    are exported as a single `subclass_of` edge.
    """
    out: dict[str, list[dict[str, Any]]] = {}
    for subtype in record.get("has_subtypes") or []:
        if not isinstance(subtype, dict):
            continue
        term_id = _get_term_id(subtype, ["subtype_term", "term", "id"])
        if subtype.get("name") and term_id:
            out.setdefault(term_id, []).extend(
                e for e in subtype.get("evidence") or [] if isinstance(e, dict)
            )
    return out


def subtype_to_edge(
    subtype_id: str,
    disease_id: str,
    evidence: list[dict[str, Any]] | None = None,
) -> Association | None:
    """`subtype subclass_of disease`, linking a subtype node to its parent.

    Without it a subtype node reached only by its own gene or phenotype edges
    would sit apart from the disease entry it belongs to. Self-loops (a
    subtype bound to the parent's own term) are not emitted. `evidence` is the
    `has_subtypes[].evidence` list, carried as the edge's publications.
    """
    if not subtype_id or subtype_id == disease_id:
        return None
    publications, supporting_text = _format_evidence(evidence, indirect=False)
    return Association(
        id=_make_edge_id(),
        subject=subtype_id,
        predicate="biolink:subclass_of",
        object=disease_id,
        subject_category="biolink:Disease",
        object_category="biolink:Disease",
        publications=publications if publications else None,
        supporting_text=supporting_text if supporting_text else None,
        primary_knowledge_source=KNOWLEDGE_SOURCE,
        knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
        agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
    )


def extract_nodes(record: dict[str, Any]) -> Iterator[NamedThing]:
    """
    Extract all unique KGX nodes from a disorder record.

    Walks the same record structure as transform() but yields node objects
    instead of edges. Each unique entity ID is emitted only once.

    Args:
        record: A disorder dict loaded from YAML

    Yields:
        NamedThing subclass instances for all unique entities
    """
    seen: set[str] = set()

    def _emit(node_id: str | None, name: str | None, category: str) -> NamedThing | None:
        if not node_id or node_id in seen:
            return None
        seen.add(node_id)
        return _make_node(node_id, name, category)

    # Disease node
    disease_id = _get_term_id(record, ["disease_term", "term", "id"])
    if not disease_id:
        return
    disease_label = _get_term_id(record, ["disease_term", "term", "label"])
    node = _emit(disease_id, record.get("name") or disease_label, "biolink:Disease")
    if node:
        yield node

    # Subtype disease nodes (#12316): the targets of subtype-scoped edges.
    for subtype_id, subtype_label in subtype_disease_ids(record).values():
        node = _emit(subtype_id, subtype_label, "biolink:Disease")
        if node:
            yield node

    # Phenotype nodes. MONDO-typed entries describe a comorbid disease and
    # must be emitted with category biolink:Disease, not biolink:PhenotypicFeature.
    for phenotype in record.get("phenotypes") or []:
        term_id = _get_term_id(phenotype, ["phenotype_term", "term", "id"])
        label = _get_term_id(phenotype, ["phenotype_term", "term", "label"])
        category = (
            "biolink:Disease"
            if term_id and term_id.startswith("MONDO:")
            else "biolink:PhenotypicFeature"
        )
        node = _emit(term_id, phenotype.get("name") or label, category)
        if node:
            yield node

    # Pathophysiology sub-entities
    for patho in record.get("pathophysiology") or []:
        for cell_type in patho.get("cell_types") or []:
            term_id = _get_term_id(cell_type, ["term", "id"])
            label = _get_term_id(cell_type, ["term", "label"])
            node = _emit(term_id, cell_type.get("preferred_term") or label, "biolink:Cell")
            if node:
                yield node

        for location in patho.get("locations") or []:
            term_id = _get_term_id(location, ["term", "id"])
            label = _get_term_id(location, ["term", "label"])
            node = _emit(term_id, location.get("preferred_term") or label, "biolink:AnatomicalEntity")
            if node:
                yield node

        for process in patho.get("biological_processes") or []:
            term_id = _get_term_id(process, ["term", "id"])
            label = _get_term_id(process, ["term", "label"])
            node = _emit(term_id, process.get("preferred_term") or label, "biolink:BiologicalProcess")
            if node:
                yield node

        for mf in patho.get("molecular_functions") or []:
            term_id = _get_term_id(mf, ["term", "id"])
            label = _get_term_id(mf, ["term", "label"])
            node = _emit(term_id, mf.get("preferred_term") or label, "biolink:MolecularActivity")
            if node:
                yield node

        for component in patho.get("cellular_components") or []:
            term_id = _get_term_id(component, ["term", "id"])
            label = _get_term_id(component, ["term", "label"])
            node = _emit(term_id, component.get("preferred_term") or label, "biolink:CellularComponent")
            if node:
                yield node

        for chemical in patho.get("chemical_entities") or []:
            term_id = _get_term_id(chemical, ["term", "id"])
            label = _get_term_id(chemical, ["term", "label"])
            node = _emit(term_id, chemical.get("preferred_term") or label, "biolink:ChemicalEntity")
            if node:
                yield node

        for pathway in patho.get("pathways") or []:
            term_id = _get_term_id(pathway, ["term", "id"])
            label = _get_term_id(pathway, ["term", "label"])
            node = _emit(term_id, pathway.get("preferred_term") or label, "biolink:Pathway")
            if node:
                yield node

        for complex_ in patho.get("protein_complexes") or []:
            term_id = _get_term_id(complex_, ["term", "id"])
            label = _get_term_id(complex_, ["term", "label"])
            node = _emit(term_id, complex_.get("preferred_term") or label, "biolink:MacromolecularComplex")
            if node:
                yield node

    # Treatment nodes (action term + therapeutic agents)
    for treatment in record.get("treatments") or []:
        treatment_id = _get_term_id(treatment, ["treatment_term", "term", "id"])
        treatment_label = _get_term_id(treatment, ["treatment_term", "term", "label"])
        # Use the canonical ontology label, not the free-text treatment.name —
        # multiple disorders share one NCIT CURIE with different free-text names,
        # and dedup would otherwise pick whichever name wins.
        node = _emit(treatment_id, treatment_label or treatment.get("name"), "biolink:Treatment")
        if node:
            yield node

        treatment_term = treatment.get("treatment_term") or {}
        for agent in treatment_term.get("therapeutic_agent") or []:
            term_id = _get_term_id(agent, ["term", "id"])
            label = _get_term_id(agent, ["term", "label"])
            node = _emit(term_id, agent.get("preferred_term") or label, "biolink:ChemicalEntity")
            if node:
                yield node

        # Target phenotype nodes
        for phenotype in treatment.get("target_phenotypes") or []:
            term_id = _get_term_id(phenotype, ["term", "id"])
            label = _get_term_id(phenotype, ["term", "label"])
            node = _emit(term_id, phenotype.get("preferred_term") or label, "biolink:PhenotypicFeature")
            if node:
                yield node

    # Gene nodes — only emit when a curated gene_term.term.id exists (see #2099).
    for gene in record.get("genetic") or []:
        gene_id = _get_term_id(gene, ["gene_term", "term", "id"])
        if not gene_id:
            continue
        label = _get_term_id(gene, ["gene_term", "term", "label"])
        node = _emit(gene_id, gene.get("name") or label, "biolink:Gene")
        if node:
            yield node

    # Environmental exposure nodes
    for environmental in record.get("environmental") or []:
        term_id = _get_term_id(environmental, ["exposure_term", "term", "id"])
        label = _get_term_id(environmental, ["exposure_term", "term", "label"])
        node = _emit(term_id, environmental.get("name") or label, "biolink:ExposureEvent")
        if node:
            yield node

    # Inheritance nodes
    for inheritance in record.get("inheritance") or []:
        term_id = _get_term_id(inheritance, ["inheritance_term", "term", "id"])
        label = _get_term_id(inheritance, ["inheritance_term", "term", "label"])
        node = _emit(term_id, label, "biolink:GeneticInheritance")
        if node:
            yield node

    # Infectious agent nodes
    for agent in record.get("infectious_agent") or []:
        term_id = _get_term_id(agent, ["infectious_agent_term", "term", "id"])
        label = _get_term_id(agent, ["infectious_agent_term", "term", "label"])
        node = _emit(term_id, agent.get("name") or label, "biolink:OrganismTaxon")
        if node:
            yield node

    # Histopathology finding nodes
    for finding in record.get("histopathology") or []:
        term_id = _get_term_id(finding, ["finding_term", "term", "id"])
        label = _get_term_id(finding, ["finding_term", "term", "label"])
        node = _emit(term_id, finding.get("name") or label, "biolink:PhenotypicFeature")
        if node:
            yield node

    # Biochemical/biomarker nodes
    for biochemical in record.get("biochemical") or []:
        term_id = _get_term_id(biochemical, ["biomarker_term", "term", "id"])
        label = _get_term_id(biochemical, ["biomarker_term", "term", "label"])
        node = _emit(term_id, biochemical.get("name") or label, "biolink:MolecularEntity")
        if node:
            yield node

    # Differential diagnosis nodes
    for differential in record.get("differential_diagnoses") or []:
        term_id = _get_term_id(differential, ["disease_term", "term", "id"])
        label = _get_term_id(differential, ["disease_term", "term", "label"])
        node = _emit(term_id, label or differential.get("name"), "biolink:Disease")
        if node:
            yield node

    # Diagnostic procedure nodes
    for diagnosis in record.get("diagnosis") or []:
        term_id = _get_term_id(diagnosis, ["diagnosis_term", "term", "id"])
        label = _get_term_id(diagnosis, ["diagnosis_term", "term", "label"])
        node = _emit(term_id, label or diagnosis.get("name"), "biolink:Procedure")
        if node:
            yield node

    # Dataset nodes
    for dataset in record.get("datasets") or []:
        node = _emit(dataset_id(dataset), dataset.get("title"), "biolink:Dataset")
        if node:
            yield node

    # Clinical trial nodes and their target phenotypes
    for trial in record.get("clinical_trials") or []:
        trial_id = clinical_trial_id(trial)
        if not trial_id:
            continue
        node = _emit(trial_id, trial.get("name"), "biolink:ClinicalTrial")
        if node:
            yield node
        for phenotype in trial.get("target_phenotypes") or []:
            term_id = _get_term_id(phenotype, ["term", "id"])
            label = _get_term_id(phenotype, ["term", "label"])
            category = (
                "biolink:Disease"
                if term_id and term_id.startswith("MONDO:")
                else "biolink:PhenotypicFeature"
            )
            node = _emit(term_id, phenotype.get("preferred_term") or label, category)
            if node:
                yield node

    # Pathophysiology nodes: entry-local, with the id the SEPIO sidecar mints
    disease_name = record.get("name")
    if disease_name:
        for patho in record.get("pathophysiology") or []:
            name = patho.get("name")
            if not name:
                continue
            node = _emit(
                sepio_export.pathophysiology_node_id(disease_name, name),
                name,
                PATHOPHYSIOLOGY_NODE_CATEGORY,
            )
            if node:
                yield node


class EdgeWithEvidence(NamedTuple):
    """
    A KGX association together with the dismech evidence it was built from.

    The KGX edge itself keeps evidence only as flattened `publications` /
    `supporting_text` strings. The SEPIO sidecar export needs the structured
    evidence items back, so `iter_edges_with_evidence` carries them alongside
    each association rather than re-walking the record a second time.

    Attributes:
        association: The emitted KGX edge
        evidence: The dismech evidence list the edge's supporting text came from
        section: The dismech section the edge was derived from
        indirect: True when the evidence was inherited from a parent
            pathophysiology mechanism rather than asserted on the object itself
        source_node: Name of the pathophysiology node the evidence was inherited
            from, when `indirect` is True
    """

    association: Association
    evidence: list[dict[str, Any]] | None
    section: str
    indirect: bool = False
    source_node: str | None = None


# Category for a pathophysiology node. These nodes have no ontology term; Biolink's
# `pathological process` ("a biological process that leads to disease") is the
# kind of thing every one of them is, from a lesion to a systemic state.
PATHOPHYSIOLOGY_NODE_CATEGORY = "biolink:PathologicalProcess"


def _causal_node_index(record: dict[str, Any]) -> dict[str, tuple[str, str]]:
    """
    Map each name a bare causal ``target`` can name to its KGX node id and category.

    Pathophysiology nodes get their minted SEPIO id; phenotypes resolve to their
    bound term. A name carried by both resolves to the pathophysiology node,
    the same choice the SEPIO sidecar makes. A phenotype with no bound term has
    no node, so an edge to it is skipped rather than given an invented id.
    """
    disease_name = record.get("name")
    index: dict[str, tuple[str, str]] = {}
    for phenotype in record.get("phenotypes") or []:
        name = phenotype.get("name")
        term_id = _get_term_id(phenotype, ["phenotype_term", "term", "id"])
        if name and term_id:
            category = "biolink:Disease" if term_id.startswith("MONDO:") else "biolink:PhenotypicFeature"
            index[name] = (term_id, category)
    if disease_name:
        for node in record.get("pathophysiology") or []:
            name = node.get("name")
            if name:
                index[name] = (
                    sepio_export.pathophysiology_node_id(disease_name, name),
                    PATHOPHYSIOLOGY_NODE_CATEGORY,
                )
    return index


def pathophysiology_layer_edges(record: dict[str, Any]) -> Iterator[EdgeWithEvidence]:
    """
    Emit the disorder's causal graph as KGX edges (#2101).

    The per-slot edges in :func:`iter_edges_with_evidence` attach each
    pathophysiology node's cell types, processes and locations straight to the
    disease, which keeps them findable but flattens the mechanism away. This
    adds the graph itself, without changing those edges:

    - *disease* ``biolink:disease_has_basis_in`` *pathophysiology node*, one per node
    - *node* ``biolink:causes`` *target* for each ``downstream`` edge, where the
      target is another node or a phenotype term
    - *phenotype* ``biolink:causes`` *target* for each ``phenotypes[].sequelae``
      edge, with the disease as ``disease_context_qualifier`` when both ends are
      phenotypic features (an HP -> HP edge is otherwise context-free)

    Node and ``downstream`` edges reuse the SEPIO statement ids from
    :func:`sepio_export.iter_pathophysiology_assertions`, so they are stable
    across releases and join to the sidecar. A target that resolves to nothing
    (see ``just check-causal-targets``) is skipped.

    Args:
        record: A disorder dict loaded from YAML

    Yields:
        EdgeWithEvidence tuples for the mechanism-layer edges
    """
    disease_id = _get_term_id(record, ["disease_term", "term", "id"])
    disease_name = record.get("name")
    if not disease_id or not disease_name:
        return

    index = _causal_node_index(record)

    for assertion in sepio_export.iter_pathophysiology_assertions(record):
        node = assertion.node
        node_id = sepio_export.pathophysiology_node_id(disease_name, node["name"])

        if assertion.edge is None:
            evidence = node.get("evidence")
            publications, supporting_text = _format_evidence(evidence, indirect=False)
            association = Association(
                id=assertion.statement_id,
                subject=disease_id,
                predicate="biolink:disease_has_basis_in",
                object=node_id,
                subject_category="biolink:Disease",
                object_category=PATHOPHYSIOLOGY_NODE_CATEGORY,
                publications=publications if publications else None,
                supporting_text=supporting_text if supporting_text else None,
                primary_knowledge_source=KNOWLEDGE_SOURCE,
                knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
                agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
            )
            yield EdgeWithEvidence(association, evidence, "pathophysiology")
            continue

        edge = assertion.edge
        resolved = index.get(edge["target"])
        if resolved is None:
            continue
        target_id, target_category = resolved
        evidence = edge.get("evidence")
        publications, supporting_text = _format_evidence(evidence, indirect=False)
        causal_link_type = sepio_export.causal_link_curie(edge.get("causal_link_type"))
        association = Association(
            id=assertion.statement_id,
            subject=node_id,
            predicate="biolink:causes",
            object=target_id,
            subject_category=PATHOPHYSIOLOGY_NODE_CATEGORY,
            object_category=target_category,
            qualifiers=[causal_link_type] if causal_link_type else None,
            publications=publications if publications else None,
            supporting_text=supporting_text if supporting_text else None,
            primary_knowledge_source=KNOWLEDGE_SOURCE,
            knowledge_level=KnowledgeLevelEnum.knowledge_assertion,
            agent_type=AgentTypeEnum.manual_validation_of_automated_agent,
        )
        yield EdgeWithEvidence(association, evidence, "pathophysiology.downstream")

    for phenotype in record.get("phenotypes") or []:
        source_id = _get_term_id(phenotype, ["phenotype_term", "term", "id"])
        if not source_id:
            continue
        source_category = (
            "biolink:Disease" if source_id.startswith("MONDO:") else "biolink:PhenotypicFeature"
        )
        for sequela in phenotype.get("sequelae") or []:
            resolved = index.get(sequela.get("target"))
            if resolved is None:
                continue
            target_id, target_category = resolved
            evidence = sequela.get("evidence")
            publications, supporting_text = _format_evidence(evidence, indirect=False)
            fields = {
                "id": _make_edge_id(),
                "subject": source_id,
                "predicate": "biolink:causes",
                "object": target_id,
                "subject_category": source_category,
                "object_category": target_category,
                "publications": publications if publications else None,
                "supporting_text": supporting_text if supporting_text else None,
                "primary_knowledge_source": KNOWLEDGE_SOURCE,
                "knowledge_level": KnowledgeLevelEnum.knowledge_assertion,
                "agent_type": AgentTypeEnum.manual_validation_of_automated_agent,
            }
            if source_category == target_category == "biolink:PhenotypicFeature":
                association = PhenotypicFeatureToPhenotypicFeatureAssociation(
                    disease_context_qualifier=disease_id, **fields
                )
            else:
                association = Association(**fields)
            yield EdgeWithEvidence(association, evidence, "phenotypes.sequelae")


def iter_edges_with_evidence(record: dict[str, Any]) -> Iterator[EdgeWithEvidence]:
    """
    Extract all KGX edges from a disorder record, paired with their evidence.

    This is the single walk over a disorder record; `transform` drops the
    evidence context and yields associations alone.

    Args:
        record: A disorder dict loaded from YAML

    Yields:
        EdgeWithEvidence tuples for all associations in the disorder
    """
    # Get disease ID - required for all edges
    disease_id = _get_term_id(record, ["disease_term", "term", "id"])
    if not disease_id:
        return

    # Subtypes (#12316). Each bound subtype is linked to the parent, and any item
    # whose `subtype:`/`subtypes:` names one is exported against the subtype's term.
    subtypes = subtype_disease_ids(record)
    # Two subtypes may share one term; link each term to the parent once,
    # carrying the subtypes' own `evidence:` as the edge's provenance.
    for subtype_id, evidence in subtype_evidence(record).items():
        edge = subtype_to_edge(subtype_id, disease_id, evidence)
        if edge:
            yield EdgeWithEvidence(edge, evidence or None, "has_subtypes")

    # Extract phenotype edges. MONDO-typed "phenotypes" are actually comorbid
    # diseases and produce a disease-to-disease association instead. Upstream
    # risk-state phenotypes (those driving a pathophysiology node) are routed to
    # a direction-neutral associated_with rather than has_phenotype.
    patho_names = pathophysiology_node_names(record)
    genes_by_subtype = subtype_gene_ids(record)
    yield from phenotype_edges(
        record.get("phenotypes") or [], disease_id, subtypes, genes_by_subtype, patho_names
    )

    # Extract edges from pathophysiology
    for patho in record.get("pathophysiology") or []:
        # Get parent evidence for indirect attribution to children
        parent_evidence = patho.get("evidence")
        patho_name = patho.get("name")
        inherited = {"indirect": True, "source_node": patho_name}

        # Cell types (indirect evidence from parent mechanism)
        for cell_type in patho.get("cell_types") or []:
            edge = cell_type_to_edge(disease_id, cell_type, parent_evidence)
            if edge:
                yield EdgeWithEvidence(
                    edge, parent_evidence, "pathophysiology.cell_types", **inherited
                )

        # Locations (indirect evidence from parent mechanism)
        for location in patho.get("locations") or []:
            edge = location_to_edge(disease_id, location, parent_evidence)
            if edge:
                yield EdgeWithEvidence(
                    edge, parent_evidence, "pathophysiology.locations", **inherited
                )

        # Biological processes (indirect evidence from parent mechanism)
        for process in patho.get("biological_processes") or []:
            edge = biological_process_to_edge(disease_id, process, parent_evidence)
            if edge:
                yield EdgeWithEvidence(
                    edge, parent_evidence, "pathophysiology.biological_processes", **inherited
                )

        # Molecular functions (indirect evidence from parent mechanism)
        for mf in patho.get("molecular_functions") or []:
            edge = molecular_function_to_edge(disease_id, mf, parent_evidence)
            if edge:
                yield EdgeWithEvidence(
                    edge, parent_evidence, "pathophysiology.molecular_functions", **inherited
                )

        # Cellular components (indirect evidence from parent mechanism)
        for component in patho.get("cellular_components") or []:
            edge = cellular_component_to_edge(disease_id, component, parent_evidence)
            if edge:
                yield EdgeWithEvidence(
                    edge, parent_evidence, "pathophysiology.cellular_components", **inherited
                )

        # Chemical entities (indirect evidence from parent mechanism)
        for chemical in patho.get("chemical_entities") or []:
            edge = chemical_entity_to_edge(disease_id, chemical, parent_evidence)
            if edge:
                yield EdgeWithEvidence(
                    edge, parent_evidence, "pathophysiology.chemical_entities", **inherited
                )

        # Pathways (indirect evidence from parent mechanism)
        for pathway in patho.get("pathways") or []:
            edge = pathway_to_edge(disease_id, pathway, parent_evidence)
            if edge:
                yield EdgeWithEvidence(
                    edge, parent_evidence, "pathophysiology.pathways", **inherited
                )

        # Protein complexes (indirect evidence from parent mechanism)
        for complex_ in patho.get("protein_complexes") or []:
            edge = protein_complex_to_edge(disease_id, complex_, parent_evidence)
            if edge:
                yield EdgeWithEvidence(
                    edge, parent_evidence, "pathophysiology.protein_complexes", **inherited
                )

    # Extract treatment edges (action, therapeutic agents, and target phenotypes)
    for treatment in record.get("treatments") or []:
        treatment_evidence = treatment.get("evidence")

        edge = treatment_to_edge(disease_id, treatment)
        if edge:
            yield EdgeWithEvidence(edge, treatment_evidence, "treatments")

        # Therapeutic agents (specific drugs nested under treatment_term)
        treatment_term = treatment.get("treatment_term") or {}
        for agent in treatment_term.get("therapeutic_agent") or []:
            edge = therapeutic_agent_to_edge(disease_id, agent, treatment_evidence)
            if edge:
                yield EdgeWithEvidence(
                    edge, treatment_evidence, "treatments.therapeutic_agent"
                )

        # Target phenotypes (treatment → phenotype with disease context)
        treatment_id = _get_term_id(treatment, ["treatment_term", "term", "id"])
        if treatment_id:
            for phenotype in treatment.get("target_phenotypes") or []:
                edge = treatment_target_phenotype_to_edge(
                    disease_id, treatment_id, phenotype, treatment_evidence
                )
                if edge:
                    yield EdgeWithEvidence(
                        edge, treatment_evidence, "treatments.target_phenotypes"
                    )

    # Extract gene association edges
    for gene in record.get("genetic") or []:
        for target_id, scoped in _edge_subjects(gene, disease_id, subtypes):
            edge = gene_to_edge(target_id, scoped)
            if edge:
                yield EdgeWithEvidence(edge, gene.get("evidence"), "genetic")

    # Extract environmental exposure edges
    for environmental in record.get("environmental") or []:
        edge = exposure_to_edge(disease_id, environmental)
        if edge:
            yield EdgeWithEvidence(edge, environmental.get("evidence"), "environmental")

    # Extract inheritance edges
    for inheritance in record.get("inheritance") or []:
        edge = inheritance_to_edge(disease_id, inheritance)
        if edge:
            yield EdgeWithEvidence(edge, inheritance.get("evidence"), "inheritance")

    # Extract infectious agent edges
    for agent in record.get("infectious_agent") or []:
        edge = infectious_agent_to_edge(disease_id, agent)
        if edge:
            yield EdgeWithEvidence(edge, agent.get("evidence"), "infectious_agent")

    # Extract histopathology edges
    for finding in record.get("histopathology") or []:
        for target_id, scoped in _edge_subjects(finding, disease_id, subtypes):
            edge = histopathology_to_edge(target_id, scoped)
            if edge:
                yield EdgeWithEvidence(edge, finding.get("evidence"), "histopathology")

    # Extract biochemical/biomarker edges
    for biochemical in record.get("biochemical") or []:
        for target_id, scoped in _edge_subjects(biochemical, disease_id, subtypes):
            edge = biomarker_to_edge(target_id, scoped)
            if edge:
                yield EdgeWithEvidence(edge, biochemical.get("evidence"), "biochemical")

    # Extract differential diagnosis edges (#2100)
    for differential in record.get("differential_diagnoses") or []:
        edge = differential_diagnosis_to_edge(disease_id, differential)
        if edge:
            yield EdgeWithEvidence(edge, differential.get("evidence"), "differential_diagnoses")

    # Extract diagnostic procedure edges (#2100)
    for diagnosis in record.get("diagnosis") or []:
        edge = diagnosis_to_edge(disease_id, diagnosis)
        if edge:
            yield EdgeWithEvidence(edge, diagnosis.get("evidence"), "diagnosis")

    # Extract dataset edges (#2103)
    for dataset in record.get("datasets") or []:
        edge = dataset_to_edge(disease_id, dataset)
        if edge:
            yield EdgeWithEvidence(edge, dataset.get("evidence"), "datasets")

    # Extract clinical trial edges and their target phenotypes (#2103)
    for trial in record.get("clinical_trials") or []:
        trial_id = clinical_trial_id(trial)
        if not trial_id:
            continue
        trial_evidence = trial.get("evidence")
        yield EdgeWithEvidence(
            clinical_trial_to_edge(disease_id, trial_id, trial), trial_evidence, "clinical_trials"
        )
        for phenotype in trial.get("target_phenotypes") or []:
            edge = clinical_trial_target_phenotype_to_edge(trial_id, phenotype, trial_evidence)
            if edge:
                yield EdgeWithEvidence(
                    edge, trial_evidence, "clinical_trials.target_phenotypes"
                )

    # The causal graph: pathophysiology nodes, downstream and sequelae edges (#2101)
    yield from pathophysiology_layer_edges(record)


def transform(record: dict[str, Any]) -> Iterator[Association]:
    """
    Extract all KGX edges from a disorder record.

    This is the pure function for extracting edges. It can be called directly
    for testing without the Koza runner.

    Args:
        record: A disorder dict loaded from YAML

    Yields:
        Association objects for all associations in the disorder
    """
    for edge in iter_edges_with_evidence(record):
        yield edge.association


def _sepio_sidecar_path(koza_ctx: KozaTransform) -> Path | None:
    """
    Locate the SEPIO sidecar file next to the KGX node/edge files.

    Koza's writers expose their destination under different attribute names
    (`output_dir`/`source_name` on the JSONL writer, `dirname`/`basename` on the
    TSV writer), and the passthrough writer has no destination at all.

    Args:
        koza_ctx: The Koza transform context

    Returns:
        Path to `<output_dir>/<source_name>_sepio.jsonl`, or None when the
        configured writer does not write to disk
    """
    writer = koza_ctx.writer
    output_dir = getattr(writer, "output_dir", None) or getattr(writer, "dirname", None)
    source_name = getattr(writer, "source_name", None) or getattr(writer, "basename", None)
    if not output_dir or not source_name:
        return None
    return Path(output_dir) / f"{source_name}{SEPIO_SIDECAR_SUFFIX}"


@koza.on_data_begin()
def open_sepio_sidecar(koza_ctx: KozaTransform) -> None:
    """Open the SEPIO sidecar file that accompanies the KGX node/edge files."""
    path = _sepio_sidecar_path(koza_ctx)
    if path is None:
        koza_ctx.log("Writer has no output directory; skipping SEPIO sidecar", level="WARNING")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    # Koza builds a fresh transform context per input tag, so this hook can fire
    # more than once in a run; only the first open of a run truncates. The guard
    # is keyed on the writer instance rather than on the path alone, because a
    # path-keyed guard never resets and would make a second in-process run append
    # to the first run's sidecar while the node/edge files are rewritten.
    writer = koza_ctx.writer
    mode = "a" if _SEPIO_SIDECAR_WRITERS.get(path) is writer else "w"
    _SEPIO_SIDECAR_WRITERS[path] = writer
    koza_ctx.state[_SEPIO_STATE_KEY] = path.open(mode, encoding="utf-8")


@koza.on_data_end()
def close_sepio_sidecar(koza_ctx: KozaTransform) -> None:
    """Close the SEPIO sidecar file."""
    handle = koza_ctx.state.pop(_SEPIO_STATE_KEY, None)
    if handle is not None:
        handle.close()


@koza.transform_record()
def koza_transform(koza_ctx: KozaTransform, record: dict[str, Any]) -> None:
    """
    Koza-decorated transform that wraps the pure transform function.

    This function is called by the Koza runner for each record.
    It writes node records for all unique entities, then edge records
    for all associations, then the SEPIO statements for the same assertions
    to the sidecar file (koza's writers only know about nodes and edges, so
    the SEPIO stream is written directly).

    Args:
        koza_ctx: The Koza transform context for writing output
        record: A disorder dict loaded from YAML
    """
    for node in extract_nodes(record):
        koza_ctx.write(node)

    sepio_handle = koza_ctx.state.get(_SEPIO_STATE_KEY)
    disease_name = record.get("name")

    # Materialized rather than streamed because the walk is consumed twice: once
    # to write the KGX associations, once by the shared statement builder that
    # `sepio_export.statements_from_record` also uses. One record's edges, so the
    # list is small.
    edges = list(iter_edges_with_evidence(record))
    for edge in edges:
        koza_ctx.write(edge.association)

    if sepio_handle is None:
        return

    try:
        for statement in sepio_export.statements_for_edges(edges, disease_name):
            sepio_handle.write(sepio_export.dump_statement(statement) + "\n")
        # Pathophysiology node and causal-edge statements carry hypothesis
        # groups a KGX edge cannot, so they are built from the record; their ids
        # match the mechanism-layer KGX edges written above.
        for statement in sepio_export.pathophysiology_statements(record):
            sepio_handle.write(sepio_export.dump_statement(statement) + "\n")
    finally:
        # Koza calls on_data_end after the record loop with no exception
        # protection, so flush per record: a mid-run failure then leaves a
        # sidecar that is complete through the last processed record, matching
        # the partial node/edge files rather than silently losing buffered lines.
        sepio_handle.flush()
