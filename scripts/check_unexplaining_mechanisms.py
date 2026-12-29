#!/usr/bin/env python3
"""Report mechanism nodes that explain no phenotype, and where phenotypes attach.

``just list-disconnected-phenotypes`` asks which phenotypes no causal edge
reaches. This asks the mirror question -- which pathophysiology nodes reach no
phenotype -- and nothing in the repository reported it.

The two failures look nothing alike in the YAML and have different fixes. A
stranded phenotype is a clinical feature with no mechanism; a stranded
mechanism is a molecular story the entry tells and then does not use. Both
entries validate, both pass ``check-causal-targets`` (every declared target
resolves), and an entry can score 100% phenotype connectivity while most of its
mechanism nodes explain nothing -- because the phenotypes are wired to the root
lesion instead, which is the second thing this reports.

A mechanism node that shares a name with a phenotype row is **not** in this
report at all. ``dismech.graph`` keys nodes on ``name`` and keeps the last row,
so such a node becomes a phenotype: it is neither counted among the mechanism
nodes nor assessed for a dead end. That affects 115 nodes across the KB; find
them with ``just list-name-collisions`` (the ``CROSS_SECTION`` class).

Three findings, per entry
------------------------
``DEAD_END``
    A pathophysiology node with no causal path to any phenotype node. The sharp
    cases are leaves: ``BRPF1-Related_Intellectual_Disability`` builds a
    six-step chain and its four terminal neuronal nodes reach nothing, while 43
    phenotypes hang off the node above them. Two of those four are
    electrophysiological (hippocampal pyramidal and MGE-derived interneuron
    excitability) and two are developmental (aberrant cortical neurogenesis,
    impaired axonal outgrowth), so they would wire to different phenotypes.

``ROOT_ATTACHED``
    Phenotype edges leaving a root node -- one with no causal predecessor,
    i.e. the lesion itself. A phenotype wired there says "patients with this
    mutation have this feature", which is an association, not a mechanism, and
    it is invisible to the connectivity metric: the phenotype counts as
    connected. ``Baraitser-Winter_Cerebrofrontofacial_Syndrome`` carries 70
    such edges, four of which name malformations that the node one step below
    describes in its own ``description``.

``HUB``
    One node carrying at least ``--hub-share`` of the entry's phenotype edges.
    Usually a node named for its own output set (``Congenital Structural
    Anomalies``, ``Multisystem Developmental and Clinical Consequences``),
    which makes no mechanistic claim.

What counts as a causal step
----------------------------
:data:`dismech.qc_plugins.CAUSAL_PREDICATES` -- ``causes``, ``leads_to``,
``triggers``, ``exacerbates`` -- the same set the ``phenotypes[].causal_inlink``
compliance metric uses, so the two can never disagree about whether an edge
explains anything. A ``treats``/``targets`` edge from a treatment, a
``readout`` edge from ``reports_on``, and a ``PREDISPOSES``/``MODULATES``
environmental link are all excluded for the reasons
``check_disconnected_phenotypes`` records.

Report-only, and deliberately not a number to drive to zero
-----------------------------------------------------------
It exits 0. A dead-end node is often correct: an entry may record a molecular
step whose clinical consequence is genuinely unknown, and deleting it to clear
a report would lose curated content. Wiring it is real curation -- the edge
asserts which mechanism produces which feature, which is frequently what the
literature does not settle. ``--strict`` exists for whoever decides to gate a
subset later.

**Read the per-entry share, not the corpus total.** An entry with a long
mechanism chain and few phenotype rows reports most of its nodes as dead ends
by construction -- the oncology entries are the clearest case, where the
pathograph is a map of driver biology and therapeutic escape rather than of
clinical features. That is a different question from a node in a
phenotype-rich entry that the entry simply never wired.

Usage::

    python scripts/check_unexplaining_mechanisms.py                  # census
    python scripts/check_unexplaining_mechanisms.py --format list
    python scripts/check_unexplaining_mechanisms.py --format tsv
    python scripts/check_unexplaining_mechanisms.py kb/disorders/X.yaml
    python scripts/check_unexplaining_mechanisms.py --finding DEAD_END --format list
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import deque
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dismech import kb_cache
from dismech.graph import build_causal_graph
from dismech.kb_cache import load_document
from dismech.qc_plugins import CAUSAL_PREDICATES

DEFAULT_KB_DIRS = ("kb/disorders",)

FINDING_DEAD_END = "DEAD_END"
FINDING_ROOT_ATTACHED = "ROOT_ATTACHED"
FINDING_HUB = "HUB"
FINDINGS = (FINDING_DEAD_END, FINDING_ROOT_ATTACHED, FINDING_HUB)

DEFAULT_HUB_SHARE = 50.0
# Below this many phenotype edges a share is noise: one node holding 2 of 3
# edges is 67% and says nothing about the entry's shape.
MIN_EDGES_FOR_SHARE = 10


@dataclass
class MechanismRow:
    """One pathophysiology node and what it reaches."""

    name: str
    phenotype_edges: int
    is_root: bool
    reaches_phenotype: bool
    downstream_mechanisms: int

    @property
    def dead_end(self) -> bool:
        return not self.reaches_phenotype


@dataclass
class EntryReport:
    path: str
    name: str
    mechanisms: list[MechanismRow] = field(default_factory=list)
    phenotype_edges: int = 0
    phenotype_nodes: int = 0
    hub_share: float = DEFAULT_HUB_SHARE

    @property
    def dead_ends(self) -> list[MechanismRow]:
        return [m for m in self.mechanisms if m.dead_end]

    @property
    def root_attached(self) -> int:
        return sum(m.phenotype_edges for m in self.mechanisms if m.is_root)

    @property
    def largest(self) -> MechanismRow | None:
        return max(self.mechanisms, key=lambda m: m.phenotype_edges, default=None)

    @property
    def largest_share(self) -> float:
        top = self.largest
        if not top or not self.phenotype_edges:
            return 0.0
        return top.phenotype_edges / self.phenotype_edges * 100

    @property
    def disconnected_layer(self) -> bool:
        """No mechanism node reaches any phenotype, so every node is a dead end.

        A different problem from a few stranded nodes, and the reason such an
        entry tops the dead-end table. ``list-disconnected-phenotypes`` sees it
        from the phenotype side; this flags it from the mechanism side.
        """
        return bool(self.mechanisms) and not self.phenotype_edges

    @property
    def findings(self) -> list[str]:
        found = []
        if self.dead_ends:
            found.append(FINDING_DEAD_END)
        if self.root_attached:
            found.append(FINDING_ROOT_ATTACHED)
        if (
            self.phenotype_edges >= MIN_EDGES_FOR_SHARE
            and self.largest_share >= self.hub_share
        ):
            found.append(FINDING_HUB)
        return found


def _display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def assess(path: Path, *, hub_share: float = DEFAULT_HUB_SHARE) -> EntryReport | None:
    """Assess one entry, or return None when it has no mechanism nodes.

    Lets an ``OSError`` propagate so that a mistyped path cannot read as a
    clean result; ``main`` collects those and exits 2. Same contract as
    ``check_disconnected_phenotypes.assess``.
    """
    data = load_document(path)
    if not isinstance(data, dict):
        return None

    graph = build_causal_graph(data)
    mechanisms = [
        name
        for name, info in graph.nodes.items()
        if info.node_type == "pathophysiology"
    ]
    if not mechanisms:
        return None
    phenotypes = {
        name for name, info in graph.nodes.items() if info.node_type == "phenotype"
    }

    # Causal adjacency, and which nodes have a causal predecessor. A self-loop
    # neither carries a mechanism forward nor makes its target non-root --
    # `check-entity-refs` gates those on `downstream` for that reason.
    causal: dict[str, set[str]] = {name: set() for name in graph.nodes}
    has_parent: set[str] = set()
    for edge in graph.edges:
        if edge.predicate not in CAUSAL_PREDICATES:
            continue
        if edge.source == edge.target or edge.source not in causal:
            continue
        causal[edge.source].add(edge.target)
        has_parent.add(edge.target)

    reaches = _nodes_reaching(causal, phenotypes)

    report = EntryReport(
        path=_display_path(path),
        name=str(data.get("name") or path.stem),
        phenotype_nodes=len(phenotypes),
        hub_share=hub_share,
    )
    for name in mechanisms:
        to_phenotypes = causal[name] & phenotypes
        report.mechanisms.append(
            MechanismRow(
                name=name,
                phenotype_edges=len(to_phenotypes),
                is_root=name not in has_parent,
                reaches_phenotype=name in reaches,
                downstream_mechanisms=len(causal[name] - phenotypes),
            )
        )
    report.phenotype_edges = sum(m.phenotype_edges for m in report.mechanisms)
    return report


def _nodes_reaching(causal: dict[str, set[str]], targets: set[str]) -> set[str]:
    """Every node with a causal path to some node in ``targets``.

    Walked backwards from the targets over a reversed adjacency, so the cost is
    one traversal rather than one per node. A target is in the result only if
    something leads to it from elsewhere; a phenotype is never "reaching"
    itself, which keeps a node that only points at itself a dead end.
    """
    reverse: dict[str, set[str]] = {}
    for source, sinks in causal.items():
        for sink in sinks:
            reverse.setdefault(sink, set()).add(source)
    seen: set[str] = set()
    queue = deque(targets)
    while queue:
        node = queue.popleft()
        for parent in reverse.get(node, ()):
            if parent not in seen:
                seen.add(parent)
                queue.append(parent)
    return seen


def _entries_in(directory: Path) -> Iterator[Path]:
    yield from (
        path
        for path in sorted(directory.glob("*.yaml"))
        if not path.name.endswith(".history.yaml")
    )


def resolve_paths(files: list[str]) -> tuple[list[Path], list[str]]:
    """``(entries, usage_errors)``; same convention as the sibling report.

    A named directory holding no ``*.yaml`` is a usage error, because a root
    typed one level too high otherwise yields no entries and reports nothing,
    which reads as a clean result. The no-argument walk is not held to it: the
    operator named no path, so there is no argument of theirs to be wrong.
    """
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


def _clip(rows: list, limit: int) -> list:
    """``limit <= 0`` means every row, as in ``list-disconnected-phenotypes``."""
    return rows if limit <= 0 else rows[:limit]


def render_summary(reports: list[EntryReport], *, limit: int) -> None:
    nodes = sum(len(r.mechanisms) for r in reports)
    dead = sum(len(r.dead_ends) for r in reports)
    edges = sum(r.phenotype_edges for r in reports)
    rooted = sum(r.root_attached for r in reports)
    hubs = [r for r in reports if FINDING_HUB in r.findings]
    severed = [r for r in reports if r.disconnected_layer]

    print(f"Entries with mechanism nodes: {len(reports)}")
    if severed:
        print(
            f"  no mechanism->phenotype edge: {len(severed)} "
            f"({sum(len(r.dead_ends) for r in severed)} of the dead ends below)"
        )
    print(f"Mechanism nodes:              {nodes}")
    if nodes:
        print(
            f"  explaining no phenotype:    {dead} "
            f"({dead / nodes * 100:.1f}%) [{FINDING_DEAD_END}]"
        )
    print(f"Mechanism -> phenotype edges: {edges}")
    if edges:
        print(
            f"  leaving a root node:        {rooted} "
            f"({rooted / edges * 100:.1f}%) [{FINDING_ROOT_ATTACHED}]"
        )
    print(f"Entries with a hub node:      {len(hubs)} [{FINDING_HUB}]")

    worst = [r for r in reports if r.dead_ends]
    worst.sort(key=lambda r: (-len(r.dead_ends), -len(r.dead_ends) / len(r.mechanisms)))
    worst = _clip(worst, limit)
    if worst:
        print(f"\n== Most mechanism nodes explaining nothing (top {len(worst)}) ==")
        for r in worst:
            names = [m.name for m in r.dead_ends]
            shown = ", ".join(names[:4])
            if len(names) > 4:
                shown += f", and {len(names) - 4} more"
            mark = "  [no mechanism->phenotype edge at all]" if r.disconnected_layer else ""
            print(
                f"  {len(r.dead_ends):3}/{len(r.mechanisms):<3} {r.path}{mark}"
                f"\n      {shown}"
            )
        print("  (--format list prints every node)")

    # Share first, then the node's own edge count: an entry whose one node holds
    # all 11 of its phenotype edges and one holding all 70 both read 100%, and
    # the second is the larger problem. Without the tie-break the table is
    # alphabetical among the 100% entries, which ranks nothing.
    ranked = sorted(
        hubs, key=lambda r: (-r.largest_share, -(r.largest.phenotype_edges if r.largest else 0))
    )
    ranked = _clip(ranked, limit)
    if ranked:
        print(
            f"\n== Largest share of phenotype edges from one node (top {len(ranked)}) =="
        )
        for r in ranked:
            top = r.largest
            assert top is not None  # a hub finding implies a largest node
            root = " [root]" if top.is_root else ""
            print(
                f"  {r.largest_share:5.1f}%  {top.phenotype_edges:3}/"
                f"{r.phenotype_edges:<3} {r.path}: {top.name!r}{root}"
            )


def render_list(reports: list[EntryReport], *, findings: set[str] | None = None) -> None:
    """Print one line per finding, restricted to ``findings`` when given."""
    wanted = findings if findings is not None else set(FINDINGS)
    for r in reports:
        if FINDING_DEAD_END in wanted:
            for m in r.dead_ends:
                print(f"{FINDING_DEAD_END}\t{r.path}\t{m.name}")
        if FINDING_ROOT_ATTACHED in wanted:
            for m in r.mechanisms:
                if m.is_root and m.phenotype_edges:
                    print(
                        f"{FINDING_ROOT_ATTACHED}\t{r.path}\t{m.name}"
                        f"\t{m.phenotype_edges} phenotype edge(s)"
                    )
        if FINDING_HUB in wanted and FINDING_HUB in r.findings:
            top = r.largest
            assert top is not None
            print(
                f"{FINDING_HUB}\t{r.path}\t{top.name}"
                f"\t{top.phenotype_edges}/{r.phenotype_edges}"
                f" ({r.largest_share:.1f}%)"
            )


def render_tsv(reports: list[EntryReport]) -> None:
    print(
        "path\tname\tmechanism_nodes\tdead_ends\tphenotype_nodes\t"
        "phenotype_edges\troot_attached_edges\tlargest_node\tlargest_share\t"
        "disconnected_layer\tfindings"
    )
    for r in reports:
        top = r.largest
        print(
            f"{r.path}\t{r.name}\t{len(r.mechanisms)}\t{len(r.dead_ends)}\t"
            f"{r.phenotype_nodes}\t{r.phenotype_edges}\t{r.root_attached}\t"
            f"{top.name if top else ''}\t{r.largest_share:.1f}\t"
            f"{str(r.disconnected_layer).lower()}\t{','.join(r.findings)}"
        )


def render_json(reports: list[EntryReport], *, findings: set[str] | None = None) -> None:
    wanted = findings if findings is not None else set(FINDINGS)
    print(
        json.dumps(
            [
                {
                    "path": r.path,
                    "name": r.name,
                    "mechanism_nodes": len(r.mechanisms),
                    "phenotype_nodes": r.phenotype_nodes,
                    "phenotype_edges": r.phenotype_edges,
                    "root_attached_edges": r.root_attached,
                    "largest_share": round(r.largest_share, 1),
                    "disconnected_layer": r.disconnected_layer,
                    "findings": r.findings,
                    "dead_ends": (
                        [m.name for m in r.dead_ends]
                        if FINDING_DEAD_END in wanted
                        else []
                    ),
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
    parser.add_argument("files", nargs="*", help=f"default: {', '.join(DEFAULT_KB_DIRS)}")
    parser.add_argument(
        "--format",
        choices=("summary", "list", "tsv", "json"),
        default="summary",
    )
    parser.add_argument(
        "--finding",
        action="append",
        choices=FINDINGS,
        help="only entries carrying this finding; repeatable",
    )
    parser.add_argument(
        "--hub-share",
        type=float,
        default=DEFAULT_HUB_SHARE,
        help=(
            "percentage of an entry's phenotype edges from one node that counts "
            f"as a hub (default {DEFAULT_HUB_SHARE:.0f}; needs at least "
            f"{MIN_EDGES_FOR_SHARE} edges)"
        ),
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=25,
        help="rows per summary table; 0 or less shows every row",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="exit 1 when any entry carries a selected finding",
    )
    args = parser.parse_args(argv)

    # One corpus walk, so the parsed-document cache has no hits to collect and
    # would be pure cost. An explicit DISMECH_KB_CACHE still wins, and pytest
    # importing this beside other scanners in one process is the case the
    # cache exists for (CLAUDE.md, issue #11942).
    kb_cache.default_off()

    entries, usage_errors = resolve_paths(args.files)
    reports: list[EntryReport] = []
    for path in entries:
        try:
            report = assess(path, hub_share=args.hub_share)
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
    if args.finding:
        reports = [r for r in reports if selected & set(r.findings)]

    if args.format == "summary":
        render_summary(reports, limit=args.limit)
    elif args.format == "list":
        render_list(reports, findings=selected)
    elif args.format == "tsv":
        render_tsv(reports)
    else:
        render_json(reports, findings=selected)

    if args.strict and any(selected & set(r.findings) for r in reports):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
