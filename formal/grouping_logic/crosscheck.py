"""Run the Lean model and ``src/dismech/groupings.py`` on the same inputs.

``just check-grouping-logic`` builds the model and runs this. It fails if the two
disagree on any input, or if a defect recorded in ``Defects.lean`` has gone.
"""

from __future__ import annotations

import itertools
import subprocess
import sys
from collections.abc import Iterator
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from dismech import groupings as g
from dismech.yaml_io import safe_load_path

MODEL = Path(__file__).parent / ".lake" / "build" / "bin" / "crosscheck"
YES, NO = g.Satisfaction.SATISFIED, g.Satisfaction.NOT_SATISFIED
LETTER = {YES: "S", NO: "N", g.Satisfaction.UNKNOWN: "U"}

# One disease, "D", which has gene hgnc:1, and a leaf for each verdict on it.
INDEX = {"D": g.DiseaseFacts(name="D", gene_ids={"hgnc:1"})}
HAS = {"criterion_predicate": "HAS_GENE", "gene": {"term": {"id": "hgnc:1"}}}
LACKS = {"criterion_predicate": "HAS_GENE", "gene": {"term": {"id": "hgnc:2"}}}
UNSURE = {"criterion_predicate": "OTHER"}

Groupings = dict[str, dict]
Index = dict[str, g.DiseaseFacts]


def grouping(name: str, *blocks: tuple[str, dict], diseases=(), nested=()) -> dict:
    return {
        "name": name,
        "members": [{"member": d, "member_type": "DISEASE"} for d in diseases]
        + [{"member": n, "member_type": "GROUPING"} for n in nested],
        "membership_criteria": [
            {"criteria_semantics": semantics, "logic": logic}
            for semantics, logic in blocks
        ],
    }


def read_facts(path: Path) -> g.DiseaseFacts:
    data = safe_load_path(path)
    return g.extract_disease_facts(data["name"], data)


def load_index() -> Index:
    """What ``g.load_disease_index`` builds, read on all cores."""
    paths = sorted(g.DISORDERS_DIR.glob("*.yaml"))
    with ProcessPoolExecutor() as pool:
        return {f.name: f for f in pool.map(read_facts, paths, chunksize=50)}


# --- criteria, members and candidates ---------------------------------------


def small_groupings() -> Groupings:
    """Every criterion up to depth 2 with at most 2 operands per branch, and every
    pair of one-leaf blocks, each with D listed and with D not listed."""
    leaves = [
        {**leaf, "negated": negated}
        for leaf in (HAS, LACKS, UNSURE)
        for negated in (False, True)
    ]

    def branches(pool: list[dict]) -> list[dict]:
        return [
            {"operator": operator, "operands": list(operands)}
            for operator in ("AND", "OR", "NOT")
            for n in range(3)
            for operands in itertools.product(pool, repeat=n)
        ]

    semantics = ("NECESSARY", "SUFFICIENT", "NECESSARY_AND_SUFFICIENT")
    one_leaf = itertools.product(semantics, (HAS, LACKS, UNSURE))
    blocks = [
        *(
            [("NECESSARY_AND_SUFFICIENT", criterion)]
            for criterion in leaves + branches(leaves + branches(leaves))
        ),
        *itertools.product(one_leaf, repeat=2),
    ]
    return {
        name: grouping(name, *chosen, diseases=diseases)
        for i, chosen in enumerate(blocks)
        for name, diseases in ((f"{i} listed", ["D"]), (f"{i} not listed", []))
    }


def encode(node: dict, facts: g.DiseaseFacts) -> str:
    """Write a criterion as ``Main.lean`` reads it, each leaf as its verdict."""
    if node.get("operator"):
        operands = node.get("operands") or []
        head = f"{node['operator']}:{len(operands)}"
        return " ".join([head, *(encode(c, facts) for c in operands)])
    bare = {k: v for k, v in node.items() if k != "negated"}
    return ("!" if node.get("negated") else "") + LETTER[g._eval_leaf(bare, facts)]


def cases(groupings: Groupings, index: Index) -> Iterator[tuple[str, str, str]]:
    """Yield (label, input for the model, what ``groupings.py`` reports).

    A grouping that can propose candidates is paired with every disease, any other
    with its members only.
    """
    for name, data in groupings.items():
        blocks = [
            (block.get("criteria_semantics") or "NECESSARY", block["logic"])
            for block in data.get("membership_criteria") or []
            if block.get("logic") is not None
        ]
        verdicts: dict[str, list[str]] = {}
        for found in g.evaluate_grouping(data, index, groupings):
            verdicts.setdefault(found.member, []).append(LETTER[found.result])
        candidates = g.find_candidate_members(data, index, groupings)
        members = g.expanded_disease_members(name, groupings) & index.keys()
        classifies = any(semantics != "NECESSARY" for semantics, _ in blocks)
        for disease in index if classifies else sorted(members):
            facts = index[disease]
            line = [str(int(disease in members))]
            line += [f"{semantics} {encode(c, facts)}" for semantics, c in blocks]
            reported = verdicts.get(disease, [])
            flags = [str(int("N" in reported)), str(int(disease in candidates))]
            yield f"{name} / {disease}", " ".join(line), " ".join(reported + flags)


def compare(title: str, groupings: Groupings, index: Index) -> bool:
    labels, inputs, expected = zip(*cases(groupings, index), strict=True)
    run = subprocess.run(
        [MODEL],
        input="\n".join(inputs) + "\n",
        capture_output=True,
        text=True,
        check=False,
    )
    if run.returncode:
        print(f"{title}: the model stopped: {run.stderr.strip()}")
        return False
    rows = zip(labels, inputs, expected, run.stdout.splitlines(), strict=True)
    wrong = [
        f"{label}: input {line!r}, groupings.py {want!r}, model {got!r}"
        for label, line, want, got in rows
        if want != got
    ]
    contradicted = sum(answer.split()[-2] == "1" for answer in expected)
    candidates = sum(answer.split()[-1] == "1" for answer in expected)
    return summarize(
        f"{title}: {len(inputs)} grouping/disease pairs, "
        f"{contradicted} contradicted, {candidates} candidates",
        wrong,
    )


def summarize(what: str, wrong: list[str]) -> bool:
    print(f"{what}, {len(wrong)} differences")
    for line in wrong[:20]:
        print(f"  {line}")
    return not wrong


# --- nested members ---------------------------------------------------------


def reachable(name: str, groupings: Groupings) -> set[str]:
    """``Nesting.Member``: diseases listed by a grouping or by any nested in it."""
    diseases, seen, queue = set(), {name}, [name]
    while queue:
        for row in groupings[queue.pop()].get("members") or []:
            ref = row["member"]
            if row.get("member_type") != "GROUPING":
                diseases.add(ref)
            elif ref in groupings and ref not in seen:
                seen.add(ref)
                queue.append(ref)
    return diseases


def small_nestings() -> Iterator[Groupings]:
    """Every way to nest 4 groupings, cycles and self-references included, where
    each lists one disease of its own."""
    names = "abcd"
    for chosen in itertools.product((False, True), repeat=len(names) ** 2):
        nested = {
            parent: [child for child, yes in zip(names, row, strict=True) if yes]
            for parent, row in zip(names, itertools.batched(chosen, 4), strict=True)
        }
        yield {n: grouping(n, diseases=[f"in {n}"], nested=nested[n]) for n in names}


def compare_nesting(corpus: Groupings) -> bool:
    """Check ``iter_disease_targets`` against what ``walk_iff_member`` says it yields."""
    checks = [(name, corpus) for name in corpus]
    checks += [("a", nesting) for nesting in small_nestings()]
    wrong = [
        f"{name} in {sorted(groupings)}"
        for name, groupings in checks
        if g.expanded_disease_members(name, groupings) != reachable(name, groupings)
    ]
    return summarize(f"nested members: {len(checks)} groupings", wrong)


# --- the defects of Defects.lean, each True while groupings.py still has it ----


def deep_nesting_listed_as_undeclared() -> bool:
    report = g.compute_nesting_report(
        {
            "top": grouping("top", diseases=["x"], nested=["middle"]),
            "middle": grouping("middle", diseases=["y"], nested=["bottom"]),
            "bottom": grouping("bottom", diseases=["z"]),
        }
    )
    return ("top", "bottom") in {(c.parent, c.child) for c in report.containments}


def conflict_reported_as_membership() -> bool:
    blocks = [("NECESSARY", LACKS), ("SUFFICIENT", HAS)]
    listed, unlisted = grouping("G", *blocks, diseases=["D"]), grouping("G", *blocks)
    (audit,) = g.evaluate_grouping(listed, INDEX, {"G": listed})
    candidates = g.find_candidate_members(unlisted, INDEX, {"G": unlisted})
    return audit.result is NO and candidates == ["D"]


def unrecorded_band_dropped() -> bool:
    closures = g.read_closure_cache(g.closure_cache_path("HP"))
    term, below = next((t, sorted(c)) for t, c in closures.items() if len(c) > 1)
    leaf = {
        "criterion_predicate": "HAS_PHENOTYPE",
        "phenotype_term": {"term": {"id": term}},
        "min_frequency": "FREQUENT",
    }
    bands = {below[0]: None, below[1]: "OCCASIONAL"}
    return g._eval_node(leaf, g.DiseaseFacts("D", phenotype_freq=bands)) is NO


def module_match_strict_when_negated() -> bool:
    leaf = {
        "criterion_predicate": "CONFORMS_TO_MODULE",
        "module": "m#A",
        "negated": True,
    }
    facts = g.DiseaseFacts("D", module_stems={"m"}, module_refs={"m#B"})
    data = grouping("G", ("NECESSARY", leaf), diseases=["D"])
    (audit,) = g.evaluate_grouping(data, {"D": facts}, {"G": data})
    honoured = g._eval_node(leaf, facts, anchor_exact=True)
    return audit.result is NO and audit.anchor_exact_result is None and honoured is YES


def negated_branch_ignored() -> bool:
    branch = {"operator": "AND", "operands": [HAS], "negated": True}
    return not g.lint_criterion(branch) and g._eval_node(branch, INDEX["D"]) is YES


DEFECTS = (
    deep_nesting_listed_as_undeclared,
    conflict_reported_as_membership,
    unrecorded_band_dropped,
    module_match_strict_when_negated,
    negated_branch_ignored,
)


def main() -> int:
    if not MODEL.exists():
        sys.exit(f"{MODEL} is missing: run `lake build` in {Path(__file__).parent}")
    g.set_live_lookup_enabled(False)
    corpus = g.load_groupings_by_name(sorted(g.GROUPINGS_DIR.glob("*.yaml")))
    ok = compare("small criteria", small_groupings(), INDEX)
    ok &= compare_nesting(corpus)
    ok &= compare("kb/groupings", corpus, load_index())
    for defect in DEFECTS:
        present = defect()
        ok &= present
        print(f"{defect.__name__}: {'still there' if present else 'FIXED, remove it'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
