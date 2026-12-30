"""Behaviour of scripts/run_term_validator.sh, exercised against a fake ``uv``.

The wrapper wraps ``linkml-term-validator validate-data`` and turns WARN
output or a missing success line into a non-zero exit. It must not spend an
extra interpreter start probing ``--help`` on every call (dismech#11004).
"""

from __future__ import annotations

import os
import stat
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
WRAPPER = ROOT / "scripts" / "run_term_validator.sh"
MAIN_WORKFLOW = ROOT / ".github" / "workflows" / "main.yaml"


def test_wrapper_does_not_probe_help() -> None:
    """No per-call capability probe: one validator start per validate-data call."""
    code = "\n".join(
        line
        for line in WRAPPER.read_text().splitlines()
        if not line.lstrip().startswith("#")
    )
    assert "--help" not in code
    assert code.count("uv run linkml-term-validator") == 2, (
        "expected exactly one exec passthrough and one validate-data invocation"
    )


def _fake_uv(tmp_path: Path, stdout: str, exit_code: int = 0) -> Path:
    """Write a ``uv`` shim that logs its argv and prints canned output."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    log = tmp_path / "calls.log"
    shim = bin_dir / "uv"
    shim.write_text(
        "#!/usr/bin/env bash\n"
        f'printf \'%s\\n\' "$*" >> "{log}"\n'
        f"cat <<'CANNED'\n{stdout}\nCANNED\n"
        f"exit {exit_code}\n"
    )
    shim.chmod(shim.stat().st_mode | stat.S_IXUSR)
    return log


def _run(
    tmp_path: Path, *args: str, retries: str = "0", delay: str = "0"
) -> subprocess.CompletedProcess[str]:
    env = dict(
        os.environ,
        PATH=f"{tmp_path / 'bin'}:{os.environ['PATH']}",
        DISMECH_TERM_OUTAGE_RETRIES=retries,
        DISMECH_TERM_OUTAGE_DELAY=delay,
    )
    return subprocess.run(
        [str(WRAPPER), *args], capture_output=True, text=True, env=env, check=False
    )


@pytest.mark.parametrize(
    ("stdout", "exit_code", "expected"),
    [
        ("✅ Validation passed", 0, 0),
        ("✅ All 2 files passed validation", 0, 0),
        ("⚠️  WARN: Label mismatch for 'HP:1'\n✅ Validation passed", 0, 1),
        ("❌ ERROR: Term 'HP:1' not found in ontology", 1, 1),
        ("something else entirely", 0, 1),
    ],
    ids=["single-pass", "multi-pass", "warn-is-fatal", "error-exit", "no-success-line"],
)
def test_validate_data_exit_codes(
    tmp_path: Path, stdout: str, exit_code: int, expected: int
) -> None:
    log = _fake_uv(tmp_path, stdout, exit_code)
    result = _run(tmp_path, "validate-data", "x.yaml", "-t", "Disease")
    assert result.returncode == expected, result.stdout + result.stderr
    assert stdout.splitlines()[0] in result.stdout
    calls = log.read_text().splitlines()
    assert calls == ["run linkml-term-validator validate-data x.yaml -t Disease"]


OUTAGE_OUTPUT = (
    "\n🌐 Unable to validate at this time: ontology service unavailable.\n"
    "   could not reach ontology service to resolve HP:0000001 "
    "(ReadTimeout: HTTPSConnectionPool(host='www.ebi.ac.uk', port=443): "
    "Read timed out. (read timeout=5))\n"
    "   Terms could not be checked; this is not a data error."
)


@pytest.mark.parametrize(
    ("stdout", "exit_code", "expected"),
    [
        (OUTAGE_OUTPUT, 2, 75),
        # Exit 2 without the outage message is a usage error (click's code for a
        # bad option), not an outage, and must keep its own code.
        ("Error: No such option: --bogus", 2, 2),
        # The message alone does not make a genuine failure an outage.
        (
            "❌ ERROR: Term 'HP:1' not found in ontology\nontology service unavailable",
            1,
            1,
        ),
    ],
    ids=["outage-is-75", "usage-error-stays-2", "real-error-stays-1"],
)
def test_ontology_service_outage_gets_its_own_exit_code(
    tmp_path: Path, stdout: str, exit_code: int, expected: int
) -> None:
    """An OLS timeout is reported as 'not checked', not as a bad term (#12634)."""
    _fake_uv(tmp_path, stdout, exit_code)
    result = _run(tmp_path, "validate-data", "x.yaml", "-t", "Disease")
    assert result.returncode == expected, result.stdout + result.stderr
    # The validator's own output is always passed through for the caller.
    assert stdout.splitlines()[-1] in result.stdout


def _fake_uv_sequence(tmp_path: Path, runs: list[tuple[str, int]]) -> Path:
    """A ``uv`` shim that answers each call with the next (stdout, exit code)."""
    log = _fake_uv(tmp_path, "unused")
    for number, (stdout, exit_code) in enumerate(runs, start=1):
        (tmp_path / f"run{number}.out").write_text(stdout + "\n")
        (tmp_path / f"run{number}.rc").write_text(str(exit_code))
    (tmp_path / "bin" / "uv").write_text(
        "#!/usr/bin/env bash\n"
        f'printf \'%s\\n\' "$*" >> "{log}"\n'
        f'n=$(wc -l < "{log}")\n'
        f'cat "{tmp_path}/run$((n)).out"\n'
        f'exit "$(cat "{tmp_path}/run$((n)).rc")"\n'
    )
    return log


PASS = ("✅ Validation passed", 0)
BAD_TERM = ("❌ ERROR: Term 'HP:1' not found in ontology", 1)
OUTAGE = (OUTAGE_OUTPUT, 2)


@pytest.mark.parametrize(
    ("runs", "expected", "calls"),
    [
        ([OUTAGE, PASS], 0, 2),
        ([OUTAGE, OUTAGE, PASS], 0, 3),
        # A bad term found on a retry still fails, and is not retried itself.
        ([OUTAGE, BAD_TERM], 1, 2),
        ([BAD_TERM, PASS], 1, 1),
        ([("⚠️  WARN: Label mismatch\n✅ Validation passed", 0), PASS], 1, 1),
        ([("Error: No such option: --bogus", 2), PASS], 2, 1),
        # A service that never answers is still a failure.
        ([OUTAGE, OUTAGE, OUTAGE, PASS], 75, 3),
    ],
    ids=[
        "recovers-on-first-retry",
        "recovers-on-second-retry",
        "bad-term-on-retry",
        "bad-term-not-retried",
        "warning-not-retried",
        "usage-error-not-retried",
        "gives-up",
    ],
)
def test_only_an_outage_is_retried(
    tmp_path: Path, runs: list[tuple[str, int]], expected: int, calls: int
) -> None:
    log = _fake_uv_sequence(tmp_path, runs)
    result = _run(tmp_path, "validate-data", "x.yaml", retries="2")
    assert result.returncode == expected, result.stdout + result.stderr
    assert log.read_text().splitlines() == [
        "run linkml-term-validator validate-data x.yaml"
    ] * calls


@pytest.mark.parametrize("bad", ["-1", "two", "1.5", "08"])
def test_malformed_retry_setting_is_a_usage_error(tmp_path: Path, bad: str) -> None:
    log = _fake_uv(tmp_path, "✅ Validation passed")
    result = _run(tmp_path, "validate-data", "x.yaml", retries=bad)
    assert result.returncode == 2
    assert "must be whole numbers" in result.stderr
    assert not log.exists()


def test_other_subcommands_pass_straight_through(tmp_path: Path) -> None:
    log = _fake_uv(tmp_path, "usage", 3)
    result = _run(tmp_path, "some-other-command", "--flag")
    assert result.returncode == 3
    assert log.read_text().splitlines() == [
        "run linkml-term-validator some-other-command --flag"
    ]


def test_no_arguments_prints_usage_and_exits_2(tmp_path: Path) -> None:
    log = _fake_uv(tmp_path, "should not run")
    result = _run(tmp_path)
    assert result.returncode == 2
    assert "Usage:" in result.stderr
    assert not log.exists()


def test_wrapper_edits_trigger_the_pytest_lane() -> None:
    """A PR touching only the wrapper must still run this file (#11479 review)."""
    assert "- 'scripts/run_term_validator.sh'" in MAIN_WORKFLOW.read_text()
