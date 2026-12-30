"""Criteria that contradict each other must not be reported as a membership error.

A disease that satisfies a SUFFICIENT block and fails a NECESSARY one belongs in the
grouping by the first and not by the second. The audit used to call it NOT_SATISFIED
when listed and a candidate when not, and both send the curator to the member list,
where nothing helps: drop the disease and it comes back as a candidate. The case that
found this was ``Disorders of Protein and Lipid Glycosylation``, whose NECESSARY block
named a narrower GO term than the grouping nested in it.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from dismech import groupings as G
from dismech.render import render_all_groupings


def _gene(hgnc: str) -> dict:
    return {
        "criterion_predicate": "HAS_GENE",
        "description": f"Caused by {hgnc}.",
        "gene": {"term": {"id": hgnc}},
    }


def _grouping(*members: str, necessary: dict | None = None) -> dict:
    return {
        "name": "G",
        "description": "A test grouping.",
        "members": [{"member": m, "member_type": "DISEASE"} for m in members],
        "membership_criteria": [
            {
                "description": "Every member has gene 2.",
                "criteria_semantics": "NECESSARY",
                "logic": necessary or _gene("hgnc:2"),
            },
            {
                "description": "Everything with gene 1 is a member.",
                "criteria_semantics": "SUFFICIENT",
                "logic": _gene("hgnc:1"),
            },
        ],
    }


GENES = {"Torn": {"hgnc:1"}, "Fits": {"hgnc:1", "hgnc:2"}, "Fails": {"hgnc:3"}}
INDEX = {name: G.DiseaseFacts(name, gene_ids=ids) for name, ids in GENES.items()}


@pytest.mark.parametrize("members", [(), ("Torn",)], ids=["not listed", "listed"])
def test_conflict_does_not_depend_on_the_member_list(members):
    conflicts = G.find_criteria_conflicts(_grouping(*members), INDEX)
    assert conflicts == {"Torn": ([1], [0])}  # accepted by block 1, rejected by 0


def test_conflicted_disease_is_not_a_candidate():
    """Adding it would only turn the candidate into a contradiction."""
    assert G.find_candidate_members(_grouping(), INDEX, {}) == ["Fits"]


def test_unknown_is_not_a_conflict():
    unscored = {"criterion_predicate": "OTHER", "description": "Free text."}
    grouping = _grouping(necessary=unscored)
    assert G.find_criteria_conflicts(grouping, INDEX) == {}
    assert G.find_candidate_members(grouping, INDEX, {}) == ["Fits", "Torn"]


@pytest.fixture
def small_kb(monkeypatch, tmp_path: Path) -> Path:
    """A checkout holding the three diseases, a module, and a disease at its node B."""
    for folder in ("disorders", "groupings", "modules"):
        (tmp_path / folder).mkdir()
        monkeypatch.setattr(G, f"{folder.upper()}_DIR", tmp_path / folder)
    for name, genes in GENES.items():
        entry = {
            "name": name,
            "genetic": [{"gene_term": {"term": {"id": g}}} for g in sorted(genes)],
        }
        (tmp_path / "disorders" / f"{name}.yaml").write_text(yaml.safe_dump(entry))
    nodes = {"name": "m", "pathophysiology": [{"name": "A"}, {"name": "B"}]}
    (tmp_path / "modules" / "m.yaml").write_text(yaml.safe_dump(nodes))
    at_b = {"name": "At B", "pathophysiology": [{"name": "x", "conforms_to": "m#B"}]}
    (tmp_path / "disorders" / "At_B.yaml").write_text(yaml.safe_dump(at_b))
    yield tmp_path
    G.set_live_lookup_enabled(True)


def _write(kb: Path, grouping: dict) -> str:
    path = kb / "groupings" / "G.yaml"
    path.write_text(yaml.safe_dump(grouping, sort_keys=False))
    return str(path)


@pytest.mark.parametrize("members", [("Fits",), ("Fits", "Torn")])
def test_strict_audit_fails_until_the_criteria_change(small_kb, capsys, members):
    """Dropping the disease must not turn the audit green."""
    path = _write(small_kb, _grouping(*members))

    assert G.main(["--strict", "--offline", path]) == 1
    out = capsys.readouterr().out
    assert "Torn: satisfies criteria 1, fails criteria 0" in out
    assert "candidate members" not in out
    assert ("NOT_SATISFIED (criteria conflict, see below)" in out) == (
        "Torn" in members
    )

    assert G.main(["--offline", path]) == 0  # advisory without --strict


@pytest.mark.parametrize("members", [("Fits",), ("Fits", "Torn")])
def test_page_reports_the_conflict_not_a_contradiction(small_kb, tmp_path, members):
    _write(small_kb, _grouping(*members))
    pages = tmp_path / "pages"
    render_all_groupings(
        small_kb / "groupings", pages, disorders_dir=small_kb / "disorders"
    )

    html = (pages / "G.html").read_text()
    assert ">criteria conflict</span>" in html
    assert "1 criteria conflict<" in html
    assert ">contradiction</span>" not in html
    assert "1 contradiction<" not in html


def test_conflict_that_rests_on_an_ignored_node_does_not_fail_the_audit(
    small_kb, tmp_path, capsys
):
    """A module criterion matches at any node, whichever one it names (dismech#9403).

    Here that is the only reason the SUFFICIENT block accepts the disease, so the
    criteria as written may not conflict at all.
    """
    grouping = _grouping("Fits")
    grouping["membership_criteria"][1]["logic"] = {
        "criterion_predicate": "CONFORMS_TO_MODULE",
        "description": "Runs node A.",
        "module": "m#A",
    }
    path = _write(small_kb, grouping)

    assert G.main(["--strict", "--offline", path]) == 0
    out = capsys.readouterr().out
    assert "At B: satisfies criteria 1, fails criteria 0" in out
    assert "no conflict if the #Node anchors were honoured" in out

    pages = tmp_path / "pages"
    render_all_groupings(
        small_kb / "groupings", pages, disorders_dir=small_kb / "disorders"
    )
    assert "1 criteria conflict<" not in (pages / "G.html").read_text()
