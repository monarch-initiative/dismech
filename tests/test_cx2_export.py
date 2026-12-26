"""Regression tests for disorder pathograph CX2 export."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import yaml

from dismech.export import cx2_export
from dismech.export.cx2_export import disorder_to_cx2, load_disorder

# Frozen, cut-down entries; see tests/fixtures/kb/README.md.
FIXTURE_DISORDERS = Path(__file__).parent / "fixtures" / "kb" / "disorders"


def _aspect_map(cx2: list[dict]) -> dict:
    aspects: dict = {}
    for aspect in cx2:
        aspects.update(aspect)
    return aspects


def _nodes_by_name(aspects: dict) -> tuple[dict[str, dict], dict[int, str]]:
    node_map = {node["v"]["name"]: node for node in aspects["nodes"]}
    id_to_name = {node["id"]: node["v"]["name"] for node in aspects["nodes"]}
    return node_map, id_to_name


def _edges_by_endpoints(aspects: dict) -> dict[tuple[str, str], dict]:
    _, id_to_name = _nodes_by_name(aspects)
    return {
        (id_to_name[edge["s"]], id_to_name[edge["t"]]): edge
        for edge in aspects["edges"]
    }


def _write_yaml(path: Path, data: dict) -> None:
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


def test_disorder_to_cx2_preserves_structured_and_legacy_variant_metadata() -> None:
    disorder = {
        "name": "Example Disease",
        "variants": [
            {
                "name": "Regulatory duplication",
                "gene": {"preferred_term": "CFTR"},
                "variant_type": "duplication",
                "type": "tandem enhancer duplication",
                "genomic_contexts": ["intron", "intergenic region"],
            }
        ],
        "genetic": [
            {
                "name": "CFTR",
                "variants": [{"name": "F508del", "type": "inframe_deletion"}],
            }
        ],
    }
    nodes, _ = _nodes_by_name(_aspect_map(disorder_to_cx2(disorder)))

    structured = nodes["Regulatory duplication"]["v"]
    assert structured["variant_type"] == "duplication"
    assert structured["variant_type_detail"] == "tandem enhancer duplication"
    assert structured["genomic_contexts"] == ["intron", "intergenic region"]
    legacy = nodes["F508del"]["v"]
    assert legacy["variant_type"] == "inframe_deletion"
    assert "genomic_contexts" not in legacy
    assert "variant_type_detail" not in legacy


def test_disorder_to_cx2_preserves_mechanism_genetic_context_classifications() -> None:
    disorder = {
        "name": "Regulatory SV disease",
        "pathophysiology": [
            {
                "name": "Silencer deletion",
                "regulatory_category": "GOE",
                "mechanism_confidence": "HYPOTHETICAL",
                "genetic_context": {
                    "variant_type": "deletion",
                    "genomic_contexts": ["intron", "intergenic region"],
                },
                "downstream": [{"target": "Legacy mechanism"}],
            },
            {
                "name": "Legacy mechanism",
                "genetic_context": {"allele_type": "missense"},
            },
        ],
    }
    nodes, _ = _nodes_by_name(_aspect_map(disorder_to_cx2(disorder)))

    mechanism = nodes["Silencer deletion"]["v"]
    assert mechanism["genetic_context_variant_type"] == "deletion"
    assert mechanism["regulatory_category"] == "GOE"
    assert mechanism["mechanism_confidence"] == "HYPOTHETICAL"
    assert mechanism["genetic_context_genomic_contexts"] == [
        "intron",
        "intergenic region",
    ]
    assert "variant_type" not in mechanism
    assert "genetic_context_variant_type" not in nodes["Legacy mechanism"]["v"]


def test_disorder_to_cx2_regulatory_target_is_not_an_altered_gene() -> None:
    target = {"preferred_term": "ID4", "term": {"id": "hgnc:5363", "label": "ID4"}}
    evidence = [{"reference": "PMID:25701871", "supports": "SUPPORT"}]
    disorder = {
        "name": "Regulatory SV disease",
        "variants": [
            {
                "name": "Distal enhancer duplication",
                "regulatory_target_gene": target,
                "evidence": evidence,
            }
        ],
        "genetic": [
            {
                "name": "ID4",
                "gene_term": target,
                "variants": [
                    {
                        "name": "Nested regulatory deletion",
                        "regulatory_target_gene": target,
                        "evidence": evidence,
                    }
                ],
            }
        ],
    }
    aspects = _aspect_map(disorder_to_cx2(disorder))
    nodes, id_to_name = _nodes_by_name(aspects)
    assert len(aspects["edges"]) == 2
    for edge in aspects["edges"]:
        assert id_to_name[edge["t"]] == "ID4"
        assert edge["v"]["predicate"] == "has_regulatory_target"
        assert "PMID:25701871" in edge["v"]["Evidence"]
        assert "inferred" not in edge["v"]
    for name in ("Distal enhancer duplication", "Nested regulatory deletion"):
        attributes = nodes[name]["v"]
        assert attributes["regulatory_target_gene"] == "ID4"
        assert attributes["regulatory_target_gene_id"] == "hgnc:5363"
        assert (
            attributes["regulatory_target_gene_url"]
            == "https://bioregistry.io/hgnc:5363"
        )
        assert "represents" not in attributes


def test_disorder_to_cx2_preserves_both_variant_gene_roles() -> None:
    gene = {"preferred_term": "LMNB1", "term": {"id": "hgnc:6637", "label": "LMNB1"}}
    disorder = {
        "name": "Regulatory SV disease",
        "genetic": [
            {
                "name": "LMNB1",
                "gene_term": gene,
                "variants": [
                    {
                        "name": "Inverted LMNB1 duplication",
                        "gene": gene,
                        "regulatory_target_gene": gene,
                        "variant_type": "duplication",
                        "evidence": [
                            {"reference": "PMID:39910058", "supports": "SUPPORT"}
                        ],
                    }
                ],
            }
        ],
    }
    aspects = _aspect_map(disorder_to_cx2(disorder))
    nodes, id_to_name = _nodes_by_name(aspects)
    edges = {
        edge["v"]["predicate"]: edge["v"]
        for edge in aspects["edges"]
        if id_to_name[edge["s"]] == "Inverted LMNB1 duplication"
        and id_to_name[edge["t"]] == "LMNB1"
    }
    assert set(edges) == {"variant_of", "has_regulatory_target"}
    assert edges["variant_of"]["inference_basis"] == "shared_gene_identifier"
    assert "inferred" not in edges["has_regulatory_target"]
    assert all("PMID:39910058" in edge["Evidence"] for edge in edges.values())
    assert nodes["Inverted LMNB1 duplication"]["v"]["represents"] == "hgnc:6637"
    assert (
        nodes["Inverted LMNB1 duplication"]["v"]["regulatory_target_gene_id"]
        == "hgnc:6637"
    )


def test_disorder_to_cx2_regulatory_target_mechanism_fallback_has_evidence() -> None:
    gene = {"preferred_term": "ID4"}
    disorder = {
        "name": "Regulatory SV disease",
        "variants": [
            {
                "name": "Distal deletion",
                "regulatory_target_gene": gene,
                "evidence": [{"reference": "PMID:25701871", "supports": "SUPPORT"}],
            }
        ],
        "pathophysiology": [{"name": "ID4 dysregulation", "genes": [gene]}],
    }
    aspects = _aspect_map(disorder_to_cx2(disorder))
    edges = _edges_by_endpoints(aspects)
    edge = edges[("Distal deletion", "ID4 dysregulation")]["v"]
    assert edge["predicate"] == "contributes_to"
    assert edge["inferred"] is True
    assert "regulatory target" in edge["description"]
    assert "PMID:25701871" in edge["Evidence"]


def test_disorder_to_cx2_exports_stargardt_with_layout_and_metadata() -> None:
    disorder_path = FIXTURE_DISORDERS / "Stargardt_Disease.yaml"

    cx2 = disorder_to_cx2(
        load_disorder(disorder_path),
        source_path=Path("kb/disorders/Stargardt_Disease.yaml"),
        release_metadata={
            "version": "2026-09-test",
            "author": "DisMech contributors",
            "rights": "BSD-3-Clause",
            "rightsHolder": "Example rights holder",
        },
        source_revision="abc123",
    )
    aspects = _aspect_map(cx2)
    nodes, _ = _nodes_by_name(aspects)
    edges = _edges_by_endpoints(aspects)

    assert isinstance(cx2, list)
    assert "visualProperties" in aspects
    assert "visualEditorProperties" in aspects

    network_attributes = aspects["networkAttributes"][0]
    assert network_attributes["name"] == "Stargardt Disease"
    assert network_attributes["version"] == "2026-09-test"
    assert network_attributes["author"] == "DisMech contributors"
    assert network_attributes["source_revision"] == "abc123"
    assert "Stargardt disease" in network_attributes["disease"]
    assert network_attributes["disease_term_id"] == "MONDO:0019353"
    assert network_attributes["node_count"] == len(aspects["nodes"])
    assert network_attributes["edge_count"] == len(aspects["edges"])
    assert "PMID:" in network_attributes["reference"]
    assert network_attributes["source_file"].endswith(
        "kb/disorders/Stargardt_Disease.yaml"
    )
    assert "photoreceptor cell" in network_attributes["tissue"]
    assert "retinal pigment epithelial cell" in network_attributes["tissue"]
    assert (
        "github.com/monarch-initiative/dismech/blob/abc123/kb/disorders/Stargardt_Disease.yaml"
        in network_attributes["prov:wasDerivedFrom"]
    )

    abca4_node = nodes["ABCA4"]
    assert abca4_node["v"]["type"] == "gene"
    assert abca4_node["v"]["dismech_type"] == "genetic"
    assert abca4_node["v"]["represents"] == "hgnc:34"
    assert abca4_node["v"]["iquery_gene_symbols"] == ["ABCA4"]
    assert "member" not in abca4_node["v"]
    assert "x" in abca4_node and "y" in abca4_node

    mechanism_node = nodes["ABCA4 transporter dysfunction"]
    assert mechanism_node["v"]["type"] == "proteinfamily"
    assert mechanism_node["v"]["dismech_type"] == "pathophysiology"
    assert mechanism_node["v"]["genes"] == ["ABCA4"]
    assert mechanism_node["v"]["member"] == ["ABCA4"]
    assert mechanism_node["v"]["cell_type_ids"] == [
        "CL:0000210",
        "CL:0000573",
        "CL:0000604",
    ]
    assert mechanism_node["v"]["biological_process_ids"] == ["GO:0006869"]
    assert "CL:0000210" in mechanism_node["v"]["cell_type_links"]
    assert "GO:0006869" in mechanism_node["v"]["biological_process_links"]
    assert mechanism_node["v"]["biological_processes"] == ["lipid transport"]

    treatment_edge = edges[
        ("Gene therapy (investigational)", "ABCA4 transporter dysfunction")
    ]
    assert treatment_edge["v"]["predicate"] == "targets"
    assert treatment_edge["v"]["treatment_effect"] == "RESTORES"
    assert treatment_edge["v"]["line_color"] == "#16a34a"
    assert "PMID:39201545" in treatment_edge["v"]["Evidence"]

    genetic_edge = edges[("ABCA4", "ABCA4 transporter dysfunction")]
    assert genetic_edge["v"]["predicate"] == "contributes_to"
    assert genetic_edge["v"]["inferred"] is True
    assert genetic_edge["v"]["inference_basis"] == "shared_gene_identifier"


def test_disorder_to_cx2_skips_modifier_gene_mechanism_edges() -> None:
    disorder = {
        "name": "Example Disease",
        "pathophysiology": [
            {
                "name": "CFTR dysfunction",
                "genes": [
                    {
                        "preferred_term": "CFTR",
                        "term": {"id": "hgnc:1884", "label": "CFTR"},
                    }
                ],
                "downstream": [{"target": "Bronchiectasis"}],
            }
        ],
        "phenotypes": [{"name": "Bronchiectasis"}],
        "genetic": [
            {
                "name": "CFTR",
                "association": "Causative",
                "gene_term": {
                    "preferred_term": "CFTR",
                    "term": {"id": "hgnc:1884", "label": "CFTR"},
                },
            },
            {
                "name": "CFTR modifier locus",
                "relationship_type": "MODIFIER",
                "gene_term": {
                    "preferred_term": "CFTR",
                    "term": {"id": "hgnc:1884", "label": "CFTR"},
                },
            },
        ],
    }

    cx2 = disorder_to_cx2(disorder)
    edges = _edges_by_endpoints(_aspect_map(cx2))

    assert ("CFTR", "CFTR dysfunction") in edges
    assert ("CFTR modifier locus", "CFTR dysfunction") not in edges


def test_disorder_to_cx2_exports_crohn_model_edges() -> None:
    disorder_path = FIXTURE_DISORDERS / "Crohn_Disease.yaml"

    cx2 = disorder_to_cx2(
        load_disorder(disorder_path),
        source_path=disorder_path,
    )
    aspects = _aspect_map(cx2)
    edges = _edges_by_endpoints(aspects)

    model_edge = edges[
        (
            "PSC-derived intestinal organoid-macrophage coculture model",
            "Dysregulated Immune Response",
        )
    ]
    assert model_edge["v"]["predicate"] == "models"
    assert model_edge["v"]["line_style"] == "dashed"
    assert "PMID:39701210" in model_edge["v"]["Evidence"]


def test_disorder_to_cx2_exports_animal_model_edges() -> None:
    """Animal models must reach cx2 as real nodes carrying their link detail.

    Regression guard for review feedback on #8217: the cx2 `add_detail` block
    for animal models was unreachable while `animal_models` produced no graph
    nodes or `models` edges, so edge detail had nothing to attach to.
    """
    disorder_path = FIXTURE_DISORDERS / "Amyotrophic_Lateral_Sclerosis.yaml"

    cx2 = disorder_to_cx2(
        load_disorder(disorder_path),
        source_path=disorder_path,
    )
    aspects = _aspect_map(cx2)
    node_map, _ = _nodes_by_name(aspects)
    edges = _edges_by_endpoints(aspects)

    canine = "Canine degenerative myelopathy (SOD1 E40K homozygous dog)"
    assert canine in node_map

    model_edge = edges[(canine, "Motor Neuron Degeneration")]
    assert model_edge["v"]["predicate"] == "models"
    assert "PMID:19188595" in model_edge["v"]["Evidence"]
    # The caveat slots must reach cx2, not stay HTML-only.
    assert model_edge["v"]["relationship"] == "RECAPITULATES"
    assert model_edge["v"]["fidelity"] == "MODERATE"
    assert "E40K is not among the SOD1 alleles" in model_edge["v"]["limitations"]

    # The equine model links two different nodes, which is the case that makes
    # per-link (rather than per-model) detail necessary -- and the two links
    # carry different relationships, so they must not share a predicate.
    equine = "Equine motor neuron disease (vitamin E-deficient horse)"
    degeneration = edges[(equine, "Motor Neuron Degeneration")]["v"]
    assert degeneration["predicate"] == "partially_models"
    assert degeneration["relationship"] == "PARTIALLY_RECAPITULATES"
    # Asserted on the NON-default predicate deliberately. `description` and
    # `Evidence` come only from the (source, target, predicate) detail lookup,
    # with no edge-payload fallback, so a mismatch between the registered key
    # and the mapped predicate silently drops both -- and would pass a test
    # that checked the `models` edge alone.
    assert degeneration["description"]
    assert "PMID:2209016" in degeneration["Evidence"]
    assert edges[(equine, "Oxidative Stress")]["v"]["predicate"] == "models"

    # Nodes the models point at advertise them back.
    assert canine in node_map["Motor Neuron Degeneration"]["v"]["linked_animal_models"]
    assert node_map[canine]["v"]["type_label"] == "Animal Model"


def test_disorder_to_cx2_exports_event_location_links() -> None:
    disorder = {
        "name": "Example Leukemia",
        "pathophysiology": [
            {
                "name": "Promyelocyte Compartment Expansion",
                "downstream": [{"target": "Coagulopathy"}],
                "cell_types": [
                    {
                        "preferred_term": "promyelocyte",
                        "term": {"id": "CL:0000836", "label": "promyelocyte"},
                    }
                ],
                "locations": [
                    {
                        "preferred_term": "bone marrow",
                        "term": {"id": "UBERON:0002371", "label": "bone marrow"},
                    }
                ],
            },
            {"name": "Coagulopathy"},
        ],
    }
    aspects = _aspect_map(disorder_to_cx2(disorder))
    nodes, _ = _nodes_by_name(aspects)

    event_node = nodes["Promyelocyte Compartment Expansion"]
    assert event_node["v"]["location_ids"] == ["UBERON:0002371"]
    assert "UBERON:0002371" in event_node["v"]["location_links"]
    assert event_node["v"]["cell_type_ids"] == ["CL:0000836"]
    assert "CL:0000836" in event_node["v"]["cell_type_links"]


def test_disorder_to_cx2_uses_top_level_references_for_network_header(
    tmp_path: Path,
) -> None:
    # Use a small synthetic disorder with a fixed top-level `references` list
    # rather than depending on the live, frequently-edited SMA KB file, whose
    # reference ordering (and the exporter's limit=3 window) is not stable
    # across curation edits (see issue #5074). This keeps the test asserting
    # the intended behavior — top-level `references` populate the NDEx network
    # header — without coupling to any single KB file's reference order.
    disorder_path = tmp_path / "Synthetic_Reference_Header.yaml"
    _write_yaml(
        disorder_path,
        {
            "name": "Synthetic Reference Header Disorder",
            "references": [
                {
                    "reference": "PMID:29290580",
                    "title": "Top-level PMID reference",
                },
                {
                    "reference": "DOI:10.1007/s00415-024-12724-3",
                    "title": "Cytoskeleton dysfunction of motor neuron",
                },
                {
                    "reference": "DOI:10.1016/j.ejpn.2024.06.001",
                    "title": "Third top-level reference within the limit=3 window",
                },
            ],
            # A minimal causal edge so the pathograph has at least one edge to
            # export. The evidence-only reference must NOT appear in the header,
            # because the three top-level references already fill the limit.
            "pathophysiology": [
                {
                    "name": "Upstream Process",
                    "downstream": [{"target": "Downstream Process"}],
                    "evidence": [
                        {
                            "reference": "PMID:99999999",
                            "reference_title": "Evidence-only reference",
                            "supports": "SUPPORT",
                            "snippet": "irrelevant",
                        }
                    ],
                },
                {"name": "Downstream Process"},
            ],
        },
    )

    cx2 = disorder_to_cx2(
        load_disorder(disorder_path),
        source_path=disorder_path,
    )
    aspects = _aspect_map(cx2)

    reference_html = aspects["networkAttributes"][0]["reference"]
    # Top-level references (both PMID and DOI CURIEs) populate the header...
    assert "PMID:29290580" in reference_html
    assert "DOI:10.1007/s00415-024-12724-3" in reference_html
    assert "Cytoskeleton dysfunction of motor neuron" in reference_html
    assert "DOI:10.1016/j.ejpn.2024.06.001" in reference_html
    # ...and the evidence-only reference is excluded once the top-level
    # references have filled the limit=3 window.
    assert "PMID:99999999" not in reference_html


def test_cx2_export_cli_writes_json_file(tmp_path: Path) -> None:
    disorder_path = FIXTURE_DISORDERS / "Stargardt_Disease.yaml"
    output_path = tmp_path / "stargardt.cx2.json"

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "dismech.export.cx2_export",
            str(disorder_path),
            "-o",
            str(output_path),
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert output_path.exists()

    aspects = _aspect_map(json.loads(output_path.read_text()))
    assert aspects["networkAttributes"][0]["name"] == "Stargardt Disease"


def test_cx2_export_cli_can_skip_empty_pathograph(tmp_path: Path) -> None:
    disorder_path = tmp_path / "Empty_Disorder.yaml"
    output_path = tmp_path / "empty.cx2.json"
    _write_yaml(disorder_path, {"name": "Empty Disorder"})

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "dismech.export.cx2_export",
            str(disorder_path),
            "-o",
            str(output_path),
            "--skip-empty",
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert "Skipping" in result.stdout
    assert not output_path.exists()


def test_upload_cx2_to_ndex_tolerates_index_level_failure(monkeypatch) -> None:
    class FakeNdex2:
        def __init__(self, *, host=None, username=None, password=None, **kwargs):
            self.host = host
            self.username = username
            self.password = password

        def save_new_cx2_network(self, cx2, visibility=None):
            assert visibility == "PUBLIC"
            return "https://test.ndexbio.org/v3/networks/1234-uuid"

        def set_network_system_properties(self, network_id, properties):
            assert network_id == "1234-uuid"
            assert properties == {"index_level": "META"}
            raise RuntimeError("500 test server error")

    monkeypatch.setattr(cx2_export, "Ndex2", FakeNdex2)

    url = cx2_export.upload_cx2_to_ndex(
        [{"CXVersion": "2.0"}],
        host="test.ndexbio.org",
        username="monarch-agent",
        password="secret",
        visibility="PUBLIC",
    )

    assert url == "https://test.ndexbio.org/viewer/networks/1234-uuid"


def test_upload_cx2_to_ndex_replaces_existing_networks_by_name(monkeypatch) -> None:
    calls: dict[str, list] = {
        "updated": [],
        "deleted": [],
        "visibility": [],
    }

    class FakeNdex2:
        def __init__(self, *, host=None, username=None, password=None, **kwargs):
            self.host = host
            self.username = username
            self.password = password

        def get_user_network_summaries(self, username, offset=0, limit=1000):
            assert username == "monarch-agent"
            assert offset == 0
            return [
                {
                    "externalId": "older-uuid",
                    "name": "Stargardt Disease",
                    "modificationTime": 10,
                },
                {
                    "externalId": "newer-uuid",
                    "name": "Stargardt Disease",
                    "modificationTime": 20,
                },
                {
                    "externalId": "other-uuid",
                    "name": "Other Network",
                    "modificationTime": 30,
                },
            ]

        def update_cx2_network(self, cx_stream, network_id):
            calls["updated"].append((network_id, cx_stream.read().decode("utf-8")))

        def make_network_public(self, network_id):
            calls["visibility"].append(("PUBLIC", network_id))

        def delete_network(self, network_id):
            calls["deleted"].append(network_id)

        def set_network_system_properties(self, network_id, properties):
            assert network_id == "newer-uuid"
            assert properties == {"index_level": "META"}

    monkeypatch.setattr(cx2_export, "Ndex2", FakeNdex2)

    url = cx2_export.upload_cx2_to_ndex(
        [{"CXVersion": "2.0"}],
        network_name="Stargardt Disease",
        host="test.ndexbio.org",
        username="monarch-agent",
        password="secret",
        visibility="PUBLIC",
        replace_existing=True,
    )

    assert calls["updated"] == [("newer-uuid", '[{"CXVersion": "2.0"}]')]
    assert calls["deleted"] == ["older-uuid"]
    assert calls["visibility"] == [("PUBLIC", "newer-uuid")]
    assert url == "https://test.ndexbio.org/viewer/networks/newer-uuid"


def test_disorder_to_cx2_styles_environmental_edges() -> None:
    """Environmental edges get their own styling, including INDIRECT dashing."""
    disorder = {
        "name": "Example Disease",
        "pathophysiology": [
            {"name": "Airway Inflammation"},
            {"name": "Allergic Sensitization"},
            {"name": "Remote Mechanism"},
        ],
        "environmental": [
            {
                "name": "Tobacco smoke exposure",
                "influences_mechanisms": [
                    {
                        "target": "Airway Inflammation",
                        "environmental_effect": "EXACERBATES",
                        "causal_link_type": "DIRECT",
                    }
                ],
            },
            {
                "name": "Early-life farm microbial exposure",
                "influences_mechanisms": [
                    {
                        "target": "Allergic Sensitization",
                        "environmental_effect": "PROTECTS_AGAINST",
                    }
                ],
            },
            {
                "name": "Ambient particulate exposure",
                "influences_mechanisms": [
                    {
                        "target": "Remote Mechanism",
                        "environmental_effect": "TRIGGERS",
                        "causal_link_type": "INDIRECT_KNOWN_INTERMEDIATES",
                    }
                ],
            },
        ],
    }

    edges = _edges_by_endpoints(_aspect_map(disorder_to_cx2(disorder)))

    direct = edges[("Tobacco smoke exposure", "Airway Inflammation")]["v"]
    assert direct["predicate"] == "exacerbates"
    assert direct["line_style"] == "solid"

    # A protective exposure must not carry a causal arrowhead.
    protective = edges[
        ("Early-life farm microbial exposure", "Allergic Sensitization")
    ]["v"]
    assert protective["predicate"] == "protects_against"
    assert protective["target_arrow_shape"] == "tee"
    assert protective["line_style"] == "dashed"

    # INDIRECT dashing must reach environmental predicates, not just causes/leads_to.
    indirect = edges[("Ambient particulate exposure", "Remote Mechanism")]["v"]
    assert indirect["predicate"] == "triggers"
    assert indirect["line_style"] == "dashed"
