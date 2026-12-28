"""A genome-scale model as one linear program, solved with HiGHS.

The survey reads tens of thousands of optima from one network, changing only an
objective or a few bounds between them. HiGHS restarts from the last solution, so
each reading takes hundredths of a second where COBRApy with GLPK takes tenths.
``just test-fba`` checks that the two give the same readings.

HiGHS is not a dismech dependency; the recipes add a pinned ``highspy``.
"""

from __future__ import annotations

import math
import re
from collections.abc import Iterable, Iterator, Mapping
from contextlib import contextmanager
from typing import Any

TOLERANCE = 1e-6
UNLIMITED = 1000.0
DUAL_SIMPLEX, PRIMAL_SIMPLEX = 1, 4
# A restart usually takes a handful of iterations and 99% take under about 5,000,
# but a degenerate one can go round in circles for ever. Past the first limit it is
# solved from scratch instead; past the second the run stops with an error.
RESTART_ITERATIONS, SCRATCH_ITERATIONS = 20_000, 200_000
_TOKEN = re.compile(r"[()]|[^\s()]+")


def rule_holds(rule: str, lost: set[str]) -> bool:
    """Whether a reaction still runs once some genes are lost.

    Transcript suffixes are ignored, ``and`` binds tighter than ``or``, and a
    reaction with no rule always runs.

    >>> rule_holds("(1_AT1 and 2_AT1) or 3_AT1", {"1"})
    True
    >>> rule_holds("1_AT1 and (2_AT1 or 3_AT1)", {"2", "3"})
    False
    >>> rule_holds("", {"1"})
    True
    """
    tokens = _TOKEN.findall(rule)
    if not tokens:
        return True
    position = 0

    def factor() -> bool:
        nonlocal position
        token = tokens[position]
        position += 1
        if token != "(":
            return token.split("_")[0] not in lost
        value = either()
        position += 1
        return value

    def both() -> bool:
        nonlocal position
        value = factor()
        while position < len(tokens) and tokens[position].lower() == "and":
            position += 1
            value = factor() and value
        return value

    def either() -> bool:
        nonlocal position
        value = both()
        while position < len(tokens) and tokens[position].lower() == "or":
            position += 1
            value = both() or value
        return value

    return either()


def toy_document() -> dict[str, Any]:
    """Food supplies A; gene 1 turns A into B; genes 2 and 3 each turn A into C.

    D is made from A by gene 4 but has no way out of the cell.
    """

    def reaction(
        rid: str, low: float, rule: str = "", **parts: float
    ) -> dict[str, Any]:
        return {"id": rid, "lower_bound": low, "upper_bound": 1000.0,
                "gene_reaction_rule": rule, "metabolites": parts}  # fmt: skip

    names = [f"{m}_{c}" for m in "ABC" for c in "ce"] + ["D_c"]
    return {
        "genes": [{"id": f"{n}_AT1", "name": f"G{n}"} for n in "1234"],
        "metabolites": [{"id": n, "name": n[0], "annotation": {}} for n in names],
        "reactions": [
            *(
                reaction(f"{m}t", -1000.0, **{f"{m}_c": -1.0, f"{m}_e": 1.0})
                for m in "ABC"
            ),
            *(reaction(f"EX_{m}_e", -1000.0, **{f"{m}_e": -1.0}) for m in "ABC"),
            reaction("AB", 0.0, "1_AT1", A_c=-1.0, B_c=1.0),
            reaction("AC", 0.0, "2_AT1 or 3_AT1", A_c=-1.0, C_c=1.0),
            reaction("AD", 0.0, "4_AT1", A_c=-1.0, D_c=1.0),
        ],
    }


class Network:
    """One model, with uptake closed until :meth:`feed` opens it.

    >>> network = Network(toy_document())
    >>> network.feed({"A": 10})
    >>> network.maximum(["AB"]), network.maximum([network.readout("B")])
    (10.0, 10.0)
    >>> network.lost_reactions("1"), network.lost_reactions("2")
    (['AB'], [])
    """

    def __init__(self, document: dict[str, Any]) -> None:
        self.reactions = {r["id"]: r for r in document["reactions"]}
        self.metabolites = {m["id"]: m for m in document["metabolites"]}
        self.names = {m["id"][:-2]: m["name"] for m in document["metabolites"]}
        self.columns = {rid: i for i, rid in enumerate(self.reactions)}
        self.exchange = {
            next(iter(r["metabolites"]))[:-2]: rid
            for rid, r in self.reactions.items()
            if len(r["metabolites"]) == 1
            and next(iter(r["metabolites"])).endswith("_e")
        }
        self._by_gene: dict[str, list[str]] = {}
        for rid, r in self.reactions.items():
            # A set, because a rule can name several transcripts of one gene.
            for gene in {
                t.split("_")[0] for t in _TOKEN.findall(r["gene_reaction_rule"])
            }:
                self._by_gene.setdefault(gene, []).append(rid)
        self.bounds = {
            rid: (0.0 if len(r["metabolites"]) == 1 else float(r["lower_bound"]),
                  float(r["upper_bound"]))
            for rid, r in self.reactions.items()
        }  # fmt: skip
        self._objective: list[int] = []
        self._constrained = 0
        self._free: dict[str, tuple[float, Any]] = {}
        self._solver = self._build()

    def _build(self) -> Any:
        import highspy

        row = {mid: i for i, mid in enumerate(self.metabolites)}
        program = highspy.HighsLp()
        program.num_col_, program.num_row_ = len(self.reactions), len(row)
        program.col_cost_ = [0.0] * len(self.reactions)
        program.col_lower_ = [low for low, _ in self.bounds.values()]
        program.col_upper_ = [high for _, high in self.bounds.values()]
        program.row_lower_ = program.row_upper_ = [0.0] * len(row)
        starts, rows, values = [0], [], []
        for reaction in self.reactions.values():
            rows.extend(row[m] for m in reaction["metabolites"])
            values.extend(reaction["metabolites"].values())
            starts.append(len(rows))
        matrix = program.a_matrix_
        matrix.format_ = highspy.MatrixFormat.kColwise
        matrix.start_, matrix.index_, matrix.value_ = starts, rows, values
        solver = highspy.Highs()
        solver.setOptionValue("output_flag", False)
        solver.setOptionValue("threads", 1)
        # Primal simplex: a new objective leaves the last solution feasible.
        solver.setOptionValue("simplex_strategy", PRIMAL_SIMPLEX)
        solver.setOptionValue("simplex_iteration_limit", RESTART_ITERATIONS)
        solver.passModel(program)
        solver.changeObjectiveSense(highspy.ObjSense.kMaximize)
        self._rows = row
        return solver

    def set_bounds(self, reaction_id: str, low: float, high: float) -> None:
        """Change a reaction's limits for good; :meth:`limits` undoes itself."""
        if not self._constrained:
            self._free.clear()
        self.bounds[reaction_id] = (low, high)
        self._solver.changeColBounds(self.columns[reaction_id], low, high)

    def feed(self, uptake: dict[str, float]) -> None:
        """Allow uptake of these nutrients and no others.

        >>> network = Network(toy_document()); network.feed({"A": 10}); network.feed({"B": 5})
        >>> network.bounds["EX_A_e"], network.bounds["EX_B_e"]
        ((0.0, 1000.0), (-5, 1000.0))
        """
        for base, rid in self.exchange.items():
            low = -uptake.get(base, 0) or 0.0
            if self.bounds[rid][0] != low:
                self.set_bounds(rid, low, self.bounds[rid][1])

    @contextmanager
    def limits(self, changes: dict[str, tuple[float, float]]) -> Iterator[None]:
        """Temporary bounds.

        >>> network = Network(toy_document()); network.feed({"A": 10})
        >>> with network.limits({"AB": (0, 0)}):
        ...     network.maximum(["EX_B_e"])
        0.0
        >>> network.maximum(["EX_B_e"])
        10.0
        """
        before = {rid: self.bounds[rid] for rid in changes}
        self._constrained += 1
        for rid, (low, high) in changes.items():
            self.set_bounds(rid, low, high)
        yield
        for rid, (low, high) in before.items():
            self.set_bounds(rid, low, high)
        self._constrained -= 1

    @contextmanager
    def total_at_least(
        self, weights: Mapping[str, float], low: float
    ) -> Iterator[None]:
        """Require a weighted total flux through some reactions."""
        import highspy

        columns = [self.columns[r] for r in weights]
        self._constrained += 1
        self._solver.addRow(
            low, highspy.kHighsInf, len(columns), columns, list(weights.values())
        )
        yield
        last = self._solver.getNumRow() - 1
        self._solver.deleteRows(1, [last])
        self._constrained -= 1

    def maximum(
        self, reactions: Iterable[str] | Mapping[str, float], sign: float = 1.0
    ) -> float:
        """Largest total flux, or NaN when the required state is impossible.

        A mapping gives each reaction a weight; a plain list weighs them all as one.
        """
        import highspy

        for column in self._objective:
            self._solver.changeColCost(column, 0.0)
        weights = (
            reactions
            if isinstance(reactions, Mapping)
            else dict.fromkeys(reactions, 1.0)
        )
        self._objective = [self.columns[r] for r in weights]
        for column, weight in zip(self._objective, weights.values(), strict=True):
            self._solver.changeColCost(column, sign * weight)
        self._solver.run()
        status = self._solver.getModelStatus()
        if status != highspy.HighsModelStatus.kOptimal:
            # Restarting from the last solution can leave the solver stuck, so anything short of an optimum is settled from scratch.
            self._solver.clearSolver()
            self._solver.setOptionValue("simplex_strategy", DUAL_SIMPLEX)
            self._solver.setOptionValue("simplex_iteration_limit", SCRATCH_ITERATIONS)
            self._solver.run()
            self._solver.setOptionValue("simplex_strategy", PRIMAL_SIMPLEX)
            self._solver.setOptionValue("simplex_iteration_limit", RESTART_ITERATIONS)
            status = self._solver.getModelStatus()
        if status == highspy.HighsModelStatus.kInfeasible:
            return math.nan
        if status != highspy.HighsModelStatus.kOptimal:
            raise RuntimeError(f"HiGHS stopped with {status}")
        return round(sign * self._solver.getInfo().objective_function_value, 4) + 0.0

    def maximum_without(self, reaction_id: str, lost: list[str]) -> float:
        """Largest flux through one reaction once others are stopped.

        If the unrestricted optimum already leaves them idle, it is the answer, and
        nothing is solved again. That is the usual case for an unrelated gene.

        >>> network = Network(toy_document()); network.feed({"A": 10})
        >>> [network.maximum_without(r, ["AB"]) for r in ("EX_A_e", "EX_B_e", "EX_C_e")]
        [0.0, 0.0, 10.0]
        """
        if not self._constrained:
            if reaction_id not in self._free:
                value = self.maximum([reaction_id])
                self._free[reaction_id] = (value, self._solver.getSolution().col_value)
            value, flux = self._free[reaction_id]
            if all(abs(flux[self.columns[r]]) <= TOLERANCE for r in lost):
                return value
        with self.limits(dict.fromkeys(lost, (0.0, 0.0))):
            return self.maximum([reaction_id])

    def minimum(self, reaction_ids: Iterable[str]) -> float:
        """Smallest combined flux."""
        return self.maximum(reaction_ids, -1.0)

    def orientation(self, reaction_ids: Iterable[str]) -> dict[str, float]:
        """1 for a reaction that can run left to right, -1 for one that only runs back.

        Which way a reversible reaction is written is a convention of the model.
        Reactions that cannot run at all are left out.

        >>> network = Network(toy_document()); network.feed({"A": 10})
        >>> network.orientation(["AB", "AD"]), network.orientation(["Bt"])
        ({'AB': 1.0}, {'Bt': 1.0})
        """
        signs = {}
        for rid in reaction_ids:
            if self.maximum([rid]) > TOLERANCE:
                signs[rid] = 1.0
            elif self.bounds[rid][0] < 0 and self.minimum([rid]) < -TOLERANCE:
                signs[rid] = -1.0
        return signs

    def limiting_nutrients(self) -> list[str]:
        """Exchanges whose uptake limit holds back the last optimum.

        >>> network = Network(toy_document()); network.feed({"A": 10})
        >>> network.maximum(["EX_B_e"]), network.limiting_nutrients()
        (10.0, ['A'])
        """
        duals = self._solver.getSolution().col_dual
        flux = self._solver.getSolution().col_value
        return [
            base
            for base, rid in self.exchange.items()
            if self.bounds[rid][0] < 0
            and abs(duals[self.columns[rid]]) > TOLERANCE
            and flux[self.columns[rid]] <= self.bounds[rid][0] + TOLERANCE
        ]

    def uptake(self) -> set[str]:
        """Nutrients taken up in the last solution."""
        flux = self._solver.getSolution().col_value
        return {
            b
            for b, rid in self.exchange.items()
            if flux[self.columns[rid]] < -TOLERANCE
        }

    def readout(self, metabolite: str) -> str:
        """The reaction a biomarker is read from: its exchange, or an outlet of its own.

        A metabolite that never leaves the cell is read in the cytosol, or in the
        first compartment that has it. Its outlet is shut except inside
        :meth:`outlet`, so that no reading depends on what was read before.

        >>> network = Network(toy_document()); network.feed({"A": 10})
        >>> network.readout("A"), network.readout("D"), network.maximum(["DM_D_c"])
        ('EX_A_e', 'DM_D_c', 0.0)
        """
        if metabolite in self.exchange:
            return self.exchange[metabolite]
        places = [f"{metabolite}_{c}" for c in "cmrxlgnie"]
        return self._drain(next(p for p in places if p in self.metabolites))

    def _drain(self, metabolite_id: str) -> str:
        demand = f"DM_{metabolite_id}"
        if demand not in self.columns:
            self.add_boundary(demand, metabolite_id, 0.0, 0.0)
        return demand

    @contextmanager
    def outlet(self, metabolite: str) -> Iterator[str]:
        """Open a biomarker's way out for as long as it is being read.

        >>> network = Network(toy_document()); network.feed({"A": 10})
        >>> with network.outlet("D") as rid:
        ...     network.maximum([rid])
        10.0
        """
        rid = self.readout(metabolite)
        if metabolite in self.exchange:
            yield rid
        else:
            with self.limits({rid: (0.0, UNLIMITED)}):
                yield rid

    @contextmanager
    def drained(self, metabolite_id: str) -> Iterator[str]:
        """Open a way out of one compartment."""
        rid = self._drain(metabolite_id)
        with self.limits({rid: (0.0, UNLIMITED)}):
            yield rid

    @contextmanager
    def patched(self, metabolite_id: str, *, drain: bool) -> Iterator[None]:
        """Temporarily remove, or supply, one metabolite wherever it is.

        >>> network = Network(toy_document())
        >>> with network.patched("A_c", drain=False):
        ...     network.maximum(["AB"])
        10.0
        >>> network.maximum(["AB"])
        0.0
        """
        rid = f"PATCH_{metabolite_id}"
        if rid not in self.columns:
            self.add_boundary(rid, metabolite_id, 0.0, 0.0)
        with self.limits({rid: (0.0, UNLIMITED) if drain else (-10.0, 0.0)}):
            yield

    def add_boundary(
        self, rid: str, metabolite_id: str, low: float, high: float
    ) -> None:
        """A new reaction that removes (positive flux) or supplies one metabolite."""
        self._solver.addCol(0.0, low, high, 1, [self._rows[metabolite_id]], [-1.0])
        self.columns[rid] = len(self.columns)
        self.bounds[rid] = (low, high)
        self.reactions[rid] = {"id": rid, "metabolites": {metabolite_id: -1.0},
                               "gene_reaction_rule": ""}  # fmt: skip

    def is_inorganic(self, base: str) -> bool:
        """A mineral or gas: no carbon and no nitrogen in the formula.

        >>> document = toy_document()
        >>> for metabolite, formula in zip(document["metabolites"], ["Ca", "H4N", "C6H12"]):
        ...     metabolite["formula"] = formula
        >>> [Network(document).is_inorganic(m) for m in "AB"]
        [False, False]
        >>> document["metabolites"][1]["formula"] = "Ca"
        >>> Network(document).is_inorganic("A")
        True
        """
        formulas = {
            m.get("formula") or "C"
            for mid, m in self.metabolites.items()
            if mid[:-2] == base
        }
        return not any(re.search(r"[CN](?![a-z])", formula) for formula in formulas)

    def genes(self) -> set[str]:
        """Every gene named in a rule.

        >>> sorted(Network(toy_document()).genes())
        ['1', '2', '3', '4']
        """
        return set(self._by_gene) - {"(", ")", "and", "or"}

    def gene_reactions(self, entrez_id: str) -> list[str]:
        """Every reaction whose rule names the gene."""
        return sorted(self._by_gene.get(entrez_id, []))

    def lost_reactions(self, entrez_id: str) -> list[str]:
        """Reactions that stop when the gene is lost; a surviving isozyme keeps one going."""
        return [
            rid
            for rid in self.gene_reactions(entrez_id)
            if not rule_holds(self.reactions[rid]["gene_reaction_rule"], {entrez_id})
        ]
