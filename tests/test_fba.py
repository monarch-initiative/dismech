"""Flux-balance models: gold-standard extraction, prediction, and the CLI.

Everything runs on small inputs made here. Tests that solve a model need
COBRApy and skip without it; `just test-fba` supplies it. Nothing downloads
Recon3D, and nothing asserts what a curated entry currently says.
"""

from __future__ import annotations

import gzip
import hashlib
import json
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from dismech.cli import app
from dismech.fba import gold_standard as gs
from dismech.fba import recon, runs
from dismech.fba.recon import ModelIndex

REPO_ROOT = Path(__file__).resolve().parents[1]

HP = {
    "HP:0004923": {
        "chebi_id": "CHEBI:17295",
        "chebi_label": "L-phenylalanine",
        "direction": "INCREASED",
        "specimen": "blood",
    }
}
HGNC = {"hgnc:1": {"entrez_id": "1"}, "hgnc:2": {"entrez_id": "2"}}
INDEX = ModelIndex(
    reactions_by_gene={"1": {"AB"}},
    metabolites_by_chebi={"CHEBI:17295": {"phe__L"}},
    metabolites_by_name={"l tyrosine": {"tyr__L"}},
    exchanged={"phe__L"},
)


def gene(number: int, **extra: str) -> dict:
    term = {"id": f"hgnc:{number}", "label": f"G{number}"}
    return {"name": f"G{number}", "gene_term": {"term": term}, **extra}


def entry(**extra: object) -> dict:
    return {
        "name": "Toy disease",
        "disease_term": {"term": {"id": "MONDO:0000001"}},
        "genetic": [gene(1)],
        **extra,
    }


def marker(name: str, presence: str, **extra: object) -> dict:
    return {"name": name, "presence": presence, **extra}


def rows(document: dict) -> list[gs.GoldRow]:
    return gs.gold_rows("Toy", document, INDEX, HP, HGNC)


def test_biochemical_and_phenotype_rows_both_become_gold_rows():
    found = rows(
        entry(
            biochemical=[
                marker(
                    "Plasma tyrosine", "DECREASED", evidence=[{"reference": "PMID:2"}]
                ),
                marker("Plasma something", "Variable"),
            ],
            phenotypes=[
                {
                    "name": "High phe",
                    "phenotype_term": {"term": {"id": "HP:0004923"}},
                },
                {"name": "Seizure", "phenotype_term": {"term": {"id": "HP:0001250"}}},
            ],
        )
    )
    assert [
        (r.kb_ref, r.direction, r.model_metabolite, r.mapping_basis, r.has_exchange)
        for r in found
    ] == [
        ("Toy:biochemical#Plasma tyrosine", "DECREASED", "tyr__L", "NAME", False),
        ("Toy:phenotypes#High phe", "INCREASED", "phe__L", "CHEBI", True),
    ]
    assert found[0].evidence == "PMID:2"
    assert {r.gene_attribution for r in found} == {"SINGLE_GENE"}


@pytest.mark.parametrize("slot", [{"subtype": "Type 2"}, {"subtypes": ["Type 2"]}])
def test_a_subtype_says_which_gene_owns_a_biomarker(slot: dict):
    document = entry(
        genetic=[gene(1), gene(2)],
        has_subtypes=[{"name": "Type 2", "genes": [{"term": {"id": "hgnc:2"}}]}],
        biochemical=[
            marker("Tyrosine", "Elevated", **slot),
            marker("Alanine", "Elevated"),
        ],
    )
    found = {(r.biomarker, r.gene, r.gene_attribution) for r in rows(document)}
    assert found == {
        ("Tyrosine", "G2", "SUBTYPE"),
        ("Alanine", "G1", "UNRESOLVED"),
        ("Alanine", "G2", "UNRESOLVED"),
    }


def test_opposing_rows_are_told_apart_by_specimen_and_ratios_are_not_mapped():
    found = rows(
        entry(
            biochemical=[
                marker("Plasma tyrosine", "Decreased"),
                marker("Urinary tyrosine", "Increased"),
                marker("Tyrosine ratio", "Increased"),
            ]
        )
    )
    assert [(r.direction, r.specimen, r.model_metabolite) for r in found] == [
        ("DECREASED", "blood", "tyr__L"),
        ("INCREASED", "urine", "tyr__L"),
        ("INCREASED", "", ""),
    ]


def test_modifier_and_disputed_genes_are_not_causal():
    document = entry(
        genetic=[
            gene(1, relationship_type="MODIFIER"),
            gene(2, relationship_type="DISPUTED"),
            gene(3, relationship_type="CAUSATIVE"),
        ]
    )
    assert gs.causal_genes(document) == {"hgnc:3": "G3"}


def test_coverage_counts_entries_not_rows():
    entries = {
        "Toy": entry(
            biochemical=[marker("Tyrosine", "Low"), marker("Alanine", "High")]
        ),
        "Bare": entry(genetic=[gene(2)]),
    }
    found = [r for s, e in entries.items() for r in gs.gold_rows(s, e, INDEX, HP, HGNC)]
    counts = gs.coverage(entries, found, INDEX, HGNC)
    assert counts["iem_entries"] == 2
    assert counts["entries_with_causal_gene_in_model"] == 1
    assert counts["entries_with_directional_biomarker"] == 1
    assert (counts["gold_rows"], counts["gold_rows_mapped"]) == (2, 1)


@pytest.fixture
def checkout(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A small checkout with one toy disorder and a pinned toy model file."""
    raw = {
        "genes": [{"id": "1_AT1", "name": "G1"}],
        "metabolites": [
            {
                "id": "phe__L_e",
                "name": "L-Phenylalanine",
                "annotation": {"chebi": ["CHEBI:17295"]},
            }
        ],
        "reactions": [
            {"id": "AB", "gene_reaction_rule": "1_AT1", "metabolites": {}},
            {
                "id": "EX_phe__L_e",
                "gene_reaction_rule": "",
                "metabolites": {"phe__L_e": -1},
            },
        ],
    }
    data = gzip.compress(json.dumps(raw).encode())
    manifest = tmp_path / recon.MANIFEST
    manifest.parent.mkdir(parents=True)
    (manifest.parent / "toy.json.gz").write_bytes(data)
    pin = {"name": "toy.json.gz", "url": "", "sha256": hashlib.sha256(data).hexdigest()}
    manifest.write_text(yaml.safe_dump({"bulk_files": [pin]}))

    def write(path: Path, text: str) -> None:
        (tmp_path / path).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / path).write_text(text)

    write(gs.IEM_TERMS, "mondo_id\tlabel\nMONDO:0000001\ttoy\n")
    write(
        gs.HP_DEFINITIONS,
        "hp_id\thp_label\tchebi_id\tchebi_label\tdirection\tspecimen\n"
        "HP:0004923\tHyperphenylalaninemia\tCHEBI:17295\tL-phenylalanine\tINCREASED\tblood\n",
    )
    write(gs.HGNC_TABLE, "hgnc_id\tentrez_id\nhgnc:1\t1\n")
    toy = entry(
        pathophysiology=[{"name": "Loss"}],
        biochemical=[
            marker("Phe", "Elevated", biomarker_term={"term": {"id": "CHEBI:17295"}}),
            marker("Unmapped thing", "Elevated"),
        ],
    )
    write(gs.DISORDERS / "Toy.yaml", yaml.safe_dump(toy))
    other = entry(disease_term={"term": {"id": "MONDO:0000009"}})
    write(gs.DISORDERS / "Other.yaml", yaml.safe_dump(other))
    config = {
        "scenarios": {
            "G1_knockout": {
                "gene_ref": "Toy:pathophysiology#Loss",
                "readouts": [{"kb_ref": "Toy:biochemical#Phe", "known": "INCREASED"}],
            }
        }
    }
    write(Path("models/Recon3D/fba.yaml"), yaml.safe_dump(config))
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    return tmp_path


def test_cli_coverage_reads_only_inborn_errors(checkout: Path):
    result = CliRunner().invoke(app, ["fba", "coverage", "--workers", "1"])
    assert result.exit_code == 0, result.output
    counts = json.loads(result.stdout)
    assert counts["iem_entries"] == 1
    assert counts["entries_scorable_with_gene_attributed"] == 1


@pytest.mark.parametrize(("extra", "expected"), [([], 1), (["--all"], 2)])
def test_cli_gold_standard_exports_a_table(
    checkout: Path, extra: list[str], expected: int
):
    command = ["fba", "gold-standard", "--out", "gold.tsv", "--workers", "1", *extra]
    result = CliRunner().invoke(app, command)
    assert result.exit_code == 0, result.output
    table = gs.read_table(checkout / "gold.tsv", "kb_ref")
    assert len(table) == expected
    assert table["Toy:biochemical#Phe"]["model_metabolite"] == "phe__L"


def test_cli_check_reports_a_citation_that_no_longer_holds(checkout: Path):
    assert CliRunner().invoke(app, ["fba", "check"]).exit_code == 0
    path = checkout / gs.DISORDERS / "Toy.yaml"
    path.write_text(path.read_text().replace("name: Loss", "name: Renamed"))
    result = CliRunner().invoke(app, ["fba", "check"])
    assert result.exit_code == 1
    assert "no such record Toy:pathophysiology#Loss" in result.output


def test_a_file_that_differs_from_the_pin_is_refused(checkout: Path):
    recon.model_path(checkout).write_bytes(b"not the model")
    with pytest.raises(ValueError, match="is not the pinned"):
        recon.fetch(checkout)


def toy_config(**scenario: object) -> dict:
    procedure = {"minimum_change": 0.1}
    return {
        "settings": {
            "secretion": {"healthy_fraction": 0.75, **procedure},
            "interval": {"activity_threshold": 1.0, **procedure},
        },
        "diets": {"mixed": {"uptake": {"A": 10}}},
        "scenarios": {
            "loss": {
                "entry": "Toy",
                "entrez_id": "1",
                "effect": "knockout",
                "diet": "mixed",
                "readouts": [
                    {"kb_ref": "a", "metabolite": "A", "known": "INCREASED"},
                    {"kb_ref": "b", "metabolite": "B", "known": "DECREASED"},
                    {"kb_ref": "r", "known": "INCREASED", "not_modelled": "a ratio"},
                ],
                **scenario,
            },
            "isozyme": {
                "entry": "Other",
                "entrez_id": "2",
                "effect": "knockout",
                "diet": "mixed",
                "readouts": [{"kb_ref": "c", "metabolite": "C", "known": "DECREASED"}],
            },
        },
    }


@pytest.fixture
def toy_file(tmp_path: Path) -> Path:
    pytest.importorskip("cobra")
    from cobra.io import to_json

    from dismech.fba.biomarkers import toy_model

    path = tmp_path / "toy.json.gz"
    path.write_bytes(gzip.compress(to_json(toy_model()).encode()))
    return path


def test_run_config_scores_recorded_and_unrelated_biomarkers(toy_file: Path):
    results = runs.run_config(toy_config(), toy_file, workers=1)
    loss, isozyme = results["scenarios"]["loss"], results["scenarios"]["isozyme"]
    assert loss["reactions_lost"] == ["AB"]
    assert [r["secretion"]["score"] for r in loss["readouts"][:2]] == [
        "AGREES",
        "AGREES",
    ]
    assert [r["interval"]["score"] for r in loss["readouts"][:2]] == [
        "AGREES",
        "AGREES",
    ]
    assert "secretion" not in loss["readouts"][2]
    # A gene with a surviving isozyme takes no reaction with it.
    assert isozyme["reactions_lost"] == []
    assert isozyme["readouts"][0]["secretion"]["score"] == "NOT_TESTABLE"
    assert set(loss["unrelated"]) == {"C"}
    assert results["summary"]["secretion"]["recorded"] == {
        "AGREES": 2,
        "NOT_TESTABLE": 1,
    }


def test_residual_activity_softens_the_loss_and_uses_one_procedure(toy_file: Path):
    config = toy_config(effect="reduced_flux", residual_activity=0.5)
    readout = runs.run_config(config, toy_file, workers=1)["scenarios"]["loss"][
        "readouts"
    ][1]
    assert readout["secretion"]["disease"] == [5.0]
    assert "interval" not in readout


def test_config_readouts_carry_only_known_keys():
    """An unquoted comma in a flow mapping silently splits a reason into keys."""
    from dismech import model_registry

    known = {"kb_ref", "metabolite", "known", "mapping_note", "not_modelled"}
    for path in model_registry.iter_fba_configs(REPO_ROOT / "models"):
        for name, scenario in yaml.safe_load(path.read_text())["scenarios"].items():
            for readout in scenario["readouts"]:
                assert set(readout) <= known, f"{name}: {readout}"
                assert ("metabolite" in readout) != ("not_modelled" in readout)


def test_residual_activity_cannot_be_dodged_by_opposing_reactions():
    """A second reversible A <-> B reaction must not feed the first one."""
    cobra = pytest.importorskip("cobra")
    from dismech.fba import biomarkers as bm

    model = bm.toy_model()
    twin = cobra.Reaction("AB2", lower_bound=-1000, upper_bound=1000)
    twin.add_metabolites({model.metabolites.A_c: -2, model.metabolites.B_c: 1})
    model.add_reactions([twin])
    bm.apply_diet(model, {"A": 10})
    call = bm.predict_secretion(model, ["AB", "AB2"], ["EX_B_e"], residual=0.1)[
        "EX_B_e"
    ]
    assert call.disease[0] <= 0.1 * call.healthy[0] + 0.5


def test_committed_predictions_match_their_inputs():
    """A changed config or model pin must be followed by `just fba-run`."""
    from dismech import model_registry

    for path in model_registry.iter_fba_configs(REPO_ROOT / "models"):
        model_id = path.parent.name
        config = yaml.safe_load(path.read_text())
        committed = json.loads(runs.results_path(model_id, REPO_ROOT).read_text())
        assert committed["provenance"] == runs.provenance(model_id, config, REPO_ROOT)
        assert set(committed["scenarios"]) == set(config["scenarios"])
