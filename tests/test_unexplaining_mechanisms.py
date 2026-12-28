"""Tests for the mechanism-side pathograph report.

The mirror of ``check_disconnected_phenotypes``: which pathophysiology nodes
reach no phenotype, and where phenotypes attach relative to the lesion.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_unexplaining_mechanisms.py"
sys.path.insert(0, str(ROOT / "scripts"))

from check_unexplaining_mechanisms import (
    FINDING_DEAD_END,
    FINDING_HUB,
    FINDING_ROOT_ATTACHED,
    MIN_EDGES_FOR_SHARE,
    assess,
    main,
)


def _write(tmp_path: Path, data: str) -> Path:
    path = tmp_path / "Entry.yaml"
    path.write_text(data, encoding="utf-8")
    return path


def test_a_node_with_no_path_to_a_phenotype_is_a_dead_end(tmp_path):
    report = assess(
        _write(
            tmp_path,
            """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: Explained
- name: Stranded
phenotypes:
- name: Explained
""",
        )
    )
    assert report is not None
    assert [m.name for m in report.dead_ends] == ["Stranded"]
    assert FINDING_DEAD_END in report.findings


def test_a_node_reaching_a_phenotype_through_another_node_is_not_a_dead_end(tmp_path):
    """Reachability, not adjacency: the chain is what the report follows."""
    report = assess(
        _write(
            tmp_path,
            """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: Middle
- name: Middle
  downstream:
  - target: Explained
phenotypes:
- name: Explained
""",
        )
    )
    assert report is not None
    assert report.dead_ends == []
    assert [m.phenotype_edges for m in report.mechanisms] == [0, 1]


def test_a_self_loop_neither_explains_nor_parents(tmp_path):
    """A node whose only edge names itself is still a dead end, and still a root."""
    report = assess(
        _write(
            tmp_path,
            """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: Lesion
phenotypes:
- name: Unexplained
""",
        )
    )
    assert report is not None
    assert [m.name for m in report.dead_ends] == ["Lesion"]
    assert report.mechanisms[0].is_root


def test_phenotype_edges_from_the_lesion_are_root_attached(tmp_path):
    report = assess(
        _write(
            tmp_path,
            """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: Straight to a feature
  - target: Middle
- name: Middle
  downstream:
  - target: Explained properly
phenotypes:
- name: Straight to a feature
- name: Explained properly
""",
        )
    )
    assert report is not None
    assert report.root_attached == 1
    assert FINDING_ROOT_ATTACHED in report.findings


def test_a_treatment_edge_does_not_explain_a_phenotype(tmp_path):
    """Only ``CAUSAL_PREDICATES`` count, as in the sibling report.

    A ``treats`` edge says the feature is addressed, not what produces it, so
    the mechanism that merely treats it has explained nothing.
    """
    report = assess(
        _write(
            tmp_path,
            """
name: Entry
pathophysiology:
- name: Lesion
phenotypes:
- name: Treated feature
treatments:
- name: A drug
  target_phenotypes:
  - target: Treated feature
""",
        )
    )
    assert report is not None
    assert [m.name for m in report.dead_ends] == ["Lesion"]


def test_hub_needs_both_a_share_and_enough_edges(tmp_path):
    """Below the edge floor a share is noise, so no hub is reported."""
    targets = "\n".join(f"  - target: P{i}" for i in range(MIN_EDGES_FOR_SHARE))
    phenotypes = "\n".join(f"- name: P{i}" for i in range(MIN_EDGES_FOR_SHARE))
    big = assess(
        _write(
            tmp_path,
            f"name: Entry\npathophysiology:\n- name: Lesion\n  downstream:\n{targets}\n"
            f"phenotypes:\n{phenotypes}\n",
        )
    )
    assert big is not None
    assert big.largest_share == 100.0
    assert FINDING_HUB in big.findings

    small = assess(
        _write(
            tmp_path,
            """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: P1
phenotypes:
- name: P1
""",
        )
    )
    assert small is not None
    assert small.largest_share == 100.0
    assert FINDING_HUB not in small.findings


def test_entries_without_mechanism_nodes_are_skipped(tmp_path):
    assert assess(_write(tmp_path, "name: Entry\nphenotypes:\n- name: A\n")) is None


def test_a_directory_with_no_entries_is_a_usage_error(tmp_path, capsys):
    (tmp_path / "empty").mkdir()
    assert main([str(tmp_path / "empty"), "--format", "tsv"]) == 2
    assert "contains no *.yaml entries" in capsys.readouterr().err


def test_strict_exits_one_only_for_a_selected_finding(tmp_path):
    _write(
        tmp_path,
        """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: Explained
- name: Stranded
phenotypes:
- name: Explained
""",
    )
    entry = str(tmp_path / "Entry.yaml")
    assert main([entry, "--format", "list", "--strict", "--finding", FINDING_DEAD_END]) == 1
    assert main([entry, "--format", "list", "--strict", "--finding", FINDING_HUB]) == 0


def test_the_worked_shape_is_reported(tmp_path):
    """The shape issue #23280 describes, not the entry that currently has it.

    A root lesion carrying nearly every phenotype edge while the node one step
    below it names some of those same phenotypes in its own ``description``.
    ``Baraitser-Winter`` was that entry when the report was written, which is
    exactly why it must not be the fixture: curating it is the point, and
    pinning its numbers would fail the next PR that rewires it.
    """
    nodes = "\n".join(f"  - target: P{i}" for i in range(MIN_EDGES_FOR_SHARE + 10))
    phenotypes = "\n".join(f"- name: P{i}" for i in range(MIN_EDGES_FOR_SHARE + 11))
    report = assess(
        _write(
            tmp_path,
            f"""
name: Entry
pathophysiology:
- name: Root Lesion
  downstream:
{nodes}
  - target: Downstream Node
- name: Downstream Node
  downstream:
  - target: P{MIN_EDGES_FOR_SHARE + 10}
phenotypes:
{phenotypes}
""",
        )
    )
    assert report is not None
    top = report.largest
    assert top is not None
    assert top.is_root
    assert top.phenotype_edges == MIN_EDGES_FOR_SHARE + 10
    assert report.largest_share > 85
    assert FINDING_HUB in report.findings
    assert FINDING_ROOT_ATTACHED in report.findings


def test_the_cli_runs_over_an_entry_on_disk(tmp_path):
    """No ``ci_step_twin`` marker: this report is not a CI step.

    It exits 0 by design, so there is nothing for a gate to fail on, and the
    marker's own guard requires a matching ungated step in ``main.yaml``.

    The entry is written here rather than named in ``kb/``: the dead end this
    asserts on is a curation defect, so a real entry would stop having it.
    """
    entry = _write(
        tmp_path,
        """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: Explained
- name: Stranded
phenotypes:
- name: Explained
""",
    )
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), str(entry), "--format", "list"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert FINDING_DEAD_END in proc.stdout


def test_finding_filters_the_printed_rows(tmp_path, capsys):
    """``--finding`` selected entries but ``render_list`` printed every finding.

    The review of dismech#23301 found that ``--finding HUB --format list``
    printed the entry's ``DEAD_END`` and ``ROOT_ATTACHED`` rows too, so anyone
    grepping or counting those lines got the wrong worklist.
    """
    _write(
        tmp_path,
        """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: Rooted
- name: Chain
  downstream:
"""
        + "".join(f"  - target: P{i}\n" for i in range(MIN_EDGES_FOR_SHARE))
        + """- name: Stranded
phenotypes:
- name: Rooted
"""
        + "".join(f"- name: P{i}\n" for i in range(MIN_EDGES_FOR_SHARE)),
    )
    entry = str(tmp_path / "Entry.yaml")

    # Every finding is present, so an unfiltered list prints all three kinds.
    assert main([entry, "--format", "list"]) == 0
    kinds = {line.split("\t")[0] for line in capsys.readouterr().out.splitlines()}
    assert kinds == {FINDING_DEAD_END, FINDING_ROOT_ATTACHED, FINDING_HUB}

    for finding in (FINDING_DEAD_END, FINDING_ROOT_ATTACHED, FINDING_HUB):
        assert main([entry, "--format", "list", "--finding", finding]) == 0
        rows = capsys.readouterr().out.splitlines()
        assert rows, f"{finding} selects the entry, so it must print at least one row"
        assert {r.split("\t")[0] for r in rows} == {finding}


def test_finding_filters_the_json_dead_end_list(tmp_path, capsys):
    _write(
        tmp_path,
        """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: Rooted
- name: Stranded
phenotypes:
- name: Rooted
""",
    )
    entry = str(tmp_path / "Entry.yaml")
    assert main([entry, "--format", "json", "--finding", FINDING_ROOT_ATTACHED]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload[0]["dead_ends"] == []
    assert main([entry, "--format", "json", "--finding", FINDING_DEAD_END]) == 0
    assert json.loads(capsys.readouterr().out)[0]["dead_ends"] == ["Stranded"]


def test_limit_zero_shows_every_row(tmp_path, capsys):
    """``--limit 0`` means "all", as in ``list-disconnected-phenotypes``."""
    _write(
        tmp_path,
        """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: Explained
- name: Stranded
phenotypes:
- name: Explained
""",
    )
    entry = str(tmp_path / "Entry.yaml")
    assert main([entry, "--format", "summary", "--limit", "0"]) == 0
    assert "Stranded" in capsys.readouterr().out
    assert main([entry, "--format", "summary", "--limit", "-1"]) == 0
    assert "Stranded" in capsys.readouterr().out


def test_an_entry_whose_mechanism_layer_reaches_nothing_is_marked(tmp_path, capsys):
    """Every node a dead end is a different problem from a few stranded ones."""
    _write(
        tmp_path,
        """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: Chain
- name: Chain
phenotypes:
- name: Unreached
""",
    )
    report = assess(tmp_path / "Entry.yaml")
    assert report is not None
    assert report.disconnected_layer is True
    assert len(report.dead_ends) == len(report.mechanisms) == 2

    assert main([str(tmp_path / "Entry.yaml"), "--format", "summary"]) == 0
    out = capsys.readouterr().out
    assert "no mechanism->phenotype edge: 1" in out
    assert "[no mechanism->phenotype edge at all]" in out


def test_a_partly_wired_entry_is_not_marked_as_severed(tmp_path):
    _write(
        tmp_path,
        """
name: Entry
pathophysiology:
- name: Lesion
  downstream:
  - target: Chain
- name: Chain
  downstream:
  - target: Explained
- name: Stranded
phenotypes:
- name: Explained
""",
    )
    report = assess(tmp_path / "Entry.yaml")
    assert report is not None
    assert report.disconnected_layer is False
    assert [m.name for m in report.dead_ends] == ["Stranded"]
