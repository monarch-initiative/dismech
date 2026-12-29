"""Tests for the open-PR listing shared by the PR Shepherd's scripts."""

import json
import subprocess

import open_prs
import pytest


def page(*nodes):
    return {"data": {"repository": {"pullRequests": {"nodes": list(nodes)}}}}


def test_listing_reads_every_page_in_small_requests():
    calls = []

    def fake_gh(args):
        calls.append(args)
        return json.dumps(
            [
                page(
                    {
                        "number": 2,
                        "assignees": {"nodes": [{"login": "cmungall"}]},
                        "labels": {"nodes": []},
                    }
                ),
                page(
                    {
                        "number": 1,
                        "assignees": {"nodes": []},
                        "labels": {"nodes": [{"name": "infra"}]},
                    }
                ),
            ]
        )

    prs = open_prs.list_open_prs("o/r", "main", "number,assignees,labels", gh=fake_gh)

    # The shape `gh pr view --json` returns, which every caller reads.
    assert prs == [
        {"number": 2, "assignees": [{"login": "cmungall"}], "labels": []},
        {"number": 1, "assignees": [], "labels": [{"name": "infra"}]},
    ]
    (call,) = calls
    assert "--paginate" in call
    assert "owner=o" in call and "name=r" in call and "base=main" in call
    # `gh pr list` asks for 100 per request, close to GitHub's limit (#23909).
    assert f"pageSize={open_prs.PAGE_SIZE}" in call
    assert open_prs.PAGE_SIZE <= 25


def test_query_requests_exactly_the_named_fields():
    query = open_prs.build_query("number,mergeable,labels")
    assert "nodes { number mergeable labels(first: 100) { nodes { name } } }" in query
    assert "reviewDecision" not in query


def test_gh_failure_prints_stderr_and_raises(monkeypatch, capsys):
    monkeypatch.setattr(
        open_prs.subprocess,
        "run",
        lambda args, **_: subprocess.CompletedProcess(
            args, 1, stdout="", stderr="HTTP 502: Bad Gateway"
        ),
    )
    with pytest.raises(subprocess.CalledProcessError) as raised:
        open_prs.run_gh(["pr", "view", "1"])
    assert raised.value.stderr == "HTTP 502: Bad Gateway"
    assert "HTTP 502: Bad Gateway" in capsys.readouterr().err
