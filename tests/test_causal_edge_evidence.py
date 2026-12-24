"""Every `pathophysiology[].downstream[]` edge (a CausalEdge) needs its own evidence.

dismech#21833 (item 319's corpus-wide scope check) found that 49.8% of 80,575
downstream edges carried zero edge-level evidence, spread across 3,246
entries. Chris decided the fix is a hard rule going forward: a `CausalEdge`
must cite at least one `evidence` item. `linkml-validate` cannot grandfather a
pre-existing record, so the rule is enforced here as a ratchet instead of a
schema `minimum_cardinality` -- the same shape as `check_causal_targets.py`
for the bare-name pathograph targets right next to this slot.

These tests pin the finding logic and the grandfathering behaviour so the two
cannot drift: a brand-new uncited edge must fail, a cited edge must pass, and
an edge already recorded in `tests/causal_edge_evidence_baseline.txt` must
keep passing until someone adds evidence to it or removes it from the file.
"""

import re
import subprocess
import sys
from pathlib import Path

import pytest

# Inline the path rather than assigning ROOT first: ruff's E402 allows an
# import preceded by a `sys.path` preamble, but an intervening assignment
# breaks that allowance (see tests/test_causal_targets.py for the same note).
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from check_causal_edge_evidence import find_in

ROOT = Path(__file__).parent.parent
SCRIPT = ROOT / "scripts" / "check_causal_edge_evidence.py"
BASELINE = ROOT / "tests" / "causal_edge_evidence_baseline.txt"


def _entry(**sections):
    return sections


def test_downstream_edge_with_no_evidence_is_a_finding():
    data = _entry(
        pathophysiology=[
            {
                "name": "Node A",
                "downstream": [{"target": "Node B", "description": "no citation"}],
            },
            {"name": "Node B"},
        ]
    )
    findings = find_in(data, "x.yaml")
    assert [(f.source, f.target) for f in findings] == [("Node A", "Node B")]


def test_downstream_edge_with_an_empty_evidence_list_is_still_a_finding():
    """`evidence: []` is not evidence; it must read the same as absent."""
    data = _entry(
        pathophysiology=[
            {"name": "Node A", "downstream": [{"target": "Node B", "evidence": []}]},
        ]
    )
    assert [f.target for f in find_in(data, "x.yaml")] == ["Node B"]


def test_downstream_edge_with_evidence_is_clean():
    data = _entry(
        pathophysiology=[
            {
                "name": "Node A",
                "downstream": [
                    {
                        "target": "Node B",
                        "evidence": [
                            {
                                "reference": "PMID:12345678",
                                "supports": "SUPPORT",
                                "snippet": "exact quote",
                                "explanation": "why",
                            }
                        ],
                    }
                ],
            }
        ]
    )
    assert find_in(data, "x.yaml") == []


def test_entry_with_no_pathophysiology_section_has_no_findings():
    assert find_in(_entry(), "x.yaml") == []


def test_committed_baseline_row_still_passes(monkeypatch, capsys):
    """An already-grandfathered legacy edge must not become a new failure.

    Pulls the first real baseline row and re-checks the file it names, the
    same way `test_causal_targets.test_single_file_invocation_reports_no_
    stale_rows` exercises a real file rather than a synthetic one.
    """
    import check_causal_edge_evidence as mod

    lines = [
        line
        for line in BASELINE.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    assert lines, "the committed baseline must not be empty"
    path, _source, _target = lines[0].split("\t")

    monkeypatch.setattr(sys, "argv", ["check_causal_edge_evidence.py", path])
    exit_code = mod.main()
    out = capsys.readouterr().out

    assert exit_code == 0, out
    assert "OK: no new uncited pathograph downstream edges" in out


def test_stale_baseline_rows_are_reported_without_failing(
    tmp_path, monkeypatch, capsys
):
    """A fixed edge's row must not silently inflate the grandfathered count."""
    import check_causal_edge_evidence as mod

    committed = mod.BASELINE_PATH.read_text(encoding="utf-8")
    real = len(
        [
            line
            for line in committed.splitlines()
            if line.strip() and not line.startswith("#")
        ]
    )

    ghost = "kb/disorders/Nonexistent.yaml\tGhost Node\tGhost Target"
    padded = tmp_path / "baseline.txt"
    padded.write_text(committed + ghost + "\n")
    monkeypatch.setattr(mod, "BASELINE_PATH", padded)
    monkeypatch.setattr(sys, "argv", ["check_causal_edge_evidence.py"])

    exit_code = mod.main()
    out = capsys.readouterr().out

    assert exit_code == 0, (
        "a stale row is not a failure -- the tree is better, not worse"
    )
    reported = re.search(r"note: (\d+) baseline row\(s\) no longer match", out)
    assert reported, "the stale row was not reported at all"
    stale_count = int(reported.group(1))
    assert stale_count >= 1
    assert "Ghost Node" in out
    assert f"({real + 1 - stale_count} no-evidence edge(s) grandfathered)" in out


def test_single_file_invocation_reports_no_stale_rows(monkeypatch, capsys):
    """Stale detection is only meaningful over the whole tree."""
    import check_causal_edge_evidence as mod

    monkeypatch.setattr(
        sys, "argv", ["check_causal_edge_evidence.py", "kb/disorders/Asthma.yaml"]
    )
    exit_code = mod.main()
    out = capsys.readouterr().out

    assert exit_code == 0
    assert "no longer match" not in out, "per-file mode cannot judge staleness"


def test_update_baseline_refuses_to_be_scoped_to_paths():
    before = BASELINE.read_bytes()

    result = subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            "--update-baseline",
            "kb/disorders/Asthma.yaml",
        ],
        capture_output=True,
        text=True,
        cwd=ROOT,
        check=False,
    )

    assert result.returncode != 0
    assert "cannot be scoped" in result.stderr
    assert BASELINE.read_bytes() == before, "the committed baseline must be untouched"


def test_a_new_uncited_edge_in_a_fresh_file_fails_the_gate(
    tmp_path, monkeypatch, capsys
):
    """The actual regression this guard exists to catch: a brand-new edge."""
    import check_causal_edge_evidence as mod

    probe = tmp_path / "Probe.yaml"
    probe.write_text(
        "name: Probe\n"
        "pathophysiology:\n"
        "- name: Node A\n"
        "  downstream:\n"
        "  - target: Node B\n"
        "    description: a brand new, never-baselined edge\n"
        "- name: Node B\n"
    )
    monkeypatch.setattr(sys, "argv", ["check_causal_edge_evidence.py", str(probe)])

    exit_code = mod.main()
    out = capsys.readouterr().out

    assert exit_code == 1
    assert "Node A" in out and "Node B" in out
    assert "1 finding(s)." in out


def test_a_new_edge_with_evidence_in_a_fresh_file_passes(tmp_path, monkeypatch, capsys):
    import check_causal_edge_evidence as mod

    probe = tmp_path / "Probe.yaml"
    probe.write_text(
        "name: Probe\n"
        "pathophysiology:\n"
        "- name: Node A\n"
        "  downstream:\n"
        "  - target: Node B\n"
        "    evidence:\n"
        "    - reference: PMID:12345678\n"
        "      supports: SUPPORT\n"
        "      snippet: exact quote\n"
        "      explanation: why\n"
        "- name: Node B\n"
    )
    monkeypatch.setattr(sys, "argv", ["check_causal_edge_evidence.py", str(probe)])

    exit_code = mod.main()
    assert exit_code == 0, capsys.readouterr().out


def test_malformed_yaml_is_still_left_to_the_parse_gates(tmp_path, monkeypatch, capsys):
    """Only a parse-independent OSError should be a usage error here."""
    broken = tmp_path / "Broken.yaml"
    broken.write_text("name: [unterminated\n")

    import check_causal_edge_evidence as mod

    monkeypatch.setattr(sys, "argv", ["check_causal_edge_evidence.py", str(broken)])
    exit_code = mod.main()

    assert exit_code == 0
    assert "ERROR" not in capsys.readouterr().err


@pytest.mark.ci_step_twin("scripts/check_causal_edge_evidence.py")
def test_committed_kb_has_no_new_uncited_downstream_edges():
    """The gate itself, over the real KB."""
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        capture_output=True,
        text=True,
        cwd=ROOT,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
