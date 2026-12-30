#!/usr/bin/env python3
"""Rename a deep-research report to the provider that actually produced it.

Run after a research recipe, so that an opt-in provider fallback cannot leave a
report named for a provider that did not write it. Does nothing unless the
report's frontmatter records ``fell_back: true``.

With ``--into DIR`` the report is a freshly staged run output, and it is moved
into DIR -- under the provider-aligned name, or under that name with the run
date appended when a report already holds it. A run never replaces an existing
report, its citations or its artifacts (dismech#12700); this is how every
research recipe places its output.

With ``-- <flags>`` at the end, the flags are the ones the run passed to
deep-research-client. The script then reads the placed report's frontmatter
and warns, on stderr, about each validation those flags asked for that the
report does not record as done: no ``reference_validation:`` or
``term_validation:`` block, or one saying ``status: failed``. Each warning ends
in the ``just`` recipe that fills the gap without re-running the provider
(dismech#18772). Warnings never change the exit code.

Usage:
    scripts/align_research_provider.py <report.md> --requested <provider slug>
    scripts/align_research_provider.py <report.md> --requested falcon --dry-run
    scripts/align_research_provider.py tmp/research-staging/x/Foo-deep-research-falcon.md \
        --requested falcon --into research
    scripts/align_research_provider.py tmp/research-staging/x/Foo-deep-research-falcon.md \
        --requested falcon --into research -- --ontology-config conf/dr_ontologies.yaml

Exits non-zero when a fallback happened but the report cannot be renamed
safely — a missing file, a provider slug that is not in the filename, a
destination that is already taken (in-place mode only), or a source that is
committed content this run did not write. That is deliberate: the file on disk is then
a report by one provider carrying another's name, which is the whole defect
this guards against.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from dismech.research_reports import (
    AlignmentError,
    align_report_provider,
    place_report,
    requested_validations,
    validation_warnings,
)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="The report the run just wrote.")
    parser.add_argument(
        "--requested",
        required=True,
        help="Provider slug the run asked for, as it appears in the filename.",
    )
    parser.add_argument(
        "--into",
        type=Path,
        help=(
            "Move the (staged) report into this directory without replacing "
            "anything already there."
        ),
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Say what would move without moving anything.",
    )
    return parser.parse_args(argv)


def split_client_args(argv: list[str]) -> tuple[list[str], list[str] | None]:
    """Split off the deep-research-client flags that follow a bare ``--``.

    Done by hand rather than as an argparse positional, which reads both "no
    ``--``" and "``--`` with nothing after it" as an empty list. The two mean
    different things: with no flags at all the client still validates
    references, which it does by default, while with no ``--`` the script was
    told nothing about the run and checks nothing.

    Returns:
        This script's own arguments, and the client's flags, or None when no
        ``--`` was given.
    """
    if "--" not in argv:
        return argv, None
    split = argv.index("--")
    return argv[:split], argv[split + 1 :]


def main(argv: list[str] | None = None) -> int:
    own_args, client_args = split_client_args(
        list(sys.argv[1:] if argv is None else argv)
    )
    args = parse_args(own_args)
    try:
        if args.into is not None:
            alignment = place_report(
                args.report, args.into, args.requested, dry_run=args.dry_run
            )
        else:
            alignment = align_report_provider(
                args.report, args.requested, dry_run=args.dry_run
            )
    except AlignmentError as error:
        print(f"error: {error}", file=sys.stderr)
        if args.into is not None:
            print(
                f"The run's output is still at {args.report}; nothing in "
                f"{args.into} was changed.",
                file=sys.stderr,
            )
        return 1

    verb = "would rename" if args.dry_run else "renamed"
    if args.into is not None:
        place_verb = "would place" if args.dry_run else "placed"
        print(f"{place_verb} report at {alignment.report}")
        if alignment.kept_alongside is not None:
            print(
                f"  {alignment.kept_alongside} already exists and was left "
                "untouched; the new report sits beside it under a dated name."
            )
    if alignment.fell_back:
        print(
            f"{args.requested} could not run this job; "
            f"{alignment.actual_provider} produced the report instead, so it is "
            f"named for {alignment.actual_provider}:"
        )
        for old, new in alignment.moved:
            print(f"  {verb} {old} -> {new}")

    if client_args is not None and not args.dry_run:
        warnings = validation_warnings(
            alignment.report, requested_validations(client_args)
        )
        # Flushed first so a warning lands after the lines above even when both
        # streams go to one pipe, where stdout is block-buffered: it is meant to
        # be the last thing a run prints.
        sys.stdout.flush()
        for warning in warnings:
            print(warning, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
