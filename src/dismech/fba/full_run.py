"""The full survey: every scorable entry, on every model, with gaps and leads.

Ties together the gold standard, :mod:`dismech.fba.survey`,
:mod:`dismech.fba.diagnose` and :mod:`dismech.fba.leads`, and writes the tables
under ``exports/fba_survey/``. The plan is ``conf/fba_survey.yaml``.
"""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter, defaultdict
from collections.abc import Iterable, Mapping
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from dismech.fba import diagnose, leads, recon, survey
from dismech.fba import gold_standard as gs
from dismech.fba.biomarkers import Settings
from dismech.fba.network import Network
from dismech.fba.runs import settings_of
from dismech.yaml_io import safe_load_path

PLAN = Path("conf/fba_survey.yaml")
OUTPUT = Path("exports/fba_survey")
#: Curation leads that have been read against the entry and the cited paper.
LEADS = Path("conf/fba_curation_leads.yaml")
LEADS_TABLE = "curation_leads.tsv"
GLUCOSE, PALMITATE = "glc__D", "hdca"
CONFLICT_COLUMNS = ("model", "entry", "gene", "metabolite", "metabolite_name",
                    "recorded_direction", "secretion_predicted", "kb_refs")  # fmt: skip
DISAGREEMENTS = {"MISSED", "OPPOSITE", "NOT_TESTABLE"}


@dataclass(frozen=True)
class Session:
    """One model with the shared diet translated into its own metabolite ids."""

    model_id: str
    document: dict[str, Any]
    index: recon.ModelIndex
    alias: dict[str, str]
    uptake: dict[str, float]
    basal: dict[str, float]


def aliases(document: dict[str, Any]) -> dict[str, str]:
    """BiGG names to this model's extracellular metabolites, or to any others.

    >>> aliases({"metabolites": [
    ...     {"id": "MAM1_c", "annotation": {"bigg.metabolite": ["phe__L"]}},
    ...     {"id": "phpyr_e", "annotation": {}}]})
    {'phpyr': 'phpyr', 'phe__L': 'MAM1'}
    """
    found: dict[str, str] = {}
    ordered = sorted(document["metabolites"], key=lambda m: m["id"][-1] != "e")
    for metabolite in ordered:
        base = metabolite["id"][:-2]
        for name in [base, *metabolite["annotation"].get("bigg.metabolite", [])]:
            if not base.startswith("MAM") or name != base:
                found.setdefault(name, base)
    return found


def open_session(
    model_id: str, diets: dict[str, Any], diet: str, root: Path
) -> Session:
    """Load a model and translate the diet, failing on a nutrient it cannot name."""
    document = recon.load_model(model_id, root)
    index = recon.ModelIndex.from_raw(document)
    alias = aliases(document)

    def translate(uptake: dict[str, float]) -> dict[str, float]:
        unknown = [n for n in uptake if alias.get(n) not in index.exchanged]
        if unknown:
            raise ValueError(f"{model_id} has no exchange for {', '.join(unknown)}")
        return {alias[n]: limit for n, limit in uptake.items()}

    return Session(model_id, document, index, alias,
                   translate(diets[diet]["uptake"]), translate(diets["basal"]))  # fmt: skip


def edges_into(entry: dict[str, Any], names: Iterable[str]) -> list[str]:
    """Pathograph edges that end at a recorded biomarker, as ``node -> biomarker``.

    >>> edges_into({"pathophysiology": [{"name": "Loss", "downstream": [{"target": "Blood X"}]}]},
    ...            ["Blood X"])
    ['Loss -> Blood X']
    """
    wanted = set(names)
    return sorted(
        {
            f"{node['name']} -> {edge['target']}"
            for node in entry.get("pathophysiology") or []
            for edge in node.get("downstream") or []
            if edge.get("target") in wanted
        }
    )


_worker: dict[str, Any] = {}


def _start(session: Session, settings: Settings) -> None:
    network = Network(session.document)
    network.feed(session.uptake)
    glucose, fat = session.alias[GLUCOSE], session.alias[PALMITATE]
    from_fat = diagnose.makes_glucose_from_fat(network, glucose, fat, session.basal)
    _worker.update(
        network=network, settings=settings, impossible={glucose} if from_fat else set()
    )


def _explain(test: survey.Test) -> diagnose.Diagnosis:
    return diagnose.explain(
        _worker["network"], test, _worker["settings"], _worker["impossible"]
    )


def explain_all(
    session: Session, tests: list[survey.Test], settings: Settings, workers: int
) -> list[diagnose.Diagnosis]:
    """A diagnosis for each test."""
    with ProcessPoolExecutor(
        workers, initializer=_start, initargs=(session, settings)
    ) as pool:
        return list(pool.map(_explain, tests))


def prediction_row(
    session: Session, record: dict[str, Any], entry: dict[str, Any]
) -> dict[str, Any]:
    """One line of ``predictions.tsv``."""
    test: survey.Test = record["test"]
    row = {
        "model": session.model_id,
        "entry": test.entry,
        "gene": test.gene,
        "entrez_id": test.entrez_id,
        "metabolite": test.metabolite,
        "metabolite_name": session.index.names[test.metabolite],
        "recorded_direction": test.direction,
        "reactions_lost": len(record["reactions_lost"]),
    }
    for method in survey.METHODS:
        found = record[method]
        row |= {
            f"{method}_grade": found["grade"],
            f"{method}_predicted": found["call"].direction,
            f"{method}_healthy": "|".join(map(str, found["call"].healthy)),
            f"{method}_disease": "|".join(map(str, found["call"].disease)),
            f"{method}_background_rank": found["rank"],
            f"{method}_draws_beaten": found["draws_beaten"],
        }
    names = [ref.split("#", 1)[1] for ref in test.kb_refs]
    return row | {
        "pathograph_edges": "; ".join(edges_into(entry, names)),
        "kb_refs": "|".join(test.kb_refs),
    }


def write_table(
    path: Path, rows: list[dict[str, Any]], columns: Iterable[str] | None = None
) -> None:
    """Rows as a tab-separated table; ``columns`` is needed when there may be none."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, list(columns or rows[0]), delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def provenance(plan: dict[str, Any], root: Path) -> dict[str, Any]:
    """Hashes of the plan, the settings and the pinned files."""
    return {
        "generator": "dismech.fba.full_run",
        "plan_sha256": _sha256(root / PLAN),
        "leads_sha256": _sha256(root / LEADS),
        "settings_sha256": _sha256(root / plan["settings_from"]),
        "models": {
            m: [
                f["sha256"]
                for f in safe_load_path(root / recon.MANIFESTS[m])["bulk_files"]
            ]
            for m in plan["models"]
        },
    }


def causal_entrez(
    entries: dict[str, dict], index: recon.ModelIndex, hgnc: dict
) -> set[str]:
    """Every gene that causes an inborn error in dismech; none may be background."""
    return {
        gs.entrez_id(gene, symbol, index, hgnc)
        for entry in entries.values()
        for gene, symbol in gs.causal_genes(entry).items()
    }


def unattributed_tests(rows: Iterable[gs.GoldRow]) -> list[survey.Test]:
    """Tests for biomarkers whose entry does not say which causal gene they belong to."""
    assumed = [
        replace(row, gene_attribution="ASSUMED")
        for row in rows
        if row.gene_attribution == "UNRESOLVED"
    ]
    return survey.build_tests(assumed)[0]


def lead_tests(
    session: Session, reviewed: list[dict[str, Any]], hgnc: dict
) -> dict[int, survey.Test]:
    """A test for each reviewed lead whose gene and metabolite this model has."""
    by_symbol = {row["symbol"]: row["entrez_id"] for row in hgnc.values()}
    network_genes = session.index.reactions_by_gene
    tests = {}
    for position, lead in enumerate(reviewed):
        metabolite = session.alias.get(lead["metabolite"])
        # A gene renamed since the HGNC table was built is found by the model's symbol.
        entrez = by_symbol.get(lead["gene"]) or session.index.entrez_by_symbol.get(
            lead["gene"], ""
        )
        if metabolite and entrez in network_genes:
            tests[position] = survey.Test(
                lead["entry"], lead["entry"], lead["gene"], entrez, metabolite,
                lead["direction"], (lead["biomarker"],),
            )  # fmt: skip
    return tests


def attribution_leads(
    session: Session, results: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Biomarkers that move strongly for some of an entry's genes and not for others."""
    grouped: dict[tuple[str, str], dict[str, dict[str, Any]]] = defaultdict(dict)
    for record in results:
        test = record["test"]
        grouped[test.entry, test.metabolite][test.gene] = record
    found = []
    for (entry, metabolite), by_gene in sorted(grouped.items()):
        grades = {gene: r["secretion"]["grade"] for gene, r in by_gene.items()}
        strong = sorted(g for g, grade in grades.items() if grade == "STRONG")
        still = sorted(g for g, grade in grades.items() if grade in DISAGREEMENTS)
        if strong and still:
            test = by_gene[strong[0]]["test"]
            found.append(
                {
                    "model": session.model_id,
                    "entry": entry,
                    "metabolite": metabolite,
                    "metabolite_name": session.index.names[metabolite],
                    "recorded_direction": test.direction,
                    "moves_with": "|".join(strong),
                    "does_not_move_with": "|".join(still),
                    "kb_refs": "|".join(test.kb_refs),
                }
            )
    return found


def direction_conflicts(
    session: Session, rows: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Recorded directions opposite to what losing the reaction does to its own reactants."""
    network = Network(session.document)
    skip = leads.carriers(network)
    return [
        row
        for row in rows
        if row["secretion_grade"] == "OPPOSITE"
        and (
            implied := leads.handled(
                network, network.lost_reactions(row["entrez_id"]), skip
            ).get(row["metabolite"])
        )
        and implied != row["recorded_direction"]
    ]


def survey_model(
    session: Session,
    entries: dict[str, dict],
    plan: dict[str, Any],
    settings: Settings,
    root: Path,
    workers: int,
) -> dict[str, Any]:
    """Everything for one model: predictions, diagnoses and attribution leads."""
    hp = gs.read_table(root / gs.HP_DEFINITIONS, "hp_id")
    hgnc = gs.read_table(root / gs.HGNC_TABLE, "hgnc_id")
    rows = [
        row
        for stem, entry in sorted(entries.items())
        for row in gs.gold_rows(stem, entry, session.index, hp, hgnc)
    ]
    skipped = {(e["entry"], e["gene"]) for e in plan["gain_of_function"]}
    rows = [r for r in rows if (r.kb_ref.split(":", 1)[0], r.gene) not in skipped]
    tests, contradictory = survey.build_tests(rows)
    unattributed = unattributed_tests(rows)
    reviewed = lead_tests(session, safe_load_path(root / LEADS)["leads"], hgnc)
    outcome = survey.run(
        session.document,
        session.uptake,
        tests + unattributed + list(reviewed.values()),
        survey.Background(**plan["background"]),
        settings,
        causal_entrez(entries, session.index, hgnc),
        workers,
    )
    scored = outcome["results"][: len(tests)]
    split = len(tests) + len(unattributed)
    failed = [r for r in scored if r["secretion"]["grade"] in DISAGREEMENTS]
    causes = explain_all(session, [r["test"] for r in failed], settings, workers)
    names = session.index.names
    diagnosed = [
        diagnose.as_row(
            session.model_id,
            r["test"],
            r["secretion"]["grade"],
            cause,
            names[r["test"].metabolite],
        )
        for r, cause in zip(failed, causes, strict=True)
    ]
    predictions = [prediction_row(session, r, entries[r["test"].entry]) for r in scored]
    return {
        "scored": scored,
        "predictions": predictions,
        "diagnosed": diagnosed,
        "unattributed": attribution_leads(
            session, outcome["results"][len(tests) : split]
        ),
        "conflicts": direction_conflicts(session, predictions),
        "contradictory": contradictory,
        "gain_of_function": sorted(skipped),
        "lead_grades": {
            position: r["secretion"]["grade"]
            for position, r in zip(reviewed, outcome["results"][split:], strict=True)
        },
        "background": outcome["background"],
        "background_calls": outcome["background_calls"],
    }


def strong_everywhere(found: dict[str, Any]) -> list[tuple[str, str, str]]:
    """``(entry, gene, KB rows)`` graded strong by the primary procedure on every model."""
    per_model = [
        {
            (r["entry"], r["gene"], r["kb_refs"])
            for r in f["predictions"]
            if r["secretion_grade"] == "STRONG"
        }
        for f in found.values()
    ]
    return sorted(set.intersection(*per_model))


def model_summary(
    result: dict[str, Any], shared: set[tuple[str, str]]
) -> dict[str, Any]:
    """The figures the report quotes for one model.

    ``shared`` holds the ``(entry, gene)`` pairs scored on every model, so that the
    models can also be compared on the same entries.
    """
    scored = result["scored"]
    common = [r for r in scored if (r["test"].entry, r["test"].gene) in shared]
    causes = Counter(row["cause"] for row in result["diagnosed"])
    gaps = [row for row in result["diagnosed"] if row["cause"] in diagnose.MODEL_GAPS]
    return {
        "entries": len({r["test"].entry for r in scored}),
        "tests": len(scored),
        "left_out_as_contradictory": len(result["contradictory"]),
        "left_out_as_gain_of_function": len(result["gain_of_function"]),
        "grades": {m: survey.rates(scored, m) for m in survey.METHODS},
        "grades_on_entries_shared_by_all_models": {
            "tests": len(common),
            **{m: survey.rates(common, m) for m in survey.METHODS},
        },
        "agreements_expected_from_an_unrelated_gene": survey.expected_by_chance(scored),
        "strong_in_every_draw": sum(
            r["secretion"]["grade"] == "STRONG"
            and r["secretion"]["draws_beaten"] == len(result["background"])
            for r in scored
        ),
        "background_calls": dict(sorted(result["background_calls"].items())),
        "background_genes": result["background"],
        "causes_of_disagreement": dict(causes.most_common()),
        "model_gaps": len(gaps),
        "distinct_missing_pieces": len(
            {
                (r["cause"], r["missing_piece"], r["gene"] * (r["cause"] == "ISOZYME"))
                for r in gaps
            }
        ),
        "model_gaps_with_a_confirmed_fix": sum(
            r["fix_confirmed"] == "yes" for r in gaps
        ),
    }


def run(root: Path, workers: int) -> dict[str, Any]:
    """The whole survey, one result per model."""
    plan = safe_load_path(root / PLAN)
    config = safe_load_path(root / plan["settings_from"])
    entries = gs.load_iem_entries(root, workers)
    found = {}
    for model_id in plan["models"]:
        session = open_session(model_id, config["diets"], plan["diet"], root)
        found[model_id] = survey_model(
            session, entries, plan, settings_of(config), root, workers
        )
    return found


def lead_key(lead: Mapping[str, Any]) -> tuple[str, ...]:
    """What a lead's model verdicts depend on; its prose is not part of it."""
    return tuple(lead[k] for k in ("entry", "gene", "metabolite", "direction"))


def lead_rows(
    reviewed: list[dict[str, Any]], verdicts: Mapping[tuple[str, ...], dict[str, str]]
) -> list[dict[str, Any]]:
    """The reviewed leads as table rows, each with every model's verdict.

    >>> lead = dict(entry="E", kind="K", gene="G", biomarker="B", metabolite="m",
    ...             direction="INCREASED", reference="R", quote="Q", entry_has="H", problem="P")
    >>> [row] = lead_rows([lead], {("E", "G", "m", "INCREASED"): {"Recon3D": "WEAK"}})
    >>> row["Recon3D"], row["kb_file"]
    ('WEAK', 'kb/disorders/E.yaml')
    """
    first = ("entry", "kind", "gene", "biomarker", "metabolite", "direction")
    return [
        {
            **{k: lead[k] for k in first},
            "not_genes": "|".join(lead.get("not_genes", [])),
            **verdicts[lead_key(lead)],
            "kb_file": f"{gs.DISORDERS}/{lead['entry']}.yaml",
            **{k: lead[k] for k in ("reference", "quote", "entry_has", "problem")},
        }
        for lead in reviewed
    ]


def lead_columns(models: Iterable[str]) -> list[str]:
    """The leads table's columns, which it needs even when every lead is fixed.

    >>> lead_columns(["Recon3D"])[5:9]
    ['direction', 'not_genes', 'Recon3D', 'kb_file']
    """
    return [
        *("entry", "kind", "gene", "biomarker", "metabolite", "direction"),
        "not_genes",
        *models,
        *("kb_file", "reference", "quote", "entry_has", "problem"),
    ]


def refresh_leads(root: Path) -> list[str]:
    """Rewrite the leads table after an edit, keeping the committed model verdicts.

    Returns the leads that no model has scored. If there are any, nothing is written:
    they need the full survey.
    """
    out = root / OUTPUT
    summary = json.loads((out / "summary.json").read_text(encoding="utf-8"))
    with (out / LEADS_TABLE).open(encoding="utf-8", newline="") as handle:
        verdicts = {
            lead_key(row): {m: row[m] for m in summary["models"]}
            for row in csv.DictReader(handle, delimiter="\t")
        }
    reviewed = safe_load_path(root / LEADS)["leads"]
    unscored = [" ".join(k) for k in map(lead_key, reviewed) if k not in verdicts]
    if not unscored:
        write_table(
            out / LEADS_TABLE,
            lead_rows(reviewed, verdicts),
            lead_columns(summary["models"]),
        )
        summary["reviewed_curation_leads"] = len(reviewed)
        summary["provenance"]["leads_sha256"] = _sha256(root / LEADS)
        _write_summary(out, summary)
    return unscored


def _write_summary(out: Path, summary: dict[str, Any]) -> None:
    (out / "summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )


def write(root: Path, found: dict[str, Any]) -> dict[str, Any]:
    """Write the tables and return the summary."""
    out = root / OUTPUT
    pairs = [
        {(r["test"].entry, r["test"].gene) for r in f["scored"]} for f in found.values()
    ]
    shared = set.intersection(*pairs)
    write_table(
        out / "predictions.tsv", [r for f in found.values() for r in f["predictions"]]
    )
    diagnosed = [r for f in found.values() for r in f["diagnosed"]]
    write_table(
        out / "model_gaps.tsv",
        [r for r in diagnosed if r["cause"] in diagnose.MODEL_GAPS],
    )
    write_table(
        out / "other_disagreements.tsv",
        [r for r in diagnosed if r["cause"] in diagnose.OTHER_CAUSES],
    )
    write_table(
        out / "unattributed_biomarkers.tsv",
        [r for f in found.values() for r in f["unattributed"]],
    )
    reviewed = safe_load_path(root / LEADS)["leads"]
    verdicts = {
        lead_key(lead): {
            m: f["lead_grades"].get(i, "NOT_IN_MODEL") for m, f in found.items()
        }
        for i, lead in enumerate(reviewed)
    }
    write_table(out / LEADS_TABLE, lead_rows(reviewed, verdicts), lead_columns(found))
    write_table(
        out / "direction_conflicts.tsv",
        [
            {k: row[k] for k in CONFLICT_COLUMNS}
            for f in found.values()
            for row in f["conflicts"]
        ],
        CONFLICT_COLUMNS,
    )
    undirected = leads.rows_without_direction(gs.load_iem_entries(root))
    write_table(out / "rows_without_direction.tsv", undirected)
    summary = {
        "reviewed_curation_leads": len(reviewed),
        "rows_without_direction": len(undirected),
        "provenance": provenance(safe_load_path(root / PLAN), root),
        "strong_on_every_model": len(strong_everywhere(found)),
        "models": {m: model_summary(f, shared) for m, f in found.items()},
    }
    _write_summary(out, summary)
    return summary
