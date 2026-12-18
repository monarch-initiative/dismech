"""Partition KB entries among people in balanced, unsplit groups.

A *criterion* maps each disorder entry to zero or more group keys (for
``omim-ps``, the OMIM phenotypic series it is tied to; for
``dismech-series``, the top-most dismech series above it). Entries that share a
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
from urllib.parse import quote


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
    grouping_paths: dict[str, Path] = field(default_factory=dict)

    def by_name(self) -> dict[str, Entry]:
        return {e.name: e for e in self.entries}


@dataclass
class Unit:
    """An indivisible group of entries assigned to one person."""

    id: str
    label: str
    entries: list[Entry]
    weight: float = 0.0
    #: The criterion keys merged into this unit (one per series).
    keys: list[GroupKey] = field(default_factory=list)
    #: OMIM members of the unit's phenotypic series (``--by omimps`` only).
    members: int = 0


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


def _subtype_children(
    entry: Entry, by_stem: dict[str, str], by_term: dict[str, set[str]], names: set[str]
) -> set[str]:
    """Names of other entries that ``entry``'s ``has_subtypes`` rows point at.

    A subtype row points at another entry when its ``curated_in`` names that
    entry's file stem, its ``subtype_term`` is that entry's ``disease_term``,
    or, for a row with no ``subtype_term``, its ``name`` is exactly that
    entry's ``name``. A grounded row never falls back to the name, so a
    generic subtype name cannot pull in an unrelated entry once the row binds
    its own term.

    >>> e = Entry("P", Path("P.yaml"), {"has_subtypes": [
    ...     {"name": "s1", "curated_in": "C1_File"},
    ...     {"name": "s2", "subtype_term": {"term": {"id": "MONDO:2"}}},
    ...     {"name": "C3"}, {"name": "inline only"}]})
    >>> sorted(_subtype_children(e, {"C1_File": "C1"}, {"MONDO:2": {"C2"}}, {"P", "C1", "C2", "C3"}))
    ['C1', 'C2', 'C3']
    >>> grounded = Entry("P", Path("P.yaml"), {"has_subtypes": [
    ...     {"name": "C3", "subtype_term": {"term": {"id": "MONDO:9"}}}]})
    >>> _subtype_children(grounded, {}, {}, {"P", "C3"})
    set()
    """
    children: set[str] = set()
    for row in entry.data.get("has_subtypes") or []:
        if not isinstance(row, dict):
            continue
        if row.get("curated_in") in by_stem:
            children.add(by_stem[row["curated_in"]])
            continue
        term = ((row.get("subtype_term") or {}).get("term") or {}).get("id")
        if term and by_term.get(term, set()) - {entry.name}:
            children |= by_term[term] - {entry.name}
            continue
        if not term and row.get("name") in names:
            children.add(row["name"])
    children.discard(entry.name)
    return children


def series_groupings(groupings: dict[str, dict]) -> set[str]:
    """Groupings that behave like a series rather than a thematic cross-cut.

    A grouping qualifies when it has at least two disease members (counting
    nested groupings' members) and every other grouping it shares a member
    with is one it is nested in, or one nested in it. ``Lysosomal Storage
    Disorders`` shares members with ``Leukodystrophies`` and so is a
    cross-cut; ``Mucopolysaccharidoses``, nested inside it and overlapping
    nothing else, is a series.

    >>> gs = {
    ...     "LSD": {"name": "LSD", "members": [{"member": "MPS", "member_type": "GROUPING"}, {"member": "Krabbe"}]},
    ...     "MPS": {"name": "MPS", "members": [{"member": "MPS I"}, {"member": "MPS II"}]},
    ...     "Leuko": {"name": "Leuko", "members": [{"member": "Krabbe"}, {"member": "Alexander"}]},
    ... }
    >>> sorted(series_groupings(gs))
    ['MPS']
    """
    from dismech.groupings import grouping_disease_members

    members = {g: grouping_disease_members(g, groupings) for g in groupings}
    children = {
        g: {
            m["member"]
            for m in (data.get("members") or [])
            if m.get("member_type") == "GROUPING" and m.get("member") in groupings
        }
        for g, data in groupings.items()
    }

    def descendants(g: str, seen: frozenset[str] = frozenset()) -> set[str]:
        out: set[str] = set()
        for c in children[g] - seen:
            out |= {c} | descendants(c, seen | {g})
        return out

    below = {g: descendants(g) for g in groupings}
    above = {g: {h for h in groupings if g in below[h]} for g in groupings}
    return {
        g
        for g in groupings
        if len(members[g]) >= 2
        and all(
            h in below[g] or h in above[g]
            for h in groupings
            if h != g and members[g] & members[h]
        )
    }


class SeriesIndex:
    """dismech's series structure: which entries sit under which series.

    A series is a dismech entry that groups others:

    * a disorder entry with at least two ``has_subtypes`` rows; or
    * a grouping that is not a thematic cross-cut (see :func:`series_groupings`).

    Parent links follow grouping membership (including nested groupings) and
    subtype rows that point at another entry (:func:`_subtype_children`).
    Grouping nodes are prefixed ``grouping:`` to keep the two namespaces apart.
    """

    def __init__(self, kb: KB):
        self.kb = kb
        self._entries = kb.by_name()
        names = set(self._entries)
        by_stem = {e.path.stem: e.name for e in kb.entries}
        by_term: dict[str, set[str]] = {}
        for e in kb.entries:
            term = ((e.data.get("disease_term") or {}).get("term") or {}).get("id")
            if term:
                by_term.setdefault(term, set()).add(e.name)
        self.parents: dict[str, set[str]] = {}
        self.series: set[str] = set()
        for e in kb.entries:
            if len(e.data.get("has_subtypes") or []) >= 2:
                self.series.add(e.name)
            for child in _subtype_children(e, by_stem, by_term, names):
                self.parents.setdefault(child, set()).add(e.name)
        grouping_series = series_groupings(kb.groupings)
        for g, data in kb.groupings.items():
            node = f"grouping:{g}"
            if g in grouping_series:
                self.series.add(node)
            for m in data.get("members") or []:
                ref = m.get("member")
                if not ref:
                    continue
                child = f"grouping:{ref}" if m.get("member_type") == "GROUPING" else ref
                self.parents.setdefault(child, set()).add(node)
        self._children: dict[str, set[str]] = {}
        for child, ps in self.parents.items():
            for p in ps:
                self._children.setdefault(p, set()).add(child)

    def ancestors(self, node: str) -> set[str]:
        seen: set[str] = set()
        stack = [node]
        while stack:
            for p in self.parents.get(stack.pop(), ()):
                if p not in seen:
                    seen.add(p)
                    stack.append(p)
        return seen - {node}

    def roots_of(self, name: str, among: set[str] | None = None) -> set[str]:
        """The top-most series above (or equal to) entry ``name``.

        With ``among``, only those series nodes count: a series outside it is
        skipped over, so a series in ``among`` nested inside one that is not
        becomes the root.
        """
        pool = self.series if among is None else self.series & among
        candidates = (self.ancestors(name) | {name}) & pool
        roots = {s for s in candidates if not (self.ancestors(s) & pool)}
        if candidates and not roots:  # a nesting cycle: pick one deterministically
            roots = {min(candidates)}
        return roots

    def resolve(self, name: str) -> str:
        """The series node for a series name; a disorder entry wins a name clash."""
        if name in self.series:
            return name
        if f"grouping:{name}" in self.series:
            return f"grouping:{name}"
        folded = [
            s
            for s in self.series
            if s.removeprefix("grouping:").casefold() == name.casefold()
        ]
        if len(folded) == 1:
            return folded[0]
        raise KeyError(f"{name!r} is not a dismech series")

    def entries_under(self, node: str) -> list[Entry]:
        """Every disorder entry at or below ``node``, sorted by name."""
        seen: set[str] = set()
        stack = [node]
        while stack:
            n = stack.pop()
            if n in seen:
                continue
            seen.add(n)
            stack.extend(self._children.get(n, ()))
        return sorted(
            (self._entries[n] for n in seen if n in self._entries), key=lambda e: e.name
        )

    def document(self, node: str) -> dict:
        if node.startswith("grouping:"):
            return self.kb.groupings[node.removeprefix("grouping:")]
        return self._entries[node].data

    def path(self, node: str, root: Path | None = None) -> str:
        if node.startswith("grouping:"):
            p = self.kb.grouping_paths.get(node.removeprefix("grouping:"))
        else:
            p = self._entries[node].path
        if p is None:
            return "?"
        return str(p.relative_to(root)) if root and p.is_absolute() else str(p)


def build_series_index(kb: KB) -> SeriesIndex:
    return SeriesIndex(kb)


def build_dismech_series_criterion(kb: KB, keep: set[str] | None = None) -> Criterion:
    """Tie each entry to the top-most dismech *series* above it (:class:`SeriesIndex`).

    Only the top-most series count, so a nested grouping or a subtyped
    disorder inside a series grouping stays with that grouping. Entries under
    no series get no key and are excluded.

    ``keep`` limits the series to those nodes (a grouping node is
    ``grouping:<name>``). A series outside ``keep`` is passed over rather than
    taking its entries with it: an entry under a dropped series keys to the
    top-most kept series beneath it, and gets no key only if there is none.

    >>> p = Entry("Parent", Path("Parent.yaml"), {"has_subtypes": [{"name": "A", "curated_in": "Child"}, {"name": "B"}]})
    >>> c = Entry("Child Disease", Path("Child.yaml"), {})
    >>> m1 = Entry("M1", Path("M1.yaml"), {"has_subtypes": [{"name": "x"}, {"name": "y"}]})
    >>> m2 = Entry("M2", Path("M2.yaml"), {})
    >>> solo = Entry("Solo", Path("Solo.yaml"), {"has_subtypes": [{"name": "only"}]})
    >>> g = {"G": {"name": "G", "members": [{"member": "M1"}, {"member": "M2"}]}}
    >>> crit = build_dismech_series_criterion(KB([p, c, m1, m2, solo], g))
    >>> {e.name: [k.id for k in crit(e)] for e in (p, c, m1, m2, solo)}
    {'Parent': ['Parent'], 'Child Disease': ['Parent'], 'M1': ['G'], 'M2': ['G'], 'Solo': []}
    """
    index = SeriesIndex(kb)

    def key(node: str) -> GroupKey:
        label = node.removeprefix("grouping:")
        return GroupKey(label, label)

    def criterion(entry: Entry) -> Iterable[GroupKey]:
        return sorted(
            (key(r) for r in index.roots_of(entry.name, keep)), key=lambda k: k.id
        )

    return criterion


CRITERIA: dict[str, CriterionFactory] = {
    "omim-ps": build_omim_ps_criterion,
    "dismech-series": build_dismech_series_criterion,
}

WEIGHTS: dict[str, WeightFunction] = {
    "entries": lambda unit: float(len(unit.entries)),
    "omim-members": lambda unit: float(unit.members),
}

#: Unit sources that are not entry criteria: each unit is an OMIM phenotypic
#: series, built in :func:`dismech.series_context.omimps_units` whether or not
#: dismech has an entry for it. Default weight: OMIM members.
UNIT_SOURCES = {"omimps": "omim-members"}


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
                keys=[GroupKey(i, labels.get(i) or i) for i in ids],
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
    """Write one TSV row per entry (one with no entry for an empty unit); return the row count."""
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow(["person", "group_id", "group_label", "entry_name", "weight"])
    rows = 0
    for person, units in assignment.items():
        for unit in sorted(units, key=lambda u: (-u.weight, u.id)):
            for name in [e.name for e in unit.entries] or [""]:
                writer.writerow([person, unit.id, unit.label, name, f"{unit.weight:g}"])
                rows += 1
    return rows


def _slug(label: str) -> str:
    """A filename-safe form of a participant label.

    >>> _slug("Team A / north")
    'team-a-north'
    """
    return "-".join("".join(c if c.isalnum() else " " for c in label.lower()).split())


def participant_filenames(people: Sequence[str]) -> dict[str, str]:
    """Map each participant to ``<slug>.txt``, rejecting clashes.

    >>> participant_filenames(["participant-1", "Team B"])
    {'participant-1': 'participant-1.txt', 'Team B': 'team-b.txt'}
    >>> participant_filenames(["Team A", "team-a"])
    Traceback (most recent call last):
    ...
    ValueError: participants 'Team A' and 'team-a' would share the file team-a.txt
    >>> participant_filenames(["!!"])
    Traceback (most recent call last):
    ...
    ValueError: participant '!!' has no letters or digits to name a file
    """
    names: dict[str, str] = {}
    owner: dict[str, str] = {}
    for person in people:
        slug = _slug(person)
        if not slug:
            raise ValueError(
                f"participant {person!r} has no letters or digits to name a file"
            )
        filename = f"{slug}.txt"
        if filename in owner:
            raise ValueError(
                f"participants {owner[filename]!r} and {person!r} would share the file {filename}"
            )
        owner[filename] = person
        names[person] = filename
    return names


def series_names(units: Sequence[Unit]) -> list[str]:
    """Series names in a participant's units, heaviest unit first.

    A unit that merges several series contributes each of their names, on
    consecutive lines.
    """
    return [
        key.label or key.id
        for unit in sorted(units, key=lambda u: (-u.weight, u.id))
        for key in (unit.keys or [GroupKey(unit.id, unit.label)])
    ]


#: Skill named in the prefilled prompt of each session link.
SERIES_SKILL = "comprehensively-curate-phenotypic-series"

#: Repository a session link opens.
SESSION_REPOSITORY = "monarch-initiative/dismech"


def session_prompt(series: str) -> str:
    """The first message of a series session: the skill, then the context command.

    >>> print(session_prompt("Series A"))
    Use the comprehensively-curate-phenotypic-series skill on the series: Series A. Start by running `just series-context "Series A"`, which lists every OMIM member of the series and the dismech entry covering it.
    """
    return (
        f"Use the {SERIES_SKILL} skill on the series: {series}. "
        f'Start by running `just series-context "{series}"`, which lists every '
        "OMIM member of the series and the dismech entry covering it."
    )


def session_link(series: str, prompt: str | None = None) -> str:
    """A Claude Code on the web link that opens a session prefilled for ``series``.

    The format is the documented "Pre-fill sessions" URL: ``repositories``
    selects the repository and ``prompt`` is the URL-encoded first message
    (``prompt``, or :func:`session_prompt` when none is given). No environment
    is named, so the session uses the user's default.

    >>> session_link("Series A").startswith(
    ...     "https://claude.ai/code?repositories=monarch-initiative/dismech&prompt=Use%20the%20")
    True
    >>> "%2B" in session_link("A + B")
    True
    """
    return (
        f"https://claude.ai/code?repositories={SESSION_REPOSITORY}"
        f"&prompt={quote(prompt or session_prompt(series), safe='')}"
    )


def _md_link_text(text: str) -> str:
    r"""Escape characters that would end Markdown link text early.

    >>> _md_link_text("Type [1] \\ 2")
    'Type \\[1\\] \\\\ 2'
    """
    return text.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")


def write_series_lists(
    assignment: dict[str, list[Unit]],
    directory: Path,
    *,
    links: bool = False,
    link: Callable[[str], str] = session_link,
) -> list[Path]:
    """Write ``<participant>.txt`` per participant: one series name per line.

    With ``links``, also write ``<participant>.links.md``: one Markdown list
    item per series, linking to a Claude Code on the web session prefilled to
    run the series skill on it (``link``, by default :func:`session_link`).
    """
    filenames = participant_filenames(list(assignment))
    directory.mkdir(parents=True, exist_ok=True)
    paths = []
    for person, units in assignment.items():
        names = series_names(units)
        path = directory / filenames[person]
        path.write_text("".join(f"{name}\n" for name in names), encoding="utf-8")
        paths.append(path)
        if links:
            link_path = path.with_suffix(".links.md")
            link_path.write_text(
                "".join(f"- [{_md_link_text(name)}]({link(name)})\n" for name in names),
                encoding="utf-8",
            )
            paths.append(link_path)
    return paths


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
    from dismech.yaml_io import safe_load_path

    entries = [
        Entry(str(doc["name"]), path, doc)
        for path, doc in kb_cache.iter_documents(root / "kb" / "disorders")
        if isinstance(doc, dict) and doc.get("name")
    ]
    groupings: dict[str, dict] = {}
    paths: dict[str, Path] = {}
    for path in sorted((root / "kb" / "groupings").glob("*.yaml")):
        data = safe_load_path(path)
        if isinstance(data, dict) and data.get("name"):
            groupings[str(data["name"])] = data
            paths[str(data["name"])] = path
    return KB(entries, groupings, paths)
