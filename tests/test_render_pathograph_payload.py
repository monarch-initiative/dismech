"""Regression tests for rendered pathograph payloads."""

import json
import re
from collections import defaultdict, deque
from pathlib import Path

import pytest
import yaml

from dismech.render import _build_hierarchy_path, render_disorder

# Frozen, cut-down entries; see tests/fixtures/kb/README.md.
FIXTURE_DISORDERS = Path(__file__).parent / "fixtures" / "kb" / "disorders"


def _extract_graph_data(html: str) -> dict:
    """Extract the embedded graphData payload from a rendered disorder page."""
    match = re.search(r"var graphData = JSON\.parse\((\".*?\")\);", html, re.DOTALL)
    assert match is not None, "Rendered HTML did not include graphData payload"
    return json.loads(json.loads(match.group(1)))


def _visible_text(html: str) -> str:
    """Strip tooltip content so assertions see only what the page displays.

    Ontology term pills carry a plain-language tooltip (issue #8310) that spells
    the annotation out, CURIE and all. It is revealed only on hover or focus
    (issue #8355), so guards against a CURIE appearing in the body must not trip
    over it. The text lives in a `.pill-tip` element rather than a `title`
    attribute; both forms are dropped here so the helper keeps working either way.
    """
    without_tips = re.sub(
        r'<span class="pill-tip".*?</span>', "", html, flags=re.DOTALL
    )
    return re.sub(r'\stitle="[^"]*"', "", without_tips)


def _connected_component_count(graph_data: dict) -> int:
    """Return the number of connected components in an undirected view of the graph."""
    adjacency: dict[str, set[str]] = defaultdict(set)
    nodes = {node["id"] for node in graph_data.get("nodes", [])}

    for edge in graph_data.get("edges", []):
        source = edge["source"]
        target = edge["target"]
        adjacency[source].add(target)
        adjacency[target].add(source)
        nodes.add(source)
        nodes.add(target)

    remaining = set(nodes)
    components = 0
    while remaining:
        components += 1
        start = remaining.pop()
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in adjacency[node]:
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    queue.append(neighbor)
    return components


def test_hierarchy_path_returns_empty_when_adapter_lookup_fails() -> None:
    """Optional mapping breadcrumbs should not make rendering depend on a
    healthy local OAK SQLite cache."""

    class BrokenAdapter:
        def hierarchical_parents(self, _term_id: str):
            raise RuntimeError("database disk image is malformed")

    assert _build_hierarchy_path(BrokenAdapter(), "NCIT:C9120", "NCIT:C7057") == []


def test_rendered_crohn_pathograph_payload_is_connected(tmp_path: Path) -> None:
    """Crohn's rendered graph payload should remain a single connected graph."""
    disorder_path = FIXTURE_DISORDERS / "Crohn_Disease.yaml"
    output_path = tmp_path / "pages" / "disorders" / "Crohn_Disease.html"

    render_disorder(disorder_path, output_path=output_path)
    graph_data = _extract_graph_data(output_path.read_text())
    edges = {(edge["source"], edge["target"]) for edge in graph_data["edges"]}

    assert (
        "Dysregulated Immune Response",
        "Intestinal Inflammation and Epithelial Injury",
    ) in edges
    assert (
        "Antimicrobial Defense Deficiency",
        "Intestinal Barrier Dysfunction",
    ) in edges
    assert (
        "Intestinal Barrier Dysfunction",
        "Dysregulated Immune Response",
    ) in edges
    assert (
        "Intestinal Inflammation and Epithelial Injury",
        "Diarrhea",
    ) in edges
    assert (
        "TL1A-Mediated T Cell Activation",
        "Dysregulated Immune Response",
    ) in edges
    assert (
        "Dysregulated Immune Response",
        "Diarrhea",
    ) not in edges
    assert _connected_component_count(graph_data) == 1


def test_rendered_crohn_pathograph_payload_includes_experimental_model_nodes(
    tmp_path: Path,
) -> None:
    """Crohn's page should include explicit experimental model nodes and links."""
    disorder_path = FIXTURE_DISORDERS / "Crohn_Disease.yaml"
    output_path = tmp_path / "pages" / "disorders" / "Crohn_Disease.html"

    render_disorder(disorder_path, output_path=output_path)
    graph_data = _extract_graph_data(output_path.read_text())

    node_types = {node["id"]: node["node_type"] for node in graph_data["nodes"]}
    edges = {(edge["source"], edge["target"]) for edge in graph_data["edges"]}

    assert (
        "Primary human small-intestinal monolayer barrier model",
        "Intestinal Barrier Dysfunction",
    ) in edges
    assert (
        "PSC-derived intestinal organoid-macrophage coculture model",
        "Dysregulated Immune Response",
    ) in edges
    assert (
        node_types["Primary human small-intestinal monolayer barrier model"]
        == "experimental_model"
    )


def test_rendered_stargardt_pathograph_payload_includes_treatments_and_genetics(
    tmp_path: Path,
) -> None:
    """Stargardt's page should surface linked treatment and genetics content."""
    disorder_path = FIXTURE_DISORDERS / "Stargardt_Disease.yaml"
    output_path = tmp_path / "pages" / "disorders" / "Stargardt_Disease.html"

    render_disorder(disorder_path, output_path=output_path)
    html = output_path.read_text()
    graph_data = _extract_graph_data(html)
    node_types = {node["id"]: node["node_type"] for node in graph_data["nodes"]}
    edges = {(edge["source"], edge["target"]) for edge in graph_data["edges"]}

    assert ("ABCA4", "ABCA4 transporter dysfunction") in edges
    assert ("Gene therapy (investigational)", "ABCA4 transporter dysfunction") in edges
    assert ("Low vision rehabilitation", "Reduced visual acuity") in edges
    assert node_types["ABCA4"] == "genetic"
    assert node_types["Gene therapy (investigational)"] == "treatment"
    assert 'href="#pathograph"' in html
    assert html.count('id="pathograph"') == 1
    assert '<a class="page-index-thumbnail" href="#pathograph"' in html
    assert f">Pathograph {len(graph_data['nodes'])}</a>" in html


def test_rendered_aip_page_shows_structured_genetic_fields(tmp_path: Path) -> None:
    disorder_path = FIXTURE_DISORDERS / "AIP-related_pituitary_adenoma_predisposition.yaml"
    output_path = (
        tmp_path
        / "pages"
        / "disorders"
        / "AIP-related_pituitary_adenoma_predisposition.html"
    )

    render_disorder(disorder_path, output_path=output_path)
    html = output_path.read_text()
    graph_data = _extract_graph_data(html)
    node_meta = {node["id"]: node.get("meta", {}) for node in graph_data["nodes"]}

    assert "Gene: AIP" in html
    assert "curie-chip-hgnc" in html
    assert ">hgnc:358</a>" in html
    assert "(hgnc:358)" not in _visible_text(html)
    assert ">link</a>" not in html
    assert "relationship_type: SUSCEPTIBILITY" in html
    assert "variant_origin: GERMLINE_AND_SOMATIC" in html
    assert "variant_origin: SOMATIC" in html
    assert "allelic_hit_role: SECOND_HIT" in html
    assert "allelic_event: DELETION" in html
    assert "allelic_event: LOSS_OF_HETEROZYGOSITY" in html
    assert "functional_impact_category: LOSS_OF_FUNCTION" in html
    assert "Reduced AIP-AHR co-chaperone binding function" in html
    assert ">hgnc:348</a>" in html
    assert "AHR-dependent transcriptional response" in html
    assert "Dysregulated AHR target-gene transcriptional response" in html
    assert "Impaired AHR transcriptional response in AIP-mutant cells" not in html
    assert "ligand-dependent growth hormone secretion" in html
    assert "Disrupted AIP-dependent PDE4A cAMP-phosphodiesterase module" in html
    assert "AIP binding to phosphodiesterase enzyme" in html
    assert "PDE4A cAMP-specific phosphodiesterase activity" in html
    assert ">GO:0004115</a>" in html
    assert "gap_aip_ahr_branch_tumor_growth_causality" in html
    assert node_meta["AIP"]["gene_terms"] == [{"label": "AIP", "id": "hgnc:358"}]
    assert node_meta["AIP"]["relationship_type"] == "SUSCEPTIBILITY"
    assert node_meta["AIP"]["variant_origin"] == "GERMLINE_AND_SOMATIC"
    assert node_meta["Somatic second-hit AIP inactivation"]["gene_terms"] == [
        {"label": "AIP", "id": "hgnc:358", "modifier": "ABSENT"}
    ]
    assert node_meta["Somatic second-hit AIP inactivation"]["genetic_context"] == {
        "variant_origin": "SOMATIC",
        "allelic_hit_role": "SECOND_HIT",
        "functional_impact_category": "LOSS_OF_FUNCTION",
        "description": (
            "Acquired loss of the remaining wild-type AIP allele in tumor tissue "
            "completes the second hit."
        ),
        "allelic_events": ["DELETION", "LOSS_OF_HETEROZYGOSITY"],
        "gene_terms": [{"label": "AIP", "id": "hgnc:358"}],
    }
    assert node_meta["Reduced AIP-AHR co-chaperone binding function"]["gene_terms"] == [
        {"label": "AIP", "id": "hgnc:358"},
        {"label": "AHR", "id": "hgnc:348"},
    ]
    assert node_meta["Dysregulated AHR target-gene transcriptional response"][
        "gene_terms"
    ] == [{"label": "AHR", "id": "hgnc:348"}]
    assert node_meta["Disrupted AIP-dependent PDE4A cAMP-phosphodiesterase module"][
        "gene_terms"
    ] == [
        {"label": "AIP", "id": "hgnc:358"},
        {"label": "PDE4A", "id": "hgnc:8780"},
    ]
    assert (
        "AIP binding to phosphodiesterase enzyme"
        in node_meta["Disrupted AIP-dependent PDE4A cAMP-phosphodiesterase module"][
            "molecular_functions"
        ]
    )
    assert (
        "PDE4A cAMP-specific phosphodiesterase activity"
        in node_meta["Reduced PDE4A-mediated cAMP catabolism"]["molecular_functions"]
    )


def test_rendered_pdac_pathograph_payload_includes_histopathology_metadata(
    tmp_path: Path,
) -> None:
    """PDAC pathograph should surface histopathology and computational model links."""
    disorder_path = FIXTURE_DISORDERS / "Pancreatic_Ductal_Adenocarcinoma.yaml"
    output_path = (
        tmp_path / "pages" / "disorders" / "Pancreatic_Ductal_Adenocarcinoma.html"
    )

    render_disorder(disorder_path, output_path=output_path)
    html = output_path.read_text()
    pathograph_js = (output_path.parent.parent / "assets" / "pathograph.js").read_text()
    graph_data = _extract_graph_data(html)
    node_meta = {node["id"]: node.get("meta", {}) for node in graph_data["nodes"]}
    node_types = {node["id"]: node["node_type"] for node in graph_data["nodes"]}
    edges = {(edge["source"], edge["target"]) for edge in graph_data["edges"]}

    assert "Histopath:" in pathograph_js
    assert "Computational models" in html
    assert (
        "PDAC CAF-Mediated Invasion PhysiCell Model",
        "Desmoplastic Stroma",
    ) in edges
    assert (
        "PDAC Immunotherapy PhysiCell Model",
        "Immune Evasion",
    ) in edges
    assert (
        node_types["PDAC CAF-Mediated Invasion PhysiCell Model"]
        == "computational_model"
    )
    assert node_meta["Desmoplastic Stroma"]["histopathology_terms"] == [
        {
            "name": "Desmoplastic Stroma",
            "preferred_term": "desmoplastic stroma",
            "term_id": "NCIT:C36178",
            "term_label": "Fibrotic Stroma Formation",
        }
    ]
    assert node_meta["Desmoplastic Stroma"]["computational_models"] == [
        {
            "name": "PDAC CAF-Mediated Invasion PhysiCell Model",
            "model_type": "AGENT_BASED",
            "model_software": "PhysiCell",
            "model_format": "C++/XML/CSV",
            "description": "Implements ECM-driven fibroblast motility and epithelial-mesenchymal state switching encoded in `config/cell_rules.csv` for the stromal invasion program.",
        }
    ]


def test_rendered_mediator_complex_pathograph_payload_is_hierarchical_and_subtyped(
    tmp_path: Path,
) -> None:
    """Mediatoropathy graph should preserve branch hierarchy and subtype metadata."""
    disorder_path = FIXTURE_DISORDERS / "Mediator_Complex_Neurodevelopmental_Disorder.yaml"
    output_path = (
        tmp_path
        / "pages"
        / "disorders"
        / "Mediator_Complex_Neurodevelopmental_Disorder.html"
    )

    render_disorder(disorder_path, output_path=output_path)
    html = output_path.read_text()
    graph_data = _extract_graph_data(html)
    edges = {(edge["source"], edge["target"]) for edge in graph_data["edges"]}
    node_meta = {node["id"]: node.get("meta", {}) for node in graph_data["nodes"]}

    assert ("Mediator Complex Disruption", "CDK8 Kinase Module Dysfunction") in edges
    assert (
        "Mediator Complex Disruption",
        "Tail Module Disruption and Immediate Early Gene Dysregulation",
    ) in edges
    assert (
        "CDK8 Kinase Module Dysfunction",
        "Neurodevelopmental Transcriptional Dysregulation",
    ) in edges
    assert ("CDK8 Kinase Module Dysfunction", "Cardiac Developmental Defects") in edges
    assert (
        "Tail Module Disruption and Immediate Early Gene Dysregulation",
        "Neurodevelopmental Transcriptional Dysregulation",
    ) in edges
    assert (
        "Neurodevelopmental Transcriptional Dysregulation",
        "Cortical Neuron Migration and Projection Defects",
    ) in edges

    assert (
        "Mediator Complex Disruption",
        "Neurodevelopmental Transcriptional Dysregulation",
    ) not in edges
    assert ("Mediator Complex Disruption", "Cardiac Developmental Defects") not in edges

    assert node_meta["CDK8 Kinase Module Dysfunction"]["subtypes"] == [
        "MED13",
        "MED13L",
        "MED12",
        "MED12L",
        "CDK8",
        "CDK19",
    ]
    assert node_meta["Tail Module Disruption and Immediate Early Gene Dysregulation"][
        "subtypes"
    ] == ["MED23"]
    assert node_meta["Cortical Neuron Migration and Projection Defects"][
        "subtypes"
    ] == ["MED13"]
    assert node_meta["Cardiac Developmental Defects"]["subtypes"] == [
        "MED13",
        "MED13L",
        "MED12",
    ]
    pathograph_js = (output_path.parent.parent / "assets" / "pathograph.js").read_text()
    assert "Subtypes:" in pathograph_js


def _gene(symbol: str, curie: str) -> dict:
    return {"preferred_term": symbol, "term": {"id": curie, "label": symbol}}


def _function(label: str, curie: str) -> dict:
    return {"preferred_term": label, "term": {"id": curie, "label": label}}


GENE_A = _gene("COL11A1", "hgnc:2186")
GENE_B = _gene("COL11A2", "hgnc:2187")
MATRIX = _function("extracellular matrix structural constituent", "GO:0005201")
ADAPTOR = _function("protein-macromolecule adaptor activity", "GO:0030674")


@pytest.mark.parametrize(
    ("disorder", "expected_edges", "expected_nodes", "expected_functions"),
    [
        pytest.param(
            {
                "genetic": [{"name": "Variants", "gene_term": GENE_A}],
                "pathophysiology": [
                    {
                        "name": "Lesion",
                        "gene": GENE_A,
                        "molecular_functions": [MATRIX],
                        "downstream": [{"target": "Unrelated"}],
                    },
                    {"name": "Unrelated"},
                ],
            },
            {("Variants", "Lesion"), ("Lesion", "Unrelated")},
            {"Variants": "genetic", "Lesion": "pathophysiology"},
            {"Lesion": [MATRIX["preferred_term"]]},
            id="record-named-differently-from-its-gene",
        ),
        pytest.param(
            {
                "genetic": [{"name": "COL11A1", "gene_term": GENE_A}],
                "pathophysiology": [
                    {
                        "name": "Lesion 1",
                        "genes": [GENE_A],
                        "molecular_functions": [MATRIX, ADAPTOR],
                    },
                    {
                        "name": "Lesion 2",
                        "genes": [GENE_A],
                        "molecular_functions": [ADAPTOR],
                    },
                ],
            },
            {("COL11A1", "Lesion 1"), ("COL11A1", "Lesion 2")},
            {"COL11A1": "genetic"},
            {
                "Lesion 1": [MATRIX["preferred_term"], ADAPTOR["preferred_term"]],
                "Lesion 2": [ADAPTOR["preferred_term"]],
            },
            id="one-gene-two-nodes-and-multiple-functions",
        ),
        pytest.param(
            {
                "genetic": [
                    {"name": "COL11A1 Mutations", "gene_term": GENE_A},
                    {"name": "COL11A2 Mutations", "gene_term": GENE_B},
                ],
                "pathophysiology": [
                    {"name": "Shared Lesion", "genes": [GENE_A, GENE_B]}
                ],
            },
            {
                ("COL11A1 Mutations", "Shared Lesion"),
                ("COL11A2 Mutations", "Shared Lesion"),
            },
            {"COL11A1 Mutations": "genetic", "COL11A2 Mutations": "genetic"},
            {},
            id="two-genes-one-node",
        ),
        pytest.param(
            {
                "pathophysiology": [
                    {
                        "name": "Variant",
                        "genes": [GENE_A],
                        "molecular_functions": [MATRIX],
                        "downstream": [{"target": "Destabilized Helix"}],
                    },
                    {"name": "Destabilized Helix"},
                ],
            },
            {("Variant", "Destabilized Helix")},
            {"Variant": "pathophysiology"},
            {"Variant": [MATRIX["preferred_term"]]},
            id="gene-on-a-mechanism-node-with-no-genetic-record",
        ),
    ],
)
def test_rendered_pathograph_payload_infers_gene_edges(
    tmp_path: Path,
    disorder: dict,
    expected_edges: set[tuple[str, str]],
    expected_nodes: dict[str, str],
    expected_functions: dict[str, list[str]],
) -> None:
    """A genetic record links to every mechanism node carrying its HGNC gene."""
    disorder_path = tmp_path / "disorders" / "Example.yaml"
    disorder_path.parent.mkdir()
    disorder_path.write_text(yaml.safe_dump({"name": "Example", **disorder}))
    output_path = tmp_path / "pages" / "disorders" / "Example.html"

    render_disorder(disorder_path, output_path=output_path)
    graph_data = _extract_graph_data(output_path.read_text())
    node_types = {node["id"]: node["node_type"] for node in graph_data["nodes"]}
    node_meta = {node["id"]: node.get("meta", {}) for node in graph_data["nodes"]}
    edges = {(edge["source"], edge["target"]) for edge in graph_data["edges"]}

    assert expected_edges <= edges
    # A node that does not carry the gene stays unlinked.
    assert ("Variants", "Unrelated") not in edges
    assert expected_nodes.items() <= node_types.items()
    for node_name, molecular_functions in expected_functions.items():
        assert node_meta[node_name]["molecular_functions"] == molecular_functions

    pathograph_js = (output_path.parent.parent / "assets" / "pathograph.js").read_text()
    assert "Functions:" in pathograph_js
