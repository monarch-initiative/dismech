"""Wiring guards for the PR-shepherd workflow policy boundary."""

import os
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SHEPHERD = ROOT / ".github" / "workflows" / "pr-shepherd.yml"
CRON_PROFILES = ROOT / ".github" / "cron-profiles.yaml"
CONTROLLER_ONLY_CRON = "37 1-3,5-7,9-11,13-15,17-19,21-23 * * *"


def workflow(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def step(job: dict, name: str) -> dict:
    return next(item for item in job["steps"] if item.get("name") == name)


def action_uses(job: dict) -> set[str]:
    return {str(item["uses"]) for item in job["steps"] if "uses" in item}


def test_merge_controller_has_a_fresh_trusted_runner_and_scoped_writer():
    data = workflow(SHEPHERD)
    jobs = data["jobs"]
    assert {"shepherd", "merge-ready"} <= jobs.keys()
    agent_job = jobs["shepherd"]
    merge_job = jobs["merge-ready"]

    assert any(
        value.startswith("anthropics/claude-code-action@")
        for value in action_uses(agent_job)
    )
    assert not any(
        value.startswith("anthropics/claude-code-action@")
        for value in action_uses(merge_job)
    )

    checkout = step(merge_job, "Checkout trusted default branch")
    assert checkout["with"]["ref"] == "${{ github.event.repository.default_branch }}"
    assert checkout["with"]["token"] == "${{ github.token }}"
    assert checkout["with"]["persist-credentials"] is False

    token = step(merge_job, "Generate scoped merge token")
    assert token["with"]["permission-contents"] == "write"
    assert token["with"]["permission-pull-requests"] == "write"
    controller = step(merge_job, "Process ready PRs (deterministic)")
    assert controller["env"]["GH_TOKEN"] == "${{ github.token }}"
    assert controller["env"]["GH_MERGE_TOKEN"] == (
        "${{ steps.ai4c-token-merge.outputs.token }}"
    )
    assert "scripts/auto_merge_ready_prs.py" in controller["run"]
    assert "--base-health-check" not in controller["run"]
    assert "--base-health-app-id" not in controller["run"]
    assert 'args+=(--specific-pr "$SPECIFIC_PR")' in controller["run"]
    assert merge_job["env"]["SPECIFIC_PR"] == "${{ inputs.pr_number || '' }}"
    assert merge_job["env"]["MAX_ENQUEUE_PER_RUN"] == (
        "${{ inputs.max_enqueue_per_run || '50' }}"
    )
    assert '--max-enqueue-per-run "$MAX_ENQUEUE_PER_RUN"' in controller["run"]
    assert "python scripts/auto_merge_ready_prs.py" in controller["run"]
    assert "uv run" not in controller["run"]
    setup_python = step(merge_job, "Set up Python")
    assert setup_python["with"]["python-version"] == "3.12"
    assert merge_job["steps"].index(setup_python) < merge_job["steps"].index(token)
    assert agent_job["concurrency"]["group"] != merge_job["concurrency"]["group"]


def test_agent_token_is_scoped_and_cannot_outlive_the_job():
    job = workflow(SHEPHERD)["jobs"]["shepherd"]
    assert job["timeout-minutes"] == 55
    assert set(job["permissions"].values()) == {"read"}
    checkout = step(job, "Checkout trusted default branch")
    assert checkout["with"]["ref"] == ("${{ github.event.repository.default_branch }}")
    assert checkout["with"]["persist-credentials"] is False
    # Full history of every branch took 16-19 of the job's 55 minutes.
    assert "fetch-depth" not in checkout["with"]
    restore = step(job, "Restore trusted default branch checkout")
    assert restore["with"]["ref"] == ("${{ github.event.repository.default_branch }}")
    assert restore["with"]["persist-credentials"] is False
    token = step(job, "Generate ai4c-agent token")
    assert {
        key: token["with"][key]
        for key in token["with"]
        if str(key).startswith("permission-")
    } == {
        "permission-actions": "write",
        "permission-checks": "read",
        "permission-contents": "write",
        "permission-issues": "write",
        "permission-pull-requests": "write",
    }


def test_active_cron_profile_matches_workflow_and_preserves_the_lane_split():
    data = workflow(SHEPHERD)
    profiles = workflow(CRON_PROFILES)
    active = profiles["active"]
    configured = {
        item["cron"]
        for item in profiles["profiles"][active]["workflows"]["pr-shepherd"]
    }
    schedules = {item["cron"] for item in data[True].get("schedule", [])}
    assert schedules == configured

    if active == "slow":
        assert "37 */4 * * *" in schedules
        assert CONTROLLER_ONLY_CRON in schedules
        agent_condition = data["jobs"]["shepherd"]["if"]
        assert CONTROLLER_ONLY_CRON in agent_condition
        assert "!=" in agent_condition
    elif active == "off":
        assert "schedule" not in data[True]

    for name, profile in profiles["profiles"].items():
        crons = {item["cron"] for item in profile["workflows"]["pr-shepherd"]}
        if name == "off":
            assert crons == set()
        elif name == "slow":
            assert crons == {"37 */4 * * *", CONTROLLER_ONLY_CRON}
        else:
            assert crons == {"37 * * * *"}


def test_agent_lane_uses_a_bounded_deterministic_shortlist():
    job = workflow(SHEPHERD)["jobs"]["shepherd"]
    selection = step(job, "Select agent-tendable PRs (deterministic)")
    assert "scripts/pr_shepherd_policy.py" in selection["run"]
    assert '--limit "$((MAX_PRS * 3))"' in selection["run"]
    agent = step(job, "Run PR Shepherd")
    prompt = agent["with"]["prompt"]
    assert "CANDIDATE_PRS: ${{ steps.pr-candidates.outputs.pr_numbers }}" in prompt
    assert "merge_base_commit.sha == $MAIN_SHA" in prompt
    assert "baseRefOid" in prompt and "NOT an ancestry signal" in prompt
    assert "APPROVED + RED/BLOCKED" in prompt
    assert "Never refresh a branch solely because it is behind main" in prompt
    assert "1. Stale CHANGES_REQUESTED PRs, oldest updated first" in prompt
    assert "Never merge a PR, enable auto-merge" in prompt
    assert "Squash merge it directly" not in prompt


def test_agent_recovers_abandoned_code_prs_and_preserves_cache_and_history_guards():
    job = workflow(SHEPHERD)["jobs"]["shepherd"]
    prompt = step(job, "Run PR Shepherd")["with"]["prompt"]
    assert "including Python under src/, scripts/, and tests/" in prompt
    assert "Only edit curation-scope files" not in prompt
    assert (
        "continue through the" in prompt
        and "shortlist until the budget is used" in prompt
    )
    assert "Never use a blanket ours/theirs resolution" in prompt
    assert (
        "Never read, recreate, or restore the retired dataset-accession JSON cache"
        in prompt
    )
    assert "Never force-push, rebase, reset, or rewrite PR history" in prompt
    assert "Never modify a PR that is assigned" in prompt
    assert "verify the remote head and assignment again" in prompt
    assert "reproduce\n  the failure" in prompt


def test_agent_repairs_unassigned_prs_regardless_of_author():
    job = workflow(SHEPHERD)["jobs"]["shepherd"]
    prompt = step(job, "Run PR Shepherd")["with"]["prompt"]
    assert "stuck unassigned pull requests by any author" in prompt
    assert "Author identity does not affect eligibility" in prompt
    assert "Author identity never excludes a PR from repair" in prompt
    assert "Never modify human-authored PRs" not in prompt
    assert "bot-author policy" not in prompt
    assert "verified Bot identity" not in prompt
    assert "duplicate an ongoing repair" in prompt
    assert "fixed PR-age cutoff" in prompt
    assert "Never modify a PR that is assigned" in prompt
    assert "Separately managed automation PRs whose heads start with `auto/`" in prompt


def test_agent_confirms_head_repository_before_executing_code_and_pushing():
    job = workflow(SHEPHERD)["jobs"]["shepherd"]
    prompt = step(job, "Run PR Shepherd")["with"]["prompt"]
    assert "Fork heads and missing or" in prompt
    assert "unknown head-repository metadata are ineligible" in prompt
    checkout_guard = prompt.split("Before checking out a PR branch", 1)[1]
    assert "or executing its code" in checkout_guard
    assert "require `isCrossRepository == false`" in checkout_guard
    assert "true, missing, or unknown, skip" in checkout_guard
    push_guard = prompt.split("Before any push", 1)[1]
    assert "Reconfirm `isCrossRepository == false`" in push_guard
    assert "deterministic active-work hold" in prompt
    assert "For unassigned PRs, assess ongoing work from recent activity" in prompt


def test_scanner_no_longer_uses_draft_as_a_lifecycle_signal():
    text = (ROOT / ".github/workflows/curation-scanner.yml").read_text(encoding="utf-8")
    assert "Prefer draft PRs" not in text
    assert "Draft status is not a lifecycle signal" in text


def test_workflow_policy_changes_run_the_python_test_job():
    text = (ROOT / ".github/workflows/main.yaml").read_text(encoding="utf-8")
    for path in (
        ".github/cron-profiles.yaml",
        ".github/workflows/curation-scanner.yml",
        ".github/workflows/main.yaml",
        ".github/workflows/pr-shepherd.yml",
        "scripts/auto_merge_ready_prs.py",
        "scripts/open_prs.py",
        "scripts/pr_shepherd_policy.py",
        "scripts/expire_pr_assignments.py",
    ):
        assert f"- '{path}'" in text


def test_assignment_inactivity_is_an_independent_trusted_job_with_scoped_writes():
    data = workflow(SHEPHERD)
    job = data["jobs"]["assignment-inactivity"]
    assert "needs" not in job
    assert "if" not in job  # Also runs during controller-only hours.
    assert job["concurrency"] == {
        "group": "pr-shepherd-assignment-inactivity",
        "cancel-in-progress": False,
    }
    assert set(job["permissions"].values()) == {"read"}
    checkout = step(job, "Checkout trusted default branch")
    assert checkout["with"]["ref"] == "${{ github.event.repository.default_branch }}"
    assert checkout["with"]["persist-credentials"] is False
    token = step(job, "Generate scoped assignment token")
    assert {k: v for k, v in token["with"].items() if k.startswith("permission-")} == {
        "permission-pull-requests": "write",
    }
    assert "DRY_RUN != 'true'" in token["if"]
    assert "ASSIGNMENT_LIMIT != '0'" in token["if"]
    action = step(job, "Remind or release inactive assignments")
    assert action["env"]["GH_TOKEN"] == "${{ github.token }}"
    assert (
        action["env"]["GH_ASSIGNMENT_TOKEN"]
        == "${{ steps.assignment-token.outputs.token }}"
    )
    assert "args+=(--dry-run)" in action["run"]
    assert 'args+=(--specific-pr "$SPECIFIC_PR")' in action["run"]
    assert '--max-actions "$ASSIGNMENT_LIMIT"' in action["run"]
    assert "python scripts/expire_pr_assignments.py" in action["run"]
    assert "uv " not in action["run"]
    assert not any("claude-code-action" in uses for uses in action_uses(job))


def test_agent_clone_can_merge_candidates_without_fetching_everything(
    tmp_path, monkeypatch
):
    """Run the job's own fetch step on a shallow clone, then tend a PR with it."""
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    for role in ("AUTHOR", "COMMITTER"):
        monkeypatch.setenv(f"GIT_{role}_NAME", "Test")
        monkeypatch.setenv(f"GIT_{role}_EMAIL", "test@example.invalid")
    remote, clone = tmp_path / "remote", tmp_path / "clone"
    remote.mkdir()

    def git(path, *args):
        return subprocess.run(
            ["git", "-C", str(path), *args], check=True, capture_output=True, text=True
        ).stdout.strip()

    def commit(name, content):
        (remote / name).write_text(content)
        git(remote, "add", name)
        git(remote, "commit", "-qm", f"{name}: {content}")
        return git(remote, "rev-parse", f"HEAD:{name}")

    git(remote, "init", "-q", "-b", "main")
    git(remote, "config", "uploadpack.allowFilter", "true")
    git(remote, "config", "uploadpack.allowAnySHA1InWant", "true")
    old_file = commit("main.txt", "old")
    for branch in ("candidate", "merged", "unrelated"):
        git(remote, "checkout", "-q", "-b", branch, "main")
        commit(f"{branch}.txt", branch)
    git(remote, "checkout", "-q", "main")
    commit("main.txt", "new")
    # The merged PR's branch is gone, as GitHub leaves it.
    git(remote, "branch", "-D", "merged")
    git(tmp_path, "clone", "-q", "--depth=1", remote.as_uri(), str(clone))
    git(clone, "config", "remote.origin.fetch", "+refs/heads/*:refs/remotes/origin/*")

    # `gh pr view`: PR 1 is open, PR 2 was merged since the shortlist was built.
    stub = tmp_path / "bin" / "gh"
    stub.parent.mkdir()
    stub.write_text('#!/bin/sh\nif [ "$3" = 1 ]; then echo candidate; fi\n')
    stub.chmod(0o755)
    job = workflow(SHEPHERD)["jobs"]["shepherd"]
    fetch = step(job, "Fetch main and candidate history without old file contents")
    subprocess.run(
        ["bash", "-c", fetch["run"]],
        cwd=clone,
        check=True,
        env={
            **os.environ,
            "PATH": f"{stub.parent}{os.pathsep}{os.environ['PATH']}",
            "GITHUB_REPOSITORY": "o/r",
            "PR_NUMBERS": "1,2",
        },
    )

    def remote_branches():
        refs = git(
            clone, "for-each-ref", "--format=%(refname:lstrip=3)", "refs/remotes"
        )
        return set(refs.split()) - {"HEAD"}

    assert remote_branches() == {"main", "candidate"}
    missing = git(clone, "rev-list", "--objects", "--all", "--missing=print")
    assert f"?{old_file}" in missing.splitlines()
    # What `gh pr checkout` does, then the merge and push of a repair.
    git(clone, "checkout", "-q", "-b", "candidate", "--track", "origin/candidate")
    git(clone, "merge", "-q", "--no-edit", "origin/main")
    git(clone, "push", "-q", "origin", "candidate")
    assert git(remote, "show", "candidate:main.txt") == "new"
    assert git(remote, "show", "candidate:candidate.txt") == "candidate"
    # The routine refresh does not bring in the other branches either.
    git(clone, "fetch", "-q", "origin")
    assert remote_branches() == {"main", "candidate"}
