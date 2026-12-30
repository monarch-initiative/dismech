"""Publish real repair commits to disposable remotes, including branch races."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import repair_generated_cache_conflicts as repair

BOT_AUTHOR = {"login": "ai4c-agent[bot]", "is_bot": True}
HUMAN_AUTHOR = {"login": "contributor", "is_bot": False}
ACTIVE_AUTHORS = [
    pytest.param(BOT_AUTHOR, id="known-bot"),
    pytest.param(HUMAN_AUTHOR, id="human"),
]


def git(path, *args):
    return subprocess.run(
        ["git", "-C", str(path), *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def eligible(head, **overrides):
    return {
        "number": 12,
        "state": "OPEN",
        "baseRefName": "main",
        "headRefName": "repair-me",
        "headRefOid": head,
        "author": BOT_AUTHOR,
        "assignees": [],
        "isCrossRepository": False,
        "mergeable": "CONFLICTING",
        "statusCheckRollup": [],
    } | overrides


@pytest.fixture
def publication(tmp_path, monkeypatch):
    monkeypatch.setenv("GH_TOKEN", "test-discovery")
    monkeypatch.setenv("GH_CACHE_REPAIR_TOKEN", "test-writer")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    seed, remote = tmp_path / "seed", tmp_path / "remote.git"
    seed.mkdir()
    git(seed, "init", "-q", "-b", "main")
    git(seed, "config", "user.name", "Test")
    git(seed, "config", "user.email", "test@example.invalid")
    git(seed, "config", "commit.gpgSign", "false")
    git(seed, "config", "core.hooksPath", "/dev/null")
    for name in ("ancestor", "head", "base", "concurrent"):
        (seed / "example.txt").write_text(name)
        git(seed, "add", "example.txt")
        git(seed, "commit", "-qm", name)
    concurrent = git(seed, "rev-parse", "HEAD")
    base = git(seed, "rev-parse", "HEAD~1")
    head = git(seed, "rev-parse", "HEAD~2")
    ancestor = git(seed, "rev-parse", "HEAD~3")
    git(seed, "clone", "--bare", str(seed), str(remote))
    git(remote, "update-ref", "refs/heads/repair-me", head)
    git(remote, "config", "uploadpack.allowFilter", "true")
    git(remote, "config", "uploadpack.allowAnySHA1InWant", "true")
    # As in the job: history without file contents, which git fetches on demand.
    local = tmp_path / "local"
    git(
        seed,
        "clone",
        "-q",
        "--no-checkout",
        "--single-branch",
        "--filter=blob:none",
        remote.as_uri(),
        str(local),
    )
    assert "?" in git(local, "rev-list", "--objects", "--missing=print", "HEAD")
    tree = git(seed, "rev-parse", f"{base}^{{tree}}")
    monkeypatch.setattr(
        repair,
        "build_merge",
        lambda *_: repair.MergePlan(tree, head, base, ("cache/hp/terms.csv",)),
    )
    monkeypatch.setattr(repair, "current_pr", lambda *_: eligible(head))
    monkeypatch.setattr(repair, "main_sha", lambda _: base)

    class RemoteRepo(repair.GitRepo):
        race = None
        pushes = 0

        def git(self, *args, **kwargs):
            args = list(args)
            if "https://github.com/owner/repo.git" in args:
                args[args.index("https://github.com/owner/repo.git")] = str(remote)
            if "push" in args:
                self.pushes += 1
                assert kwargs["env"]["GH_TOKEN"] == "test-writer"
                assert "GH_CACHE_REPAIR_TOKEN" not in kwargs["env"]
                if self.race == "advance":
                    git(remote, "update-ref", "refs/heads/repair-me", concurrent)
                elif self.race == "rewind":
                    git(remote, "update-ref", "refs/heads/repair-me", ancestor)
                elif self.race == "delete":
                    git(remote, "update-ref", "-d", "refs/heads/repair-me")
            return super().git(*args, **kwargs)

    return RemoteRepo(local), remote, head, base, ancestor, concurrent


@pytest.mark.parametrize(
    "author",
    ACTIVE_AUTHORS
    + [
        pytest.param({"login": "other-tool[bot]", "is_bot": True}, id="unknown-bot"),
        pytest.param(None, id="deleted-author"),
        pytest.param({}, id="unknown-author"),
    ],
)
def test_publication_keeps_both_parents_and_does_not_change_local_branch(
    publication, monkeypatch, author
):
    repo, remote, head, base, _, _ = publication
    monkeypatch.setattr(repair, "current_pr", lambda *_: eligible(head, author=author))
    before = git(repo.path, "rev-parse", "HEAD")
    local_branch = git(repo.path, "symbolic-ref", "HEAD")
    remote_branches = git(remote, "for-each-ref", "--format=%(refname)", "refs/heads")
    remote_main = git(remote, "rev-parse", "refs/heads/main")
    outcome = repair.repair_one(repo, "owner/repo", 12, dry_run=False)
    tip = git(remote, "rev-parse", "refs/heads/repair-me")
    assert git(remote, "rev-list", "--parents", "-n", "1", tip).split() == [
        tip,
        head,
        base,
    ]
    git(remote, "merge-base", "--is-ancestor", head, tip)
    git(remote, "merge-base", "--is-ancestor", base, tip)
    assert git(repo.path, "rev-parse", "HEAD") == before
    assert git(repo.path, "symbolic-ref", "HEAD") == local_branch
    assert (
        git(remote, "for-each-ref", "--format=%(refname)", "refs/heads")
        == remote_branches
    )
    assert git(remote, "rev-parse", "refs/heads/main") == remote_main
    assert outcome.startswith("REPAIRED")


@pytest.mark.parametrize("race", ["advance", "rewind", "delete"])
@pytest.mark.parametrize("author", ACTIVE_AUTHORS)
def test_racing_remote_ref_cannot_be_overwritten(
    publication, monkeypatch, race, author
):
    repo, remote, head, _, ancestor, concurrent = publication
    monkeypatch.setattr(repair, "current_pr", lambda *_: eligible(head, author=author))
    repo.race = race
    with pytest.raises(subprocess.CalledProcessError):
        repair.repair_one(repo, "owner/repo", 12, dry_run=False)
    if race == "delete":
        result = subprocess.run(
            ["git", "-C", str(remote), "show-ref", "--verify", "refs/heads/repair-me"],
            capture_output=True,
            check=False,
        )
        assert result.returncode != 0
    else:
        assert git(remote, "rev-parse", "refs/heads/repair-me") == (
            concurrent if race == "advance" else ancestor
        )


@pytest.mark.parametrize(
    "change", ["head", "assignment", "base", "branch", "closed", "fork", "checks"]
)
@pytest.mark.parametrize("author", ACTIVE_AUTHORS)
def test_rechecks_mutation_guards_before_publishing(
    publication, monkeypatch, change, author
):
    repo, remote, head, base, _, concurrent = publication
    calls = 0

    def current(*_):
        nonlocal calls
        calls += 1
        pr = eligible(head, author=author)
        if calls > 1:
            if change == "head":
                pr["headRefOid"] = concurrent
            elif change == "assignment":
                pr["assignees"] = [{"login": "maintainer"}]
            elif change == "branch":
                pr["headRefName"] = "other-branch"
            elif change == "closed":
                pr["state"] = "CLOSED"
            elif change == "fork":
                pr["isCrossRepository"] = True
            elif change == "checks":
                pr["statusCheckRollup"] = [{"status": "IN_PROGRESS"}]
        return pr

    monkeypatch.setattr(repair, "current_pr", current)
    monkeypatch.setattr(
        repair,
        "main_sha",
        lambda _: concurrent if calls > 1 and change == "base" else base,
    )
    with pytest.raises(repair.UnsafeMerge):
        repair.repair_one(repo, "owner/repo", 12, dry_run=False)
    assert calls == 2, "repair must reach the final guard before refusing the update"
    assert repo.pushes == 0
    assert git(remote, "rev-parse", "refs/heads/repair-me") == head


def test_unanswered_mergeability_defers_without_publishing(publication, monkeypatch):
    """An UNKNOWN PR is left for a later sweep, not called merge-clean."""
    repo, remote, head, *_ = publication
    calls = 0

    def never_answers(*_):
        nonlocal calls
        calls += 1
        return eligible(head, mergeable="UNKNOWN")

    monkeypatch.setattr(repair, "current_pr", never_answers)
    monkeypatch.setattr(repair.time, "sleep", lambda _: None)
    with pytest.raises(repair.UnsafeMerge) as raised:
        repair.repair_one(repo, "owner/repo", 12, dry_run=False)
    assert str(raised.value) == repair.UNRESOLVED_MERGEABILITY
    assert calls == repair.MERGEABILITY_TRIES, "the wait must be bounded"
    assert repo.pushes == 0
    assert git(remote, "rev-parse", "refs/heads/repair-me") == head


def test_unanswered_mergeability_is_not_reported_as_not_conflicting():
    """The two states have different causes and must read differently.

    Reporting UNKNOWN as "not currently conflicting" is what let one sweep
    defer 145 candidates while appearing to have found nothing to do.
    """
    unanswered = eligible("a" * 40, mergeable="UNKNOWN")
    with pytest.raises(repair.UnsafeMerge) as unknown:
        repair.repair_guard(unanswered)
    merge_clean = eligible("a" * 40, mergeable="MERGEABLE")
    with pytest.raises(repair.UnsafeMerge) as clean:
        repair.repair_guard(merge_clean)
    assert str(unknown.value) == repair.UNRESOLVED_MERGEABILITY
    assert str(clean.value) == "PR is not currently conflicting"
    assert str(unknown.value) != str(clean.value)


def test_mergeability_answered_on_a_later_try_is_still_repaired(
    publication, monkeypatch
):
    """Polling exists to catch the answer that arrives a few seconds late."""
    repo, _remote, head, *_ = publication
    calls = 0

    def answers_late(*_):
        nonlocal calls
        calls += 1
        if calls < 3:
            return eligible(head, mergeable="UNKNOWN")
        return eligible(head)

    monkeypatch.setattr(repair, "current_pr", answers_late)
    monkeypatch.setattr(repair.time, "sleep", lambda _: None)
    assert repair.repair_one(repo, "owner/repo", 12, dry_run=True).startswith(
        "WOULD REPAIR"
    )
    assert calls == 3, "two unanswered reads, then the answer the guard accepts"


def test_mergeability_lost_before_publication_defers_with_the_same_reason(
    publication, monkeypatch
):
    """A push to main between the guard and the recheck resets mergeability."""
    repo, remote, head, *_ = publication
    calls = 0

    def forgets(*_):
        nonlocal calls
        calls += 1
        if calls > 1:
            return eligible(head, mergeable="UNKNOWN")
        return eligible(head)

    monkeypatch.setattr(repair, "current_pr", forgets)
    monkeypatch.setattr(repair.time, "sleep", lambda _: None)
    with pytest.raises(repair.UnsafeMerge) as raised:
        repair.repair_one(repo, "owner/repo", 12, dry_run=False)
    assert str(raised.value) == repair.UNRESOLVED_MERGEABILITY
    assert repo.pushes == 0
    assert git(remote, "rev-parse", "refs/heads/repair-me") == head


def test_the_whole_sweep_waits_less_than_the_job_timeout_allows(monkeypatch):
    """The per-PR bound says nothing about a sweep over hundreds of candidates.

    A merge to main mid-sweep makes every listed conflict UNKNOWN again. Waiting
    up to 30 seconds per PR rather than per sweep would then overrun the
    20-minute job timeout within 40 candidates.
    """
    slept, reads = [], []
    monkeypatch.setattr(repair.time, "sleep", slept.append)
    monkeypatch.setattr(
        repair,
        "list_open_prs",
        lambda *_, **__: [eligible("a" * 40, number=n) for n in range(200)],
    )
    monkeypatch.setattr(repair.GitRepo, "git", lambda *_, **__: None)
    monkeypatch.setattr(repair, "changes_no_cache", lambda *_: False)

    def current(_repo, n):
        reads.append(n)
        return eligible("a" * 40, number=n, mergeable="UNKNOWN")

    monkeypatch.setattr(repair, "current_pr", current)
    monkeypatch.setattr(
        repair, "main_sha", lambda _: pytest.fail("no merge is planned")
    )
    assert repair.main(["--repo", "owner/repo", "--dry-run"]) == 0
    assert sum(slept) <= repair.SWEEP_WAIT_BUDGET
    assert repair.SWEEP_WAIT_BUDGET < 91, "must stay a small part of the job"
    # Sleeping is not the only cost the allowance buys: a candidate that keeps
    # the budget alive is read MERGEABILITY_TRIES times rather than once, and
    # each read costs about a second against the same headroom.
    assert len(reads) <= 200 + 2 * repair.MERGEABILITY_TRIES


def test_a_spent_wait_allowance_still_examines_every_candidate(monkeypatch):
    """Running out of allowance must defer, never stop the sweep early."""
    seen = []
    monkeypatch.setattr(repair.time, "sleep", lambda _: None)
    monkeypatch.setattr(
        repair,
        "list_open_prs",
        lambda *_, **__: [eligible("a" * 40, number=n) for n in range(25)],
    )
    monkeypatch.setattr(repair.GitRepo, "git", lambda *_, **__: None)
    monkeypatch.setattr(repair, "changes_no_cache", lambda *_: False)

    def current(_repo, number):
        seen.append(number)
        return eligible("a" * 40, number=number, mergeable="UNKNOWN")

    monkeypatch.setattr(repair, "current_pr", current)
    assert (
        repair.main(["--repo", "owner/repo", "--dry-run", "--max-wait-seconds", "0"])
        == 0
    )
    assert sorted(set(seen)) == list(range(25))
    assert len(seen) == 25, "with no allowance each candidate is read once and deferred"


def test_waiting_is_never_spent_on_a_PR_refused_on_other_grounds(monkeypatch):
    """A PR that is assigned or on a fork head should not cost 30 seconds."""
    monkeypatch.setattr(repair.time, "sleep", lambda _: pytest.fail("waited anyway"))
    for refusal in (
        {"assignees": [{"login": "maintainer"}]},
        {"isCrossRepository": True},
    ):
        pr = eligible("a" * 40, mergeable="UNKNOWN", **refusal)
        monkeypatch.setattr(repair, "current_pr", lambda *_, pr=pr: pr)
        with pytest.raises(repair.UnsafeMerge) as raised:
            repair.settled_pr("owner/repo", 12, repair.WaitBudget(30))
        assert str(raised.value) != repair.UNRESOLVED_MERGEABILITY


def test_per_pr_wait_stays_within_its_own_try_limit():
    """Five tries over about thirty seconds, bounded independently of the sweep."""
    assert repair.MERGEABILITY_TRIES == len(repair.MERGEABILITY_BACKOFF) + 1
    assert sum(repair.MERGEABILITY_BACKOFF) <= 30


@pytest.mark.parametrize("author", ACTIVE_AUTHORS)
def test_dry_run_never_needs_writer_or_publishes(publication, monkeypatch, author):
    repo, remote, head, *_ = publication
    monkeypatch.setattr(repair, "current_pr", lambda *_: eligible(head, author=author))
    monkeypatch.delenv("GH_CACHE_REPAIR_TOKEN")
    assert repair.repair_one(repo, "owner/repo", 12, dry_run=True).startswith(
        "WOULD REPAIR"
    )
    assert repo.pushes == 0
    assert git(remote, "rev-parse", "refs/heads/repair-me") == head


def test_omitted_author_does_not_block_cache_repair():
    pr = eligible("a" * 40)
    pr.pop("author")
    repair.repair_guard(pr)


def test_cache_discovery_excludes_fork_and_unknown_heads(monkeypatch):
    same_repo = eligible("a" * 40)
    prs = [same_repo]
    for number, value in enumerate((True, None, "false", 0), start=20):
        prs.append(eligible("b" * 40, number=number, isCrossRepository=value))
    missing = eligible("c" * 40, number=24)
    del missing["isCrossRepository"]
    prs.append(missing)

    def discover(repo, base, fields, *, gh):
        assert (repo, base) == ("owner/repo", "main")
        assert "isCrossRepository" in fields.split(",")
        gh(["api", "graphql"])
        return prs

    environments = []
    monkeypatch.setenv("GH_CACHE_REPAIR_TOKEN", "writer")
    monkeypatch.setattr(
        repair, "run_gh", lambda _args, *, env: environments.append(env)
    )

    repaired = []

    def repair_one(_local, _repo, number, **_kwargs):
        repaired.append(number)
        return "WOULD REPAIR"

    monkeypatch.setattr(repair, "changes_no_cache", lambda *_: False)
    commands = []
    monkeypatch.setattr(
        repair.GitRepo, "git", lambda _self, *args, **_: commands.append(args)
    )
    monkeypatch.setattr(repair, "list_open_prs", discover)
    monkeypatch.setattr(repair, "repair_one", repair_one)
    assert repair.main(["--repo", "owner/repo", "--dry-run"]) == 0
    # Eligible conflicting heads are fetched together, and nothing else is.
    (fetch,) = commands
    assert fetch[0] == "fetch" and "--filter=blob:none" in fetch
    assert fetch[fetch.index("origin") + 1 :] == (same_repo["headRefOid"],)
    assert repaired == [same_repo["number"]]
    # The listing runs without the write token.
    assert ["GH_CACHE_REPAIR_TOKEN" in env for env in environments] == [False, False]


def test_only_prs_the_second_listing_calls_conflicting_are_examined(
    monkeypatch, capsys
):
    """Just after a merge nearly every PR is UNKNOWN; listing again answers most."""
    answers = {1: "MERGEABLE", 2: "CONFLICTING", 3: "UNKNOWN"}
    listings = iter([dict.fromkeys(answers, "UNKNOWN"), answers])
    monkeypatch.setattr(
        repair,
        "list_open_prs",
        lambda *_, **__: [
            eligible("a" * 40, number=n, mergeable=state)
            for n, state in next(listings).items()
        ],
    )
    monkeypatch.setattr(repair.GitRepo, "git", lambda *_, **__: None)
    monkeypatch.setattr(repair, "changes_no_cache", lambda *_: False)
    examined = []
    monkeypatch.setattr(
        repair,
        "repair_one",
        lambda _local, _repo, number, **_: examined.append(number) or "WOULD REPAIR",
    )
    assert repair.main(["--repo", "owner/repo", "--dry-run"]) == 0
    assert examined == [2]
    assert f"1 PRs: {repair.UNRESOLVED_MERGEABILITY}" in capsys.readouterr().out


def test_slow_bulk_fetch_does_not_stop_the_sweep(monkeypatch, capsys):
    """The bulk fetch is a shortcut; each repair fetches what it needs anyway."""

    def times_out(*args, **_):
        raise subprocess.TimeoutExpired("git", 180)

    monkeypatch.setattr(repair, "list_open_prs", lambda *_, **__: [eligible("a" * 40)])
    monkeypatch.setattr(repair.GitRepo, "git", times_out)
    monkeypatch.setattr(repair, "changes_no_cache", lambda *_: False)
    monkeypatch.setattr(repair, "repair_one", lambda *_, **__: "WOULD REPAIR")
    assert repair.main(["--repo", "owner/repo", "--dry-run"]) == 0
    assert "WOULD REPAIR" in capsys.readouterr().out


def test_sweep_without_conflicts_fetches_nothing(monkeypatch):
    """`git fetch origin` with no commit named would download every branch."""
    monkeypatch.setattr(repair, "list_open_prs", lambda *_, **__: [])
    monkeypatch.setattr(
        repair.GitRepo, "git", lambda *_, **__: pytest.fail("unneeded fetch")
    )
    assert repair.main(["--repo", "owner/repo", "--dry-run"]) == 0


def test_discovery_env_strips_writer_and_git_overrides(monkeypatch):
    monkeypatch.setenv("GH_TOKEN", "reader")
    monkeypatch.setenv("GH_CACHE_REPAIR_TOKEN", "writer")
    monkeypatch.setenv("GIT_INDEX_FILE", "/untrusted/index")
    monkeypatch.setenv("GIT_CONFIG_COUNT", "1")
    env = repair.process_env()
    assert env["GH_TOKEN"] == "reader"
    assert "GH_CACHE_REPAIR_TOKEN" not in env
    assert "GIT_INDEX_FILE" not in env and "GIT_CONFIG_COUNT" not in env


def test_zero_limit_needs_no_token_or_network(monkeypatch):
    monkeypatch.delenv("GH_CACHE_REPAIR_TOKEN", raising=False)
    monkeypatch.setattr(repair, "run_gh", lambda *_, **__: pytest.fail("network call"))
    assert repair.main(["--repo", "owner/repo", "--max-repairs", "0"]) == 0


@pytest.mark.parametrize(
    "checks",
    [None, {}, [{}], [None], [{"status": "COMPLETED"}], [{"state": "UNKNOWN"}]],
)
def test_incomplete_check_metadata_cannot_authorize_a_push(checks):
    pr = eligible("a" * 40)
    pr["statusCheckRollup"] = checks
    with pytest.raises(repair.UnsafeMerge):
        repair.repair_guard(pr)


def test_controller_errors_are_not_reported_as_a_successful_sweep(monkeypatch):
    def fail(*args, **kwargs):
        raise subprocess.CalledProcessError(128, ["git"])

    monkeypatch.setattr(repair, "repair_one", fail)
    assert (
        repair.main(["--repo", "owner/repo", "--specific-pr", "12", "--dry-run"]) == 1
    )


def test_cache_job_runs_trusted_code_before_agent_and_without_project_install():
    root = Path(__file__).resolve().parents[1]
    workflow = yaml.safe_load((root / ".github/workflows/pr-shepherd.yml").read_text())
    job = workflow["jobs"]["repair-caches"]
    steps = {step["name"]: step for step in job["steps"]}
    assert set(job["permissions"].values()) == {"read"}
    checkout = steps["Checkout trusted default branch"]["with"]
    assert checkout["ref"] == "${{ github.event.repository.default_branch }}"
    assert checkout["persist-credentials"] is False
    # Full history of every branch took 11-20 of the job's 20 minutes.
    assert "fetch-depth" not in checkout
    assert (
        "--filter=blob:none" in steps["Fetch main history without file contents"]["run"]
    )
    token = steps["Generate scoped cache repair token"]["with"]
    assert {k: v for k, v in token.items() if k.startswith("permission-")} == {
        "permission-contents": "write"
    }
    run = steps["Repair additive cache conflicts (deterministic)"]
    assert "python scripts/repair_generated_cache_conflicts.py" in run["run"]
    assert "uv " not in str(job) and "claude-code-action" not in str(job)
    assert workflow["jobs"]["shepherd"]["needs"] == "repair-caches"
    assert "!cancelled()" in workflow["jobs"]["shepherd"]["if"]
    ci = (root / ".github/workflows/main.yaml").read_text()
    assert "'scripts/generated_cache_merge.py'" in ci
    assert "'scripts/repair_generated_cache_conflicts.py'" in ci
