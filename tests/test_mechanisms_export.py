"""Tests for the mechanism browser data exporter (issue #21191)."""

import json
from pathlib import Path

import pytest
import yaml

from dismech.export import mechanisms_export
from dismech.export.mechanisms_export import (
    MODEL_GROUPS,
    RELATIONSHIPS,
    SCALES,
    MechanismsExporter,
    anchor_slug,
    browser_anchor_slug,
    clip,
    linked_pages,
)
from dismech.render import _make_anchor_id

MODULE = {
    "name": "Conserved Fibrotic Response Module",
    "category": "Module",
    "description": "A conserved fibrotic response.",
    "module_categories": ["IMMUNOLOGY"],
    "experimental_models": [
        {
            "name": "Scar-in-a-Jar assay",
            "modeled_mechanisms": [
                {"target": "Matrix Deposition", "relationship": "RECAPITULATES"}
            ],
        }
    ],
    "pathophysiology": [
        {
            "name": "Mesenchymal Cell Activation",
            "description": "Fibroblasts activate.",
            "biological_scale": "CELLULAR",
            "cell_types": [
                {
                    "preferred_term": "fibroblast",
                    "term": {"id": "CL:0000057", "label": "fibroblast"},
                }
            ],
        },
        {"name": "Matrix Deposition", "description": "Collagen is laid down."},
    ],
}

COLLECTION = {
    "name": "Hallmarks of Scarring",
    "module_members": [{"module": "fibrotic_response"}],
}

TGFB = {
    "id": "GO:0007179",
    "label": "transforming growth factor beta receptor signaling pathway",
}


def _disorder(name: str, nodes: list[dict], **sections: list[dict]) -> dict:
    return {"name": name, "pathophysiology": nodes, **sections}


LIVER = _disorder(
    "Liver Cirrhosis",
    [
        {
            "name": "Hepatic Stellate Cell Activation",
            "biological_scale": "CELLULAR",
            "conforms_to": "fibrotic_response#Mesenchymal Cell Activation",
            "biological_processes": [
                {
                    "preferred_term": "TGF-beta Receptor Signaling",
                    "term": TGFB,
                    "modifier": "INCREASED",
                },
                # The same term a second time must not file the node twice.
                {
                    "preferred_term": "TGF-beta again",
                    "term": TGFB,
                    "modifier": "DECREASED",
                },
            ],
            "cell_types": [
                {
                    "preferred_term": "Hepatic Stellate Cell",
                    "term": {"id": "CL:0000632", "label": "hepatic stellate cell"},
                }
            ],
            # Anatomy and genes are not mechanisms and are left out.
            "locations": [
                {
                    "preferred_term": "liver",
                    "term": {"id": "UBERON:0002107", "label": "liver"},
                }
            ],
            "genes": [
                {
                    "preferred_term": "TGFB1",
                    "term": {"id": "hgnc:11766", "label": "TGFB1"},
                }
            ],
        },
        {
            "name": "Portal Hypertension",
            "description": "Pressure rises in the portal vein.",
        },
    ],
    animal_models=[
        {
            # No name: the label falls back to genotype and species.
            "species": "Mouse",
            "genotype": "Mdr2-/-",
            "modeled_mechanisms": [
                {
                    "target": "Hepatic Stellate Cell Activation",
                    "relationship": "PARTIALLY_RECAPITULATES",
                },
                # The same pair twice is one link.
                {"target": "Hepatic Stellate Cell Activation"},
                {"target": "Portal Hypertension", "relationship": "MEASURES"},
            ],
        },
        # A model whose only link names no node of this entry is not written.
        {"name": "Orphan rat", "modeled_mechanisms": [{"target": "No Such Node"}]},
    ],
    computational_models=[
        {
            "name": "Fibrosis ODE model",
            "modeled_mechanisms": [{"target": "Hepatic Stellate Cell Activation"}],
        }
    ],
    discussions=[
        {
            "proposed_experiments": [
                {
                    # Proposed, never run: not a model of anything yet.
                    "model_systems": [
                        {
                            "name": "Proposed organoid",
                            "modeled_mechanisms": [{"target": "Portal Hypertension"}],
                        }
                    ]
                }
            ]
        }
    ],
)

SCLERODERMA = _disorder(
    "Systemic Sclerosis",
    [
        {
            "name": "Dermal Fibroblast Activation",
            # The list form, with one reference that names no module node.
            "conforms_to": [
                "fibrotic_response#Mesenchymal Cell Activation",
                "fibrotic_response#No Such Node",
            ],
            "biological_processes": [
                {"preferred_term": "TGF-beta signalling", "term": TGFB}
            ],
        }
    ],
)


@pytest.fixture
def payload(tmp_path: Path) -> dict:
    kb = tmp_path / "kb"
    files = {
        "modules/fibrotic_response.yaml": MODULE,
        "module_collections/Hallmarks_of_Scarring.yaml": COLLECTION,
        "disorders/Liver_Cirrhosis.yaml": LIVER,
        "disorders/Systemic_Sclerosis.yaml": SCLERODERMA,
        # A history file beside an entry is not an entry.
        "disorders/Liver_Cirrhosis.history.yaml": {"name": "Not A Disease"},
    }
    for relative, content in files.items():
        path = kb / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(yaml.safe_dump(content), encoding="utf-8")
    output = tmp_path / "data.js"
    assert mechanisms_export.main(["--kb", str(kb), "--output", str(output)]) == 0
    text = output.read_text(encoding="utf-8")
    assert text.rstrip().endswith(
        "window.dispatchEvent(new Event('mechanismDataReady'));"
    )
    return json.loads(text[text.index("{") : text.rindex("};") + 1])


def _by_id(payload: dict) -> dict[str, dict]:
    return {record["id"]: record for record in payload["mechanisms"]}


def _instances(payload: dict, record_id: str) -> list[tuple[str, str]]:
    """``(disease, node)`` for each disease node filed under one module node."""
    rows = []
    for node_index in _by_id(payload)[record_id]["inst"]:
        disease_index, node_name, *_ = payload["nodes"][node_index]
        rows.append((payload["diseases"][disease_index][0], node_name))
    return rows


def test_anchor_slug_matches_the_renderer() -> None:
    """A deep link must land on the anchor the page renderer emits."""
    for name in (
        "Hepatic Stellate Cell Activation",
        "NF-κB / IKK Signalling",
        "Straße",
        "!!!",
    ):
        assert f"pathophysiology-{anchor_slug(name)}" == _make_anchor_id(
            "pathophysiology", name
        )


def test_anchor_is_written_out_only_where_the_browser_would_get_it_wrong() -> None:
    assert anchor_slug("Airway Remodeling") == browser_anchor_slug("Airway Remodeling")
    assert anchor_slug("Straße") != browser_anchor_slug("Straße")


def test_clip_cuts_at_a_word_boundary() -> None:
    assert clip("short text") == "short text"
    assert clip("one two three four", limit=9) == "one two…"
    assert clip("  folded\n  scalar  ") == "folded scalar"


def test_a_module_node_lists_the_disease_nodes_that_conform_to_it(
    payload: dict,
) -> None:
    assert _instances(payload, "fibrotic_response#Mesenchymal Cell Activation") == [
        ("Liver Cirrhosis", "Hepatic Stellate Cell Activation"),
        ("Systemic Sclerosis", "Dermal Fibroblast Activation"),
    ]
    # A module node nobody conforms to is still a record.
    assert _instances(payload, "fibrotic_response#Matrix Deposition") == []


def test_only_modules_and_module_nodes_are_records(payload: dict) -> None:
    """Ontology terms, anatomy and genes are annotations, not results."""
    assert sorted(_by_id(payload)) == [
        "fibrotic_response",
        "fibrotic_response#Matrix Deposition",
        "fibrotic_response#Mesenchymal Cell Activation",
    ]


def test_a_module_records_its_node_chain_and_where_it_is_filed(payload: dict) -> None:
    records = _by_id(payload)
    module = records["fibrotic_response"]
    assert module["nodes"] == [
        "fibrotic_response#Mesenchymal Cell Activation",
        "fibrotic_response#Matrix Deposition",
    ]
    assert module["cats"] == ["IMMUNOLOGY"]
    assert module["colls"] == ["Hallmarks of Scarring"]
    assert "inst" not in module
    node = records["fibrotic_response#Mesenchymal Cell Activation"]
    assert node["module_name"] == MODULE["name"]
    assert SCALES[node["scale"]] == "CELLULAR"


def test_every_disease_node_is_written_linked_or_not(payload: dict) -> None:
    partial = RELATIONSHIPS.index("PARTIALLY_RECAPITULATES")
    measures = RELATIONSHIPS.index("MEASURES")
    assert payload["nodes"] == [
        [
            0,
            "Hepatic Stellate Cell Activation",
            SCALES.index("CELLULAR"),
            "",
            [[1, partial], [2, 0]],
        ],
        [
            0,
            "Portal Hypertension",
            0,
            "Pressure rises in the portal vein.",
            [[1, measures]],
        ],
        [1, "Dermal Fibroblast Activation", 0, "", []],
    ]
    assert payload["diseases"] == [
        ["Liver Cirrhosis", "Liver_Cirrhosis"],
        ["Systemic Sclerosis", "Systemic_Sclerosis"],
    ]


def test_models_are_listed_once_with_their_group_and_owner(payload: dict) -> None:
    animal, in_vitro, computational = (MODEL_GROUPS.index(g) for g in MODEL_GROUPS)
    assert payload["model_groups"] == ["animal", "in_vitro", "computational"]
    assert payload["models"] == [
        [in_vitro, "Scar-in-a-Jar assay", "fibrotic_response"],
        [animal, "Mdr2-/- Mouse", 0],
        [computational, "Fibrosis ODE model", 0],
    ]
    node = _by_id(payload)["fibrotic_response#Matrix Deposition"]
    assert node["models"] == [[0, RELATIONSHIPS.index("RECAPITULATES")]]
    assert (
        "models" not in _by_id(payload)["fibrotic_response#Mesenchymal Cell Activation"]
    )
    assert payload["metrics"]["models_total"] == 3
    assert payload["metrics"]["model_links_total"] == 4


def test_a_disease_node_description_is_clipped_shorter(tmp_path: Path) -> None:
    kb = tmp_path / "kb"
    (kb / "disorders").mkdir(parents=True)
    entry = _disorder("Wordy", [{"name": "Node", "description": "word " * 200}])
    (kb / "disorders" / "Wordy.yaml").write_text(yaml.safe_dump(entry))
    payload = MechanismsExporter().build([kb / "disorders" / "Wordy.yaml"], [], [])
    description = payload["nodes"][0][3]
    assert description.endswith("…")
    assert len(description) <= mechanisms_export.MAX_NODE_DESCRIPTION_CHARS


def test_metrics_count_nodes_and_module_links(payload: dict) -> None:
    metrics = payload["metrics"]
    assert metrics["diseases_total"] == 2
    assert metrics["diseases_indexed"] == 2
    assert metrics["nodes_total"] == 3
    assert metrics["nodes_with_module_node"] == 2
    assert metrics["unresolved_conforms_to"] == 1
    assert metrics["by_kind"] == {"module": 1, "module_node": 2, "disease_node": 3}


def test_linked_pages_names_every_disorder_and_module_page(payload: dict) -> None:
    assert linked_pages(payload) == [
        "pages/disorders/Liver_Cirrhosis.html",
        "pages/disorders/Systemic_Sclerosis.html",
        "pages/modules/fibrotic_response.html",
    ]


def test_output_is_deterministic(tmp_path: Path) -> None:
    """Two builds over the same KB write the same bytes, so the page build diffs cleanly."""
    kb = tmp_path / "kb"
    (kb / "disorders").mkdir(parents=True)
    (kb / "modules").mkdir()
    (kb / "disorders" / "Liver_Cirrhosis.yaml").write_text(yaml.safe_dump(LIVER))
    (kb / "modules" / "fibrotic_response.yaml").write_text(yaml.safe_dump(MODULE))
    outputs = []
    for name in ("a.js", "b.js"):
        MechanismsExporter().export_to_js(
            sorted((kb / "disorders").glob("*.yaml")),
            sorted((kb / "modules").glob("*.yaml")),
            [],
            tmp_path / name,
        )
        outputs.append((tmp_path / name).read_bytes())
    assert outputs[0] == outputs[1]
