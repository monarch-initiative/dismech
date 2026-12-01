"""Partition KB entries among people in balanced, unsplit groups.

A *criterion* maps each disorder entry to zero or more group keys (for
``omim-ps``, the OMIM phenotypic series it is tied to). Entries that share a
key form one *unit*, and units that share an entry are merged, so a unit is
never split between two people. Each unit gets a *weight* (by default the
number of entries in it), and units are dealt out greedily, heaviest first, to
whoever currently carries the least weight (longest-processing-time).

Entries for which the criterion returns no key are left out of the partition
and reported, rather than being dumped on somebody as singletons.

Both registries are plain dicts, so a new criterion or weight is one function
and one line::

    CRITERIA["mondo-branch"] = build_mondo_branch_criterion
    WEIGHTS["phenotypes"] = lambda unit: sum(len(e.data.get("phenotypes") or []) for e in unit.entries)

Neither the partitioner nor the CLI needs to change.
"""

from __future__ import annotations

import csv
import random
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import IO, Any


@dataclass(frozen=True)
class Entry:
    """One KB entry: its ``name`` and parsed document (read-only)."""

    name: str
    path: Path
    data: dict = field(compare=False, hash=False, repr=False)


@dataclass(frozen=True)
class GroupKey:
    """A key produced by a criterion, with a human-readable label."""

    id: str
    label: str = ""


@dataclass
class KB:
    """The corpus a criterion is built from."""

    entries: list[Entry]
    groupings: dict[str, dict] = field(default_factory=dict)

    def by_name(self) -> dict[str, Entry]:
        return {e.name: e for e in self.entries}


@dataclass
class Unit:
    """An indivisible group of entries assigned to one person."""

    id: str
    label: str
    entries: list[Entry]
    weight: float = 0.0


#: A criterion factory takes the corpus and returns ``entry -> keys``.
Criterion = Callable[[Entry], Iterable[GroupKey]]
CriterionFactory = Callable[[KB], Criterion]
WeightFunction = Callable[[Unit], float]


def _walk_omimps(obj: Any) -> Iterable[GroupKey]:
    """Yield every ``omimps_mappings`` term anywhere under ``obj``.

    >>> doc = {"mappings": {"omimps_mappings": [{"term": {"id": "OMIMPS:1", "label": "a"}}]},
    ...        "has_subtypes": [{"mappings": {"omimps_mappings": [{"term": {"id": "OMIMPS:2"}}]}}]}
    >>> [k.id for k in _walk_omimps(doc)]
    ['OMIMPS:1', 'OMIMPS:2']
    """
    if isinstance(obj, dict):
        for key, value in obj.items():
            if key == "omimps_mappings":
                for mapping in value or []:
                    term = (mapping or {}).get("term") or {}
                    if term.get("id"):
                        yield GroupKey(str(term["id"]), str(term.get("label") or ""))
            else:
                yield from _walk_omimps(value)
    elif isinstance(obj, list):
        for item in obj:
            yield from _walk_omimps(item)


def build_omim_ps_criterion(kb: KB) -> Criterion:
    """Tie each entry to the OMIM phenotypic series (``OMIMPS:``) it belongs to.

    An entry is tied to a series when either

    * the entry itself (or one of its ``has_subtypes``) carries the series in
      ``omimps_mappings``, whatever the mapping predicate; or
    * a grouping carrying the series in ``omimps_mappings`` lists the entry as a
      member, directly or through a nested grouping.

    >>> a = Entry("A", Path("A.yaml"), {"mappings": {"omimps_mappings": [{"term": {"id": "OMIMPS:1", "label": "one"}}]}})
    >>> b = Entry("B", Path("B.yaml"), {})
    >>> c = Entry("C", Path("C.yaml"), {})
    >>> g = {"name": "G", "mappings": {"omimps_mappings": [{"term": {"id": "OMIMPS:2", "label": "two"}}]},
    ...      "members": [{"member": "B"}]}
    >>> crit = build_omim_ps_criterion(KB([a, b, c], {"G": g}))
    >>> [k.id for k in crit(a)], [k.id for k in crit(b)], list(crit(c))
    (['OMIMPS:1'], ['OMIMPS:2'], [])
    """
    from dismech.groupings import grouping_disease_members

    via_groupings: dict[str, set[GroupKey]] = {}
    for grouping in kb.groupings.values():
        keys = set(_walk_omimps(grouping.get("mappings") or {}))
        if not keys:
            continue
        for member in grouping_disease_members(grouping, kb.groupings):
            via_groupings.setdefault(member, set()).update(keys)

    def criterion(entry: Entry) -> Iterable[GroupKey]:
        keys = set(_walk_omimps(entry.data)) | via_groupings.get(entry.name, set())
        return sorted(keys, key=lambda k: k.id)

    return criterion


CRITERIA: dict[str, CriterionFactory] = {
    "omim-ps": build_omim_ps_criterion,
}

WEIGHTS: dict[str, WeightFunction] = {
    "entries": lambda unit: float(len(unit.entries)),
}


def build_units(
    entries: Sequence[Entry], criterion: Criterion
) -> tuple[list[Unit], list[Entry]]:
    """Group entries into units; return ``(units, entries_without_a_key)``.

    Keys that share an entry are merged, so an entry tied to two series puts
    both series (and all their entries) into one unit.

    >>> e = [Entry(n, Path(n), {}) for n in "ABCDE"]
    >>> keys = {"A": ["x"], "B": ["x", "y"], "C": ["y"], "D": ["z"], "E": []}
    >>> units, rest = build_units(e, lambda en: [GroupKey(k, k.upper()) for k in keys[en.name]])
    >>> [(u.id, u.label, [x.name for x in u.entries]) for u in units]
    [('x+y', 'X + Y', ['A', 'B', 'C']), ('z', 'Z', ['D'])]
    >>> [x.name for x in rest]
    ['E']
    """
    parent: dict[str, str] = {}
    labels: dict[str, str] = {}

    def find(k: str) -> str:
        while parent[k] != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k

    entry_keys: dict[str, list[str]] = {}
    unkeyed: list[Entry] = []
    for entry in entries:
        keys = list(criterion(entry))
        if not keys:
            unkeyed.append(entry)
            continue
        entry_keys[entry.name] = [k.id for k in keys]
        for k in keys:
            parent.setdefault(k.id, k.id)
            if k.label or k.id not in labels:
                labels[k.id] = k.label
        first = find(keys[0].id)
        for k in keys[1:]:
            parent[find(k.id)] = first

    members: dict[str, list[Entry]] = {}
    component_keys: dict[str, set[str]] = {}
    for key in parent:
        component_keys.setdefault(find(key), set()).add(key)
    for entry in entries:
        if entry.name in entry_keys:
            members.setdefault(find(entry_keys[entry.name][0]), []).append(entry)

    units = []
    for root, ents in members.items():
        ids = sorted(component_keys[root])
        units.append(
            Unit(
                id="+".join(ids),
                label=" + ".join(labels.get(i) or i for i in ids),
                entries=sorted(ents, key=lambda e: e.name),
            )
        )
    return sorted(units, key=lambda u: u.id), unkeyed


def partition(
    units: Sequence[Unit],
    people: Sequence[str],
    weight: WeightFunction = WEIGHTS["entries"],
    seed: int = 0,
) -> dict[str, list[Unit]]:
    """Deal units to people, heaviest first, each to the lightest person.

    Ties (equal unit weights, equal person loads) are broken by a ``seed``-ed
    shuffle, so the result is deterministic for a given seed.

    Each unit's ``weight`` attribute is (re)set from ``weight`` in place, so the
    returned units report the weights they were balanced on.

    >>> us = [Unit(str(i), "", [Entry(str(j), Path("x"), {}) for j in range(n)]) for i, n in enumerate([5, 4, 3, 3, 2, 1])]
    >>> out = partition(us, ["p1", "p2"])
    >>> sorted(sum(u.weight for u in v) for v in out.values())
    [9.0, 9.0]
    >>> partition(us, ["p1", "p2"], seed=3) == partition(us, ["p1", "p2"], seed=3)
    True
    """
    if not people:
        raise ValueError("no people to partition among")
    if len(set(people)) != len(people):
        raise ValueError("duplicate names in people list")
    rng = random.Random(seed)
    for unit in units:
        unit.weight = float(weight(unit))
    order = list(units)
    rng.shuffle(order)
    order.sort(key=lambda u: -u.weight)  # stable: shuffle breaks weight ties
    rank = {p: i for i, p in enumerate(rng.sample(list(people), len(people)))}
    load = {p: 0.0 for p in people}
    out: dict[str, list[Unit]] = {p: [] for p in people}
    for unit in order:
        person = min(people, key=lambda p: (load[p], len(out[p]), rank[p]))
        out[person].append(unit)
        load[person] += unit.weight
    return out


def parse_people(spec: str) -> list[str]:
    """Read people (any labels) from a file, a comma list, or a count.

    A file holds one label per line (blank lines and ``#`` comments skipped).
    A bare integer ``N`` yields generic labels ``participant-1..participant-N``.

    >>> parse_people("team-a, team-b ,,team-c")
    ['team-a', 'team-b', 'team-c']
    >>> parse_people("3")
    ['participant-1', 'participant-2', 'participant-3']
    """
    if spec.strip().isdigit():
        return [f"participant-{i}" for i in range(1, int(spec) + 1)]
    path = Path(spec)
    if path.is_file():
        lines = path.read_text(encoding="utf-8").splitlines()
        return [
            ln.strip() for ln in lines if ln.strip() and not ln.lstrip().startswith("#")
        ]
    return [p.strip() for p in spec.split(",") if p.strip()]


def write_assignments(assignment: dict[str, list[Unit]], stream: IO[str]) -> int:
    """Write one TSV row per entry; return the number of rows."""
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow(["person", "group_id", "group_label", "entry_name", "weight"])
    rows = 0
    for person, units in assignment.items():
        for unit in sorted(units, key=lambda u: (-u.weight, u.id)):
            for entry in unit.entries:
                writer.writerow(
                    [person, unit.id, unit.label, entry.name, f"{unit.weight:g}"]
                )
                rows += 1
    return rows


def summary_table(assignment: dict[str, list[Unit]]) -> str:
    """Per-person units, entries and weight, plus the max/min spread.

    >>> u = Unit("x", "", [Entry("A", Path("a"), {})], weight=1.0)
    >>> print(summary_table({"p1": [u], "p2": []}))  # doctest: +NORMALIZE_WHITESPACE
    person	units	entries	weight
    p1	1	1	1
    p2	0	0	0
    TOTAL	1	1	1
    spread: max 1 - min 0 = 1
    """
    lines = ["person\tunits\tentries\tweight"]
    weights = []
    tot_u = tot_e = 0
    tot_w = 0.0
    for person, units in assignment.items():
        n_e = sum(len(u.entries) for u in units)
        w = sum(u.weight for u in units)
        weights.append(w)
        tot_u += len(units)
        tot_e += n_e
        tot_w += w
        lines.append(f"{person}\t{len(units)}\t{n_e}\t{w:g}")
    lines.append(f"TOTAL\t{tot_u}\t{tot_e}\t{tot_w:g}")
    hi, lo = max(weights), min(weights)
    lines.append(f"spread: max {hi:g} - min {lo:g} = {hi - lo:g}")
    return "\n".join(lines)


def load_kb(root: Path) -> KB:
    """Load every disorder entry and grouping under ``root/kb``."""
    from dismech import kb_cache
    from dismech.groupings import load_groupings_by_name

    entries = [
        Entry(str(doc["name"]), path, doc)
        for path, doc in kb_cache.iter_documents(root / "kb" / "disorders")
        if isinstance(doc, dict) and doc.get("name")
    ]
    groupings = load_groupings_by_name(
        sorted((root / "kb" / "groupings").glob("*.yaml"))
    )
    return KB(entries, groupings)
