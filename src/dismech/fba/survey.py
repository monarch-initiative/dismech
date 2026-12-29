"""Score every inborn error whose biomarker is tied to a gene, against a background.

One test is one entry, causal gene, model metabolite and recorded direction. Each
is predicted with the two published procedures of :mod:`dismech.fba.biomarkers`,
and then compared with the loss of random unrelated genes: a match is **strong**
only when few of those genes move the same biomarker the same way by as much.

The background is fixed before any result is seen. Genes are drawn with a seed
from those that cause no inborn error in dismech, whose loss stops at least one
reaction, and whose reactions can carry flux on the diet. The last two conditions
make the background harder to beat, since a gene that does nothing in the model
moves nothing. Two genes that stop the same reactions count once.
"""

from __future__ import annotations

import math
import random
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from typing import Any

from dismech.fba.biomarkers import Call, Settings, compare, score
from dismech.fba.gold_standard import GoldRow
from dismech.fba.network import TOLERANCE, Network

METHODS = ("secretion", "interval")
Procedure = Callable[[Network, list[str], Iterable[str], Settings], dict[str, Call]]


@dataclass(frozen=True)
class Test:
    """One recorded biomarker to be predicted, with every KB row that states it."""

    entry: str
    disease: str
    gene: str
    entrez_id: str
    metabolite: str
    direction: str
    kb_refs: tuple[str, ...]


@dataclass(frozen=True)
class Background:
    """How the random genes are drawn, and how rare a strong match must be."""

    seed: int = 20261227
    draws: int = 5
    genes_per_draw: int = 20
    alpha: float = 0.05


def build_tests(
    rows: Iterable[GoldRow],
) -> tuple[list[Test], list[tuple[str, str, str]]]:
    """Tests, and the ``(entry, gene, metabolite)`` sets left out as contradictory.

    A single-cell model has one reading per metabolite, so a metabolite recorded
    as raised in one row and lowered in another cannot be scored.

    >>> def row(direction, metabolite="phe__L", attribution="SINGLE_GENE"):
    ...     return GoldRow("PAH", "hgnc:8582", "5053", 1, "PKU", "", "x", "", direction, "",
    ...                    metabolite, True, "CHEBI", attribution, "", "PKU:biochemical#x")
    >>> tests, left_out = build_tests([row("INCREASED"), row("INCREASED")])
    >>> len(tests), tests[0].direction, left_out
    (1, 'INCREASED', [])
    >>> build_tests([row("INCREASED"), row("DECREASED")])
    ([], [('PKU', 'PAH', 'phe__L')])
    >>> build_tests([row("INCREASED", attribution="UNRESOLVED"), row("INCREASED", "")])
    ([], [])
    """
    grouped: dict[tuple[str, str, str], list[GoldRow]] = defaultdict(list)
    for row in rows:
        if (
            row.model_metabolite
            and row.model_reactions
            and row.gene_attribution != "UNRESOLVED"
        ):
            entry = row.kb_ref.split(":", 1)[0]
            grouped[entry, row.gene, row.model_metabolite].append(row)
    tests, contradictory = [], []
    for (entry, gene, metabolite), found in sorted(grouped.items()):
        directions = {row.direction for row in found}
        if len(directions) > 1:
            contradictory.append((entry, gene, metabolite))
            continue
        refs = tuple(sorted({row.kb_ref for row in found}))
        tests.append(
            Test(
                entry,
                found[0].disease,
                gene,
                found[0].entrez_id,
                metabolite,
                directions.pop(),
                refs,
            )
        )
    return tests, contradictory


def change(call: Call) -> float:
    """Signed change from health to disease, as a share of the larger reading.

    For an interval it is the change of whichever end moves most.

    >>> change(Call("INCREASED", (2.5,), (10.0,))), change(Call("DECREASED", (10.0,), (0.0,)))
    (0.75, -1.0)
    >>> change(Call("INCREASED", (-10.0, -1.0), (-10.0, 0.0))), change(Call("UNCHANGED"))
    (1.0, 0.0)
    """
    shares = [
        (after - before) / max(abs(before), abs(after))
        for before, after in zip(call.healthy, call.disease, strict=True)
        if max(abs(before), abs(after)) > TOLERANCE
    ]
    return max(shares, key=abs, default=0.0)


def background_rank(observed: Call, background: list[Call]) -> float:
    """Share of the background, counting the gene itself, that does as well.

    >>> up = Call("INCREASED", (5.0,), (10.0,))
    >>> flat = Call("UNCHANGED", (10.0,), (10.0,))
    >>> background_rank(up, [flat] * 19), background_rank(up, [flat] * 18 + [up])
    (0.05, 0.1)
    """
    size = abs(change(observed))
    rivals = sum(
        other.direction == observed.direction and abs(change(other)) >= size - TOLERANCE
        for other in background
    )
    return (1 + rivals) / (1 + len(background))


def grade(observed: Call, known: str, rank: float, alpha: float) -> str:
    """``STRONG`` or ``WEAK`` for an agreement, else how it failed.

    >>> grade(Call("INCREASED"), "INCREASED", 0.01, 0.05), grade(Call("INCREASED"), "INCREASED", 0.2, 0.05)
    ('STRONG', 'WEAK')
    >>> grade(Call("UNCHANGED"), "INCREASED", 1.0, 0.05)
    'MISSED'
    """
    outcome = score(observed.direction, known)
    if outcome != "AGREES":
        return outcome
    return "STRONG" if rank <= alpha else "WEAK"


def _secretion(
    network: Network,
    reactions: list[str],
    metabolites: Iterable[str],
    settings: Settings,
) -> dict[str, Call]:
    """Largest secretion with the gene working, then lost."""
    readouts = {m: network.readout(m) for m in metabolites}
    working = network.orientation(reactions)
    if not working:
        return dict.fromkeys(readouts, Call("NOT_TESTABLE"))
    capacity = network.maximum(working)
    with network.total_at_least(working, settings.healthy_fraction * capacity):
        healthy = {m: network.maximum([r]) for m, r in readouts.items()}
    disease = {m: network.maximum_without(r, reactions) for m, r in readouts.items()}
    return {
        m: Call(
            compare((healthy[m],), (disease[m],), settings.minimum_change),
            (healthy[m],),
            (disease[m],),
        )
        for m in readouts
    }


def _ranges(
    network: Network, readouts: dict[str, str]
) -> dict[str, tuple[float, float]]:
    return {
        m: (network.minimum([r]), network.maximum([r])) for m, r in readouts.items()
    }


def _interval(
    network: Network,
    reactions: list[str],
    metabolites: Iterable[str],
    settings: Settings,
) -> dict[str, Call]:
    """Range of exchange with each reaction forced to run, then with the gene lost."""
    readouts = {m: network.readout(m) for m in metabolites}
    step = settings.activity_threshold
    with network.limits(dict.fromkeys(reactions, (0.0, 0.0))):
        disease = _ranges(network, readouts)
    healthy = []
    for rid in reactions:
        low, high = network.bounds[rid]
        if network.maximum([rid]) >= step - TOLERANCE:
            forced = (step, high)
        elif network.minimum([rid]) <= -step + TOLERANCE:
            forced = (low, -step)
        else:
            continue
        with network.limits({rid: forced}):
            healthy.append(_ranges(network, readouts))
    if not healthy:
        return dict.fromkeys(readouts, Call("NOT_TESTABLE"))
    calls = {}
    for m in readouts:
        votes = [compare(h[m], disease[m], settings.minimum_change) for h in healthy]
        count = Counter(votes)
        up, down = count["INCREASED"], count["DECREASED"]
        winner = (
            "UNCHANGED" if up == down else "INCREASED" if up > down else "DECREASED"
        )
        shown = healthy[votes.index(winner)] if winner in votes else healthy[0]
        calls[m] = Call(winner, shown[m], disease[m])
    return calls


def _one_outlet_at_a_time(core: Procedure, network: Network, reactions: list[str],
                          metabolites: Iterable[str], settings: Settings) -> dict[str, Call]:  # fmt: skip
    """Read biomarkers that leave the cell together, and each of the others alone.

    A way out opened for one biomarker is a drain on the whole network, and must not
    be there when another is read.
    """
    wanted = list(metabolites)
    calls = core(
        network, reactions, [m for m in wanted if m in network.exchange], settings
    )
    for metabolite in wanted:
        if metabolite not in network.exchange:
            with network.outlet(metabolite):
                calls |= core(network, reactions, [metabolite], settings)
    return {m: calls[m] for m in wanted}


def secretion(
    network: Network,
    reactions: list[str],
    metabolites: Iterable[str],
    settings: Settings,
) -> dict[str, Call]:
    """:func:`dismech.fba.biomarkers.predict_secretion` for a full knockout.

    >>> from dismech.fba.network import toy_document
    >>> network = Network(toy_document()); network.feed({"A": 10})
    >>> calls = secretion(network, ["AB"], ["A", "B"], Settings())
    >>> calls["A"], calls["B"].direction
    (Call(direction='INCREASED', healthy=(-7.5,), disease=(0.0,)), 'DECREASED')
    """
    return _one_outlet_at_a_time(_secretion, network, reactions, metabolites, settings)


def interval(
    network: Network,
    reactions: list[str],
    metabolites: Iterable[str],
    settings: Settings,
) -> dict[str, Call]:
    """:func:`dismech.fba.biomarkers.predict_interval`, on this solver.

    >>> from dismech.fba.network import toy_document
    >>> network = Network(toy_document()); network.feed({"A": 10})
    >>> interval(network, ["AB"], ["A"], Settings())["A"]
    Call(direction='INCREASED', healthy=(-10.0, -1.0), disease=(-10.0, 0.0))
    """
    return _one_outlet_at_a_time(_interval, network, reactions, metabolites, settings)


PROCEDURES = {"secretion": secretion, "interval": interval}


def draw_background(
    network: Network, plan: Background, excluded: set[str]
) -> list[list[tuple[str, tuple[str, ...]]]]:
    """Seeded draws of unrelated genes, each with the reactions it stops.

    >>> from dismech.fba.network import toy_document
    >>> network = Network(toy_document()); network.feed({"A": 10})
    >>> draw_background(network, Background(draws=1, genes_per_draw=2), excluded={"1"})
    Traceback (most recent call last):
    ...
    ValueError: only 0 eligible background genes, 2 needed
    >>> draw_background(network, Background(draws=1, genes_per_draw=1), excluded={"4"})
    [[('1', ('AB',))]]
    """
    genes = sorted(network.genes() - excluded)
    random.Random(plan.seed).shuffle(genes)
    needed = plan.draws * plan.genes_per_draw
    chosen: dict[tuple[str, ...], str] = {}
    for gene in genes:
        lost = tuple(network.lost_reactions(gene))
        if lost and lost not in chosen and network.orientation(lost):
            chosen[lost] = gene
        if len(chosen) == needed:
            break
    if len(chosen) < needed:
        raise ValueError(
            f"only {len(chosen)} eligible background genes, {needed} needed"
        )
    drawn = [(gene, lost) for lost, gene in chosen.items()]
    size = plan.genes_per_draw
    return [drawn[i : i + size] for i in range(0, needed, size)]


_worker: dict[str, Network] = {}


def _start(document: dict[str, Any], uptake: dict[str, float]) -> None:
    network = Network(document)
    network.feed(uptake)
    _worker["network"] = network


def _predict(
    job: tuple[str, tuple[str, ...], tuple[str, ...], Settings],
) -> dict[str, Call]:
    method, reactions, metabolites, settings = job
    return PROCEDURES[method](
        _worker["network"], list(reactions), metabolites, settings
    )


def run(
    document: dict[str, Any],
    uptake: dict[str, float],
    tests: list[Test],
    plan: Background,
    settings: Settings,
    excluded: set[str],
    workers: int = 4,
) -> dict[str, Any]:
    """Predict every test and the background, and grade each prediction."""
    network = Network(document)
    network.feed(uptake)
    draws = draw_background(network, plan, excluded)
    lost = {t.entrez_id: tuple(network.lost_reactions(t.entrez_id)) for t in tests}
    wanted: dict[tuple[str, ...], set[str]] = defaultdict(set)
    for test in tests:
        wanted[lost[test.entrez_id]].add(test.metabolite)
    subjects = [(r, tuple(sorted(m))) for r, m in wanted.items()]
    unrelated = [r for draw in draws for _, r in draw]
    found: dict[tuple[str, tuple[str, ...]], dict[str, Call]] = defaultdict(dict)

    def solve(pool: ProcessPoolExecutor, jobs: list[tuple]) -> None:
        jobs.sort(
            key=lambda j: (j[0] == "interval") * len(j[1]) * len(j[2]), reverse=True
        )
        for job, answer in zip(jobs, pool.map(_predict, jobs), strict=True):
            found[job[0], job[1]].update(answer)

    with ProcessPoolExecutor(
        workers, initializer=_start, initargs=(document, uptake)
    ) as pool:
        solve(
            pool, [(method, r, m, settings) for method in METHODS for r, m in subjects]
        )
        # Every biomarker gets a background with the primary procedure. The other is
        # ten times as costly, so it gets one where it agrees, which is where the
        # background decides something.
        needed_for = {
            "secretion": sorted({t.metabolite for t in tests}),
            "interval": sorted(
                {
                    t.metabolite
                    for t in tests
                    if found["interval", lost[t.entrez_id]][t.metabolite].direction
                    == t.direction
                }
            ),
        }
        solve(
            pool,
            [
                (m, r, tuple(ms), settings)
                for m, ms in needed_for.items()
                for r in unrelated
            ],
        )

    results = []
    for test in tests:
        reactions = lost[test.entrez_id]
        record: dict[str, Any] = {"test": test, "reactions_lost": reactions}
        for method in METHODS:
            call = found[method, reactions][test.metabolite]
            rivals = [
                [
                    found[method, r][test.metabolite]
                    for _, r in draw
                    if r != reactions and test.metabolite in found[method, r]
                ]
                for draw in draws
            ]
            pooled = [c for draw in rivals for c in draw]
            rank = background_rank(call, pooled)
            record[method] = {
                "call": call,
                "rank": round(rank, 4) if pooled else None,
                "grade": grade(call, test.direction, rank, plan.alpha),
                # How often an unrelated gene gives the recorded direction.
                "matching_share": sum(c.direction == test.direction for c in pooled)
                / max(1, len(pooled)),
                "draws_beaten": sum(
                    background_rank(call, d) <= 1 / (1 + len(d)) for d in rivals if d
                ),
            }
        results.append(record)
    return {
        "results": results,
        "background": [[gene for gene, _ in draw] for draw in draws],
        "background_calls": dict(
            Counter(
                call.direction
                for r in unrelated
                for call in found["secretion", r].values()
            )
        ),
    }


def rates(results: list[dict[str, Any]], method: str) -> dict[str, int]:
    """Tests at each grade.

    >>> rates([{"secretion": {"grade": "STRONG"}}, {"secretion": {"grade": "WEAK"}}], "secretion")
    {'STRONG': 1, 'WEAK': 1, 'MISSED': 0, 'OPPOSITE': 0, 'NOT_TESTABLE': 0}
    """
    count = Counter(r[method]["grade"] for r in results)
    return {
        g: count[g] for g in ("STRONG", "WEAK", "MISSED", "OPPOSITE", "NOT_TESTABLE")
    }


def expected_by_chance(results: list[dict[str, Any]]) -> float:
    """Agreements a random unrelated gene would score on these tests (secretion).

    >>> expected_by_chance([{"secretion": {"matching_share": 0.25}}] * 2)
    0.5
    """
    return round(math.fsum(r["secretion"]["matching_share"] for r in results), 1)
