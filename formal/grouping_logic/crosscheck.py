"""Run the Lean model and ``src/dismech/groupings.py`` on the same inputs.

``just check-grouping-logic`` builds the model and runs this. It fails if the two
disagree on any input.
"""

from __future__ import annotations

import itertools
import subprocess
import sys
from collections.abc import Iterable, Iterator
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
Case = tuple[str, str, str]  # label, input for the model, what groupings.py reports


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


# --- leaves that the model evaluates itself ---------------------------------


def leaf_case(leaf: str, entry: object, verdict: g.Satisfaction) -> Case:
    """The leaf as the only criterion, and NECESSARY, of a grouping that lists D."""
    answer = f"{LETTER[verdict]} {int(verdict is NO)} 0 0"
    return f"{leaf} on {entry}", f"1 NECESSARY {leaf}", answer


def frequency_cases() -> Iterator[Case]:
    """Every ``min_frequency`` on every entry with up to 3 matching records."""
    closures = g.read_closure_cache(g.closure_cache_path("HP"))
    term, below = next((t, sorted(c)) for t, c in closures.items() if len(c) > 1)
    records = [
        (section, {"phenotype_term": {"term": {"id": hp}}, "frequency": band})
        for section in ("phenotypes", "imaging_findings")
        for hp in below[:2]
        for band in (None, "6/7", *g.FREQUENCY_ORDER)
    ]
    for n in range(4):
        for chosen in itertools.product(records, repeat=n):
            entry: dict[str, list[dict]] = {}
            for section, record in chosen:
                entry.setdefault(section, []).append(record)
            facts = g.extract_disease_facts("D", entry)
            ranks = [g.FREQUENCY_RANK.get(r["frequency"], "-") for _, r in chosen]
            for bound, band in enumerate(g.FREQUENCY_ORDER):
                leaf = {
                    "criterion_predicate": "HAS_PHENOTYPE",
                    "phenotype_term": {"term": {"id": term}},
                    "min_frequency": band,
                }
                bands = f"BANDS:{bound}:{','.join(map(str, ranks))}"
                yield leaf_case(bands, entry, g._eval_leaf(leaf, facts))


def module_cases() -> Iterator[Case]:
    """Module leaves as evaluated, with the node honoured, and as reported."""
    refs = ("m#A", "m#B", "n#A")
    entries = [c for n in range(4) for c in itertools.combinations(refs, n)]
    for ref, negated, entry in itertools.product(refs, (False, True), entries):
        nodes = [{"conforms_to": e} for e in entry]
        facts = g.extract_disease_facts("D", {"pathophysiology": nodes})
        leaf = {
            "criterion_predicate": "CONFORMS_TO_MODULE",
            "module": ref,
            "negated": negated,
        }
        mark, rest = "!" if negated else "", f"{ref}:{','.join(entry)}"
        exact = g._eval_leaf(leaf, facts, anchor_exact=True)
        missed = YES if g.leaf_anchor_miss(leaf, facts) == ref else NO
        yield leaf_case(f"{mark}MODULE:{rest}", entry, g._eval_leaf(leaf, facts))
        yield leaf_case(f"{mark}NODE:{rest}", entry, exact)
        yield leaf_case(f"MISS:{rest}", (entry, leaf), missed)


# --- criteria, members, candidates and conflicts ----------------------------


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


def cases(groupings: Groupings, index: Index) -> Iterator[Case]:
    """Pair a grouping that can propose candidates with every disease, and any other
    with its members only."""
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
        conflicts = g.find_criteria_conflicts(data, index)
        members = g.expanded_disease_members(name, groupings) & index.keys()
        classifies = any(semantics != "NECESSARY" for semantics, _ in blocks)
        for disease in index if classifies else sorted(members):
            facts = index[disease]
            line = [str(int(disease in members))]
            line += [f"{semantics} {encode(c, facts)}" for semantics, c in blocks]
            reported = verdicts.get(disease, [])
            flags = ("N" in reported, disease in candidates, disease in conflicts)
            answer = reported + [str(int(flag)) for flag in flags]
            yield f"{name} / {disease}", " ".join(line), " ".join(answer)


def compare(title: str, pairs: Iterable[Case]) -> bool:
    labels, inputs, expected = zip(*pairs, strict=True)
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
    flags = zip(*(answer.split()[-3:] for answer in expected), strict=True)
    contradicted, candidates, conflicts = (flag.count("1") for flag in flags)
    return summarize(
        f"{title}: {len(inputs)} grouping/disease pairs, {contradicted} contradicted, "
        f"{candidates} candidates, {conflicts} conflicts",
        wrong,
    )


def summarize(what: str, wrong: list[str]) -> bool:
    print(f"{what}, {len(wrong)} differences")
    for line in wrong[:20]:
        print(f"  {line}")
    return not wrong


# --- nesting ----------------------------------------------------------------


def below(name: str, groupings: Groupings) -> tuple[set[str], set[str]]:
    """The groupings that ``name`` ``Reaches`` and the diseases that are its ``Member``."""
    reached, diseases, queue = {name}, set(), [name]
    while queue:
        for row in groupings[queue.pop()].get("members") or []:
            ref = row["member"]
            if row.get("member_type") != "GROUPING":
                diseases.add(ref)
            elif ref in groupings and ref not in reached:
                reached.add(ref)
                queue.append(ref)
    return reached, diseases


def undeclared(groupings: Groupings) -> set[tuple[str, str]]:
    """The pairs that are ``Undeclared``, two equal member sets once and in name order."""
    under = {name: below(name, groupings) for name in groupings}
    pairs = {
        (parent, child)
        for parent, child in itertools.permutations(groupings, 2)
        if under[child][1]
        and under[child][1] <= under[parent][1]
        and child not in under[parent][0]
        and parent not in under[child][0]
    }
    return {
        (parent, child)
        for parent, child in pairs
        if (child, parent) not in pairs or parent.casefold() < child.casefold()
    }


def nestings(names: str, listings: Iterable[tuple]) -> Iterator[Groupings]:
    """Every way to nest these groupings, cycles and self-references included, with each
    way in ``listings`` for them to list diseases."""
    nested = [
        c for n in range(len(names) + 1) for c in itertools.combinations(names, n)
    ]
    rows = itertools.product(listings, itertools.product(nested, repeat=len(names)))
    for diseases, children in rows:
        columns = zip(names, diseases, children, strict=True)
        yield {n: grouping(n, diseases=d, nested=c) for n, d, c in columns}


def compare_members(corpus: Groupings) -> bool:
    """Check that ``iter_disease_targets`` yields exactly each ``Member``."""
    checks = [(name, corpus) for name in corpus]
    own = [("in a",), ("in b",), ("in c",), ("in d",)]
    checks += [("a", nesting) for nesting in nestings("abcd", [own])]
    wrong = [
        f"{name} in {sorted(groupings)}"
        for name, groupings in checks
        if g.expanded_disease_members(name, groupings) != below(name, groupings)[1]
    ]
    return summarize(f"nested members: {len(checks)} groupings", wrong)


def compare_containments(corpus: Groupings) -> bool:
    """Check that ``compute_nesting_report`` lists exactly each ``Undeclared`` pair."""
    listings = itertools.product(((), ("x",), ("y",), ("x", "y")), repeat=3)
    found, wrong, checks = 0, [], [corpus, *nestings("abc", listings)]
    for groupings in checks:
        report = g.compute_nesting_report(groupings).containments
        got, want = {(c.parent, c.child) for c in report}, undeclared(groupings)
        found += len(want)
        if got != want:
            rows = {
                n: [m["member"] for m in d["members"]] for n, d in groupings.items()
            }
            wrong.append(f"groupings.py {got}, model {want}, for {rows}"[:300])
    return summarize(
        f"undeclared containments: {len(checks)} sets of groupings, {found} pairs",
        wrong,
    )


def main() -> int:
    if not MODEL.exists():
        sys.exit(f"{MODEL} is missing: run `lake build` in {Path(__file__).parent}")
    g.set_live_lookup_enabled(False)
    corpus = g.load_groupings_by_name(sorted(g.GROUPINGS_DIR.glob("*.yaml")))
    checks = [
        compare("min_frequency leaves", frequency_cases()),
        compare("module leaves", module_cases()),
        compare("small criteria", cases(small_groupings(), INDEX)),
        compare("kb/groupings", cases(corpus, load_index())),
        compare_members(corpus),
        compare_containments(corpus),
    ]
    return 0 if all(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
