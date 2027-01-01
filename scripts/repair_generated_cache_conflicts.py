#!/usr/bin/env python3
"""Repair additive CSV cache conflicts without checking out or executing PR code.

Run on a trusted main checkout. A private index overlays verified cache rows on
Git's merge result; everything else must retain that result's exact blob/mode.
Only a head-pinned fast-forward push of a two-parent merge commit is permitted.
Requires Git >= 2.38. Dry-run performs the same planning without remote writes.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

from generated_cache_merge import UnsafeMerge, is_supported_cache_path, merge_cache_csv
from open_prs import list_open_prs, run_gh
from pr_shepherd_policy import agent_candidate_decision

OID = re.compile(r"[0-9a-f]{40}(?:[0-9a-f]{24})?\Z")
# Root-level JSON caches are never merge inputs: a repair may only carry main's
# version forward. Inspect tree metadata only; in particular, the retired shared
# dataset cache must never be opened.
PROTECTED_CACHE = re.compile(r"cache/[^/]+\.json\Z")
FIELDS = (
    "number,labels,assignees,baseRefName,headRefName,headRefOid,"
    "isCrossRepository,state,mergeable,updatedAt"
)
# GitHub computes mergeability lazily and answers UNKNOWN until it has finished,
# so a PR can be listed as a candidate and examined without ever having been
# answered. Asking is itself what starts the computation, which is why a single
# read so often returns UNKNOWN. Wait briefly before deciding, and never let an
# unanswered PR be reported as merge-clean: that reading made the job inert
# across 212 candidates in one sweep without saying so.
MERGEABILITY_TRIES = 5
MERGEABILITY_BACKOFF = (2.0, 4.0, 8.0, 16.0)
UNRESOLVED_MERGEABILITY = "mergeability not yet computed; will retry next sweep"
# The per-PR wait says nothing about whether a sweep finishes, so the waiting is
# capped for the whole run, not per PR. A sweep starts from PRs already listed as
# conflicting, but a merge to main partway through makes them all UNKNOWN again;
# candidates past the cap then defer at once and are reconsidered next sweep.
#
# The allowance buys reads as well as sleep: a candidate that keeps the budget
# alive is read up to MERGEABILITY_TRIES times instead of once.
SWEEP_WAIT_BUDGET = 45.0


class WaitBudget:
    """Sleep allowance shared by every candidate in one sweep."""

    def __init__(self, seconds: float) -> None:
        self.remaining = max(0.0, seconds)

    def sleep(self, seconds: float) -> bool:
        """Sleep up to ``seconds``; False once the sweep's allowance is gone."""
        allowed = min(seconds, self.remaining)
        if allowed <= 0:
            return False
        self.remaining -= allowed
        time.sleep(allowed)
        return True


def process_env(*, write: bool = False) -> dict[str, str]:
    env = os.environ.copy()
    writer = env.pop("GH_CACHE_REPAIR_TOKEN", "")
    if write:
        if not writer:
            raise UnsafeMerge("write token is missing")
        env["GH_TOKEN"] = writer
    # Never inherit a caller's index, custom drivers, hooks, or signing config.
    for key in list(env):
        if key.startswith("GIT_"):
            env.pop(key)
    env.update(
        GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT="0"
    )
    return env


class GitRepo:
    def __init__(self, path: Path):
        self.path = path

    def git(
        self,
        *args: str,
        input: bytes | None = None,
        check: bool = True,
        env: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess:
        return subprocess.run(
            [
                "git",
                "-C",
                str(self.path),
                "-c",
                "core.hooksPath=/dev/null",
                "-c",
                "commit.gpgSign=false",
                "-c",
                "core.attributesFile=/dev/null",
                *args,
            ],
            input=input,
            check=check,
            capture_output=True,
            env=env if env is not None else process_env(),
            timeout=180,
        )

    def tree(self, revision: str) -> dict[str, tuple[str, str]]:
        rows = self.git("ls-tree", "-rz", revision).stdout.split(b"\0")
        result = {}
        for row in filter(None, rows):
            info, path = row.split(b"\t", 1)
            mode, _kind, oid = info.decode("ascii").split()
            result[path.decode("utf-8")] = (mode, oid)
        return result


@dataclass(frozen=True)
class MergePlan:
    tree: str
    head: str
    base: str
    paths: tuple[str, ...]


def _merge_output(data: bytes) -> tuple[str, dict[str, dict[int, tuple[str, str]]]]:
    """Read NUL-delimited stages AND diagnostics; reject non-content conflicts."""
    fields = data.split(b"\0")
    tree = fields.pop(0).decode("ascii")
    if not OID.fullmatch(tree):
        raise UnsafeMerge("merge-tree returned no valid tree")
    stages: dict[str, dict[int, tuple[str, str]]] = {}
    while fields and fields[0]:
        info, path_bytes = fields.pop(0).split(b"\t", 1)
        mode, oid, stage = info.decode("ascii").split()
        path = path_bytes.decode("utf-8")
        by_stage = stages.setdefault(path, {})
        if int(stage) in by_stage or not OID.fullmatch(oid):
            raise UnsafeMerge("invalid merge stages")
        by_stage[int(stage)] = (mode, oid)
    if fields:
        fields.pop(0)
    while fields and fields[0]:
        count = int(fields.pop(0))
        if count < 1 or len(fields) < count + 2:
            raise UnsafeMerge("invalid merge diagnostic")
        paths = [fields.pop(0).decode("utf-8") for _ in range(count)]
        kind = fields.pop(0).decode("utf-8")
        fields.pop(0)  # Human-readable text is data, never shell input.
        if kind == "Auto-merging":
            continue
        if kind not in {"CONFLICT (contents)", "CONFLICT (add/add)"}:
            raise UnsafeMerge(f"unsupported merge diagnostic: {kind}")
        if any(path not in stages for path in paths):
            raise UnsafeMerge("conflict diagnostic has no matching stages")
    if any(fields):
        raise UnsafeMerge("unparsed merge diagnostics")
    return tree, stages


def build_merge(repo: GitRepo, head: str, base: str) -> MergePlan:
    """Plan an all-or-nothing resolution; never change HEAD, refs or worktree."""
    if not OID.fullmatch(head) or not OID.fullmatch(base):
        raise UnsafeMerge("expected full commit IDs")
    ancestors = repo.git("merge-base", "--all", head, base).stdout.decode().split()
    if len(ancestors) != 1:
        raise UnsafeMerge("expected exactly one merge base")
    trees = [repo.tree(rev) for rev in (ancestors[0], head, base)]
    all_paths = set().union(*trees)
    for path in all_paths:
        ancestor_entry, head_entry, base_entry = (t.get(path) for t in trees)
        if PROTECTED_CACHE.fullmatch(path):
            # Trusted main rewrites these files (the page build does) and deletes
            # them. When the PR left the file alone, or already matches main, Git
            # takes main's version from tree metadata. Only a change made by the
            # PR itself fails closed.
            if head_entry in (ancestor_entry, base_entry):
                continue
            raise UnsafeMerge(f"protected cache changed: {path}")
        # Refuse conflicts that file lists alone show cannot be repaired. Merging
        # first can take minutes: Git downloads and merges every file changed on
        # both sides, and reads every file main added to look for renames.
        if ancestor_entry is None:
            if (
                None not in (head_entry, base_entry)
                and head_entry != base_entry
                and not is_supported_cache_path(path)
            ):
                raise UnsafeMerge(f"added differently on both sides: {path}")
        elif None in (head_entry, base_entry) and ancestor_entry not in (
            head_entry,
            base_entry,
        ):
            raise UnsafeMerge(f"deleted or renamed, and changed on both sides: {path}")
    merged = repo.git("merge-tree", "--write-tree", "-z", head, base, check=False)
    if merged.returncode == 0:
        raise UnsafeMerge("no conflicts to repair")
    if merged.returncode != 1:
        raise UnsafeMerge("merge-tree failed (Git >= 2.38 is required)")
    initial_tree, stages = _merge_output(merged.stdout)
    if not stages or any(not is_supported_cache_path(path) for path in stages):
        raise UnsafeMerge(
            "conflicts include unsupported paths; leave them for the shepherd"
        )

    # Check EVERY path before reading or generating ANY replacement blob.
    for path, entries in stages.items():
        expected = {i: tree[path] for i, tree in enumerate(trees, 1) if path in tree}
        if entries != expected or set(entries) not in ({1, 2, 3}, {2, 3}):
            raise UnsafeMerge(f"rename/deletion or unexpected stages: {path}")
        if any(mode != "100644" for mode, _ in entries.values()):
            raise UnsafeMerge(f"non-regular cache or mode change: {path}")
    replacements = {}
    for path, entries in stages.items():
        blobs = {
            i: repo.git("cat-file", "blob", oid).stdout
            for i, (_, oid) in entries.items()
        }
        # merge-tree was given (head, base), so stage 3 is trusted main: a term
        # both sides cached with different timestamps keeps main's row.
        replacements[path] = merge_cache_csv(
            path, blobs.get(1), blobs[2], blobs[3], base_branch_side="theirs"
        )

    with tempfile.TemporaryDirectory(prefix="cache-merge-index-") as tmp:
        env = process_env()
        env["GIT_INDEX_FILE"] = str(Path(tmp) / "index")
        repo.git("read-tree", initial_tree, env=env)
        for path, content in replacements.items():
            oid = (
                repo.git("hash-object", "-w", "--stdin", input=content)
                .stdout.decode()
                .strip()
            )
            repo.git("update-index", "--cacheinfo", f"100644,{oid},{path}", env=env)
        # Without --missing-ok, git would download every file in the tree, which
        # takes minutes in the job's clone without file contents.
        tree = repo.git("write-tree", "--missing-ok", env=env).stdout.decode().strip()
    before, after = repo.tree(initial_tree), repo.tree(tree)
    for path in set(before) | set(after):
        if path not in replacements and before.get(path) != after.get(path):
            raise UnsafeMerge(f"unexpected change outside resolved caches: {path}")
    # Git can merge disjoint case variants without noticing the collision.
    folded = [path.casefold() for path in after]
    if len(folded) != len(set(folded)):
        raise UnsafeMerge("merged tree has case-colliding paths")
    return MergePlan(tree, head, base, tuple(sorted(replacements)))


def gh(*args: str) -> object:
    return json.loads(run_gh(list(args), env=process_env(), timeout=60))


def current_pr(repo: str, number: int) -> dict:
    return gh(
        "pr",
        "view",
        str(number),
        "--repo",
        repo,
        "--json",
        FIELDS + ",statusCheckRollup",
    )


def eligibility_guard(pr: dict) -> None:
    """Refusals that do not depend on GitHub having computed mergeability."""
    decision = agent_candidate_decision(pr)
    if not decision.eligible:
        raise UnsafeMerge(decision.reason)
    if pr.get("isCrossRepository") is not False:
        raise UnsafeMerge("head must belong to this repository")
    if pr.get("headRefName") == "main" or not OID.fullmatch(pr.get("headRefOid", "")):
        raise UnsafeMerge("invalid head branch or SHA")


def settled_pr(repo: str, number: int, budget: WaitBudget) -> dict:
    """Read a PR, waiting briefly for GitHub to finish computing mergeability.

    Raises rather than returning an UNKNOWN PR, so an unanswered candidate is
    left for a later sweep instead of being mistaken for one that merges
    cleanly. Waiting stops at the per-PR try limit or when the sweep's shared
    allowance runs out, whichever comes first. Mergeability can stay UNKNOWN for
    far longer than either, so giving up is an ordinary outcome, not an error.
    """
    for attempt in range(MERGEABILITY_TRIES):
        pr = current_pr(repo, number)
        if attempt == 0:
            # Never spend the sweep's allowance on a PR refused on other grounds.
            eligibility_guard(pr)
        if pr.get("mergeable") != "UNKNOWN":
            return pr
        if attempt + 1 == MERGEABILITY_TRIES:
            break
        if not budget.sleep(MERGEABILITY_BACKOFF[attempt]):
            break
    raise UnsafeMerge(UNRESOLVED_MERGEABILITY)


def repair_guard(pr: dict) -> None:
    eligibility_guard(pr)
    if pr.get("mergeable") == "UNKNOWN":
        raise UnsafeMerge(UNRESOLVED_MERGEABILITY)
    if pr.get("mergeable") != "CONFLICTING":
        raise UnsafeMerge("PR is not currently conflicting")
    if not isinstance(pr.get("statusCheckRollup"), list):
        raise UnsafeMerge("checks were not returned")
    for check in pr["statusCheckRollup"]:
        if not isinstance(check, dict):
            raise UnsafeMerge("malformed check metadata")
        if "status" in check:
            if check["status"] != "COMPLETED" or not check.get("conclusion"):
                raise UnsafeMerge("checks are unfinished or incomplete")
        elif check.get("state") not in {"SUCCESS", "FAILURE", "ERROR"}:
            raise UnsafeMerge("status context is unfinished or incomplete")


def main_sha(repo: str) -> str:
    sha = gh("api", f"repos/{repo}/git/ref/heads/main")["object"]["sha"]
    if not OID.fullmatch(sha):
        raise UnsafeMerge("main lookup returned no SHA")
    return sha


def repair_one(
    local: GitRepo,
    repo: str,
    number: int,
    *,
    dry_run: bool,
    budget: WaitBudget | None = None,
) -> str:
    pr = settled_pr(repo, number, budget or WaitBudget(SWEEP_WAIT_BUDGET))
    repair_guard(pr)
    head, branch, base = pr["headRefOid"], pr["headRefName"], main_sha(repo)
    ref = f"refs/heads/{branch}"
    local.git("check-ref-format", ref)
    url = f"https://github.com/{repo}.git"
    # Fetch objects only, with the discovery token. No PR checkout, hooks,
    # project install, generator, or test ever executes in this writer job.
    local.git(
        "-c",
        "credential.helper=!gh auth git-credential",
        "fetch",
        "--no-tags",
        "--no-write-fetch-head",
        "--filter=blob:none",
        "origin",
        head,
        base,
    )
    plan = build_merge(local, head, base)
    if dry_run:
        return f"WOULD REPAIR {', '.join(plan.paths)} at {head[:12]}"

    fresh = current_pr(repo, number)
    repair_guard(fresh)
    if (
        fresh["headRefOid"] != head
        or fresh["headRefName"] != branch
        or main_sha(repo) != base
    ):
        raise UnsafeMerge(
            "head, branch, or main changed during planning; retry next sweep"
        )
    # An ordinary merge commit retains both histories. The explicit lease below
    # is compare-and-swap, not permission to rewrite history: the parent and
    # ancestry checks prove the update fast-forwards exactly the expected head.
    # A normal push alone misses a concurrent rewind or branch recreation.
    commit = (
        local.git(
            "-c",
            "user.name=PR Shepherd",
            "-c",
            "user.email=41898282+github-actions[bot]@users.noreply.github.com",
            "commit-tree",
            plan.tree,
            "-p",
            head,
            "-p",
            base,
            input=b"Merge main: preserve additive generated cache rows from both branches\n",
        )
        .stdout.decode()
        .strip()
    )
    parents = (
        local.git("rev-list", "--parents", "-n", "1", commit).stdout.decode().split()
    )
    if parents != [commit, head, base]:
        raise UnsafeMerge("unexpected merge commit parents")
    local.git("merge-base", "--is-ancestor", head, commit)
    local.git(
        "-c",
        "credential.helper=!gh auth git-credential",
        "push",
        "--porcelain",
        f"--force-with-lease={ref}:{head}",
        url,
        f"{commit}:{ref}",
        env=process_env(write=True),
    )
    return f"REPAIRED {', '.join(plan.paths)}; pushed {commit[:12]}, fresh CI/review follows"


def conflicting_prs(repo: str) -> tuple[list[dict], int]:
    """Return the eligible conflicting PRs, oldest first, and how many are UNKNOWN.

    Just after a merge to main nearly every PR is listed as UNKNOWN. The first
    listing makes GitHub start computing, so the answers come from a second one.
    Two listings take under a minute; reading each PR took about a second apiece.
    """
    for _ in range(2):
        prs = list_open_prs(
            repo,
            "main",
            FIELDS,
            gh=lambda command: run_gh(command, env=process_env()),
        )
    eligible = [pr for pr in prs if agent_candidate_decision(pr).eligible]
    conflicting = [pr for pr in eligible if pr.get("mergeable") == "CONFLICTING"]
    conflicting.sort(key=lambda pr: (pr.get("updatedAt", ""), pr["number"]))
    return conflicting, sum(pr.get("mergeable") == "UNKNOWN" for pr in eligible)


def changes_no_cache(local: GitRepo, head: str) -> bool:
    """Whether the PR changed no supported cache, so no conflict is repairable.

    Uses only local commits and trees. False when Git cannot tell.
    """
    diff = local.git(
        "diff", "--name-only", "--no-renames", "-z", f"HEAD...{head}", check=False
    )
    paths = diff.stdout.decode("utf-8").split("\0")
    return diff.returncode == 0 and not any(map(is_supported_cache_path, paths))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", required=True)
    parser.add_argument("--specific-pr", type=int)
    parser.add_argument("--max-repairs", type=int, default=3)
    parser.add_argument(
        "--max-wait-seconds",
        type=float,
        default=SWEEP_WAIT_BUDGET,
        help="total seconds this sweep may spend waiting for mergeability",
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repo):
        parser.error("expected owner/repository")
    if args.max_repairs < 0 or (args.specific_pr is not None and args.specific_pr < 1):
        parser.error("invalid repair limit or PR number")
    if args.max_wait_seconds < 0:
        parser.error("invalid mergeability wait budget")
    if args.max_repairs == 0:
        return 0
    if not args.dry_run and not os.environ.get("GH_CACHE_REPAIR_TOKEN"):
        parser.error("execution requires GH_CACHE_REPAIR_TOKEN")
    lines, repaired, errors = [], 0, 0
    if args.specific_pr:
        prs = [{"number": args.specific_pr}]
    else:
        prs, unanswered = conflicting_prs(args.repo)
        if unanswered:
            lines.append(f"{unanswered} PRs: {UNRESOLVED_MERGEABILITY}")
            print(lines[-1], flush=True)
    local = GitRepo(Path.cwd())
    if not args.specific_pr and prs:
        # One request for all of them is much cheaper than one each. It is only
        # a shortcut: if it fails or is slow, repair_one still fetches exactly
        # what it needs.
        try:
            local.git(
                "fetch",
                "--no-tags",
                "--no-write-fetch-head",
                "--filter=blob:none",
                "origin",
                *(pr["headRefOid"] for pr in prs),
                check=False,
            )
        except subprocess.TimeoutExpired:
            print("Bulk fetch timed out; fetching each PR separately.")
    budget = WaitBudget(args.max_wait_seconds)
    for pr in prs:
        if repaired >= args.max_repairs:
            lines.append(
                "Repair budget reached; remaining PRs will be reconsidered next sweep."
            )
            break
        number = pr["number"]
        try:
            if not args.specific_pr and changes_no_cache(local, pr["headRefOid"]):
                raise UnsafeMerge("PR changes no supported cache file")
            result = repair_one(
                local, args.repo, number, dry_run=args.dry_run, budget=budget
            )
            repaired += 1
        except UnsafeMerge as exc:
            result = f"DEFERRED: {exc}"
        except (subprocess.SubprocessError, ValueError, KeyError, OSError) as exc:
            # Never print command arguments/environment that might hold a token.
            result = f"ERROR: {type(exc).__name__}; no repair confirmed"
            errors += 1
        line = f"PR #{number}: {result}"
        print(line, flush=True)
        lines.append(line)
    summary = (
        "Generated cache conflict repair\n\n"
        + "\n".join(lines or ["No candidates."])
        + "\n"
    )
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as handle:
            handle.write(summary)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
