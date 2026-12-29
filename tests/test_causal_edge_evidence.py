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


@pytest.fixture
def checkout(tmp_path, monkeypatch):
    """A one-entry checkout with one grandfathered finding in its baseline."""
    import check_causal_edge_evidence as mod

    entry = tmp_path / "kb" / "disorders" / "Legacy.yaml"
    entry.parent.mkdir(parents=True)
    entry.write_text(
        "name: Legacy\n"
        "pathophysiology:\n"
        "- name: Node A\n"
        "  downstream:\n"
        "  - target: Node B\n"
        "- name: Node B\n",
        encoding="utf-8",
    )
    baseline = tmp_path / "baseline.txt"
    monkeypatch.setattr(mod, "ROOT", tmp_path)
    monkeypatch.setattr(mod, "BASELINE_PATH", baseline)
    findings, usage_errors = mod.collect([])
    assert len(findings) == 1 and not usage_errors
    mod.write_baseline(findings)
    return mod, entry, baseline


def test_a_grandfathered_finding_passes_and_a_new_one_fails(
    checkout, monkeypatch, capsys
):
    mod, _entry_path, baseline = checkout
    monkeypatch.setattr(sys, "argv", ["check_causal_edge_evidence.py"])
    assert mod.main() == 0
    assert "OK: no new uncited pathograph downstream edges" in capsys.readouterr().out

    baseline.write_text("# emptied\n", encoding="utf-8")
    assert mod.main() == 1


def test_stale_baseline_rows_are_reported_without_failing(
    checkout, monkeypatch, capsys
):
    """A fixed row must not silently inflate the grandfathered count.

    The baseline's value is that its size measures remaining debt. A row left
    behind after its finding was repaired makes the backlog look larger than it
    is, and before this nothing would ever have said so.
    """
    mod, _entry_path, baseline = checkout
    with baseline.open("a", encoding="utf-8") as handle:
        handle.write("kb/disorders/Nonexistent.yaml\tGhost Node\tGhost Target\n")
    monkeypatch.setattr(sys, "argv", ["check_causal_edge_evidence.py"])

    exit_code = mod.main()
    out = capsys.readouterr().out

    assert exit_code == 0, (
        "a stale row is not a failure -- the tree is better, not worse"
    )
    assert "note: 1 baseline row(s) no longer match" in out
    assert "Ghost" in out
    assert "(1 no-evidence edge(s) grandfathered)" in out


def test_single_file_invocation_reports_no_stale_rows(checkout, monkeypatch, capsys):
    """Stale detection is only meaningful over the whole tree.

    `live` covers only the files scanned, so under explicit paths every baseline
    row outside that subset looks fixed. Before this was gated, a single-file run
    reported every row as stale and then printed "0 grandfathered" — reading as
    an empty backlog, which is the opposite of what the count is for.
    """
    mod, entry, _baseline = checkout
    clean = entry.with_name("Clean.yaml")
    clean.write_text("name: Clean\n", encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["check_causal_edge_evidence.py", str(clean)])

    exit_code = mod.main()
    out = capsys.readouterr().out

    assert exit_code == 0
    assert "no longer match" not in out, "per-file mode cannot judge staleness"
    assert "(1 no-evidence edge(s) grandfathered)" in out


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
