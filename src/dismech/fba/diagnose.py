"""Why a prediction disagrees with the KB, found by changing the model.

Each cause is something that was tried: a nutrient was added, an isozyme was
stopped from standing in, a missing drain was supplied, and the prediction was
made again. The first cause that explains the disagreement is reported, in the
order of :func:`_explain`. Only the causes in :data:`MODEL_GAPS` say that
something in the network is missing or wrong.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import Any

from dismech.fba.biomarkers import Settings, score
from dismech.fba.network import TOLERANCE, Network
from dismech.fba.survey import Test, secretion

#: Causes that name a defect in the network, its gene rules or its medium.
MODEL_GAPS = {
    "GENE_ABSENT": "the gene is in no gene rule",
    "ISOZYME": "a gene rule lets another enzyme stand in",
    "MEDIUM": "the diet lacks, or limits, a nutrient",
    "DEAD_END": "nothing removes a product",
    "NO_SOURCE": "nothing supplies a substrate",
    "BLOCKED": "the gene's reactions cannot run, for more than one reason",
    "NO_TRANSPORT": "the biomarker is made but cannot leave the cell",
    "NO_SYNTHESIS": "nothing makes the biomarker",
    "IMPOSSIBLE_ROUTE": "the network makes glucose from fat",
}
#: Causes that say nothing against the network or the entry.
OTHER_CAUSES = {
    "INORGANIC": "a mineral or gas, which the diet supplies without limit",
    "SUMMED_REACTIONS": "one reaction of several can stay idle in the healthy state",
    "OTHER_ROUTES": "the lost reaction handles the biomarker, but other routes compensate",
    "NOT_CONNECTED": "the lost reactions do not handle the biomarker",
}
#: Ten times the diet, and still far below the limits on internal reactions.
RELAXED = 100.0
#: More limiting nutrients than this do not point to a particular one.
MOST_LIMITS = 3


@dataclass(frozen=True)
class Diagnosis:
    """A cause, the piece that was found missing, and what showed it."""

    cause: str
    missing_piece: str
    evidence: str
    #: Whether supplying the missing piece gave the recorded direction.
    fix_confirmed: bool = False

    @property
    def is_model_gap(self) -> bool:
        """Whether the network, rather than the method, is at fault.

        >>> Diagnosis("ISOZYME", "", "").is_model_gap, Diagnosis("NOT_CONNECTED", "", "").is_model_gap
        (True, False)
        """
        return self.cause in MODEL_GAPS


def side(network: Network, reactions: Iterable[str], metabolite: str) -> str:
    """What the lost reactions do with a biomarker, reading each left to right.

    >>> from dismech.fba.network import toy_document
    >>> network = Network(toy_document())
    >>> [side(network, ["AB"], m) for m in "ABC"]
    ['CONSUMED', 'PRODUCED', 'NONE']
    """
    signs = set()
    for rid in reactions:
        net = sum(
            v
            for m, v in network.reactions[rid]["metabolites"].items()
            if m[:-2] == metabolite
        )
        if abs(net) > TOLERANCE:
            signs.add("PRODUCED" if net > 0 else "CONSUMED")
    return signs.pop() if len(signs) == 1 else "BOTH" if signs else "NONE"


def _agrees(
    network: Network, test: Test, reactions: list[str], settings: Settings
) -> bool:
    call = secretion(network, reactions, [test.metabolite], settings)[test.metabolite]
    return score(call.direction, test.direction) == "AGREES"


def _name(network: Network, metabolite_id: str) -> str:
    return f"{network.metabolites[metabolite_id]['name']} [{metabolite_id[-1]}]"


def _nutrient_name(network: Network, base: str) -> str:
    return network.metabolites[f"{base}_e"]["name"]


def _with_nutrient(network: Network, base: str) -> dict[str, tuple[float, float]]:
    rid = network.exchange[base]
    return {rid: (-RELAXED, network.bounds[rid][1])}


def _missing_nutrient(network: Network, works: Callable[[], bool]) -> str | None:
    """A nutrient outside the diet that is enough on its own.

    Everything is offered at once first; if that does not help, no single one can.
    """
    absent = [b for b, rid in network.exchange.items() if network.bounds[rid][0] == 0]
    offered = {
        network.exchange[b]: (-10.0, network.bounds[network.exchange[b]][1])
        for b in absent
    }
    with network.limits(offered):
        if not works():
            return None
        taken = network.uptake()
    for base in (b for b in absent if b in taken):
        with network.limits(_with_nutrient(network, base)):
            if works():
                return base
    return None


def _isozyme(
    network: Network, test: Test, settings: Settings, lost: list[str]
) -> Diagnosis | None:
    shared = [r for r in network.gene_reactions(test.entrez_id) if r not in lost]
    if not shared or not _agrees(network, test, lost + shared, settings):
        return None
    single = next(
        (r for r in shared if _agrees(network, test, [*lost, r], settings)), None
    )
    named = [single] if single else shared
    rule = network.reactions[named[0]]["gene_reaction_rule"]
    return Diagnosis(
        "ISOZYME",
        f"gene rule of {', '.join(named[:5])}{' and others' if len(named) > 5 else ''} lets another "
        f"gene replace {test.gene}",
        f"rule of {named[0]}: {rule[:200]}; the recorded direction appears once {test.gene} is "
        f"required there",
        fix_confirmed=True,
    )


def _blocked(
    network: Network, test: Test, settings: Settings, lost: list[str]
) -> Diagnosis:
    """The gene's reactions carry no flux on the diet: find out what is missing."""
    shown = ", ".join(lost[:3])
    nutrient = _missing_nutrient(network, lambda: bool(network.orientation(lost)))
    if nutrient:
        with network.limits(_with_nutrient(network, nutrient)):
            confirmed = _agrees(network, test, lost, settings)
        return Diagnosis("MEDIUM", f"uptake of {_nutrient_name(network, nutrient)}",
                         f"{shown} can run once it is supplied", confirmed)  # fmt: skip
    for rid in lost[:10]:
        for metabolite, coefficient in sorted(
            network.reactions[rid]["metabolites"].items()
        ):
            drain = coefficient > 0
            with network.patched(metabolite, drain=drain):
                if not network.maximum([rid]) > TOLERANCE:
                    continue
                confirmed = _agrees(network, test, lost, settings)
            name = _name(network, metabolite)
            cause, does, done = (
                ("DEAD_END", "removes", "drained")
                if drain
                else ("NO_SOURCE", "supplies", "supplied")
            )
            return Diagnosis(cause, f"a reaction or transport that {does} {name}",
                             f"{rid} can run once {name} is {done}", confirmed)  # fmt: skip
    return Diagnosis("BLOCKED", f"more than one step around {shown}",
                     "no single added nutrient, source or drain lets it run")  # fmt: skip


def _unmade(network: Network, test: Test) -> Diagnosis | None:
    """The biomarker cannot be secreted at all, in health or disease."""
    base = test.metabolite
    if network.bounds[network.readout(base)][0] < 0:
        return None
    if network.maximum([network.readout(base)]) > TOLERANCE:
        return None
    nutrient = _missing_nutrient(
        network, lambda: network.maximum([network.readout(base)]) > TOLERANCE
    )
    if nutrient and nutrient != base:
        return Diagnosis("MEDIUM", f"uptake of {_nutrient_name(network, nutrient)}",
                         "the biomarker can be made once it is supplied")  # fmt: skip
    for metabolite in sorted(
        m for m in network.metabolites if m[:-2] == base and m[-1] != "e"
    ):
        with network.drained(metabolite) as way_out:
            accumulates = network.maximum([way_out]) > TOLERANCE
        if accumulates:
            return Diagnosis("NO_TRANSPORT", f"export of {_name(network, metabolite)}",
                             "it can accumulate there but has no route out")  # fmt: skip
    return Diagnosis("NO_SYNTHESIS", f"a route that makes {network.names[base]}",
                     "it cannot accumulate in any compartment")  # fmt: skip


def _limited(
    network: Network, test: Test, settings: Settings, lost: list[str]
) -> Diagnosis | None:
    """A nutrient whose limited supply holds the biomarker constant."""
    with network.limits(dict.fromkeys(lost, (0.0, 0.0))):
        network.maximum([network.readout(test.metabolite)])
        limiting = network.limiting_nutrients()
    # When many nutrients limit at once the biomarker is short of a common element,
    # not of any one of them, and relaxing one proves nothing about it.
    if len(limiting) > MOST_LIMITS:
        return None
    for base in limiting:
        if base == test.metabolite:
            continue
        with network.limits(_with_nutrient(network, base)):
            if _agrees(network, test, lost, settings):
                name = _nutrient_name(network, base)
                return Diagnosis("MEDIUM", f"a larger supply of {name}",
                                 f"{name} limits the biomarker in health and disease alike; the "
                                 "recorded direction appears once it is plentiful", True)  # fmt: skip
    return None


def makes_glucose_from_fat(
    network: Network, glucose: str, fat: str, basal: dict[str, float]
) -> bool:
    """Whether palmitate alone yields net glucose, which human metabolism cannot do."""
    before = {b: -network.bounds[rid][0] for b, rid in network.exchange.items()}
    network.feed({**basal, fat: 10.0})
    made = network.maximum([network.exchange[glucose]]) > TOLERANCE
    network.feed(before)
    return made


def explain(
    network: Network, test: Test, settings: Settings, impossible: set[str] = frozenset()
) -> Diagnosis:
    """The first cause that accounts for a disagreement.

    ``impossible`` holds metabolites the network can make by a route humans lack.

    >>> from dismech.fba.network import toy_document
    >>> network = Network(toy_document()); network.feed({"A": 10})
    >>> def test(gene, metabolite, direction):
    ...     return Test("Toy", "Toy", f"G{gene}", gene, metabolite, direction, ())
    >>> explain(network, test("2", "C", "DECREASED"), Settings()).cause
    'ISOZYME'
    >>> explain(network, test("9", "C", "DECREASED"), Settings()).cause
    'GENE_ABSENT'
    >>> explain(network, test("1", "C", "DECREASED"), Settings()).cause
    'NOT_CONNECTED'
    >>> network.feed({}); explain(network, test("1", "B", "DECREASED"), Settings()).missing_piece
    'uptake of A'
    """
    with network.outlet(test.metabolite):
        return _explain(network, test, settings, impossible)


def _explain(
    network: Network, test: Test, settings: Settings, impossible: set[str]
) -> Diagnosis:
    if not network.gene_reactions(test.entrez_id):
        return Diagnosis(
            "GENE_ABSENT", f"a reaction assigned to {test.gene}", "no rule names it"
        )
    lost = network.lost_reactions(test.entrez_id)
    if network.is_inorganic(test.metabolite):
        return Diagnosis(
            "INORGANIC", "", "it holds no carbon or nitrogen and is never limiting"
        )
    if test.metabolite in impossible and test.direction == "DECREASED":
        return Diagnosis("IMPOSSIBLE_ROUTE", "a block on net glucose synthesis from fatty acids",
                         "glucose is made when palmitate is the only organic nutrient")  # fmt: skip
    if not lost:
        found = _isozyme(network, test, settings, lost)
        if found:
            return found
        rid = network.gene_reactions(test.entrez_id)[0]
        return Diagnosis(
            "ISOZYME",
            f"gene rules that let other genes replace {test.gene}",
            f"no reaction is lost; for example {rid}: "
            f"{network.reactions[rid]['gene_reaction_rule'][:200]}",
        )
    if not network.orientation(lost):
        return _blocked(network, test, settings, lost)
    found = _unmade(network, test) or _isozyme(network, test, settings, lost)
    if found:
        return found
    if len(lost) > 1:
        works = [r for r in lost[:60] if _agrees(network, test, [r], settings)]
        if works:
            return Diagnosis("SUMMED_REACTIONS", "",
                             f"losing {', '.join(works[:3])} alone gives the recorded direction")  # fmt: skip
    found = _limited(network, test, settings, lost)
    if found:
        return found
    if side(network, lost, test.metabolite) != "NONE":
        return Diagnosis(
            "OTHER_ROUTES",
            "",
            "the biomarker's range is the same with and without them",
        )
    return Diagnosis("NOT_CONNECTED", "", "no lost reaction contains the biomarker")


def as_row(
    model_id: str, test: Test, outcome: str, found: Diagnosis, name: str
) -> dict[str, Any]:
    """A diagnosis as one line of the model-gaps table."""
    return {
        "model": model_id,
        "gene": test.gene,
        "entrez_id": test.entrez_id,
        "metabolite": test.metabolite,
        "metabolite_name": name,
        "recorded_direction": test.direction,
        "outcome": outcome,
        "cause": found.cause,
        "missing_piece": found.missing_piece,
        "fix_confirmed": "yes" if found.fix_confirmed else "no",
        "evidence": found.evidence,
        "entry": test.entry,
        "kb_refs": "|".join(test.kb_refs),
    }
