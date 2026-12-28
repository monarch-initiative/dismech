#!/usr/bin/env python3
"""Report rows that share a pathograph node name, and gate the accidental ones.

``dismech.graph`` keys its node table on an item's ``name``. Two rows with the
same name therefore become **one** node: the second overwrites the first, the
surviving node takes its attributes from whichever row came last, and the
pathograph shows one node where the YAML has two curated rows. Nothing else
reports it. ``check-duplicate-keys`` looks at mapping keys, not repeated
``- name:`` list items; ``check-causal-targets`` asks whether a target
resolves, and a target naming two rows resolves fine; and a repeated ``name``
in a list is valid YAML and valid LinkML (issue #15443).

Three classes, from :func:`dismech.graph.find_name_collisions`:

``UNSTRATIFIED`` (gated)
    Rows in one section not told apart by ``subtype:``: at least one has no
    subtype, or two share one. Almost always an accident -- the rows should be
    merged, or one renamed. The backlog on ``main`` when this landed is
    grandfathered in ``tests/name_collision_baseline.txt``, which only shrinks.

``STRATIFIED`` (reported)
    Rows in one section, each with a different ``subtype:`` -- e.g. the same
    phenotype for CAIS and for PAIS. That is the stratification CLAUDE.md asks
    curators to do, so it is not a defect in the entry. It is a limit of the
    graph, which cannot show them as separate nodes, and fixing that means
    changing how bare targets resolve, which this script does not decide.

``CROSS_SECTION`` (reported)
    Rows in different sections, most often a pathophysiology node and a
    phenotype with the same name. Also one node, and an edge between the two
    becomes a self-loop (the case issue #9896 found). Common enough that it
    needs its own decision rather than a gate.

Names are matched case insensitively (issue #21687): ``Short Stature`` and
``Short stature`` are two nodes in the graph and one concept to a reader, so
they fall in the class their sections put them in. ``--report`` counts those
separately and prints each row's own spelling, because the fix differs -- an
exact match is usually two curation passes adding the same row, a
case-differing one is usually a node and the phenotype it restates.

Usage::

    python scripts/check_name_collisions.py                 # gate, whole KB
    python scripts/check_name_collisions.py kb/disorders/X.yaml
    python scripts/check_name_collisions.py --report        # census, exit 0
    python scripts/check_name_collisions.py --report --format tsv
    python scripts/check_name_collisions.py --update-baseline   # shrink only
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dismech.graph import NameCollision, find_name_collisions
from dismech.yaml_io import safe_load

BASELINE_PATH = ROOT / "tests" / "name_collision_baseline.txt"
DEFAULT_ROOTS = ("kb/disorders", "kb/modules", "kb/comorbidities")
KINDS = ("UNSTRATIFIED", "STRATIFIED", "CROSS_SECTION")
GATED = "UNSTRATIFIED"


def _display(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def iter_yaml_files(paths: list[str]) -> tuple[list[Path], list[str]]:
    """Same convention as ``check_causal_targets.iter_yaml_files`` (#11939)."""
    if not paths:
        files: list[Path] = []
        for root in DEFAULT_ROOTS:
            files.extend(sorted((ROOT / root).rglob("*.yaml")))
        return files, []
    files = []
    usage_errors: list[str] = []
    for raw in paths:
        path = Path(raw)
        if path.is_dir():
            found = sorted(path.rglob("*.yaml"))
            if not found:
                usage_errors.append(
                    f"{_display(path)}: directory contains no *.yaml files"
                )
            files.extend(found)
        else:
            files.append(path)
    return files, usage_errors


def collect(paths: list[str]) -> tuple[list[tuple[str, NameCollision]], list[str]]:
    """Return ``([(display_path, collision), ...], usage_errors)``."""
    found: list[tuple[str, NameCollision]] = []
    files, usage_errors = iter_yaml_files(paths)
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            usage_errors.append(f"{_display(path)}: {exc.strerror or exc}")
            continue
        try:
            data = safe_load(text)
        except yaml.YAMLError:
            continue  # check-duplicate-keys / linkml-validate report parse errors
        if isinstance(data, dict):
            display = _display(path)
            found.extend((display, c) for c in find_name_collisions(data))
    return found, usage_errors


def baseline_key(path: str, collision: NameCollision) -> str:
    return f"{path}\t{collision.rows[0].source}\t{collision.name}"


def load_baseline() -> dict[str, int]:
    """``{path<TAB>section<TAB>name: grandfathered row count}``.

    The count is part of the grandfather: a third copy of a name grandfathered
    with two rows is a new accident, not the old one (the same reason
    ``check_block_scalar_comments`` stores occurrence counts).
    """
    if not BASELINE_PATH.exists():
        return {}
    baseline: dict[str, int] = {}
    for line in BASELINE_PATH.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        key, _, count = line.rpartition("\t")
        baseline[key] = int(count)
    return baseline


def _baseline_lines(baseline: dict[str, int]) -> list[str]:
    return [f"{key}\t{count}" for key, count in sorted(baseline.items())]


def describe(collision: NameCollision) -> str:
    parts = []
    for row in collision.rows:
        where = f"{row.source}[subtype={row.subtype}]" if row.subtype else row.source
        # Spell the row's own name out when the group disagrees on it, so a
        # reader can see which capitalisation sits in which section (#21687).
        parts.append(
            f"{where} as {row.name!r}" if collision.case_differing else where
        )
    return ", ".join(parts)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0],
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("paths", nargs="*", help=f"default: {', '.join(DEFAULT_ROOTS)}")
    parser.add_argument(
        "--report", action="store_true", help="print every class and exit 0"
    )
    parser.add_argument(
        "--format",
        choices=("text", "tsv"),
        default="text",
        help="report format (with --report)",
    )
    parser.add_argument(
        "--update-baseline",
        action="store_true",
        help="drop baseline rows that no longer match; never adds one",
    )
    args = parser.parse_args(argv)

    if args.update_baseline and args.paths:
        parser.error("--update-baseline is whole-KB only; re-run it with no paths.")

    found, usage_errors = collect(args.paths)
    if usage_errors:
        for message in usage_errors:
            print(f"ERROR: {message}", file=sys.stderr)
        return 2

    gated = [(p, c) for p, c in found if c.kind == GATED]
    baseline = load_baseline()

    live = {baseline_key(p, c): len(c.rows) for p, c in gated}

    if args.update_baseline:
        # Shrink only: drop fixed names and lower counts; never add or raise.
        kept = {
            key: min(count, live[key]) for key, count in baseline.items() if key in live
        }
        header = [
            line
            for line in BASELINE_PATH.read_text(encoding="utf-8").splitlines()
            if line.startswith("#")
        ]
        BASELINE_PATH.write_text(
            "\n".join(header + _baseline_lines(kept)) + "\n", encoding="utf-8"
        )
        print(
            f"kept {len(kept)} of {len(baseline)} baseline row(s); "
            f"removed {len(baseline) - len(kept)}"
        )
        return 0

    if args.report:
        if args.format == "tsv":
            print("path\tkind\tname\tcase_differing\tlost_rows\trows")
            for path, c in found:
                flag = "yes" if c.case_differing else "no"
                print(
                    f"{path}\t{c.kind}\t{c.name}\t{flag}\t{c.lost_rows}\t{describe(c)}"
                )
            return 0
        for kind in KINDS:
            group = [(p, c) for p, c in found if c.kind == kind]
            # Both counts come from the number of distinct spellings, so a group
            # mixing the two cases ('A', 'A', 'a') is counted correctly as one
            # extra node and one dropped row (#21687). Branching on
            # `case_differing` instead would call it two extra nodes and no
            # dropped row: each distinct spelling is its own node, and only the
            # repeats within one spelling are merged away.
            lost = sum(len(c.rows) - len(c.names) for _, c in group)
            split = sum(len(c.names) - 1 for _, c in group)
            cased = sum(1 for _, c in group if c.case_differing)
            label = "gated" if kind == GATED else "reported"
            suffix = (
                f", {cased} name(s) differing only in case drawn as "
                f"{split} extra node(s)"
                if cased
                else ""
            )
            print(
                f"\n== {kind} ({label}): {len(group)} name(s), "
                f"{lost} row(s) merged away{suffix} =="
            )
            for path, c in group:
                print(f"  {path}: {c.name!r} <- {describe(c)}")
        return 0

    new = [
        (p, c) for p, c in gated if len(c.rows) > baseline.get(baseline_key(p, c), 0)
    ]
    stale: list[str] = []
    if not args.paths:
        stale = sorted(
            key for key, count in baseline.items() if live.get(key, 0) < count
        )

    if stale:
        print(
            f"note: {len(stale)} baseline row(s) no longer collide. Shrink the "
            "baseline with `just update-name-collision-baseline`:"
        )
        for key in stale:
            print(f"  {key.replace(chr(9), '  ')}")
        print()

    if not new:
        others = {k: sum(1 for _, c in found if c.kind == k) for k in KINDS[1:]}
        print(
            f"OK: no new unstratified name collisions "
            f"({len(baseline) - len(stale)} grandfathered; "
            f"{others['STRATIFIED']} stratified and {others['CROSS_SECTION']} "
            "cross-section collision(s) reported by `just list-name-collisions`)."
        )
        return 0

    any_case_differing = any(c.case_differing for _, c in new)
    print("Rows naming one feature twice (issues #15443, #21687).\n")
    print(
        "The graph keys nodes on `name`, so rows spelling it identically render as\n"
        "a single node and all but the last are silently dropped. Merge the rows,\n"
        "or rename one so every row has its own name. If the rows really are the\n"
        "same feature in different subtypes, give each its own distinct\n"
        "`subtype:` instead. Any bare `target:` naming a renamed row must be\n"
        "updated too.\n"
    )
    if any_case_differing:
        print(
            "Rows marked `differing in case` below are the opposite failure, and the\n"
            "remedy is not the same. The graph does not fold case, so those rows\n"
            "render as SEPARATE nodes and nothing is dropped: one feature is drawn\n"
            "twice, splitting its edges between two nodes a reader reads as one.\n"
            "Merge them. Changing only the capitals will not clear the finding,\n"
            "because this check compares names case insensitively.\n"
        )
    for path, c in new:
        mark = " [differing in case]" if c.case_differing else ""
        print(f"  {path}: {c.name!r} <- {describe(c)}{mark}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
