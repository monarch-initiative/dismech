"""The CI ratchet baseline is the tested commit's parent, never main's moving tip.

The ratchet gates in ``main.yaml`` grandfather against ``origin/<base>``, which
one workflow step fills in. If that step fetches the current tip, any PR that
fixes an entry while a build is queued makes the older tree look like it added
the finding. #19194 closed that for PR and merge-queue builds; queued and re-run
push builds still hit it. These tests run the step's own script.
"""

import os
import subprocess
from pathlib import Path

import pytest
import yaml

MAIN = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "main.yaml"
STEP = "Fetch base branch for snippet ratchet"


def git(repo: Path, *args: str) -> str:
    identity = ("-c", "user.name=t", "-c", "user.email=t@example.org")
    return subprocess.run(
        ["git", *identity, *args], cwd=repo, check=True, capture_output=True, text=True
    ).stdout.strip()


def commit(repo: Path, message: str) -> str:
    git(repo, "commit", "--allow-empty", "--no-verify", "-m", message)
    return git(repo, "rev-parse", "HEAD")


@pytest.mark.parametrize("event", ["push", "pull_request", "merge_group"])
def test_baseline_is_parent_after_main_moves_on(tmp_path, event):
    upstream = tmp_path / "upstream"
    upstream.mkdir()
    git(upstream, "init", "-b", "main")
    git(upstream, "config", "uploadpack.allowAnySHA1InWant", "true")
    parent = commit(upstream, "parent")
    tested = commit(upstream, "tested")
    git(upstream, "branch", "tested", tested)
    tip = commit(upstream, "merged while the build was queued")

    # The same shape actions/checkout leaves: depth 1, on the tested commit.
    checkout = tmp_path / "checkout"
    git(
        tmp_path,
        "clone",
        "--depth=1",
        "--branch=tested",
        upstream.as_uri(),
        str(checkout),
    )
    git(checkout, "update-ref", "refs/remotes/origin/main", tested)

    steps = yaml.safe_load(MAIN.read_text(encoding="utf-8"))["jobs"]["test"]["steps"]
    script = next(step["run"] for step in steps if step.get("name") == STEP)
    subprocess.run(
        ["bash", "-e", "-c", script],
        cwd=checkout,
        env={**os.environ, "BASE_REF": "main", "EVENT_NAME": event},
        check=True,
    )

    baseline = git(checkout, "rev-parse", "refs/remotes/origin/main")
    assert baseline == parent
    assert baseline != tip
