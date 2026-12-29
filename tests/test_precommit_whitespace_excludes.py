"""The whitespace fixers leave alone files whose bytes come from elsewhere (#16948).

``end-of-file-fixer`` and ``trailing-whitespace`` share one ``exclude`` pattern
in ``.pre-commit-config.yaml``. It lists the directories whose content is
produced by something other than a person editing it: generated schema docs
and site pages, checksum-addressed hypothesis artifacts, and
``references_cache/``, the records ``just fetch-reference`` writes.

The cache was missing from that list. MEDLINE wraps abstract and affiliation
lines after a trailing space, and committed records are never rewritten for
whitespace (#9963), so trailing-whitespace rewrote any staged record carrying
those spaces -- and only in part, because ``--markdown-linebreak-ext=md`` keeps
a two-space line end. end-of-file-fixer likewise added a final newline the
fetcher does not write (#11344). pre-commit does not run in CI, so nothing else
would notice a directory dropping out of the pattern; these tests are the check.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
WHITESPACE_FIXERS = ("end-of-file-fixer", "trailing-whitespace")


def _fixer_excludes() -> dict[str, str]:
    config = yaml.safe_load((ROOT / ".pre-commit-config.yaml").read_text())
    return {
        hook["id"]: hook.get("exclude", "^$")  # pre-commit's default exclude
        for repo in config["repos"]
        for hook in repo.get("hooks", [])
        if hook["id"] in WHITESPACE_FIXERS
    }


def _excluded(fixer: str, path: str) -> bool:
    # pre-commit drops a staged file when ``re.search(exclude, path)`` matches
    # its repository-relative path.
    return re.search(_fixer_excludes()[fixer], path) is not None


def test_both_whitespace_fixers_are_configured():
    assert sorted(_fixer_excludes()) == sorted(WHITESPACE_FIXERS)


def test_the_two_fixers_share_one_exclusion():
    """A path excluded from one fixer and not the other is still rewritten."""
    excludes = _fixer_excludes()
    assert excludes["end-of-file-fixer"] == excludes["trailing-whitespace"]


HYPOTHESIS = "kb/hypotheses/ADNP-Related_Syndrome/nmd_escape_truncation_branch"

# One real file from each directory the fixers must not touch. They are read
# from disk so that renaming a directory fails here rather than leaving the
# pattern pointing at a path that no longer exists.
NOT_FIXED = [
    "references_cache/PMID_40651286.md",
    "docs/schema/classes/AgentLifeCycle.md",
    "elements/404.html",
    f"{HYPOTHESIS}/openscientist_artifacts/final_report.html",
]

# Files beside them that are written or edited in the repository, which the
# fixers should still clean.
FIXED = [
    "kb/disorders/Asthma.yaml",
    "docs/quality-control.md",
    "src/dismech/reference_cache_quote.py",
    f"{HYPOTHESIS}/assessments/openscientist-assessment-by-claude-code.yaml",
]


@pytest.mark.parametrize("fixer", WHITESPACE_FIXERS)
@pytest.mark.parametrize("path", NOT_FIXED)
def test_fixers_skip_generated_and_fetched_files(fixer, path):
    assert (ROOT / path).is_file(), f"{path} is gone; update NOT_FIXED and the exclude"
    assert _excluded(fixer, path), f"{fixer} would rewrite {path}"


@pytest.mark.parametrize("fixer", WHITESPACE_FIXERS)
@pytest.mark.parametrize("path", FIXED)
def test_fixers_still_clean_files_edited_here(fixer, path):
    assert (ROOT / path).is_file(), f"{path} is gone; pick another file edited here"
    assert not _excluded(fixer, path), f"{fixer} would skip {path}"


def test_ci_runs_these_tests_when_the_config_changes():
    """Otherwise a PR editing only the pattern would never run this file."""
    workflow = yaml.safe_load((ROOT / ".github/workflows/main.yaml").read_text())
    steps = [step for job in workflow["jobs"].values() for step in job.get("steps", [])]
    filters = yaml.safe_load(
        next(step["with"]["filters"] for step in steps if step.get("id") == "changes")
    )
    assert ".pre-commit-config.yaml" in filters["python"]
