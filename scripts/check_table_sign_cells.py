#!/usr/bin/env python3
"""Fail a quoted table row whose ``+``/``−`` cells do not match the cited source.

Snippet validation compares text after ``SupportingTextValidator.normalize_text``,
which turns every punctuation character into a space. A per-patient phenotype
table often carries its data only in cells of ``+``, ``−`` and ``NA``, so the
validator reads

    Postnatal growth retardation | + | NA | − | − | +

and the same row with every patient's value flipped as the same text, and both
verify (issue #16120). Nothing else in the stack compares those cells.

Signal
------
A snippet containing ``|`` that has at least one **sign cell**: a cell made only
of ``+``, ``-``, ``−``, ``–``, ``—`` or ``±`` characters, bounded by a pipe or
by the start or end of the text (``| + |``, ``| ++ |``, ``| − |``). Each sign
character in such a cell is replaced by a word (``signpos``, ``signneg``,
``signpm``), and the cell is wrapped in ``signcell`` ... ``signend``, on both
sides. The markers make a cell match only a whole cell, so a quote ending
``| +`` cannot match a source cell ``| ++ |``. The snippet is then compared exactly as
the validator compares it: split on ``...``, editorial brackets removed, then
normalized and matched as a substring of the cached body.

The check fires only on a snippet the ordinary comparison verifies against the
cache and the sign-aware comparison does not. Every other state belongs to
another gate (a plain mismatch fails ``validate-disorders``) or is already
sign-exact (a snippet verified through ``signed_excerpts/`` is matched with only
whitespace collapsed, so a flipped sign already fails there).

What it does not change
-----------------------
A sign inside a cell with other text (``Wdr26+/–``, ``ER+``, ``−2.5``) is left
to the validator, which already maps ``+/-``, ``±`` and a minus on a number to
words. A ``-`` used as a hyphen or range dash is never a whole cell, so the
hyphen folding the rest of the KB relies on is untouched. An en dash and a
hyphen-minus in a sign cell compare equal, because publishers print an absent
finding with either.

No baseline
-----------
When this landed, 633 snippets in ``kb/`` quoted a table row with a sign cell
and none of them disagreed with its source, so it is a hard gate. Offline:
it reads only ``references_cache/``.

Usage
-----
    python scripts/check_table_sign_cells.py                 # gate over kb/
    python scripts/check_table_sign_cells.py kb/disorders/X.yaml
    python scripts/check_table_sign_cells.py --count         # census, exit 0
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:  # pragma: no cover - import bootstrap
    sys.path.insert(0, str(ROOT / "src"))

from dismech import kb_cache
from dismech.kb_cache import load_document
from dismech.reference_snippet_audit import (
    DEFAULT_CONFIG,
    DEFAULT_SCHEMA,
    CachedReferenceIndex,
    PairOutcome,
    SnippetPair,
    check_pair,
    discover_field_names,
    iter_snippet_pairs,
    load_cache_dir,
    load_literal_bracket_patterns,
    load_signed_excerpts_dir,
    load_skip_prefixes,
)

SCAN_DIR = ROOT / "kb"

#: Sign characters, and the word each becomes inside a sign cell. Every dash a
#: publisher prints for "absent" reads as one minus.
SIGN_WORDS = {
    "+": " signpos ",
    "-": " signneg ",
    "−": " signneg ",  # minus sign
    "–": " signneg ",  # en dash
    "—": " signneg ",  # em dash
    "‐": " signneg ",  # hyphen
    "‑": " signneg ",  # non-breaking hyphen
    "±": " signpm ",
}

#: A cell holding only sign characters, bounded by a pipe or a line edge.
SIGN_CELL = re.compile(
    r"(?:^|(?<=\|))[ \t ]*([" + re.escape("".join(SIGN_WORDS)) + r"]+)[ \t ]*(?=\||$)",
    re.MULTILINE,
)


def tokenize_sign_cells(text: str) -> str:
    """Replace each sign character in a sign cell with a word, leaving the rest."""
    return SIGN_CELL.sub(
        lambda match: (
            " signcell "
            + "".join(SIGN_WORDS[ch] for ch in match.group(1))
            + " signend "
        ),
        text,
    )


def has_sign_cell(snippet: str) -> bool:
    """True for a table-row snippet carrying at least one sign cell."""
    return "|" in snippet and SIGN_CELL.search(snippet) is not None


@dataclass(frozen=True)
class Finding:
    pair: SnippetPair
    part: str

    def format(self) -> str:
        return (
            f"  {self.pair.path}:{self.pair.location}\n"
            f"    Reference: {self.pair.reference_id}\n"
            f"    Sign cells differ from the source in: {self.part!r}"
        )


@dataclass
class Report:
    findings: list[Finding]
    counts: Counter


class SignAwareChecker:
    """Compares table-row snippets with sign cells kept, against cached bodies."""

    def __init__(self, index: CachedReferenceIndex) -> None:
        self.index = index
        self._bodies: dict[str, str | None] = {}

    def _sign_body(self, reference_id: str) -> str | None:
        if reference_id not in self._bodies:
            body = self.index.raw_body(reference_id)
            self._bodies[reference_id] = (
                None
                if body is None
                else self.index.normalize(tokenize_sign_cells(body))
            )
        return self._bodies[reference_id]

    def check(self, pair: SnippetPair) -> tuple[str, Finding | None]:
        """Return ``(state, finding)`` for one pair; ``finding`` only on a defect."""
        if not has_sign_cell(pair.snippet):
            return "no_sign_cell", None
        outcome = check_pair(self.index, pair)
        if outcome is not PairOutcome.VERIFIED:
            # Mismatches, abstract-only, uncached, skipped prefixes and
            # cache-defect (relaxed) matches are other checks' business.
            return "not_cache_verified", None
        # check_pair has already accepted a signed-excerpt match; asking again
        # only separates those (already sign-exact) pairs in the census.
        if self.index.matches_signed_excerpt(pair.reference_id, pair.snippet):
            return "signed_excerpt", None
        body = self._sign_body(pair.reference_id)
        if body is None:
            return "not_cache_verified", None
        for part in self.index.split_snippet(pair.snippet):
            if self.index.normalize(tokenize_sign_cells(part)) not in body:
                return "sign_mismatch", Finding(pair=pair, part=part)
        return "sign_verified", None


def build_index(config_path: Path = DEFAULT_CONFIG) -> CachedReferenceIndex:
    return CachedReferenceIndex(
        load_cache_dir(config_path),
        load_skip_prefixes(config_path),
        load_literal_bracket_patterns(config_path),
        signed_excerpts_dir=load_signed_excerpts_dir(config_path),
    )


def iter_paths(paths: Iterable[Path]) -> list[Path]:
    out: list[Path] = []
    for path in paths:
        out.extend(sorted(path.rglob("*.yaml")) if path.is_dir() else [path])
    return out


def scan(
    paths: Iterable[Path],
    *,
    index: CachedReferenceIndex | None = None,
    schema_path: Path = DEFAULT_SCHEMA,
) -> Report:
    excerpt_fields, reference_fields = discover_field_names(schema_path)
    checker = SignAwareChecker(index if index is not None else build_index())
    findings: list[Finding] = []
    counts: Counter = Counter()
    for path in iter_paths(paths):
        try:
            data = load_document(path)
        except Exception as exc:  # validate-all gates malformed YAML
            print(
                f"warning: skipping unparseable {path}: {exc.__class__.__name__}",
                file=sys.stderr,
            )
            continue
        if not isinstance(data, dict):
            continue
        for pair in iter_snippet_pairs(path, data, excerpt_fields, reference_fields):
            state, finding = checker.check(pair)
            counts[state] += 1
            if finding is not None:
                findings.append(finding)
    return Report(findings=findings, counts=counts)


def main(argv: list[str] | None = None) -> int:
    kb_cache.default_off()
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "paths", nargs="*", type=Path, help="KB files or directories (default: kb/)"
    )
    parser.add_argument(
        "--count", action="store_true", help="Print the census and exit 0."
    )
    args = parser.parse_args(argv)

    report = scan(args.paths or [SCAN_DIR])
    c = report.counts
    with_signs = sum(v for k, v in c.items() if k != "no_sign_cell")
    summary = (
        f"Table-row snippets with a sign cell: {with_signs} "
        f"(sign cells match source: {c['sign_verified']}, "
        f"signed excerpt: {c['signed_excerpt']}, "
        f"not verified against the cache, left to validate-disorders: {c['not_cache_verified']}, "
        f"sign cells differ from source: {c['sign_mismatch']})"
    )
    if args.count:
        print(summary)
        for finding in report.findings:
            print(finding.format())
        return 0
    if report.findings:
        print(
            "Quoted table row(s) whose +/− cells do not match the cited source. "
            "The snippet validator deletes these characters before comparing, "
            "so it cannot see this (#16120). Re-copy the row from the cached "
            "reference, cell by cell:",
            file=sys.stderr,
        )
        for finding in report.findings:
            print(finding.format(), file=sys.stderr)
        print(summary, file=sys.stderr)
        return 1
    print(summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
