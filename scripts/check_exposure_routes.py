#!/usr/bin/env python3
"""Compare the two places an ``environmental[]`` entry can state its route.

A route can be composed into the ECTO term (``exposure to lead in water via
ingestion``) or declared in ``exposure_classifications.exposure_route``
(``ORAL``). Neither is derived from the other, so they can disagree without any
other check noticing (issue #21368).

The test is containment, not equality: an entry is flagged only when the route
composed into the ECTO label is absent from the declared set. A mixed-route
exposure carrying a single-route term is therefore fine.

The route is read from ``exposure_term.term.label``, which term validation
already holds to ECTO's canonical label, so the check is offline. The route
words are those of the ExO classes ECTO composes with.

Report-only: a disagreement says one layer is wrong, not which. Sometimes the
fix is rebinding a composed term that is too specific for the exposure.

Usage:
    python scripts/check_exposure_routes.py                  # census + findings
    python scripts/check_exposure_routes.py --format list    # also the worklist
    python scripts/check_exposure_routes.py --strict         # exit 1 on DISAGREE
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dismech import kb_cache

PATTERNS = (
    "kb/disorders/**/*.yaml",
    "kb/modules/**/*.yaml",
    "kb/comorbidities/**/*.yaml",
)

#: Route word in an ECTO label -> ``ExposureRouteEnum`` values that satisfy it.
#: ExO "maternal" spans both routes from mother to offspring as ECTO uses it in
#: a label, so either value is accepted.
ROUTES: dict[str, frozenset[str]] = {
    "ingestion": frozenset({"ORAL"}),
    "inhalation": frozenset({"INHALATION"}),
    "injection": frozenset({"PARENTERAL"}),
    "maternal": frozenset({"TRANSPLACENTAL", "LACTATIONAL"}),
}

#: A declared value that names no particular route, so it cannot contradict one.
NONSPECIFIC = "MULTIPLE"

_VIA = re.compile(r"\bvia (.+)$")


def composed_route(label: str) -> str | None:
    """Return the text after ``via`` in an ECTO label, or None."""
    match = _VIA.search(label)
    return match.group(1).strip() if match else None


def declared_routes(entry: dict[str, Any]) -> set[str]:
    classifications = entry.get("exposure_classifications") or {}
    return {
        item["classification_value"]
        for item in classifications.get("exposure_route") or []
        if isinstance(item, dict) and item.get("classification_value")
    }


def classify(entry: dict[str, Any]) -> str | None:
    """Return the finding class for one environmental entry, None if no route."""
    term = (entry.get("exposure_term") or {}).get("term") or {}
    curie = str(term.get("id") or "")
    route = (
        composed_route(str(term.get("label") or ""))
        if curie.startswith("ECTO:")
        else None
    )
    declared = declared_routes(entry)
    if route is None:
        return "ENUM_ONLY" if declared else None
    if route not in ROUTES:
        return "UNRECOGNISED_ROUTE"
    if not declared:
        return "LABEL_ONLY"
    if declared & ROUTES[route]:
        return "AGREE"
    if NONSPECIFIC in declared:
        return "NONSPECIFIC"
    return "DISAGREE"


def scan(paths: list[Path]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for path in paths:
        document = kb_cache.load_document(path)
        if not isinstance(document, dict):
            continue
        for entry in document.get("environmental") or []:
            if not isinstance(entry, dict):
                continue
            finding = classify(entry)
            if finding is None:
                continue
            term = (entry.get("exposure_term") or {}).get("term") or {}
            rows.append(
                {
                    "finding": finding,
                    "file": str(
                        path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
                    ),
                    "name": str(entry.get("name") or ""),
                    "term": f"{term.get('id', '')} {term.get('label', '')}".strip(),
                    "declared": ",".join(sorted(declared_routes(entry))),
                }
            )
    return rows


def main(argv: list[str] | None = None) -> int:
    kb_cache.default_off()
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("paths", nargs="*", type=Path)
    parser.add_argument("--format", choices=("summary", "list"), default="summary")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)

    paths = args.paths or sorted(p for pat in PATTERNS for p in ROOT.glob(pat))
    rows = scan(paths)
    counts = Counter(row["finding"] for row in rows)

    print("Environmental entries stating an exposure route:")
    for finding in (
        "AGREE",
        "DISAGREE",
        "LABEL_ONLY",
        "ENUM_ONLY",
        "NONSPECIFIC",
        "UNRECOGNISED_ROUTE",
    ):
        print(f"  {finding:<19} {counts[finding]}")

    shown = {"DISAGREE", "UNRECOGNISED_ROUTE"}
    if args.format == "list":
        shown.add("LABEL_ONLY")
    for row in rows:
        if row["finding"] in shown:
            print(
                f"{row['finding']}: {row['file']}: {row['name']}: "
                f"{row['term']} [declared: {row['declared'] or '-'}]"
            )

    return 1 if args.strict and counts["DISAGREE"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
