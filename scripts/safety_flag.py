#!/usr/bin/env python3
"""Detect a run stopped by Claude's safeguards and hand its PR to a human.

``detect`` reads a claude-code-action execution file (or ``claude
--output-format stream-json`` output) and reports whether the run *ended* in a
refusal. ``apply`` labels the PR, assigns a maintainer, takes it out of the
merge queue and comments once. No model is involved in either.

Only the structure of the run's own events is read, never the transcript text at
large: a PR, diff or log that merely quotes a refusal message must not match.
A refusal that Claude Code recovered from by switching model
(``model_refusal_fallback``) ends in an ordinary result and is not a hit.

Stdlib only, so it runs from a sparse checkout of the default branch.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SAFETY_LABEL = "safety-flagged"
ASSIGNEE = "cmungall"

# Every refusal signature lives here. The structured markers are primary; the
# text is what Claude Code prints for the same event, and is only consulted on
# an event already marked as an API error.
REFUSAL_STOP_REASON = "refusal"
REFUSAL_SUBTYPE = "model_refusal_no_fallback"
REFUSAL_TEXT = re.compile(
    r"safeguards flagged this (?:message|session)|violates? our usage policy",
    re.IGNORECASE,
)

COMMENT = (
    "Claude's safeguards stopped the agent working on this PR{category}, so "
    "retrying will not help and a human needs to take it.{failed} Agents skip "
    f"it while it is labelled `{SAFETY_LABEL}`; remove the label to let them "
    "back in.{run}"
)


def has_safety_label(pr: dict) -> bool:
    """Whether a PR payload (``gh --json`` or REST) carries the safety label."""
    return any(row.get("name") == SAFETY_LABEL for row in pr.get("labels") or [])


def load_events(path: Path) -> list[dict]:
    """Read a JSON array of events, or one event per line.

    Lines that are not JSON are dropped: ``claude`` can interleave warnings
    with its stream, and a run killed mid-write leaves a truncated last line.
    """
    raw = path.read_text(encoding="utf-8", errors="replace")
    if raw.lstrip().startswith("["):
        rows = json.loads(raw)
    else:
        rows = []
        for line in raw.splitlines():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return [row for row in rows if isinstance(row, dict)]


def _message(event: dict) -> dict:
    message = event.get("message")
    return message if isinstance(message, dict) else {}


def _blocks(event: dict) -> list[dict]:
    content = _message(event).get("content")
    if not isinstance(content, list):
        return []
    return [block for block in content if isinstance(block, dict)]


def _is_refusal(event: dict) -> bool:
    if event.get("type") == "result":
        text = str(event.get("result") or "") if event.get("is_error") else ""
        return event.get("stop_reason") == REFUSAL_STOP_REASON or bool(
            REFUSAL_TEXT.search(text)
        )
    if event.get("type") == "system":
        return event.get("subtype") == REFUSAL_SUBTYPE
    message = _message(event)
    text = (
        " ".join(str(block.get("text") or "") for block in _blocks(event))
        if event.get("error")
        else ""
    )
    return message.get("stop_reason") == REFUSAL_STOP_REASON or bool(
        REFUSAL_TEXT.search(text)
    )


def ended_in_refusal(events: list[dict]) -> bool:
    """Whether the run's final outcome was a refusal.

    The last ``result`` event decides. Without one (the run was killed), the
    last main-thread assistant or refusal event does. A subagent's refusal is
    ignored, because its parent carries on.
    """
    results = [event for event in events if event.get("type") == "result"]
    if results:
        return _is_refusal(results[-1])
    outcomes = [
        event
        for event in events
        if not event.get("parent_tool_use_id")
        and (
            event.get("type") == "assistant" or event.get("subtype") == REFUSAL_SUBTYPE
        )
    ]
    return bool(outcomes) and _is_refusal(outcomes[-1])


def refusal_category(events: list[dict]) -> str:
    """The safeguard category (e.g. ``bio``), or "" when none was recorded."""
    for event in reversed(events):
        details = _message(event).get("stop_details") or {}
        category = event.get("api_refusal_category") or details.get("category")
        if category and re.fullmatch(r"[a-z_]{1,40}", str(category)):
            return str(category)
    return ""


def pr_being_worked_on(events: list[dict], candidates: list[int]) -> int | None:
    """Which candidate PR a multi-PR run was on when it stopped.

    That is the one named by the latest shell command naming exactly one
    candidate. A command naming several (a discovery loop) says nothing about
    which is current. Returns None rather than guessing.
    """
    if len(candidates) == 1:
        return candidates[0]
    for event in reversed(events):
        for block in reversed(_blocks(event)):
            if block.get("type") != "tool_use":
                continue
            command = str((block.get("input") or {}).get("command") or "")
            named = {int(n) for n in re.findall(r"\d+", command)} & set(candidates)
            if len(named) == 1:
                return named.pop()
    return None


def detect(path: Path, candidates: list[int], github_output: str | None) -> int:
    if not path.is_file():
        print(f"No execution file at {path}; nothing to check.")
        return 0
    events = load_events(path)
    if not ended_in_refusal(events):
        print("The run did not end in a safeguard refusal.")
        return 0
    category = refusal_category(events)
    number = pr_being_worked_on(events, candidates)
    if number is None:
        print(
            "::error title=Agent stopped by safeguards::"
            f"category={category or 'unknown'}. No single PR could be tied to the "
            f"refusal (candidates: {candidates or 'none'}), so none was labelled."
        )
        return 0
    print(
        "::error title=Agent stopped by safeguards::"
        f"category={category or 'unknown'}; handing PR #{number} to a human."
    )
    if github_output:
        with Path(github_output).open("a", encoding="utf-8") as handle:
            handle.write(f"pr_number={number}\ncategory={category}\n")
    return 0


def gh(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], check=check, capture_output=True, text=True)


PR_QUERY = """query($owner:String!,$name:String!,$number:Int!){
  repository(owner:$owner,name:$name){ pullRequest(number:$number){
    id state labels(first:100){nodes{name}}
    autoMergeRequest{enabledAt} mergeQueueEntry{id}
  } } }"""


def apply(repo: str, number: int, category: str, run_url: str) -> int:
    """Hand one PR to a human.

    The label goes on first because it is what every agent checks. The other
    steps are independent, so one failing does not stop the rest, but any
    failure makes the job red. A PR that already carries the label is only
    taken out of the merge queue, if it is still there, so a hand-over whose
    dequeue failed can be re-run without a second comment or assignment.
    """
    owner, name = repo.split("/")
    response = json.loads(
        gh(
            *("api", "graphql", "-f", f"query={PR_QUERY}", "-f", f"owner={owner}"),
            *("-f", f"name={name}", "-F", f"number={number}"),
        ).stdout
    )
    pr = response["data"]["repository"]["pullRequest"]
    if pr["state"] != "OPEN":
        print(f"PR #{number} is {pr['state'].lower()}; nothing to do.")
        return 0
    labelled = has_safety_label({"labels": pr["labels"]["nodes"]})
    issue = f"repos/{repo}/issues/{number}"
    steps = {}
    if labelled:
        print(f"PR #{number} already carries {SAFETY_LABEL}; checking the queue only.")
    else:
        # Fails harmlessly when the label exists; a real problem shows up below.
        gh(
            *("label", "create", SAFETY_LABEL, "--repo", repo, "--color", "B60205"),
            *("--description", "Stopped by Claude safeguards; needs a human"),
            check=False,
        )
        steps["label"] = ("api", f"{issue}/labels", "-f", f"labels[]={SAFETY_LABEL}")
        steps["assign"] = (
            *("api", f"{issue}/assignees", "-f", f"assignees[]={ASSIGNEE}"),
        )
    for key, step, mutation in (
        ("autoMergeRequest", "disable auto-merge", "disablePullRequestAutoMerge"),
        ("mergeQueueEntry", "dequeue", "dequeuePullRequest"),
    ):
        if pr[key]:
            argument = "pullRequestId" if key == "autoMergeRequest" else "id"
            query = (
                f"mutation($id:ID!){{{mutation}(input:{{{argument}:$id}})"
                "{clientMutationId}}"
            )
            steps[step] = (
                *("api", "graphql", "-f", f"query={query}"),
                *("-f", f"id={pr['id']}"),
            )

    failed = []

    def run(step: str, args: tuple[str, ...]) -> None:
        result = gh(*args, check=False)
        print(f"PR #{number}: {step}: {'failed' if result.returncode else 'done'}")
        if result.returncode:
            failed.append(step)
            print(f"::error title=Safety flag {step} failed::{result.stderr.strip()}")

    for step, args in steps.items():
        run(step, args)
    if not labelled:
        body = COMMENT.format(
            category=f" (category `{category}`)" if category else "",
            failed=f" These steps failed: {', '.join(failed)}." if failed else "",
            run=f" [Agent run]({run_url})." if run_url else "",
        )
        run("comment", ("api", f"{issue}/comments", "-f", f"body={body}"))
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    find = commands.add_parser("detect", help="did this run end in a refusal?")
    find.add_argument("execution_file", type=Path)
    find.add_argument(
        "--prs", default="", help="comma-separated PRs the run may have worked on"
    )
    hand_over = commands.add_parser("apply", help="hand a PR to a human")
    hand_over.add_argument("--repo", required=True)
    hand_over.add_argument("--pr", type=int, required=True)
    hand_over.add_argument("--category", default="")
    hand_over.add_argument("--run-url", default="")
    args = parser.parse_args(argv)
    if args.command == "detect":
        candidates = [int(n) for n in args.prs.split(",") if n.strip()]
        return detect(args.execution_file, candidates, os.environ.get("GITHUB_OUTPUT"))
    return apply(args.repo, args.pr, args.category, args.run_url)


if __name__ == "__main__":
    sys.exit(main())
