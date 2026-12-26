"""The pathograph's bare-name targets need their own guard.

`dismech.graph` builds edges by matching a `target` string verbatim against
another item's `name`. Nothing resolves it, so a broken target is silent in a
way a broken `attaches_to` is not: the entry passes LinkML validation, term
validation and snippet verification, and the page renders. The edge is still
appended, so the edge count never moves; the unresolved target lands in
`orphan_targets` and the renderer draws it as a phantom duplicate node, orphaning
the real node out of the graph. Issue #10112 found 175 such targets across 32
entries — written with the `<kind>#<name>` entity-reference grammar, which this
slot does not accept — including one entry left with 0 of 7 phenotypes connected.

These tests pin the classification, because the three classes have different
causes and must not collapse into each other.
"""

import subprocess
import sys
from pathlib import Path

import pytest

# Inline the path rather than assigning ROOT first: ruff's E402 allows an
# import preceded by a `sys.path` preamble, but an intervening assignment
# breaks that allowance, and the two ruff versions this repo sees disagree
# about whether an E402 suppression is then required or itself unused (#9964).
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from check_causal_targets import BARE_TARGET_SLOTS, find_in

ROOT = Path(__file__).parent.parent
SCRIPT = ROOT / "scripts" / "check_causal_targets.py"
BASELINE = ROOT / "tests" / "causal_target_baseline.txt"


def _entry(**sections):
    return sections


def test_prefixed_target_that_would_resolve_is_a_hard_finding():
    """The #10112 defect: entity-ref grammar in a bare-name slot."""
    data = _entry(
        pathophysiology=[
            {"name": "Node A", "downstream": [{"target": "phenotypes#Bleeding"}]}
        ],
        phenotypes=[{"name": "Bleeding"}],
    )
    findings = find_in(data, "x.yaml")
    assert [(f.kind, f.target) for f in findings] == [
        ("prefixed", "phenotypes#Bleeding")
    ]


def test_bare_target_naming_a_real_node_is_clean():
    data = _entry(
        pathophysiology=[{"name": "Node A", "downstream": [{"target": "Bleeding"}]}],
        phenotypes=[{"name": "Bleeding"}],
    )
    assert find_in(data, "x.yaml") == []


def test_renamed_node_leaves_a_dangling_target():
    """The #9697 defect: a rename silently severs the graph."""
    data = _entry(
        pathophysiology=[{"name": "Node A", "downstream": [{"target": "Bleeding"}]}],
        phenotypes=[{"name": "Bleeding diathesis"}],
    )
    findings = find_in(data, "x.yaml")
    assert [(f.kind, f.target) for f in findings] == [("dangling", "Bleeding")]


def test_prefixed_target_that_would_not_resolve_is_dangling_not_prefixed():
    """A prefix is only 'mechanically fixable' if the bare form names something.

    `imaging_findings#...` in Charcot-Marie-Tooth_Disease_Type_4K points at a
    real curated item, but `imaging_findings` is not a graph node section, so
    stripping the prefix would convert a visible error into a silent one. It is
    a curator's call, so it is classified as dangling (and baselined) rather
    than reported as a mechanical fix.
    """
    data = _entry(
        pathophysiology=[
            {"name": "Node A", "downstream": [{"target": "imaging_findings#Lesion"}]}
        ],
    )
    findings = find_in(data, "x.yaml")
    assert [f.kind for f in findings] == ["dangling"]


def test_self_referential_target_is_its_own_class():
    """#9896 — reported, never gated; see the script docstring for why."""
    data = _entry(
        pathophysiology=[{"name": "Node A", "downstream": [{"target": "Node A"}]}]
    )
    assert [f.kind for f in find_in(data, "x.yaml")] == ["self"]


def test_experiment_readout_targets_are_not_checked_here():
    """`proposed_experiments` readouts/perturbations use the ref grammar legitimately.

    Including them would flag ~650 correct references; `check_entity_refs.py`
    owns that slot.
    """
    slots = {slot for _, slot in BARE_TARGET_SLOTS}
    assert "readouts" not in slots
    assert "perturbations" not in slots


@pytest.fixture
def checkout(tmp_path, monkeypatch):
    """A one-entry checkout with one grandfathered finding in its baseline."""
    import check_causal_targets as mod

    entry = tmp_path / "kb" / "disorders" / "Legacy.yaml"
    entry.parent.mkdir(parents=True)
    entry.write_text(
        "name: Legacy\n"
        "pathophysiology:\n"
        "- name: Node A\n"
        "  downstream:\n"
        "  - target: Renamed Away\n"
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
    monkeypatch.setattr(sys, "argv", ["check_causal_targets.py"])
    assert mod.main() == 0
    assert "OK: no new broken pathograph targets" in capsys.readouterr().out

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
        handle.write("kb/disorders/Nonexistent.yaml\tpathophysiology.downstream\tGhost\tTarget\n")
    monkeypatch.setattr(sys, "argv", ["check_causal_targets.py"])

    exit_code = mod.main()
    out = capsys.readouterr().out

    assert exit_code == 0, (
        "a stale row is not a failure -- the tree is better, not worse"
    )
    assert "note: 1 baseline row(s) no longer match" in out
    assert "Ghost" in out
    assert "(1 dangling target(s) grandfathered)" in out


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
    monkeypatch.setattr(sys, "argv", ["check_causal_targets.py", str(clean)])

    exit_code = mod.main()
    out = capsys.readouterr().out

    assert exit_code == 0
    assert "no longer match" not in out, "per-file mode cannot judge staleness"
    assert "(1 dangling target(s) grandfathered)" in out


def test_update_baseline_refuses_to_be_scoped_to_paths():
    """The baseline is only meaningful over the whole tree.

    `write_baseline` records what was scanned, so combining `--update-baseline`
    with paths truncated the committed file to that subset — 126 rows to 0 for a
    single file. The damage is loud rather than silent (an emptied baseline makes
    the gate stricter), but it is the same subset-vs-tree conflation the stale
    detector had, so it is refused outright.
    """
    before = BASELINE.read_bytes()

    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--update-baseline", "kb/disorders/Asthma.yaml"],
        capture_output=True,
        text=True,
        cwd=ROOT,
        check=False,
    )

    assert result.returncode != 0
    assert "cannot be scoped" in result.stderr
    assert BASELINE.read_bytes() == before, "the committed baseline must be untouched"


@pytest.mark.ci_step_twin("scripts/check_causal_targets.py")
def test_committed_kb_has_no_new_broken_targets():
    """The gate itself, over the real KB."""
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        capture_output=True,
        text=True,
        cwd=ROOT,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


# --- path arguments (#11939) -------------------------------------------------
#
# A mistyped path used to be swallowed as an OSError in the read loop, so the
# script printed "OK: no new broken pathograph targets" over zero files and
# exited 0. The convention now matches `check_disconnected_phenotypes.py`: a
# path that cannot be read, or a directory holding no *.yaml, exits 2 -- kept
# distinct from the gate's own exit 1 -- and a directory argument is expanded.


def _run_main(monkeypatch, *argv):
    import check_causal_targets as mod

    monkeypatch.setattr(sys, "argv", ["check_causal_targets.py", *argv])
    return mod.main()


def test_nonexistent_path_is_a_usage_error_not_a_pass(tmp_path, monkeypatch, capsys):
    missing = tmp_path / "DefinitelyNotAFile.yaml"
    exit_code = _run_main(monkeypatch, str(missing))
    captured = capsys.readouterr()

    assert exit_code == 2
    assert "DefinitelyNotAFile.yaml" in captured.err
    assert "No such file or directory" in captured.err
    assert "OK:" not in captured.out, "nothing was checked, so nothing is OK"


def test_nonexistent_path_fails_even_beside_a_readable_one(
    tmp_path, monkeypatch, capsys
):
    """One good argument must not mask one bad one."""
    readable = tmp_path / "Readable.yaml"
    readable.write_text("name: Readable\n", encoding="utf-8")
    exit_code = _run_main(
        monkeypatch, str(readable), str(tmp_path / "NotAnEntry.yaml")
    )
    captured = capsys.readouterr()

    assert exit_code == 2
    assert "NotAnEntry.yaml" in captured.err


def test_report_mode_also_refuses_a_nonexistent_path(tmp_path, monkeypatch, capsys):
    """`--report` exits 0 by design, so it must not become the silent route."""
    exit_code = _run_main(monkeypatch, "--report", str(tmp_path / "Nope.yaml"))
    assert exit_code == 2
    assert "Nope.yaml" in capsys.readouterr().err


def test_directory_argument_is_expanded_into_its_entries(tmp_path, monkeypatch, capsys):
    nested = tmp_path / "sub"
    nested.mkdir()
    (nested / "Probe.yaml").write_text(
        "name: Probe\n"
        "pathophysiology:\n"
        "- name: Node A\n"
        "  downstream:\n"
        "  - target: phenotypes#Bleeding\n"
        "phenotypes:\n"
        "- name: Bleeding\n"
    )
    exit_code = _run_main(monkeypatch, str(tmp_path))

    assert exit_code == 1, "the prefixed target inside the directory must be found"
    assert "phenotypes#Bleeding" in capsys.readouterr().out


def test_directory_with_no_yaml_is_a_usage_error(tmp_path, monkeypatch, capsys):
    (tmp_path / "README.md").write_text("not an entry\n")
    exit_code = _run_main(monkeypatch, str(tmp_path))

    assert exit_code == 2
    assert "directory contains no *.yaml files" in capsys.readouterr().err


def test_malformed_yaml_is_still_left_to_the_parse_gates(tmp_path, monkeypatch, capsys):
    """Only OSError changed. A parse failure is `check-duplicate-keys`' to report."""
    broken = tmp_path / "Broken.yaml"
    broken.write_text("name: [unterminated\n")
    exit_code = _run_main(monkeypatch, str(broken))

    assert exit_code == 0
    assert "ERROR" not in capsys.readouterr().err
