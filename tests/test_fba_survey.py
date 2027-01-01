"""The full flux-balance survey: background control, diagnosis, tables and leads.

Everything runs on toy networks made here; nothing downloads a model or asserts
what a curated entry says. Tests that solve a network need HiGHS and skip without
it, and one also needs COBRApy; `just test-fba` supplies both.
"""

from __future__ import annotations

import gzip
import json
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from dismech.cli import app
from dismech.fba import diagnose, full_run, leads, recon, survey
from dismech.fba.biomarkers import Call, Settings
from dismech.fba.network import Network, toy_document

REPO_ROOT = Path(__file__).resolve().parents[1]
SETTINGS = Settings()


def toy_test(
    gene: str, metabolite: str, direction: str, entry: str = "Toy"
) -> survey.Test:
    ref = f"{entry}:biochemical#{metabolite}"
    return survey.Test(entry, entry, f"G{gene}", gene, metabolite, direction, (ref,))


@pytest.fixture
def network() -> Network:
    pytest.importorskip("highspy")
    built = Network(toy_document())
    built.feed({"A": 10})
    return built


def test_a_gene_with_two_transcripts_lists_its_reaction_once():
    pytest.importorskip("highspy")
    document = toy_document()
    document["reactions"][6]["gene_reaction_rule"] = "1_AT1 or 1_AT2"
    assert Network(document).lost_reactions("1") == ["AB"]


def test_limits_are_undone_and_forgotten_optima_are_not_reused(network: Network):
    assert network.maximum_without("EX_B_e", []) == 10
    with network.limits({"EX_A_e": (-4.0, 1000.0)}):
        assert network.maximum_without("EX_B_e", []) == 4
    assert network.maximum_without("EX_B_e", []) == 10
    network.feed({"A": 2})
    assert network.maximum_without("EX_B_e", []) == 2


def test_a_reading_does_not_depend_on_what_was_read_before(network: Network):
    """D has no way out, and the one opened to read it must not outlast the reading."""
    for procedure in survey.PROCEDURES.values():
        alone = procedure(network, ["AD"], ["A"], SETTINGS)
        assert alone["A"].direction == "NOT_TESTABLE"
        assert procedure(network, ["AD"], ["D"], SETTINGS)["D"].direction == "DECREASED"
        assert procedure(network, ["AD"], ["A"], SETTINGS) == alone
        assert procedure(network, ["AD"], ["D", "A"], SETTINGS)["A"] == alone["A"]


def test_an_impossible_requirement_reads_as_not_a_number(network: Network):
    with network.total_at_least({"AB": 1.0}, 50.0):
        assert network.maximum(["EX_B_e"]) != network.maximum(["EX_B_e"])
    assert network.maximum(["EX_B_e"]) == 10


def test_a_restart_that_goes_nowhere_is_solved_from_scratch(
    network: Network, monkeypatch: pytest.MonkeyPatch
):
    import highspy

    from dismech.fba import network as module

    assert network.maximum(["EX_B_e"]) == 10
    monkeypatch.setattr(module, "RESTART_ITERATIONS", 0)
    network._solver.setOptionValue("simplex_iteration_limit", 0)
    network._solver.changeColCost(network.columns["EX_C_e"], 2.0)
    network._solver.run()
    stopped = network._solver.getModelStatus()
    assert stopped == highspy.HighsModelStatus.kIterationLimit
    assert network.maximum(["EX_C_e"]) == 10
    assert network.maximum(["EX_B_e"]) == 10


def test_highs_and_cobrapy_read_the_same(network: Network, tmp_path: Path):
    pytest.importorskip("cobra")
    from cobra.io import load_json_model

    from dismech.fba import biomarkers as bm

    path = tmp_path / "toy.json"
    compartments = {"c": "cell", "e": "outside"}
    document = toy_document()
    for metabolite in document["metabolites"]:
        metabolite["compartment"] = metabolite["id"][-1]
    for reaction in document["reactions"]:
        reaction["name"] = reaction["id"]
    path.write_text(json.dumps({**document, "id": "toy", "compartments": compartments}))
    model = load_json_model(str(path))
    bm.apply_diet(model, {"A": 10})
    exchanges = ["EX_A_e", "EX_B_e", "EX_C_e"]
    for lost in (["AB"], ["AC"], ["AB", "AC"]):
        for ours, theirs in (
            (survey.secretion, bm.predict_secretion),
            (survey.interval, bm.predict_interval),
        ):
            mine = ours(network, lost, "ABC", SETTINGS)
            assert list(mine.values()) == list(theirs(model, lost, exchanges).values())


def test_a_reaction_written_backwards_reads_the_same(network: Network):
    """Turning A -> B into the reversible B <-> A must not change any reading."""
    document = toy_document()
    turned = next(r for r in document["reactions"] if r["id"] == "AB")
    turned["metabolites"] = {"A_c": 1.0, "B_c": -1.0}
    turned["lower_bound"], turned["upper_bound"] = -1000.0, 0.0
    backwards = Network(document)
    backwards.feed({"A": 10})
    for procedure in survey.PROCEDURES.values():
        expected = procedure(network, ["AB"], "ABC", SETTINGS)
        assert procedure(backwards, ["AB"], "ABC", SETTINGS) == expected


def test_minerals_are_not_reported_as_model_gaps(network: Network):
    for place in "ce":
        network.metabolites[f"C_{place}"]["formula"] = "Ca"
    found = diagnose.explain(network, toy_test("1", "C", "DECREASED"), SETTINGS)
    assert (found.cause, found.is_model_gap) == ("INORGANIC", False)


def test_a_match_is_strong_only_when_unrelated_genes_do_not_do_the_same():
    rare = Call("INCREASED", (1.0,), (10.0,))
    small = Call("INCREASED", (9.0,), (10.0,))
    still = Call("UNCHANGED", (10.0,), (10.0,))
    lonely = survey.background_rank(rare, [still] * 99 + [small])
    crowded = survey.background_rank(small, [still] * 80 + [rare] * 20)
    assert survey.grade(rare, "INCREASED", lonely, 0.05) == "STRONG"
    assert survey.grade(small, "INCREASED", crowded, 0.05) == "WEAK"
    assert survey.grade(rare, "DECREASED", lonely, 0.05) == "OPPOSITE"


def test_the_background_is_seeded_and_leaves_out_excluded_genes(network: Network):
    plan = survey.Background(seed=3, draws=2, genes_per_draw=1)
    # A drain for D lets gene 4 carry flux, so that it can serve as background.
    network.add_boundary("DRAIN", "D_c", 0.0, 1000.0)
    drawn = survey.draw_background(network, plan, set())
    assert drawn == survey.draw_background(network, plan, set())
    # Genes 2 and 3 replace each other, so losing either stops nothing.
    assert {gene for draw in drawn for gene, _ in draw} == {"1", "4"}


def test_run_grades_every_test_with_both_procedures():
    pytest.importorskip("highspy")
    tests = [toy_test("1", "A", "INCREASED"), toy_test("1", "B", "DECREASED")]
    document = toy_document()
    # A drain for D lets gene 4 carry flux, so that it can serve as background.
    drain = {"id": "DM_D_c", "lower_bound": 0.0, "upper_bound": 1000.0,
             "gene_reaction_rule": "", "metabolites": {"D_c": -1.0}}  # fmt: skip
    document["reactions"].append(drain)
    plan = survey.Background(draws=1, genes_per_draw=1)
    outcome = survey.run(document, {"A": 10}, tests, plan, SETTINGS, {"1"}, workers=1)
    assert outcome["background"] == [["4"]]
    a, b = outcome["results"]
    # Losing gene 4 also leaves A over, so A is weak support for gene 1; B is not.
    assert a["secretion"]["matching_share"] == 1.0
    assert (a["secretion"]["grade"], a["secretion"]["draws_beaten"]) == ("WEAK", 0)
    assert b["secretion"]["matching_share"] == 0.0
    assert b["interval"]["call"].direction == "DECREASED"


@pytest.mark.parametrize(
    ("change", "test", "cause", "piece"),
    [
        ({"EX_A_e": None}, toy_test("1", "B", "DECREASED"), "NO_SOURCE", "A [c]"),
        ({}, toy_test("4", "A", "INCREASED"), "DEAD_END", "D [c]"),
        ({}, toy_test("3", "C", "DECREASED"), "ISOZYME", "AC"),
        ({}, toy_test("1", "C", "DECREASED"), "NOT_CONNECTED", ""),
    ],
)
def test_diagnosis_names_the_missing_piece(
    change: dict, test: survey.Test, cause: str, piece: str
):
    pytest.importorskip("highspy")
    document = toy_document()
    document["reactions"] = [r for r in document["reactions"] if r["id"] not in change]
    network = Network(document)
    network.feed({"A": 10} if "A" in network.exchange else {"C": 10})
    found = diagnose.explain(network, test, SETTINGS)
    assert found.cause == cause
    assert piece in found.missing_piece
    assert found.is_model_gap == (cause != "NOT_CONNECTED")


def test_diagnosis_finds_a_nutrient_that_caps_the_biomarker():
    """B needs a carrier the diet barely supplies, so losing gene 4 frees nothing."""
    pytest.importorskip("highspy")
    document = toy_document()
    by_id = {r["id"]: r for r in document["reactions"]}
    by_id["AB"]["metabolites"] = {"A_c": -1.0, "C_c": -1.0, "B_c": 1.0}
    by_id["AC"]["metabolites"] = {"A_c": -1.0}
    network = Network(document)
    network.add_boundary("DRAIN", "D_c", 0.0, 1000.0)
    network.feed({"A": 10, "C": 1})
    found = diagnose.explain(network, toy_test("4", "B", "INCREASED"), SETTINGS)
    assert (found.cause, found.missing_piece) == ("MEDIUM", "a larger supply of C")
    assert network.bounds["EX_C_e"][0] == -1


def test_leads_need_the_quote_to_be_in_the_cited_paper(tmp_path: Path):
    cache = tmp_path / leads.REFERENCES
    cache.mkdir()
    (cache / "PMID_1.md").write_text(
        "---\ntitle: x\n---\nUracil was\nelevated in urine.\n"
    )
    lead = {"entry": "Toy", "reference": "PMID:1", "quote": "Uracil was elevated"}
    assert leads.quote_problems(tmp_path, [lead]) == []
    lead["quote"] = "Uracil was low"
    assert leads.quote_problems(tmp_path, [lead]) == ["Toy: quote not found in PMID:1"]


def test_a_biomarker_that_moves_for_one_gene_only_is_an_attribution_lead():
    session = full_run.Session(
        "Toy", {}, recon.ModelIndex(names={"m": "M"}), {}, {}, {}
    )

    def record(gene: str, grade: str) -> dict:
        return {"test": toy_test(gene, "m", "INCREASED"), "secretion": {"grade": grade}}

    found = full_run.attribution_leads(
        session, [record("1", "STRONG"), record("2", "MISSED")]
    )
    assert [(f["moves_with"], f["does_not_move_with"]) for f in found] == [("G1", "G2")]
    assert (
        full_run.attribution_leads(
            session, [record("1", "WEAK"), record("2", "MISSED")]
        )
        == []
    )


def test_a_nutrient_the_model_cannot_name_stops_the_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.setattr(recon, "load_model", lambda *_: toy_document())
    diets = {"basal": {"A": 1}, "mixed": {"uptake": {"A": 1, "Z": 1}}}
    with pytest.raises(ValueError, match="no exchange for Z"):
        full_run.open_session("Toy", diets, "mixed", tmp_path)


def test_cli_check_leads(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    (tmp_path / "conf").mkdir()
    (tmp_path / full_run.LEADS).write_text(yaml.safe_dump({"leads": []}))
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    result = CliRunner().invoke(app, ["fba", "check-leads"])
    assert result.exit_code == 0, result.output


def test_a_gzipped_document_loads_as_written(tmp_path: Path):
    path = tmp_path / "m.json.gz"
    path.write_bytes(gzip.compress(json.dumps(toy_document()).encode()))
    assert recon.load_raw(path) == toy_document()


def test_rewording_a_lead_keeps_its_verdicts_and_a_new_one_is_refused(tmp_path: Path):
    lead = {"entry": "E", "kind": "K", "gene": "G", "biomarker": "B", "metabolite": "m",
                "direction": "INCREASED", "reference": "R", "quote": "Q", "entry_has": "H",
                "problem": "old"}  # fmt: skip
    config, out = tmp_path / full_run.LEADS, tmp_path / full_run.OUTPUT
    config.parent.mkdir(parents=True)
    verdicts = {full_run.lead_key(lead): {"Recon3D": "WEAK"}}
    table = out / full_run.LEADS_TABLE
    full_run.write_table(table, full_run.lead_rows([lead], verdicts))
    (out / "summary.json").write_text('{"models": {"Recon3D": {}}, "provenance": {}}')

    config.write_text(yaml.safe_dump({"leads": [{**lead, "problem": "new"}]}))
    assert full_run.refresh_leads(tmp_path) == []
    assert "WEAK" in table.read_text() and "new" in table.read_text()

    before = table.read_text()
    config.write_text(yaml.safe_dump({"leads": [{**lead, "gene": "OTHER"}]}))
    assert full_run.refresh_leads(tmp_path) == ["E OTHER m INCREASED"]
    assert table.read_text() == before


def test_committed_survey_matches_its_inputs():
    """A changed plan, setting or model pin must be followed by `just fba-survey`."""
    plan = yaml.safe_load((REPO_ROOT / full_run.PLAN).read_text())
    summary = json.loads((REPO_ROOT / full_run.OUTPUT / "summary.json").read_text())
    assert summary["provenance"] == full_run.provenance(plan, REPO_ROOT)
    assert set(summary["models"]) == set(plan["models"])


def test_the_leads_table_keeps_its_header_when_the_last_lead_is_fixed(tmp_path: Path):
    out = tmp_path / full_run.OUTPUT
    out.mkdir(parents=True)
    header = "\t".join(full_run.lead_columns(["Recon3D"])) + "\n"
    (out / full_run.LEADS_TABLE).write_text(header, encoding="utf-8")
    (out / "summary.json").write_text(
        '{"reviewed_curation_leads": 1, "provenance": {}, "models": {"Recon3D": {}}}',
        encoding="utf-8",
    )
    path = tmp_path / full_run.LEADS
    path.parent.mkdir(parents=True)
    path.write_text("leads: []\n", encoding="utf-8")

    assert full_run.refresh_leads(tmp_path) == []
    assert (out / full_run.LEADS_TABLE).read_text(encoding="utf-8") == header
    assert '"reviewed_curation_leads": 0' in (out / "summary.json").read_text()
