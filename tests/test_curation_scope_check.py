"""Run the "Check curation PR scope" CI step against a stubbed ``gh`` (#21606).

The step's own shell text is extracted from ``main.yaml`` and executed, so these
tests cover what CI runs rather than a copy of it.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github" / "workflows" / "main.yaml"
STEP_NAME = "Check curation PR scope"

KB = ("kb/disorders/Asthma.yaml", "modified", 5, 5)
PROSE = "tests/retired_support_prose_baseline.txt"
GENE_ACTIVITY = "tests/gene_activity_grounding_baseline.txt"

# Answers `gh api ... --jq EXPR` from files.json and `gh pr view` from labels.txt.
GH_STUB = """#!/usr/bin/env bash
set -euo pipefail
here=$(dirname "$0")
if [ "$1" = api ]; then
  while [ "$1" != --jq ]; do shift; done
  jq -r "$2" "$here/files.json"
else
  cat "$here/labels.txt"
fi
"""

pytestmark = pytest.mark.skipif(
    shutil.which("jq") is None or shutil.which("bash") is None,
    reason="needs bash and jq to execute the workflow step",
)


def _step_script() -> str:
    workflow = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
    scripts = [
        step["run"]
        for job in workflow["jobs"].values()
        for step in job.get("steps", [])
        if step.get("name") == STEP_NAME
    ]
    assert len(scripts) == 1
    return re.sub(r"\$\{\{.*?\}\}", "1", scripts[0])


def _run(tmp_path: Path, *files, labels: str = "") -> subprocess.CompletedProcess:
    rows = [
        dict(zip(("filename", "status", "additions", "deletions"), file, strict=True))
        for file in files
    ]
    (tmp_path / "files.json").write_text(json.dumps(rows), encoding="utf-8")
    (tmp_path / "labels.txt").write_text(labels, encoding="utf-8")
    stub = tmp_path / "gh"
    stub.write_text(GH_STUB, encoding="utf-8")
    stub.chmod(0o755)
    return subprocess.run(
        ["bash", "-e", "-c", _step_script()],
        env={**os.environ, "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}"},
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.parametrize(
    "files",
    [
        pytest.param([KB], id="kb-only"),
        pytest.param([KB, (PROSE, "modified", 0, 8)], id="one-shrunk-baseline"),
        pytest.param(
            [
                KB,
                ("tests/coarse_phenotype_baseline.txt", "modified", 0, 1),
                (GENE_ACTIVITY, "modified", 0, 1),
                (PROSE, "modified", 0, 4),
            ],
            id="several-shrunk-baselines",
        ),
        pytest.param([KB, (GENE_ACTIVITY, "modified", 1, 0)], id="gene-activity-grown"),
        pytest.param([("src/dismech/render.py", "modified", 3, 1)], id="no-kb-change"),
    ],
)
def test_in_scope(tmp_path, files):
    result = _run(tmp_path, *files)
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize(
    "outside",
    [
        pytest.param((PROSE, "modified", 1, 0), id="baseline-grown"),
        pytest.param((PROSE, "modified", 1, 9), id="baseline-shrunk-with-one-addition"),
        pytest.param((PROSE, "modified", 0, 0), id="baseline-without-line-changes"),
        pytest.param((PROSE, "removed", 0, 90), id="baseline-removed"),
        pytest.param((PROSE, "renamed", 0, 1), id="baseline-renamed"),
        pytest.param(("tests/data/x_baseline.txt", "modified", 0, 1), id="nested-path"),
        pytest.param(("tests/test_data.py", "modified", 0, 4), id="shrunk-test-file"),
    ],
)
def test_out_of_scope(tmp_path, outside):
    shrunk = ("tests/causal_target_baseline.txt", "modified", 0, 2)
    result = _run(tmp_path, KB, shrunk, outside)
    assert result.returncode == 1, result.stdout + result.stderr
    listed = result.stdout.splitlines()
    assert outside[0] in listed
    assert shrunk[0] not in listed


def test_scope_override_label_allows_growth(tmp_path):
    result = _run(
        tmp_path, KB, (PROSE, "modified", 1, 0), labels="bug\nscope-override\n"
    )
    assert result.returncode == 0, result.stdout + result.stderr
