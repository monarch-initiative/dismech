"""Tests for the mechanism-side pathograph report.

The mirror of ``check_disconnected_phenotypes``: which pathophysiology nodes
reach no phenotype, and where phenotypes attach relative to the lesion.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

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


@pytest.mark.kb_data
def test_the_worked_entry_reproduces_its_reported_shape():
    """``Baraitser-Winter``: 70 of 75 phenotype edges leave the root lesion.

    The node one step below it, ``Cortical Developmental Malformation``, names
    lissencephaly, heterotopia and corpus-callosum abnormalities in its own
    ``description`` while those phenotypes attach to the root instead
    (issue #23280). Pinned so the report cannot silently stop seeing it.
    """
    report = assess(
        ROOT / "kb/disorders/Baraitser-Winter_Cerebrofrontofacial_Syndrome.yaml"
    )
    assert report is not None
    top = report.largest
    assert top is not None
    assert top.is_root
    assert top.phenotype_edges >= 60
    assert report.largest_share > 85
    assert FINDING_HUB in report.findings
    assert FINDING_ROOT_ATTACHED in report.findings


def test_the_cli_runs_over_a_real_entry():
    """No ``ci_step_twin`` marker: this report is not a CI step.

    It exits 0 by design, so there is nothing for a gate to fail on, and the
    marker's own guard requires a matching ungated step in ``main.yaml``.
    """
    proc = subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            "kb/disorders/Shwachman-Diamond_Syndrome.yaml",
            "--format",
            "list",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert FINDING_DEAD_END in proc.stdout
