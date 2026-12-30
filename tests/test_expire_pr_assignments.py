"""Assignment ownership must survive activity, retries, and concurrent updates."""

import copy
import importlib.util
import json
import subprocess
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "expire_assignments", ROOT / "scripts/expire_pr_assignments.py"
)
expiry = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = expiry
SPEC.loader.exec_module(expiry)
NOW = datetime(2026, 9, 21, 12, tzinfo=UTC)
OWNER = {"id": 1, "login": "owner", "type": "User"}
AUTHOR = {"id": 2, "login": "author", "type": "User"}
BOT = {"id": 3, "login": expiry.BOT_LOGIN, "type": "Bot"}


def ago(days):
    return (NOW - timedelta(days=days)).isoformat()


def comment(user=OWNER, days=1, **updates):
    return {
        "id": 42,
        "user": user,
        "body": "Still working on this.",
        "created_at": ago(days),
        "updated_at": ago(days),
        **updates,
    }


def snapshot():
    return {
        "pr": {
            "number": 7,
            "state": "open",
            "draft": True,
            "user": AUTHOR,
            "assignees": [OWNER],
            "head": {"sha": "head"},
            "commits": 0,
            "created_at": ago(60),
            "updated_at": ago(30),
        },
        "events": [{"event": "assigned", "assignee": OWNER, "created_at": ago(30)}],
        "comments": [],
        "review_comments": [],
        "reviews": [],
        "commits": [],
    }


def warned(days=14):
    s = snapshot()
    body = expiry.reminder_body(s["pr"], expiry.last_activity(s))
    s["comments"].append(comment(BOT, days, body=body))
    return s


def decision(s=None):
    return expiry.decide(s or snapshot(), NOW)


@pytest.mark.parametrize(
    "days,action", [(6.99, "skip"), (7, "remind"), (100, "remind")]
)
def test_first_reminder_requires_one_week_and_old_prs_get_notice_first(days, action):
    s = snapshot()
    s["events"][0]["created_at"] = ago(days)
    assert decision(s).action == action


@pytest.mark.parametrize(
    "inactive_days,reminder_days,action",
    [
        (7, 0, "skip"),
        (13.99, 6.99, "skip"),
        (14, 7, "unassign"),
        (14, 0, "unassign"),
        (30, 0, "unassign"),
    ],
)
def test_release_is_two_weeks_since_activity_not_since_the_reminder(
    inactive_days, reminder_days, action
):
    s = snapshot()
    s["events"][0]["created_at"] = ago(inactive_days)
    body = expiry.reminder_body(s["pr"], expiry.last_activity(s))
    s["comments"] = [comment(BOT, reminder_days, body=body)]
    assert decision(s).action == action


@pytest.mark.parametrize(
    "kind", ["comments", "review_comments", "reviews", "author", "committer"]
)
def test_every_supported_assignee_response_resets_the_clock(kind):
    s = warned()
    if kind == "reviews":
        s[kind] = [{"user": OWNER, "submitted_at": ago(1)}]
    elif kind in {"author", "committer"}:
        s["commits"] = [
            {
                kind: OWNER,
                "commit": {"author": {"date": ago(2)}, "committer": {"date": ago(1)}},
            }
        ]
    else:
        s[kind] = [*s[kind], comment()]
    assert decision(s).action == "skip"


def test_edited_comment_is_activity_and_later_inactivity_gets_a_new_reminder():
    s = warned()
    s["comments"].append(comment(days=40, updated_at=ago(1)))
    assert decision(s).action == "skip"
    s["comments"][-1]["updated_at"] = ago(8)
    assert decision(s).action == "remind"


@pytest.mark.parametrize(
    "user", [AUTHOR, BOT, {"id": 99, "login": "reviewer", "type": "User"}]
)
def test_other_people_and_automation_do_not_keep_an_assignment_alive(user):
    s = warned()
    s["comments"].append(comment(user))
    assert decision(s).action == "unassign"


def test_reminder_does_not_keep_a_bot_assignee_alive():
    s = snapshot()
    s["pr"]["assignees"] = [BOT]
    s["events"][0]["assignee"] = BOT
    body = expiry.reminder_body(s["pr"], expiry.last_activity(s))
    s["comments"] = [comment(BOT, 14, body=body)]
    assert decision(s).action == "unassign"


def test_a_bot_rebasing_an_owners_old_commit_is_not_owner_activity():
    s = warned()
    s["commits"] = [
        {
            "author": OWNER,
            "committer": BOT,
            "commit": {"author": {"date": ago(40)}, "committer": {"date": ago(1)}},
        }
    ]
    assert decision(s).action == "unassign"


def test_any_current_assignee_keeps_a_joint_assignment_alive():
    s = warned()
    s["pr"]["assignees"].append(AUTHOR)
    s["events"].append({"event": "assigned", "assignee": AUTHOR, "created_at": ago(30)})
    s["comments"].append(comment(AUTHOR))
    assert decision(s).action == "skip"


def test_assignment_change_invalidates_an_old_reminder_even_for_the_same_owner():
    s = warned()
    s["events"] += [
        {"event": "unassigned", "assignee": OWNER, "created_at": ago(3)},
        {"event": "assigned", "assignee": OWNER, "created_at": ago(2)},
    ]
    assert decision(s).action == "skip"
    s["events"][1]["created_at"] = ago(9)
    s["events"][2]["created_at"] = ago(8)
    assert decision(s).action == "remind"


@pytest.mark.parametrize(
    "user", [OWNER, BOT | {"type": "User"}, BOT | {"login": "different[bot]"}]
)
def test_copied_markers_cannot_authorize_unassignment(user):
    s = warned()
    s["comments"][0]["user"] = user
    assert decision(s).action == "remind"


def test_malformed_marker_and_missing_assignment_history_never_release():
    s = warned()
    s["comments"][0]["body"] = f"<!-- {expiry.MARKER} not-json -->"
    assert decision(s).action == "remind"
    s["events"] = []
    with pytest.raises(ValueError, match="assignment start"):
        decision(s)


def test_closed_or_unassigned_prs_need_no_activity_history():
    assert decision({"pr": snapshot()["pr"] | {"state": "closed"}}).action == "skip"
    assert decision({"pr": snapshot()["pr"] | {"assignees": []}}).action == "skip"


def test_reminder_tags_author_and_assignees_and_explains_the_deadline():
    s = snapshot()
    body = expiry.reminder_body(s["pr"], expiry.last_activity(s))
    assert "@author @owner" in body
    assert "14 days since the last assignee activity" in body
    assert "comment on this PR or commit" in body
    s["pr"]["user"] = OWNER
    assert expiry.reminder_body(s["pr"], expiry.last_activity(s)).count("@owner") == 1


def harness(monkeypatch, initial=None, fresh=None):
    s = initial or snapshot()
    reads = iter([copy.deepcopy(s), copy.deepcopy(fresh or s)])
    writes = []
    monkeypatch.setattr(expiry, "pages", lambda path: [copy.deepcopy(s["pr"])])
    monkeypatch.setattr(expiry, "api", lambda path: copy.deepcopy(s["pr"]))
    monkeypatch.setattr(expiry, "read_snapshot", lambda *args: next(reads))
    monkeypatch.setattr(
        expiry, "gh", lambda *args, **kwargs: writes.append((args, kwargs))
    )
    return writes


def test_reminder_and_release_use_only_the_intended_endpoints(monkeypatch):
    writes = harness(monkeypatch)
    _, errors = expiry.sweep("owner/repo", NOW)
    assert errors == 0 and len(writes) == 1
    assert writes[0][0] == (
        "api",
        "repos/owner/repo/issues/7/comments",
        "--method",
        "POST",
    )
    assert writes[0][1]["write"] is True
    assert "@author @owner" in writes[0][1]["payload"]["body"]
    writes = harness(monkeypatch, warned())
    _, errors = expiry.sweep("owner/repo", NOW)
    assert errors == 0
    assert writes == [
        (
            ("api", "repos/owner/repo/issues/7/assignees", "--method", "DELETE"),
            {"write": True, "payload": {"assignees": ["owner"]}},
        )
    ]


@pytest.mark.parametrize(
    "change", ["comment", "commit", "assignment", "closed", "head"]
)
def test_activity_or_state_changes_before_publication_prevent_writes(
    monkeypatch, change
):
    old = warned()
    fresh = copy.deepcopy(old)
    if change == "comment":
        fresh["comments"].append(comment())
    elif change == "commit":
        fresh["commits"].append(
            {
                "author": OWNER,
                "commit": {"author": {"date": ago(1)}, "committer": {"date": ago(1)}},
            }
        )
    elif change == "assignment":
        fresh["pr"]["assignees"] = []
    elif change == "closed":
        fresh["pr"]["state"] = "closed"
    else:
        fresh["pr"]["head"]["sha"] = "new-head"
    writes = harness(monkeypatch, old, fresh)
    lines, errors = expiry.sweep("owner/repo", NOW)
    assert not writes and errors == 0
    assert any("changed before action" in line for line in lines)


@pytest.mark.parametrize("options", [{"dry_run": True}, {"limit": 0}])
def test_dry_run_and_disabled_job_never_write(monkeypatch, options):
    writes = harness(monkeypatch, warned())
    expiry.sweep("owner/repo", NOW, **options)
    assert not writes


def test_specific_pr_and_action_budget_bound_the_sweep(monkeypatch):
    writes = harness(monkeypatch)
    expiry.sweep("owner/repo", NOW, specific_pr=7)
    assert len(writes) == 1
    writes.clear()
    s = snapshot()
    monkeypatch.setattr(
        expiry, "pages", lambda path: [s["pr"], s["pr"] | {"number": 8}]
    )
    monkeypatch.setattr(expiry, "read_snapshot", lambda *args: copy.deepcopy(s))
    lines, errors = expiry.sweep("owner/repo", NOW, limit=1)
    assert errors == 0 and len(writes) == 1
    assert "Open assigned PRs found: 2." in lines
    assert any("Inspected 1;" in line for line in lines)


@pytest.fixture(autouse=True)
def no_retry_pause(monkeypatch):
    monkeypatch.setattr(expiry.time, "sleep", lambda seconds: None)


def gh_failure(stderr="secret body"):
    return subprocess.CalledProcessError(4, ["gh", "secret"], stderr=stderr)


@pytest.mark.parametrize("phase", ["read_snapshot", "gh"])
def test_failed_lookup_or_write_reports_exit_code_without_secrets(monkeypatch, phase):
    writes = harness(monkeypatch, warned())

    def fail(*args, **kwargs):
        raise gh_failure()

    monkeypatch.setattr(expiry, phase, fail)
    lines, errors = expiry.sweep("owner/repo", NOW)
    # A sole PR that cannot be read is all of the sweep, so it still fails.
    assert errors == 1 and not writes
    assert any("(CalledProcessError, exit code 4)" in line for line in lines)
    assert "secret" not in "\n".join(lines)


def many_prs(monkeypatch, failing, *, transient=False):
    """Twenty-one assigned PRs, as in the failing run of #22541."""
    base = warned()
    prs = [base["pr"] | {"number": n} for n in range(1, 22)]
    monkeypatch.setattr(expiry, "pages", lambda path: copy.deepcopy(prs))
    calls = {}

    def read(repo, number):
        calls[number] = calls.get(number, 0) + 1
        if number in failing and (not transient or calls[number] == 1):
            raise gh_failure("gh: No server is currently available (HTTP 503)")
        s = copy.deepcopy(base)
        s["pr"]["number"] = number
        return s

    writes = []
    monkeypatch.setattr(expiry, "read_snapshot", read)
    monkeypatch.setattr(expiry, "gh", lambda *a, **k: writes.append(a))
    return writes, calls


def test_one_unreadable_pr_is_a_warning_and_the_rest_are_still_handled(
    monkeypatch, capsys
):
    writes, calls = many_prs(monkeypatch, failing={2, 3})
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    assert expiry.main(["--repo", "o/r", "--dry-run", "--max-actions", "50"]) == 0
    output = capsys.readouterr().out
    assert (
        "PR #2: WARNING: could not read activity "
        "(CalledProcessError, exit code 4, HTTP 503); skipped until next sweep."
    ) in output
    assert "PR #21: WOULD UNASSIGN" in output
    assert "warnings 2; errors 0" in output
    assert "No server" not in output
    assert calls[2] == 2  # retried once before giving up
    assert not writes


def test_a_transient_read_failure_is_retried_and_the_pr_handled(monkeypatch):
    writes, calls = many_prs(monkeypatch, failing={5}, transient=True)
    lines, errors = expiry.sweep("o/r", NOW, limit=50)
    assert errors == 0 and calls[5] == 3  # failed, retried, then re-read to act
    assert "PR #5: UNASSIGN" in "\n".join(lines)
    assert len(writes) == 21


def test_retries_are_bounded_per_sweep(monkeypatch):
    budget = expiry.READ_RETRY_BUDGET
    _, calls = many_prs(monkeypatch, failing=set(range(1, 22)))
    expiry.sweep("o/r", NOW, limit=50)
    assert sum(calls.values()) == 21 + budget


@pytest.mark.parametrize("failing,failed", [(set(range(1, 12)), True), ({1, 2}, False)])
def test_most_prs_unreadable_is_an_outage_and_fails_the_job(
    monkeypatch, failing, failed
):
    many_prs(monkeypatch, failing)
    lines, errors = expiry.sweep("o/r", NOW, limit=50)
    assert (errors == 1) is failed
    assert any("treating this as a GitHub outage" in line for line in lines) is failed


def test_a_failed_write_is_still_an_error(monkeypatch):
    many_prs(monkeypatch, failing=set())

    def fail(*args, **kwargs):
        if args[1] == "repos/o/r/issues/1/assignees":
            raise gh_failure()

    monkeypatch.setattr(expiry, "gh", fail)
    lines, errors = expiry.sweep("o/r", NOW, limit=50)
    assert errors == 1
    assert (
        "PR #1: ERROR (CalledProcessError, exit code 4); no action confirmed." in lines
    )


@pytest.mark.parametrize(
    "reason",
    [
        "PR exceeds the 250-commit activity lookup limit",
        "PR changed while reading activity; retry next sweep",
    ],
)
def test_expected_deferrals_leave_assignments_alone_and_job_successful(
    monkeypatch, capsys, reason
):
    writes = harness(monkeypatch, warned())
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)

    def defer(*args):
        raise expiry.ActivityUnavailable(reason)

    monkeypatch.setattr(expiry, "read_snapshot", defer)
    assert expiry.main(["--repo", "owner/repo", "--dry-run"]) == 0
    output = capsys.readouterr().out
    assert reason in output and "deferred 1; warnings 0; errors 0" in output
    assert not writes


def test_failed_initial_listing_returns_failure_with_a_redacted_summary(
    monkeypatch, capsys, tmp_path
):
    summary = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(summary))

    def fail(*args):
        raise subprocess.CalledProcessError(4, ["gh", "secret"], stderr="secret body")

    monkeypatch.setattr(expiry, "pages", fail)
    assert expiry.main(["--repo", "owner/repo", "--dry-run"]) == 1
    output = capsys.readouterr().out
    assert "ERROR (CalledProcessError, exit code 4)" in output
    assert "secret" not in output
    assert summary.read_text().strip() == output.strip()


def test_all_pages_are_read_including_a_response_after_the_first_page(monkeypatch):
    paths = []

    def read(path):
        paths.append(path)
        return [comment(AUTHOR)] * 100 if path.endswith("&page=1") else [comment()]

    monkeypatch.setattr(expiry, "api", read)
    s = warned()
    s["comments"] += expiry.pages("repos/o/r/issues/7/comments")
    assert len(paths) == 2 and decision(s).action == "skip"


@pytest.mark.parametrize("count,returned", [(251, 250), (2, 1)])
def test_truncated_commit_history_is_not_treated_as_inactivity(
    monkeypatch, count, returned
):
    p = snapshot()["pr"] | {"commits": count}
    monkeypatch.setattr(expiry, "api", lambda path: p)
    monkeypatch.setattr(
        expiry,
        "pages",
        lambda path: [{}] * returned if path.endswith("/commits") else [],
    )
    with pytest.raises(ValueError, match="250-commit|incomplete"):
        expiry.read_snapshot("owner/repo", 7)


def test_snapshot_rejects_a_pr_that_changes_during_discovery(monkeypatch):
    p = snapshot()["pr"]
    reads = iter([p, p | {"head": {"sha": "changed"}}])
    monkeypatch.setattr(expiry, "api", lambda path: next(reads))
    monkeypatch.setattr(expiry, "pages", lambda path: [])
    with pytest.raises(ValueError, match="changed while reading"):
        expiry.read_snapshot("owner/repo", 7)


def test_writer_token_is_used_only_for_writes_and_payload_is_stdin(monkeypatch):
    calls = []
    monkeypatch.setenv("GH_TOKEN", "reader")
    monkeypatch.setenv("GH_ASSIGNMENT_TOKEN", "writer")

    def run(command, **kwargs):
        calls.append((command, kwargs))
        return subprocess.CompletedProcess(command, 0, stdout="{}")

    monkeypatch.setattr(expiry.subprocess, "run", run)
    expiry.gh("api", "repos/o/r/pulls/7")
    expiry.gh(
        "api",
        "repos/o/r/issues/7/comments",
        write=True,
        payload={"body": "literal `text`\nnext line"},
    )
    assert calls[0][1]["env"]["GH_TOKEN"] == "reader"
    assert calls[1][1]["env"]["GH_TOKEN"] == "writer"
    assert all("GH_ASSIGNMENT_TOKEN" not in kwargs["env"] for _, kwargs in calls)
    assert calls[1][0][-2:] == ["--input", "-"]
    assert json.loads(calls[1][1]["input"])["body"] == "literal `text`\nnext line"
    monkeypatch.delenv("GH_ASSIGNMENT_TOKEN")
    with pytest.raises(ValueError, match="require"):
        expiry.gh("api", "repos/o/r/issues/7/assignees", write=True)


def test_live_mode_requires_a_writer_and_invalid_arguments_fail(monkeypatch):
    monkeypatch.delenv("GH_ASSIGNMENT_TOKEN", raising=False)
    with pytest.raises(SystemExit):
        expiry.main(["--repo", "owner/repo"])
    with pytest.raises(SystemExit):
        expiry.main(["--repo", "invalid", "--dry-run"])
    with pytest.raises(SystemExit):
        expiry.main(["--repo", "owner/repo", "--dry-run", "--max-actions", "-1"])
