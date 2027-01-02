#!/usr/bin/env python3
"""Report phenotype rows that only restate the entry's own disease (issue #21635).

Every pathophysiology node in an entry is a step *within* that disease, so a
phenotype row named for the disease itself often has no meaningful upstream
node, though many are wired anyway. ``just list-disconnected-phenotypes`` reports such a row like any other
wiring gap; this lists the ones a string test can recognise.

A row matches when its ``name`` or ``phenotype_term.preferred_term``, after
normalization (case, punctuation and spacing ignored), equals the entry's
``name``, one of its ``synonyms``, or its ``disease_term`` label. The test is
exact on purpose, so it is a **lower bound**: a row that restates the disease in
other words is not found.

A match is a lead, not a defect. A phenotype can share its name with the disease
legitimately (an entry for a condition that is itself a clinical sign, or a
synonym that names the cardinal feature). Report-only: exit 0 whatever is found,
2 for an unreadable path.

    just list-restated-disease-phenotypes
    just list-restated-disease-phenotypes --format tsv
    just list-restated-disease-phenotypes kb/disorders/Foo.yaml
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from check_disconnected_phenotypes import _display_path, resolve_paths

from dismech import kb_cache
from dismech.graph import build_causal_graph
from dismech.kb_cache import load_document
from dismech.qc_plugins import CAUSAL_PREDICATES


@dataclass
class Match:
    path: str
    entry: str
    phenotype: str
    matched_field: str  # `name` or `preferred_term`
    matched_against: str  # `name`, `synonym` or `disease_term`
    connected: bool


def normalise(text: object) -> str:
    """Case-fold and reduce punctuation and spacing to single spaces."""
    if not isinstance(text, str):
        return ""
    without_apostrophes = text.casefold().replace("'", "").replace("\u2019", "")
    return " ".join(re.sub(r"[\W_]+", " ", without_apostrophes).split())


def _mapping(value: object) -> dict:
    return value if isinstance(value, dict) else {}


def disease_names(data: dict) -> dict[str, str]:
    """Normalized disease name -> which slot it came from (first one wins)."""
    term = _mapping(_mapping(data.get("disease_term")).get("term"))
    candidates = [(data.get("name"), "name")]
    candidates += [(s, "synonym") for s in data.get("synonyms") or []]
    candidates.append((term.get("label"), "disease_term"))
    names: dict[str, str] = {}
    for text, source in candidates:
        key = normalise(text)
        if key:
            names.setdefault(key, source)
    return names


def find_matches(data: dict, path: str) -> list[Match]:
    names = disease_names(data)
    rows = []
    for item in data.get("phenotypes") or []:
        if not isinstance(item, dict):
            continue
        preferred = _mapping(item.get("phenotype_term")).get("preferred_term")
        for field_name, text in (
            ("name", item.get("name")),
            ("preferred_term", preferred),
        ):
            source = names.get(normalise(text))
            if source:
                rows.append((str(item.get("name") or text), field_name, source))
                break
    if not rows:
        return []
    # Read the edges, not causal_inlink_coverage's unconnected list: that list
    # omits a row whose name another section (genetic, treatment, ...) also
    # uses, which would report it as connected with no causal edge at all.
    inbound = {
        edge.target
        for edge in build_causal_graph(data).edges
        if edge.predicate in CAUSAL_PREDICATES and edge.source != edge.target
    }
    return [
        Match(
            path=path,
            entry=str(data.get("name") or ""),
            phenotype=phenotype,
            matched_field=field_name,
            matched_against=source,
            connected=phenotype in inbound,
        )
        for phenotype, field_name, source in rows
    ]


def main(argv: list[str] | None = None) -> int:
    kb_cache.default_off()

    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument(
        "files", nargs="*", help="KB files or directories (default: kb/disorders)"
    )
    parser.add_argument("--format", choices=("summary", "tsv"), default="summary")
    args = parser.parse_args(argv)

    entries, usage_errors = resolve_paths(args.files)
    matches: list[Match] = []
    for path in entries:
        try:
            data = load_document(path)
        except OSError as exc:
            usage_errors.append(f"{_display_path(path)}: {exc.strerror or exc}")
            continue
        if isinstance(data, dict):
            matches.extend(find_matches(data, _display_path(path)))

    # Unconnected rows first: those are the ones cluttering the wiring worklist.
    matches.sort(key=lambda m: (m.connected, m.path, m.phenotype))

    if args.format == "tsv":
        print("path\tentry\tphenotype\tmatched_field\tmatched_against\tconnected")
        for m in matches:
            print(
                f"{m.path}\t{m.entry}\t{m.phenotype}\t{m.matched_field}\t"
                f"{m.matched_against}\t{'yes' if m.connected else 'no'}"
            )
    else:
        unconnected = [m for m in matches if not m.connected]
        print(f"Phenotype rows restating the disease: {len(matches)}")
        print(f"  in entries:                         {len({m.path for m in matches})}")
        print(f"  with no causal inlink:              {len(unconnected)}")
        print(
            f"  with a causal inlink:               {len(matches) - len(unconnected)}"
        )
        print()
        for m in matches:
            state = "connected" if m.connected else "NOT connected"
            print(
                f"  {m.path}: {m.phenotype}  "
                f"({m.matched_field} = entry {m.matched_against}; {state})"
            )

    if usage_errors:
        for message in usage_errors:
            print(f"ERROR: {message}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
