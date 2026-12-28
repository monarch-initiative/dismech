"""Run a model folder's ``fba.yaml`` and persist the predictions.

The artifact is committed under ``exports/fba_runs/`` so that pages can render it
and reviewers can diff it. Like ``exports/model_runs/`` it is regenerated, never
edited, and carries the hashes of its inputs instead of a timestamp.
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from collections.abc import Iterable
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import TYPE_CHECKING, Any

from dismech import model_registry
from dismech.entity_refs import SECTION_KEYS
from dismech.fba import biomarkers as bm
from dismech.fba.gold_standard import DISORDERS, direction_of, read_table, term_of
from dismech.fba.gold_standard import HP_DEFINITIONS as HP_TABLE
from dismech.yaml_io import safe_load_path

if TYPE_CHECKING:
    import cobra

RESULTS_DIR = Path("exports/fba_runs")
METHODS = ("secretion", "interval")
#: The one diet every gene is scored on; other diets are side scenarios.
PRIMARY_DIET = "mixed"


def results_path(model_id: str, root: Path = Path()) -> Path:
    """Where a model's committed predictions live."""
    return root / RESULTS_DIR / f"{model_id}.json"


def settings_of(config: dict[str, Any]) -> bm.Settings:
    """The procedure settings written in a config.

    >>> settings_of({"settings": {
    ...     "secretion": {"healthy_fraction": 0.75, "minimum_change": 0.1},
    ...     "interval": {"activity_threshold": 1.0, "minimum_change": 0.1}}})
    Settings(healthy_fraction=0.75, activity_threshold=1.0, minimum_change=0.1)
    """
    secretion, interval = (
        config["settings"]["secretion"],
        config["settings"]["interval"],
    )
    if secretion["minimum_change"] != interval["minimum_change"]:
        raise ValueError("minimum_change must be the same for both procedures")
    return bm.Settings(
        secretion["healthy_fraction"],
        interval["activity_threshold"],
        secretion["minimum_change"],
    )


def predict(
    model: cobra.Model,
    method: str,
    reactions: Iterable[str],
    diet: dict[str, float],
    settings: bm.Settings,
    residual: float,
    metabolites: Iterable[str],
) -> dict[str, tuple[str, bm.Call]]:
    """One procedure's reading for each metabolite, with the reaction it was read from."""
    with model:
        bm.apply_diet(model, diet)
        ids = {m: bm.add_readout(model, m) for m in metabolites}
        lost, readouts = list(reactions), list(ids.values())
        if method == "secretion":
            calls = bm.predict_secretion(model, lost, readouts, settings, residual)
        else:
            calls = bm.predict_interval(model, lost, readouts, settings)
    return {m: (rid, calls[rid]) for m, rid in ids.items()}


def methods_for(scenario: dict[str, Any]) -> tuple[str, ...]:
    """The procedures a scenario can use; only ``secretion`` handles residual activity.

    >>> methods_for({"effect": "knockout"})
    ('secretion', 'interval')
    >>> methods_for({"effect": "reduced_flux", "residual_activity": 0.1})
    ('secretion',)
    >>> methods_for({"effect": "reduced_flux"})
    Traceback (most recent call last):
    ...
    ValueError: residual_activity goes with effect: reduced_flux, and only there
    """
    residual = scenario.get("residual_activity", 0.0)
    if (scenario["effect"] == "reduced_flux") != (0 < residual < 1):
        raise ValueError(
            "residual_activity goes with effect: reduced_flux, and only there"
        )
    return ("secretion",) if residual else METHODS


def scored_readouts(
    scenario: dict[str, Any], calls: dict[str, dict[str, tuple[str, bm.Call]]]
) -> list[dict[str, Any]]:
    """A scenario's readouts with each procedure's prediction beside the KB's direction."""
    rows = []
    for readout in scenario["readouts"]:
        row = dict(readout)
        for method, found in calls.items():
            if readout.get("metabolite") in found:
                row["read_from"], call = found[readout["metabolite"]]
                row[method] = {
                    "predicted": call.direction,
                    "score": bm.score(call.direction, readout["known"]),
                    "healthy": list(call.healthy),
                    "disease": list(call.disease),
                }
        rows.append(row)
    return rows


def own_and_other(config: dict[str, Any]) -> tuple[set[tuple[str, str]], set[str]]:
    """The recorded ``(entry, metabolite)`` pairs, and every metabolite read.

    >>> own_and_other({"scenarios": {
    ...     "a": {"entry": "PKU", "readouts": [{"metabolite": "phe__L"}, {"known": "INCREASED"}]}}})
    ({('PKU', 'phe__L')}, {'phe__L'})
    """
    own = {
        (scenario["entry"], readout["metabolite"])
        for scenario in config["scenarios"].values()
        for readout in scenario["readouts"]
        if readout.get("metabolite")
    }
    return own, {metabolite for _, metabolite in own}


def summarize(scenarios: dict[str, dict[str, Any]], method: str) -> dict[str, Any]:
    """Agreement for recorded biomarkers, against calls for unrelated ones.

    ``recorded`` counts each KB row once per distinct score, so three subunits of
    one enzyme that behave alike are not three successes. ``unrelated`` counts the
    directions called for biomarkers that belong to the *other* diseases. A
    procedure is informative only where the first beats the second.

    >>> summarize({"PAH": {"diet": "mixed", "entry": "PKU", "unrelated": {"orot": {"secretion": "INCREASED"}},
    ...     "readouts": [{"kb_ref": "x", "known": "INCREASED", "secretion": {"score": "AGREES"}}]}}, "secretion")
    {'recorded': {'AGREES': 1}, 'unrelated': {'INCREASED': 1}}
    """
    primary = [s for s in scenarios.values() if s["diet"] == PRIMARY_DIET]
    recorded = {
        (row["kb_ref"], row[method]["score"])
        for s in primary
        for row in s["readouts"]
        if method in row
    }
    unrelated = {
        (s["entry"], metabolite, calls[method])
        for s in primary
        for metabolite, calls in s["unrelated"].items()
        if method in calls
    }
    return {
        "recorded": dict(sorted(Counter(score for _, score in recorded).items())),
        "unrelated": dict(sorted(Counter(call for *_, call in unrelated).items())),
    }


_worker: dict[str, Any] = {}


def _start_worker(model_file: Path) -> None:
    _worker["model"] = bm.load_model(model_file)


def _run_job(job: tuple) -> dict[str, tuple[str, bm.Call]]:
    method, reactions, diet, settings, residual, metabolites = job
    return predict(
        _worker["model"], method, reactions, dict(diet), settings, residual, metabolites
    )


def run_config(
    config: dict[str, Any],
    model_file: Path,
    settings: bm.Settings | None = None,
    workers: int = 4,
) -> dict[str, Any]:
    """Every scenario in a config, with the unrelated-biomarker control.

    Genes that take out the same reactions, such as two subunits of one enzyme,
    share a job.
    """
    settings = settings or settings_of(config)
    own, everything = own_and_other(config)
    model = bm.load_model(model_file)
    lost, jobs = {}, {}
    for name, scenario in config["scenarios"].items():
        lost[name] = bm.gene_reactions(model, scenario["entrez_id"])
        mine = {m for entry, m in own if entry == scenario["entry"]}
        wanted = everything if scenario["diet"] == PRIMARY_DIET else mine
        diet = tuple(config["diets"][scenario["diet"]]["uptake"].items())
        for method in methods_for(scenario):
            jobs[name, method] = (
                method,
                tuple(lost[name]),
                diet,
                settings,
                scenario.get("residual_activity", 0.0),
                tuple(sorted(wanted)),
            )
    # Longest first, so that no worker is left alone with a big job at the end.
    distinct = sorted(
        set(jobs.values()),
        key=lambda j: (j[0] == "interval") * len(j[1]) * len(j[5]),
        reverse=True,
    )
    with ProcessPoolExecutor(
        workers, initializer=_start_worker, initargs=(model_file,)
    ) as pool:
        found = dict(zip(distinct, pool.map(_run_job, distinct), strict=True))
    scenarios = {}
    for name, scenario in config["scenarios"].items():
        calls = {method: found[jobs[name, method]] for method in methods_for(scenario)}
        unrelated: dict[str, dict[str, str]] = {}
        for method, by_metabolite in calls.items():
            for metabolite, (_, call) in by_metabolite.items():
                if (scenario["entry"], metabolite) not in own:
                    unrelated.setdefault(metabolite, {})[method] = call.direction
        scenarios[name] = {
            **{k: v for k, v in scenario.items() if k != "readouts"},
            "reactions_lost": lost[name],
            "readouts": scored_readouts(scenario, calls),
            "unrelated": unrelated,
        }
    return {
        "scenarios": scenarios,
        "summary": {method: summarize(scenarios, method) for method in METHODS},
    }


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def provenance(
    model_id: str, config: dict[str, Any], root: Path = Path()
) -> dict[str, str]:
    """Hashes of what a run depends on; a mismatch means the artifact is stale."""
    manifest = safe_load_path(root / config["model_manifest"])
    folder = model_registry.model_dir(model_id, root / model_registry.MODELS_DIR)
    return {
        "generator": "dismech.fba.runs",
        "config_sha256": _sha256(folder / model_registry.FBA_NAME),
        "model_sha256": manifest["bulk_files"][0]["sha256"],
    }


def write_results(model_id: str, results: dict[str, Any], root: Path = Path()) -> Path:
    """Write the committed artifact."""
    path = results_path(model_id, root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    return path


def check_citations(config: dict[str, Any], root: Path = Path()) -> list[str]:
    """Problems with the KB records a config cites: gone, or saying otherwise."""
    hp = read_table(root / HP_TABLE, "hp_id")
    entries: dict[str, dict] = {}

    def find(ref: str) -> dict | None:
        stem, anchor = ref.split(":", 1)
        section, name = anchor.split("#", 1)
        if stem not in entries:
            entries[stem] = safe_load_path(root / DISORDERS / f"{stem}.yaml")
        rows = entries[stem].get(SECTION_KEYS[section][0]) or []
        return next((row for row in rows if row["name"] == name), None)

    problems = []
    for label, scenario in config["scenarios"].items():
        if find(scenario["gene_ref"]) is None:
            problems.append(f"{label}: no such record {scenario['gene_ref']}")
        for readout in scenario["readouts"]:
            row = find(readout["kb_ref"])
            if row is None:
                problems.append(f"{label}: no such record {readout['kb_ref']}")
                continue
            hp_id = term_of(row.get("phenotype_term")).get("id", "")
            recorded = (
                hp[hp_id]["direction"]
                if hp_id in hp
                else direction_of(row.get("presence"))
            )
            if recorded != readout["known"]:
                problems.append(
                    f"{label}: {readout['kb_ref']} is {recorded} in kb/, {readout['known']} here"
                )
    return problems
