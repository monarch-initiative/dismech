#!/usr/bin/env python3
"""Run the PR gate's reference validation over the whole KB, report-only (#13958).

Quoted text is compared with ``references_cache/`` only in the pull request that
touches its file. A quote that was wrong when written, or that stopped matching
when its cache file was regenerated, therefore stays on ``main`` until some
unrelated change happens to touch that entry. The nightly sweep runs this script
so that the backlog is visible.

It calls the same validator with the same options as ``validate-disorders`` and
its siblings, and leaves out their schema and term phases. Do not replace it
with the faster ``just count-verified-snippets``: that tool accepts a quote
whose words are joined together (``ofTRIP11are``), which is the defect #13958
reported, and it does not read ``references[].findings[].supporting_text``.

Findings are reported and the exit code is 0 unless ``--strict`` is given. The
exit code is 2, always, when the sweep did not cover what it was asked to: no
files, a file the validator could not read, no summary, or no snippet checked.
A sweep that checked nothing must not look like a clean one.

Usage:
    uv run python scripts/sweep_reference_validation.py [--strict] [FILE ...]
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path

VALIDATOR = "scripts/run_reference_validator.sh"
SCHEMA = "src/dismech/schema/dismech.yaml"
CONFIG = "conf/reference_validator_config.yaml"

#: KB directory -> the class its files validate against, as in the PR gate.
TARGET_CLASSES = {
    "kb/disorders": "Disease",
    "kb/modules": "Disease",
    "kb/comorbidities": "ComorbidityAssociation",
    "kb/groupings": "Grouping",
    "kb/module_collections": "ModuleCollection",
}

#: Message fragment -> the name a finding is counted under. First match wins.
KINDS = (
    ("Text part not found as substring", "quote not found in the cached text"),
    ("occurs only inside longer words", "quote starts or ends inside a word"),
    ("Title mismatch", "title differs from the cached title"),
    ("No content available", "cached reference has no text"),
    ("Could not fetch reference", "reference not cached and not fetchable"),
)
OTHER_KIND = "other"

_FILE_RE = re.compile(r"^Validating (.+) against schema ")
_ISSUE_RE = re.compile(r"^\s*\[(?:ERROR|WARN|WARNING)\] (.*)$")
_LOCATION_RE = re.compile(r"^\s*Location: (.*)$")
_REFERENCE_RE = re.compile(r"^\s*Reference: (.*)$")


class SweepError(Exception):
    """The sweep did not check what it was asked to check."""


@dataclass
class Finding:
    path: str
    message: str
    location: str = ""
    reference: str = ""

    @property
    def kind(self) -> str:
        return next((k for text, k in KINDS if text in self.message), OTHER_KIND)


@dataclass
class SweepResult:
    files: int = 0
    snippets: int = 0
    findings: list[Finding] = field(default_factory=list)


def _count(output: str, label: str) -> int | None:
    match = re.search(rf"^\s*{re.escape(label)}: ([\d,]+)\s*$", output, re.MULTILINE)
    return int(match.group(1).replace(",", "")) if match else None


def parse_output(output: str, expected_files: int) -> SweepResult:
    """Read one validator run; raise `SweepError` if it did not cover its input."""
    files = _count(output, "Files validated")
    snippets = _count(output, "Snippets checked")
    issues = _count(output, "Issues found")
    if files is None or snippets is None or issues is None:
        raise SweepError("the validator printed no summary, so it did not finish")
    if files != expected_files:
        unread = re.findall(r"^Error: (Could not read .*)$", output, re.MULTILINE)
        detail = f": {'; '.join(unread)}" if unread else ""
        raise SweepError(f"validated {files} of {expected_files} files{detail}")

    findings: list[Finding] = []
    path = ""
    for line in output.splitlines():
        if match := _FILE_RE.match(line):
            path = match.group(1)
        elif match := _ISSUE_RE.match(line):
            findings.append(Finding(path=path, message=match.group(1)))
        elif findings and (match := _LOCATION_RE.match(line)):
            findings[-1].location = match.group(1)
        elif findings and (match := _REFERENCE_RE.match(line)):
            findings[-1].reference = match.group(1)
    if len(findings) != issues:
        raise SweepError(
            f"the validator counted {issues} issues but {len(findings)} were read "
            "from its output; its format has probably changed"
        )
    return SweepResult(files=files, snippets=snippets, findings=findings)


def run_validator(files: Sequence[str], target_class: str) -> SweepResult:
    command = [
        VALIDATOR, "validate", "data", *files,
        "--schema", SCHEMA,
        "--target-class", target_class,
        "--config", CONFIG,
        "--no-full-text",
    ]  # fmt: skip
    done = subprocess.run(
        command,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    try:
        return parse_output(done.stdout, len(files))
    except SweepError:
        print("\n".join(done.stdout.splitlines()[-40:]), file=sys.stderr)
        raise


def collect(paths: Sequence[str]) -> dict[str, list[str]]:
    """Files to check per KB directory: ``paths``, or everything when empty."""
    groups: dict[str, list[str]] = {}
    if not paths:
        for directory in TARGET_CLASSES:
            files = sorted(
                str(p)
                for p in Path(directory).glob("*.yaml")
                if not p.name.endswith(".history.yaml")
            )
            if not files:
                raise SweepError(f"no YAML files found in {directory}")
            groups[directory] = files
        return groups
    for path in paths:
        directory = Path(path).parent.as_posix()
        if directory not in TARGET_CLASSES:
            raise SweepError(f"{path} is not in one of: {', '.join(TARGET_CLASSES)}")
        groups.setdefault(directory, []).append(path)
    return groups


def format_summary(results: dict[str, SweepResult]) -> str:
    """Markdown for the terminal and for the workflow run's summary page."""
    findings = [f for result in results.values() for f in result.findings]
    per_file = Counter(f.path for f in findings)
    lines = [
        "## Whole-KB reference validation",
        "",
        (
            f"{len(findings):,} finding(s) in {len(per_file):,} file(s); "
            f"{sum(r.snippets for r in results.values()):,} snippets checked in "
            f"{sum(r.files for r in results.values()):,} files."
        ),
        "",
        "| Directory | Files | Snippets checked | Findings |",
        "|---|---|---|---|",
    ]
    lines += [
        f"| {name} | {r.files:,} | {r.snippets:,} | {len(r.findings):,} |"
        for name, r in results.items()
    ]
    if findings:
        lines += ["", "| Finding | Count |", "|---|---|"]
        kinds = Counter(f.kind for f in findings)
        lines += [f"| {kind} | {n:,} |" for kind, n in kinds.most_common()]
        lines += ["", "| File | Findings |", "|---|---|"]
        ranked = sorted(per_file.items(), key=lambda item: (-item[1], item[0]))
        lines += [f"| {path} | {n} |" for path, n in ranked]
    return "\n".join(lines) + "\n"


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("files", nargs="*", help="KB files (default: the whole KB)")
    parser.add_argument("--strict", action="store_true", help="exit 1 on any finding")
    args = parser.parse_args(argv)

    results: dict[str, SweepResult] = {}
    try:
        for directory, files in collect(args.files).items():
            print(f"Checking {len(files)} file(s) in {directory} ...", flush=True)
            results[directory] = run_validator(files, TARGET_CLASSES[directory])
        if not any(result.snippets for result in results.values()):
            raise SweepError("no snippet was checked")
    except SweepError as exc:
        print(f"SWEEP INCOMPLETE: {exc}", file=sys.stderr)
        return 2

    findings = [f for result in results.values() for f in result.findings]
    for f in findings:
        print(f"{f.path}:{f.location}\n  {f.reference}\n  {f.message}")
    summary = format_summary(results)
    print(f"\n{summary}")
    if step_summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(step_summary, "a", encoding="utf-8") as handle:
            handle.write(summary)
    return 1 if args.strict and findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
