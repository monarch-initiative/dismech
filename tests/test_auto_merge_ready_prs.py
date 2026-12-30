"""Tests for the deterministic auto-merge predicate used by pr-shepherd.

The predicate decides whether a PR is squash-merged without human review, so
every criterion gets an explicit negative test: a bug that loosens the
predicate merges someone's unfinished work.
"""

import argparse
import importlib.util
import json
import subprocess
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

_SPEC = importlib.util.spec_from_file_location(
    "auto_merge_ready_prs",
    Path(__file__).resolve().parents[1] / "scripts" / "auto_merge_ready_prs.py",
)
auto_merge = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = auto_merge
_SPEC.loader.exec_module(auto_merge)

NOW = datetime(2026, 8, 5, 12, 0, 0, tzinfo=UTC)


def is_list_call(args):
    """Whether a gh call is the bulk listing of open PRs."""
    return f"query={auto_merge.OPEN_PRS_QUERY}" in args


def list_payload(*pages):
    """What `gh api graphql --paginate --slurp` returns for the listing."""
    return json.dumps(
        [
            {
                "data": {
                    "repository": {
                        "pullRequests": {
                            "nodes": [
                                {
                                    **pr,
                                    "assignees": {"nodes": pr["assignees"]},
                                    "labels": {"nodes": pr.get("labels", [])},
                                }
                                for pr in page
                            ]
                        }
                    }
                }
            }
            for page in pages
        ]
    )


def make_pr(**overrides):
    """A PR payload that satisfies every criterion; override to break one."""
    pr = {
        "number": 100,
        "title": "feat: Add Example Disease",
        "state": "OPEN",
        "isDraft": False,
        "baseRefName": "main",
        "headRefName": "claude/curate-example",
        "headRefOid": "head123",
        "baseRefOid": "base123",
        "assignees": [],
        "reviewDecision": "APPROVED",
        "mergeable": "MERGEABLE",
        "mergeStateStatus": "CLEAN",
        "createdAt": (NOW - timedelta(days=5)).isoformat().replace("+00:00", "Z"),
        "statusCheckRollup": [
            {"name": "test (3.13)", "status": "COMPLETED", "conclusion": "SUCCESS"},
            {"name": "claude-review", "status": "COMPLETED", "conclusion": "SUCCESS"},
        ],
    }
    pr.update(overrides)
    return pr


def decide(pr, **kwargs):
    kwargs.setdefault("now", NOW)
    kwargs.setdefault("min_age_days", 3)
    kwargs.setdefault("base_branch", "main")
    return auto_merge.evaluate(pr, **kwargs)


# --- the happy path -------------------------------------------------------


def test_fully_ready_pr_is_eligible():
    assert decide(make_pr()).eligible


def test_human_authored_pr_is_eligible():
    """Authorship is deliberately not a criterion (see the workflow step)."""
    assert decide(make_pr(headRefName="ci/some-fix")).eligible


def test_weekly_compliance_pr_uses_the_common_controller():
    pr = make_pr(
        headRefName="weekly-compliance-2026-08",
        isDraft=True,
        mergeStateStatus="DRAFT",
    )
    assert decide(pr).eligible


def test_skipped_and_neutral_checks_do_not_block():
    pr = make_pr(
        statusCheckRollup=[
            {"name": "test (3.13)", "status": "COMPLETED", "conclusion": "SUCCESS"},
            {"name": "claude", "status": "COMPLETED", "conclusion": "SKIPPED"},
            {"name": "optional", "status": "COMPLETED", "conclusion": "NEUTRAL"},
        ]
    )
    assert decide(pr).eligible


def test_legacy_status_contexts_are_understood():
    pr = make_pr(statusCheckRollup=[{"context": "ci/legacy", "state": "SUCCESS"}])
    assert decide(pr).eligible


def test_typename_discriminates_rollup_entries():
    """gh tags each rollup entry; prefer that over guessing from shape."""
    pr = make_pr(
        statusCheckRollup=[
            {
                "__typename": "CheckRun",
                "name": "test (3.13)",
                "status": "COMPLETED",
                "conclusion": "SUCCESS",
            },
            {"__typename": "StatusContext", "context": "ci/legacy", "state": "SUCCESS"},
        ]
    )
    assert decide(pr).eligible


def test_typename_wins_over_shape():
    """A StatusContext that also carries a `status` key must still be read as a
    StatusContext — this is the failure mode `__typename` guards against."""
    decision = auto_merge.check_rollup_decision(
        [
            {
                "__typename": "StatusContext",
                "context": "ci/legacy",
                "state": "FAILURE",
                "status": "COMPLETED",
            }
        ]
    )
    assert not decision.eligible
    assert "ci/legacy=failure" in decision.reason


# --- one test per blocking criterion --------------------------------------


@pytest.mark.parametrize(
    "overrides,expected",
    [
        ({"state": "CLOSED"}, "not open"),
        ({"baseRefName": "some-feature"}, "base branch"),
        ({"assignees": [{"login": "cmungall"}]}, "assigned to human(s): cmungall"),
        ({"reviewDecision": "CHANGES_REQUESTED"}, "not approved"),
        ({"reviewDecision": "REVIEW_REQUIRED"}, "not approved"),
        ({"reviewDecision": None}, "not approved"),
        ({"mergeable": "CONFLICTING"}, "merge conflicts"),
        ({"mergeable": "UNKNOWN"}, "mergeability is unknown"),
        ({"mergeStateStatus": "BLOCKED"}, "not clean"),
        ({"mergeStateStatus": "BEHIND"}, "not clean"),
        ({"mergeStateStatus": "DIRTY"}, "not clean"),
        ({"mergeStateStatus": "UNSTABLE"}, "not clean"),
    ],
)
def test_blocking_criteria(overrides, expected):
    decision = decide(make_pr(**overrides))
    assert not decision.eligible
    assert expected in decision.reason


def test_draft_is_included_by_repository_policy():
    pr = make_pr(isDraft=True, mergeStateStatus="DRAFT")
    assert decide(pr).eligible


def test_draft_can_be_rejected_during_post_transition_verification():
    decision = decide(make_pr(isDraft=True), include_drafts=False)
    assert not decision.eligible
    assert decision.reason == "draft"


def test_draft_blocked_merge_state_is_accepted_only_for_preflight():
    pr = make_pr(isDraft=True, mergeStateStatus="BLOCKED")
    assert decide(pr).eligible
    assert not decide(pr, include_drafts=False).eligible


def test_auto_lane_pr_uses_the_common_controller():
    assert decide(make_pr(headRefName="auto/generate-pages")).eligible


@pytest.mark.parametrize(
    "login",
    ["dragon-ai-agent", "github-actions[bot]", "ai4c-agent", "AI4C-AGENT[bot]"],
)
def test_machine_assignee_does_not_hold_pr(login):
    assert decide(make_pr(assignees=[{"login": login}])).eligible


def test_machine_and_human_assignee_still_holds_pr():
    decision = decide(
        make_pr(
            assignees=[
                {"login": "dragon-ai-agent"},
                {"login": "cmungall"},
            ]
        )
    )
    assert not decision.eligible
    assert decision.reason == "assigned to human(s): cmungall"


def test_missing_assignee_login_fails_closed_as_human():
    assert not decide(make_pr(assignees=[{}])).eligible


def test_pr_younger_than_three_days_is_skipped():
    pr = make_pr(
        createdAt=(NOW - timedelta(days=2, hours=23)).isoformat().replace("+00:00", "Z")
    )
    decision = decide(pr)
    assert not decision.eligible
    assert "<3d" in decision.reason
    # Tagged so the near-miss report can drop it: it needs no human attention.
    assert decision.code == auto_merge.TOO_YOUNG


def test_only_the_age_criterion_is_tagged_too_young():
    """Guards the report filter: nothing else may be silently suppressed."""
    for overrides in (
        {"assignees": [{"login": "cmungall"}]},
        {"reviewDecision": "CHANGES_REQUESTED"},
        {"mergeable": "CONFLICTING"},
        {"mergeStateStatus": "BLOCKED"},
        {"statusCheckRollup": []},
    ):
        assert decide(make_pr(**overrides)).code != auto_merge.TOO_YOUNG


def test_pr_just_over_three_days_is_eligible():
    pr = make_pr(
        createdAt=(NOW - timedelta(days=3, minutes=1))
        .isoformat()
        .replace("+00:00", "Z")
    )
    assert decide(pr).eligible


@pytest.mark.parametrize("value,expected", [("0", 0), ("3", 3), ("14", 14)])
def test_non_negative_int_accepts_valid_thresholds(value, expected):
    assert auto_merge.non_negative_int(value) == expected


@pytest.mark.parametrize("value", ["-1", "-3"])
def test_non_negative_int_rejects_negatives(value):
    """A negative threshold makes every PR pass the age check — i.e. silently
    merges regardless of age. Settable from a workflow input, so it must fail
    loudly rather than widen the merge criteria."""
    with pytest.raises(argparse.ArgumentTypeError, match="zero or positive"):
        auto_merge.non_negative_int(value)


def test_listing_reads_every_page_in_small_requests(monkeypatch):
    calls = []

    def fake_gh(args):
        calls.append(args)
        return list_payload(
            [make_pr(number=2, assignees=[{"login": "cmungall"}])],
            [make_pr(number=1, labels=[{"name": "infra"}])],
        )

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    prs = auto_merge.list_open_prs("o/r", "main")

    assert [pr["number"] for pr in prs] == [2, 1]
    # The shape `evaluate` reads, as `gh pr view --json` returns it.
    assert prs[0]["assignees"] == [{"login": "cmungall"}]
    assert prs[1]["labels"] == [{"name": "infra"}]
    (call,) = calls
    assert "--paginate" in call
    assert "owner=o" in call and "name=r" in call and "base=main" in call
    # `gh pr list` asks for 100 per request, which GitHub ended early (#23909).
    assert f"pageSize={auto_merge.LIST_PAGE_SIZE}" in call
    assert auto_merge.LIST_PAGE_SIZE <= 25


def test_gh_failure_prints_stderr_and_raises(monkeypatch, capsys):
    monkeypatch.setattr(
        auto_merge.subprocess,
        "run",
        lambda args, **_: subprocess.CompletedProcess(
            args, 1, stdout="", stderr="HTTP 502: Bad Gateway"
        ),
    )
    with pytest.raises(subprocess.CalledProcessError) as raised:
        auto_merge._gh(["pr", "view", "1"])
    assert raised.value.stderr == "HTTP 502: Bad Gateway"
    assert "HTTP 502: Bad Gateway" in capsys.readouterr().err


@pytest.mark.parametrize("value", ["", "three", "3.5", "1e3"])
def test_non_negative_int_rejects_non_integers(value):
    with pytest.raises(ValueError):
        auto_merge.non_negative_int(value)


def test_zero_threshold_merges_a_brand_new_pr():
    """0 is explicitly allowed: it means 'no age requirement'."""
    pr = make_pr(
        createdAt=(NOW - timedelta(minutes=1)).isoformat().replace("+00:00", "Z")
    )
    assert not decide(pr).eligible
    assert decide(pr, min_age_days=0).eligible


def test_min_age_days_is_configurable():
    pr = make_pr(createdAt=(NOW - timedelta(days=4)).isoformat().replace("+00:00", "Z"))
    assert decide(pr).eligible
    assert not decide(pr, min_age_days=7).eligible


# --- check rollup ---------------------------------------------------------


@pytest.mark.parametrize(
    "rollup,expected",
    [
        (None, "no status checks"),
        ([], "no status checks"),
        (
            [{"name": "test (3.13)", "status": "COMPLETED", "conclusion": "FAILURE"}],
            "checks not passing: test (3.13)=failure",
        ),
        (
            [{"name": "build", "status": "COMPLETED", "conclusion": "CANCELLED"}],
            "checks not passing",
        ),
        (
            [{"name": "build", "status": "COMPLETED", "conclusion": "TIMED_OUT"}],
            "checks not passing",
        ),
        (
            [
                {"name": "ok", "status": "COMPLETED", "conclusion": "SUCCESS"},
                {"name": "slow", "status": "IN_PROGRESS", "conclusion": None},
            ],
            "checks still running: slow",
        ),
        (
            [{"name": "queued", "status": "QUEUED", "conclusion": None}],
            "checks still running",
        ),
        ([{"context": "ci/legacy", "state": "FAILURE"}], "checks not passing"),
        ([{"context": "ci/legacy", "state": "PENDING"}], "checks still running"),
        (
            [{"name": "claude", "status": "COMPLETED", "conclusion": "SKIPPED"}],
            "no successful check",
        ),
    ],
)
def test_rollup_blocks_merge(rollup, expected):
    decision = decide(make_pr(statusCheckRollup=rollup))
    assert not decision.eligible
    assert expected in decision.reason


def test_failure_is_reported_ahead_of_pending():
    """A failing check is the actionable signal even when others still run."""
    decision = auto_merge.check_rollup_decision(
        [
            {"name": "slow", "status": "IN_PROGRESS", "conclusion": None},
            {"name": "test (3.13)", "status": "COMPLETED", "conclusion": "FAILURE"},
        ]
    )
    assert not decision.eligible
    assert "not passing" in decision.reason


def test_list_stage_defers_check_evaluation():
    """The cheap list scan has no rollup; it must not reject on that alone."""
    pr = make_pr()
    del pr["statusCheckRollup"]
    assert not decide(pr).eligible
    assert decide(pr, final=False).eligible


def test_list_stage_defers_unresolved_mergeability():
    """GitHub reports UNKNOWN mergeability in bulk lists and only computes it
    when a single PR is queried, so the list stage must not reject on it —
    otherwise no PR is ever promoted to the per-PR check that resolves it."""
    pr = make_pr(mergeable="UNKNOWN", mergeStateStatus="UNKNOWN")
    assert decide(pr, final=False).eligible
    assert not decide(pr).eligible


def test_list_stage_still_rejects_known_conflicts():
    """A conflict IS reported reliably in bulk, so don't waste a per-PR call."""
    assert not decide(make_pr(mergeable="CONFLICTING"), final=False).eligible


@pytest.mark.parametrize(
    "overrides",
    [
        {"assignees": [{"login": "cmungall"}]},
        {"reviewDecision": "CHANGES_REQUESTED"},
        {"baseRefName": "some-feature"},
        {"createdAt": (NOW - timedelta(hours=4)).isoformat().replace("+00:00", "Z")},
    ],
)
def test_list_stage_rejects_criteria_it_can_answer(overrides):
    assert not decide(make_pr(**overrides), final=False).eligible


# --- benign vs real merge failures ----------------------------------------

# Verbatim stderr from `gh pr merge --squash --match-head-commit <wrong sha>`
# against a blocked PR (gh 2.x). The shape is what matters: the actionable
# sentence is FIRST and two hint lines follow, so anything that classifies or
# reports on the last line reads the advice instead of the diagnosis.
GH_REFUSAL_STDERR = (
    "X Pull request monarch-initiative/dismech#8018 is not mergeable: "
    "the base branch policy prohibits the merge.\n"
    "To have the pull request merged after all the requirements have been met, "
    "add the `--auto` flag.\n"
    "To use administrator privileges to immediately merge the pull request, "
    "add the `--admin` flag.\n"
)


def test_real_gh_refusal_is_classified_benign():
    """Regression: classifying on the last line saw only the `--admin` hint,
    so this race was reported as a hard failure and turned the workflow red."""
    assert auto_merge.is_benign_merge_failure(GH_REFUSAL_STDERR)
    # The old last-line-only behaviour, pinned so it cannot silently return.
    assert not auto_merge.is_benign_merge_failure(GH_REFUSAL_STDERR.splitlines()[-1])


def test_real_gh_refusal_reports_the_diagnosis_not_the_hint():
    exc = subprocess.CalledProcessError(1, "gh", stderr=GH_REFUSAL_STDERR)
    reported = auto_merge._gh_error(exc)
    assert reported.startswith("Pull request")
    assert "is not mergeable" in reported
    assert "--admin" not in reported


def test_gh_error_strips_status_markers():
    exc = subprocess.CalledProcessError(1, "gh", stderr="! something happened\n")
    assert auto_merge._gh_error(exc) == "something happened"


def test_discovery_subprocesses_cannot_inherit_the_writer_token(monkeypatch):
    environments = []

    def fake_run(args, **kwargs):
        environments.append(kwargs["env"])
        return subprocess.CompletedProcess(args, 0, stdout="", stderr="")

    monkeypatch.setenv("GH_TOKEN", "reader")
    monkeypatch.setenv("GH_MERGE_TOKEN", "writer")
    monkeypatch.setattr(auto_merge.subprocess, "run", fake_run)
    auto_merge._gh(["pr", "list"])
    auto_merge._gh(["pr", "merge"], token="writer")
    assert environments[0]["GH_TOKEN"] == "reader"
    assert "GH_MERGE_TOKEN" not in environments[0]
    assert environments[1]["GH_TOKEN"] == "writer"
    assert "GH_MERGE_TOKEN" not in environments[1]


def test_gh_error_strips_a_prefix_not_a_character_set():
    """`lstrip("X!  ")` would eat the leading `X` *and* `-` here."""
    exc = subprocess.CalledProcessError(1, "gh", stderr="X-Ratelimit is 0\n")
    assert auto_merge._gh_error(exc) == "X-Ratelimit is 0"


def test_gh_upgrade_banner_is_not_reported_as_the_failure():
    """gh appends its release banner to stderr last, so a last-line rule would
    report a version notice as the reason the merge failed."""
    exc = subprocess.CalledProcessError(
        1,
        "gh",
        stderr=(
            "X Pull request #42 is not mergeable: head branch was modified.\n"
            "\n"
            "A new release of gh is available: 2.40.0 → 2.62.0\n"
        ),
    )
    assert "not mergeable" in auto_merge._gh_error(exc)
    assert "new release" not in auto_merge._gh_error(exc)
    assert auto_merge.is_benign_merge_failure(exc.stderr)


@pytest.mark.parametrize(
    "message",
    [
        "Head branch was modified. Review and try the merge again.",
        "Pull request #7 is already merged",
        "Pull request is not mergeable",
        "GraphQL: Base branch was modified",
    ],
)
def test_races_are_benign(message):
    assert auto_merge.is_benign_merge_failure(message)


@pytest.mark.parametrize(
    "message",
    [
        "HTTP 403: Resource not accessible by integration",
        "HTTP 502: Bad Gateway",
        "protected branch rules not met",
        "gh exited 1",
    ],
)
def test_real_errors_are_not_benign(message):
    assert not auto_merge.is_benign_merge_failure(message)


# --- end-to-end main() ----------------------------------------------------


def _run_main(
    monkeypatch,
    tmp_path,
    *,
    view,
    listed=None,
    extra_args=(),
    queue_payload=None,
    ejection_payload=None,
    files_payloads=None,
):
    """Drive main() against a stubbed gh, returning (exit code, gh calls)."""
    if listed is None:
        listed = [make_pr(number=42, mergeable="MERGEABLE")]
    views = view if isinstance(view, list) else [view]
    view_index = 0
    calls = []

    def fake_gh(args, *, token=None):
        nonlocal view_index
        calls.append(args)
        if is_list_call(args):
            return list_payload(listed)
        if args[:2] == ["pr", "view"]:
            payload = views[min(view_index, len(views) - 1)]
            view_index += 1
            return json.dumps(payload)
        if args[:1] == ["api"] and args[1:2] and "/pulls/" in args[1]:
            number = int(args[1].rsplit("/pulls/", 1)[1].split("/")[0])
            return (files_payloads or {}).get(number, "")
        if args[:2] == ["api", "graphql"] and any(
            "pullRequest(number:" in a for a in args
        ):
            return ejection_payload or json.dumps(
                {
                    "data": {
                        "repository": {
                            "pullRequest": {
                                "commits": {
                                    "nodes": [
                                        {
                                            "commit": {
                                                "committedDate": "2026-09-04T00:00:00Z"
                                            }
                                        }
                                    ]
                                },
                                "timelineItems": {"nodes": []},
                            }
                        }
                    }
                }
            )
        if args[:2] == ["api", "graphql"]:
            # No queue by default, so existing tests keep the direct-merge path.
            return queue_payload or json.dumps(
                {"data": {"repository": {"mergeQueue": None}}}
            )
        return ""

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    monkeypatch.setattr(auto_merge.time, "sleep", lambda _: None)
    monkeypatch.setenv("GH_MERGE_TOKEN", "writer-token")
    code = auto_merge.main(
        [
            "--repo",
            "o/r",
            "--summary-file",
            str(tmp_path / "summary.md"),
            *extra_args,
        ]
    )
    return code, calls


def test_main_merges_a_fully_ready_pr(monkeypatch, tmp_path):
    view = make_pr(number=42, headRefOid="cafe1234")
    code, calls = _run_main(monkeypatch, tmp_path, view=view)
    merges = [c for c in calls if c[:2] == ["pr", "merge"]]
    assert code == 0
    assert len(merges) == 1
    assert "cafe1234" in merges[0]


def test_specific_pr_never_falls_back_to_a_global_scan(monkeypatch, tmp_path):
    target = make_pr(number=99, headRefOid="head99")
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=target,
        listed=[make_pr(number=42)],
        extra_args=["--specific-pr", "99"],
    )
    assert code == 0
    assert not [call for call in calls if is_list_call(call)]
    merges = [call for call in calls if call[:2] == ["pr", "merge"]]
    assert len(merges) == 1
    assert merges[0][2] == "99"


def test_specific_pr_reports_why_an_unapproved_target_was_skipped(
    monkeypatch, tmp_path
):
    target = make_pr(
        number=99,
        headRefOid="head99",
        reviewDecision="REVIEW_REQUIRED",
    )
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=target,
        listed=[make_pr(number=42)],
        extra_args=["--specific-pr", "99"],
    )
    assert code == 0
    assert not [call for call in calls if is_list_call(call)]
    assert not [call for call in calls if call[:2] == ["pr", "merge"]]
    summary = (tmp_path / "summary.md").read_text()
    assert "#99 — review decision is review_required, not approved" in summary


def test_main_does_not_merge_when_only_the_per_pr_view_disqualifies(
    monkeypatch, tmp_path
):
    """The list payload looks ready but the fresh view is BLOCKED. If the
    second loop ever regressed to `final=False`, this PR would be merged on
    stale data — that is the bug this test exists to catch."""
    view = make_pr(number=42, mergeStateStatus="BLOCKED")
    code, calls = _run_main(monkeypatch, tmp_path, view=view)
    assert code == 0
    assert not [c for c in calls if c[:2] == ["pr", "merge"]]


def test_main_does_not_merge_when_checks_fail(monkeypatch, tmp_path):
    view = make_pr(
        number=42,
        statusCheckRollup=[
            {"name": "test (3.13)", "status": "COMPLETED", "conclusion": "FAILURE"}
        ],
    )
    code, calls = _run_main(monkeypatch, tmp_path, view=view)
    assert code == 0
    assert not [c for c in calls if c[:2] == ["pr", "merge"]]


def test_final_pr_read_catches_a_hold_added_after_health(monkeypatch, tmp_path):
    before = make_pr(number=42, headRefOid="cafe1234")
    after = make_pr(
        number=42,
        headRefOid="cafe1234",
        assignees=[{"login": "cmungall"}],
    )
    code, calls = _run_main(monkeypatch, tmp_path, view=[before, after])
    assert code == 0
    assert len([c for c in calls if c[:2] == ["pr", "view"]]) == 2
    assert not [c for c in calls if c[:2] == ["pr", "merge"]]


def test_main_dry_run_merges_nothing(monkeypatch, tmp_path):
    view = make_pr(number=42, headRefOid="cafe1234")
    code, calls = _run_main(monkeypatch, tmp_path, view=view, extra_args=["--dry-run"])
    assert code == 0
    assert not [c for c in calls if c[:2] == ["pr", "merge"]]
    assert "Would merge 1" in (tmp_path / "summary.md").read_text()


def test_direct_mode_dry_run_reports_only_the_one_merge_a_real_run_would_attempt(
    monkeypatch, tmp_path
):
    listed = [make_pr(number=41), make_pr(number=42)]
    view = make_pr(number=41, headRefOid="head41")
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=view,
        listed=listed,
        extra_args=["--dry-run"],
    )
    assert code == 0
    assert len([c for c in calls if c[:2] == ["pr", "view"]]) == 2
    summary = (tmp_path / "summary.md").read_text()
    assert "Would merge 1" in summary
    assert "#41" in summary
    assert "#42" not in summary


def test_main_promotes_reverifies_and_merges_an_approved_draft(monkeypatch, tmp_path):
    listed = [
        make_pr(
            number=42,
            isDraft=True,
            mergeable="MERGEABLE",
            mergeStateStatus="DRAFT",
        )
    ]
    before = make_pr(
        number=42,
        isDraft=True,
        mergeStateStatus="DRAFT",
        headRefOid="cafe1234",
    )
    after = make_pr(number=42, isDraft=False, headRefOid="cafe1234")
    code, calls = _run_main(monkeypatch, tmp_path, view=[before, after], listed=listed)
    assert code == 0
    ready_calls = [c for c in calls if c[:2] == ["pr", "ready"]]
    assert len(ready_calls) == 1
    assert "--undo" not in ready_calls[0]
    assert len([c for c in calls if c[:2] == ["pr", "view"]]) == 2
    assert len([c for c in calls if c[:2] == ["pr", "merge"]]) == 1


def test_main_retries_a_stale_draft_read_after_marking_ready(monkeypatch, tmp_path):
    listed = [
        make_pr(
            number=42,
            isDraft=True,
            mergeable="MERGEABLE",
            mergeStateStatus="DRAFT",
        )
    ]
    before = make_pr(
        number=42,
        isDraft=True,
        mergeStateStatus="DRAFT",
        headRefOid="cafe1234",
    )
    lagging = make_pr(
        number=42,
        isDraft=True,
        mergeStateStatus="DRAFT",
        headRefOid="cafe1234",
    )
    after = make_pr(number=42, isDraft=False, headRefOid="cafe1234")
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=[before, lagging, after],
        listed=listed,
    )
    assert code == 0
    ready_calls = [c for c in calls if c[:2] == ["pr", "ready"]]
    assert len(ready_calls) == 1
    assert len([c for c in calls if c[:2] == ["pr", "view"]]) == 3
    assert len([c for c in calls if c[:2] == ["pr", "merge"]]) == 1


def test_draft_dry_run_reports_transition_without_mutating(monkeypatch, tmp_path):
    draft = make_pr(
        number=42,
        isDraft=True,
        mergeStateStatus="DRAFT",
        headRefOid="cafe1234",
    )
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=draft,
        listed=[draft],
        extra_args=["--dry-run"],
    )
    assert code == 0
    assert not [c for c in calls if c[:2] == ["pr", "ready"]]
    assert not [c for c in calls if c[:2] == ["pr", "merge"]]
    assert "mark ready and merge" in (tmp_path / "summary.md").read_text().lower()


def test_failed_post_ready_guard_restores_draft(monkeypatch, tmp_path):
    listed = [
        make_pr(
            number=42,
            isDraft=True,
            mergeable="MERGEABLE",
            mergeStateStatus="DRAFT",
        )
    ]
    before = make_pr(
        number=42,
        isDraft=True,
        mergeStateStatus="DRAFT",
        headRefOid="cafe1234",
    )
    after = make_pr(
        number=42,
        isDraft=False,
        assignees=[{"login": "cmungall"}],
        headRefOid="cafe1234",
    )
    code, calls = _run_main(monkeypatch, tmp_path, view=[before, after], listed=listed)
    assert code == 0
    assert not [c for c in calls if c[:2] == ["pr", "merge"]]
    ready_calls = [c for c in calls if c[:2] == ["pr", "ready"]]
    assert len(ready_calls) == 2
    assert "--undo" in ready_calls[-1]


def _run_draft_controller(
    monkeypatch,
    tmp_path,
    *,
    final=None,
    ready_error=None,
    merge_error=None,
):
    """Exercise draft transitions with policy reads stubbed above the gh layer."""
    initial = make_pr(
        number=42,
        isDraft=True,
        mergeStateStatus="DRAFT",
        headRefOid="cafe1234",
    )
    final = final or make_pr(number=42, isDraft=False, headRefOid="cafe1234")
    views = iter([initial, final])
    calls = []

    monkeypatch.setattr(auto_merge, "list_open_prs", lambda *_: [initial])
    monkeypatch.setattr(auto_merge, "view_pr", lambda *_, **__: next(views))

    def mark_ready(*_):
        calls.append("ready")
        if ready_error:
            raise ready_error

    def mark_draft(*_):
        calls.append("draft")

    def merge(*_):
        calls.append("merge")
        if merge_error:
            raise merge_error

    monkeypatch.setattr(auto_merge, "mark_pr_ready", mark_ready)
    monkeypatch.setattr(auto_merge, "mark_pr_draft", mark_draft)
    monkeypatch.setattr(auto_merge, "merge_pr", merge)
    monkeypatch.setenv("GH_MERGE_TOKEN", "writer-token")
    code = auto_merge.main(
        ["--repo", "o/r", "--summary-file", str(tmp_path / "draft-summary.md")]
    )
    return code, calls


def test_failed_ready_transition_does_not_arm_rollback(monkeypatch, tmp_path):
    error = subprocess.CalledProcessError(1, "gh", stderr="transition rejected")
    code, calls = _run_draft_controller(monkeypatch, tmp_path, ready_error=error)
    assert code == 1
    assert calls == ["ready"]


@pytest.mark.parametrize(
    "message,expect_rollback",
    [
        ("HTTP 403: Resource not accessible by integration", True),
        ("Head branch was modified", True),
        ("No commits between main and branch", True),
        ("Pull request #42 is already merged", False),
        ("Pull request is closed", False),
    ],
)
def test_post_ready_merge_failures_restore_draft_unless_pr_is_gone(
    monkeypatch, tmp_path, message, expect_rollback
):
    error = subprocess.CalledProcessError(1, "gh", stderr=message)
    code, calls = _run_draft_controller(monkeypatch, tmp_path, merge_error=error)
    assert ("draft" in calls) is expect_rollback
    assert code == (1 if message.startswith("HTTP 403") else 0)


def test_ready_transition_still_draft_after_retry_budget_is_rolled_back(
    monkeypatch, tmp_path
):
    still_draft = make_pr(
        number=42,
        isDraft=True,
        mergeStateStatus="DRAFT",
        headRefOid="cafe1234",
    )
    code, calls = _run_draft_controller(monkeypatch, tmp_path, final=still_draft)
    assert code == 0
    assert calls == ["ready", "draft"]


def test_behind_draft_is_promoted_and_merged(monkeypatch, tmp_path):
    behind = make_pr(
        number=42,
        isDraft=True,
        mergeStateStatus="DRAFT",
        headRefOid="cafe1234",
        baseRefOid="base123",
    )
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=[behind, make_pr(number=42, headRefOid="cafe1234")],
        listed=[behind],
    )
    assert code == 0
    assert [call for call in calls if call[:2] == ["pr", "ready"]]
    assert [call for call in calls if call[:2] == ["pr", "merge"]]


def test_main_list_call_does_not_request_merge_state_status(monkeypatch, tmp_path):
    """Requesting mergeStateStatus for every open PR intermittently 502s and
    the list stage never reads it."""
    _, calls = _run_main(monkeypatch, tmp_path, view=make_pr(number=42))
    assert any(is_list_call(c) for c in calls)
    assert "mergeStateStatus" not in auto_merge.OPEN_PRS_QUERY
    assert "mergeStateStatus" in auto_merge.VIEW_FIELDS


def test_main_reports_a_race_as_skipped_not_failed(monkeypatch, tmp_path):
    """A benign race must not turn the six-times-daily workflow red."""

    def fake_gh(args, *, token=None):
        if is_list_call(args):
            return list_payload([make_pr(number=42)])
        if args[:2] == ["pr", "view"]:
            return json.dumps(make_pr(number=42, headRefOid="cafe1234"))
        if args[:2] == ["pr", "merge"]:
            raise subprocess.CalledProcessError(1, "gh", stderr=GH_REFUSAL_STDERR)
        return ""

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    monkeypatch.setenv("GH_MERGE_TOKEN", "writer-token")
    code = auto_merge.main(["--repo", "o/r", "--summary-file", str(tmp_path / "s.md")])
    summary = (tmp_path / "s.md").read_text()
    assert code == 0
    assert "Failed to merge" not in summary
    # ...and the skip line states the diagnosis rather than suggesting --admin.
    assert "is not mergeable" in summary
    assert "--admin" not in summary


def test_main_exits_nonzero_on_a_genuine_merge_error(monkeypatch, tmp_path):
    def fake_gh(args, *, token=None):
        if is_list_call(args):
            return list_payload([make_pr(number=42)])
        if args[:2] == ["pr", "view"]:
            return json.dumps(make_pr(number=42, headRefOid="cafe1234"))
        if args[:2] == ["pr", "merge"]:
            raise subprocess.CalledProcessError(
                1, "gh", stderr="HTTP 403: Resource not accessible by integration"
            )
        return ""

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    monkeypatch.setenv("GH_MERGE_TOKEN", "writer-token")
    code = auto_merge.main(["--repo", "o/r", "--summary-file", str(tmp_path / "s.md")])
    assert code == 1
    assert "Failed 1" in (tmp_path / "s.md").read_text()


def test_execute_merges_at_most_one(monkeypatch, tmp_path):
    listed = [make_pr(number=41), make_pr(number=42)]
    calls = []

    def fake_gh(args, *, token=None):
        calls.append(args)
        if is_list_call(args):
            return list_payload(listed)
        if args[:2] == ["pr", "view"]:
            number = int(args[2])
            return json.dumps(make_pr(number=number, headRefOid=f"head{number}"))
        return ""

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    monkeypatch.setenv("GH_MERGE_TOKEN", "writer-token")
    code = auto_merge.main(["--repo", "o/r", "--summary-file", str(tmp_path / "s.md")])
    assert code == 0
    merges = [c for c in calls if c[:2] == ["pr", "merge"]]
    assert len(merges) == 1
    assert len([c for c in calls if c[:2] == ["pr", "view"]]) == 2


def test_queue_mode_enqueues_every_candidate(monkeypatch, tmp_path):
    listed = [make_pr(number=41), make_pr(number=42)]
    views = [
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=42, headRefOid="head42"),
        make_pr(number=42, headRefOid="head42"),
    ]
    queue_payload = json.dumps(
        {
            "data": {
                "repository": {
                    "mergeQueue": {
                        "id": "MQ_x",
                        "entries": {"totalCount": 0, "nodes": []},
                    }
                }
            }
        }
    )
    code, calls = _run_main(
        monkeypatch, tmp_path, view=views, listed=listed, queue_payload=queue_payload
    )
    assert code == 0
    assert [int(c[2]) for c in calls if c[:2] == ["pr", "merge"]] == [41, 42]
    assert "Added to the merge queue 2" in (tmp_path / "summary.md").read_text()


def test_queue_mode_dry_run_walks_the_full_candidate_set(monkeypatch, tmp_path):
    listed = [make_pr(number=41), make_pr(number=42)]
    views = [
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=42, headRefOid="head42"),
        make_pr(number=42, headRefOid="head42"),
    ]
    queue_payload = json.dumps(
        {
            "data": {
                "repository": {
                    "mergeQueue": {
                        "id": "MQ_x",
                        "entries": {"totalCount": 0, "nodes": []},
                    }
                }
            }
        }
    )
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=views,
        listed=listed,
        extra_args=["--dry-run"],
        queue_payload=queue_payload,
    )
    assert code == 0
    assert not [c for c in calls if c[:2] == ["pr", "merge"]]
    summary = (tmp_path / "summary.md").read_text()
    assert "Would add to the merge queue 2" in summary
    assert "#41" in summary and "#42" in summary
    assert "Would merge 2" not in summary


def test_queue_mode_budget_reports_unprocessed_candidates(monkeypatch, tmp_path):
    listed = [make_pr(number=number) for number in (41, 42, 43)]
    views = [
        make_pr(number=number, headRefOid=f"head{number}")
        for number in (41, 41, 42, 42)
    ]
    queue_payload = json.dumps(
        {
            "data": {
                "repository": {
                    "mergeQueue": {
                        "id": "MQ_x",
                        "entries": {"totalCount": 0, "nodes": []},
                    }
                }
            }
        }
    )
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=views,
        listed=listed,
        extra_args=["--max-enqueue-per-run", "2"],
        queue_payload=queue_payload,
    )
    assert code == 0
    assert [int(c[2]) for c in calls if c[:2] == ["pr", "merge"]] == [41, 42]
    summary = (tmp_path / "summary.md").read_text()
    assert "Unprocessed candidates 1" in summary
    assert "#43 — not re-verified: enqueue-attempt budget of 2 reached" in summary


def test_queue_mode_continues_after_an_enqueue_failure(monkeypatch, tmp_path):
    listed = [make_pr(number=41), make_pr(number=42)]
    views = [
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=42, headRefOid="head42"),
        make_pr(number=42, headRefOid="head42"),
    ]
    acted_on = []

    def fake_merge(repo, number, days, head, token, queued=False):
        acted_on.append(number)
        if number == 41:
            raise subprocess.CalledProcessError(1, "gh", stderr="HTTP 502")
        return queued

    monkeypatch.setattr(auto_merge, "merge_pr", fake_merge)
    queue_payload = json.dumps(
        {
            "data": {
                "repository": {
                    "mergeQueue": {
                        "id": "MQ_x",
                        "entries": {"totalCount": 0, "nodes": []},
                    }
                }
            }
        }
    )
    code, _calls = _run_main(
        monkeypatch, tmp_path, view=views, listed=listed, queue_payload=queue_payload
    )
    assert code == 1
    assert acted_on == [41, 42]
    summary = (tmp_path / "summary.md").read_text()
    assert "Added to the merge queue 1" in summary
    assert "Failed 1" in summary


# --- reporting ------------------------------------------------------------


def test_summary_reports_merges_skips_and_failures():
    report = auto_merge.render_summary(
        merged=[{"number": 1, "title": "feat: A"}],
        skipped=[{"number": 2, "reason": "draft"}],
        failed=[{"number": 3, "reason": "protected branch"}],
    )
    assert "Merged 1" in report
    assert "#1 — feat: A" in report
    assert "#2 — draft" in report
    assert "Failed 1" in report


def test_summary_when_nothing_merged():
    report = auto_merge.render_summary(merged=[], skipped=[], failed=[])
    assert "Merged 0" in report


def test_dry_run_summary_never_claims_a_merge_happened():
    """A dry run writes to $GITHUB_STEP_SUMMARY too; it must not log
    'Merged 1' into a permanent audit trail when nothing was merged."""
    report = auto_merge.render_summary(
        merged=[{"number": 1, "title": "feat: A"}],
        skipped=[],
        failed=[],
        dry_run=True,
    )
    assert "Would merge 1" in report
    assert "dry run" in report
    assert "**Merged" not in report


# --- fetching -------------------------------------------------------------


def _stub_views(monkeypatch, payloads):
    """Make view_pr return each payload in turn, and count the calls."""
    calls = []

    def fake_gh(args):
        calls.append(args)
        return json.dumps(payloads[min(len(calls) - 1, len(payloads) - 1)])

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    monkeypatch.setattr(auto_merge.time, "sleep", lambda _: None)
    return calls


def test_view_pr_retries_until_mergeability_resolves(monkeypatch):
    calls = _stub_views(
        monkeypatch,
        [
            {"mergeable": "UNKNOWN", "mergeStateStatus": "UNKNOWN"},
            {"mergeable": "MERGEABLE", "mergeStateStatus": "CLEAN"},
        ],
    )
    pr = auto_merge.view_pr("o/r", 7)
    assert pr["mergeable"] == "MERGEABLE"
    assert len(calls) == 2


def test_view_pr_also_waits_on_merge_state_status(monkeypatch):
    """Both fields come from the same background computation; waiting only on
    `mergeable` skips PRs as 'merge state is unknown' for being asked early."""
    calls = _stub_views(
        monkeypatch,
        [
            {"mergeable": "MERGEABLE", "mergeStateStatus": "UNKNOWN"},
            {"mergeable": "MERGEABLE", "mergeStateStatus": "CLEAN"},
        ],
    )
    pr = auto_merge.view_pr("o/r", 7)
    assert pr["mergeStateStatus"] == "CLEAN"
    assert len(calls) == 2


def test_view_pr_can_wait_for_a_ready_transition_to_be_observable(monkeypatch):
    calls = _stub_views(
        monkeypatch,
        [
            {"isDraft": True, "mergeable": "MERGEABLE", "mergeStateStatus": "DRAFT"},
            {"isDraft": False, "mergeable": "MERGEABLE", "mergeStateStatus": "CLEAN"},
        ],
    )
    pr = auto_merge.view_pr("o/r", 7, expected_draft=False)
    assert not pr["isDraft"]
    assert len(calls) == 2


def test_view_pr_gives_up_after_the_attempt_budget(monkeypatch):
    calls = _stub_views(monkeypatch, [{"mergeable": "UNKNOWN"}])
    pr = auto_merge.view_pr("o/r", 7, attempts=3)
    assert len(calls) == 3
    # Unresolved is returned, not merged — evaluate() rejects it.
    assert not decide(make_pr(**pr)).eligible


# --- merge invocation -----------------------------------------------------


def test_merge_pins_the_verified_head_commit(monkeypatch):
    """A push landing between verification and merge must abort the merge, not
    silently merge an unreviewed commit."""
    calls = []
    monkeypatch.setattr(
        auto_merge, "_gh", lambda args, token=None: calls.append((args, token)) or ""
    )
    auto_merge.merge_pr("o/r", 7, 3, "deadbeef", "writer-token", False)
    merge_cmd, token = calls[0]
    assert "--squash" in merge_cmd
    assert merge_cmd[merge_cmd.index("--match-head-commit") + 1] == "deadbeef"
    assert token == "writer-token"


def test_merge_drops_the_strategy_flag_when_a_queue_is_in_force(monkeypatch):
    """gh only warns on a strategy flag here, but that warning would become
    the reported cause of every real failure, so drop it. The head pin must
    survive: it becomes the enqueue mutation's expectedHeadOid."""
    calls = []
    monkeypatch.setattr(
        auto_merge, "_gh", lambda args, token=None: calls.append((args, token)) or ""
    )
    auto_merge.merge_pr("o/r", 7, 3, "deadbeef", "writer-token", True)
    merge_cmd, _token = calls[0]
    assert "--squash" not in merge_cmd
    assert merge_cmd[merge_cmd.index("--match-head-commit") + 1] == "deadbeef"
    body = " ".join(calls[1][0])
    assert "merge queue" in body
    assert "Squash-merged" not in body
    assert "No further action needed" not in body


def test_queue_state_reports_active_queue_and_its_members(monkeypatch):
    payload = (
        '{"data":{"repository":{"mergeQueue":{"id":"MQ_x","entries":'
        '{"nodes":[{"pullRequest":{"number":11}},{"pullRequest":{"number":22}}]}}}}}'
    )
    monkeypatch.setattr(auto_merge, "_gh", lambda args, token=None: payload)
    state = auto_merge.read_queue_state("o/r", "main")
    assert state.active is True
    assert state.queued_pr_numbers == frozenset({11, 22})


def test_queue_state_collects_every_paginated_page(monkeypatch):
    payload = json.dumps(
        [
            {
                "data": {
                    "repository": {
                        "mergeQueue": {
                            "id": "MQ_x",
                            "entries": {
                                "totalCount": 3,
                                "pageInfo": {
                                    "hasNextPage": True,
                                    "endCursor": "cursor-1",
                                },
                                "nodes": [
                                    {"pullRequest": {"number": 11}},
                                    {"pullRequest": {"number": 22}},
                                ],
                            },
                        }
                    }
                }
            },
            {
                "data": {
                    "repository": {
                        "mergeQueue": {
                            "id": "MQ_x",
                            "entries": {
                                "totalCount": 3,
                                "pageInfo": {"hasNextPage": False, "endCursor": None},
                                "nodes": [{"pullRequest": {"number": 33}}],
                            },
                        }
                    }
                }
            },
        ]
    )
    calls = []
    monkeypatch.setattr(
        auto_merge, "_gh", lambda args, token=None: calls.append(args) or payload
    )
    state = auto_merge.read_queue_state("o/r", "main")
    assert state.queued_pr_numbers == frozenset({11, 22, 33})
    assert state.truncated == 0
    assert "--paginate" in calls[0] and "--slurp" in calls[0]


def test_queue_state_is_inactive_when_the_queue_is_paused(monkeypatch):
    """Disabling the ruleset nulls the node; that is the break-glass signal."""
    monkeypatch.setattr(
        auto_merge,
        "_gh",
        lambda args, token=None: '{"data":{"repository":{"mergeQueue":null}}}',
    )
    state = auto_merge.read_queue_state("o/r", "main")
    assert state.active is False
    assert state.queued_pr_numbers == frozenset()


def test_queue_state_failure_keeps_pre_queue_behavior(monkeypatch):
    def boom(args, token=None):
        raise subprocess.CalledProcessError(1, ["gh"], stderr="nope")

    monkeypatch.setattr(auto_merge, "_gh", boom)
    assert auto_merge.read_queue_state("o/r", "main").active is False


def test_gh_error_skips_the_queue_warning_line():
    """gh prints its queue warning first; it is not the cause of the failure."""
    exc = subprocess.CalledProcessError(
        1,
        ["gh"],
        stderr=(
            "! The merge strategy for main is set by the merge queue\n"
            "X Pull request #7 is not mergeable: the base branch was modified\n"
        ),
    )
    assert "base branch was modified" in auto_merge._gh_error(exc)
    assert "merge strategy" not in auto_merge._gh_error(exc)


def test_summary_does_not_claim_a_queued_pr_was_merged():
    body = auto_merge.render_summary(
        [{"number": 7, "title": "t", "queued": True}], [], [], dry_run=False
    )
    assert "Added to the merge queue" in body
    assert "**Merged 1:**" not in body


def test_merge_fails_closed_when_the_sha_is_unavailable(monkeypatch):
    calls = []
    monkeypatch.setattr(
        auto_merge, "_gh", lambda args, token=None: calls.append((args, token)) or ""
    )
    with pytest.raises(ValueError, match="without a verified head"):
        auto_merge.merge_pr("o/r", 7, 3, None, "writer-token")
    assert calls == []


def test_merge_requires_a_dedicated_write_token(monkeypatch):
    calls = []
    monkeypatch.setattr(
        auto_merge, "_gh", lambda args, token=None: calls.append((args, token)) or ""
    )
    with pytest.raises(ValueError, match="dedicated write token"):
        auto_merge.merge_pr("o/r", 7, 3, "abc123", "")
    assert calls == []


def test_comment_failure_does_not_mask_a_successful_merge(monkeypatch):
    """The merge already succeeded; a failed courtesy comment must not be
    reported as a failed merge (which would also invite a retry)."""

    def fake_gh(args, *, token=None):
        if args[1] == "comment":
            raise subprocess.CalledProcessError(1, "gh", stderr="rate limited")
        return ""

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    auto_merge.merge_pr("o/r", 7, 3, "abc123", "writer-token")  # must not raise


def test_merge_failure_still_propagates(monkeypatch):
    def fake_gh(args, *, token=None):
        raise subprocess.CalledProcessError(1, "gh", stderr="not mergeable")

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    with pytest.raises(subprocess.CalledProcessError):
        auto_merge.merge_pr("o/r", 7, 3, "abc123", "writer-token")


def test_gh_error_condenses_stderr():
    # First non-empty line, not last: gh puts the diagnosis first and appends
    # `--auto`/`--admin` hints (see GH_REFUSAL_STDERR).
    exc = subprocess.CalledProcessError(1, "gh", stderr="line one\nfinal line\n")
    assert auto_merge._gh_error(exc) == "line one"
    assert auto_merge._gh_error(subprocess.CalledProcessError(1, "gh", stderr="")) == (
        "gh exited 1"
    )


def test_gh_error_still_reports_a_warning_when_it_is_all_there_is():
    exc = subprocess.CalledProcessError(1, "gh", stderr="! something happened\n")
    assert auto_merge._gh_error(exc) == "something happened"


def test_a_queued_pr_is_skipped_and_the_sweep_reaches_the_next_one(
    monkeypatch, tmp_path
):
    """The queued PR here is stubbed CLEAN/MERGEABLE, which is the state
    measured on #10576 at 2026-09-02T23:37Z while its entry was UNMERGEABLE:
    it passes every predicate, and re-enqueueing SUCCEEDS (gh exits 0 on an
    already-queued PR), so without this skip the sweep spends its one action
    re-announcing a PR that is already queued.

    An AWAITING_CHECKS entry reports UNKNOWN instead and is already rejected
    by `evaluate` with a `continue`, so for that state the skip buys a cheaper
    path and an accurate reason rather than different behavior."""
    queued, next_up = 11, 22
    listed = [
        make_pr(number=queued, mergeable="MERGEABLE"),
        make_pr(number=next_up, mergeable="MERGEABLE"),
    ]
    acted_on = []
    monkeypatch.setattr(
        auto_merge,
        "merge_pr",
        lambda repo, number, days, head, token, q=False: (
            acted_on.append(number) or bool(q)
        ),
    )
    queue_payload = json.dumps(
        {
            "data": {
                "repository": {
                    "mergeQueue": {
                        "id": "MQ_x",
                        "entries": {"nodes": [{"pullRequest": {"number": queued}}]},
                    }
                }
            }
        }
    )
    code, _calls = _run_main(
        monkeypatch,
        tmp_path,
        view=[
            make_pr(number=queued, mergeable="MERGEABLE"),
            make_pr(number=next_up, mergeable="MERGEABLE"),
        ],
        listed=listed,
        queue_payload=queue_payload,
    )
    assert code == 0
    assert acted_on == [next_up], (
        "the queued PR must be skipped and the next candidate acted on"
    )


def test_summary_reports_queue_state_so_an_inert_fix_is_visible():
    """A failed queue read makes the controller behave as it did before queue
    awareness, so it must be legible in the report rather than inferred from
    the absence of a skip line."""
    unreadable = auto_merge.render_summary(
        [],
        [],
        [],
        queue_state=auto_merge.QueueState(False, frozenset(), readable=False),
    )
    assert "state unavailable" in unreadable

    inactive = auto_merge.render_summary(
        [], [], [], queue_state=auto_merge.QueueState(False, frozenset())
    )
    assert "not in force" in inactive

    active = auto_merge.render_summary(
        [], [], [], queue_state=auto_merge.QueueState(True, frozenset({1, 2}))
    )
    assert "active, 2 queued" in active

    truncated = auto_merge.render_summary(
        [],
        [],
        [],
        queue_state=auto_merge.QueueState(True, frozenset({1}), truncated=99),
    )
    assert "99" in truncated and "may be reselected" in truncated


def _ejection_payload(head_written, events):
    return json.dumps(
        {
            "data": {
                "repository": {
                    "pullRequest": {
                        "commits": {
                            "nodes": [{"commit": {"committedDate": head_written}}]
                        },
                        "timelineItems": {"nodes": events},
                    }
                }
            }
        }
    )


def test_one_ejection_does_not_block(monkeypatch):
    """A single failure is not evidence of guilt: it may be collateral damage
    from a PR ahead in the speculative stack, or a third-party outage."""
    monkeypatch.setattr(
        auto_merge,
        "_gh",
        lambda a, token=None: _ejection_payload(
            "2026-09-03T10:00:00Z",
            [{"createdAt": "2026-09-04T13:00:00Z", "reason": "failed_checks"}],
        ),
    )
    memory = auto_merge.ejection_memory("o/r", 7)
    assert memory.blocked is False
    assert memory.strikes == 1


def test_repeated_ejection_on_unchanged_content_blocks(monkeypatch):
    """Collateral and infrastructure failures do not reproduce once the queue
    has moved on; a defect in the PR itself does."""
    monkeypatch.setattr(
        auto_merge,
        "_gh",
        lambda a, token=None: _ejection_payload(
            "2026-09-03T10:00:00Z",
            [
                {"createdAt": "2026-09-04T01:56:00Z", "reason": "failed_checks"},
                {"createdAt": "2026-09-04T13:33:00Z", "reason": "failed_checks"},
            ],
        ),
    )
    memory = auto_merge.ejection_memory("o/r", 7)
    assert memory.blocked is True
    assert "push a fix to retry" in memory.reason


def test_a_push_resets_the_strike_count(monkeypatch):
    """The content under test changed, so prior failures say nothing about it."""
    monkeypatch.setattr(
        auto_merge,
        "_gh",
        lambda a, token=None: _ejection_payload(
            "2026-09-04T20:00:00Z",
            [
                {"createdAt": "2026-09-04T01:56:00Z", "reason": "failed_checks"},
                {"createdAt": "2026-09-04T13:33:00Z", "reason": "failed_checks"},
            ],
        ),
    )
    assert auto_merge.ejection_memory("o/r", 7).blocked is False


def test_non_failure_removals_are_not_strikes(monkeypatch):
    """A manual dequeue or a merge_conflict removal is not a failed build."""
    monkeypatch.setattr(
        auto_merge,
        "_gh",
        lambda a, token=None: _ejection_payload(
            "2026-09-03T10:00:00Z",
            [
                {"createdAt": "2026-09-04T13:33:00Z", "reason": "merge_conflict"},
                {"createdAt": "2026-09-04T16:57:00Z", "reason": "manual"},
            ],
        ),
    )
    assert auto_merge.ejection_memory("o/r", 7).blocked is False


def test_an_unparseable_head_date_fails_open(monkeypatch):
    """Timestamps are parsed, so a malformed head date must fail open too.

    The strike count is only meaningful relative to when the head was written.
    If that date cannot be parsed, no strike can be attributed to the current
    content -- the same situation as an absent date, and the same answer. Two
    strikes are supplied so the test fails loudly if the guard ever holds here.
    """
    monkeypatch.setattr(
        auto_merge,
        "_gh",
        lambda a, token=None: _ejection_payload(
            "not-a-timestamp",
            [
                {"createdAt": "2026-09-04T01:56:00Z", "reason": "failed_checks"},
                {"createdAt": "2026-09-04T13:33:00Z", "reason": "failed_checks"},
            ],
        ),
    )
    assert auto_merge.ejection_memory("o/r", 7).blocked is False


def test_an_unparseable_event_date_is_skipped_not_counted(monkeypatch):
    """One malformed event must not be counted, nor discard the sound ones.

    The surviving event is a single strike, which is below the limit, so the PR
    is not held -- but the strike is still counted, which is what distinguishes
    skipping the bad event from abandoning the whole timeline.
    """
    monkeypatch.setattr(
        auto_merge,
        "_gh",
        lambda a, token=None: _ejection_payload(
            "2026-09-03T10:00:00Z",
            [
                {"createdAt": "whenever", "reason": "failed_checks"},
                {"createdAt": "2026-09-04T13:33:00Z", "reason": "failed_checks"},
            ],
        ),
    )
    memory = auto_merge.ejection_memory("o/r", 7)
    assert memory.blocked is False
    assert memory.strikes == 1


def test_ejection_lookup_failure_fails_open(monkeypatch):
    """A lookup failure must not hold back an otherwise ready PR."""

    def boom(args, token=None):
        raise subprocess.CalledProcessError(1, ["gh"], stderr="nope")

    monkeypatch.setattr(auto_merge, "_gh", boom)
    assert auto_merge.ejection_memory("o/r", 7).blocked is False


def test_main_holds_a_repeatedly_failing_pr_and_never_marks_it_ready(
    monkeypatch, tmp_path
):
    """End-to-end guard for the wiring, not just the predicate.

    Deleting the ejection_memory call in main() must fail a test. It must also
    fail if the check is moved back after the draft transition: a held draft
    would then be marked ready, skipped, and re-drafted on every run.
    """
    acted, drafted = [], []
    monkeypatch.setattr(
        auto_merge,
        "merge_pr",
        lambda *a, **k: acted.append(a[1]) or False,
    )
    monkeypatch.setattr(
        auto_merge,
        "mark_pr_ready",
        lambda *a, **k: drafted.append(("ready", a[1])),
    )
    monkeypatch.setattr(
        auto_merge,
        "mark_pr_draft",
        lambda *a, **k: drafted.append(("draft", a[1])),
    )
    held = make_pr(number=42, mergeable="MERGEABLE")
    held["isDraft"] = True
    two_strikes = json.dumps(
        {
            "data": {
                "repository": {
                    "pullRequest": {
                        "commits": {
                            "nodes": [
                                {"commit": {"committedDate": "2026-09-01T00:00:00Z"}}
                            ]
                        },
                        "timelineItems": {
                            "nodes": [
                                {
                                    "createdAt": "2026-09-03T01:00:00Z",
                                    "reason": "failed_checks",
                                },
                                {
                                    "createdAt": "2026-09-03T02:00:00Z",
                                    "reason": "failed_checks",
                                },
                            ]
                        },
                    }
                }
            }
        }
    )
    code, _calls = _run_main(
        monkeypatch,
        tmp_path,
        view=held,
        listed=[held],
        ejection_payload=two_strikes,
    )
    assert code == 0
    assert acted == [], "a held PR must not be enqueued or merged"
    assert drafted == [], (
        "a held draft must not be marked ready (and then re-drafted) every run"
    )


# --- telling a held PR why it is held (#10988) ---------------------------

HELD_HEAD = "cafe1234beef5678"

TWO_STRIKES_WITH_OID = json.dumps(
    {
        "data": {
            "repository": {
                "pullRequest": {
                    "commits": {
                        "nodes": [
                            {
                                "commit": {
                                    "oid": HELD_HEAD,
                                    "committedDate": "2026-09-01T00:00:00Z",
                                }
                            }
                        ]
                    },
                    "timelineItems": {
                        "nodes": [
                            {
                                "createdAt": "2026-09-03T01:00:00Z",
                                "reason": "failed_checks",
                            },
                            {
                                "createdAt": "2026-09-03T02:00:00Z",
                                "reason": "failed_checks",
                            },
                        ]
                    },
                }
            }
        }
    }
)


def _held(strikes=2, head=HELD_HEAD):
    return auto_merge.EjectionMemory(True, strikes, "held", head_oid=head)


def test_ejection_memory_reports_the_head_it_counted_against(monkeypatch):
    monkeypatch.setattr(auto_merge, "_gh", lambda a, token=None: TWO_STRIKES_WITH_OID)
    memory = auto_merge.ejection_memory("o/r", 7)
    assert memory.blocked is True
    assert memory.head_oid == HELD_HEAD


def test_hold_notice_is_posted_once_with_the_writer(monkeypatch):
    calls = []

    def fake_gh(args, *, token=None):
        calls.append((args, token))
        return ""  # no earlier comments

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    outcome = auto_merge.notify_ejection_hold("o/r", 7, _held(), "writer")
    assert outcome == "notified on the PR"
    reads = [c for c in calls if c[0][:1] == ["api"]]
    posts = [c for c in calls if c[0][:2] == ["pr", "comment"]]
    assert len(reads) == 1 and reads[0][1] is None, (
        "the comment lookup is discovery and must not carry the writer"
    )
    assert len(posts) == 1 and posts[0][1] == "writer"
    body = posts[0][0][posts[0][0].index("--body") + 1]
    assert auto_merge.EJECTION_HOLD_MARKER.format(head=HELD_HEAD) in body
    assert "2 times" in body
    assert "push a commit" in body


def test_hold_notice_is_not_repeated_for_the_same_head(monkeypatch):
    """The hold persists across hourly sweeps; the notice must not."""
    earlier = (
        "some text\n"
        + auto_merge.EJECTION_HOLD_MARKER.format(head=HELD_HEAD)
        + "\nmore text\n"
    )
    posts = []

    def fake_gh(args, *, token=None):
        if args[:2] == ["pr", "comment"]:
            posts.append(args)
        return earlier

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    outcome = auto_merge.notify_ejection_hold("o/r", 7, _held(), "writer")
    assert outcome == "already notified"
    assert posts == []


def test_a_new_held_head_gets_its_own_notice(monkeypatch):
    """A notice for an older head does not cover a new head that is also held."""
    earlier = auto_merge.EJECTION_HOLD_MARKER.format(head="0ldhead")
    posts = []

    def fake_gh(args, *, token=None):
        if args[:2] == ["pr", "comment"]:
            posts.append(args)
            return ""
        return earlier

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    auto_merge.notify_ejection_hold("o/r", 7, _held(), "writer")
    assert len(posts) == 1


def test_hold_notice_is_not_posted_blind_when_comments_cannot_be_read(
    monkeypatch,
):
    """Posting without the dedup read could repeat the notice every hour."""
    posts = []

    def fake_gh(args, *, token=None):
        if args[:2] == ["pr", "comment"]:
            posts.append(args)
            return ""
        raise subprocess.CalledProcessError(1, ["gh"], stderr="HTTP 502")

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    outcome = auto_merge.notify_ejection_hold("o/r", 7, _held(), "writer")
    assert outcome.startswith("not notified")
    assert posts == []


def test_a_failed_hold_notice_does_not_raise(monkeypatch):
    """The hold has already been applied; the notice is best-effort."""

    def fake_gh(args, *, token=None):
        if args[:2] == ["pr", "comment"]:
            raise subprocess.CalledProcessError(1, ["gh"], stderr="HTTP 403")
        return ""

    monkeypatch.setattr(auto_merge, "_gh", fake_gh)
    outcome = auto_merge.notify_ejection_hold("o/r", 7, _held(), "writer")
    assert outcome == "not notified (posting failed)"


def test_hold_notice_needs_a_known_head(monkeypatch):
    def fail(*a, **k):
        raise AssertionError("no gh call expected without a head to key on")

    monkeypatch.setattr(auto_merge, "_gh", fail)
    outcome = auto_merge.notify_ejection_hold("o/r", 7, _held(head=""), "w")
    assert outcome == "not notified (head commit unknown)"


def test_main_posts_the_hold_notice_and_does_not_merge(monkeypatch, tmp_path):
    held = make_pr(number=42, mergeable="MERGEABLE")
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=held,
        listed=[held],
        ejection_payload=TWO_STRIKES_WITH_OID,
    )
    assert code == 0
    assert [c for c in calls if c[:2] == ["pr", "merge"]] == []
    comments = [c for c in calls if c[:2] == ["pr", "comment"]]
    assert len(comments) == 1
    assert "notified on the PR" in (tmp_path / "summary.md").read_text()


def test_dry_run_reports_but_does_not_post_the_hold_notice(monkeypatch, tmp_path):
    held = make_pr(number=42, mergeable="MERGEABLE")
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=held,
        listed=[held],
        ejection_payload=TWO_STRIKES_WITH_OID,
        extra_args=("--dry-run",),
    )
    assert code == 0
    assert [c for c in calls if c[:2] == ["pr", "comment"]] == []
    assert "hold notice not posted" in (tmp_path / "summary.md").read_text()


# --- conflict-aware enqueue batching -------------------------------------

ACTIVE_QUEUE = json.dumps(
    {
        "data": {
            "repository": {
                "mergeQueue": {
                    "id": "MQ_x",
                    "entries": {"totalCount": 0, "nodes": []},
                }
            }
        }
    }
)


def _files(*patches):
    """Render the `gh api .../files --jq` output this module parses."""
    return "".join(json.dumps([path, patch]) + "\n" for path, patch in patches)


def _insert(path, after, added, before, *, header=False):
    """A one-hunk unified diff inserting ``added`` between two existing rows."""
    lines = (
        ["@@ -1,3 +1,4 @@", " curie,label,retrieved_at"]
        if header
        else ["@@ -10,2 +10,3 @@"]
    )
    lines += [f" {after}"] if after else []
    lines += [f"+{row}" for row in added]
    lines += [f" {before}"] if before else []
    return path, _diff(*lines)


def _diff(*lines):
    return "\n".join(lines)


OMIMPS = "cache/omimps/terms.csv"
ENUM = "cache/enums/diseaseterm_b84b03ef2175.csv"


def _claim(*patches):
    return auto_merge.RowClaim(
        frozenset(
            change
            for path, patch in patches
            for change in auto_merge.parse_cache_patch(path, patch)
        )
    )


def _holds(first, second):
    """Whether ``second`` is held back after ``first`` was enqueued."""
    claimed = [(c, 41) for c in _claim(*first).changes]
    return auto_merge.describe_collision(42, _claim(*second), claimed) != ""


def test_parse_cache_patch_brackets_each_run_with_its_neighbours():
    patch = _diff(
        "@@ -1,4 +1,5 @@",
        " curie,label,retrieved_at",
        "+A:0,new,t",
        " A:1,a,t",
        " A:2,b,t",
        " A:3,c,t",
        "@@ -40,3 +41,3 @@",
        " A:40,x,t",
        "-A:41,old,t",
        "+A:41,new,t",
        " A:42,y,t",
        "@@ -90,2 +91,3 @@",
        " A:90,z,t",
        " A:91,w,t",
        "+A:92,new,t",
    )
    changes = auto_merge.parse_cache_patch("cache/a/terms.csv", patch)
    assert [(c.after, c.removed, c.added, c.before) for c in changes] == [
        (None, (), ("A:0,new,t",), "A:1,a,t"),
        ("A:40,x,t", ("A:41,old,t",), ("A:41,new,t",), "A:42,y,t"),
        ("A:91,w,t", (), ("A:92,new,t",), None),
    ]


def test_parse_cache_patch_ignores_a_new_files_header():
    patch = "@@ -0,0 +1,2 @@\n+curie,label,retrieved_at\n+A:1,a,t"
    [change] = auto_merge.parse_cache_patch("cache/a/terms.csv", patch)
    assert change.added == ("A:1,a,t",)


def test_cache_rows_added_reads_cache_csv_patches_only(monkeypatch):
    payload = _files(
        _insert(
            OMIMPS, "OMIMPS:157000,a,t", ["OMIMPS:157300,b,t"], "OMIMPS:158000,c,t"
        ),
        ("kb/disorders/Asthma.yaml", "@@ -1 +1 @@\n-x: 1\n+x: 2"),
        ("references_cache/PMID_1.md", "@@ -1 +1 @@\n-a\n+b:c"),
    )
    monkeypatch.setattr(auto_merge, "_gh", lambda args, token=None: payload)
    claim = auto_merge.cache_rows_added("o/r", 7)
    assert claim.readable is True
    assert [c.label() for c in claim.changes] == [f"{OMIMPS}:OMIMPS:157300"]


def test_cache_rows_added_fails_open(monkeypatch):
    """An API failure must not hold back an otherwise ready PR."""

    def boom(args, token=None):
        raise subprocess.CalledProcessError(1, ["gh"], stderr="nope")

    monkeypatch.setattr(auto_merge, "_gh", boom)
    claim = auto_merge.cache_rows_added("o/r", 7)
    assert claim.readable is False
    assert claim.changes == frozenset()
    other = _claim(_insert(OMIMPS, "OMIMPS:1,a,t", ["OMIMPS:2,b,t"], None))
    assert (
        auto_merge.describe_collision(7, claim, [(c, 1) for c in other.changes]) == ""
    )


def test_different_curies_inserted_into_the_same_gap_are_held():
    """The case behind 24 of 29 reproduced queue conflicts (#20589)."""
    gap = ("OMIMPS:157000,a,t", "OMIMPS:158000,c,t")
    assert _holds(
        [_insert(OMIMPS, gap[0], ["OMIMPS:157300,x,t"], gap[1])],
        [_insert(OMIMPS, gap[0], ["OMIMPS:157600,y,t"], gap[1])],
    )


def test_the_same_curie_with_different_bytes_is_still_held():
    """The #11288/#11289 case: one CURIE, two timestamps."""
    gap = ("hgnc:10005,A,t", "hgnc:10007,C,t")
    assert _holds(
        [_insert("cache/hgnc/terms.csv", gap[0], ["hgnc:10006,RHAG,t1"], gap[1])],
        [_insert("cache/hgnc/terms.csv", gap[0], ["hgnc:10006,RHAG,t2"], gap[1])],
    )


def test_an_insert_beside_a_rewritten_row_is_held():
    rewrite = (
        OMIMPS,
        _diff(
            "@@ -5,3 +5,3 @@",
            " OMIMPS:1,a,t",
            "-OMIMPS:2,old,t",
            "+OMIMPS:2,new,t",
            " OMIMPS:3,c,t",
        ),
    )
    assert _holds(
        [rewrite],
        [_insert(OMIMPS, "OMIMPS:2,old,t", ["OMIMPS:25,x,t"], "OMIMPS:3,c,t")],
    )


def test_inserts_in_adjacent_gaps_are_let_through():
    """Git merges inserts one unchanged row apart cleanly, so no hold."""
    assert not _holds(
        [_insert(OMIMPS, "OMIMPS:1,a,t", ["OMIMPS:15,x,t"], "OMIMPS:2,b,t")],
        [_insert(OMIMPS, "OMIMPS:2,b,t", ["OMIMPS:25,y,t"], "OMIMPS:3,c,t")],
    )


def test_distant_rows_in_the_same_file_are_let_through():
    assert not _holds(
        [_insert(OMIMPS, "OMIMPS:100,a,t", ["OMIMPS:150,x,t"], "OMIMPS:200,b,t")],
        [_insert(OMIMPS, "OMIMPS:800,c,t", ["OMIMPS:850,y,t"], "OMIMPS:900,d,t")],
    )


def test_inserts_against_different_bases_compare_by_key():
    """Bracketing rows are compared in sort order, not for equality.

    The second PR's base already has OMIMPS:155 in the gap, so its bracket
    differs; its insert still lands inside the first PR's gap.
    """
    assert _holds(
        [_insert(OMIMPS, "OMIMPS:100,a,t", ["OMIMPS:120,x,t"], "OMIMPS:200,b,t")],
        [_insert(OMIMPS, "OMIMPS:155,n,t", ["OMIMPS:170,y,t"], "OMIMPS:200,b,t")],
    )


def test_different_bare_enum_rows_in_the_same_gap_are_held():
    assert _holds(
        [_insert(ENUM, "MONDO:0000001", ["MONDO:0000002"], "MONDO:0000009")],
        [_insert(ENUM, "MONDO:0000001", ["MONDO:0000003"], "MONDO:0000009")],
    )


def test_an_identical_bare_enum_row_is_let_through():
    """Both PRs add the same bytes at the same place, which git merges."""
    same = _insert(ENUM, "MONDO:0000001", ["MONDO:0000002"], "MONDO:0000009")
    assert not _holds([same], [same])


def test_inserts_at_the_start_of_two_files_do_not_collide():
    assert not _holds(
        [_insert("cache/a/terms.csv", None, ["A:1,a,t"], "A:2,b,t", header=True)],
        [_insert("cache/b/terms.csv", None, ["B:1,a,t"], "B:2,b,t", header=True)],
    )
    assert _holds(
        [_insert("cache/a/terms.csv", None, ["A:1,a,t"], "A:5,b,t", header=True)],
        [_insert("cache/a/terms.csv", None, ["A:2,a,t"], "A:5,b,t", header=True)],
    )


def test_describe_collision_names_the_holder_and_the_rows():
    first = _claim(_insert(OMIMPS, "OMIMPS:1,a,t", ["OMIMPS:2,x,t"], "OMIMPS:9,b,t"))
    second = _claim(_insert(OMIMPS, "OMIMPS:1,a,t", ["OMIMPS:3,y,t"], "OMIMPS:9,b,t"))
    reason = auto_merge.describe_collision(99, second, [(c, 88) for c in first.changes])
    assert "#88" in reason
    assert f"{OMIMPS}:OMIMPS:3" in reason


def test_describe_collision_names_every_holder():
    gap = ("OMIMPS:1,a,t", "OMIMPS:9,b,t")
    claimed = [
        (c, holder)
        for holder, row in ((87, "OMIMPS:2,x,t"), (88, "OMIMPS:4,y,t"))
        for c in _claim(_insert(OMIMPS, gap[0], [row], gap[1])).changes
    ]
    second = _claim(_insert(OMIMPS, gap[0], ["OMIMPS:3,z,t"], gap[1]))
    assert "claimed by #87, #88 this run" in auto_merge.describe_collision(
        99, second, claimed
    )


def test_queue_mode_holds_the_second_writer_of_a_contended_row(monkeypatch, tmp_path):
    """End-to-end guard for the wiring, not just the predicate.

    #11289 and #11288 were enqueued by one sweep, shared five CURIEs, and the
    second was ejected on merge_conflict when the first merged ahead of it.
    """
    listed = [make_pr(number=41), make_pr(number=42)]
    views = [
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=42, headRefOid="head42"),
        make_pr(number=42, headRefOid="head42"),
    ]
    shared = {
        pr: _files(
            _insert(
                "cache/hgnc/terms.csv",
                "hgnc:10005,A,t",
                [f"hgnc:10006,RHAG,2026-08-16T00:00:{pr}"],
                "hgnc:10007,C,t",
            )
        )
        for pr in (41, 42)
    }
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=views,
        listed=listed,
        queue_payload=ACTIVE_QUEUE,
        files_payloads=shared,
    )
    assert code == 0
    assert [int(c[2]) for c in calls if c[:2] == ["pr", "merge"]] == [41], (
        "the second writer of a contended cache row must not be enqueued"
    )
    summary = (tmp_path / "summary.md").read_text()
    assert "#41" in summary


def test_queue_mode_enqueues_prs_touching_disjoint_rows(monkeypatch, tmp_path):
    """Inserts into different gaps of one file merge fine, so both go in."""
    listed = [make_pr(number=41), make_pr(number=42)]
    views = [
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=42, headRefOid="head42"),
        make_pr(number=42, headRefOid="head42"),
    ]
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=views,
        listed=listed,
        queue_payload=ACTIVE_QUEUE,
        files_payloads={
            41: _files(
                _insert(
                    "cache/hgnc/terms.csv", "hgnc:1,A,t", ["hgnc:15,X,t"], "hgnc:2,B,t"
                )
            ),
            42: _files(
                _insert(
                    "cache/hgnc/terms.csv", "hgnc:2,B,t", ["hgnc:25,Y,t"], "hgnc:3,C,t"
                )
            ),
        },
    )
    assert code == 0
    assert [int(c[2]) for c in calls if c[:2] == ["pr", "merge"]] == [41, 42]


def test_dry_run_reports_the_same_conflict_hold_as_the_real_sweep(
    monkeypatch, tmp_path
):
    """`just auto-merge-preview` must show the hold, not a would-enqueue.

    The hold leaves no trace on the PR page, so the preview is the only place a
    curator can see it before it fires. A dry run that looked the rows up but
    never claimed them would report both writers as enqueued.
    """
    listed = [make_pr(number=41), make_pr(number=42)]
    views = [
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=42, headRefOid="head42"),
        make_pr(number=42, headRefOid="head42"),
    ]
    shared = {
        pr: _files(
            _insert(
                "cache/hgnc/terms.csv",
                "hgnc:10005,A,t",
                [f"hgnc:10006,RHAG,2026-08-16T00:00:{pr}"],
                "hgnc:10007,C,t",
            )
        )
        for pr in (41, 42)
    }
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=views,
        listed=listed,
        queue_payload=ACTIVE_QUEUE,
        extra_args=["--dry-run"],
        files_payloads=shared,
    )
    assert code == 0
    assert not [c for c in calls if c[:2] == ["pr", "merge"]]
    summary = (tmp_path / "summary.md").read_text()
    assert "already claimed by #41 this run" in summary


def test_no_conflict_batching_flag_restores_the_old_behavior(monkeypatch, tmp_path):
    listed = [make_pr(number=41), make_pr(number=42)]
    views = [
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=41, headRefOid="head41"),
        make_pr(number=42, headRefOid="head42"),
        make_pr(number=42, headRefOid="head42"),
    ]
    shared = {
        pr: _files(
            _insert(
                "cache/hgnc/terms.csv",
                "hgnc:10005,A,t",
                [f"hgnc:10006,RHAG,2026-08-16T00:00:{pr}"],
                "hgnc:10007,C,t",
            )
        )
        for pr in (41, 42)
    }
    code, calls = _run_main(
        monkeypatch,
        tmp_path,
        view=views,
        listed=listed,
        queue_payload=ACTIVE_QUEUE,
        extra_args=["--no-conflict-batching"],
        files_payloads=shared,
    )
    assert code == 0
    assert [int(c[2]) for c in calls if c[:2] == ["pr", "merge"]] == [41, 42]


def test_direct_mode_does_not_read_changed_files(monkeypatch, tmp_path):
    """Direct mode merges one PR per run, so there is no batch to de-conflict."""
    code, calls = _run_main(
        monkeypatch, tmp_path, view=make_pr(number=42, headRefOid="cafe1234")
    )
    assert code == 0
    assert not [c for c in calls if c[:1] == ["api"] and "/pulls/" in c[1]], (
        "the files lookup must not cost an API call on the direct-merge path"
    )


@pytest.mark.parametrize("final", [True, False])
def test_safety_flagged_pr_is_held(final):
    pr = make_pr(labels=[{"name": "safety-flagged"}])
    assert not decide(pr, final=final).eligible
    assert "labels(" in auto_merge.OPEN_PRS_QUERY
