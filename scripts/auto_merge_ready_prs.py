#!/usr/bin/env python3
"""Deterministically merge or enqueue PRs that are ready by every signal.

This runs in the ``pr-shepherd`` workflow's fresh closing job, isolated from the
LLM runner. The shepherd agent *judges* stuck PRs; this controller deliberately
does not. It applies a fixed predicate to GitHub-reported state and merges what
passes, so the outcome of a run is reproducible from the API response alone.

A PR is merged only when ALL of these hold:

- open and targeting the expected base branch (``main``); a draft is treated as
  queue metadata and promoted immediately before the final verification
- **not human-assigned** — bot/agent assignees do not hold a PR
- **not labelled** ``safety-flagged`` (see ``scripts/safety_flag.py``)
- **reviewer approved** — ``reviewDecision == "APPROVED"``
- **no conflicts** — ``mergeable == "MERGEABLE"``
- **green** — ``mergeStateStatus == "CLEAN"`` (GitHub's configured protection
  rules are satisfied). The PR branch is not required to contain current
  ``main``. The active merge queue tests that integration on a temporary
  merge-group commit; if the queue is disabled, direct loose merging remains
  intentional repository policy.
- **tests passing** — the head commit's status-check rollup has at least one
  SUCCESS and nothing failing, cancelled, or still running. This is stricter
  than ``CLEAN``, which only accounts for *required* checks: a failing
  non-required check also blocks the merge here.
- **older than N days** (default 3), measured from ``createdAt``

Anything else — including ``mergeable == "UNKNOWN"`` once GitHub has had its
chance to compute mergeability — is skipped with a recorded reason. Skipping is
always safe: the workflow runs hourly and will reconsider the PR.

Escape hatch: **assign the PR to a human.** Human assignment is the per-PR veto.
Bot or agent assignment is routing metadata and does not hold a PR. Requesting
changes also blocks the merge. Draft state deliberately does not: opening a PR
places it in DisMech's review queue.

Two things about "approved" that are load-bearing here:

- **It usually is not a human.** ``.github/workflows/claude-code-review.yml``
  has the ``ai4c-reviewer`` app submit ``gh pr review --approve``, so for
  agent-authored curation PRs this closes an author → approve → merge loop
  with no human in it. That is the intended operating mode for this repo at
  its curation volume; the human controls are the 3-day delay and assignment.
- **It cannot go stale.** ``main`` has branch protection with
  ``dismiss_stale_reviews: true``, so any push to a PR drops the approval and
  ``reviewDecision`` reverts from APPROVED. The sweep therefore cannot merge a
  commit that was pushed after the review — including a fix pushed by the
  shepherd's own agent step. This script does *not* re-derive that itself; if
  stale-review dismissal is ever turned off, add an explicit check that the
  approving review's commit equals ``headRefOid``.

Eligibility is evaluated in two stages. The list stage applies the criteria
that a bulk listing can answer; the final stage re-applies all of them
to a freshly fetched per-PR view immediately before merging, so a PR whose
state changed mid-run is not merged on stale data. The split is not just an
optimization; two independent forces require it:

1. GitHub computes mergeability *lazily per PR*, so a bulk list reports
   ``mergeable: UNKNOWN`` for most PRs and only a single-PR query forces the
   computation (which is why ``view_pr`` retries while it is pending).
2. Asking for ``mergeStateStatus`` across hundreds of PRs in one query makes
   GitHub's GraphQL API intermittently return **HTTP 502** — measured on this
   repo at ~200 open PRs. It is therefore in ``VIEW_FIELDS`` only. Keep it out
   of ``OPEN_PRS_QUERY``: the list stage never reads it (``evaluate`` returns
   before the merge-state check when ``final=False``).

The list stage therefore defers the mergeability, merge-state, and status-check
criteria rather than rejecting on them. Immediately before merging, the
controller performs a final PR read and pins the merge/enqueue operation to that
verified head SHA. It deliberately does not require the PR head to contain the
latest ``main`` commit. The active merge queue performs current-main integration
testing on its temporary merge-group commit. If that queue is disabled, direct
loose merging of the verified green PR remains intentional repository policy.

Usage::

    python3 scripts/auto_merge_ready_prs.py --repo owner/name --dry-run
    python3 scripts/auto_merge_ready_prs.py --repo owner/name \\
        --min-age-days 3 --summary-file "$GITHUB_STEP_SUMMARY"
    python3 scripts/auto_merge_ready_prs.py --repo owner/name --specific-pr 123

Requires Python 3.12+ and the ``gh`` CLI. Discovery subprocesses use
``GH_TOKEN``; execution additionally requires ``GH_MERGE_TOKEN``, which the
fixed controller passes only to its write subprocesses. The script is stdlib
only and does not need the project environment.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from safety_flag import SAFETY_LABEL, has_safety_label

# GitHub computes reviewDecision and mergeable per PR, so the time one request
# takes grows with its page size, and GitHub ends a request that runs too long.
# `gh pr list` always asks for 100 PRs per request (#23909); 25 takes about a
# third of the time. `mergeStateStatus` is deliberately NOT here -- see the
# module docstring.
LIST_PAGE_SIZE = 25
OPEN_PRS_QUERY = """
query($owner: String!, $name: String!, $base: String!, $pageSize: Int!,
      $endCursor: String) {
  repository(owner: $owner, name: $name) {
    pullRequests(states: OPEN, baseRefName: $base, first: $pageSize,
                 after: $endCursor,
                 orderBy: {field: CREATED_AT, direction: DESC}) {
      pageInfo { hasNextPage endCursor }
      nodes {
        number title isDraft createdAt reviewDecision mergeable baseRefName
        assignees(first: 100) { nodes { login } }
        labels(first: 100) { nodes { name } }
      }
    }
  }
}
"""

# headRefOid pins the reviewed head for the merge request. `baseRefOid` is
# intentionally absent: GitHub's field is the PR's associated base-ref OID, not
# proof that the head contains it, and exact-base ancestry is not a policy gate.
VIEW_FIELDS = (
    "number,title,isDraft,createdAt,assignees,labels,reviewDecision,mergeable,"
    "baseRefName,state,statusCheckRollup,headRefOid,mergeStateStatus"
)

# Check conclusions that do not count as a failure. SKIPPED/NEUTRAL are how
# conditional workflow jobs report "not applicable to this PR".
PASSING_CONCLUSIONS = frozenset({"SUCCESS", "SKIPPED", "NEUTRAL"})
# Legacy commit-status states (StatusContext rollup entries).
PASSING_STATES = frozenset({"SUCCESS", "EXPECTED", "NEUTRAL"})

# Each successful enqueue creates a PR comment, and GitHub applies an
# 80-content-creating-requests/minute secondary limit. Fifty leaves headroom
# for other automation and keeps the controller comfortably inside its
# 15-minute job timeout even though every candidate is re-read twice.
DEFAULT_MAX_ENQUEUE_PER_RUN = 50

# Merge failures that mean "the guards worked" rather than "something is
# broken": the PR moved under us between verification and merge, or somebody
# else got there first. The sweep runs hourly, so the right response
# is to record a skip and reconsider next run — NOT to fail the workflow and
# page a human about a race that resolved itself correctly.
#
# "Benign" therefore means *assumed transient*. Each run is stateless, so a PR
# that fails this way every time is retried and skipped indefinitely without
# escalating. It stays visible in the step summary's skip list, which is the
# only signal; if a permanently-stuck PR ever needs to escalate, that requires
# cross-run state this script deliberately does not keep.
BENIGN_MERGE_FAILURES = (
    "head branch was modified",  # --match-head-commit fired: a push landed
    "base branch was modified",
    "already merged",
    "not mergeable",
    "pull request is closed",
    "no commits between",
)

# Status glyphs gh prefixes to its stderr lines, stripped for readability.
GH_WARNING_MARKER = "! "
GH_STATUS_MARKERS = ("X ", GH_WARNING_MARKER, "✓ ")

MERGE_COMMENT = (
    "🐑 **PR Shepherd** (deterministic sweep) — Squash-merged: approved, "
    "no human assignee, no conflicts, all checks green, and open longer than "
    "{days} days. No further action needed."
)

ENQUEUE_COMMENT = (
    "🐑 **PR Shepherd** (deterministic sweep) — Added to the merge queue: "
    "approved, no human assignee, no conflicts, all checks green, and open "
    "longer than {days} days. GitHub will test this PR against current "
    "`main` and merge it if that passes; if it does not, this PR stops being "
    "eligible and needs a look."
)

# GitHub Apps cannot normally be assignees. The retired Dragon machine identity
# is a GitHub ``User``, however, so API object type alone cannot distinguish it
# from a person. Keep repository-owned machine identities explicit and also
# recognize GitHub's conventional ``[bot]`` suffix.
NON_HUMAN_ASSIGNEE_LOGINS = frozenset(
    {
        "ai4c-agent",
        "ai4c-reviewer",
        "claude",
        "dragon-ai-agent",
        "github-actions",
    }
)


# A PR that is merely too young needs no attention — it becomes eligible on its
# own — so it is filtered out of the near-miss report rather than shown as a
# skip. Every other reason describes something a human may want to look at.
TOO_YOUNG = "too_young"


@dataclass(frozen=True)
class Decision:
    """Outcome of applying the predicate to one PR."""

    eligible: bool
    reason: str
    code: str = ""


def non_negative_int(value: str) -> int:
    """Parse an age threshold, rejecting negatives.

    A negative threshold would make every PR satisfy the age check — silently
    turning "merge nothing younger than N days" into "merge regardless of
    age". Since this value is settable from a workflow input, a stray `-3`
    must fail loudly rather than widen what gets merged. ``int()`` raising on
    non-numeric input is handled by argparse itself.
    """
    parsed = int(value)
    if parsed < 0:
        raise argparse.ArgumentTypeError(
            f"must be zero or positive, got {parsed}; a negative threshold "
            f"would merge PRs of any age"
        )
    return parsed


def _parse_ts(value: str) -> datetime:
    """Parse a GitHub ISO-8601 timestamp into an aware datetime.

    ``fromisoformat`` handles the trailing ``Z`` natively on the Python this
    project requires (>=3.12), so no offset rewriting is needed.
    """
    return datetime.fromisoformat(value)


def check_rollup_decision(rollup: list[dict] | None) -> Decision:
    """Classify a PR's status-check rollup.

    ``rollup`` mixes two shapes: ``CheckRun`` entries (``status`` +
    ``conclusion``) and ``StatusContext`` entries (``state``).
    """
    if not rollup:
        return Decision(False, "no status checks reported on the head commit")

    pending: list[str] = []
    failing: list[str] = []
    successes = 0

    for entry in rollup:
        name = entry.get("name") or entry.get("context") or "(unnamed check)"
        # Prefer GitHub's own type tag; fall back to shape for payloads that
        # omit it (older gh versions, hand-built test fixtures).
        typename = entry.get("__typename")
        is_check_run = (
            typename == "CheckRun"
            if typename
            else ("conclusion" in entry or "status" in entry)
        )
        if is_check_run:
            status = (entry.get("status") or "").upper()
            conclusion = (entry.get("conclusion") or "").upper()
            if status != "COMPLETED" or not conclusion:
                pending.append(name)
            elif conclusion in PASSING_CONCLUSIONS:
                if conclusion == "SUCCESS":
                    successes += 1
            else:
                failing.append(f"{name}={conclusion.lower()}")
        else:
            state = (entry.get("state") or "").upper()
            if state == "PENDING" or not state:
                pending.append(name)
            elif state in PASSING_STATES:
                if state == "SUCCESS":
                    successes += 1
            else:
                failing.append(f"{name}={state.lower()}")

    if failing:
        return Decision(False, "checks not passing: " + ", ".join(sorted(failing)))
    if pending:
        return Decision(False, "checks still running: " + ", ".join(sorted(pending)))
    if not successes:
        return Decision(False, "no successful check on the head commit")
    return Decision(True, f"{successes} check(s) passing")


def is_human_assignee(assignee: dict) -> bool:
    """Return whether an assignee represents a human hold on the PR.

    Missing or unfamiliar identities fail closed as human. This lets known
    repository automation use assignment as routing metadata without allowing
    a typo or newly introduced machine account to silently remove a hold.
    """
    login = str(assignee.get("login") or "").strip().casefold()
    if not login:
        return True
    return not (login.endswith("[bot]") or login in NON_HUMAN_ASSIGNEE_LOGINS)


def evaluate(
    pr: dict,
    *,
    now: datetime,
    min_age_days: int,
    base_branch: str,
    include_drafts: bool = True,
    final: bool = True,
) -> Decision:
    """Apply the merge predicate to one PR payload.

    With ``final=False`` (the cheap list pass) the criteria a bulk list cannot
    answer yet — mergeability, merge state, and the status-check rollup — are
    deferred rather than treated as failures. Only the ``final`` pass, run
    against a single-PR view, can decide those, and only that pass gates a
    merge.
    """
    # `state` is absent from OPEN_PRS_QUERY (the list call already filters to open
    # PRs) but present in VIEW_FIELDS, so in the final stage a missing value
    # means the response was not what we think it was — fail closed.
    state = (pr.get("state") or "").upper()
    if final and not state:
        return Decision(False, "no state in the API response")
    if state and state != "OPEN":
        return Decision(False, f"not open (state={state.lower()})")
    if pr.get("isDraft") and not include_drafts:
        return Decision(False, "draft")
    if pr.get("baseRefName") != base_branch:
        return Decision(
            False, f"base branch is {pr.get('baseRefName')!r}, not {base_branch!r}"
        )
    if has_safety_label(pr):
        return Decision(False, f"labelled {SAFETY_LABEL}; needs a human")
    assignees = pr.get("assignees") or []
    human_logins = [
        str(assignee.get("login") or "?")
        for assignee in assignees
        if is_human_assignee(assignee)
    ]
    if human_logins:
        return Decision(False, f"assigned to human(s): {', '.join(human_logins)}")
    review = (pr.get("reviewDecision") or "").upper()
    if review != "APPROVED":
        return Decision(
            False, f"review decision is {review.lower() or 'none'}, not approved"
        )
    created = _parse_ts(pr["createdAt"])
    age = now - created
    if age < timedelta(days=min_age_days):
        hours = age.total_seconds() / 3600
        return Decision(False, f"only {hours:.0f}h old (<{min_age_days}d)", TOO_YOUNG)

    # A conflict IS reported reliably in bulk, so reject it in either stage
    # rather than spending a per-PR round trip on it.
    mergeable = (pr.get("mergeable") or "").upper()
    if mergeable == "CONFLICTING":
        return Decision(False, "merge conflicts with the base branch")

    if not final:
        # Mergeability and checks are unresolved in a bulk list; defer them.
        return Decision(True, "candidate (pending per-PR verification)")

    if mergeable != "MERGEABLE":
        return Decision(False, f"mergeability is {mergeable.lower() or 'unset'}")
    merge_state = (pr.get("mergeStateStatus") or "").upper()
    draft_preflight_state = (
        bool(pr.get("isDraft"))
        and include_drafts
        and merge_state in {"BLOCKED", "DRAFT"}
    )
    if merge_state != "CLEAN" and not draft_preflight_state:
        return Decision(
            False, f"merge state is {merge_state.lower() or 'unset'}, not clean"
        )

    checks = check_rollup_decision(pr.get("statusCheckRollup"))
    if not checks.eligible:
        return checks

    return Decision(True, f"ready ({age.days}d old)")


def _gh(args: list[str], *, token: str | None = None) -> str:
    """Run ``gh`` without exposing the dedicated writer to discovery calls.

    A failure prints gh's own stderr before raising, because the exception's
    message names only the command and the exit code.
    """
    env = os.environ.copy()
    env.pop("GH_MERGE_TOKEN", None)
    if token is not None:
        env["GH_TOKEN"] = token
    result = subprocess.run(
        ["gh", *args], check=False, capture_output=True, text=True, env=env
    )
    if result.returncode:
        print(result.stderr, file=sys.stderr)
    result.check_returncode()
    return result.stdout


def _gh_error(exc: subprocess.CalledProcessError) -> str:
    """Condense a gh failure into one reportable line.

    Take the *first* non-empty line, not the last: when ``gh pr merge`` refuses
    a merge it puts the actionable sentence first and appends ``--auto`` and
    ``--admin`` hint lines, so the last line is advice rather than a diagnosis.

    Lines ``gh`` marked as warnings ("! ...") are *deprioritized* rather than
    dropped. On a queue-required branch ``gh`` prints a warning before doing
    its work, so reporting the literal first line would attribute every
    failure -- whatever its real cause -- to that warning. A warning is still
    returned when it is all stderr contains, which is better than discarding
    the only information available.
    """
    warnings: list[str] = []
    for line in (exc.stderr or "").splitlines():
        cleaned = line.strip()
        is_warning = cleaned.startswith(GH_WARNING_MARKER)
        # removeprefix, not lstrip: lstrip takes a character *set*, so it would
        # eat the leading "X" and "-" of a line like "X-Ratelimit is 0".
        for marker in GH_STATUS_MARKERS:
            cleaned = cleaned.removeprefix(marker)
        cleaned = cleaned.strip()
        if not cleaned:
            continue
        if is_warning:
            warnings.append(cleaned)
            continue
        return cleaned
    if warnings:
        return warnings[0]
    return f"gh exited {exc.returncode}"


def is_benign_merge_failure(stderr: str) -> bool:
    """True when a failed merge means the PR moved, not that we are broken.

    Matches against the *whole* stderr. gh's refusal messages are multi-line
    and the marker can be on any of them, so classifying on a single extracted
    line silently misses cases — that is how "not mergeable" (the commonest
    benign race) previously ended up reported as a hard failure.
    """
    lowered = stderr.lower()
    return any(marker in lowered for marker in BENIGN_MERGE_FAILURES)


def is_pr_gone_merge_failure(stderr: str) -> bool:
    """Return whether a merge race left no open PR whose draft state can restore."""
    lowered = stderr.lower()
    return any(
        marker in lowered for marker in ("already merged", "pull request is closed")
    )


def list_open_prs(repo: str, base_branch: str) -> list[dict]:
    """List every open PR on the base branch, in ``gh pr view --json`` shape."""
    owner, _, name = repo.partition("/")
    pages = json.loads(
        _gh(
            [
                "api",
                "graphql",
                "--paginate",
                "--slurp",
                "-f",
                f"owner={owner}",
                "-f",
                f"name={name}",
                "-f",
                f"base={base_branch}",
                "-F",
                f"pageSize={LIST_PAGE_SIZE}",
                "-f",
                f"query={OPEN_PRS_QUERY}",
            ]
        )
    )
    return [
        {
            **pr,
            "assignees": pr["assignees"]["nodes"],
            "labels": pr["labels"]["nodes"],
        }
        for page in pages
        for pr in page["data"]["repository"]["pullRequests"]["nodes"]
    ]


def view_pr(
    repo: str,
    number: int,
    *,
    attempts: int = 3,
    delay: float = 2.0,
    expected_draft: bool | None = None,
) -> dict:
    """Fetch one PR, waiting for GitHub to expose expected computed state.

    Requesting a single PR is what *triggers* the background mergeability
    computation, so the first response often still says ``UNKNOWN``. Retry a
    couple of times before giving up. ``expected_draft`` also covers the short
    GraphQL read-after-write lag following ``gh pr ready``. An unresolved or
    stale response is returned after the attempt budget and then fails closed.
    """
    pr: dict = {}
    for attempt in range(attempts):
        pr = json.loads(
            _gh(["pr", "view", str(number), "--repo", repo, "--json", VIEW_FIELDS])
        )
        # Both fields resolve from the same background computation and either
        # can still read UNKNOWN while it runs, so wait for both — otherwise a
        # PR is skipped as "merge state is unknown" purely for being asked early.
        unresolved = {
            (pr.get("mergeable") or "").upper(),
            (pr.get("mergeStateStatus") or "").upper(),
        }
        draft_state_pending = (
            expected_draft is not None and bool(pr.get("isDraft")) != expected_draft
        )
        if "UNKNOWN" not in unresolved and not draft_state_pending:
            return pr
        if attempt < attempts - 1:
            time.sleep(delay)
    return pr


@dataclass(frozen=True)
class QueueState:
    """Whether a merge queue is in force on the base branch, and who is in it.

    Both answers come from one read taken **once per run**, before the
    candidate loop: queue-required is branch state, not per-PR state, and this
    module works hard to keep the window between the final base check and the
    write narrow. A per-merge lookup would widen exactly that window.

    ``active`` is False when the lookup fails, keeping pre-queue behavior
    rather than silently changing how merges are issued on a bad API day. A
    null ``mergeQueue`` node is also False, and that is what makes this track
    the break-glass pause: disabling the ruleset nulls the node (verified
    against a scratch branch -- active returns an ``MQ_`` id, ruleset disabled
    returns null).
    """

    active: bool
    queued_pr_numbers: frozenset[int]
    # False only when the read itself failed. Without this, "no queue in
    # force" and "could not tell" are the same value, and an inert fix is
    # indistinguishable from the starvation bug it was meant to remove.
    readable: bool = True
    truncated: int = 0

    def summary_line(self) -> str:
        """One line for the run report, so inertness is visible immediately."""
        if not self.readable:
            return (
                "**Merge queue:** state unavailable — falling back to direct "
                "merge. If a queue is in force on the base branch, queued PRs "
                "will be reselected and re-enqueued."
            )
        if not self.active:
            return "**Merge queue:** not in force on the base branch."
        line = f"**Merge queue:** active, {len(self.queued_pr_numbers)} queued."
        if self.truncated:
            line += (
                f" Only the first {len(self.queued_pr_numbers)} of "
                f"{self.truncated} entries were read, so a queued PR beyond "
                "that may be reselected."
            )
        return line


def read_queue_state(repo: str, branch: str) -> QueueState:
    """Read the base branch's complete merge queue with GraphQL pagination."""
    owner, _, name = repo.partition("/")
    query = (
        "query($owner:String!,$name:String!,$branch:String!,$endCursor:String){"
        "repository(owner:$owner,name:$name){mergeQueue(branch:$branch){id "
        "entries(first:100,after:$endCursor){totalCount "
        "pageInfo{hasNextPage endCursor} nodes{pullRequest{number}}}}}}"
    )
    try:
        payload = _gh(
            [
                "api",
                "graphql",
                "--paginate",
                "--slurp",
                "-f",
                f"owner={owner}",
                "-f",
                f"name={name}",
                "-f",
                f"branch={branch}",
                "-f",
                f"query={query}",
            ]
        )
        data = json.loads(payload)
    except (subprocess.CalledProcessError, OSError, ValueError) as exc:
        print(f"WARN  could not read merge-queue state: {exc}", file=sys.stderr)
        return QueueState(False, frozenset(), readable=False)
    # `gh api --paginate --slurp` returns a list. Accept one object as well so
    # callers using an older gh and focused unit-test fixtures fail safely.
    pages = data if isinstance(data, list) else [data]
    if not pages or not all(isinstance(page, dict) for page in pages):
        print("WARN  merge-queue read returned an unexpected shape", file=sys.stderr)
        return QueueState(False, frozenset(), readable=False)

    numbers: set[int] = set()
    total: int | None = None
    nodes_read = 0
    for index, page in enumerate(pages):
        repository = (page.get("data") or {}).get("repository") or {}
        if not isinstance(repository, dict):
            print(
                "WARN  merge-queue read returned an unexpected repository",
                file=sys.stderr,
            )
            return QueueState(False, frozenset(), readable=False)
        queue = repository.get("mergeQueue")
        if not queue:
            if index == 0:
                return QueueState(False, frozenset())
            print("WARN  merge queue disappeared during pagination", file=sys.stderr)
            return QueueState(False, frozenset(), readable=False)
        if not isinstance(queue, dict):
            print(
                "WARN  merge-queue read returned an unexpected queue", file=sys.stderr
            )
            return QueueState(False, frozenset(), readable=False)
        entries = queue.get("entries") or {}
        if not isinstance(entries, dict):
            print("WARN  merge-queue read returned unexpected entries", file=sys.stderr)
            return QueueState(False, frozenset(), readable=False)
        nodes = entries.get("nodes") or []
        if not isinstance(nodes, list):
            print("WARN  merge-queue read returned unexpected nodes", file=sys.stderr)
            return QueueState(False, frozenset(), readable=False)
        nodes_read += len(nodes)
        numbers.update(
            int(entry["pullRequest"]["number"])
            for entry in nodes
            if isinstance(entry, dict)
            and isinstance(entry.get("pullRequest"), dict)
            and entry["pullRequest"].get("number")
        )
        page_total = entries.get("totalCount")
        if isinstance(page_total, int):
            total = page_total if total is None else max(total, page_total)

    truncated = total if total is not None and total > nodes_read else 0
    if truncated:
        # Truncation is only a missed skip, never a bad merge -- but say so
        # rather than letting the page size silently bound correctness.
        print(
            f"WARN  merge queue holds {total} entries; only the first "
            f"{len(nodes)} were read, so a queued PR beyond that may be "
            "reselected",
            file=sys.stderr,
        )
    return QueueState(True, frozenset(numbers), truncated=truncated)


# A PR that fails the queue twice running, with no push in between, has had
# the same build repeated on the same content. One failure is not evidence of
# guilt (see EjectionMemory); two, unchanged, is enough to stop retrying.
EJECTION_STRIKE_LIMIT = 2


@dataclass(frozen=True)
class EjectionMemory:
    """Whether prior queue ejections should stop this PR re-entering now.

    The merge queue ejects a PR when the group containing it fails, but that
    ejection is invisible to eligibility: the PR stays open and approved, so
    the next sweep re-enqueues it, it fails again, and the cycle repeats. PR
    #9852 did exactly that three times in fifteen hours, and because the queue
    builds speculatively each cycle also failed every stack behind it -- about
    three hours of queue throughput and a dozen builds (#10988).

    An ejection does NOT imply the PR is at fault, so this deliberately does
    not judge a single one. Three causes were observed in one 24-hour window:
    the PR's own content failing (#9852), a PR *ahead* of it poisoning the
    speculative stack (#9996 and five others behind #10142), and a third-party
    outage (#10677/#10700/#10727, EBI read timeouts the validator itself calls
    "not a data error"). Blocking on one ejection would mostly block innocents.

    What distinguishes them is repetition against unchanged content. Collateral
    and infrastructure failures do not reproduce once the queue has moved on;
    a defect in the PR itself does. So the rule counts ``failed_checks``
    ejections that happened *after* the head commit was last written: reaching
    ``strike_limit`` holds the PR back. The count is keyed on the head
    commit's ``committedDate``: rewriting the head (a push, amend, rebase or
    a merge of the base branch) moves that date past the earlier removals and
    resets the count to zero, because the content under test has changed.

    The reset therefore needs the date to move *forward*. Force-pushing a
    branch back to an older commit leaves the head behind the removals, so the
    hold persists even though the content changed; any new commit clears it.

    Note ``RemovedFromMergeQueueEvent.beforeCommit`` is NOT the base-branch tip
    -- it is the queue's own temporary merge commit, and compares as diverged
    from ``main`` -- so it cannot be used to detect base movement. Verified
    against the #9852 events on 2026-09-04.
    """

    blocked: bool
    strikes: int = 0
    reason: str = ""
    # The head the strikes were counted against. A held PR is told once per
    # head (see notify_ejection_hold), so this is the key for that notice.
    head_oid: str = ""


def ejection_memory(
    repo: str, number: int, strike_limit: int = EJECTION_STRIKE_LIMIT
) -> EjectionMemory:
    """Count unchanged-content queue failures for one PR."""
    owner, _, name = repo.partition("/")
    query = (
        "query($owner:String!,$name:String!,$number:Int!){"
        "repository(owner:$owner,name:$name){"
        "pullRequest(number:$number){"
        "commits(last:1){nodes{commit{oid committedDate}}} "
        "timelineItems(last:20,itemTypes:[REMOVED_FROM_MERGE_QUEUE_EVENT])"
        "{nodes{... on RemovedFromMergeQueueEvent{createdAt reason}}}}}}"
    )
    try:
        payload = _gh(
            [
                "api",
                "graphql",
                "-f",
                f"owner={owner}",
                "-f",
                f"name={name}",
                "-F",
                f"number={number}",
                "-f",
                f"query={query}",
            ]
        )
        data = json.loads(payload)
    except subprocess.CalledProcessError as exc:
        # Fail open: a lookup failure must not hold back a ready PR.
        print(
            f"WARN  #{number}: could not read ejection history: {_gh_error(exc)}",
            file=sys.stderr,
        )
        return EjectionMemory(False)
    except (OSError, ValueError) as exc:
        print(
            f"WARN  #{number}: could not read ejection history: {exc}", file=sys.stderr
        )
        return EjectionMemory(False)
    if not isinstance(data, dict):
        return EjectionMemory(False)
    pr = ((data.get("data") or {}).get("repository") or {}).get("pullRequest") or {}
    commits = ((pr.get("commits") or {}).get("nodes")) or []
    head_written = ""
    head_oid = ""
    if commits and isinstance(commits[0], dict):
        head_commit = commits[0].get("commit") or {}
        head_written = str(head_commit.get("committedDate") or "")
        head_oid = str(head_commit.get("oid") or "")
    if not head_written:
        # Without the head's write time a strike cannot be attributed to the
        # current content, so fail open rather than hold on a guess.
        print(
            f"WARN  #{number}: no head commit date; not applying an ejection hold",
            file=sys.stderr,
        )
        return EjectionMemory(False)
    try:
        head_at = _parse_ts(head_written)
    except ValueError:
        # An unparsable head date cannot attribute a strike to the current
        # content, so fail open for the same reason an absent one does.
        print(
            f"WARN  #{number}: unparsable head commit date "
            f"{head_written!r}; not applying an ejection hold",
            file=sys.stderr,
        )
        return EjectionMemory(False)
    nodes = ((pr.get("timelineItems") or {}).get("nodes")) or []
    strikes = 0
    latest = ""
    for node in nodes:
        if not isinstance(node, dict) or node.get("reason") != "failed_checks":
            continue
        when = str(node.get("createdAt") or "")
        # Compared as datetimes, not as text: lexicographic ordering is correct
        # for GitHub's current `...Z` format but degrades silently rather than
        # loudly if an offset or fractional seconds ever appear.
        try:
            when_at = _parse_ts(when)
        except ValueError:
            print(
                f"WARN  #{number}: skipping ejection event with "
                f"unparsable date {when!r}",
                file=sys.stderr,
            )
            continue
        if when_at <= head_at:
            continue  # predates the current content; a push has since reset it
        strikes += 1
        latest = max(latest, when)
    if strike_limit <= 0 or strikes < strike_limit:
        return EjectionMemory(False, strikes, head_oid=head_oid)
    return EjectionMemory(
        True,
        strikes,
        f"failed the merge queue {strikes} times since its head commit was "
        f"last written (most recently {latest}); push a fix to retry",
        head_oid=head_oid,
    )


# Hidden in the rendered comment; keyed on the held head so each held head is
# announced exactly once, however many hourly sweeps keep it held.
EJECTION_HOLD_MARKER = "<!-- pr-shepherd:ejection-hold:{head} -->"

EJECTION_HOLD_COMMENT = (
    "{marker}\n"
    "🐑 **PR Shepherd** (deterministic sweep) — Not re-adding this PR to the "
    "merge queue. It has failed the queue's checks {strikes} times since its "
    "head commit (`{short}`) was written, so another attempt on the same "
    "content would most likely fail the same way, and fail every PR queued "
    "behind it.\n\n"
    "The queue runs the full test suite, including tests a PR's own checks "
    "skip when it only touches `kb/`, so a PR can be green here and still "
    "fail there. The failing run is under "
    "[Actions → merge_group](https://github.com/{repo}/actions?query=event%3Amerge_group) "
    "(its branch is `gh-readonly-queue/{base}/pr-{number}-…`).\n\n"
    "**To retry, push a commit.** Any new head clears this hold. If the "
    "failure came from another queued PR or an outage rather than from this "
    "one, merging `{base}` into this branch once `{base}` has moved on gives "
    "it a new head and a fresh attempt."
)


def notify_ejection_hold(
    repo: str,
    number: int,
    memory: EjectionMemory,
    write_token: str,
    *,
    base_branch: str = "main",
) -> str:
    """Tell a held PR why it is held, once per held head. Returns the outcome.

    Without this the hold's only trace is a SKIP line in a collapsed run
    summary, while the PR page still shows the enqueue comment promising the
    PR "stops being eligible and needs a look" -- with nobody told to look
    (#10988). The notice is a comment, not a ``CHANGES_REQUESTED`` review: a
    review is sticky past the push that fixes the PR, and the hold already
    clears itself on that push.

    Never raises: the hold is what protects the queue, and it has already been
    applied. A failure here is reported and the sweep carries on.
    """
    head = memory.head_oid.strip()
    if not head:
        return "not notified (head commit unknown)"
    marker = EJECTION_HOLD_MARKER.format(head=head)
    try:
        # Read with the discovery token; only the post below gets the writer.
        bodies = _gh(
            [
                "api",
                f"repos/{repo}/issues/{number}/comments",
                "--paginate",
                "--jq",
                ".[].body",
            ]
        )
    except (subprocess.CalledProcessError, OSError) as exc:
        detail = (
            _gh_error(exc)
            if isinstance(exc, subprocess.CalledProcessError)
            else str(exc)
        )
        # Fail closed on the comment, not on the hold: posting blind could
        # repeat the notice every hour.
        print(
            f"WARN  #{number}: could not read comments to check for an "
            f"existing hold notice: {detail}",
            file=sys.stderr,
        )
        return "not notified (could not read existing comments)"
    if marker in bodies:
        return "already notified"
    writer = write_token.strip()
    if not writer:
        return "not notified (no write token)"
    body = EJECTION_HOLD_COMMENT.format(
        marker=marker,
        strikes=memory.strikes,
        short=head[:7],
        repo=repo,
        base=base_branch,
        number=number,
    )
    try:
        _gh(
            ["pr", "comment", str(number), "--repo", repo, "--body", body],
            token=writer,
        )
    except (subprocess.CalledProcessError, OSError) as exc:
        detail = (
            _gh_error(exc)
            if isinstance(exc, subprocess.CalledProcessError)
            else str(exc)
        )
        print(
            f"WARN  #{number}: held, but posting the hold notice failed: {detail}",
            file=sys.stderr,
        )
        return "not notified (posting failed)"
    return "notified on the PR"


# Term caches are the one file class nearly every curation PR writes to, and
# they are sorted, so a new binding is an *insert* rather than an append. Git's
# merge conflicts when two branches change the same gap between unchanged rows,
# or when one inserts right beside a row the other rewrites; inserts one
# unchanged row apart merge cleanly (checked with `git merge` on a sorted CSV,
# #20589). So "the same CURIE" is too narrow a test: of 29 reproduced queue
# conflicts, 24 were two *different* rows inserted into the same gap.
#
# Placement assumes a file sorted by its leading columns, which `just
# check-cache-order` enforces for `terms.csv` and the enum caches. The other
# CSVs this matches (closure, bookshelf, clingen) are generated and mostly
# sorted too; where one is not, a misplaced run costs at most a one-sweep hold
# or a conflict the CURIE-only check would also have missed.
CACHE_CSV_PATH = re.compile(r"^cache/[^/]+/[^/]+\.csv$")

# GitHub omits `patch` for files it considers too large, so a claim can be
# incomplete. That under-detects (a collision slips through, exactly as it
# does today) rather than over-detects, which would hold back an innocent PR.
MAX_COLLISION_SAMPLE = 3


@dataclass(frozen=True)
class CacheChange:
    """One contiguous run of added/removed rows in a sorted cache CSV.

    ``after`` and ``before`` are the unchanged rows bracketing the run (``None``
    at the start or end of the file, or next to the header). Positions are
    recorded as row *content*, not line numbers, because two PRs may be diffed
    against different merge bases; in a sorted file the bracketing rows place
    the run in key space whatever else has merged in between.
    """

    path: str
    after: str | None
    before: str | None
    removed: tuple[str, ...]
    added: tuple[str, ...]

    def touches(self, other: CacheChange) -> bool:
        """Whether git would conflict merging this run against ``other``.

        Two runs conflict when their open intervals (after, before) overlap:
        the same gap, or an insert beside a row the other run rewrites. Runs in
        adjacent gaps share only a boundary row and merge cleanly. Identical
        runs (the same bare enum row added by both) merge cleanly too.
        """
        if self.path != other.path or self == other:
            return False
        return _below(self.after, other.before) and _below(other.after, self.before)

    def label(self) -> str:
        rows = self.added or self.removed
        return f"{self.path}:{rows[0].partition(',')[0]}" if rows else self.path


def _below(low: str | None, high: str | None) -> bool:
    """``low < high`` where ``None`` is the file start (low) or end (high).

    Whole rows are compared, which matches a file sorted by its leading
    columns: a comma sorts below every character a CURIE contains.
    """
    return low is None or high is None or low < high


def _row(line: str) -> str | None:
    """A diff line's row, or ``None`` for a header (its first field has no ':')."""
    row = line[1:].strip()
    return row if ":" in row.partition(",")[0] else None


def parse_cache_patch(path: str, patch: str) -> list[CacheChange]:
    """Split one file's unified diff into its runs of changed rows.

    >>> patch = "@@ -1,3 +1,4 @@\\n curie\\n A:1\\n+A:2\\n A:3"
    >>> [(c.after, c.added, c.before) for c in parse_cache_patch("f", patch)]
    [('A:1', ('A:2',), 'A:3')]
    """
    changes: list[CacheChange] = []
    after: str | None = None
    removed: list[str] = []
    added: list[str] = []

    def close(before: str | None) -> None:
        if removed or added:
            changes.append(
                CacheChange(path, after, before, tuple(removed), tuple(added))
            )
        removed.clear()
        added.clear()

    for line in patch.split("\n"):
        if line.startswith("@@"):
            # A hunk that ends on a change ends at end of file: git would
            # otherwise have printed trailing context.
            close(None)
            # A hunk that opens on a change opens at the start of the file,
            # for the same reason.
            after = None
        elif line.startswith("+"):
            if (row := _row(line)) is not None:
                added.append(row)
        elif line.startswith("-"):
            if (row := _row(line)) is not None:
                removed.append(row)
        elif line.startswith(" "):
            row = _row(line)
            close(row)
            after = row
    close(None)
    return changes


@dataclass(frozen=True)
class RowClaim:
    """The runs of term-cache rows one PR changes.

    Conflict ejections are the merge queue's largest source of wasted builds
    after repeated failures, and they are structural rather than accidental:
    `just validate-terms` inserts a row into `cache/<prefix>/terms.csv` (and
    often an enum cache) for every newly bound term, so a sweep that enqueues
    fifty curation PRs at once enqueues fifty writers to the same handful of
    sorted files. #11289 shared five CURIEs with #11288 (#12074); most later
    ejections were different CURIEs landing in the same gap of
    `cache/omimps/terms.csv`, which has only ~160 rows (#20589).

    The remedy has to be admission control, not ordering. A merge queue is FIFO
    by enqueue time and nothing outside GitHub can reorder it, so the only
    lever the shepherd holds is *which* PRs it lets in together. Withholding
    the second writer of a contended gap costs that PR one sweep and saves the
    build its ejection would have wasted -- plus the speculative stacks behind
    it, since the queue rebuilds everything after a removal.

    ``readable`` is False when the diff could not be read. As everywhere else
    in this module, that fails open: an API failure must not hold back a PR
    that is otherwise ready.
    """

    changes: frozenset[CacheChange]
    readable: bool = True


def cache_rows_added(repo: str, number: int) -> RowClaim:
    """Read the runs of term-cache rows one PR changes.

    One REST call per candidate that has cleared the eligibility and ejection
    gates. Held PRs and dry runs do not consume ``--max-enqueue-per-run``, so
    the call count is bounded by those candidates rather than by the enqueue
    budget. Only ``cache/*/*.csv`` patches are considered, context lines
    included, since those place each run between its neighbouring rows.
    """
    # The jq path filter keeps the payload small; CACHE_CSV_PATH below is the
    # authoritative check and must stay in step with it.
    jq = (
        '.[] | select(.filename | test("^cache/[^/]+/[^/]+\\\\.csv$")) '
        '| [.filename, (.patch // "")] | @json'
    )
    try:
        payload = _gh(
            [
                "api",
                f"repos/{repo}/pulls/{number}/files",
                "--paginate",
                "--jq",
                jq,
            ]
        )
    except subprocess.CalledProcessError as exc:
        print(
            f"WARN  #{number}: could not read changed files for conflict "
            f"batching: {_gh_error(exc)}",
            file=sys.stderr,
        )
        return RowClaim(frozenset(), readable=False)
    except OSError as exc:
        print(
            f"WARN  #{number}: could not read changed files for conflict "
            f"batching: {exc}",
            file=sys.stderr,
        )
        return RowClaim(frozenset(), readable=False)
    changes: set[CacheChange] = set()
    for line in payload.splitlines():
        path, patch = json.loads(line)
        if CACHE_CSV_PATH.match(path):
            changes.update(parse_cache_patch(path, patch))
    return RowClaim(frozenset(changes))


def describe_collision(
    number: int, claim: RowClaim, claimed: list[tuple[CacheChange, int]]
) -> str:
    """Explain why this PR is held back this run, or "" if it is not.

    Names the PR holding the contended gap and shows a few of the rows, so the
    run report says which two curation PRs collided rather than only that
    something did.
    """
    hits = sorted(
        (mine.label(), holder)
        for mine in claim.changes
        for theirs, holder in claimed
        if mine.touches(theirs)
    )
    if not hits:
        return ""
    holders = sorted({holder for _, holder in hits})
    named = ", ".join(f"#{h}" for h in holders)
    labels = sorted({label for label, _ in hits})
    sample = ", ".join(labels[:MAX_COLLISION_SAMPLE])
    if len(labels) > MAX_COLLISION_SAMPLE:
        sample += f", and {len(labels) - MAX_COLLISION_SAMPLE} more"
    return (
        f"changes {len(labels)} term-cache row run(s) in the same gap as rows "
        f"already claimed by {named} this run ({sample}); holding until the "
        f"next sweep so the two do not conflict in the queue"
    )


def merge_pr(
    repo: str,
    number: int,
    min_age_days: int,
    head_sha: str | None,
    write_token: str,
    queued: bool = False,
) -> bool:
    """Squash-merge one PR -- or add it to the merge queue -- then announce it.

    ``--match-head-commit`` makes GitHub reject the operation if a push landed
    after the verification read, so the commit acted on is provably the commit
    whose checks and review state were evaluated. It pins the enqueued head
    the same way it pins a direct merge: ``gh`` assigns it to
    ``payload.expectedHeadOid`` before the queue branch.

    With ``queued`` set, the base branch requires a merge queue and this
    **enqueues** rather than merges: the PR is tested against current ``main``
    on a temporary branch and merged only if that passes. So a successful call
    no longer means "merged", and the announcement says so. A PR whose own
    required checks have not yet passed is armed for auto-merge and enters the
    queue when they do.

    The strategy flag is dropped on that path for accuracy, not necessity.
    ``gh`` only *warns* when given one on a queue-required branch and enqueues
    anyway with exit status 0 (the ``// only warn for now`` branch of
    ``mergeRun`` in ``cli/cli``, checked against gh 2.96.0). Passing
    ``--squash`` there is harmless to the merge but not to diagnosis: ``gh``
    prints that warning first, and ``_gh_error`` reports the first stderr
    line, so every genuine failure would be misreported as the queue warning.

    Returns whether the PR was enqueued rather than merged, so callers can
    report the operation they actually performed.
    """
    verified_head = str(head_sha or "").strip()
    if not verified_head:
        raise ValueError("refusing to merge without a verified head commit SHA")
    writer = write_token.strip()
    if not writer:
        raise ValueError("refusing to merge without a dedicated write token")
    merge_cmd = [
        "pr",
        "merge",
        str(number),
        "--repo",
        repo,
        *([] if queued else ["--squash"]),
        "--match-head-commit",
        verified_head,
    ]
    _gh(merge_cmd, token=writer)

    # The merge is the operation that matters and it has already succeeded;
    # a failure to post the courtesy comment must not be reported as — or
    # retried as — a failed merge.
    try:
        _gh(
            [
                "pr",
                "comment",
                str(number),
                "--repo",
                repo,
                "--body",
                (ENQUEUE_COMMENT if queued else MERGE_COMMENT).format(
                    days=min_age_days
                ),
            ],
            token=writer,
        )
    except subprocess.CalledProcessError as exc:
        print(
            f"WARN  #{number}: {'enqueued' if queued else 'merged'}, but "
            f"posting the comment failed: {_gh_error(exc)}",
            file=sys.stderr,
        )
    return queued


def mark_pr_ready(repo: str, number: int, write_token: str) -> None:
    """Convert a verified draft immediately before the final guard pass."""
    writer = write_token.strip()
    if not writer:
        raise ValueError("refusing to mark a draft ready without a write token")
    _gh(["pr", "ready", str(number), "--repo", repo], token=writer)


def mark_pr_draft(repo: str, number: int, write_token: str) -> None:
    """Restore draft state when a just-in-time promotion does not merge."""
    writer = write_token.strip()
    if not writer:
        raise ValueError("refusing to restore draft state without a write token")
    _gh(["pr", "ready", str(number), "--repo", repo, "--undo"], token=writer)


def render_summary(
    merged: list[dict],
    skipped: list[dict],
    failed: list[dict],
    unprocessed: list[dict] | None = None,
    *,
    dry_run: bool = False,
    queue_state: QueueState | None = None,
) -> str:
    """Render the run report.

    ``dry_run`` retitles the merged section: a dry run that logs "Merged 3"
    into the step summary leaves a permanent, false audit trail.

    ``queue_state`` is reported unconditionally, not just when it changed the
    outcome. A failed queue read makes this controller behave exactly as it
    did before queue awareness -- reselecting and re-enqueueing a queued PR --
    so "the fix is inert" must be visible in the artifact operators read,
    rather than inferred from the absence of a skip line.
    """
    title = "## 🐑 Deterministic auto-merge sweep"
    if dry_run:
        title += " (dry run — no changes made)"
    lines = [title, ""]
    if queue_state is not None:
        lines.extend([queue_state.summary_line(), ""])
    queued = [row for row in merged if row.get("queued")]
    direct = [row for row in merged if not row.get("queued")]
    sections = [
        (
            "Would add to the merge queue" if dry_run else "Added to the merge queue",
            queued,
        ),
        ("Would merge" if dry_run else "Merged", direct),
    ]
    shown = False
    for verb, rows in sections:
        if not rows:
            continue
        shown = True
        lines.append(f"**{verb} {len(rows)}:**")
        lines += [
            f"- #{row['number']} — {row['title']}"
            + (f" ({row['action']})" if row.get("action") else "")
            for row in rows
        ]
        lines.append("")
    if not shown:
        verb = "Would merge" if dry_run else "Merged"
        lines.append(f"**{verb} 0** — nothing met every criterion.")
        lines.append("")
    if failed:
        lines.append(f"**Failed {len(failed)}:**")
        lines += [f"- #{r['number']} — {r['reason']}" for r in failed]
        lines.append("")
    if unprocessed:
        lines.append(f"**Unprocessed candidates {len(unprocessed)}:**")
        lines += [f"- #{r['number']} — {r['reason']}" for r in unprocessed]
        lines.append("")
    if skipped:
        lines.append(
            f"<details><summary>Skipped {len(skipped)} near-miss PR(s)</summary>"
        )
        lines.append("")
        lines += [f"- #{r['number']} — {r['reason']}" for r in skipped]
        lines.append("")
        lines.append("</details>")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", required=True, help="owner/name of the repository")
    parser.add_argument(
        "--min-age-days",
        type=non_negative_int,
        default=3,
        help=(
            "only merge PRs created more than this many days ago "
            "(default: 3; 0 disables the age requirement)"
        ),
    )
    parser.add_argument(
        "--base-branch",
        default="main",
        help="only merge PRs targeting this base branch (default: main)",
    )
    parser.add_argument(
        "--specific-pr",
        type=int,
        help="evaluate only this PR instead of scanning all open PRs",
    )
    parser.add_argument(
        "--max-enqueue-per-run",
        type=non_negative_int,
        default=DEFAULT_MAX_ENQUEUE_PER_RUN,
        help=(
            "maximum enqueue attempts in one queue-mode run "
            f"(default: {DEFAULT_MAX_ENQUEUE_PER_RUN}; ignored for dry runs)"
        ),
    )
    parser.add_argument(
        "--no-conflict-batching",
        dest="conflict_batching",
        action="store_false",
        help=(
            "enqueue PRs that write into the same term-cache gap in the same run "
            "(default: hold the second one back so they do not conflict)"
        ),
    )
    parser.add_argument(
        "--ejection-strike-limit",
        type=non_negative_int,
        default=EJECTION_STRIKE_LIMIT,
        help=(
            "hold a PR after this many merge-queue failures with no push in "
            "between (0 disables the hold)"
        ),
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="report what would be merged without merging or commenting",
    )
    parser.add_argument(
        "--summary-file",
        default=os.environ.get("GITHUB_STEP_SUMMARY"),
        help="append a markdown report here (default: $GITHUB_STEP_SUMMARY)",
    )
    args = parser.parse_args(argv)
    write_token = os.environ.get("GH_MERGE_TOKEN", "").strip()
    if not args.dry_run and not write_token:
        parser.error("merge execution requires a non-empty GH_MERGE_TOKEN")

    now = datetime.now(UTC)
    if args.specific_pr is not None:
        try:
            prs = [view_pr(args.repo, args.specific_pr)]
        except subprocess.CalledProcessError as exc:
            print(
                f"ERROR: could not read specific PR #{args.specific_pr}: {_gh_error(exc)}",
                file=sys.stderr,
            )
            return 1
    else:
        prs = list_open_prs(args.repo, args.base_branch)

    candidates: list[dict] = []
    skipped: list[dict] = []
    for pr in prs:
        decision = evaluate(
            pr,
            now=now,
            min_age_days=args.min_age_days,
            base_branch=args.base_branch,
            final=False,
        )
        if decision.eligible:
            candidates.append(pr)
        elif args.specific_pr is not None or (
            (pr.get("reviewDecision") or "").upper() == "APPROVED"
            and decision.code != TOO_YOUNG
        ):
            # Report near-misses only. An unapproved PR is not this step's
            # business, and a too-young one needs nothing from anybody. An
            # explicitly requested PR is the exception: always say why it did
            # not qualify so a targeted dispatch is diagnostically useful.
            skipped.append({"number": pr["number"], "reason": decision.reason})

    print(
        f"Scanned {len(prs)} open PR(s); {len(candidates)} passed the list-level predicate."
    )

    # Once per run, before any write: is a queue in force, and who is in it?
    #
    # What a queued PR reports depends on its ENTRY state, and the two cases
    # were measured separately on the live queue:
    #
    #   AWAITING_CHECKS -> mergeable/mergeStateStatus are UNKNOWN while the
    #     queue builds. `evaluate` rejects that ("mergeability is unknown")
    #     and the loop `continue`s, so the sweep already moves on. Skipping
    #     here saves the repeated view_pr attempts and their backoff sleeps
    #     spent waiting for an UNKNOWN that will not resolve, and reports an
    #     accurate reason instead of a misleading mergeability one.
    #
    #   UNMERGEABLE -> observed on #10576 at 2026-09-02T23:37Z: entry state
    #     UNMERGEABLE, isInMergeQueue true, yet the PR itself reported
    #     mergeable=MERGEABLE and mergeStateStatus=CLEAN, and it stayed that
    #     way for ~48 minutes before GitHub ejected it. THAT is the
    #     budget-consuming case: it passes every predicate, re-enqueueing
    #     SUCCEEDS (gh exits 0 on an already-queued PR), and the sweep spends
    #     its one action re-announcing a PR that is already queued.
    #
    # So the skip is load-bearing for the second case and a cost/clarity win
    # for the first. It also stops correct behavior resting on GitHub's
    # undocumented UNKNOWN reporting for queued PRs.
    queue_state = read_queue_state(args.repo, args.base_branch)
    if queue_state.active:
        already = [
            pr for pr in candidates if pr["number"] in queue_state.queued_pr_numbers
        ]
        for pr in already:
            reason = "already in the merge queue"
            print(f"SKIP  #{pr['number']}: {reason}")
            skipped.append({"number": pr["number"], "reason": reason})
        candidates = [
            pr for pr in candidates if pr["number"] not in queue_state.queued_pr_numbers
        ]
        print(
            f"Merge queue is in force on {args.base_branch}: "
            f"{len(queue_state.queued_pr_numbers)} PR(s) queued, "
            f"{len(candidates)} candidate(s) remain."
        )

    # Oldest first is deterministic and honors the standing human-review window.
    candidates.sort(key=lambda pr: (_parse_ts(pr["createdAt"]), int(pr["number"])))

    merged: list[dict] = []
    failed: list[dict] = []
    unprocessed: list[dict] = []
    enqueue_attempts = 0
    # Term-cache row runs already spoken for by a PR this run enqueued, so a
    # later candidate writing into the same gap can be held back rather than
    # enqueued into a conflict. Within-run only: it is the bulk sweep that puts
    # two writers of one gap in the queue together (#11288/#11289 were enqueued by the same
    # sweep), and scoping it this way keeps the cost bounded and the rule easy
    # to reason about.
    claimed_rows: list[tuple[CacheChange, int]] = []
    for index, pr in enumerate(candidates):
        if (
            queue_state.active
            and not args.dry_run
            and enqueue_attempts >= args.max_enqueue_per_run
        ):
            reason = (
                "not re-verified: enqueue-attempt budget of "
                f"{args.max_enqueue_per_run} reached"
            )
            unprocessed = [
                {"number": remaining["number"], "reason": reason}
                for remaining in candidates[index:]
            ]
            print(
                f"STOP  enqueue-attempt budget reached; "
                f"{len(unprocessed)} candidate(s) remain unprocessed"
            )
            break
        number = pr["number"]
        try:
            fresh = view_pr(args.repo, number)
        except subprocess.CalledProcessError as exc:
            # One unreadable PR must not abandon the candidates behind it.
            reason = f"could not re-verify: {_gh_error(exc)}"
            print(f"SKIP  #{number}: {reason}", file=sys.stderr)
            skipped.append({"number": number, "reason": reason})
            continue
        decision = evaluate(
            fresh,
            now=datetime.now(UTC),
            min_age_days=args.min_age_days,
            base_branch=args.base_branch,
        )
        if not decision.eligible:
            print(f"SKIP  #{number}: {decision.reason}")
            skipped.append({"number": number, "reason": decision.reason})
            continue

        # Before the draft transition, not after: a held PR that is a draft
        # would otherwise be marked ready, skipped, and re-drafted on every
        # run for as long as the hold lasts -- and a failing re-draft would
        # turn the run red over a PR the sweep never intended to touch.
        # One extra GraphQL read per candidate that clears the first
        # evaluate() gate -- up to --max-enqueue-per-run in queue mode, and
        # in direct mode once per candidate skipped before a merge succeeds.
        memory = ejection_memory(args.repo, number, args.ejection_strike_limit)
        if memory.blocked:
            reason = memory.reason
            if args.dry_run:
                reason += " [dry run: hold notice not posted]"
            else:
                outcome = notify_ejection_hold(
                    args.repo,
                    number,
                    memory,
                    write_token,
                    base_branch=args.base_branch,
                )
                reason += f" [{outcome}]"
            print(f"SKIP  #{number}: {reason}")
            skipped.append({"number": number, "reason": reason})
            continue

        # Alongside the ejection hold and before the draft transition, for the
        # same reason: a PR held back this run must not be marked ready, then
        # skipped, then re-drafted. Queue mode only -- direct mode merges one
        # PR per run, so there is no batch for two writers to share.
        #
        # Cost: one files lookup per candidate reaching this point. A held PR
        # pays for its lookup without consuming the --max-enqueue-per-run
        # budget, and dry runs ignore that budget entirely, so the bound is the
        # number of candidates that clear the earlier gates, not the budget.
        claim = RowClaim(frozenset())
        if queue_state.active and args.conflict_batching:
            claim = cache_rows_added(args.repo, number)
            collision = describe_collision(number, claim, claimed_rows)
            if collision:
                print(f"SKIP  #{number}: {collision}")
                skipped.append({"number": number, "reason": collision})
                continue

        was_draft = bool(fresh.get("isDraft"))

        ready_transition_succeeded = False
        merge_completed = False
        # Bound here, not only inside the try below: line-of-sight beats a
        # non-local invariant for a variable read after a write has happened.
        enqueued = False
        pr_gone = False
        try:
            if was_draft and not args.dry_run:
                try:
                    mark_pr_ready(args.repo, number, write_token)
                    ready_transition_succeeded = True
                except (subprocess.CalledProcessError, ValueError) as exc:
                    detail = (
                        _gh_error(exc)
                        if isinstance(exc, subprocess.CalledProcessError)
                        else str(exc)
                    )
                    reason = f"could not mark verified draft ready: {detail}"
                    print(f"FAIL  #{number}: {reason}", file=sys.stderr)
                    failed.append({"number": number, "reason": reason})
                    continue

            # This is the load-bearing PR read for both drafts and non-drafts.
            # The write below is pinned to the head SHA returned here.
            try:
                fresh = view_pr(
                    args.repo,
                    number,
                    expected_draft=False if ready_transition_succeeded else None,
                )
            except (subprocess.CalledProcessError, ValueError) as exc:
                detail = (
                    _gh_error(exc)
                    if isinstance(exc, subprocess.CalledProcessError)
                    else str(exc)
                )
                reason = f"could not perform final PR verification: {detail}"
                print(f"FAIL  #{number}: {reason}", file=sys.stderr)
                failed.append({"number": number, "reason": reason})
                continue
            decision = evaluate(
                fresh,
                now=datetime.now(UTC),
                min_age_days=args.min_age_days,
                base_branch=args.base_branch,
                include_drafts=args.dry_run,
            )
            if not decision.eligible:
                phase = "after ready" if ready_transition_succeeded else "before merge"
                reason = f"state changed {phase}: {decision.reason}"
                print(f"SKIP  #{number}: {reason}")
                skipped.append({"number": number, "reason": reason})
                continue
            if args.dry_run:
                if queue_state.active:
                    action = (
                        "mark ready and add to the merge queue"
                        if was_draft
                        else "add to the merge queue"
                    )
                else:
                    action = "mark ready and merge" if was_draft else "merge"
                print(
                    f"DRY-RUN would {action} #{number}: {fresh['title']} — "
                    f"{decision.reason}"
                )
                merged.append(
                    {
                        "number": number,
                        "title": fresh["title"],
                        "action": action,
                        "queued": queue_state.active,
                    }
                )
                if queue_state.active:
                    # Claim as the real sweep would after a successful enqueue,
                    # so the preview reports the same conflict holds. This is
                    # the only window onto a hold that leaves no trace on the
                    # PR page.
                    claimed_rows.extend((c, number) for c in claim.changes)
                    continue
                print("STOP  one-merge safety limit reached")
                break

            try:
                if queue_state.active:
                    enqueue_attempts += 1
                enqueued = merge_pr(
                    args.repo,
                    number,
                    args.min_age_days,
                    fresh.get("headRefOid"),
                    write_token,
                    queue_state.active,
                )
                # Load-bearing on the enqueue path too: it stops the `finally`
                # block converting the PR back to draft, which would eject it
                # from the queue it was just added to.
                merge_completed = True
            except (subprocess.CalledProcessError, ValueError) as exc:
                reason = (
                    _gh_error(exc)
                    if isinstance(exc, subprocess.CalledProcessError)
                    else str(exc)
                )
                # Classify on the full stderr, report the condensed line.
                if isinstance(exc, subprocess.CalledProcessError) and (
                    is_benign_merge_failure(exc.stderr or reason)
                ):
                    pr_gone = is_pr_gone_merge_failure(exc.stderr or reason)
                    print(f"SKIP  #{number}: {reason}")
                    skipped.append({"number": number, "reason": reason})
                else:
                    print(f"FAIL  #{number}: {reason}", file=sys.stderr)
                    failed.append({"number": number, "reason": reason})
                continue
        finally:
            if ready_transition_succeeded and not merge_completed and not pr_gone:
                try:
                    mark_pr_draft(args.repo, number, write_token)
                except (subprocess.CalledProcessError, ValueError) as exc:
                    detail = (
                        _gh_error(exc)
                        if isinstance(exc, subprocess.CalledProcessError)
                        else str(exc)
                    )
                    reason = f"could not restore draft state: {detail}"
                    print(f"FAIL  #{number}: {reason}", file=sys.stderr)
                    failed.append({"number": number, "reason": reason})
        # Claim the rows only once the PR is actually in the queue: a candidate
        # that failed to enqueue holds nothing, and must not shut a later PR
        # out of a row nobody is writing.
        if enqueued:
            claimed_rows.extend((c, number) for c in claim.changes)
        print(f"{'QUEUED' if enqueued else 'MERGED'} #{number}: {fresh['title']}")
        merged.append({"number": number, "title": fresh["title"], "queued": enqueued})
        if queue_state.active:
            continue
        # Direct mode changes main immediately, so preserve its explicit
        # serialization boundary. Queue mode delegates serialization to GitHub.
        print("STOP  one-merge safety limit reached")
        break

    report = render_summary(
        merged,
        skipped,
        failed,
        unprocessed,
        dry_run=args.dry_run,
        queue_state=queue_state,
    )
    print()
    print(report)
    if args.summary_file:
        with open(args.summary_file, "a", encoding="utf-8") as handle:
            handle.write(report)

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
