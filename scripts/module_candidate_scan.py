#!/usr/bin/env python3
"""Count the pathophysiology nodes that match candidate mechanism-module scopes.

This regenerates the deterministic counts in
``docs/reports/mechanism-module-gap-analysis-2026-12-05.md``. A candidate is a
draft scope for a mechanism that might deserve a module in ``kb/modules/``: a
set of GO and CL identifiers plus a pattern over node names. The definitions
are in ``docs/reports/data/mechanism-module-candidates-2026-12-05.tsv``.

A pathophysiology node in ``kb/disorders/`` or ``kb/comorbidities/`` matches a
candidate when one of its bound GO terms (biological process, molecular
function or cellular component) or CL cell types is listed, or when its name
matches the candidate's pattern. A node whose name matches the candidate's
exclusion pattern is dropped first. For each candidate the script reports the
matching nodes, the entries they sit in, and the entries in which none of the
matching nodes declares ``conforms_to``.

The counts say that a vocabulary recurs. They do not say that a module exists.
A draft scope is deliberately broad, and the node-level review in the report
narrowed or split every candidate it read. ``--list <id>`` prints the matching
nodes of one candidate for that kind of reading.

``--factors`` compares the candidates with the output of
``scripts/module_denovo_factors.py``, which looks for missing modules from
phenotype co-occurrence instead. For each learned factor it counts how many of
the factor's top-loading diseases have a node matching each candidate.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import defaultdict
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from dismech import kb_cache
from dismech.conformance import iter_conforms_to
from dismech.repo_root import repo_root

CANDIDATES_FILE = "docs/reports/data/mechanism-module-candidates-2026-12-05.tsv"
KB_SECTIONS = ("disorders", "comorbidities")
PROCESS_SLOTS = ("biological_processes", "molecular_functions", "cellular_components")
CELL_SLOTS = ("cell_types",)


@dataclass(frozen=True)
class Candidate:
    """One draft scope: listed terms plus patterns over node names."""

    id: str
    reviewed: bool
    title: str
    go_terms: frozenset[str]
    cl_terms: frozenset[str]
    name_pattern: re.Pattern[str] | None
    exclude_pattern: re.Pattern[str] | None


@dataclass(frozen=True)
class Match:
    """One node that matches a candidate."""

    entry: str
    node: str
    kind: str
    conforms_to: tuple[str, ...]


def _compile(pattern: str) -> re.Pattern[str] | None:
    return re.compile(pattern, re.IGNORECASE) if pattern else None


def load_candidates(path: Path) -> list[Candidate]:
    """Read the candidate definitions from their TSV file."""
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    return [
        Candidate(
            id=row["id"],
            reviewed=row["reviewed"] == "yes",
            title=row["title"],
            go_terms=frozenset(row["go_terms"].split()),
            cl_terms=frozenset(row["cl_terms"].split()),
            name_pattern=_compile(row["name_pattern"]),
            exclude_pattern=_compile(row["exclude_name_pattern"]),
        )
        for row in rows
    ]


def term_ids(node: Mapping[str, Any], slots: Iterable[str]) -> set[str]:
    """The ontology identifiers bound in the given descriptor slots of a node."""
    found: set[str] = set()
    for slot in slots:
        items = node.get(slot) or []
        if isinstance(items, Mapping):
            items = [items]
        for item in items:
            term = item.get("term") if isinstance(item, Mapping) else None
            if isinstance(term, Mapping) and term.get("id"):
                found.add(str(term["id"]))
    return found


def match_kind(
    candidate: Candidate, name: str, process_ids: set[str], cell_ids: set[str]
) -> str | None:
    """How a node matches a candidate: ``name``, ``term``, ``name+term`` or not at all."""
    if candidate.exclude_pattern and candidate.exclude_pattern.search(name):
        return None
    by_name = bool(candidate.name_pattern and candidate.name_pattern.search(name))
    by_term = bool(process_ids & candidate.go_terms or cell_ids & candidate.cl_terms)
    if by_name and by_term:
        return "name+term"
    if by_name:
        return "name"
    return "term" if by_term else None


def iter_entries(kb_dir: Path) -> Iterator[tuple[str, Mapping[str, Any]]]:
    """Yield ``(file stem, document)`` for every disorder and comorbidity entry."""
    for section in KB_SECTIONS:
        for path, document in kb_cache.iter_documents(kb_dir / section):
            if isinstance(document, Mapping):
                yield path.stem, document


def scan(
    candidates: list[Candidate], entries: Iterable[tuple[str, Mapping[str, Any]]]
) -> dict[str, list[Match]]:
    """Match every pathophysiology node of every entry against every candidate."""
    found: dict[str, list[Match]] = {candidate.id: [] for candidate in candidates}
    for stem, document in entries:
        for node in document.get("pathophysiology") or []:
            if not isinstance(node, Mapping):
                continue
            name = str(node.get("name") or "")
            process_ids = term_ids(node, PROCESS_SLOTS)
            cell_ids = term_ids(node, CELL_SLOTS)
            refs = tuple(iter_conforms_to(node))
            for candidate in candidates:
                kind = match_kind(candidate, name, process_ids, cell_ids)
                if kind:
                    found[candidate.id].append(Match(stem, name, kind, refs))
    return found


def summarize(matches: list[Match]) -> tuple[int, int, int]:
    """Return matching nodes, entries, and entries with no matching node wired."""
    by_entry: dict[str, list[Match]] = defaultdict(list)
    for match in matches:
        by_entry[match.entry].append(match)
    unwired = sum(
        1 for group in by_entry.values() if not any(m.conforms_to for m in group)
    )
    return len(matches), len(by_entry), unwired


def factor_rows(
    factors_path: Path,
    candidates: list[Candidate],
    found: dict[str, list[Match]],
    stems_by_name: Mapping[str, str],
    min_shared: int,
) -> list[list[str]]:
    """For each phenotype factor, the candidates that share its top diseases."""
    data = json.loads(factors_path.read_text(encoding="utf-8"))
    entries_of = {cid: {m.entry for m in matches} for cid, matches in found.items()}
    rows: list[list[str]] = []
    for factor in data["factors"]:
        stems = {
            stems_by_name[disease["disease"].strip().lower()]
            for disease in factor["top_diseases"]
            if disease["disease"].strip().lower() in stems_by_name
        }
        phenotypes = "; ".join(p["label"] for p in factor["top_phenotypes"][:4])
        head = [str(factor["factor"]), f"{factor['novelty']:.2f}", phenotypes]
        shared = sorted(
            (
                (len(stems & entries_of[c.id]), c)
                for c in candidates
                if len(stems & entries_of[c.id]) >= min_shared
            ),
            key=lambda pair: (-pair[0], pair[1].id),
        )
        if not shared:
            rows.append([*head, str(len(stems)), "-", "-", "0"])
        for count, candidate in shared:
            status = "yes" if candidate.reviewed else "no"
            rows.append([*head, str(len(stems)), candidate.id, status, str(count)])
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Count pathophysiology nodes matching candidate module scopes.",
    )
    parser.add_argument(
        "--candidates",
        type=Path,
        help=f"Candidate definitions (default: {CANDIDATES_FILE}).",
    )
    parser.add_argument(
        "--kb-dir", type=Path, help="KB directory (default: kb/ of this checkout)."
    )
    parser.add_argument(
        "--list",
        dest="list_id",
        metavar="ID",
        help="Print the matching nodes of one candidate instead of the counts.",
    )
    parser.add_argument(
        "--factors",
        type=Path,
        help="module_denovo_factors.json written by scripts/module_denovo_factors.py.",
    )
    parser.add_argument(
        "--min-shared",
        type=int,
        default=5,
        help="With --factors: least top diseases a candidate must share (default 5).",
    )
    args = parser.parse_args(argv)

    # One walk over the corpus, so the parsed-document cache would be pure cost
    # (CLAUDE.md, Parsed-KB Cache).
    kb_cache.default_off()

    root = repo_root()
    candidates = load_candidates(args.candidates or root / CANDIDATES_FILE)
    by_id = {candidate.id: candidate for candidate in candidates}
    if args.list_id and args.list_id not in by_id:
        parser.error(f"unknown candidate id: {args.list_id}")

    stems_by_name: dict[str, str] = {}

    def entries() -> Iterator[tuple[str, Mapping[str, Any]]]:
        for stem, document in iter_entries(args.kb_dir or root / "kb"):
            stems_by_name[str(document.get("name") or "").strip().lower()] = stem
            yield stem, document

    found = scan(candidates, entries())

    if args.list_id:
        print("entry\tnode\tmatch\tconforms_to")
        for match in found[args.list_id]:
            refs = "; ".join(match.conforms_to)
            print(f"{match.entry}\t{match.node}\t{match.kind}\t{refs}")
    elif args.factors:
        print(
            "factor\tnovelty\ttop_phenotypes\ttop_diseases_mapped"
            "\tcandidate\treviewed\tshared"
        )
        rows = factor_rows(
            args.factors, candidates, found, stems_by_name, args.min_shared
        )
        for row in rows:
            print("\t".join(row))
    else:
        print(
            "id\treviewed\tnodes\tentries\tentries_with_no_matching_node_wired\ttitle"
        )
        for candidate in candidates:
            nodes, entry_count, unwired = summarize(found[candidate.id])
            status = "yes" if candidate.reviewed else "no"
            print(
                f"{candidate.id}\t{status}\t{nodes}\t{entry_count}\t{unwired}"
                f"\t{candidate.title}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
