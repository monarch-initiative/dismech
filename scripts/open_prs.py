"""List every open PR in small requests, shared by the PR Shepherd's scripts.

GitHub computes ``reviewDecision`` and ``mergeable`` per PR, so the time one
request takes grows with its page size, and GitHub ends a request after 10
seconds. ``gh pr list`` always asks for 100 PRs per request, which came within
a second of that just after a merge to ``main`` (#23909, #24037).

Stdlib only, like the scripts that import it.
"""

from __future__ import annotations

import json
import subprocess
import sys
from collections.abc import Callable

PAGE_SIZE = 25
# Fields that GraphQL returns as connections; the rest are plain values with the
# same name in GraphQL and in `gh --json`.
CONNECTIONS = {
    "assignees": "assignees(first: 100) { nodes { login } }",
    "labels": "labels(first: 100) { nodes { name } }",
}
QUERY = """
query($owner: String!, $name: String!, $base: String!, $pageSize: Int!,
      $endCursor: String) {
  repository(owner: $owner, name: $name) {
    pullRequests(states: OPEN, baseRefName: $base, first: $pageSize,
                 after: $endCursor,
                 orderBy: {field: CREATED_AT, direction: DESC}) {
      pageInfo { hasNextPage endCursor }
      nodes { %s }
    }
  }
}
"""


def run_gh(
    args: list[str], *, env: dict[str, str] | None = None, timeout: float | None = None
) -> str:
    """Run ``gh`` and return its stdout.

    A failure prints gh's own stderr before raising, because the exception's
    message names only the command and the exit code.
    """
    result = subprocess.run(
        ["gh", *args],
        check=False,
        capture_output=True,
        text=True,
        env=env,
        timeout=timeout,
    )
    if result.returncode:
        print(result.stderr, file=sys.stderr)
    result.check_returncode()
    return result.stdout


def build_query(fields: str) -> str:
    """Return the listing query for comma-separated ``gh --json`` field names.

    >>> "nodes { number labels(first: 100) { nodes { name } } }" in build_query(
    ...     "number,labels"
    ... )
    True
    """
    return QUERY % " ".join(CONNECTIONS.get(f, f) for f in fields.split(","))


def list_open_prs(
    repo: str, base: str, fields: str, *, gh: Callable[[list[str]], str] = run_gh
) -> list[dict]:
    """List every open PR on ``base``, in ``gh pr view --json`` shape."""
    owner, _, name = repo.partition("/")
    pages = json.loads(
        gh(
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
                f"base={base}",
                "-F",
                f"pageSize={PAGE_SIZE}",
                "-f",
                f"query={build_query(fields)}",
            ]
        )
    )
    return [
        {k: v["nodes"] if k in CONNECTIONS else v for k, v in pr.items()}
        for page in pages
        for pr in page["data"]["repository"]["pullRequests"]["nodes"]
    ]
