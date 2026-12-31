"""Guards for the repository-authored radial neuronal migration agent-based model.

The model in ``models/neuronal_migration_abm/spec.yaml`` is a transcription of the
causal chain curated in
``kb/modules/microtubule_dependent_neuronal_migration_failure.yaml``. The same
two things can silently rot here as in the rosacea Boolean model: the committed
results can fall behind the spec, and a node rename in the module can strand
the model's ``maps_to`` provenance. Two further guards are specific to a
stochastic model: the wild-type scenario must lay the cortex down inside-out,
and a stronger perturbation must never land more neurons in the plate.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
import pathlib
import sys

import pytest
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
MODEL_DIR = REPO_ROOT / "models" / "neuronal_migration_abm"
SPEC_PATH = MODEL_DIR / "spec.yaml"
RESULTS_PATH = MODEL_DIR / "results.json"
RUNNER_PATH = MODEL_DIR / "run.py"
MODULE_PATH = (
    REPO_ROOT
    / "kb"
    / "modules"
    / "microtubule_dependent_neuronal_migration_failure.yaml"
)

# `maps_to` prefix -> (KB section, key holding the item's name)
SECTIONS = {
    "pathophysiology": ("pathophysiology", "name"),
    "treatments": ("treatments", "name"),
}


def load_runner():
    spec = importlib.util.spec_from_file_location("neuronal_migration_abm", RUNNER_PATH)
    module = importlib.util.module_from_spec(spec)
    # Registered before execution: the runner's dataclasses use postponed
    # annotations, which dataclasses resolves through sys.modules.
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def spec_dict():
    return yaml.safe_load(SPEC_PATH.read_text())


@pytest.fixture(scope="module")
def module_entry():
    return yaml.safe_load(MODULE_PATH.read_text())


@pytest.fixture(scope="module")
def results():
    return json.loads(RESULTS_PATH.read_text())


def test_committed_results_match_the_spec():
    """`python models/neuronal_migration_abm/run.py` must be a no-op on a clean tree."""
    runner = load_runner()
    expected = (
        json.dumps(runner.build_results(runner.load_spec()), indent=2, sort_keys=True)
        + "\n"
    )
    assert RESULTS_PATH.read_text() == expected, (
        "committed agent-based-model results are stale; "
        "re-run `uv run python models/neuronal_migration_abm/run.py`"
    )


def test_wild_type_lays_the_cortex_down_inside_out(results):
    """With no perturbation every neuron settles and birth order is laminar order."""
    wt = results["scenarios"]["wild_type"]["readouts"]
    assert wt["cortical_plate_fraction"] == 1.0
    assert wt["ectopic_fraction"] == 0.0
    assert wt["lamination_fidelity"] >= 0.99
    assert wt["pattern"] == "normal"


def test_stronger_perturbation_never_lands_more_neurons_in_the_plate(results):
    """The slowed_nucleokinesis rule is monotone in the perturbation, so its
    consequence must be too, up to the sampling noise of a 600-agent run."""
    for name in ("perturbation_no_arrest", "perturbation_with_arrest"):
        rows = results["sweeps"][name]["rows"]
        fractions = [row["cortical_plate_fraction"] for row in rows]
        for earlier, later in itertools.pairwise(fractions):
            assert later <= earlier + 0.02, (
                f"{name}: plate fraction rises along the sweep: {fractions}"
            )


def test_band_requires_mosaicism(results):
    """The band label needs unaffected neurons to build a cortex above the
    arrested ones, so a constitutional perturbation never gets it. That is part
    of the label's definition; test_robustness_* covers what it depends on."""
    constitutional = results["sweeps"]["perturbation_with_arrest"]["rows"]
    assert all(row["pattern"] != "band_heterotopia" for row in constitutional)
    mosaic = results["sweeps"]["affected_fraction_severe"]["rows"]
    assert any(row["pattern"] == "band_heterotopia" for row in mosaic)
    assert (
        results["scenarios"]["mosaic_severe"]["readouts"]["pattern"]
        == "band_heterotopia"
    )


def test_robustness_rows_account_for_every_replicate(spec_dict, results):
    robustness = results["robustness"]
    assert robustness["replicates"] == spec_dict["robustness"]["replicates"]
    assert set(robustness["checks"]) == set(spec_dict["robustness"]["checks"])
    for name, check in robustness["checks"].items():
        declared = spec_dict["robustness"]["checks"][name]
        assert [row[check["vary"]] for row in check["rows"]] == declared["values"]
        for row in check["rows"]:
            assert sum(row["pattern_counts"].values()) == robustness["replicates"]
            for key in ("band_score", "cortical_plate_fraction", "lamination_fidelity"):
                spread = row[key]
                if spread is not None:
                    assert spread["min"] <= spread["median"] <= spread["max"], name


def test_robustness_inputs_are_declared(spec_dict):
    """A typo here would silently fall back to a default, as in a scenario."""
    declared = set(spec_dict["inputs"])
    for name, body in spec_dict["robustness"]["checks"].items():
        assert body["vary"] in declared | {"migration_window"}, name
        assert not set(body["fixed"]) - declared, name


def test_robustness_shows_what_the_band_label_depends_on(results):
    """The module record says the band label rests on the placeholder window and
    perturbation strength, and that the arrested neurons cluster without any
    mosaicism. If a rule change alters that, its prose has to change too."""
    checks = results["robustness"]["checks"]
    replicates = results["robustness"]["replicates"]

    def bands(check: str) -> dict[float, int]:
        vary = checks[check]["vary"]
        return {
            row[vary]: row["pattern_counts"].get("band_heterotopia", 0)
            for row in checks[check]["rows"]
        }

    by_window = bands("window_mosaic")
    assert by_window[140] > replicates / 2 > by_window[300]
    by_perturbation = bands("perturbation_mosaic")
    assert by_perturbation[0.85] > replicates / 2 > by_perturbation[0.8]
    constitutional = checks["affected_fraction_severe"]["rows"][-1]
    assert constitutional["affected_fraction"] == 1.0
    assert constitutional["clustered_arrest_count"] > replicates / 2
    assert "band_heterotopia" not in constitutional["pattern_counts"]


def test_the_window_override_leaves_the_spec_alone(spec_dict):
    runner = load_runner()
    before = spec_dict["cohorts"]["migration_window"]
    changed = runner.with_migration_window(spec_dict, before + 60)
    assert changed["cohorts"]["migration_window"] == before + 60
    assert spec_dict["cohorts"]["migration_window"] == before


def test_every_node_maps_to_a_node_that_exists_in_the_module(spec_dict, module_entry):
    """A rename in the module must not silently strand the model's provenance."""
    names = {
        prefix: {item[key] for item in (module_entry.get(section) or [])}
        for prefix, (section, key) in SECTIONS.items()
    }
    broken = []
    holders = []
    holders += list(spec_dict["agents"].items())
    holders += list(spec_dict["inputs"].items())
    holders += list(spec_dict["rules"].items())
    holders += list(spec_dict["interventions"].items())
    for node, body in holders:
        ref = body.get("maps_to") if isinstance(body, dict) else None
        if not ref:
            continue
        prefix, _, target = ref.partition("#")
        if prefix not in names:
            broken.append(f"{node}: unknown section {prefix!r}")
        elif target not in names[prefix]:
            broken.append(f"{node}: {ref} does not resolve")
    assert not broken, "agent-based-model provenance is stale:\n  " + "\n  ".join(
        broken
    )


def test_the_one_uncurated_rule_is_labelled_as_such(spec_dict):
    """Inside-out settling is a background assumption, and must stay declared
    as one rather than acquiring a fabricated provenance line."""
    settling = spec_dict["rules"]["inside_out_settling"]
    assert settling["provenance"] == "background_assumption"
    for name, rule in spec_dict["rules"].items():
        if name == "inside_out_settling":
            continue
        assert isinstance(rule["provenance"], list) and rule["provenance"], name


def test_scenario_and_sweep_inputs_are_declared(spec_dict):
    """Catches a typo in a scenario key before it silently falls back to a default."""
    declared = set(spec_dict["inputs"])
    for name, body in spec_dict["scenarios"].items():
        unknown = set(body) - declared - {"description"}
        assert not unknown, f"scenario {name} sets undeclared inputs {sorted(unknown)}"
    for name, body in spec_dict["sweeps"].items():
        assert body["vary"] in declared, (
            f"sweep {name} varies undeclared input {body['vary']!r}"
        )
        unknown = set(body.get("fixed", {})) - declared
        assert not unknown, f"sweep {name} fixes undeclared inputs {sorted(unknown)}"


def test_phenotype_mappings_mirror_the_module_record(spec_dict, module_entry):
    """The spec's phenotype_mappings and the KB record's variables[].mappings_list
    must agree on term, threshold and direction, or the page and the results
    file would tell different stories."""
    model = next(
        m
        for m in module_entry["computational_models"]
        if m.get("model_id") == spec_dict["model_id"]
    )
    kb = {}
    for var in model.get("variables") or []:
        for mapping in var.get("mappings_list") or []:
            kb[(var["name"], mapping["term"]["id"])] = (
                mapping["term"]["label"],
                mapping["threshold"],
                mapping["threshold_direction"],
            )
    spec_map = {}
    for mapping in spec_dict["phenotype_mappings"]:
        primary = mapping["conditions"][0]
        spec_map[(primary["variable"], mapping["phenotype"]["id"])] = (
            mapping["phenotype"]["label"],
            primary["threshold"],
            primary["direction"],
        )
    assert spec_map == kb


def test_activated_phenotypes_follow_the_regimes(results):
    """Wild type activates nothing; heterotopia needs the arrest rule; the band
    term appears only where the pattern is band_heterotopia."""
    scenarios = results["scenarios"]
    assert scenarios["wild_type"]["activated_phenotypes"] == []
    ids = {
        n: {p["id"] for p in s["activated_phenotypes"]} for n, s in scenarios.items()
    }
    assert "HP:0002282" not in ids["delayed_migration"]
    assert "HP:0032409" in ids["mosaic_severe"]
    for sweep in results["sweeps"].values():
        for row in sweep["rows"]:
            assert ("HP:0032409" in row["activated_phenotypes"]) == (
                row["pattern"] == "band_heterotopia"
            )
