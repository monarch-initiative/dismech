#!/usr/bin/env python3
"""Guard pathograph downstream edges with no edge-level evidence.

A ``pathophysiology[].downstream[]`` entry is a ``CausalEdge`` -- the schema's
own name for a declared causal step from one mechanism node to another (or to
a phenotype). Chris decided (dismech#21833, item 319) that every such edge
must carry at least one ``evidence`` item: a corpus-wide scan found 49.8% of
80,575 downstream edges cited nothing at all, spread across 3,246 entries
(1,084 of them with not one cited edge), and the share is rising in newer
entries (12% in 2025 H1 vs. 54% in 2026 H2) -- the opposite of what a maturing
KB should look like.

Why this is a script and not a schema constraint
--------------------------------------------------
LinkML can express "at least one" on a multivalued slot with
``minimum_cardinality: 1`` scoped to ``CausalEdge.evidence`` alone (see
``between_genes`` in the schema for the existing two-anchor precedent) --
without affecting ``evidence`` on any other class that reuses the slot by
name. That part is clean. What is not clean is the 40,000-edge backlog this
would turn into a hard failure overnight: ``linkml-validate`` has no notion of
a grandfathered record, so a schema-level minimum would fail `just validate`
on most existing disorder files (half of all edges, 3,246 of ~5,000 entries)
for a curator editing something unrelated, and would fail `just qc`'s
`validate-all` on every PR regardless of what it touches. That is exactly the
shape CLAUDE.md's "Retired Enum Values" and duplicate-key notes warn about: a
narrowing applied uniformly with no way to exempt a pre-existing record.

So the hard rule lives here instead, as an ungated, whole-KB, offline ratchet
-- the same shape as ``check_causal_targets.py`` for the bare-name targets
that sit right next to this slot. The pre-existing backlog is grandfathered in
``tests/causal_edge_evidence_baseline.txt`` (committed, shrink-only); a
downstream edge not already in that file and carrying zero evidence items
fails the guard. A brand-new disorder file, or a brand-new edge added to an
existing file, gets no grandfathering at all.

Scope
-----
Only ``pathophysiology[].downstream[]`` (``CausalEdge``). The other
bare-target slots ``check_causal_targets.py`` already walks --
``phenotypes[].sequelae``, ``phenotypes[].reports_on``,
``treatments[].target_mechanisms``, ``environmental[].influences_mechanisms``
-- use different schema classes (``PhenotypeReadout``,
``TreatmentMechanismTarget``, ``EnvironmentalMechanismTarget``) and are out of
scope for this rule, which is specifically about ``CausalEdge``.

Usage
-----
    python scripts/check_causal_edge_evidence.py                 # gate
    python scripts/check_causal_edge_evidence.py --report         # full census, exit 0
    python scripts/check_causal_edge_evidence.py --update-baseline
    python scripts/check_causal_edge_evidence.py kb/disorders/Asthma.yaml
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, NamedTuple

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dismech.yaml_io import safe_load

BASELINE_PATH = ROOT / "tests" / "causal_edge_evidence_baseline.txt"

DEFAULT_ROOTS = ("kb/disorders", "kb/modules", "kb/comorbidities")

NO_TARGET = "<no target>"


class Finding(NamedTuple):
    path: str
    source: str
    target: str

    def key(self) -> str:
        return f"{self.path}\t{self.source}\t{self.target}"


def find_in(data: dict[str, Any], display: str) -> list[Finding]:
    """Every ``downstream`` edge in *data* with no ``evidence`` item.

    Mirrors the shape of a well-formed ``CausalEdge``: ``evidence`` is a list
    under the schema's base ``evidence`` slot, so "no evidence" means the key
    is absent or the list is empty -- never a type check, which is
    ``linkml-validate``'s job.
    """
    findings: list[Finding] = []
    for item in data.get("pathophysiology") or []:
        if not isinstance(item, dict):
            continue
        source = item.get("name") or "?"
        for edge in item.get("downstream") or []:
            if not isinstance(edge, dict):
                continue
            if edge.get("evidence"):
                continue
            target = edge.get("target")
            target = target if isinstance(target, str) and target else NO_TARGET
            findings.append(Finding(display, source, target))
    return findings


def iter_yaml_files(paths: list[str]) -> tuple[list[Path], list[str]]:
    """Return ``(files, usage_errors)`` for the CLI's path arguments.

    Same convention as ``check_causal_targets.iter_yaml_files``: a directory
    argument is expanded into the ``*.yaml`` files under it, and a named
    directory holding none is a usage error. A path that does not exist is
    passed through, so :func:`collect` reports it.
    """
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


def _display(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def collect(paths: list[str]) -> tuple[list[Finding], list[str]]:
    """Return ``(findings, usage_errors)``.

    A path that cannot be read is a usage error, never a skip: nothing else
    would report it, since the argument names no file for any other gate to
    see either.
    """
    findings: list[Finding] = []
    files, usage_errors = iter_yaml_files(paths)
    for path in files:
        if path.name.endswith(".history.yaml"):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            usage_errors.append(f"{_display(path)}: {exc.strerror or exc}")
            continue
        try:
            data = safe_load(text)
        except yaml.YAMLError:
            # `check-duplicate-keys` and `linkml-validate` report a parse
            # failure with better detail; don't fail the build twice for it.
            continue
        if isinstance(data, dict):
            findings.extend(find_in(data, _display(path)))
    return findings, usage_errors


def load_baseline() -> set[str]:
    if not BASELINE_PATH.exists():
        return set()
    return {
        line.rstrip("\n")
        for line in BASELINE_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    }


def write_baseline(findings: list[Finding]) -> int:
    keys = sorted({f.key() for f in findings})
    header = (
        "# Grandfathered pathograph downstream edges with no edge-level\n"
        "# evidence (see scripts/check_causal_edge_evidence.py, dismech#21833).\n"
        "# Each line is `path<TAB>pathophysiology node name<TAB>target`. New\n"
        "# occurrences NOT listed here fail the guard, and so does any edge\n"
        "# whose source+target pair is not already a line below.\n"
        "# Regenerate with: just update-causal-edge-evidence-baseline\n"
        "# Shrink-only: remove a line once its edge carries evidence; never\n"
        "# add one to admit a newly introduced uncited edge.\n"
    )
    BASELINE_PATH.write_text(header + "\n".join(keys) + "\n", encoding="utf-8")
    return len(keys)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", help=f"default: {', '.join(DEFAULT_ROOTS)}")
    parser.add_argument(
        "--report", action="store_true", help="print the full census and exit 0"
    )
    parser.add_argument(
        "--update-baseline",
        action="store_true",
        help="rewrite the no-evidence-edge baseline from the current tree",
    )
    args = parser.parse_args()

    if args.update_baseline and args.paths:
        # Mirrors check_causal_targets.py: the baseline is only meaningful
        # over the whole tree, so scoping a rewrite to a subset would truncate
        # the committed file to that subset. `just update-causal-edge-evidence-
        # baseline` takes no paths; refuse rather than silently shrink it.
        parser.error(
            "--update-baseline rewrites the whole baseline and cannot be scoped "
            "to individual files; re-run it with no paths."
        )

    findings, usage_errors = collect(args.paths)
    if usage_errors:
        for message in usage_errors:
            print(f"ERROR: {message}", file=sys.stderr)
        return 2

    if args.update_baseline:
        n = write_baseline(findings)
        print(
            f"wrote {n} grandfathered no-evidence edge(s) to {_display(BASELINE_PATH)}"
        )
        return 0

    if args.report:
        print(f"\n== no-evidence downstream edges: {len(findings)} ==")
        for f in findings:
            print(
                f"  {f.path}\n     pathophysiology.downstream: {f.source!r} -> {f.target!r}"
            )
        return 0

    baseline = load_baseline()
    new_findings = [f for f in findings if f.key() not in baseline]

    # Rows left behind after their edge was given evidence. Never a failure --
    # the tree is strictly better than the baseline records -- but the
    # baseline's whole value is that its size is an honest measure of
    # remaining debt, and a stale row silently inflates it.
    #
    # Only computable on a full-tree scan, same caveat as
    # check_causal_targets.py: under explicit paths every row outside that
    # subset looks stale, which would make a single-file run report the whole
    # backlog as fixed.
    if args.paths:
        stale: list[str] = []
    else:
        live = {f.key() for f in findings}
        stale = sorted(baseline - live)

    if stale:
        print(
            f"note: {len(stale)} baseline row(s) no longer match anything in the "
            "KB, so those edges have since gained evidence (or were removed). "
            "Not a failure, but the grandfathered count overstates the "
            "remaining backlog by that much. Shrink it with "
            "`just update-causal-edge-evidence-baseline`:\n"
        )
        for key in stale:
            path, source, target = key.split("\t")
            print(
                f"  {path}\n     pathophysiology.downstream: {source!r} -> {target!r}"
            )
        print()

    if not new_findings:
        remaining = len(baseline) - len(stale)
        print(
            f"OK: no new uncited pathograph downstream edges "
            f"({remaining} no-evidence edge(s) grandfathered)."
        )
        return 0

    print("Pathograph downstream edge(s) with no edge-level evidence detected.\n")
    print(
        "Every `pathophysiology[].downstream[]` entry (a CausalEdge) must carry\n"
        "at least one `evidence` item supporting that specific causal step, not\n"
        "just the parent node-level claim (dismech#21833). Add an evidence item\n"
        "citing a source for this edge, or move the claim to a node-level\n"
        "description if no edge-specific source exists.\n"
    )
    for f in new_findings:
        print(f"  {f.path}")
        print(f"     pathophysiology.downstream: {f.source!r} -> {f.target!r}")
    print(f"\n{len(new_findings)} finding(s).")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
