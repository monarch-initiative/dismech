"""Tests for detecting safeguard refusals and handing the PR to a human.

``refused.json`` and ``recovered.json`` are trimmed from real curation-scanner
execution logs: one run that ended in a refusal, and one that Claude Code
continued on a fallback model.
"""

import json
import subprocess
from pathlib import Path

import pytest
import safety_flag
import yaml

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "safety_flag"
CURRENT_WORDING = (
    "API Error: Opus 5.6's safeguards flagged this message "
    "(https://www.anthropic.com/legal/aup). Details: `[bio]`"
)


def fixture(name):
    return safety_flag.load_events(FIXTURES / name)


def result(**fields):
    return {"type": "result", "subtype": "success", "is_error": False} | fields


def assistant(**fields):
    message = {"stop_reason": None, "content": []} | fields.pop("message", {})
    return {"type": "assistant", "parent_tool_use_id": None, "message": message} | (
        fields
    )


def shell(command):
    block = {"type": "tool_use", "name": "Bash", "input": {"command": command}}
    return assistant(message={"content": [block]})


def test_real_refusal_is_detected():
    events = fixture("refused.json")
    assert safety_flag.ended_in_refusal(events)
    assert safety_flag.refusal_category(events) == "bio"


def test_recovery_on_a_fallback_model_is_not_a_hit():
    assert not safety_flag.ended_in_refusal(fixture("recovered.json"))


@pytest.mark.parametrize(
    ("events", "expected"),
    [
        ([result(is_error=True, result=CURRENT_WORDING)], True),
        ([result(stop_reason="refusal")], True),
        # A review of this very code quotes the message in an ordinary report.
        ([result(result=f"The PR matches {CURRENT_WORDING}")], False),
        ([result(is_error=True, result="You've hit your weekly limit")], False),
        # Killed before a result event was written.
        ([assistant(message={"stop_reason": "refusal"})], True),
        ([{"type": "system", "subtype": "model_refusal_no_fallback"}], True),
        ([assistant(message={"stop_reason": "refusal"}), assistant()], False),
        # A refused subagent does not stop its parent.
        (
            [
                assistant(),
                assistant(message={"stop_reason": "refusal"}, parent_tool_use_id="t"),
            ],
            False,
        ),
        ([], False),
    ],
)
def test_outcome_decides(events, expected):
    assert safety_flag.ended_in_refusal(events) is expected


def test_stream_json_with_noise_and_a_truncated_line(tmp_path):
    log = tmp_path / "log"
    row = json.dumps(result(stop_reason="refusal"))
    log.write_text(f'warning: noise\n{row}\n{{"type": "resu')
    assert safety_flag.load_events(log) == [json.loads(row)]


@pytest.mark.parametrize(
    ("commands", "candidates", "expected"),
    [
        (["gh pr checkout 101", "just validate x.yaml"], [101, 102], 101),
        (["gh pr checkout 101", "gh pr view 102"], [101, 102], 102),
        (["gh pr view 101", "for n in 101 102; do :; done"], [101, 102], 101),
        (["for n in 101 102; do :; done"], [101, 102], None),
        (["gh pr view 1015"], [101, 102], None),
        ([], [101], 101),
        (["gh pr view 101"], [], None),
    ],
)
def test_pr_attribution(commands, candidates, expected):
    events = [shell(command) for command in commands]
    assert safety_flag.pr_being_worked_on(events, candidates) == expected


def test_detect_writes_outputs_only_on_a_hit(tmp_path, monkeypatch):
    output = tmp_path / "out"
    monkeypatch.setenv("GITHUB_OUTPUT", str(output))

    def detect(name):
        return safety_flag.main(["detect", str(FIXTURES / name), "--prs", "7"])

    assert detect("recovered.json") == 0
    assert detect("absent.json") == 0
    assert not output.exists()
    assert detect("refused.json") == 0
    assert output.read_text() == "pr_number=7\ncategory=bio\n"


@pytest.fixture
def github(monkeypatch):
    """Record ``gh`` calls against one fake PR; ``fail`` makes a call error."""
    state = {
        "pr": {
            "id": "PR_node",
            "state": "OPEN",
            "labels": {"nodes": []},
            "autoMergeRequest": None,
            "mergeQueueEntry": None,
        },
        "calls": [],
        "fail": "",
    }

    def gh(*args, check=True):
        text = " ".join(args)
        if "query(" in text:
            body = {"data": {"repository": {"pullRequest": state["pr"]}}}
            return subprocess.CompletedProcess(args, 0, json.dumps(body), "")
        state["calls"].append(text)
        failed = bool(state["fail"]) and state["fail"] in text
        return subprocess.CompletedProcess(args, int(failed), "", "boom")

    monkeypatch.setattr(safety_flag, "gh", gh)
    return state


def test_apply_hands_the_pr_over(github):
    github["pr"] |= {
        "autoMergeRequest": {"enabledAt": "x"},
        "mergeQueueEntry": {"id": "q"},
    }
    assert safety_flag.apply("o/r", 7, "bio", "https://run") == 0
    _, label, assign, auto, dequeue, comment = github["calls"]
    assert "issues/7/labels" in label and "safety-flagged" in label
    assert "assignees[]=cmungall" in assign
    assert "disablePullRequestAutoMerge(input:{pullRequestId:$id})" in auto
    assert "dequeuePullRequest(input:{id:$id})" in dequeue
    assert "category `bio`" in comment and "https://run" in comment


def test_apply_skips_queue_steps_that_do_not_apply(github):
    assert safety_flag.apply("o/r", 7, "", "") == 0
    assert not any("mutation" in call for call in github["calls"])


@pytest.mark.parametrize(
    "change",
    [{"state": "MERGED"}, {"labels": {"nodes": [{"name": "safety-flagged"}]}}],
)
def test_apply_is_a_no_op_when_done_or_closed(github, change):
    github["pr"] |= change
    assert safety_flag.apply("o/r", 7, "bio", "") == 0
    assert github["calls"] == []


def test_one_failed_step_does_not_stop_the_others(github):
    github["fail"] = "assignees"
    assert safety_flag.apply("o/r", 7, "bio", "") == 1
    assert "/comments" in github["calls"][-1]
    assert "These steps failed: assign." in github["calls"][-1]


def test_rerun_dequeues_a_labelled_pr_without_repeating_the_rest(github):
    github["pr"] |= {
        "labels": {"nodes": [{"name": "safety-flagged"}]},
        "mergeQueueEntry": {"id": "q"},
    }
    assert safety_flag.apply("o/r", 7, "bio", "") == 0
    (call,) = github["calls"]
    assert "dequeuePullRequest" in call


@pytest.mark.parametrize(
    ("workflow", "job"),
    [
        ("pr-shepherd.yml", "shepherd"),
        ("claude-code-review.yml", "claude-review"),
        ("claude.yml", "claude"),
        ("dragon-ai.yml", "respond-to-mention"),
    ],
)
def test_workflows_check_and_hand_over(workflow, job):
    path = ROOT / ".github" / "workflows" / workflow
    jobs = yaml.safe_load(path.read_text(encoding="utf-8"))["jobs"]
    steps = jobs[job]["steps"]
    check = next(step for step in steps if step.get("id") == "safety")
    checkout = steps[steps.index(check) - 1]
    assert check["if"] == checkout["if"] == "always()"
    # Never the PR's own copy of the script.
    assert checkout["with"]["ref"] == "${{ github.event.repository.default_branch }}"
    assert jobs[job]["outputs"]["safety-pr"] == "${{ steps.safety.outputs.pr_number }}"
    handover = jobs["flag-safety"]
    assert handover["needs"] == job
    assert handover["uses"] == "./.github/workflows/apply-safety-flag.yml"


@pytest.mark.parametrize(
    ("workflow", "job"),
    [
        ("claude-code-review.yml", "claude-review"),
        ("claude.yml", "claude"),
        ("dragon-ai.yml", "check-mention"),
    ],
)
def test_event_triggers_skip_labelled_prs(workflow, job):
    path = ROOT / ".github" / "workflows" / workflow
    condition = yaml.safe_load(path.read_text(encoding="utf-8"))["jobs"][job]["if"]
    for source in ("pull_request", "issue"):
        labels = f"github.event.{source}.labels.*.name"
        assert f"!contains({labels}, '{safety_flag.SAFETY_LABEL}')" in condition
