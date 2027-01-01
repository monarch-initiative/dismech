"""Tests for ARO (Antibiotic Resistance Ontology) resistance mechanisms on pathophysiology nodes."""

from pathlib import Path

import yaml
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml_runtime.utils.schemaview import SchemaView

from dismech.term_tooltips import ONTOLOGY_NAMES, TERM_ROLES, term_tooltip

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "src" / "dismech" / "schema" / "dismech.yaml"
OAK_CONFIG_PATH = ROOT / "conf" / "oak_config.yaml"


def _validate_disease_doc(data: dict) -> list[str]:
    validator = Validator(
        SCHEMA_PATH,
        validation_plugins=[JsonschemaValidationPlugin(closed=True)],
    )
    report = validator.validate(data, target_class="Disease")
    return [r.message for r in report.results if r.severity.name == "ERROR"]


def test_aro_configured_in_oak_and_schema() -> None:
    oak_cfg = yaml.safe_load(OAK_CONFIG_PATH.read_text(encoding="utf-8"))
    assert oak_cfg["ontology_adapters"].get("ARO") == "ols:aro"

    sv = SchemaView(str(SCHEMA_PATH))
    assert (
        sv.schema.prefixes["ARO"].prefix_reference
        == "http://purl.obolibrary.org/obo/ARO_"
    )
    enum = sv.get_enum("AntibioticResistanceMechanismTerm")
    assert enum is not None
    assert list(enum.reachable_from.source_nodes) == ["ARO:1000002"]

    desc = sv.get_class("AntibioticResistanceMechanismDescriptor")
    assert desc is not None
    assert desc.is_a == "Descriptor"

    slots = {slot.name for slot in sv.class_induced_slots("Pathophysiology")}
    assert "resistance_mechanisms" in slots


def test_pathophysiology_accepts_resistance_mechanisms() -> None:
    doc = {
        "name": "Example Bacterial Infection",
        "pathophysiology": [
            {
                "name": "Acquired Resistance",
                "resistance_mechanisms": [
                    {
                        "preferred_term": "antibiotic inactivation",
                        "term": {
                            "id": "ARO:0001004",
                            "label": "antibiotic inactivation",
                        },
                    }
                ],
            }
        ],
    }
    assert _validate_disease_doc(doc) == []


def test_resistance_mechanism_tooltip() -> None:
    assert "ARO" in ONTOLOGY_NAMES
    assert "pathophysiology.resistance_mechanisms" in TERM_ROLES
    tip = term_tooltip(
        {
            "preferred_term": "antibiotic efflux",
            "term": {"id": "ARO:0010000", "label": "antibiotic efflux"},
        },
        "pathophysiology.resistance_mechanisms",
    )
    assert "Antibiotic Resistance Ontology (ARO)" in tip
