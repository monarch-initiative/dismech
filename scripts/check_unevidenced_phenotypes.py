#!/usr/bin/env python3
"""Report phenotype rows that carry no evidence (issue #22288).

A ``phenotypes[]`` row can carry a ``frequency`` band, a mechanistic
``description`` and an HP binding with no ``evidence`` at all. Evidence is only
``recommended``, so validation passes, and the snippet checks have nothing to
check. The row renders like a sourced one.

A row is listed when its own ``evidence`` list is absent or empty. Rows carrying
a ``frequency`` are the ones to read first: the band is enum-backed and
queryable, so an unsourced one is consumed as data.

``PhenotypeContext`` can also hold evidence, including for the base frequency.
Such a row is still listed, marked ``context_evidence``, so a curator can see
that there is a citation to read before looking for a new one. ``review_notes``
is marked the same way, since a curator may have recorded there why the row is
uncited.

Report-only: exit 0 on any number of findings, and there is no gate. Do not
autofill from whatever reference mentions the phenotype; choosing a source is
per-row judgement.

    just list-unevidenced-phenotypes                        # per-entry ranking
    just list-unevidenced-phenotypes --with-frequency       # banded rows only
    just list-unevidenced-phenotypes --format list          # one line per row
    just list-unevidenced-phenotypes --format tsv
    just list-unevidenced-phenotypes kb/disorders/Foo.yaml
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from check_disconnected_phenotypes import resolve_paths

from dismech import kb_cache
from dismech.kb_cache import load_document

TSV_COLUMNS = (
    "path",
    "phenotype",
    "frequency",
    "subtype",
    "context_evidence",
    "review_notes",
)


@dataclass
class Row:
    """One phenotype row with no evidence of its own."""

    name: str
    frequency: str
    subtype: str
    context_evidence: bool
    review_notes: bool


@dataclass
class EntryReport:
    path: str
    total: int
    total_with_frequency: int
    rows: list[Row] = field(default_factory=list)


def _display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def _frequency_text(value: object) -> str:
    """Render ``frequency``, which is an enum value or a quantity mapping."""
    if value is None or value == "":
        return ""
    if isinstance(value, dict):
        return "; ".join(f"{key}={val}" for key, val in value.items())
    return str(value)


def assess(path: Path) -> EntryReport | None:
    """Assess one entry, or return None when it has no phenotype rows.

    ``OSError`` propagates so that a mistyped path is not reported as clean.
    """
    data = load_document(path)
    if not isinstance(data, dict):
        return None
    phenotypes = [p for p in data.get("phenotypes") or [] if isinstance(p, dict)]
    if not phenotypes:
        return None

    report = EntryReport(
        path=_display_path(path),
        total=len(phenotypes),
        total_with_frequency=sum(
            1 for p in phenotypes if _frequency_text(p.get("frequency"))
        ),
    )
    for item in phenotypes:
        if item.get("evidence"):
            continue
        report.rows.append(
            Row(
                name=str(item.get("name") or ""),
                frequency=_frequency_text(item.get("frequency")),
                subtype=str(item.get("subtype") or ""),
                context_evidence=any(
                    isinstance(context, dict) and context.get("evidence")
                    for context in item.get("phenotype_contexts") or []
                ),
                review_notes=bool(item.get("review_notes")),
            )
        )
    return report


def _rank(reports: list[EntryReport]) -> list[EntryReport]:
    """Entries with findings, most rows first."""
    return sorted((r for r in reports if r.rows), key=lambda r: (-len(r.rows), r.path))


def render_summary(
    reports: list[EntryReport], *, with_frequency: bool, limit: int
) -> None:
    ranked = _rank(reports)
    found = sum(len(r.rows) for r in ranked)
    if with_frequency:
        total = sum(r.total_with_frequency for r in reports)
        noun = "phenotype rows with a frequency"
    else:
        total = sum(r.total for r in reports)
        noun = "phenotype rows"
    banded = sum(1 for r in ranked for row in r.rows if row.frequency)
    in_context = sum(1 for r in ranked for row in r.rows if row.context_evidence)
    noted = sum(1 for r in ranked for row in r.rows if row.review_notes)

    print(f"{noun.capitalize()}: {total}")
    print(f"  with no evidence: {found} in {len(ranked)} entry(ies)")
    if not with_frequency:
        print(f"    of those, with a frequency: {banded}")
    print(f"    of those, with evidence on a phenotype_context: {in_context}")
    print(f"    of those, with review_notes: {noted}")
    if not ranked:
        return
    print()
    shown = ranked[:limit]
    for report in shown:
        denominator = report.total_with_frequency if with_frequency else report.total
        print(f"  {len(report.rows):4d} of {denominator:<4d} {report.path}")
    if len(shown) < len(ranked):
        print(f"  ... and {len(ranked) - len(shown)} more (--limit 0 for all)")


def render_list(reports: list[EntryReport]) -> None:
    for report in _rank(reports):
        for row in report.rows:
            notes = [
                label
                for label, present in (
                    (f"frequency={row.frequency}", row.frequency),
                    (f"subtype={row.subtype}", row.subtype),
                    ("context_evidence", row.context_evidence),
                    ("review_notes", row.review_notes),
                )
                if present
            ]
            suffix = f"  [{'; '.join(notes)}]" if notes else ""
            print(f"{report.path}: {row.name}{suffix}")


def render_tsv(reports: list[EntryReport]) -> None:
    print("\t".join(TSV_COLUMNS))
    for report in _rank(reports):
        for row in report.rows:
            values = [
                report.path,
                row.name,
                row.frequency,
                row.subtype,
                "yes" if row.context_evidence else "",
                "yes" if row.review_notes else "",
            ]
            print("\t".join(" ".join(value.split()) for value in values))


def main(argv: list[str] | None = None) -> int:
    kb_cache.default_off()

    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument(
        "files",
        nargs="*",
        help="KB YAML files or directories (default: kb/disorders)",
    )
    parser.add_argument(
        "--format", choices=("summary", "list", "tsv"), default="summary"
    )
    parser.add_argument(
        "--with-frequency",
        action="store_true",
        help="only rows that carry a frequency",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=25,
        help="entries shown in the summary ranking (0 for all; default 25)",
    )
    args = parser.parse_args(argv)

    entries, usage_errors = resolve_paths(args.files)
    reports: list[EntryReport] = []
    for path in entries:
        try:
            report = assess(path)
        except OSError as exc:
            usage_errors.append(f"{_display_path(path)}: {exc.strerror or exc}")
            continue
        if report is None:
            continue
        if args.with_frequency:
            report.rows = [row for row in report.rows if row.frequency]
        reports.append(report)

    if args.format == "tsv":
        render_tsv(reports)
    elif args.format == "list":
        render_list(reports)
    else:
        limit = len(reports) if args.limit <= 0 else args.limit
        render_summary(reports, with_frequency=args.with_frequency, limit=limit)

    if usage_errors:
        for message in usage_errors:
            print(f"ERROR: {message}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
