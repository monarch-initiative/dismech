"""``dismech fba``: flux-balance models of inborn errors of metabolism."""

from __future__ import annotations

import json
from pathlib import Path

import typer

from dismech import kb_cache, model_registry
from dismech.fba import full_run, leads, ontology_tables, recon, runs
from dismech.fba import gold_standard as gs
from dismech.fba.biomarkers import Settings
from dismech.oak_db import local_build_path, local_build_present
from dismech.repo_root import repo_root
from dismech.yaml_io import safe_load_path

app = typer.Typer(help="Flux-balance models of inborn errors of metabolism.")

GOLD_STANDARD = Path("exports/fba_gold_standard/iem_biomarkers.tsv")
MODEL_ID = typer.Option("Recon3D", "--model", help="Folder name under models/.")
WORKERS = typer.Option(4, min=1, help="Parallel processes.")


def _config(model_id: str, root: Path) -> dict:
    folder = model_registry.model_dir(model_id, root / model_registry.MODELS_DIR)
    return safe_load_path(folder / model_registry.FBA_NAME)


def _gold(
    root: Path, workers: int
) -> tuple[dict, list[gs.GoldRow], recon.ModelIndex, dict]:
    kb_cache.default_off()
    index = recon.ModelIndex.from_raw(recon.load_raw(recon.fetch(root)))
    hp = gs.read_table(root / gs.HP_DEFINITIONS, "hp_id")
    hgnc = gs.read_table(root / gs.HGNC_TABLE, "hgnc_id")
    entries = gs.load_iem_entries(root, workers)
    rows = [
        row
        for stem, entry in sorted(entries.items())
        for row in gs.gold_rows(stem, entry, index, hp, hgnc)
    ]
    return entries, rows, index, hgnc


@app.command("fetch")
def fetch_command() -> None:
    """Download the pinned model files that are absent, and check their hashes."""
    for manifest in recon.MANIFESTS.values():
        typer.echo(recon.fetch(repo_root(), manifest))


@app.command("coverage")
def coverage_command(workers: int = WORKERS) -> None:
    """Count the inborn errors, and how much of them the model can represent."""
    entries, rows, index, hgnc = _gold(repo_root(), workers)
    typer.echo(json.dumps(gs.coverage(entries, rows, index, hgnc), indent=2))


@app.command("gold-standard")
def gold_standard_command(
    out: Path = typer.Option(GOLD_STANDARD, "--out", "-o", help="Table to write."),
    all_rows: bool = typer.Option(
        False, "--all", help="Include biomarkers with no metabolite in the model."
    ),
    workers: int = WORKERS,
) -> None:
    """Export gene, disease, biomarker, direction and KB reference as a table."""
    root = repo_root()
    rows = [r for r in _gold(root, workers)[1] if all_rows or r.model_metabolite]
    gs.write_rows(rows, root / out)
    typer.echo(f"{len(rows)} rows -> {out}")


@app.command("run")
def run_command(
    model_id: str = MODEL_ID,
    healthy_fraction: float | None = typer.Option(None, help="Try another setting."),
    activity_threshold: float | None = typer.Option(None, help="Try another setting."),
    minimum_change: float | None = typer.Option(None, help="Try another setting."),
    workers: int = WORKERS,
) -> None:
    """Run every scenario and write the predictions.

    With any setting overridden, only the summary is printed and nothing is
    written: the committed predictions always use the config's settings.
    """
    root = repo_root()
    config = _config(model_id, root)
    base = runs.settings_of(config)
    tried = (healthy_fraction, activity_threshold, minimum_change)
    settings = Settings(
        *(
            default if value is None else value
            for value, default in zip(
                tried,
                (base.healthy_fraction, base.activity_threshold, base.minimum_change),
                strict=True,
            )
        )
    )
    results = runs.run_config(config, recon.fetch(root), settings, workers)
    typer.echo(json.dumps(results["summary"], indent=2))
    if settings == base:
        document = {
            "model_id": model_id,
            "provenance": runs.provenance(model_id, config, root),
            **results,
        }
        typer.echo(runs.write_results(model_id, document, root))


@app.command("survey")
def survey_command(workers: int = WORKERS) -> None:
    """Predict every scorable entry on every model, against random genes.

    Writes the tables under exports/fba_survey/. Needs HiGHS; `just fba-survey`
    supplies it.
    """
    kb_cache.default_off()
    root = repo_root()
    summary = full_run.write(root, full_run.run(root, workers))
    for model_id, figures in summary["models"].items():
        typer.echo(
            f"{model_id}: {figures['entries']} entries, {figures['tests']} tests"
        )
        for method, grades in figures["grades"].items():
            typer.echo(f"  {method}: {json.dumps(grades)}")
        typer.echo(f"  model gaps: {figures['model_gaps']}")


@app.command("refresh-leads")
def refresh_leads_command() -> None:
    """Rewrite the leads table after rewording a lead, without solving anything."""
    unscored = full_run.refresh_leads(repo_root())
    for lead in unscored:
        typer.echo(f"No model has scored: {lead}")
    if unscored:
        typer.echo("Nothing written. Run `just fba-survey`.")
        raise typer.Exit(1)
    typer.echo("Leads table rewritten; the model verdicts are unchanged.")


@app.command("check-leads")
def check_leads_command() -> None:
    """Check that each reviewed curation lead quotes the reference it cites."""
    root = repo_root()
    reviewed = safe_load_path(root / full_run.LEADS)["leads"]
    problems = leads.quote_problems(root, reviewed)
    for problem in problems:
        typer.echo(problem)
    if problems:
        raise typer.Exit(1)
    typer.echo(f"{len(reviewed)} reviewed leads, every quote found.")


@app.command("check")
def check_command(model_id: str = MODEL_ID) -> None:
    """Check that the KB records a config cites exist and say what it says."""
    root = repo_root()
    problems = runs.check_citations(_config(model_id, root), root)
    for problem in problems:
        typer.echo(problem)
    if problems:
        raise typer.Exit(1)
    typer.echo("Every cited record exists and has the direction the config gives.")


@app.command("refresh-ontology-tables")
def refresh_ontology_tables_command() -> None:
    """Rebuild the committed MONDO and HPO tables from local ontology builds."""
    missing = [
        name
        for name in ("mondo", "hp")
        if not local_build_present(f"sqlite:obo:{name}")
    ]
    if missing:
        typer.echo(
            f"Missing local builds; run: just fetch-ontology-dbs {' '.join(missing)}"
        )
        raise typer.Exit(2)
    root = repo_root()
    terms = ontology_tables.write_iem_terms(
        local_build_path("mondo"), root / gs.IEM_TERMS
    )
    defined = ontology_tables.write_hp_definitions(
        local_build_path("hp"), root / gs.HP_DEFINITIONS
    )
    typer.echo(f"{terms} MONDO terms, {defined} HPO definitions")
