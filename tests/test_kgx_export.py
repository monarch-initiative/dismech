"""Tests for KGX edge and node exporter."""

from pathlib import Path
from typing import Any, ClassVar

import pytest

pytest.importorskip("biolink_model", reason="biolink-model not installed (install with: uv sync --group export)")

from biolink_model.datamodel.pydanticmodel_v2 import (
    AnatomicalEntity,
    Association,
    BiologicalProcess,
    Cell,
    CellularComponent,
    ChemicalEntity,
    ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation,
    CorrelatedGeneToDiseaseAssociation,
    Disease,
    DiseaseOrPhenotypicFeatureToGeneticInheritanceAssociation,
    DiseaseOrPhenotypicFeatureToLocationAssociation,
    DiseaseToPhenotypicFeatureAssociation,
    ExposureEvent,
    ExposureEventToOutcomeAssociation,
    Gene,
    GeneticInheritance,
    GeneToDiseaseAssociation,
    MacromolecularComplex,
    MolecularActivity,
    MolecularEntity,
    OrganismTaxon,
    Pathway,
    PhenotypicFeature,
    Treatment,
)

from dismech.export.kgx_export import (
    KNOWLEDGE_SOURCE,
    biological_process_to_edge,
    biomarker_to_edge,
    cell_type_to_edge,
    cellular_component_to_edge,
    chemical_entity_to_edge,
    disease_comorbidity_to_edge,
    exposure_to_edge,
    extract_nodes,
    gene_to_edge,
    histopathology_to_edge,
    infectious_agent_to_edge,
    inheritance_to_edge,
    iter_edges_with_evidence,
    location_to_edge,
    molecular_function_to_edge,
    pathway_to_edge,
    phenotype_to_edge,
    protein_complex_to_edge,
    subtype_disease_ids,
    therapeutic_agent_to_edge,
    transform,
    treatment_target_phenotype_to_edge,
    treatment_to_edge,
)


class TestPhenotypeToEdge:
    """Tests for phenotype_to_edge function."""

    def test_valid_phenotype(self):
        """Test with a complete phenotype entry."""
        phenotype = {
            "name": "Wheezing",
            "phenotype_term": {
                "preferred_term": "Wheezing",
                "term": {"id": "HP:0030828", "label": "Wheezing"},
            },
        }
        edge = phenotype_to_edge("MONDO:0004979", phenotype)
        assert isinstance(edge, DiseaseToPhenotypicFeatureAssociation)
        assert edge.subject == "MONDO:0004979"
        assert edge.predicate == "biolink:has_phenotype"
        assert edge.object == "HP:0030828"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:PhenotypicFeature"
        assert edge.primary_knowledge_source == KNOWLEDGE_SOURCE

    def test_missing_phenotype_term(self):
        """Test with missing phenotype_term."""
        phenotype = {"name": "Wheezing"}
        assert phenotype_to_edge("MONDO:0004979", phenotype) is None

    def test_missing_term_id(self):
        """Test with phenotype_term but no term.id."""
        phenotype = {
            "phenotype_term": {"preferred_term": "Wheezing", "term": {"label": "Wheezing"}}
        }
        assert phenotype_to_edge("MONDO:0004979", phenotype) is None

    def test_none_phenotype(self):
        """Test with None phenotype."""
        assert phenotype_to_edge("MONDO:0004979", None) is None

    def test_mondo_typed_phenotype_skipped(self):
        """MONDO-typed phenotype objects must NOT emit DiseaseToPhenotypicFeatureAssociation.

        These are comorbid diseases (e.g., campylobacteriosis -> Guillain-Barre)
        and are routed to disease_comorbidity_to_edge instead.
        """
        phenotype = {
            "name": "Guillain-Barre syndrome",
            "phenotype_term": {
                "preferred_term": "Guillain-Barre syndrome",
                "term": {"id": "MONDO:0016218", "label": "Guillain-Barre syndrome"},
            },
        }
        assert phenotype_to_edge("MONDO:0005611", phenotype) is None

    def test_upstream_risk_phenotype_emits_associated_with(self):
        """A phenotype driving a pathophysiology node is an upstream risk state.

        It must export as a direction-neutral biolink:associated_with rather than
        has_phenotype, so the KG does not assert the risk factor is a feature
        *of* the disease (e.g. selenium deficiency in Hashimoto's).
        """
        phenotype = {
            "name": "Selenium Deficiency",
            "phenotype_term": {
                "preferred_term": "Selenium deficiency",
                "term": {
                    "id": "HP:0033192",
                    "label": "Decreased circulating selenium concentration",
                },
            },
            "sequelae": [{"target": "Thyroidal Oxidative Stress"}],
        }
        patho_names = {"Thyroidal Oxidative Stress"}
        edge = phenotype_to_edge("MONDO:0007699", phenotype, patho_names)
        assert isinstance(edge, Association)
        assert not isinstance(edge, DiseaseToPhenotypicFeatureAssociation)
        assert edge.predicate == "biolink:associated_with"
        assert edge.subject == "MONDO:0007699"
        assert edge.object == "HP:0033192"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:PhenotypicFeature"

    def test_manifestation_phenotype_still_has_phenotype(self):
        """A normal manifestation (sequelae into other phenotypes, or none) keeps
        has_phenotype even when pathophysiology_names is supplied."""
        phenotype = {
            "name": "Hypothyroidism",
            "phenotype_term": {
                "preferred_term": "Hypothyroidism",
                "term": {"id": "HP:0000821", "label": "Hypothyroidism"},
            },
            "sequelae": [{"target": "Fatigue"}],  # a phenotype, not a mechanism node
        }
        patho_names = {"Thyroidal Oxidative Stress"}
        edge = phenotype_to_edge("MONDO:0007699", phenotype, patho_names)
        assert isinstance(edge, DiseaseToPhenotypicFeatureAssociation)
        assert edge.predicate == "biolink:has_phenotype"


class TestDiseaseComorbidityToEdge:
    """Tests for disease_comorbidity_to_edge function."""

    def test_valid_mondo_typed_comorbidity(self):
        """A MONDO-typed phenotype entry produces a disease-to-disease Association."""
        phenotype = {
            "name": "Guillain-Barre syndrome",
            "phenotype_term": {
                "preferred_term": "Guillain-Barre syndrome",
                "term": {"id": "MONDO:0016218", "label": "Guillain-Barre syndrome"},
            },
            "evidence": [
                {
                    "reference": "PMID:12345",
                    "supports": "SUPPORT",
                    "snippet": "Post-infectious complication",
                    "explanation": "Sequela",
                }
            ],
        }
        edge = disease_comorbidity_to_edge("MONDO:0005611", phenotype)
        assert isinstance(edge, Association)
        assert not isinstance(edge, DiseaseToPhenotypicFeatureAssociation)
        assert edge.subject == "MONDO:0005611"
        assert edge.predicate == "biolink:associated_with"
        assert edge.object == "MONDO:0016218"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:Disease"
        assert edge.primary_knowledge_source == KNOWLEDGE_SOURCE
        assert edge.publications == ["PMID:12345"]

    def test_hp_typed_skipped(self):
        """HP-typed phenotypes are not comorbidities; function returns None."""
        phenotype = {
            "phenotype_term": {"term": {"id": "HP:0030828", "label": "Wheezing"}},
        }
        assert disease_comorbidity_to_edge("MONDO:0004979", phenotype) is None

    def test_missing_term_id(self):
        """Untyped phenotype returns None."""
        assert disease_comorbidity_to_edge("MONDO:0004979", {"name": "foo"}) is None


class TestCellTypeToEdge:
    """Tests for cell_type_to_edge function."""

    def test_valid_cell_type(self):
        """Test with a complete cell type entry."""
        cell_type = {
            "preferred_term": "Mast Cell",
            "term": {"id": "CL:0000097", "label": "mast cell"},
        }
        edge = cell_type_to_edge("MONDO:0004979", cell_type)
        assert isinstance(edge, Association)
        assert edge.subject == "MONDO:0004979"
        assert edge.predicate == "biolink:has_participant"
        assert edge.object == "CL:0000097"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:Cell"
        assert edge.primary_knowledge_source == KNOWLEDGE_SOURCE

    def test_missing_term(self):
        """Test with missing term."""
        cell_type = {"preferred_term": "Mast Cell"}
        assert cell_type_to_edge("MONDO:0004979", cell_type) is None

    def test_missing_term_id(self):
        """Test with term but no id."""
        cell_type = {"term": {"label": "mast cell"}}
        assert cell_type_to_edge("MONDO:0004979", cell_type) is None


class TestLocationToEdge:
    """Tests for location_to_edge function."""

    def test_valid_location(self):
        """Test with a complete location entry."""
        location = {
            "preferred_term": "aorta",
            "term": {"id": "UBERON:0000947", "label": "aorta"},
        }
        edge = location_to_edge("MONDO:0007947", location)
        assert isinstance(edge, DiseaseOrPhenotypicFeatureToLocationAssociation)
        assert edge.subject == "MONDO:0007947"
        assert edge.predicate == "biolink:disease_has_location"
        assert edge.object == "UBERON:0000947"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:AnatomicalEntity"
        assert edge.primary_knowledge_source == KNOWLEDGE_SOURCE

    def test_missing_term_id(self):
        """Test with missing term.id."""
        location = {"preferred_term": "aorta", "term": {"label": "aorta"}}
        assert location_to_edge("MONDO:0007947", location) is None


class TestBiologicalProcessToEdge:
    """Tests for biological_process_to_edge function."""

    def test_valid_process(self):
        """Test with a complete biological process entry."""
        process = {
            "preferred_term": "inflammatory response",
            "term": {"id": "GO:0006954", "label": "inflammatory response"},
        }
        edge = biological_process_to_edge("MONDO:0004979", process)
        assert isinstance(edge, Association)
        assert edge.subject == "MONDO:0004979"
        assert edge.predicate == "biolink:affects"
        assert edge.object == "GO:0006954"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:BiologicalProcess"
        assert edge.primary_knowledge_source == KNOWLEDGE_SOURCE

    def test_missing_term_id(self):
        """Test with missing term.id."""
        process = {"preferred_term": "inflammatory response"}
        assert biological_process_to_edge("MONDO:0004979", process) is None


class TestTreatmentToEdge:
    """Tests for treatment_to_edge function."""

    def test_valid_treatment(self):
        """Test with a complete treatment entry."""
        treatment = {
            "name": "Inhaled Corticosteroid",
            "treatment_term": {
                "preferred_term": "respiratory tract agent therapy",
                "term": {"id": "NCIT:C15986", "label": "Pharmacotherapy"},
            },
        }
        edge = treatment_to_edge("MONDO:0004979", treatment)
        assert isinstance(edge, ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation)
        # Treatment is subject, disease is object
        assert edge.subject == "NCIT:C15986"
        assert edge.predicate == "biolink:treats_or_applied_or_studied_to_treat"
        assert edge.object == "MONDO:0004979"
        assert edge.subject_category == "biolink:Treatment"
        assert edge.object_category == "biolink:Disease"
        assert edge.primary_knowledge_source == KNOWLEDGE_SOURCE

    def test_missing_treatment_term(self):
        """Test with missing treatment_term."""
        treatment = {"name": "Inhaled Corticosteroid"}
        assert treatment_to_edge("MONDO:0004979", treatment) is None

    def test_missing_term_id(self):
        """Test with treatment_term but no term.id."""
        treatment = {
            "treatment_term": {"preferred_term": "respiratory tract agent therapy"}
        }
        assert treatment_to_edge("MONDO:0004979", treatment) is None


class TestGeneToEdge:
    """Tests for gene_to_edge function."""

    def test_valid_gene(self):
        """Test with a complete gene entry (gene_term.term.id is required)."""
        gene = {
            "name": "IL4",
            "gene_term": {"term": {"id": "hgnc:6014", "label": "IL4"}},
            "association": "Associated",
        }
        edge = gene_to_edge("MONDO:0004979", gene)
        assert isinstance(edge, GeneToDiseaseAssociation)
        assert edge.subject == "hgnc:6014"
        assert edge.predicate == "biolink:contributes_to"
        assert edge.object == "MONDO:0004979"
        assert edge.subject_category == "biolink:Gene"
        assert edge.object_category == "biolink:Disease"
        assert edge.primary_knowledge_source == KNOWLEDGE_SOURCE

    def test_missing_gene_term(self):
        """Without gene_term.term.id we now skip (see #2099 — no more
        HGNC.SYMBOL:{name} fallback that produced malformed CURIEs)."""
        gene = {"name": "IL4", "association": "Associated"}
        assert gene_to_edge("MONDO:0004979", gene) is None

    def test_none_gene(self):
        """Test with None gene."""
        assert gene_to_edge("MONDO:0004979", None) is None

    def test_refuted_and_disputed_rows_emit_no_edge(self):
        """A DISPUTED or REFUTED row records a claim the KB does not assert,
        so no `contributes_to` edge may carry it into the graph (#16952)."""
        for relationship in ("REFUTED", "DISPUTED"):
            gene = {
                "name": "GIGYF2",
                "gene_term": {"term": {"id": "hgnc:11960", "label": "GIGYF2"}},
                "relationship_type": relationship,
                "evidence": [{"reference": "PMID:18923002", "supports": "SUPPORT"}],
            }
            assert gene_to_edge("MONDO:0005180", gene) is None, relationship

    @pytest.mark.parametrize(
        ("relationship", "predicate", "association_class"),
        [
            (None, "biolink:contributes_to", GeneToDiseaseAssociation),
            ("CAUSATIVE", "biolink:contributes_to", GeneToDiseaseAssociation),
            ("SOMATIC_DRIVER", "biolink:contributes_to", GeneToDiseaseAssociation),
            ("COOPERATING", "biolink:contributes_to", GeneToDiseaseAssociation),
            ("PROTECTIVE", "biolink:associated_with_decreased_likelihood_of", Association),
            ("RISK_FACTOR", "biolink:associated_with_increased_likelihood_of", Association),
            ("SUSCEPTIBILITY", "biolink:associated_with_increased_likelihood_of", Association),
            ("MODIFIER", "biolink:affects", GeneToDiseaseAssociation),
            ("BIOMARKER", "biolink:biomarker_for", CorrelatedGeneToDiseaseAssociation),
            ("UNKNOWN", "biolink:associated_with", GeneToDiseaseAssociation),
        ],
    )
    def test_relationship_type_sets_the_predicate(self, relationship, predicate, association_class):
        """Each asserted grade exports with its own predicate, so a protective
        or susceptibility gene is not read as a contribution claim (#12320)."""
        gene = {
            "name": "LRRK2",
            "gene_term": {"term": {"id": "hgnc:18618", "label": "LRRK2"}},
        }
        if relationship:
            gene["relationship_type"] = relationship
        edge = gene_to_edge("MONDO:0005180", gene)
        assert type(edge) is association_class
        assert edge.predicate == predicate
        assert edge.subject == "hgnc:18618"
        assert edge.object == "MONDO:0005180"
        assert edge.subject_category == "biolink:Gene"
        assert edge.object_category == "biolink:Disease"

    def test_every_relationship_type_in_the_schema_is_handled(self):
        """A value added to the enum must be placed deliberately: either
        unasserted, mapped, or knowingly left on the contributes_to default."""
        import yaml

        from dismech.export.kgx_export import (
            _RELATIONSHIP_TYPE_EDGES,
            _UNASSERTED_RELATIONSHIP_TYPES,
        )

        schema = Path(__file__).parent.parent / "src" / "dismech" / "schema" / "dismech.yaml"
        values = set(
            yaml.safe_load(schema.read_text())["enums"]["GeneDiseaseRelationshipEnum"][
                "permissible_values"
            ]
        )
        default = {"CAUSATIVE", "SOMATIC_DRIVER", "COOPERATING"}
        handled = set(_RELATIONSHIP_TYPE_EDGES) | _UNASSERTED_RELATIONSHIP_TYPES | default
        assert values == handled


class TestModifierCurieMap:
    """The qualifier vocabulary is derived from the schema, not invented here."""

    def test_modifier_curies_match_schema_meanings(self):
        """Every PATO CURIE in the map is the schema's own `meaning` (#9131).

        The map is hardcoded for runtime simplicity, so this is what stops it
        drifting from `ModifierEnum`. The generated datamodel cannot be used as
        the source — it carries no `meaning:` and is missing two permissible
        values — so the schema YAML is read directly.
        """
        import yaml

        from dismech.export.kgx_export import MODIFIER_TO_CURIE

        schema = yaml.safe_load(
            (Path(__file__).parent.parent / "src/dismech/schema/dismech.yaml").read_text()
        )
        values = schema["enums"]["ModifierEnum"]["permissible_values"]

        # every value is exported, none silently dropped
        assert set(MODIFIER_TO_CURIE) == set(values)

        for name, pv in values.items():
            meaning = (pv or {}).get("meaning")
            if meaning:
                assert MODIFIER_TO_CURIE[name] == meaning, (
                    f"{name} is bound to {meaning} in the schema"
                )
            else:
                # no ontology term -> the dismech namespace, qualified by the
                # enum so it cannot collide with a same-named value elsewhere
                assert MODIFIER_TO_CURIE[name] == f"dismech:ModifierEnum#{name}"

    def test_no_qualifier_is_a_bare_string(self):
        """Biolink types `qualifiers` as `range: ontology class` (#9131).

        A `direction:increased`-style entry claims a namespace that does not
        exist, which is what this whole vocabulary change is about.
        """
        from dismech.export.kgx_export import MODIFIER_TO_CURIE

        for value in MODIFIER_TO_CURIE.values():
            prefix, _, local = value.partition(":")
            assert local, f"{value} is not a CURIE"
            assert prefix in {"PATO", "dismech"}, f"{prefix} is not a declared prefix"

    def test_unbound_values_are_namespaced_by_their_enum(self):
        """A flat `dismech:GAIN_OF_FUNCTION` would name two different concepts.

        GAIN_OF_FUNCTION and LOSS_OF_FUNCTION are `FunctionalImpactEnum` values
        too, where they describe a variant's consequence rather than a pathway's
        activity state — CLAUDE.md keeps those apart, and they can co-occur on a
        single node. 18 permissible-value names in the schema are shared this way.
        """
        from dismech.export.kgx_export import MODIFIER_TO_CURIE

        for value in MODIFIER_TO_CURIE.values():
            if value.startswith("dismech:"):
                assert "#" in value, f"{value} is not qualified by its enum"
                assert value.startswith("dismech:ModifierEnum#")


class TestExposureToEdge:
    """Tests for exposure_to_edge function."""

    def test_valid_exposure(self):
        """Test with a complete exposure entry."""
        environmental = {
            "name": "Tobacco Smoke",
            "exposure_term": {
                "preferred_term": "exposure to tobacco smoking",
                "term": {"id": "ECTO:6000029", "label": "exposure to tobacco smoking"},
            },
        }
        edge = exposure_to_edge("MONDO:0004979", environmental)
        assert isinstance(edge, ExposureEventToOutcomeAssociation)
        # Exposure is subject, disease is object
        assert edge.subject == "ECTO:6000029"
        assert edge.predicate == "biolink:contributes_to"
        assert edge.object == "MONDO:0004979"
        assert edge.subject_category == "biolink:ExposureEvent"
        assert edge.object_category == "biolink:Disease"
        assert edge.primary_knowledge_source == KNOWLEDGE_SOURCE

    def test_missing_exposure_term(self):
        """Test with missing exposure_term."""
        environmental = {"name": "Tobacco Smoke"}
        assert exposure_to_edge("MONDO:0004979", environmental) is None

    def test_missing_term_id(self):
        """Test with exposure_term but no term.id."""
        environmental = {
            "exposure_term": {"preferred_term": "exposure to tobacco smoking"}
        }
        assert exposure_to_edge("MONDO:0004979", environmental) is None

    def test_protective_effect_flips_predicate(self):
        """Protective `effect` text should yield decreased-likelihood predicate (#2098).
        Reproduces the Marfan Syndrome physical-activity-restriction case."""
        environmental = {
            "name": "Physical Activity Restrictions",
            "effect": "Reduces risk of aortic dissection.",
            "exposure_term": {"term": {"id": "XCO:0000059", "label": "physical activity"}},
        }
        edge = exposure_to_edge("MONDO:0007947", environmental)
        assert edge is not None
        assert edge.predicate == "biolink:associated_with_decreased_likelihood_of"

    def test_protective_effect_decreased_odds(self):
        """`decreased odds for developing X` is protective polarity."""
        environmental = {
            "effect": "Associated with decreased odds for developing rheumatoid vasculitis.",
            "exposure_term": {"term": {"id": "ECTO:0000001"}},
        }
        edge = exposure_to_edge("MONDO:0004979", environmental)
        assert edge.predicate == "biolink:associated_with_decreased_likelihood_of"

    def test_causal_effect_keeps_default(self):
        """Causal `effect` text keeps biolink:contributes_to."""
        for effect in [
            "TRIGGERS",
            "Increases sensitization risk",
            "Contributes to cardiovascular risk through reduced HDL and impaired endothelial function",
            "Lower threshold for repair and heightened rupture-risk concern",
            None,
        ]:
            environmental = {
                "effect": effect,
                "exposure_term": {"term": {"id": "ECTO:0000001"}},
            }
            edge = exposure_to_edge("MONDO:0004979", environmental)
            assert edge.predicate == "biolink:contributes_to", f"got non-default for {effect!r}"

    def test_structured_protective_effect_flips_predicate(self):
        """A unanimous PROTECTS_AGAINST mechanism link is protective (#8033)."""
        environmental = {
            "name": "Early-life farm microbial exposure",
            "exposure_term": {"term": {"id": "ECTO:0000001"}},
            "influences_mechanisms": [
                {"target": "Allergic Sensitization", "environmental_effect": "PROTECTS_AGAINST"}
            ],
        }
        edge = exposure_to_edge("MONDO:0004979", environmental)
        assert edge.predicate == "biolink:associated_with_decreased_likelihood_of"

    def test_structured_causal_effect_keeps_default(self):
        """A TRIGGERS mechanism link keeps biolink:contributes_to (#8033)."""
        environmental = {
            "exposure_term": {"term": {"id": "ECTO:0000001"}},
            "influences_mechanisms": [
                {"target": "Systemic exposure", "environmental_effect": "TRIGGERS"}
            ],
        }
        edge = exposure_to_edge("MONDO:0004979", environmental)
        assert edge.predicate == "biolink:contributes_to"

    def test_mixed_structured_effects_fall_back_to_text(self):
        """Mixed link polarity must not pick a winner; free text decides (#8033)."""
        environmental = {
            "effect": "Reduces risk of severe disease.",
            "exposure_term": {"term": {"id": "ECTO:0000001"}},
            "influences_mechanisms": [
                {"target": "Mechanism A", "environmental_effect": "PROTECTS_AGAINST"},
                {"target": "Mechanism B", "environmental_effect": "TRIGGERS"},
            ],
        }
        edge = exposure_to_edge("MONDO:0004979", environmental)
        assert edge.predicate == "biolink:associated_with_decreased_likelihood_of"

        environmental["effect"] = "Increases risk of mechanism B."
        edge = exposure_to_edge("MONDO:0004979", environmental)
        assert edge.predicate == "biolink:contributes_to"

    def test_disease_effect_outranks_mechanism_links(self):
        """A declared disease_effect wins over the mechanism-link reading (#11112).

        This is the case the unanimity rule could not decide: the exposure
        protects against the disease while driving one of its mechanisms.
        """
        environmental = {
            "exposure_term": {"term": {"id": "ECTO:0000001"}},
            "disease_effect": "PROTECTS_AGAINST",
            "influences_mechanisms": [
                {"target": "Mechanism A", "environmental_effect": "TRIGGERS"},
                {"target": "Mechanism B", "environmental_effect": "PROTECTS_AGAINST"},
            ],
        }
        edge = exposure_to_edge("MONDO:0004979", environmental)
        assert edge.predicate == "biolink:associated_with_decreased_likelihood_of"

    def test_disease_effect_outranks_protective_free_text(self):
        """Declared direction beats prose that says the opposite (#11112)."""
        environmental = {
            "effect": "Reduces risk of flares.",
            "exposure_term": {"term": {"id": "ECTO:0000001"}},
            "disease_effect": "PREDISPOSES",
        }
        edge = exposure_to_edge("MONDO:0004979", environmental)
        assert edge.predicate == "biolink:predisposes_to_condition"

    def test_disease_effect_alone_needs_no_mechanism_link(self):
        """The shape this slot exists for: a risk claim that names no node (#11112)."""
        environmental = {
            "name": "Alcohol exposure",
            "exposure_term": {"term": {"id": "ECTO:0001082"}},
            "disease_effect": "PREDISPOSES",
            "causal_role": "RISK_FACTOR",
        }
        edge = exposure_to_edge("MONDO:0007254", environmental)
        assert edge.predicate == "biolink:predisposes_to_condition"

    @pytest.mark.parametrize(
        ("disease_effect", "predicate"),
        [
            ("TRIGGERS", "biolink:causes"),
            ("EXACERBATES", "biolink:exacerbates_condition"),
            ("PREDISPOSES", "biolink:predisposes_to_condition"),
            ("PROTECTS_AGAINST", "biolink:associated_with_decreased_likelihood_of"),
            ("MODULATES", "biolink:associated_with"),
        ],
    )
    def test_each_disease_effect_has_its_own_predicate(self, disease_effect, predicate):
        """Declared direction is exported at full resolution, not collapsed (#11112)."""
        environmental = {
            "exposure_term": {"term": {"id": "ECTO:0000001"}},
            "disease_effect": disease_effect,
        }
        assert exposure_to_edge("MONDO:0004979", environmental).predicate == predicate

    @pytest.mark.parametrize("disease_effect", ["TRIGGERS", "EXACERBATES", "PREDISPOSES", "MODULATES"])
    def test_associated_only_causal_role_emits_no_causal_predicate(self, disease_effect):
        """ASSOCIATED_ONLY disclaims causation, so the edge must not assert it (#11112)."""
        environmental = {
            "exposure_term": {"term": {"id": "ECTO:0000001"}},
            "disease_effect": disease_effect,
            "causal_role": "ASSOCIATED_ONLY",
        }
        assert exposure_to_edge("MONDO:0004979", environmental).predicate == "biolink:associated_with"

    def test_associated_only_keeps_protective_direction(self):
        """A protective association is already non-causal and keeps its direction."""
        environmental = {
            "exposure_term": {"term": {"id": "ECTO:0000001"}},
            "disease_effect": "PROTECTS_AGAINST",
            "causal_role": "ASSOCIATED_ONLY",
        }
        edge = exposure_to_edge("MONDO:0004979", environmental)
        assert edge.predicate == "biolink:associated_with_decreased_likelihood_of"

    def test_absent_disease_effect_preserves_legacy_behaviour(self):
        """Entries without the new slot must read exactly as before (#11112)."""
        environmental = {
            "effect": "Reduces risk of severe disease.",
            "exposure_term": {"term": {"id": "ECTO:0000001"}},
        }
        edge = exposure_to_edge("MONDO:0004979", environmental)
        assert edge.predicate == "biolink:associated_with_decreased_likelihood_of"

    def test_decreased_modifier_emits_pato_curie(self):
        """A deficiency exposure must not export as plain exposure (#8468).

        Reproduces the Anencephaly maternal-folate-deficiency entry: the ECTO
        subject is "exposure to folic acid", but the curated claim is that
        *low* folate triggers the defect. Without the qualifier the triple
        asserts the opposite of the YAML.
        """
        environmental = {
            "name": "Maternal Folate Deficiency",
            "exposure_term": {
                "preferred_term": "low maternal folic acid exposure",
                "modifier": "DECREASED",
                "term": {"id": "ECTO:9000123", "label": "exposure to folic acid"},
            },
            "influences_mechanisms": [
                {
                    "target": "Disrupted Folate One-Carbon Metabolism",
                    "environmental_effect": "TRIGGERS",
                }
            ],
        }
        edge = exposure_to_edge("MONDO:0008742", environmental)
        assert edge is not None
        assert edge.subject == "ECTO:9000123"
        assert edge.predicate == "biolink:contributes_to"
        assert edge.qualifiers == ["PATO:0002301"]

    def test_increased_modifier_emits_pato_curie(self):
        """An INCREASED modifier is a fidelity gain, not an inversion (#8468)."""
        environmental = {
            "name": "High Sodium Diet",
            "exposure_term": {
                "modifier": "INCREASED",
                "term": {"id": "ECTO:9001347", "label": "exposure to sodium chloride"},
            },
            "influences_mechanisms": [
                {"target": "Sodium Retention", "environmental_effect": "TRIGGERS"}
            ],
        }
        edge = exposure_to_edge("MONDO:0001134", environmental)
        assert edge.qualifiers == ["PATO:0002300"]

    def test_modifier_is_independent_of_predicate(self):
        """Direction qualifies the subject; the predicate still reads the effect.

        Periconceptional folate supplementation (Ventricular_Septal_Defect) is
        an INCREASED exposure that PROTECTS_AGAINST — both signals must survive.
        """
        environmental = {
            "name": "Periconceptional folic acid supplementation",
            "exposure_term": {
                "modifier": "INCREASED",
                "term": {"id": "ECTO:9000123", "label": "exposure to folic acid"},
            },
            "influences_mechanisms": [
                {"target": "Cardiac Septation", "environmental_effect": "PROTECTS_AGAINST"}
            ],
        }
        edge = exposure_to_edge("MONDO:0002526", environmental)
        assert edge.predicate == "biolink:associated_with_decreased_likelihood_of"
        assert edge.qualifiers == ["PATO:0002300"]

    def test_no_modifier_emits_no_qualifiers(self):
        """An exposure without a modifier keeps qualifiers unset."""
        environmental = {
            "exposure_term": {"term": {"id": "ECTO:6000029"}},
        }
        edge = exposure_to_edge("MONDO:0004979", environmental)
        assert edge.qualifiers is None

    @pytest.mark.parametrize(
        "modifier,expected",
        [
            ("ABSENT", "PATO:0000462"),
            ("ABNORMAL", "PATO:0000460"),
            ("DYSREGULATED", "dismech:ModifierEnum#DYSREGULATED"),
        ],
    )
    def test_every_modifier_exports_as_a_curie(self, modifier, expected):
        """No ModifierEnum value is dropped, and none becomes a non-CURIE.

        ABSENT needs no lossy projection onto "decreased" — PATO carries its own
        `absent`. DYSREGULATED has no ontology term at all, so it takes the
        dismech namespace rather than being silently discarded.
        """
        environmental = {
            "exposure_term": {"modifier": modifier, "term": {"id": "ECTO:9000123"}},
        }
        edge = exposure_to_edge("MONDO:0000819", environmental)
        assert edge.qualifiers == [expected]

    def test_the_same_curie_is_used_on_a_disease_process_edge(self):
        """One vocabulary across every edge type — no per-site variant (#9131).

        The exposure edge qualifies its subject and this one its object, but the
        CURIE is the same because the curated modifier is.
        """
        process = {"term": {"id": "GO:0016301"}, "modifier": "ABSENT"}
        assert biological_process_to_edge("MONDO:0004979", process).qualifiers == [
            "PATO:0000462"
        ]


class TestMolecularFunctionToEdge:
    """Tests for molecular_function_to_edge function."""

    def test_valid_molecular_function(self):
        """Test with a complete molecular function entry."""
        mf = {
            "preferred_term": "kinase activity",
            "term": {"id": "GO:0016301", "label": "kinase activity"},
            "modifier": "INCREASED",
        }
        edge = molecular_function_to_edge("MONDO:0004979", mf)
        assert isinstance(edge, Association)
        assert edge.subject == "MONDO:0004979"
        assert edge.predicate == "biolink:affects"
        assert edge.object == "GO:0016301"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:MolecularActivity"
        assert edge.qualifiers == ["PATO:0002300"]

    def test_missing_term_id(self):
        """Test with missing term.id."""
        mf = {"preferred_term": "kinase activity"}
        assert molecular_function_to_edge("MONDO:0004979", mf) is None


class TestCellularComponentToEdge:
    """Tests for cellular_component_to_edge function."""

    def test_valid_cellular_component(self):
        """Test with a complete cellular component entry."""
        component = {
            "preferred_term": "cilium",
            "term": {"id": "GO:0005929", "label": "cilium"},
        }
        edge = cellular_component_to_edge("MONDO:0004979", component)
        assert isinstance(edge, Association)
        assert edge.subject == "MONDO:0004979"
        assert edge.predicate == "biolink:has_participant"
        assert edge.object == "GO:0005929"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:CellularComponent"

    def test_missing_term_id(self):
        """Test with missing term.id."""
        component = {"preferred_term": "cilium"}
        assert cellular_component_to_edge("MONDO:0004979", component) is None

    def test_cellular_component_carries_no_direction(self):
        """This edge does not read `modifier`, and docs/kgx-export.md says so.

        The direction-carrying edges are biological process, molecular function,
        and pathway; a cellular component is a location rather than a level, so
        there is nothing for a direction to qualify.
        """
        component = {
            "term": {"id": "GO:0005929", "label": "cilium"},
            "modifier": "DECREASED",
        }
        assert cellular_component_to_edge("MONDO:0004979", component).qualifiers is None


class TestChemicalEntityToEdge:
    """Tests for chemical_entity_to_edge function."""

    def test_valid_chemical_entity(self):
        """Test with a complete chemical entity entry."""
        chemical = {
            "preferred_term": "phenylpyruvate",
            "term": {"id": "CHEBI:29048", "label": "phenylpyruvate"},
        }
        edge = chemical_entity_to_edge("MONDO:0004979", chemical)
        assert isinstance(edge, Association)
        assert edge.subject == "MONDO:0004979"
        assert edge.predicate == "biolink:has_participant"
        assert edge.object == "CHEBI:29048"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:ChemicalEntity"

    def test_missing_term_id(self):
        """Test with missing term.id."""
        chemical = {"preferred_term": "phenylpyruvate"}
        assert chemical_entity_to_edge("MONDO:0004979", chemical) is None


class TestPathwayToEdge:
    """Tests for pathway_to_edge function."""

    def test_valid_pathway(self):
        """Test with a complete pathway entry."""
        pathway = {
            "preferred_term": "Wnt signaling pathway",
            "term": {"id": "GO:0016055", "label": "Wnt signaling pathway"},
            "modifier": "DECREASED",
        }
        edge = pathway_to_edge("MONDO:0004979", pathway)
        assert isinstance(edge, Association)
        assert edge.subject == "MONDO:0004979"
        assert edge.predicate == "biolink:affects"
        assert edge.object == "GO:0016055"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:Pathway"
        assert edge.qualifiers == ["PATO:0002301"]

    def test_missing_term_id(self):
        """Test with missing term.id."""
        pathway = {"preferred_term": "Wnt signaling pathway"}
        assert pathway_to_edge("MONDO:0004979", pathway) is None


class TestProteinComplexToEdge:
    """Tests for protein_complex_to_edge function."""

    def test_valid_protein_complex(self):
        """Test with a complete protein complex entry."""
        complex_ = {
            "preferred_term": "MutL complex",
            "term": {"id": "GO:0030391", "label": "DNA mismatch repair complex"},
        }
        edge = protein_complex_to_edge("MONDO:0004979", complex_)
        assert isinstance(edge, Association)
        assert edge.subject == "MONDO:0004979"
        assert edge.predicate == "biolink:has_participant"
        assert edge.object == "GO:0030391"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:MacromolecularComplex"

    def test_missing_term_id(self):
        """Test with missing term.id."""
        complex_ = {"preferred_term": "MutL complex"}
        assert protein_complex_to_edge("MONDO:0004979", complex_) is None


class TestInheritanceToEdge:
    """Tests for inheritance_to_edge function."""

    def test_valid_inheritance(self):
        """Test with a complete inheritance entry."""
        inheritance = {
            "inheritance_term": {
                "preferred_term": "Autosomal dominant inheritance",
                "term": {"id": "HP:0000006", "label": "Autosomal dominant inheritance"},
            },
        }
        edge = inheritance_to_edge("MONDO:0004979", inheritance)
        assert isinstance(edge, DiseaseOrPhenotypicFeatureToGeneticInheritanceAssociation)
        assert edge.subject == "MONDO:0004979"
        assert edge.predicate == "biolink:has_mode_of_inheritance"
        assert edge.object == "HP:0000006"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:GeneticInheritance"

    def test_missing_inheritance_term(self):
        """Test with missing inheritance_term."""
        inheritance = {"description": "Some description"}
        assert inheritance_to_edge("MONDO:0004979", inheritance) is None

    def test_missing_term_id(self):
        """Test with inheritance_term but no term.id."""
        inheritance = {
            "inheritance_term": {"preferred_term": "Autosomal dominant"}
        }
        assert inheritance_to_edge("MONDO:0004979", inheritance) is None


class TestInfectiousAgentToEdge:
    """Tests for infectious_agent_to_edge function."""

    def test_valid_infectious_agent(self):
        """Test with a complete infectious agent entry."""
        agent = {
            "name": "Chlamydia trachomatis",
            "infectious_agent_term": {
                "preferred_term": "Chlamydia trachomatis",
                "term": {"id": "NCBITaxon:813", "label": "Chlamydia trachomatis"},
            },
        }
        edge = infectious_agent_to_edge("MONDO:0004979", agent)
        assert isinstance(edge, Association)
        # Agent is subject, disease is object
        assert edge.subject == "NCBITaxon:813"
        assert edge.predicate == "biolink:causes"
        assert edge.object == "MONDO:0004979"
        assert edge.subject_category == "biolink:OrganismTaxon"
        assert edge.object_category == "biolink:Disease"

    def test_missing_agent_term(self):
        """Test with missing infectious_agent_term."""
        agent = {"name": "Some organism"}
        assert infectious_agent_to_edge("MONDO:0004979", agent) is None

    def test_missing_term_id(self):
        """Test with infectious_agent_term but no term.id."""
        agent = {
            "infectious_agent_term": {"preferred_term": "Chlamydia trachomatis"}
        }
        assert infectious_agent_to_edge("MONDO:0004979", agent) is None


class TestHistopathologyToEdge:
    """Tests for histopathology_to_edge function."""

    def test_valid_histopathology(self):
        """Test with a complete histopathology finding."""
        finding = {
            "name": "Squamous metaplasia",
            "finding_term": {
                "preferred_term": "Squamous metaplasia",
                "term": {"id": "NCIT:C3237", "label": "Squamous Metaplasia"},
            },
        }
        edge = histopathology_to_edge("MONDO:0004979", finding)
        assert isinstance(edge, DiseaseToPhenotypicFeatureAssociation)
        assert edge.subject == "MONDO:0004979"
        assert edge.predicate == "biolink:has_phenotype"
        assert edge.object == "NCIT:C3237"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:PhenotypicFeature"

    def test_missing_finding_term(self):
        """Test with missing finding_term."""
        finding = {"name": "Squamous metaplasia"}
        assert histopathology_to_edge("MONDO:0004979", finding) is None

    def test_missing_term_id(self):
        """Test with finding_term but no term.id."""
        finding = {
            "finding_term": {"preferred_term": "Squamous metaplasia"}
        }
        assert histopathology_to_edge("MONDO:0004979", finding) is None


class TestBiomarkerToEdge:
    """Tests for biomarker_to_edge function."""

    def test_valid_biomarker(self):
        """Test with a complete biomarker entry."""
        biochemical = {
            "name": "Mesothelin",
            "biomarker_term": {
                "preferred_term": "Mesothelin",
                "term": {"id": "NCIT:C20887", "label": "Mesothelin"},
            },
        }
        edge = biomarker_to_edge("MONDO:0004979", biochemical)
        assert isinstance(edge, Association)
        assert edge.subject == "MONDO:0004979"
        assert edge.predicate == "biolink:has_biomarker"
        assert edge.object == "NCIT:C20887"
        assert edge.subject_category == "biolink:Disease"
        assert edge.object_category == "biolink:MolecularEntity"

    def test_missing_biomarker_term(self):
        """Test with missing biomarker_term."""
        biochemical = {"name": "Mesothelin"}
        assert biomarker_to_edge("MONDO:0004979", biochemical) is None

    def test_missing_term_id(self):
        """Test with biomarker_term but no term.id."""
        biochemical = {
            "biomarker_term": {"preferred_term": "Mesothelin"}
        }
        assert biomarker_to_edge("MONDO:0004979", biochemical) is None


class TestTherapeuticAgentToEdge:
    """Tests for therapeutic_agent_to_edge function."""

    def test_valid_therapeutic_agent(self):
        """Test with a complete therapeutic agent entry."""
        agent = {
            "preferred_term": "adalimumab",
            "term": {"id": "NCIT:C65216", "label": "Adalimumab"},
        }
        edge = therapeutic_agent_to_edge("MONDO:0004979", agent)
        assert isinstance(edge, ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation)
        # Agent is subject, disease is object
        assert edge.subject == "NCIT:C65216"
        assert edge.predicate == "biolink:treats_or_applied_or_studied_to_treat"
        assert edge.object == "MONDO:0004979"
        assert edge.subject_category == "biolink:ChemicalEntity"
        assert edge.object_category == "biolink:Disease"

    def test_missing_term_id(self):
        """Test with missing term.id."""
        agent = {"preferred_term": "adalimumab"}
        assert therapeutic_agent_to_edge("MONDO:0004979", agent) is None


class TestTreatmentTargetPhenotypeToEdge:
    """Tests for treatment_target_phenotype_to_edge function."""

    def test_valid_target_phenotype(self):
        """Test with a complete target phenotype entry."""
        phenotype = {
            "preferred_term": "Fatigue",
            "term": {"id": "HP:0012378", "label": "Fatigue"},
        }
        edge = treatment_target_phenotype_to_edge(
            "MONDO:0004979", "NCIT:C15986", phenotype
        )
        assert isinstance(edge, ChemicalOrDrugOrTreatmentToDiseaseOrPhenotypicFeatureAssociation)
        assert edge.subject == "NCIT:C15986"
        assert edge.predicate == "biolink:treats_or_applied_or_studied_to_treat"
        assert edge.object == "HP:0012378"
        assert edge.subject_category == "biolink:Treatment"
        assert edge.object_category == "biolink:PhenotypicFeature"
        assert edge.disease_context_qualifier == "MONDO:0004979"

    def test_missing_term_id(self):
        """Test with missing term.id."""
        phenotype = {"preferred_term": "Fatigue"}
        assert treatment_target_phenotype_to_edge(
            "MONDO:0004979", "NCIT:C15986", phenotype
        ) is None


class TestGeneToEdgeWithGeneTerm:
    """Tests for gene_to_edge with gene_term.term.id upgrade."""

    def test_prefers_gene_term_id(self):
        """Test that gene_term.term.id is preferred over name."""
        gene = {
            "name": "FGFR3",
            "gene_term": {
                "preferred_term": "FGFR3",
                "term": {"id": "hgnc:3690", "label": "FGFR3"},
            },
        }
        edge = gene_to_edge("MONDO:0004979", gene)
        assert isinstance(edge, GeneToDiseaseAssociation)
        assert edge.subject == "hgnc:3690"
        assert edge.subject_category == "biolink:Gene"
        assert edge.object_category == "biolink:Disease"

    def test_skips_every_falsy_gene_term_id_shape(self):
        """Every shape that leaves gene_term.term.id falsy is skipped — no
        HGNC.SYMBOL:{name} fallback that produced malformed CURIEs (#2099),
        and no empty-CURIE subject either."""
        for gene in [
            {"name": "IL4", "association": "Associated"},          # no gene_term at all
            {"name": "", "association": "Associated"},             # no gene_term, empty name
            {"name": "IL4", "gene_term": {}},                      # gene_term but no term
            {"name": "IL4", "gene_term": {"term": {}}},            # term but no id
            {"name": "IL4", "gene_term": {"term": {"id": ""}}},    # id present but empty
        ]:
            assert gene_to_edge("MONDO:0004979", gene) is None, gene

    def test_skips_aneuploidy_or_disease_class(self):
        """Multi-word names that aren't real gene symbols are skipped (#2099)."""
        for name in ["Trisomy 21", "Cat Eye Syndrome (chr22 duplication)",
                     "EDS-Related Connective Tissue Disorder"]:
            assert gene_to_edge("MONDO:0018484", {"name": name}) is None

    def test_no_gene_term_no_name(self):
        """Test that None is returned when neither gene_term nor name is present."""
        gene = {"association": "Associated"}
        assert gene_to_edge("MONDO:0004979", gene) is None


class TestTransform:
    """Tests for the full transform function."""

    @pytest.fixture
    def sample_disorder(self):
        """Create a sample disorder with all edge types."""
        return {
            "name": "Test Disorder",
            "disease_term": {
                "preferred_term": "test disorder",
                "term": {"id": "MONDO:0000001", "label": "test disorder"},
            },
            "phenotypes": [
                {
                    "name": "Phenotype A",
                    "phenotype_term": {
                        "term": {"id": "HP:0000001", "label": "Phenotype A"}
                    },
                },
                {
                    "name": "Phenotype B",
                    "phenotype_term": {
                        "term": {"id": "HP:0000002", "label": "Phenotype B"}
                    },
                },
            ],
            "pathophysiology": [
                {
                    "name": "Mechanism A",
                    "cell_types": [
                        {"term": {"id": "CL:0000001", "label": "Cell Type A"}},
                    ],
                    "locations": [
                        {"term": {"id": "UBERON:0000001", "label": "Location A"}},
                    ],
                    "biological_processes": [
                        {"term": {"id": "GO:0000001", "label": "Process A"}},
                    ],
                    "molecular_functions": [
                        {"term": {"id": "GO:0000002", "label": "Function A"}},
                    ],
                    "cellular_components": [
                        {"term": {"id": "GO:0000003", "label": "Component A"}},
                    ],
                    "chemical_entities": [
                        {"term": {"id": "CHEBI:00001", "label": "Chemical A"}},
                    ],
                    "pathways": [
                        {"term": {"id": "GO:0000004", "label": "Pathway A"}},
                    ],
                    "protein_complexes": [
                        {"term": {"id": "GO:0000005", "label": "Complex A"}},
                    ],
                },
            ],
            "treatments": [
                {
                    "name": "Treatment A",
                    "treatment_term": {
                        "term": {"id": "NCIT:C25218", "label": "Treatment A"},
                        "therapeutic_agent": [
                            {"term": {"id": "NCIT:C00001", "label": "Drug A"}},
                        ],
                    },
                    "target_phenotypes": [
                        {"term": {"id": "HP:0000003", "label": "Target Phenotype A"}},
                    ],
                },
            ],
            "genetic": [
                {
                    "name": "GENE1",
                    "gene_term": {"term": {"id": "hgnc:00001", "label": "GENE1"}},
                    "association": "Associated",
                },
            ],
            "inheritance": [
                {
                    "inheritance_term": {
                        "term": {"id": "HP:0000006", "label": "Autosomal dominant"},
                    },
                },
            ],
            "infectious_agent": [
                {
                    "infectious_agent_term": {
                        "term": {"id": "NCBITaxon:813", "label": "Chlamydia trachomatis"},
                    },
                },
            ],
            "histopathology": [
                {
                    "finding_term": {
                        "term": {"id": "NCIT:C3237", "label": "Squamous Metaplasia"},
                    },
                },
            ],
            "biochemical": [
                {
                    "biomarker_term": {
                        "term": {"id": "NCIT:C20887", "label": "Mesothelin"},
                    },
                },
            ],
        }

    def test_transform_extracts_all_edges(self, sample_disorder):
        """Test that transform extracts all edge types."""
        edges = list(transform(sample_disorder))

        # 2 phenotypes + 1 cell_type + 1 location + 1 process + 1 mol_function +
        # 1 cell_component + 1 chemical + 1 pathway + 1 protein_complex +
        # 1 treatment + 1 therapeutic_agent + 1 target_phenotype +
        # 1 gene + 1 inheritance + 1 infectious_agent +
        # 1 histopathology + 1 biomarker +
        # 1 disease_has_basis_in for the pathophysiology node = 19
        assert len(edges) == 19

        # All edges should be Association instances
        for edge in edges:
            assert isinstance(edge, Association)

        # Check edge types are present
        predicates = [e.predicate for e in edges]
        # phenotypes (2) + histopathology (1) = 3
        assert predicates.count("biolink:has_phenotype") == 3
        # cell_type + cellular_component + chemical_entity + protein_complex = 4
        assert predicates.count("biolink:has_participant") == 4
        # biological_process + molecular_function + pathway = 3
        assert predicates.count("biolink:affects") == 3
        assert predicates.count("biolink:disease_has_location") == 1
        # treatment + therapeutic_agent + target_phenotype = 3
        assert predicates.count("biolink:treats_or_applied_or_studied_to_treat") == 3
        assert predicates.count("biolink:contributes_to") == 1  # gene
        assert predicates.count("biolink:has_mode_of_inheritance") == 1
        assert predicates.count("biolink:causes") == 1
        assert predicates.count("biolink:has_biomarker") == 1
        assert predicates.count("biolink:disease_has_basis_in") == 1

    def test_transform_missing_disease_term(self):
        """Test that transform returns nothing if disease_term is missing."""
        disorder = {"name": "Test Disorder", "phenotypes": []}
        edges = list(transform(disorder))
        assert len(edges) == 0

    def test_transform_empty_collections(self):
        """Test transform with empty/None collections."""
        disorder = {
            "name": "Test Disorder",
            "disease_term": {"term": {"id": "MONDO:0000001"}},
            "phenotypes": None,
            "pathophysiology": None,
            "treatments": [],
            "genetic": None,
        }
        edges = list(transform(disorder))
        assert len(edges) == 0

    def test_transform_skips_incomplete_entries(self):
        """Test that transform skips entries without term IDs."""
        disorder = {
            "name": "Test Disorder",
            "disease_term": {"term": {"id": "MONDO:0000001"}},
            "phenotypes": [
                {"name": "Complete", "phenotype_term": {"term": {"id": "HP:0000001"}}},
                {"name": "Incomplete"},  # No phenotype_term
            ],
            "pathophysiology": [
                {
                    "cell_types": [
                        {"term": {"id": "CL:0000001"}},
                        {"preferred_term": "No ID"},  # No term.id
                    ],
                }
            ],
        }
        edges = list(transform(disorder))

        # Should only have 1 phenotype + 1 cell_type = 2
        assert len(edges) == 2


class TestExtractNodes:
    """Tests for the extract_nodes function."""

    @pytest.fixture
    def sample_disorder(self):
        """Create a sample disorder with all entity types."""
        return {
            "name": "Test Disorder",
            "disease_term": {
                "preferred_term": "test disorder",
                "term": {"id": "MONDO:0000001", "label": "test disorder"},
            },
            "phenotypes": [
                {
                    "name": "Phenotype A",
                    "phenotype_term": {
                        "term": {"id": "HP:0000001", "label": "Phenotype A"}
                    },
                },
                {
                    "name": "Phenotype B",
                    "phenotype_term": {
                        "term": {"id": "HP:0000002", "label": "Phenotype B"}
                    },
                },
            ],
            "pathophysiology": [
                {
                    "name": "Mechanism A",
                    "cell_types": [
                        {"preferred_term": "Cell A", "term": {"id": "CL:0000001", "label": "cell a"}},
                    ],
                    "locations": [
                        {"preferred_term": "Location A", "term": {"id": "UBERON:0000001", "label": "location a"}},
                    ],
                    "biological_processes": [
                        {"preferred_term": "Process A", "term": {"id": "GO:0000001", "label": "process a"}},
                    ],
                    "molecular_functions": [
                        {"preferred_term": "Function A", "term": {"id": "GO:0000002", "label": "function a"}},
                    ],
                    "cellular_components": [
                        {"preferred_term": "Component A", "term": {"id": "GO:0000003", "label": "component a"}},
                    ],
                    "chemical_entities": [
                        {"preferred_term": "Chemical A", "term": {"id": "CHEBI:00001", "label": "chemical a"}},
                    ],
                    "pathways": [
                        {"preferred_term": "Pathway A", "term": {"id": "GO:0000004", "label": "pathway a"}},
                    ],
                    "protein_complexes": [
                        {"preferred_term": "Complex A", "term": {"id": "GO:0000005", "label": "complex a"}},
                    ],
                },
            ],
            "treatments": [
                {
                    "name": "Treatment A",
                    "treatment_term": {
                        "term": {"id": "NCIT:C25218", "label": "treatment a"},
                        "therapeutic_agent": [
                            {"preferred_term": "Drug A", "term": {"id": "NCIT:C00001", "label": "drug a"}},
                        ],
                    },
                    "target_phenotypes": [
                        {"preferred_term": "Target Phenotype A", "term": {"id": "HP:0000003", "label": "target phenotype a"}},
                    ],
                },
            ],
            "genetic": [
                {
                    "name": "GENE1",
                    "gene_term": {"term": {"id": "hgnc:00001", "label": "GENE1"}},
                    "association": "Associated",
                },
            ],
            "environmental": [
                {
                    "name": "Exposure A",
                    "exposure_term": {
                        "term": {"id": "ECTO:0000001", "label": "exposure a"},
                    },
                },
            ],
            "inheritance": [
                {
                    "inheritance_term": {
                        "term": {"id": "HP:0000006", "label": "Autosomal dominant"},
                    },
                },
            ],
            "infectious_agent": [
                {
                    "name": "Agent A",
                    "infectious_agent_term": {
                        "term": {"id": "NCBITaxon:813", "label": "Chlamydia trachomatis"},
                    },
                },
            ],
            "histopathology": [
                {
                    "name": "Finding A",
                    "finding_term": {
                        "term": {"id": "NCIT:C3237", "label": "Squamous Metaplasia"},
                    },
                },
            ],
            "biochemical": [
                {
                    "name": "Biomarker A",
                    "biomarker_term": {
                        "term": {"id": "NCIT:C20887", "label": "Mesothelin"},
                    },
                },
            ],
        }

    def test_extracts_all_nodes(self, sample_disorder):
        """Test that extract_nodes yields all unique entity nodes."""
        nodes = list(extract_nodes(sample_disorder))

        # 1 disease + 2 phenotypes + 1 cell + 1 location + 1 process +
        # 1 mol_function + 1 cell_component + 1 chemical + 1 pathway +
        # 1 protein_complex + 1 treatment + 1 therapeutic_agent +
        # 1 target_phenotype + 1 gene + 1 exposure + 1 inheritance +
        # 1 infectious_agent + 1 histopathology + 1 biomarker +
        # 1 pathophysiology node = 21
        assert len(nodes) == 21

    def test_node_types(self, sample_disorder):
        """Test that nodes have correct biolink types."""
        nodes = list(extract_nodes(sample_disorder))
        node_by_id = {n.id: n for n in nodes}

        assert isinstance(node_by_id["MONDO:0000001"], Disease)
        assert isinstance(node_by_id["HP:0000001"], PhenotypicFeature)
        assert isinstance(node_by_id["HP:0000002"], PhenotypicFeature)
        assert isinstance(node_by_id["CL:0000001"], Cell)
        assert isinstance(node_by_id["UBERON:0000001"], AnatomicalEntity)
        assert isinstance(node_by_id["GO:0000001"], BiologicalProcess)
        assert isinstance(node_by_id["GO:0000002"], MolecularActivity)
        assert isinstance(node_by_id["GO:0000003"], CellularComponent)
        assert isinstance(node_by_id["CHEBI:00001"], ChemicalEntity)
        assert isinstance(node_by_id["GO:0000004"], Pathway)
        assert isinstance(node_by_id["GO:0000005"], MacromolecularComplex)
        assert isinstance(node_by_id["NCIT:C25218"], Treatment)
        assert isinstance(node_by_id["NCIT:C00001"], ChemicalEntity)
        assert isinstance(node_by_id["HP:0000003"], PhenotypicFeature)
        assert isinstance(node_by_id["hgnc:00001"], Gene)
        assert isinstance(node_by_id["ECTO:0000001"], ExposureEvent)
        assert isinstance(node_by_id["HP:0000006"], GeneticInheritance)
        assert isinstance(node_by_id["NCBITaxon:813"], OrganismTaxon)
        assert isinstance(node_by_id["NCIT:C3237"], PhenotypicFeature)
        assert isinstance(node_by_id["NCIT:C20887"], MolecularEntity)

    def test_node_names(self, sample_disorder):
        """Test that nodes have correct names."""
        nodes = list(extract_nodes(sample_disorder))
        node_by_id = {n.id: n for n in nodes}

        # Disease uses record name
        assert node_by_id["MONDO:0000001"].name == "Test Disorder"
        # Phenotype uses name field
        assert node_by_id["HP:0000001"].name == "Phenotype A"
        # Cell type uses preferred_term
        assert node_by_id["CL:0000001"].name == "Cell A"
        # Treatment uses the canonical NCIT term label, not the free-text
        # treatments[].name — see issue #1932.
        assert node_by_id["NCIT:C25218"].name == "treatment a"
        # Gene uses gene name
        assert node_by_id["hgnc:00001"].name == "GENE1"

    def test_node_provided_by(self, sample_disorder):
        """Test that all nodes have provided_by set."""
        nodes = list(extract_nodes(sample_disorder))
        for node in nodes:
            assert node.provided_by == [KNOWLEDGE_SOURCE]

    def test_node_categories(self, sample_disorder):
        """Test that node categories are auto-populated by biolink model."""
        nodes = list(extract_nodes(sample_disorder))
        node_by_id = {n.id: n for n in nodes}

        assert "biolink:Disease" in node_by_id["MONDO:0000001"].category
        assert "biolink:PhenotypicFeature" in node_by_id["HP:0000001"].category
        assert "biolink:Cell" in node_by_id["CL:0000001"].category
        assert "biolink:Gene" in node_by_id["hgnc:00001"].category

    def test_deduplicates_nodes(self):
        """Test that duplicate term IDs only produce one node."""
        disorder = {
            "name": "Test Disorder",
            "disease_term": {"term": {"id": "MONDO:0000001", "label": "test"}},
            "phenotypes": [
                {"name": "Pheno A", "phenotype_term": {"term": {"id": "HP:0000001"}}},
            ],
            "treatments": [
                {
                    "name": "Treatment A",
                    "treatment_term": {"term": {"id": "NCIT:C25218"}},
                    "target_phenotypes": [
                        # Same HP term as phenotype above - should not produce duplicate
                        {"term": {"id": "HP:0000001", "label": "Pheno A"}},
                    ],
                },
            ],
        }
        nodes = list(extract_nodes(disorder))
        ids = [n.id for n in nodes]
        assert ids.count("HP:0000001") == 1

    def test_missing_disease_term(self):
        """Test that extract_nodes returns nothing if disease_term is missing."""
        disorder = {"name": "Test Disorder", "phenotypes": []}
        nodes = list(extract_nodes(disorder))
        assert len(nodes) == 0

    def test_skips_entries_without_term_ids(self):
        """Test that entries without term IDs are skipped.

        Covers the gene branch too: a genetic[] entry with only a free-text
        name must yield no node at all, rather than the old synthetic
        HGNC.SYMBOL:{name} (see #2099). This is the extract_nodes half of the
        fix — the half responsible for the dropped gene node ids.
        """
        disorder = {
            "name": "Test Disorder",
            "disease_term": {"term": {"id": "MONDO:0000001"}},
            "phenotypes": [
                {"name": "Complete", "phenotype_term": {"term": {"id": "HP:0000001"}}},
                {"name": "Incomplete"},  # No phenotype_term
            ],
            "genetic": [
                {"name": "Trisomy 21"},  # No gene_term — not a gene, must be skipped
            ],
        }
        nodes = list(extract_nodes(disorder))
        ids = [n.id for n in nodes]
        assert "MONDO:0000001" in ids
        assert "HP:0000001" in ids
        assert not any(i.startswith("HGNC.SYMBOL") for i in ids)
        assert not any(isinstance(n, Gene) for n in nodes)
        assert len(nodes) == 2  # disease + 1 valid phenotype; the gene entry is dropped

    def test_treatment_node_uses_canonical_ncit_label(self):
        """Treatment node `name` must come from treatment_term.term.label,
        not the free-text treatments[].name (issue #1932). Different disorders
        share one NCIT CURIE under different free-text names; dedup must collapse
        on the canonical ontology label."""
        disorder = {
            "name": "Test Disorder",
            "disease_term": {"term": {"id": "MONDO:0000001"}},
            "treatments": [
                {
                    "name": "Alpelisib (BYL719)",
                    "treatment_term": {
                        "term": {"id": "NCIT:C15986", "label": "Pharmacotherapy"},
                    },
                },
            ],
        }
        nodes = list(extract_nodes(disorder))
        node_by_id = {n.id: n for n in nodes}
        assert node_by_id["NCIT:C15986"].name == "Pharmacotherapy"

    def test_gene_prefers_gene_term_id(self):
        """Test that gene nodes prefer gene_term.term.id over HGNC.SYMBOL."""
        disorder = {
            "name": "Test Disorder",
            "disease_term": {"term": {"id": "MONDO:0000001"}},
            "genetic": [
                {
                    "name": "FGFR3",
                    "gene_term": {
                        "preferred_term": "FGFR3",
                        "term": {"id": "hgnc:3690", "label": "FGFR3"},
                    },
                },
            ],
        }
        nodes = list(extract_nodes(disorder))
        node_by_id = {n.id: n for n in nodes}
        assert "hgnc:3690" in node_by_id
        assert "HGNC.SYMBOL:FGFR3" not in node_by_id
        assert isinstance(node_by_id["hgnc:3690"], Gene)


class TestDifferentialAndDiagnosisEdges:
    """differential_diagnoses and diagnosis (#2100)."""

    def test_differential_is_similar_to(self):
        from dismech.export.kgx_export import differential_diagnosis_to_edge

        edge = differential_diagnosis_to_edge(
            "MONDO:0018484",
            {
                "name": "Meniere Disease",
                "disease_term": {"term": {"id": "MONDO:0007972", "label": "Meniere disease"}},
                "evidence": [{"reference": "PMID:1", "supports": "SUPPORT", "snippet": "s"}],
            },
        )
        assert edge.predicate == "biolink:similar_to"
        assert (edge.subject, edge.object) == ("MONDO:0018484", "MONDO:0007972")
        assert edge.object_category == "biolink:Disease"
        assert edge.publications == ["PMID:1"]

    def test_unbound_or_self_differential_is_skipped(self):
        from dismech.export.kgx_export import differential_diagnosis_to_edge

        assert differential_diagnosis_to_edge("MONDO:1", {"name": "Free text"}) is None
        assert (
            differential_diagnosis_to_edge("MONDO:1", {"disease_term": {"term": {"id": "MONDO:1"}}})
            is None
        )

    def test_diagnosis_is_diagnosed_by_a_procedure(self):
        from dismech.export.kgx_export import diagnosis_to_edge

        edge = diagnosis_to_edge(
            "MONDO:0018484",
            {"name": "CT", "diagnosis_term": {"term": {"id": "NCIT:C17204", "label": "Computed Tomography"}}},
        )
        assert edge.predicate == "biolink:is_diagnosed_by"
        assert edge.object == "NCIT:C17204"
        assert edge.object_category == "biolink:Procedure"
        assert diagnosis_to_edge("MONDO:0018484", {"name": "VEMP"}) is None


class TestDatasetAndTrialEdges:
    """datasets and clinical_trials (#2103)."""

    def test_dataset_mentions_disease(self):
        from dismech.export.kgx_export import dataset_to_edge

        edge = dataset_to_edge(
            "MONDO:1", {"accession": "geo:GSE1", "title": "T", "publication": "PMID:9"}
        )
        assert (edge.subject, edge.predicate, edge.object) == ("geo:GSE1", "biolink:mentions", "MONDO:1")
        assert edge.subject_category == "biolink:Dataset"
        assert edge.publications == ["PMID:9"]

    def test_non_curie_accession_is_skipped(self):
        from dismech.export.kgx_export import dataset_to_edge

        assert dataset_to_edge("MONDO:1", {"accession": "GSE1"}) is None
        assert dataset_to_edge("MONDO:1", {"accession": "not a curie: x"}) is None

    @pytest.mark.parametrize(
        "accession",
        [
            "PMID:34908184",
            "DOI:10.1111/liv.15963",
            "doi:10.1111/liv.15963",
            "https://data.ghga.de/dataset/GHGAD98802067102801",
            "clinicaltrials:NCT01238250",
            "geo:",
        ],
    )
    def test_publication_url_and_trial_accessions_are_not_datasets(self, accession):
        from dismech.export.kgx_export import dataset_id

        assert dataset_id({"accession": accession}) is None

    def test_accession_prefix_is_lowercased(self):
        from dismech.export.kgx_export import dataset_id

        assert dataset_id({"accession": "GEO:GSE225435"}) == "geo:GSE225435"
        assert dataset_id({"accession": "SRA:SRR18749879"}) == "sra:SRR18749879"
        assert dataset_id({"accession": "ega:EGAS50000000217"}) == "ega:EGAS50000000217"

    @pytest.mark.parametrize(
        ("trial", "expected"),
        [
            ({"name": "NCT05813288"}, "clinicaltrials:NCT05813288"),
            ({"name": "NCT05813288 — extension"}, "clinicaltrials:NCT05813288"),
            ({"name": "clinicaltrials:NCT05813288"}, "clinicaltrials:NCT05813288"),
            (
                {"name": "EMERALD", "evidence": [{"reference": "clinicaltrials:NCT01234567"}]},
                "clinicaltrials:NCT01234567",
            ),
            (
                {
                    "name": "ISRCTN92192408",
                    "evidence": [
                        {"reference": "ICTRP:ISRCTN54540667"},
                        {"reference": "ICTRP:ISRCTN92192408"},
                    ],
                },
                "ICTRP:ISRCTN92192408",
            ),
            ({"name": "TURING trial", "evidence": [{"reference": "ICTRP:KCT0004756"}]}, "ICTRP:KCT0004756"),
            # No identifier is ever derived from free text.
            ({"name": "DRKS00003136", "evidence": [{"reference": "PMID:1"}]}, None),
            ({"name": "TURING trial"}, None),
        ],
    )
    def test_clinical_trial_id(self, trial, expected):
        from dismech.export.kgx_export import clinical_trial_id

        assert clinical_trial_id(trial) == expected

    def test_trial_edges_include_target_phenotypes(self):
        record = {
            "name": "X",
            "disease_term": {"term": {"id": "MONDO:1"}},
            "clinical_trials": [
                {
                    "name": "NCT05813288",
                    "target_phenotypes": [{"term": {"id": "HP:0030828", "label": "Wheezing"}}, {"preferred_term": "unbound"}],
                },
                {"name": "acronym only"},
            ],
        }
        edges = [(e.subject, e.object) for e in transform(record)]
        assert edges == [
            ("clinicaltrials:NCT05813288", "MONDO:1"),
            ("clinicaltrials:NCT05813288", "HP:0030828"),
        ]
        categories = {n.id: n.category for n in extract_nodes(record)}
        assert categories["clinicaltrials:NCT05813288"] == ["biolink:ClinicalTrial"]

    def test_mondo_trial_target_is_a_disease(self):
        from dismech.export.kgx_export import clinical_trial_target_phenotype_to_edge

        edge = clinical_trial_target_phenotype_to_edge(
            "clinicaltrials:NCT05813288", {"term": {"id": "MONDO:0005148"}}
        )
        assert edge.object_category == "biolink:Disease"


class TestPathophysiologyLayer:
    """The causal graph: pathophysiology nodes, downstream and sequelae (#2101)."""

    RECORD: ClassVar[dict[str, Any]] = {
        "name": "Test Disorder",
        "disease_term": {"term": {"id": "MONDO:0000001"}},
        "phenotypes": [
            {
                "name": "Vertigo",
                "phenotype_term": {"term": {"id": "HP:0002321"}},
                "sequelae": [{"target": "Disequilibrium"}, {"target": "Nothing by this name"}],
            },
            {"name": "Disequilibrium", "phenotype_term": {"term": {"id": "HP:0002141"}}},
            {"name": "Unbound phenotype"},
        ],
        "pathophysiology": [
            {
                "name": "Bony Dehiscence",
                "downstream": [
                    {"target": "Third Window Effect", "causal_link_type": "DIRECT"},
                    {"target": "Unbound phenotype"},
                ],
            },
            {"name": "Third Window Effect", "downstream": [{"target": "Vertigo"}]},
        ],
    }

    def _edges(self):
        return [(e.subject, e.predicate, e.object) for e in transform(self.RECORD)]

    def test_nodes_hang_off_the_disease(self):
        edges = self._edges()
        assert ("MONDO:0000001", "biolink:disease_has_basis_in", "dismech:Test_Disorder#Bony_Dehiscence") in edges
        assert ("MONDO:0000001", "biolink:disease_has_basis_in", "dismech:Test_Disorder#Third_Window_Effect") in edges

    def test_downstream_resolves_to_nodes_and_phenotype_terms(self):
        edges = self._edges()
        assert (
            "dismech:Test_Disorder#Bony_Dehiscence",
            "biolink:causes",
            "dismech:Test_Disorder#Third_Window_Effect",
        ) in edges
        assert ("dismech:Test_Disorder#Third_Window_Effect", "biolink:causes", "HP:0002321") in edges

    def test_sequelae_carry_disease_context(self):
        sequelae = [e for e in transform(self.RECORD) if e.subject == "HP:0002321"]
        assert len(sequelae) == 1
        assert sequelae[0].object == "HP:0002141"
        assert sequelae[0].disease_context_qualifier == "MONDO:0000001"

    def test_unresolvable_targets_are_skipped_not_invented(self):
        objects = {e.object for e in transform(self.RECORD)}
        assert not any("Unbound" in o or "Nothing" in o for o in objects)

    def test_causal_link_type_is_a_qualifier(self):
        edge = next(
            e for e in transform(self.RECORD)
            if e.object == "dismech:Test_Disorder#Third_Window_Effect" and e.predicate == "biolink:causes"
        )
        assert edge.qualifiers == ["dismech:CausalLinkTypeEnum#DIRECT"]

    def test_mechanism_edges_reuse_stable_sepio_ids(self):
        """Same id every walk, and the same id the SEPIO statement carries."""
        from dismech.export.sepio_export import pathophysiology_statement_id

        def mechanism_ids():
            return [
                e.id
                for e in transform(self.RECORD)
                if e.predicate == "biolink:disease_has_basis_in" or e.subject.startswith("dismech:")
            ]

        assert mechanism_ids() == mechanism_ids()
        assert pathophysiology_statement_id("Test Disorder", "Bony Dehiscence") in mechanism_ids()

    def test_pathophysiology_nodes_are_pathological_processes(self):
        categories = {n.id: n.category for n in extract_nodes(self.RECORD)}
        assert categories["dismech:Test_Disorder#Bony_Dehiscence"] == ["biolink:PathologicalProcess"]

    def test_sepio_sidecar_does_not_double_emit(self):
        """statements_for_edges leaves the mechanism layer to pathophysiology_statements."""
        from dismech.export.sepio_export import statements_from_record

        evidence = [{"reference": "PMID:1", "supports": "SUPPORT", "snippet": "s"}]
        record = {
            "name": "Test Disorder",
            "disease_term": {"term": {"id": "MONDO:0000001"}},
            "pathophysiology": [
                {"name": "A", "evidence": evidence, "downstream": [{"target": "B", "evidence": evidence}]},
                {"name": "B"},
            ],
        }
        statements = list(statements_from_record(record))
        ids = [s.id for s in statements]
        assert len(ids) == len(set(ids)) == 2
        kgx_ids = {e.id for e in transform(record)}
        assert set(ids) <= kgx_ids


def test_differential_diagnosis_dataset_and_sequela_edges_of_one_record():
    """The combined shape #2100, #2101 and #2103 were filed against."""

    def bound(name, slot, curie):
        return {"name": name, slot: {"preferred_term": name, "term": {"id": curie, "label": name}}}

    disease = "MONDO:0018484"
    record = {
        "name": "Canal Dehiscence",
        "disease_term": {"term": {"id": disease, "label": "canal dehiscence"}},
        "pathophysiology": [
            {"name": "Bone Deficiency", "downstream": [{"target": "Third Window Effect"}]},
            {"name": "Third Window Effect"},
        ],
        "phenotypes": [
            {
                **bound("Vertigo", "phenotype_term", "HP:0002321"),
                "sequelae": [{"target": "Disequilibrium"}],
            },
            bound("Disequilibrium", "phenotype_term", "HP:0002141"),
        ],
        "differential_diagnoses": [
            bound("Meniere disease", "disease_term", "MONDO:0007972"),
            bound("otosclerosis", "disease_term", "MONDO:0005349"),
        ],
        "diagnosis": [
            bound("Computed Tomography", "diagnosis_term", "NCIT:C17204"),
            {"name": "Unbound test"},
        ],
        # A cohort identified only by its publication's PMID is not exported as a
        # Dataset node: that id is already the publication other edges cite.
        "datasets": [{"accession": "PMID:16222184", "title": "Cohort"}],
    }
    edges = {(e.subject, e.predicate, e.object) for e in transform(record)}
    node = "dismech:Canal_Dehiscence#{}".format

    for differential in ("MONDO:0007972", "MONDO:0005349"):
        assert (disease, "biolink:similar_to", differential) in edges
    assert (disease, "biolink:is_diagnosed_by", "NCIT:C17204") in edges
    assert ("PMID:16222184", "biolink:mentions", disease) not in edges
    assert (node("Bone_Deficiency"), "biolink:causes", node("Third_Window_Effect")) in edges
    assert ("HP:0002321", "biolink:causes", "HP:0002141") in edges


class TestSubtypeRouting:
    """Subtype-scoped items export against the subtype's term (#12316)."""

    PARENT = "MONDO:0000001"
    SUB_A = "MONDO:0000002"
    RECORD: ClassVar[dict[str, Any]] = {
        "name": "Example Disease",
        "disease_term": {"term": {"id": PARENT, "label": "example disease"}},
        "has_subtypes": [
            {
                "name": "Type A",
                "subtype_term": {"term": {"id": SUB_A, "label": "example disease type A"}},
            },
            {"name": "Type B"},  # no term: items pointing here stay on the parent
        ],
        "genetic": [
            {
                "name": "GENEA",
                "subtype": "Type A",
                "gene_term": {"term": {"id": "hgnc:1", "label": "GENEA"}},
            },
            {
                "name": "GENEB",
                "subtype": "Type B",
                "gene_term": {"term": {"id": "hgnc:2", "label": "GENEB"}},
            },
            {"name": "GENEC", "gene_term": {"term": {"id": "hgnc:3", "label": "GENEC"}}},
            {
                "name": "GENED",
                "subtype": "No Such Subtype",
                "gene_term": {"term": {"id": "hgnc:4", "label": "GENED"}},
            },
        ],
        "phenotypes": [
            {
                "name": "Seizure",
                "subtype": "Type A",
                "phenotype_term": {"term": {"id": "HP:0001250", "label": "Seizure"}},
            },
        ],
        "biochemical": [
            {
                "name": "Marker",
                "subtype": "Type A",
                "biomarker_term": {"term": {"id": "CHEBI:1", "label": "marker"}},
            },
        ],
    }

    def _edges(self):
        return [e.association for e in iter_edges_with_evidence(self.RECORD)]

    def test_lookup_only_holds_bound_subtypes(self):
        assert subtype_disease_ids(self.RECORD) == {
            "Type A": (self.SUB_A, "example disease type A")
        }

    def test_subtype_is_emitted_as_a_disease_node(self):
        nodes = {n.id: n for n in extract_nodes(self.RECORD)}
        assert isinstance(nodes[self.SUB_A], Disease)
        assert nodes[self.SUB_A].name == "example disease type A"

    def test_subtype_is_linked_to_its_parent(self):
        links = [e for e in self._edges() if e.predicate == "biolink:subclass_of"]
        assert [(e.subject, e.object) for e in links] == [(self.SUB_A, self.PARENT)]

    def test_gene_routes_to_subtype_and_falls_back_to_parent(self):
        objects = {
            e.subject: e.object for e in self._edges() if e.subject.startswith("hgnc:")
        }
        assert objects == {
            "hgnc:1": self.SUB_A,  # bound subtype
            "hgnc:2": self.PARENT,  # subtype has no term
            "hgnc:3": self.PARENT,  # no subtype key
            "hgnc:4": self.PARENT,  # key names no subtype
        }

    def test_phenotype_and_biomarker_route_to_subtype(self):
        by_object = {e.object: e.subject for e in self._edges()}
        assert by_object["HP:0001250"] == self.SUB_A
        assert by_object["CHEBI:1"] == self.SUB_A

    def test_subtype_bound_to_parent_term_emits_no_self_loop(self):
        record = {
            "disease_term": {"term": {"id": self.PARENT, "label": "x"}},
            "has_subtypes": [
                {"name": "Same", "subtype_term": {"term": {"id": self.PARENT, "label": "x"}}}
            ],
        }
        edges = [e.association for e in iter_edges_with_evidence(record)]
        assert not [e for e in edges if e.predicate == "biolink:subclass_of"]

    def test_subtypes_sharing_a_term_link_to_the_parent_once(self):
        record = {
            "disease_term": {"term": {"id": self.PARENT, "label": "x"}},
            "has_subtypes": [
                {"name": n, "subtype_term": {"term": {"id": self.SUB_A, "label": "a"}}}
                for n in ("One", "Two")
            ],
        }
        edges = [e.association for e in iter_edges_with_evidence(record)]
        assert len([e for e in edges if e.predicate == "biolink:subclass_of"]) == 1

    def test_subclass_edge_carries_the_subtypes_evidence(self):
        def ev(pmid):
            return {"reference": pmid, "supports": "SUPPORT", "snippet": f"quote {pmid}"}

        record = {
            "disease_term": {"term": {"id": self.PARENT, "label": "x"}},
            "has_subtypes": [
                {
                    "name": "One",
                    "subtype_term": {"term": {"id": self.SUB_A, "label": "a"}},
                    "evidence": [ev("PMID:1")],
                },
                {
                    "name": "Two",
                    "subtype_term": {"term": {"id": self.SUB_A, "label": "a"}},
                    "evidence": [ev("PMID:2")],
                },
            ],
        }
        (link,) = [
            e for e in iter_edges_with_evidence(record)
            if e.association.predicate == "biolink:subclass_of"
        ]
        assert link.association.publications == ["PMID:1", "PMID:2"]
        assert [e["reference"] for e in link.evidence] == ["PMID:1", "PMID:2"]

    def test_subclass_edge_without_evidence_has_no_publications(self):
        (link,) = [
            e for e in iter_edges_with_evidence(self.RECORD)
            if e.association.predicate == "biolink:subclass_of"
        ]
        assert link.association.publications is None
        assert link.evidence is None

    def test_infectious_agent_subtypes_are_not_diseases(self):
        record = {
            "disease_term": {"term": {"id": self.PARENT, "label": "x"}},
            "infectious_agents": [
                {
                    "name": "Agent",
                    "has_subtypes": [
                        {
                            "name": "Strain",
                            "subtype_term": {
                                "term": {"id": "NCBITaxon:1", "label": "root"}
                            },
                        }
                    ],
                }
            ],
        }
        assert subtype_disease_ids(record) == {}
        edges = [e.association for e in iter_edges_with_evidence(record)]
        assert not [e for e in edges if e.predicate == "biolink:subclass_of"]
