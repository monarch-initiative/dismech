"""Tests for the review workflow's agent-failure classifier (dismech#7731).

`claude-code-review.yml` ends with a "Verify the review agent actually ran"
step that reads the execution log and sorts a failed run into one of four
classes: max-turns, API-account billing, subscription usage limit, or generic.
Each class prints a different remedy, so a misclassification actively sends
debugging the wrong way.

That is not hypothetical. The live message ``You've hit your limit - resets
8pm (UTC)`` did not match the original ``"usage limit"``/``"weekly limit"``
markers, so a plain subscription cap was reported as "Common causes: an
invalid/retired --model, a bad token" and cost hours. Because the failure mode
IS wording drift, these tests extract the marker tuples from the workflow YAML
itself rather than restating them — a copy here would drift in exactly the way
the tests exist to catch.
"""

import ast
import re
from pathlib import Path

import pytest

from dismech.yaml_io import safe_load_path

REPO_ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = REPO_ROOT / ".github" / "workflows" / "claude-code-review.yml"


def _verify_step_source() -> str:
    """Return the embedded Python of the verify step, straight from the YAML."""
    workflow = safe_load_path(WORKFLOW)
    steps = workflow["jobs"]["claude-review"]["steps"]
    step = next(s for s in steps if s.get("name", "").startswith("Verify"))
    return step["run"].split("<<'PY'", 1)[1].rsplit("PY", 1)[0]


def _marker_tuple(name: str) -> tuple[str, ...]:
    """Evaluate a literal marker tuple defined in the verify step."""
    source = _verify_step_source()
    match = re.search(rf"^\s*{name} = (\(.*?\))", source, re.DOTALL | re.MULTILINE)
    assert match, f"{name} not found in the verify step"
    return ast.literal_eval(match.group(1))


@pytest.fixture(scope="module")
def limit_markers() -> tuple[str, ...]:
    return _marker_tuple("LIMIT_MARKERS")


@pytest.fixture(scope="module")
def billing_markers() -> tuple[str, ...]:
    return _marker_tuple("BILLING_MARKERS")


@pytest.fixture(scope="module")
def limit_patterns() -> tuple[str, ...]:
    return _marker_tuple("LIMIT_PATTERNS")


def _is_limit(message: str, markers, patterns) -> bool:
    """The usage-limit branch's own condition: a marker or a pattern."""
    lowered = message.lower()
    return any(m in lowered for m in markers) or any(
        re.search(p, lowered) for p in patterns
    )


def test_verify_step_python_is_valid():
    compile(_verify_step_source(), "verify-step", "exec")


@pytest.mark.parametrize(
    "message",
    [
        "You've hit your limit · resets 8pm (UTC)",  # the real dismech#7655 failure
        "Claude AI usage limit reached",
        "weekly limit exceeded for your account",
        "rate_limit",
        "rate_limit_error",
    ],
)
def test_subscription_cap_wordings_are_detected(message, limit_markers):
    assert any(m in message.lower() for m in limit_markers), (
        f"{message!r} would be reported as a generic agent error"
    )


@pytest.mark.parametrize(
    "message",
    [
        # Real messages that the fixed markers missed after dismech#7731,
        # because the window's name sits between "your" and "limit".
        "You've hit your session limit · resets 12:20am (UTC)",  # dismech#7461
        "You've hit your 5-hour limit · resets 9:40pm (UTC)",  # dismech#19455
        # Wordings not seen yet, which the patterns are there to catch.
        "You've hit your weekly Opus limit · resets Dec 5, 8pm (UTC)",
        "Daily limit exceeded · resets 3am (UTC)",
    ],
)
def test_reworded_subscription_caps_are_detected(
    message, limit_markers, limit_patterns
):
    assert not any(m in message.lower() for m in limit_markers), (
        f"{message!r} is already covered by a marker; it does not test a pattern"
    )
    assert _is_limit(message, limit_markers, limit_patterns), (
        f"{message!r} would be reported as a generic agent error"
    )


def test_the_usage_limit_branch_uses_the_patterns():
    """The patterns only help if the branch's condition consults them."""
    source = _verify_step_source()
    assert "import json, os, re, sys" in source
    assert "re.search(p, haystack) for p in LIMIT_PATTERNS" in source


@pytest.mark.parametrize(
    "message",
    [
        "model: claude-opus-4-6 does not exist",
        "aborted by user",
        "tool execution failed",
        "context limit: the prompt is too long",
        "the session resets when the runner restarts",
    ],
)
def test_unrelated_errors_are_not_misread_as_quota(
    message, limit_markers, billing_markers, limit_patterns
):
    lowered = message.lower()
    assert not any(m in lowered for m in billing_markers)
    assert not _is_limit(message, limit_markers, limit_patterns)


@pytest.mark.parametrize(
    "message",
    [
        "Your credit balance is too low to run this request",
        "insufficient quota for this organization",
    ],
)
def test_billing_failures_are_classified_separately(
    message, billing_markers, limit_markers, limit_patterns
):
    """Billing errors come from the API-key path and must not be reported as a
    subscription cap — the remedies are opposites (top up the account vs. set
    the API key / unstale the base branch)."""
    lowered = message.lower()
    assert any(m in lowered for m in billing_markers)
    assert not _is_limit(message, limit_markers, limit_patterns)


def _branch_positions() -> dict[str, int]:
    """Offsets of the three guard statements, ignoring prose in comments.

    Keyed on code syntax (the assignment / the condition) rather than a bare
    name, since all three names are also discussed in the surrounding comments
    and a substring search would report a comment's position instead.
    """
    source = "\n".join(
        line
        for line in _verify_step_source().splitlines()
        if not line.lstrip().startswith("#")
    )
    positions = {
        "max_turns": source.find('subtype") == "error_max_turns"'),
        "billing": source.find("BILLING_MARKERS = ("),
        "limit": source.find("LIMIT_MARKERS = ("),
    }
    assert all(v >= 0 for v in positions.values()), positions
    return positions


def test_billing_branch_precedes_the_usage_limit_branch():
    """Order matters: the billing check must run first, or a message matching
    both tuples would emit the subscription-cap remedy."""
    pos = _branch_positions()
    assert pos["billing"] < pos["limit"]


def test_max_turns_is_checked_before_quota_markers():
    """`error_max_turns` is a workflow-budget bug, not a quota problem; a
    phrasing like "turn limit reached" would otherwise match LIMIT_MARKERS."""
    pos = _branch_positions()
    assert pos["max_turns"] < pos["limit"]


def test_a_clean_run_that_posts_no_review_fails_the_job():
    """A clean agent result is not a published verdict (PR #15393).

    Three runs there ended ``subtype=success`` with real turns and cost and
    submitted no review. The verify step only inspects ``is_error``, so the
    job went green, and retry-reviews never revisits a green run. A later step
    has to ask GitHub for the review itself, timed from before the agent ran.
    """
    steps = safe_load_path(WORKFLOW)["jobs"]["claude-review"]["steps"]
    names = [s.get("name", "") for s in steps]
    start = names.index("Record review start time")
    agent = names.index("Run Claude Code Review")
    verify = next(i for i, n in enumerate(names) if n.startswith("Verify"))
    check = names.index("Check a review verdict was published")
    assert start < agent < verify < check

    step = steps[check]
    assert step["env"]["STARTED_AT"] == "${{ steps.review-start.outputs.at }}"
    assert "/reviews" in step["run"]
    assert "submitted_at >= " in step["run"]
    assert "exit 1" in step["run"]


def test_background_tasks_are_disabled_for_the_review_agent():
    steps = safe_load_path(WORKFLOW)["jobs"]["claude-review"]["steps"]
    agent = next(s for s in steps if s.get("name") == "Run Claude Code Review")
    assert agent["env"]["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS"] == "1"


def test_reruns_get_a_sound_prior_review_summary_and_must_end_in_a_verdict():
    """A rebased PR must still be reviewed (dismech#18298).

    GitHub reports a review's ``commit_id`` as the PR's current head, so an
    agent comparing it with the head always concludes it has already reviewed
    the head, declines, and leaves a red verdict check no event can re-run.
    The workflow hands the agent a ``submitted_at`` vs committer-date summary
    before it runs, and the prompt forbids ending without a verdict.
    """
    steps = safe_load_path(WORKFLOW)["jobs"]["claude-review"]["steps"]
    names = [s.get("name", "") for s in steps]
    summary = names.index("Summarise prior reviews against the head commit")
    agent = names.index("Run Claude Code Review")
    assert summary < agent

    run = steps[summary]["run"]
    assert "commit.committer.date" in run
    assert "submitted_at <" in run
    # Fails open rather than failing the job.
    assert "|| summary=" in run

    prompt = steps[agent]["with"]["prompt"]
    assert "${{ steps.prior-reviews.outputs.text }}" in prompt
    assert "EVERY RUN MUST END IN A SUBMITTED REVIEW" in prompt
    assert "commit_id" in prompt
