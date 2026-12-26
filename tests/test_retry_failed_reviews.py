"""Exercise retry writes, backoff, supersession and workflow isolation."""

import importlib.util
import subprocess
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "retry_reviews", ROOT / "scripts/retry_failed_reviews.py"
)
retry = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(retry)
NOW = datetime(2026, 9, 6, 12, tzinfo=UTC)


def run(**overrides):
    row = {
        "id": 20,
        "event": "pull_request",
        "status": "completed",
        "conclusion": "failure",
        "head_sha": "abc",
        "run_attempt": 1,
        "pull_requests": [{"number": 7}],
        "created_at": (NOW - timedelta(hours=5)).isoformat(),
        "updated_at": (NOW - timedelta(hours=2)).isoformat(),
    }
    return row | overrides


def pr(**overrides):
    # These are deliberately the opposite of merge eligibility.
    return {
        "state": "open",
        "draft": True,
        "user": {"login": "human"},
        "assignees": [{"login": "human"}],
        "head": {"sha": "abc", "ref": "feature"},
    } | overrides


def reason(row=None, pull=None, peers=(), reviews=()):
    return retry.skip_reason(row or run(), pull or pr(), peers, reviews, NOW, 1)


def test_human_owned_assigned_draft_can_be_retried():
    assert reason() is None


@pytest.mark.parametrize(
    "attempt,hours,eligible",
    [
        (1, 0.5, False),
        (1, 1, True),
        (2, 5, False),
        (2, 6, True),
        (3, 23, False),
        (3, 24, True),
        (8, 24, True),
    ],
)
def test_backoff_uses_latest_attempt_completion(attempt, hours, eligible):
    row = run(
        run_attempt=attempt, updated_at=(NOW - timedelta(hours=hours)).isoformat()
    )
    assert (reason(row) is None) == eligible


@pytest.mark.parametrize(
    "changes",
    [
        {"status": "queued", "conclusion": None},
        {"status": "in_progress", "conclusion": None},
        {"conclusion": "success"},
        {"conclusion": "cancelled"},
        {"conclusion": "skipped"},
        {"run_attempt": 50},
        {"created_at": (NOW - timedelta(days=30)).isoformat()},
        {"head_sha": "old"},
    ],
)
def test_ineligible_attempts_are_not_retried(changes):
    assert reason(run(**changes))


def test_closed_pr_and_superseding_reviews():
    assert reason(pull=pr(state="closed"))
    assert reason(peers=[run(id=21, status="in_progress", conclusion=None)])
    assert reason(peers=[run(id=21, created_at=(NOW - timedelta(hours=1)).isoformat())])
    assert reason(peers=[run(id=21, conclusion="success", updated_at=NOW.isoformat())])
    assert reason(peers=[run(id=21, conclusion="skipped")]) is None


@pytest.mark.parametrize("state", ["APPROVED", "CHANGES_REQUESTED"])
def test_current_bot_verdict_stops_manual_retry_but_old_verdict_does_not(state):
    review = {
        "id": 1,
        "user": {"login": "ai4c-reviewer[bot]"},
        "state": state,
        "commit_id": "abc",
    }
    manual = run(event="workflow_dispatch", head_sha="main-sha")
    assert reason(manual, reviews=[review])
    assert reason(manual, reviews=[review | {"commit_id": "old"}]) is None
    assert reason(manual, reviews=[review | {"state": "DISMISSED"}]) is None


@pytest.mark.parametrize("state", ["APPROVED", "CHANGES_REQUESTED"])
def test_verdict_does_not_strand_a_red_head_check(state):
    # The PR's own pull_request review failed after (or apart from) a verdict
    # posted by another run. The verdict leaves the head check red, so the
    # retry must still go ahead or the merge controller waits forever.
    review = {
        "id": 1,
        "user": {"login": "ai4c-reviewer[bot]"},
        "state": state,
        "commit_id": "abc",
    }
    assert reason(reviews=[review]) is None


def test_manual_success_does_not_supersede_a_red_head_check():
    # A manual or comment-triggered review runs on main and attaches no check
    # to the PR head, so neither a newer one nor a later success clears it.
    for event in ("workflow_dispatch", "issue_comment"):
        manual = run(
            id=21,
            event=event,
            head_sha="main-sha",
            conclusion="success",
            created_at=(NOW - timedelta(hours=1)).isoformat(),
            updated_at=NOW.isoformat(),
        )
        assert reason(peers=[manual]) is None


def test_manual_review_still_running_defers_head_check_retry():
    manual = run(
        id=21,
        event="workflow_dispatch",
        head_sha="main-sha",
        status="in_progress",
        conclusion=None,
    )
    assert reason(peers=[manual]) == "another review is queued or running"


def test_abandoned_active_peer_does_not_hold_its_pr():
    # A pull_request run queued on the PR's branch twelve days ago, and never
    # started, used to answer "another review is queued or running" forever.
    old = (NOW - timedelta(days=12)).isoformat()
    stuck = run(id=21, status="queued", conclusion=None, created_at=old, updated_at=old)
    assert reason(peers=[stuck]) is None
    assert reason(peers=[stuck | {"updated_at": NOW.isoformat()}]) == (
        "another review is queued or running"
    )


def test_manual_run_is_rerunnable_despite_main_sha():
    assert reason(run(event="workflow_dispatch", head_sha="main-sha")) is None


def harness(monkeypatch, rows=None, current=None, reviews=None, fresh=None, checks=()):
    rows = [run()] if rows is None else rows
    writes = []
    monkeypatch.setattr(retry, "workflow_runs", lambda *args: list(rows))
    monkeypatch.setattr(
        retry, "current_review_runs", lambda *args: (list(checks), [], 1)
    )
    monkeypatch.setattr(retry, "pages", lambda *args: reviews or [])

    def read(path):
        if "/actions/runs/" in path:
            return current or next(r for r in rows if path.endswith(str(r["id"])))
        if "/pulls/" in path:
            return pr()
        if "/workflows/" in path:
            return {"workflow_runs": fresh or rows}
        raise AssertionError(path)

    monkeypatch.setattr(retry, "api", read)
    monkeypatch.setattr(
        retry, "gh", lambda *args, **kwargs: writes.append((args, kwargs))
    )
    return writes


def test_sweep_issues_exact_failed_job_rerun(monkeypatch):
    writes = harness(monkeypatch)
    rows, errors = retry.sweep("owner/repo", NOW)
    assert errors == 0
    assert writes == [
        (("run", "rerun", "20", "--failed", "--repo", "owner/repo"), {"write": True})
    ]
    assert any("retried failed jobs" in row for row in rows)


@pytest.mark.parametrize(
    "kwargs", [{"dry_run": True}, {"limit": 0}, {"specific_pr": 8}]
)
def test_dry_run_zero_budget_and_specific_pr_never_write(monkeypatch, kwargs):
    writes = harness(monkeypatch)
    retry.sweep("owner/repo", NOW, **kwargs)
    assert not writes


def test_manual_retry_started_since_discovery_is_left_alone(monkeypatch):
    writes = harness(
        monkeypatch, current=run(status="queued", conclusion=None, run_attempt=2)
    )
    retry.sweep("owner/repo", NOW)
    assert not writes


def test_new_review_arriving_during_sweep_prevents_retry(monkeypatch):
    writes = harness(
        monkeypatch, fresh=[run(id=30, status="in_progress", conclusion=None)]
    )
    retry.sweep("owner/repo", NOW)
    assert not writes


def test_only_latest_failure_retried_once_per_pr(monkeypatch):
    old = run(
        id=10,
        created_at=(NOW - timedelta(days=1)).isoformat(),
        updated_at=(NOW - timedelta(hours=8)).isoformat(),
    )
    writes = harness(monkeypatch, rows=[old, run()])
    retry.sweep("owner/repo", NOW)
    assert len(writes) == 1
    assert writes[0][0][2] == "20"


def test_read_failure_does_not_retry(monkeypatch):
    writes = harness(monkeypatch)

    def fail(path):
        raise subprocess.CalledProcessError(1, ["gh"])

    monkeypatch.setattr(retry, "api", fail)
    rows, errors = retry.sweep("owner/repo", NOW)
    assert not writes and errors == 1
    assert any("error" in row for row in rows)


def test_missing_failure_is_recovered_from_current_pr_check(monkeypatch):
    failure = run(updated_at=(NOW - timedelta(minutes=20)).isoformat())
    writes = harness(monkeypatch, rows=[], current=failure, checks=[failure])
    rows, errors = retry.sweep("owner/repo", NOW, minimum=0)
    assert errors == 0
    assert len(writes) == 1 and writes[0][0][2] == "20"
    assert any("missing from Actions discovery" in row for row in rows)
    summary = retry.render_summary("owner/repo", rows, False, 5)
    assert "### Recovered from PR checks (1)" in summary
    assert "Live run: 1 rerun requests accepted" in summary


@pytest.mark.parametrize(
    "overrides,reviews,kwargs",
    [
        ({}, [], {"dry_run": True, "minimum": 0}),
        ({}, [], {"minimum": 1}),
        ({"head_sha": "old"}, [], {"minimum": 0}),
        ({"status": "in_progress", "conclusion": None}, [], {"minimum": 0}),
        ({"created_at": (NOW - timedelta(days=2)).isoformat()}, [], {"lookback": 1}),
    ],
)
def test_recovered_runs_still_obey_retry_guards(
    monkeypatch, overrides, reviews, kwargs
):
    failure = run(updated_at=(NOW - timedelta(minutes=20)).isoformat(), **overrides)
    writes = harness(
        monkeypatch, rows=[], current=failure, checks=[failure], reviews=reviews
    )
    retry.sweep("owner/repo", NOW, **kwargs)
    assert not writes


def test_recovered_red_head_check_is_retried_despite_current_approval(monkeypatch):
    # An approval on the current commit used to block this retry, which left
    # the red check in place and the PR unmergeable (the deadlock above).
    failure = run(updated_at=(NOW - timedelta(minutes=20)).isoformat())
    approval = {
        "id": 1,
        "user": {"login": "ai4c-reviewer[bot]"},
        "state": "APPROVED",
        "commit_id": "abc",
    }
    writes = harness(
        monkeypatch, rows=[], current=failure, checks=[failure], reviews=[approval]
    )
    retry.sweep("owner/repo", NOW, minimum=0)
    assert len(writes) == 1


def test_current_check_can_supersede_stale_discovery(monkeypatch):
    writes = harness(monkeypatch, checks=[run(status="in_progress", conclusion=None)])
    retry.sweep("owner/repo", NOW, minimum=0)
    assert not writes


@pytest.mark.parametrize("specific_pr", [None, 7])
def test_current_check_discovery_validates_linked_workflow(monkeypatch, specific_pr):
    pull = pr(number=7)
    reads = []

    def read_pages(path, key=None):
        reads.append(path)
        if path == "repos/owner/repo/pulls?state=open":
            return [pull]
        assert path == "repos/owner/repo/commits/abc/check-runs?filter=latest"
        assert key == "check_runs"
        return [
            {
                "name": "test",
                "details_url": "https://github.com/owner/repo/actions/runs/99/job/3",
            },
            {
                "name": "claude-review",
                "details_url": "https://github.com/other/repo/actions/runs/98/job/2",
            },
            {
                "name": "claude-review",
                "details_url": "https://github.com/owner/repo/actions/runs/20/job/1",
            },
        ]

    def read(path):
        reads.append(path)
        if path == "repos/owner/repo/pulls/7":
            return pull
        assert path == "repos/owner/repo/actions/runs/20"
        return run(path=".github/workflows/claude-code-review.yml")

    monkeypatch.setattr(retry, "pages", read_pages)
    monkeypatch.setattr(retry, "api", read)
    found, warnings, inspected = retry.current_review_runs("owner/repo", specific_pr)
    assert [row["id"] for row in found] == [20]
    assert not warnings and inspected == 1
    assert len(reads) == 3


@pytest.mark.parametrize(
    "overrides",
    [
        {"path": ".github/workflows/other.yml"},
        {"head_sha": "old"},
        {"event": "workflow_dispatch"},
        {"pull_requests": [{"number": 8}]},
    ],
)
def test_current_check_does_not_trust_name_alone(monkeypatch, overrides):
    monkeypatch.setattr(
        retry,
        "pages",
        lambda *args: [
            {
                "name": "claude-review",
                "details_url": "https://github.com/owner/repo/actions/runs/20/job/1",
            }
        ],
    )
    monkeypatch.setattr(
        retry,
        "api",
        lambda path: (
            pr(number=7)
            if "/pulls/" in path
            else run(
                **({"path": ".github/workflows/claude-code-review.yml"} | overrides)
            )
        ),
    )
    assert retry.current_review_runs("owner/repo", 7) == ([], [], 1)


def not_found(stderr="gh: Not Found (HTTP 404)\n"):
    return subprocess.CalledProcessError(1, ["gh"], stderr=stderr)


def test_describe_carries_stderr_safely():
    assert retry.describe(not_found()) == (
        "CalledProcessError: gh - Not Found (HTTP 404)"
    )
    # No stderr, or an exception that never has any, is just the class name.
    assert retry.describe(subprocess.CalledProcessError(1, ["gh"])) == (
        "CalledProcessError"
    )
    assert retry.describe(subprocess.TimeoutExpired(["gh"], 120)) == "TimeoutExpired"
    assert retry.describe(KeyError("head")) == "KeyError"
    assert (
        retry.describe(RuntimeError("Too many runs")) == "RuntimeError: Too many runs"
    )
    # One line, bounded, and unable to carry a routing phrase into a row.
    text = retry.describe(not_found("a: skipped; b\n`c`" + "x" * 500))
    assert "\n" not in text and "`" not in text and ": skipped;" not in text
    assert len(text) <= len("CalledProcessError: ") + retry.STDERR_LIMIT
    # The cause, which gh prints last, survives the cut.
    long = 'Get "https://api.github.com/' + "q" * 400 + '": dial tcp - i/o timeout'
    assert retry.describe(not_found(long)).endswith("i/o timeout")


def test_current_check_lookup_error_is_a_warning_with_stderr(monkeypatch):
    sleeps = []
    monkeypatch.setattr(retry.time, "sleep", sleeps.append)
    monkeypatch.setattr(retry, "api", lambda path: pr(number=7))

    def fail(*args):
        raise not_found()

    monkeypatch.setattr(retry, "pages", fail)
    runs, warnings, inspected = retry.current_review_runs("owner/repo", 7)
    assert not runs and inspected == 1 and sleeps == [retry.LOOKUP_RETRY_SECONDS]
    expected = (
        "PR #7: warning; could not read current review checks "
        "(CalledProcessError: gh - Not Found (HTTP 404))."
    )
    assert warnings == [expected]


def test_transient_lookup_failure_is_retried_once(monkeypatch):
    monkeypatch.setattr(retry.time, "sleep", lambda seconds: None)
    monkeypatch.setattr(retry, "api", lambda path: pr(number=7))
    calls = []

    def flaky(*args):
        calls.append(args)
        if len(calls) == 1:
            raise not_found("HTTP 502: Bad Gateway")
        return []

    monkeypatch.setattr(retry, "pages", flaky)
    assert retry.current_review_runs("owner/repo", 7) == ([], [], 1)
    assert len(calls) == 2


def test_lookup_retries_share_one_budget_per_sweep(monkeypatch):
    sleeps = []
    monkeypatch.setattr(retry.time, "sleep", sleeps.append)
    monkeypatch.setattr(retry, "LOOKUP_RETRY_BUDGET", 2)
    pulls = [pr(number=n) for n in range(5)]

    def read_pages(path, key=None):
        if path.endswith("pulls?state=open"):
            return pulls
        raise not_found()

    monkeypatch.setattr(retry, "pages", read_pages)
    _, warnings, inspected = retry.current_review_runs("o/r")
    assert len(sleeps) == 2 and len(warnings) == 5 and inspected == 5


def test_timeout_is_not_retried(monkeypatch):
    sleeps = []
    monkeypatch.setattr(retry.time, "sleep", sleeps.append)
    monkeypatch.setattr(retry, "api", lambda path: pr(number=7))

    def hang(*args):
        raise subprocess.TimeoutExpired(["gh"], 120)

    monkeypatch.setattr(retry, "pages", hang)
    _, warnings, _ = retry.current_review_runs("owner/repo", 7)
    assert not sleeps and "(TimeoutExpired)" in warnings[0]


def test_one_failed_pr_lookup_does_not_stop_the_others(monkeypatch):
    monkeypatch.setattr(retry.time, "sleep", lambda seconds: None)
    pulls = [pr(number=n, head={"sha": f"sha{n}", "ref": f"b{n}"}) for n in (7, 8, 9)]

    def read_pages(path, key=None):
        if path.endswith("pulls?state=open"):
            return pulls
        if "/commits/sha8/" in path:
            raise not_found()
        run_id = 20 if "/commits/sha7/" in path else 21
        return [
            {
                "name": "claude-review",
                "details_url": f"https://github.com/o/r/actions/runs/{run_id}",
            }
        ]

    def read(path):
        number, sha = (7, "sha7") if path.endswith("/20") else (9, "sha9")
        return run(
            id=int(path.rsplit("/", 1)[1]),
            head_sha=sha,
            pull_requests=[{"number": number}],
            path=".github/workflows/claude-code-review.yml",
        )

    monkeypatch.setattr(retry, "pages", read_pages)
    monkeypatch.setattr(retry, "api", read)
    found, warnings, inspected = retry.current_review_runs("o/r")
    assert sorted(r["id"] for r in found) == [20, 21] and inspected == 3
    assert len(warnings) == 1 and warnings[0].startswith("PR #8: warning;")
    assert "HTTP 404" in warnings[0]


WARNING = "PR #8: warning; could not read current review checks (CalledProcessError)."


@pytest.mark.parametrize(
    "failed,inspected,outage",
    [
        (1, 40, False),
        (2, 3, False),  # a majority, but below the minimum count
        (3, 6, False),  # the minimum count, but only half
        (3, 5, True),
        (1, 1, True),  # a specific-PR request whose one lookup failed
        (2, 2, True),
        (0, 0, False),
    ],
)
def test_lookup_outage_threshold(failed, inspected, outage):
    assert retry.lookup_outage(failed, inspected) is outage


def test_single_lookup_warning_neither_fails_nor_blocks_retry(monkeypatch):
    # #18766: one PR's unreadable checks turned the whole job red. The PR it
    # names is still retried: the reads just before the write guard against
    # a duplicate review, not this cross-check.
    writes = harness(monkeypatch)
    monkeypatch.setattr(retry, "current_review_runs", lambda *args: ([], [WARNING], 12))
    rows, errors = retry.sweep("o/r", NOW)
    assert errors == 0 and len(writes) == 1
    summary = retry.render_summary("o/r", rows, False, 5)
    assert "### Warnings (1)" in summary and "### Errors" not in summary


def test_stderr_saying_warning_does_not_move_an_error_row():
    row = "PR #7, run 20: error (CalledProcessError: warning; x); no further action on this PR."
    assert retry.row_group(row, "", "") == "Errors"
    assert retry.row_group(WARNING, "", "") == retry.WARNINGS


def test_lookup_warning_still_defers_to_an_active_review_on_the_branch(monkeypatch):
    writes = harness(
        monkeypatch, fresh=[run(), run(id=30, status="in_progress", conclusion=None)]
    )
    monkeypatch.setattr(retry, "current_review_runs", lambda *args: ([], [WARNING], 12))
    rows, errors = retry.sweep("o/r", NOW)
    assert errors == 0 and not writes
    assert any("another review is queued or running" in row for row in rows)


def test_majority_lookup_failure_fails_the_sweep(monkeypatch):
    harness(monkeypatch, rows=[])
    monkeypatch.setattr(
        retry, "current_review_runs", lambda *args: ([], [WARNING] * 3, 4)
    )
    rows, errors = retry.sweep("owner/repo", NOW)
    assert errors == 1
    row = "Current review checks unreadable for 3 of 4 open PRs; the cross-check is incomplete."
    assert row in rows
    assert "### Errors (1)" in retry.render_summary("owner/repo", rows, False, 5)


def test_resolve_dispatch_and_legacy_dispatch(monkeypatch):
    assert (
        retry.run_pr(run(pull_requests=[], display_title="Review PR #42"), "o/r") == 42
    )
    monkeypatch.setattr(
        retry,
        "pages",
        lambda *args: [{"id": 99, "name": "dispatch-guard", "status": "completed"}],
    )
    monkeypatch.setattr(
        retry,
        "gh",
        lambda *args: "2026-09-06 Dispatched PR #7: head_ref='feature' author='human'",
    )
    assert retry.run_pr(run(event="workflow_dispatch", pull_requests=[]), "o/r") == 7


def active(**overrides):
    """An active run the sweep cannot tie to a PR."""
    return run(id=30, pull_requests=[], status="queued", conclusion=None) | overrides


def stale(**overrides):
    old = (NOW - timedelta(days=12)).isoformat()
    return active(created_at=old, updated_at=old, run_started_at=old) | overrides


def test_fresh_unattributable_manual_run_defers_every_retry(monkeypatch):
    # A manual or comment review could be about any PR, so while it is fresh
    # it still holds the sweep, and the summary now names it.
    writes = harness(
        monkeypatch, rows=[run(), active(event="workflow_dispatch", head_branch="main")]
    )
    rows, errors = retry.sweep("o/r", NOW)
    assert not writes and errors == 0
    assert rows[-1] == (
        "Retries deferred: active review runs cannot yet be associated with a PR "
        "(run 30)."
    )
    assert any(
        row.startswith("Run 30: active (queued, workflow_dispatch, branch main")
        and row.endswith("holds every retry this sweep.")
        for row in rows
    )
    summary = retry.render_summary("o/r", rows, False, 5)
    assert "### Warnings (1)" in summary
    assert "[run 30](https://github.com/o/r/actions/runs/30)" in summary
    assert retry.annotations(rows) == [f"::warning title=retry-reviews::{rows[-1]}"]


@pytest.mark.parametrize("event", ["issue_comment", "workflow_dispatch"])
def test_stale_unattributable_run_no_longer_blocks_retries(monkeypatch, event):
    # #18787: runs queued on 2026-11-11 were still queued twelve days later,
    # had no PR association, and stopped every retry in every sweep.
    pages = []
    writes = harness(
        monkeypatch,
        rows=[run(), stale(event=event, head_branch="main")],
        fresh=[run()],
    )
    original = retry.pages
    monkeypatch.setattr(
        retry, "pages", lambda *args: pages.append(args) or original(*args)
    )
    rows, errors = retry.sweep("o/r", NOW)
    assert errors == 0 and len(writes) == 1 and writes[0][0][2] == "20"
    assert any(
        row.startswith("Run 30:") and "ignored, no activity for 24 hours" in row
        for row in rows
    )
    # The pre-write check does not fetch that run's jobs a second time.
    assert sum("/runs/30/jobs" in args[0] for args in pages) == 1


def test_unattributable_pr_run_holds_only_its_branch(monkeypatch):
    other = active(head_branch="elsewhere")
    writes = harness(monkeypatch, rows=[run(), other], fresh=[run()])
    rows, errors = retry.sweep("o/r", NOW)
    assert errors == 0 and len(writes) == 1
    assert any("holds only PRs on that branch" in row for row in rows)


def test_unattributable_pr_run_on_the_same_branch_defers_that_pr(monkeypatch):
    writes = harness(monkeypatch, rows=[run(), active(head_branch="feature")])
    rows, errors = retry.sweep("o/r", NOW)
    assert not writes and errors == 0
    assert "PR #7, run 20: skipped; another review is queued or running." in rows


def test_stale_run_that_starts_during_the_sweep_blocks_the_write(monkeypatch):
    writes = harness(
        monkeypatch, rows=[run(), stale(event="workflow_dispatch")], fresh=[run()]
    )
    started = stale(
        event="workflow_dispatch", status="in_progress", run_started_at=NOW.isoformat()
    )
    calls = []
    monkeypatch.setattr(
        retry,
        "workflow_runs",
        lambda *args: (
            calls.append(args)
            or (
                [run(), stale(event="workflow_dispatch")]
                if len(calls) == 1
                else [started]
            )
        ),
    )
    rows, errors = retry.sweep("o/r", NOW)
    assert not writes and errors == 1
    assert (
        "PR #7, run 20: error (RuntimeError: Cannot identify active review run 30 "
        "started during discovery); no further action on this PR."
    ) in rows


def test_writer_token_only_reaches_rerun(monkeypatch):
    monkeypatch.setenv("GH_TOKEN", "reader")
    monkeypatch.setenv("GH_RETRY_TOKEN", "writer")
    environments = []

    def execute(args, **kwargs):
        environments.append(kwargs["env"])
        return subprocess.CompletedProcess(args, 0, stdout="{}")

    monkeypatch.setattr(retry.subprocess, "run", execute)
    retry.gh("api", "some/path")
    retry.gh("run", "rerun", "20", "--failed", write=True)
    assert [env["GH_TOKEN"] for env in environments] == ["reader", "writer"]
    assert all("GH_RETRY_TOKEN" not in env for env in environments)


def test_pr_event_with_empty_association_resolves_by_commit_and_branch(monkeypatch):
    monkeypatch.setattr(
        retry,
        "pages",
        lambda path: [
            {"number": 7, "head": {"ref": "feature"}},
            {"number": 8, "head": {"ref": "different"}},
        ],
    )
    assert retry.run_pr(run(pull_requests=[], head_branch="feature"), "o/r") == 7


def test_discovery_splits_above_github_search_limit(monkeypatch):
    calls = []

    def read(path):
        calls.append(path)
        if len(calls) == 1:
            return {"total_count": 1001, "workflow_runs": []}
        return {"total_count": 1, "workflow_runs": [run(id=len(calls))]}

    monkeypatch.setattr(retry, "api", read)
    found = retry.workflow_runs("o/r", NOW - timedelta(days=1), NOW, "failure")
    assert len(calls) == 3
    assert {r["id"] for r in found} == {2, 3}
    assert all("status=failure" in path for path in calls)


def test_discovery_reads_later_pages(monkeypatch):
    def read(path):
        rows = (
            [run(id=i) for i in range(100)]
            if path.endswith("&page=1")
            else [run(id=101)]
        )
        return {"total_count": 101, "workflow_runs": rows}

    monkeypatch.setattr(retry, "api", read)
    assert (
        len(retry.workflow_runs("o/r", NOW - timedelta(days=1), NOW, "failure")) == 101
    )


def test_operator_minimum_delay_can_increase_backoff():
    assert retry.delay_hours(1, 12) == 12
    assert retry.delay_hours(2, 12) == 12
    assert retry.delay_hours(3, 12) == 24


def test_newer_manual_review_prevents_write(monkeypatch):
    manual = run(
        id=30,
        event="workflow_dispatch",
        head_sha="main",
        pull_requests=[],
        display_title="Review PR #7",
        status="in_progress",
        conclusion=None,
    )
    writes = harness(monkeypatch, rows=[run(), manual])
    retry.sweep("o/r", NOW)
    assert not writes


def test_sweep_reruns_red_head_check_despite_manual_approval(monkeypatch):
    # The deadlock this guards against: the PR's own review check failed, a
    # separate manual review then approved the same commit, and the failed
    # check stayed red. The merge controller will not merge a red check, so
    # this sweep has to rerun it.
    manual = run(
        id=30,
        event="workflow_dispatch",
        head_sha="main",
        pull_requests=[],
        display_title="Review PR #7",
        conclusion="success",
        created_at=(NOW - timedelta(hours=4)).isoformat(),
        updated_at=(NOW - timedelta(hours=3)).isoformat(),
    )
    approval = {
        "id": 1,
        "user": {"login": "ai4c-reviewer[bot]"},
        "state": "APPROVED",
        "commit_id": "abc",
    }
    writes = harness(monkeypatch, rows=[run(), manual], reviews=[approval])
    retry.sweep("o/r", NOW)
    assert [args for args, _ in writes] == [
        ("run", "rerun", "20", "--failed", "--repo", "o/r")
    ]


def test_late_success_on_old_commit_does_not_hide_current_failure():
    old = run(id=15, head_sha="old", conclusion="success", updated_at=NOW.isoformat())
    assert reason(peers=[old]) is None


def test_deleted_reviewer_does_not_crash_recovery():
    assert reason(reviews=[{"id": 1, "user": None, "state": "APPROVED"}]) is None


def test_zero_delay_explicitly_bypasses_backoff():
    assert retry.delay_hours(1, 0) == 0
    assert retry.delay_hours(5, 0) == 0


def test_summary_links_actions_first_and_keeps_diagnostics():
    rows = [
        "Run 30: cannot resolve PR (CalledProcessError).",
        "Run 30: deferred; PR association unavailable.",
        "PR #9, run 29: skipped; PR is closed.",
        "PR #7, run 20: retried failed jobs (attempt 2).",
        "PR #8, run 21: deferred; retry budget reached.",
    ]
    summary = retry.render_summary("owner/repo", rows, False, 1)
    assert "Live run: 1 rerun requests accepted (limit: 1)." in summary
    assert "1 PRs deferred at the retry limit" in summary
    assert "[PR #7](https://github.com/owner/repo/pull/7)" in summary
    assert "[run 20](https://github.com/owner/repo/actions/runs/20)" in summary
    assert "[Run 30](https://github.com/owner/repo/actions/runs/30)" in summary
    assert summary.index("### Restarted reviews") < summary.index("<details>")
    assert "PR lookup diagnostics (2 messages)" in summary
    assert "Messages, not unique PRs or runs" in summary
    assert "they have not been queued" in summary
    for row in rows:
        assert row.split(": ", 1)[1] in summary


def test_summary_dry_run_does_not_claim_restarts():
    summary = retry.render_summary(
        "owner/repo", ["PR #7, run 20: would retry failed jobs (attempt 2)."], True, 5
    )
    assert "Dry run: no rerun requests issued; 1 would restart (limit: 5)." in summary
    assert "### Would restart (dry run) (1)" in summary
    assert "### Restarted reviews" not in summary


@pytest.mark.parametrize(
    "row",
    [
        "Review retries disabled (budget 0).",
        "No failed review runs need recovery.",
        "Retries deferred: active review runs cannot yet be associated with a PR.",
        "Discovery failed (CalledProcessError); no retries issued.",
        "PR #7, run 20: error (CalledProcessError); no further action on this PR.",
    ],
)
def test_summary_preserves_zero_action_and_error_notices(row):
    summary = retry.render_summary("owner/repo", [row], False, 5)
    assert "Live run: 0 rerun requests accepted" in summary
    assert row.split(": ")[-1] in summary


def test_main_writes_same_linked_summary_to_stdout_and_actions(
    monkeypatch, tmp_path, capsys
):
    output = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(output))
    monkeypatch.setattr(
        retry,
        "sweep",
        lambda *args: (["PR #7, run 20: retried failed jobs (attempt 2)."], 0),
    )
    monkeypatch.setattr(
        retry,
        "sweep_issues",
        lambda *args: (
            [
                "Issue #9, run 30 (claude-issue-triage.yml): retried failed jobs (attempt 2)."
            ],
            0,
        ),
    )
    assert retry.main(["--repo", "owner/repo"]) == 0
    assert capsys.readouterr().out.strip() == output.read_text().strip()
    text = output.read_text()
    assert "https://github.com/owner/repo/actions/runs/20" in text
    assert "## Issue-workflow retry sweep" in text
    assert "[Issue #9](https://github.com/owner/repo/issues/9)" in text
    assert "### Restarted issue workflows (1)" in text


def test_main_annotates_warnings_without_failing(monkeypatch, tmp_path, capsys):
    output = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(output))
    monkeypatch.setattr(retry, "sweep", lambda *args: ([WARNING], 0))
    monkeypatch.setattr(retry, "sweep_issues", lambda *args: ([], 0))
    assert retry.main(["--repo", "o/r"]) == 0
    out = capsys.readouterr().out
    assert f"::warning title=retry-reviews::{WARNING}" in out.splitlines()
    assert "::warning" not in output.read_text()
    assert "### Warnings (1)" in output.read_text()


def test_main_specific_pr_skips_issue_pass_and_issue_errors_fail(monkeypatch):
    calls = []
    monkeypatch.setattr(retry, "sweep", lambda *args: ([], 0))
    monkeypatch.setattr(
        retry, "sweep_issues", lambda *args: calls.append(args) or (["x: error (E)"], 1)
    )
    assert retry.main(["--repo", "o/r", "--specific-pr", "7"]) == 0
    assert not calls
    assert retry.main(["--repo", "o/r", "--max-issue-retries", "2"]) == 1
    assert calls[0][3] == 2


def test_workflow_job_is_independent_and_respects_dry_run():
    config = yaml.safe_load((ROOT / ".github/workflows/pr-shepherd.yml").read_text())
    job = config["jobs"]["retry-reviews"]
    assert job["permissions"]["checks"] == "read"
    assert "needs" not in job and "if" not in job
    assert job["concurrency"]["cancel-in-progress"] is False
    assert all("anthropics/" not in s.get("uses", "") for s in job["steps"])
    token = next(s for s in job["steps"] if s["name"] == "Generate scoped retry token")
    assert token["if"] == "${{ env.DRY_RUN != 'true' }}"
    assert token["with"]["permission-actions"] == "write"
    assert "--dry-run" in job["steps"][-1]["run"]
    review = yaml.safe_load(
        (ROOT / ".github/workflows/claude-code-review.yml").read_text()
    )
    assert review["run-name"].startswith("Review PR #${{")


TRIAGE = "claude-issue-triage.yml"


def issue_run(**overrides):
    return run(
        **{"event": "issues", "pull_requests": [], "display_title": "Triage issue #9"}
        | overrides
    )


def issue(**overrides):
    return {"number": 9, "state": "open"} | overrides


def issue_reason(row=None, item=None, peers=()):
    return retry.issue_skip_reason(
        row or issue_run(), item or issue(), list(peers), NOW, 1
    )


def test_issue_run_is_keyed_by_run_name_not_title():
    assert retry.run_issue(issue_run(), TRIAGE) == 9
    dispatched = issue_run(event="workflow_dispatch")
    assert retry.run_issue(dispatched, TRIAGE) == 9
    # A legacy run shows the issue's own title; it must not be parsed.
    assert (
        retry.run_issue(issue_run(display_title="Curate X (MONDO:1)"), TRIAGE) is None
    )
    assert (
        retry.run_issue(issue_run(display_title="Summarize issue #9"), TRIAGE) is None
    )
    assert retry.run_issue(issue_run(event="issue_comment"), TRIAGE) is None


def test_issue_retry_guards():
    assert issue_reason() is None
    assert issue_reason(item=issue(state="closed"))
    assert issue_reason(item=issue(pull_request={}))
    assert issue_reason(issue_run(conclusion="success"))
    assert issue_reason(issue_run(run_attempt=50))
    assert issue_reason(issue_run(created_at=(NOW - timedelta(days=30)).isoformat()))
    assert issue_reason(issue_run(updated_at=(NOW - timedelta(minutes=30)).isoformat()))
    assert issue_reason(peers=[issue_run(id=21, status="queued", conclusion=None)])
    newer = issue_run(id=21, created_at=(NOW - timedelta(hours=1)).isoformat())
    assert issue_reason(peers=[newer])
    succeeded = issue_run(id=21, conclusion="success", updated_at=NOW.isoformat())
    assert issue_reason(peers=[succeeded])
    assert issue_reason(peers=[issue_run(id=21, conclusion="skipped")]) is None


def issue_harness(monkeypatch, rows, fresh=(), item=None):
    writes = []

    def runs(repo, workflow, since, until, status=None, event=None):
        if since == NOW:
            return [r for r in fresh if workflow == TRIAGE]
        return [r for r in rows if workflow == TRIAGE]

    def read(path):
        if "/actions/runs/" in path:
            return next(r for r in rows if path.endswith(f"/{r['id']}"))
        if "/issues/" in path:
            return item or issue()
        raise AssertionError(path)

    monkeypatch.setattr(retry, "query_runs", runs)
    monkeypatch.setattr(retry, "api", read)
    monkeypatch.setattr(
        retry, "gh", lambda *args, **kwargs: writes.append((args, kwargs))
    )
    return writes


def test_issue_sweep_reruns_latest_failure_once(monkeypatch):
    old = issue_run(id=10, created_at=(NOW - timedelta(days=1)).isoformat())
    writes = issue_harness(monkeypatch, [old, issue_run()])
    rows, errors = retry.sweep_issues("owner/repo", NOW)
    assert errors == 0
    assert writes == [
        (("run", "rerun", "20", "--failed", "--repo", "owner/repo"), {"write": True})
    ]
    assert any(row.startswith("Issue #9, run 20") for row in rows)


@pytest.mark.parametrize("kwargs", [{"dry_run": True}, {"limit": 0}])
def test_issue_sweep_dry_run_and_zero_budget_never_write(monkeypatch, kwargs):
    writes = issue_harness(monkeypatch, [issue_run()])
    retry.sweep_issues("owner/repo", NOW, **kwargs)
    assert not writes


def test_issue_sweep_leaves_closed_issue_and_new_dispatch_alone(monkeypatch):
    writes = issue_harness(monkeypatch, [issue_run()], item=issue(state="closed"))
    retry.sweep_issues("owner/repo", NOW)
    assert not writes
    dispatched = issue_run(
        id=40, event="workflow_dispatch", status="in_progress", conclusion=None
    )
    writes = issue_harness(monkeypatch, [issue_run()], fresh=[dispatched])
    retry.sweep_issues("owner/repo", NOW)
    assert not writes


def test_issue_sweep_counts_unkeyed_legacy_failures_on_one_line(monkeypatch):
    legacy = [
        issue_run(id=n, display_title=f"Some issue title {n}") for n in (20, 21, 22)
    ]
    writes = issue_harness(monkeypatch, legacy)
    rows, errors = retry.sweep_issues("owner/repo", NOW)
    assert not writes and errors == 0
    assert [row for row in rows if "predate" in row] == [
        f"{TRIAGE}: 3 failed runs predate the issue-number run name and are not retried."
    ]


def test_issue_workflows_carry_run_name_and_manual_dispatch():
    for workflow, prefix in retry.ISSUE_WORKFLOWS.items():
        config = yaml.safe_load((ROOT / ".github/workflows" / workflow).read_text())
        assert config["run-name"].startswith(f"{prefix} #${{{{")
        # PyYAML reads the bare `on:` key as True.
        dispatch = config[True]["workflow_dispatch"]["inputs"]["issue_number"]
        assert dispatch["required"] is True
    job = yaml.safe_load((ROOT / ".github/workflows/pr-shepherd.yml").read_text())
    assert job["jobs"]["retry-reviews"]["permissions"]["issues"] == "read"


def test_safety_flagged_pr_review_is_not_retried():
    assert "safety-flagged" in reason(pull=pr(labels=[{"name": "safety-flagged"}]))
