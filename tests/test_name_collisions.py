"""Tests for pathograph name-collision detection (issue #15443).

Rows sharing a ``name`` collapse into one node in ``dismech.graph``. These
tests pin the classification, that :func:`collect_graph_nodes` is unchanged by
the shared iterator, the gate's baseline behaviour, and its wiring.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

from dismech.graph import (
    build_causal_graph,
    collect_graph_nodes,
    find_name_collisions,
    iter_graph_node_rows,
)

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_name_collisions.py"
BASELINE = ROOT / "tests" / "name_collision_baseline.txt"
sys.path.insert(0, str(ROOT / "scripts"))


def _kinds(disorder):
    return {c.name: c.kind for c in find_name_collisions(disorder)}


def test_unstratified_same_section_rows_collide():
    d = {"phenotypes": [{"name": "Dehydration"}, {"name": "Dehydration"}]}
    assert _kinds(d) == {"Dehydration": "UNSTRATIFIED"}


def test_rows_with_distinct_subtypes_are_stratified():
    d = {
        "phenotypes": [
            {"name": "Primary amenorrhea", "subtype": "CAIS"},
            {"name": "Primary amenorrhea", "subtype": "PAIS"},
        ]
    }
    assert _kinds(d) == {"Primary amenorrhea": "STRATIFIED"}


@pytest.mark.parametrize(
    "subtypes",
    [
        ("Vascular EDS", "Vascular EDS"),  # same subtype twice
        ("SGCG", None),  # one row unstratified
        ("Type 1", "Type 2", None),  # Gaucher GBA1 shape
    ],
)
def test_partial_or_repeated_subtypes_are_unstratified(subtypes):
    rows = [{"name": "X", **({"subtype": s} if s else {})} for s in subtypes]
    assert _kinds({"genetic": rows}) == {"X": "UNSTRATIFIED"}


def test_cross_section_match_does_not_hide_an_unstratified_pair():
    """Review of #16431: classifying the whole name let CROSS_SECTION win."""
    d = {
        "pathophysiology": [{"name": "Fatigue"}],
        "phenotypes": [{"name": "Fatigue"}, {"name": "Fatigue"}],
    }
    kinds = sorted(c.kind for c in find_name_collisions(d))
    assert kinds == ["CROSS_SECTION", "UNSTRATIFIED"]
    (pair,) = [c for c in find_name_collisions(d) if c.kind == "UNSTRATIFIED"]
    assert {r.source for r in pair.rows} == {"phenotypes"}


def test_cross_section_includes_variants_and_animal_models():
    d = {
        "pathophysiology": [{"name": "Nephrocalcinosis"}],
        "phenotypes": [{"name": "Nephrocalcinosis"}],
        "genetic": [{"name": "ASPA", "variants": [{"name": "SVA insertion"}]}],
        "animal_models": [{"name": "SVA insertion"}],
    }
    assert _kinds(d) == {
        "Nephrocalcinosis": "CROSS_SECTION",
        "SVA insertion": "CROSS_SECTION",
    }


def test_unique_names_report_nothing_and_lost_rows_counts_merges():
    assert find_name_collisions({"phenotypes": [{"name": "A"}, {"name": "B"}]}) == []
    d = {"phenotypes": [{"name": "A"}, {"name": "A"}, {"name": "A"}]}
    (collision,) = find_name_collisions(d)
    assert collision.lost_rows == 2


def test_collect_graph_nodes_still_lets_the_last_row_win():
    d = {
        "phenotypes": [
            {"name": "Bone Pain", "description": "first"},
            {"name": "Bone Pain", "description": "second"},
        ]
    }
    nodes = collect_graph_nodes(d)
    assert list(nodes) == ["Bone Pain"]
    assert nodes["Bone Pain"].description == "second"
    assert len(list(iter_graph_node_rows(d))) == 2


def test_graph_node_count_matches_the_names_left_after_collisions():
    """The #15443 reproducer's shape: every colliding row but one drops out."""
    d = {
        "pathophysiology": [
            {
                "name": "Lesion",
                "downstream": [{"target": "Amenorrhea"}, {"target": "Infertility"}],
            }
        ],
        "phenotypes": [
            {"name": "Amenorrhea", "subtype": "CAIS"},
            {"name": "Amenorrhea", "subtype": "PAIS"},
            {"name": "Infertility"},
        ],
    }
    rows = [r for r in iter_graph_node_rows(d) if r.source == "phenotypes"]
    names = {r.name for r in rows}
    nodes = [
        n for n, i in build_causal_graph(d).nodes.items() if i.node_type == "phenotype"
    ]
    lost = sum(c.lost_rows for c in find_name_collisions(d))
    assert (len(rows), lost) == (3, 1)
    assert len(rows) - len(names) == lost
    assert len(nodes) == len(names)


@pytest.mark.ci_step_twin("uv run python scripts/check_name_collisions.py")
def test_committed_kb_has_no_new_unstratified_collisions():
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        capture_output=True,
        text=True,
        cwd=ROOT,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_new_unstratified_collision_fails_the_gate(tmp_path, capsys):
    import check_name_collisions as mod

    entry = tmp_path / "Example.yaml"
    entry.write_text(
        "name: Example\nphenotypes:\n- name: Fatigue\n- name: Fatigue\n",
        encoding="utf-8",
    )
    assert mod.main([str(entry)]) == 1
    assert "'Fatigue'" in capsys.readouterr().out


def test_stratified_and_cross_section_do_not_fail_the_gate(tmp_path):
    import check_name_collisions as mod

    entry = tmp_path / "Example.yaml"
    entry.write_text(
        "name: Example\n"
        "pathophysiology:\n- name: Fibrosis\n"
        "phenotypes:\n- name: Fibrosis\n"
        "- name: Amenorrhea\n  subtype: CAIS\n- name: Amenorrhea\n  subtype: PAIS\n",
        encoding="utf-8",
    )
    assert mod.main([str(entry)]) == 0


def test_extra_copy_of_a_grandfathered_name_fails(tmp_path, monkeypatch, capsys):
    """Review of #16431: the baseline grandfathers a row count, not just a name."""
    import check_name_collisions as mod

    entry = tmp_path / "Example.yaml"
    entry.write_text(
        "name: Example\nphenotypes:\n- name: Fatigue\n- name: Fatigue\n- name: Fatigue\n",
        encoding="utf-8",
    )
    key = f"{mod._display(entry)}\tphenotypes\tFatigue"
    monkeypatch.setattr(mod, "load_baseline", lambda: {key: 2})
    assert mod.main([str(entry)]) == 1
    monkeypatch.setattr(mod, "load_baseline", lambda: {key: 3})
    assert mod.main([str(entry)]) == 0
    capsys.readouterr()


def test_missing_path_is_a_usage_error(tmp_path, capsys):
    import check_name_collisions as mod

    assert mod.main([str(tmp_path / "Nope.yaml")]) == 2
    assert "OK:" not in capsys.readouterr().out


def test_update_baseline_refuses_paths_and_never_adds(tmp_path):
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--update-baseline", "kb/disorders/Cholera.yaml"],
        capture_output=True,
        text=True,
        cwd=ROOT,
        check=False,
    )
    assert result.returncode != 0
    assert "whole-KB only" in result.stderr


def test_baseline_is_well_formed_and_sorted():
    rows = [
        line
        for line in BASELINE.read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    ]
    assert rows == sorted(rows)
    for row in rows:
        fields = row.split("\t")
        assert len(fields) == 4, row
        assert int(fields[3]) >= 2, row


def test_gate_is_wired_into_qc_and_ci():
    justfile = (ROOT / "project.justfile").read_text()
    qc = next(line for line in justfile.splitlines() if line.startswith("qc:"))
    assert "check-name-collisions" in qc.split()
    workflow = (ROOT / ".github" / "workflows" / "main.yaml").read_text()
    assert ":: uv run python scripts/check_name_collisions.py\n" in workflow


def test_names_differing_only_in_case_collide():
    """Issue #21687: the graph keys on the literal name, a reader cannot.

    ``Short Stature`` and ``Short stature`` are two nodes in
    ``dismech.graph``, so an edge between them draws an arrow between what the
    page shows as one concept written twice -- and
    ``list-disconnected-phenotypes`` scores the phenotype as *connected*,
    because an edge does point at it.
    """
    d = {
        "pathophysiology": [{"name": "Short Stature"}],
        "phenotypes": [{"name": "Short stature"}],
    }
    (collision,) = find_name_collisions(d)
    assert collision.kind == "CROSS_SECTION"
    assert collision.case_differing
    assert collision.names == ("Short Stature", "Short stature")


def test_case_differing_rows_in_one_section_are_gated():
    """The within-section class is the gated one, and case must not dodge it.

    Two phenotype rows for one feature, spelled differently, are the duplicate
    ``UNSTRATIFIED`` accident the gate exists for -- not a cross-section pair.
    """
    d = {
        "phenotypes": [
            {"name": "Sparse pubic hair"},
            {"name": "Sparse Pubic Hair"},
        ]
    }
    (collision,) = find_name_collisions(d)
    assert collision.kind == "UNSTRATIFIED"
    assert collision.case_differing


def test_case_differing_rows_still_respect_subtype_stratification():
    """Case folding must not turn a legitimate stratified pair into a defect."""
    d = {
        "phenotypes": [
            {"name": "Hearing loss", "subtype": "Type 1"},
            {"name": "Hearing Loss", "subtype": "Type 2"},
        ]
    }
    (collision,) = find_name_collisions(d)
    assert collision.kind == "STRATIFIED"
    assert collision.case_differing


def test_exact_matches_are_not_reported_as_case_differing():
    d = {"phenotypes": [{"name": "Dehydration"}, {"name": "Dehydration"}]}
    (collision,) = find_name_collisions(d)
    assert not collision.case_differing
    assert collision.names == ("Dehydration",)


def test_a_group_mixing_both_cases_counts_each_consequence_once():
    """``A``, ``A``, ``a``: one row dropped and one feature drawn twice.

    A group can hold an exact repeat *and* a differing spelling, and then
    neither consequence describes it alone. The report derives both from the
    distinct spellings rather than branching on ``case_differing``, which would
    call this two extra nodes and no dropped row. No such group exists in `kb/`
    today, so only this test holds the arithmetic (#21687).
    """
    d = {
        "phenotypes": [
            {"name": "Dehydration"},
            {"name": "Dehydration"},
            {"name": "dehydration"},
        ]
    }
    (collision,) = find_name_collisions(d)
    assert collision.case_differing
    assert collision.names == ("Dehydration", "dehydration")
    assert collision.rows_merged_away == 1
    assert collision.extra_nodes_drawn == 1
    assert collision.lost_rows == 2  # the raw count, which is neither of those


def test_the_report_attributes_a_mixed_group_to_both_consequences(tmp_path):
    """The same group, through ``--report``, which is what a reader sees.

    The assertions above are on ``NameCollision``; this one runs the script, so
    it fails if the report stops using those properties and goes back to
    deriving its counts from ``case_differing`` (#21687).
    """
    path = tmp_path / "Mixed.yaml"
    path.write_text(
        "name: Mixed\nphenotypes:\n- name: Dehydration\n"
        "- name: Dehydration\n- name: dehydration\n"
    )
    out = subprocess.run(
        [sys.executable, str(SCRIPT), "--report", str(path)],
        capture_output=True,
        text=True,
        cwd=ROOT,
        check=True,
    ).stdout
    line = next(ln for ln in out.splitlines() if ln.startswith("== UNSTRATIFIED"))
    assert "1 row(s) merged away" in line
    assert "drawn as 1 extra node(s)" in line


def test_within_section_collision_names_itself_from_its_own_rows():
    """The baseline key uses ``collision.name``; it must come from the section.

    With case folding the group spans sections, so the first row of the whole
    group can sit in another one. A within-section collision takes its name
    from its own first row, which keeps every existing baseline key -- where
    the names are identical anyway -- byte for byte the same.
    """
    d = {
        "pathophysiology": [{"name": "Anemia"}],
        "phenotypes": [{"name": "anemia"}, {"name": "anemia"}],
    }
    within = [c for c in find_name_collisions(d) if c.kind == "UNSTRATIFIED"]
    assert [c.name for c in within] == ["anemia"]
