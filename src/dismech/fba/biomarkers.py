"""Predict which way a biomarker moves when a gene is lost.

Two published procedures are implemented, with their published settings:

``secretion``
    The inborn-error analysis of the COBRA Toolbox (``performIEMAnalysis`` and
    ``checkIEM_WBM``). The healthy state must carry at least 75% of the largest
    total flux the gene's reactions can carry; the disease state carries none.
    The biomarker is read as the largest amount that can be secreted.

``interval``
    The exchange-interval comparison of PMID:19401675. Each reaction of the gene
    is forced to carry one unit of flux in turn, the whole range of the
    biomarker's exchange is compared with the knockout, and reactions vote.

Neither is fitted: no setting here was chosen by looking at a prediction.

COBRApy is not a dismech dependency. Run through ``just fba-run`` and
``just test-fba``, which add a pinned copy with ``uv run --with``.
"""

from __future__ import annotations

import gzip
import math
from collections import Counter
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import cobra

TOLERANCE = 1e-6
UNLIMITED = 1000.0


@dataclass(frozen=True)
class Settings:
    """Published settings of the two procedures."""

    healthy_fraction: float = 0.75
    activity_threshold: float = 1.0
    minimum_change: float = 0.1


@dataclass(frozen=True)
class Call:
    """One prediction: the direction, and the healthy and disease values behind it."""

    direction: str
    healthy: tuple[float, ...] = ()
    disease: tuple[float, ...] = ()


def load_model(path: Path) -> cobra.Model:
    """The pinned COBRA JSON file as a COBRApy model."""
    from cobra.io import load_json_model

    with gzip.open(path, "rt", encoding="utf-8") as handle:
        return load_json_model(handle)


def toy_model() -> cobra.Model:
    """Food supplies A; gene ``1_AT1`` turns A into B; both can be secreted.

    It is phenylketonuria in miniature: without the gene A is left over and B is
    never made. Gene 2 is one of two isozymes for A -> C, so losing it alone
    changes nothing.
    """
    import cobra

    model = cobra.Model("toy")
    for name in "ABC":
        inside = cobra.Metabolite(f"{name}_c", compartment="c")
        outside = cobra.Metabolite(f"{name}_e", compartment="e")
        transport = cobra.Reaction(f"{name}t", lower_bound=-1000, upper_bound=1000)
        transport.add_metabolites({inside: -1, outside: 1})
        exchange = cobra.Reaction(f"EX_{name}_e", lower_bound=-1000, upper_bound=1000)
        exchange.add_metabolites({outside: -1})
        model.add_reactions([transport, exchange])
    for rid, product, rule in (("AB", "B_c", "1_AT1"), ("AC", "C_c", "2_AT1 or 3_AT1")):
        reaction = cobra.Reaction(rid, lower_bound=0, upper_bound=1000)
        reaction.add_metabolites(
            {model.metabolites.A_c: -1, model.metabolites.get_by_id(product): 1}
        )
        model.add_reactions([reaction])
        reaction.gene_reaction_rule = rule
    return model


def apply_diet(model: cobra.Model, diet: dict[str, float]) -> None:
    """Allow uptake of the listed nutrients only; anything may be secreted.

    Every other boundary reaction is closed to inflow, including the model's
    sinks, which would otherwise supply amino acids from nothing.

    >>> model = toy_model()
    >>> apply_diet(model, {"A": 10})
    >>> model.reactions.EX_A_e.bounds, model.reactions.EX_B_e.bounds
    ((-10, 1000), (0, 1000))
    """
    for reaction in model.boundary:
        reaction.lower_bound = 0
    for metabolite, limit in diet.items():
        model.reactions.get_by_id(f"EX_{metabolite}_e").lower_bound = -limit


def gene_reactions(model: cobra.Model, entrez_id: str) -> list[str]:
    """Reactions that stop when every transcript of a gene is lost.

    A reaction with a surviving isozyme is not affected.

    >>> gene_reactions(toy_model(), "1"), gene_reactions(toy_model(), "2")
    (['AB'], [])
    """
    from cobra.manipulation import knock_out_model_genes

    transcripts = [g.id for g in model.genes if g.id.split("_")[0] == entrez_id]
    with model:
        return sorted(r.id for r in knock_out_model_genes(model, transcripts))


def _maximum(
    model: cobra.Model,
    reactions: Iterable[str] | Mapping[str, float],
    sense: str = "max",
) -> float:
    """Optimal total flux through some reactions; NaN when the state is infeasible.

    A mapping gives each reaction a weight; a plain list weighs them all as one.
    """
    weights = (
        reactions if isinstance(reactions, Mapping) else dict.fromkeys(reactions, 1.0)
    )
    model.objective = {model.reactions.get_by_id(r): w for r, w in weights.items()}
    model.objective_direction = sense
    # Rounding hides solver noise, and adding zero turns -0.0 into 0.0.
    return round(model.slim_optimize(error_value=math.nan), 4) + 0.0


def _orientation(model: cobra.Model, reaction_ids: Iterable[str]) -> dict[str, float]:
    """1 for a reaction that can run left to right, -1 for one that only runs back.

    Which way a reversible reaction is written is a convention of the model.
    Reactions that cannot run at all are left out.
    """
    signs = {}
    for rid in reaction_ids:
        if _maximum(model, [rid]) > TOLERANCE:
            signs[rid] = 1.0
        elif _maximum(model, [rid], "min") < -TOLERANCE:
            signs[rid] = -1.0
    return signs


def _hold_total(model: cobra.Model, weights: Mapping[str, float], low: float | None,
                high: float | None) -> None:  # fmt: skip
    total = sum(
        w * model.reactions.get_by_id(r).flux_expression for r, w in weights.items()
    )
    model.add_cons_vars(model.problem.Constraint(total, lb=low, ub=high))


def add_readout(model: cobra.Model, metabolite: str, compartment: str = "c") -> str:
    """The reaction a biomarker is read from.

    Its exchange reaction, or, for a metabolite that never leaves the cell, a new
    demand reaction that lets it accumulate.

    >>> model = toy_model()
    >>> add_readout(model, "B")
    'EX_B_e'
    >>> model.remove_reactions(["EX_B_e"])
    >>> add_readout(model, "B")
    'DM_B_c'
    """
    exchange = f"EX_{metabolite}_e"
    if exchange in model.reactions:
        return exchange
    demand = f"DM_{metabolite}_{compartment}"
    if demand not in model.reactions:
        model.add_boundary(
            model.metabolites.get_by_id(f"{metabolite}_{compartment}"),
            type="demand",
            reaction_id=demand,
        )
    return demand


def _exceeds(a: float, b: float, minimum_change: float) -> bool:
    return b - a > max(TOLERANCE, minimum_change * max(abs(a), abs(b)))


def compare(
    healthy: tuple[float, ...], disease: tuple[float, ...], minimum_change: float
) -> str:
    """Direction of change between two readings, or two intervals.

    An interval moves up when at least one bound rises and neither falls.

    >>> compare((9.0,), (10.0,), 0.1), compare((8.0,), (10.0,), 0.1)
    ('UNCHANGED', 'INCREASED')
    >>> compare((-10.0, -1.0), (-10.0, 0.0), 0.1)
    'INCREASED'
    >>> compare((-5.0, 5.0), (0.0, 0.0), 0.1)
    'UNCHANGED'
    """
    pairs = list(zip(healthy, disease, strict=True))
    up = any(_exceeds(h, d, minimum_change) for h, d in pairs)
    down = any(_exceeds(d, h, minimum_change) for h, d in pairs)
    if up == down:
        return "UNCHANGED"
    return "INCREASED" if up else "DECREASED"


def predict_secretion(
    model: cobra.Model,
    reactions: list[str],
    readouts: list[str],
    settings: Settings = Settings(),
    residual: float = 0.0,
) -> dict[str, Call]:
    """The COBRA Toolbox procedure. ``residual`` is the activity left, 0 to 1.

    Readings are net secretion, so a nutrient the healthy state must consume
    reads negative, and rises to zero when nothing consumes it any more.

    >>> model = toy_model(); apply_diet(model, {"A": 10})
    >>> calls = predict_secretion(model, ["AB"], ["EX_A_e", "EX_B_e", "EX_C_e"])
    >>> [(r, c.direction, c.healthy, c.disease) for r, c in calls.items()][:2]
    [('EX_A_e', 'INCREASED', (-7.5,), (0.0,)), ('EX_B_e', 'DECREASED', (10.0,), (0.0,))]
    >>> predict_secretion(model, ["AB"], ["EX_B_e"], residual=0.5)["EX_B_e"].disease
    (5.0,)
    """
    with model:
        working = _orientation(model, reactions)
        capacity = _maximum(model, working) if working else 0.0
    if not capacity > TOLERANCE:
        return dict.fromkeys(readouts, Call("NOT_TESTABLE"))
    with model:
        _hold_total(model, working, settings.healthy_fraction * capacity, None)
        healthy = {r: _maximum(model, [r]) for r in readouts}
    with model:
        if residual:
            # Each reaction is limited as well as the total: two reversible reactions
            # running against each other would otherwise cancel out in the sum.
            ranges = _intervals(model, reactions)
            for rid, (low, high) in ranges.items():
                model.reactions.get_by_id(rid).bounds = (
                    min(0.0, residual * low),
                    max(0.0, residual * high),
                )
            _hold_total(model, working, -residual * capacity, residual * capacity)
        else:
            for rid in reactions:
                model.reactions.get_by_id(rid).bounds = (0, 0)
        disease = {r: _maximum(model, [r]) for r in readouts}
    return {
        r: Call(
            compare((healthy[r],), (disease[r],), settings.minimum_change),
            (healthy[r],),
            (disease[r],),
        )
        for r in readouts
    }


def _intervals(
    model: cobra.Model, readouts: list[str]
) -> dict[str, tuple[float, float]]:
    return {r: (_maximum(model, [r], "min"), _maximum(model, [r])) for r in readouts}


def predict_interval(
    model: cobra.Model,
    reactions: list[str],
    readouts: list[str],
    settings: Settings = Settings(),
) -> dict[str, Call]:
    """The exchange-interval procedure.

    A reaction is forced backwards only if it cannot run forwards. Reactions that
    predict opposite directions are settled by majority, and a tie is no change.
    The healthy interval reported is that of the first reaction behind the call.

    >>> model = toy_model(); apply_diet(model, {"A": 10})
    >>> calls = predict_interval(model, ["AB"], ["EX_A_e", "EX_B_e"])
    >>> calls["EX_A_e"]
    Call(direction='INCREASED', healthy=(-10.0, -1.0), disease=(-10.0, 0.0))
    >>> calls["EX_B_e"].direction
    'DECREASED'
    """
    with model:
        for rid in reactions:
            model.reactions.get_by_id(rid).bounds = (0, 0)
        disease = _intervals(model, readouts)
    healthy = []
    for rid in reactions:
        with model:
            reaction = model.reactions.get_by_id(rid)
            step = settings.activity_threshold
            if _maximum(model, [rid]) >= step - TOLERANCE:
                reaction.lower_bound = step
            elif _maximum(model, [rid], "min") <= -step + TOLERANCE:
                reaction.upper_bound = -step
            else:
                continue
            healthy.append(_intervals(model, readouts))
    if not healthy:
        return dict.fromkeys(readouts, Call("NOT_TESTABLE"))
    calls = {}
    for r in readouts:
        votes = [compare(h[r], disease[r], settings.minimum_change) for h in healthy]
        count = Counter(v for v in votes if v != "UNCHANGED")
        up, down = count["INCREASED"], count["DECREASED"]
        winner = (
            "UNCHANGED" if up == down else "INCREASED" if up > down else "DECREASED"
        )
        shown = healthy[votes.index(winner)] if winner in votes else healthy[0]
        calls[r] = Call(winner, shown[r], disease[r])
    return calls


def score(predicted: str, known: str) -> str:
    """How a prediction compares with the direction recorded in the KB.

    >>> [score(p, "INCREASED") for p in ("INCREASED", "DECREASED", "UNCHANGED", "NOT_TESTABLE")]
    ['AGREES', 'OPPOSITE', 'MISSED', 'NOT_TESTABLE']
    """
    if predicted == "NOT_TESTABLE":
        return "NOT_TESTABLE"
    if predicted == known:
        return "AGREES"
    return "MISSED" if predicted == "UNCHANGED" else "OPPOSITE"
