#!/usr/bin/env python3
"""Report causal edges whose only evidence is an annotation-table frequency row.

A row such as::

    | HP:0002616 | Aortic root aneurysm | Very frequent (99-80%) |

is good evidence **that a feature occurs and how often**, which is what
``phenotypes[].frequency`` is for. It is not evidence that anything *causes*
the feature. When such a row is the only evidence on a
``pathophysiology[].downstream[]`` edge, the edge asserts a causal step its own
source does not make -- and when the edge is additionally typed
``causal_link_type: DIRECT`` it additionally claims direct causal influence
at the current graph granularity.

Nothing saw this. The reference resolves, the snippet is an exact substring of
the cached record, the HPO term is valid and the band is accurate, so
``just validate``, ``validate-terms``, ``count-verified-snippets`` and the
whole offline gate battery are clean. ``check-causal-edge-evidence`` asks
whether an edge carries evidence at all, and these edges do.

This is the edge-level half of the problem issue #22248 describes at the row
level -- there, a phenotype *section* that is largely an Orphanet table
transcription, with nothing to distinguish it from curated content. That issue
names this half as worth its own report.

Two findings
------------
``FREQUENCY_ONLY``
    Every evidence item on the edge quotes an annotation-table frequency row.

``FREQUENCY_ONLY_DIRECT``
    The same, and the edge is typed ``DIRECT``. This is the worklist: ``DIRECT``
    claims a step nobody recorded, so it should come off.

    **Retype to ``UNKNOWN``, not to ``INDIRECT_UNKNOWN_INTERMEDIATES``.** The
    schema defines ``UNKNOWN`` as "Directness has not yet been determined" and
    ``INDIRECT_UNKNOWN_INTERMEDIATES`` as an *indirect* relationship "where at
    least one required intermediate mechanism is currently unknown". A
    frequency row says only that the phenotype occurs and how often; it bears
    on directness not at all. So ``UNKNOWN`` is the value it supports, and the
    other would replace one unsourced claim with another -- an assertion that
    an intermediate step exists. Use ``INDIRECT_UNKNOWN_INTERMEDIATES`` only
    where the curator has separate grounds for thinking there is one.

    Retyping does not supply the missing causal evidence. The edge stays
    ``FREQUENCY_ONLY`` until it gains a citation for the step, or is removed.

What counts as an annotation table
----------------------------------
A snippet carrying an Orphanet frequency band (``Very frequent (99-80%)`` and
the others listed at ``FREQUENCY_BAND``, which is not a closed set: Orphanet
renamed the 100% band between releases, and the pattern needs the new spelling
adding when that happens). The band is matched
rather than the reference prefix, because an ``ORPHA:`` record also holds a
definition, an inheritance row and a gene row, and quoting those is ordinary
curation. A ``PHENODIST:`` weight is **not** matched: it is a different claim
with its own rules (see *Phenotype Profiles* in ``CLAUDE.md``), and
``code_weight`` is not a frequency.

Report-only
-----------
It exits 0. Retyping is nearly always right, but an edge can legitimately
carry a frequency row beside a mechanism stated in the node's own
``description`` and cited there instead, so the finding is a question for a
curator rather than a defect. ``--strict`` gates a selected finding.

Usage::

    python scripts/check_frequency_only_edges.py                     # census
    python scripts/check_frequency_only_edges.py --format list
    python scripts/check_frequency_only_edges.py --format tsv
    python scripts/check_frequency_only_edges.py kb/disorders/X.yaml
    python scripts/check_frequency_only_edges.py --finding FREQUENCY_ONLY_DIRECT \
        --format list
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dismech import kb_cache
from dismech.kb_cache import load_document

DEFAULT_KB_DIRS = ("kb/disorders", "kb/modules", "kb/comorbidities")

FINDING_FREQUENCY_ONLY = "FREQUENCY_ONLY"
FINDING_DIRECT = "FREQUENCY_ONLY_DIRECT"
FINDINGS = (FINDING_FREQUENCY_ONLY, FINDING_DIRECT)

# The Orphadata frequency vocabulary, as it appears in a cached `## Phenotypes`
# row. Counted across kb/disorders when this landed: Frequent 3682, Very
# frequent 2346, Occasional 2214, Very rare 195, Obligate 38, Excluded 18.
#
# `Always present` is the December 2026 release's name for the 100% band, which
# used to be `Obligate` (docs/orphanet-xml-layout.md). Both spellings are
# matched: no cached record carries the new one yet, so a pattern listing only
# `Obligate` would keep passing and then silently drop those edges from the
# report after the next `just refresh-orphadata --repin`. Add a spelling here
# when Orphanet renames a band rather than assuming this list is closed.
FREQUENCY_BAND = re.compile(
    r"\b(?:Very frequent|Frequent|Occasional|Very rare|Obligate"
    r"|Always present|Excluded)\s*"
    r"\((?:\d|<|>)[^)]*\)"
)

# Slots that carry a bare pathograph target (CLAUDE.md, *Pathograph Targets Are
# Bare Names*). Only `downstream` is walked: the others make different claims
# (`reports_on` is observational, `target_mechanisms` is an intervention), so a
# frequency row on one of them is not the same finding.
EDGE_SLOT = "downstream"


@dataclass
class EdgeRow:
    """One causal edge whose evidence is a frequency row and nothing else."""

    source: str
    target: str
    causal_link_type: str | None
    references: tuple[str, ...]

    @property
    def is_direct(self) -> bool:
        return self.causal_link_type == "DIRECT"

    @property
    def finding(self) -> str:
        return FINDING_DIRECT if self.is_direct else FINDING_FREQUENCY_ONLY


@dataclass
class EntryReport:
    path: str
    name: str
    phenotype_edges: int = 0
    rows: list[EdgeRow] = field(default_factory=list)

    @property
    def direct(self) -> list[EdgeRow]:
        return [r for r in self.rows if r.is_direct]

    @property
    def share(self) -> float:
        if not self.phenotype_edges:
            return 0.0
        return len(self.rows) / self.phenotype_edges * 100

    @property
    def findings(self) -> list[str]:
        found = []
        if self.rows:
            found.append(FINDING_FREQUENCY_ONLY)
        if self.direct:
            found.append(FINDING_DIRECT)
        return found


def _display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def _is_frequency_row(snippet: object) -> bool:
    return isinstance(snippet, str) and bool(FREQUENCY_BAND.search(snippet))


def assess(path: Path) -> EntryReport | None:
    """Assess one entry, or return None when it declares no phenotype edges.

    Lets an ``OSError`` propagate so a mistyped path cannot read as a clean
    result; ``main`` collects those and exits 2.
    """
    data = load_document(path)
    if not isinstance(data, dict):
        return None

    phenotypes = {
        str(item["name"])
        for item in data.get("phenotypes", []) or []
        if isinstance(item, dict) and item.get("name")
    }
    if not phenotypes:
        return None

    report = EntryReport(
        path=_display_path(path), name=str(data.get("name") or path.stem)
    )
    for node in data.get("pathophysiology", []) or []:
        if not isinstance(node, dict):
            continue
        source = str(node.get("name") or "")
        for edge in node.get(EDGE_SLOT, []) or []:
            if not isinstance(edge, dict):
                continue
            target = edge.get("target")
            if not isinstance(target, str) or target not in phenotypes:
                continue
            report.phenotype_edges += 1
            evidence = [e for e in (edge.get("evidence") or []) if isinstance(e, dict)]
            # An edge with no evidence at all is `check-causal-edge-evidence`'s
            # finding, not this one; reporting it here would double-count the
            # same edge under two different remedies.
            if not evidence:
                continue
            if not all(_is_frequency_row(e.get("snippet")) for e in evidence):
                continue
            report.rows.append(
                EdgeRow(
                    source=source,
                    target=target,
                    causal_link_type=edge.get("causal_link_type"),
                    references=tuple(
                        str(e.get("reference", "")) for e in evidence
                    ),
                )
            )
    if not report.phenotype_edges:
        return None
    return report


def _entries_in(directory: Path) -> Iterator[Path]:
    yield from (
        path
        for path in sorted(directory.glob("*.yaml"))
        if not path.name.endswith(".history.yaml")
    )


def resolve_paths(files: list[str]) -> tuple[list[Path], list[str]]:
    """``(entries, usage_errors)``; a named directory with no entries is an error."""
    entries: list[Path] = []
    usage_errors: list[str] = []
    if files:
        for raw in files:
            path = Path(raw)
            if not path.is_absolute():
                path = ROOT / path
            if path.is_dir():
                found = list(_entries_in(path))
                if not found:
                    usage_errors.append(
                        f"{_display_path(path)}: directory contains no *.yaml entries"
                    )
                entries.extend(found)
            else:
                entries.append(path)
        return entries, usage_errors
    for directory in DEFAULT_KB_DIRS:
        base = ROOT / directory
        if base.is_dir():
            entries.extend(_entries_in(base))
    return entries, usage_errors


# --- reporting ---------------------------------------------------------------


def render_summary(reports: list[EntryReport], *, limit: int) -> None:
    edges = sum(r.phenotype_edges for r in reports)
    freq = sum(len(r.rows) for r in reports)
    direct = sum(len(r.direct) for r in reports)
    by_type: dict[str, int] = {}
    for r in reports:
        for row in r.rows:
            key = row.causal_link_type or "(absent)"
            by_type[key] = by_type.get(key, 0) + 1

    print(f"Entries with phenotype edges: {len(reports)}")
    print(f"Mechanism -> phenotype edges: {edges}")
    if edges:
        print(
            f"  evidenced only by a frequency row: {freq} "
            f"({freq / edges * 100:.1f}%) [{FINDING_FREQUENCY_ONLY}]"
        )
    print(f"  of those, typed DIRECT:            {direct} [{FINDING_DIRECT}]")
    if by_type:
        print("\n== causal_link_type of the frequency-only edges ==")
        for key, count in sorted(by_type.items(), key=lambda kv: -kv[1]):
            print(f"  {count:6}  {key}")

    worst = [r for r in reports if r.direct]
    worst.sort(key=lambda r: (-len(r.direct), -r.share))
    worst = worst[:limit]
    if worst:
        print(f"\n== Most DIRECT frequency-only edges (top {len(worst)}) ==")
        for r in worst:
            print(
                f"  {len(r.direct):4} DIRECT of {len(r.rows):4} frequency-only "
                f"/ {r.phenotype_edges:4} edges  {r.path}"
            )
        print("  (--format list prints every edge)")


def render_list(reports: list[EntryReport], *, direct_only: bool = False) -> None:
    for r in reports:
        for row in r.direct if direct_only else r.rows:
            print(
                f"{row.finding}\t{r.path}\t{row.source} -> {row.target}"
                f"\t{row.causal_link_type or '(absent)'}\t{','.join(row.references)}"
            )


def render_tsv(reports: list[EntryReport]) -> None:
    print(
        "path\tname\tphenotype_edges\tfrequency_only\tdirect\tshare\tfindings"
    )
    for r in reports:
        print(
            f"{r.path}\t{r.name}\t{r.phenotype_edges}\t{len(r.rows)}\t"
            f"{len(r.direct)}\t{r.share:.1f}\t{','.join(r.findings)}"
        )


def render_json(reports: list[EntryReport], *, direct_only: bool = False) -> None:
    print(
        json.dumps(
            [
                {
                    "path": r.path,
                    "name": r.name,
                    "phenotype_edges": r.phenotype_edges,
                    "frequency_only": len(r.rows),
                    "direct": len(r.direct),
                    "share": round(r.share, 1),
                    "findings": r.findings,
                    "edges": [
                        {
                            "source": row.source,
                            "target": row.target,
                            "causal_link_type": row.causal_link_type,
                            "references": list(row.references),
                            "finding": row.finding,
                        }
                        for row in (r.direct if direct_only else r.rows)
                    ],
                }
                for r in reports
            ],
            indent=2,
        )
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0],
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "files", nargs="*", help=f"default: {', '.join(DEFAULT_KB_DIRS)}"
    )
    parser.add_argument(
        "--format", choices=("summary", "list", "tsv", "json"), default="summary"
    )
    parser.add_argument(
        "--finding",
        action="append",
        choices=FINDINGS,
        help="only entries carrying this finding; repeatable",
    )
    parser.add_argument("--limit", type=int, default=25, help="rows per summary table")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="exit 1 when any entry carries a selected finding",
    )
    args = parser.parse_args(argv)

    # One corpus walk, so the parsed-document cache has no hits to collect.
    # An explicit DISMECH_KB_CACHE still wins (CLAUDE.md, issue #11942).
    kb_cache.default_off()

    entries, usage_errors = resolve_paths(args.files)
    reports: list[EntryReport] = []
    for path in entries:
        try:
            report = assess(path)
        except OSError as exc:
            usage_errors.append(f"{_display_path(path)}: {exc.strerror or exc}")
            continue
        if report is not None:
            reports.append(report)

    if usage_errors:
        for message in usage_errors:
            print(f"ERROR: {message}", file=sys.stderr)
        return 2

    selected = set(args.finding or FINDINGS)
    direct_only = args.finding == [FINDING_DIRECT]
    if args.finding:
        reports = [r for r in reports if selected & set(r.findings)]

    if args.format == "summary":
        render_summary(reports, limit=args.limit)
    elif args.format == "list":
        render_list(reports, direct_only=direct_only)
    elif args.format == "tsv":
        render_tsv(reports)
    else:
        render_json(reports, direct_only=direct_only)

    if args.strict and any(selected & set(r.findings) for r in reports):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
