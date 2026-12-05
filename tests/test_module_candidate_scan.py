"""Matching rules behind the mechanism-module gap report's counts.

`scripts/module_candidate_scan.py` counts the pathophysiology nodes that fall
inside a candidate module's draft scope. The report reads those counts as "a
vocabulary recurs", so the tests pin the three rules a reader has to be able to
rely on: a bound term matches on its own, the exclusion pattern wins over
everything, and an entry counts as unwired only when none of its matching
nodes conforms to a module.

The last test guards the committed candidate definitions. Their GO and CL
identifiers must all be terms the KB has already bound, which is what makes
them checkable against the term cache without a network lookup.
"""

import csv
import sys
from pathlib import Path

# Inline the path rather than assigning ROOT first: ruff's E402 allows an
# import preceded by a `sys.path` preamble, but an intervening assignment
# breaks that allowance (#9964).
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from module_candidate_scan import (
    CANDIDATES_FILE,
    Candidate,
    _compile,
    load_candidates,
    match_kind,
    scan,
    summarize,
)

ROOT = Path(__file__).parent.parent


def _candidate(go=(), cl=(), name="", exclude=""):
    return Candidate(
        id="c",
        reviewed=False,
        title="A candidate",
        go_terms=frozenset(go),
        cl_terms=frozenset(cl),
        name_pattern=_compile(name),
        exclude_pattern=_compile(exclude),
    )


def _node(name, go=(), cl=(), conforms_to=None):
    node = {
        "name": name,
        "biological_processes": [{"term": {"id": term}} for term in go],
        "cell_types": [{"term": {"id": term}} for term in cl],
    }
    if conforms_to:
        node["conforms_to"] = conforms_to
    return node


def test_a_bound_term_matches_without_a_name_hit():
    candidate = _candidate(go=["GO:0030220"], name="proplatelet")
    assert match_kind(candidate, "Thrombocytopenia", {"GO:0030220"}, set()) == "term"
    assert match_kind(candidate, "Thrombocytopenia", {"GO:0007599"}, set()) is None


def test_a_cell_type_matches_only_through_the_cell_type_list():
    candidate = _candidate(cl=["CL:0000556"])
    assert match_kind(candidate, "N", set(), {"CL:0000556"}) == "term"
    assert match_kind(candidate, "N", {"CL:0000556"}, set()) is None


def test_the_name_pattern_is_case_insensitive():
    candidate = _candidate(go=["GO:0030220"], name="proplatelet")
    assert (
        match_kind(candidate, "Impaired PROPLATELET Formation", set(), set()) == "name"
    )
    assert (
        match_kind(candidate, "Impaired Proplatelet Formation", {"GO:0030220"}, set())
        == "name+term"
    )


def test_the_exclusion_pattern_wins_over_a_term_match():
    candidate = _candidate(go=["GO:0030220"], exclude="thrombocytosis")
    assert (
        match_kind(candidate, "Reactive Thrombocytosis", {"GO:0030220"}, set()) is None
    )


def test_an_entry_is_unwired_only_when_no_matching_node_conforms():
    candidate = _candidate(go=["GO:0030220"])
    entries = [
        (
            "Wired_Entry",
            {
                "pathophysiology": [
                    _node("A", go=["GO:0030220"], conforms_to="some_module#Node"),
                    _node("B", go=["GO:0030220"]),
                ]
            },
        ),
        ("Unwired_Entry", {"pathophysiology": [_node("C", go=["GO:0030220"])]}),
        ("Unmatched_Entry", {"pathophysiology": [_node("D", go=["GO:0007599"])]}),
    ]
    found = scan([candidate], entries)
    assert summarize(found["c"]) == (3, 2, 1)
    assert [match.conforms_to for match in found["c"]] == [
        ("some_module#Node",),
        (),
        (),
    ]


def test_committed_candidates_cite_only_terms_the_kb_has_bound():
    candidates = load_candidates(ROOT / CANDIDATES_FILE)
    assert len({candidate.id for candidate in candidates}) == len(candidates)
    assert all(
        candidate.go_terms or candidate.cl_terms or candidate.name_pattern
        for candidate in candidates
    )
    cached = set()
    for prefix in ("go", "cl"):
        with (ROOT / "cache" / prefix / "terms.csv").open(newline="") as handle:
            cached.update(row[0] for row in csv.reader(handle) if row)
    cited = set()
    for candidate in candidates:
        cited |= candidate.go_terms | candidate.cl_terms
    assert cited <= cached, sorted(cited - cached)
