"""OMIM phenotypic-series membership, and the context table for one dismech series.

Two jobs:

* **Build** ``cache/omimps/series_members.tsv``: one row per OMIM member of
  every OMIM phenotypic series (``OMIMPS:``), with its title, its MONDO
  class(es) and its causal gene(s). Membership and titles come from Mondo's
  ingest of OMIM (the ``sqlite:obo:omim`` build, ``mondo/sources/omim.owl``),
  where a member is an ``rdfs:subClassOf`` the series; gene symbols come from
  the ``sqlite:obo:mondo`` build. No OMIM API key is involved. The file is
  committed, so reading it needs neither build.
* **Report** the context of one dismech series (:func:`series_context`): every
  OMIM member of its phenotypic series, whether dismech has an entry for it or
  not, and the dismech entries and subtype rows that match no member. The
  ``comprehensively-curate-phenotypic-series`` skill runs this first, so the
  curating agent does not have to look anything up in OMIM.

Members are matched to dismech on MONDO identifiers: an entry's
``disease_term``, its ``has_subtypes[].subtype_term``, and its
``skos:exactMatch`` or ``skos:narrowMatch`` MONDO mappings
(:data:`COVERING_PREDICATES`).
"""

from __future__ import annotations

import csv
import re
import sqlite3
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import IO

from dismech.partition import (
    KB,
    SERIES_SKILL,
    Entry,
    GroupKey,
    SeriesIndex,
    Unit,
    build_series_index,
    session_link,
    session_prompt,
)

COLUMNS = [
    "series_id",
    "series_label",
    "series_mondo_ids",
    "member_omim_id",
    "member_title",
    "member_mondo_ids",
    "genes",
]


@dataclass(frozen=True)
class Member:
    """One OMIM member of a phenotypic series."""

    omim_id: str
    title: str
    mondo_ids: tuple[str, ...] = ()
    genes: tuple[str, ...] = ()


@dataclass
class Series:
    """One OMIM phenotypic series and its members."""

    id: str
    label: str
    mondo_ids: tuple[str, ...] = ()
    members: list[Member] = field(default_factory=list)


@dataclass
class OmimpsIndex:
    """The committed membership table, indexed for lookup."""

    series: dict[str, Series] = field(default_factory=dict)

    def by_mondo(self) -> dict[str, set[str]]:
        """Map each MONDO id that is exactMatch to a series onto those series."""
        out: dict[str, set[str]] = {}
        for s in self.series.values():
            for m in s.mondo_ids:
                out.setdefault(m, set()).add(s.id)
        return out


def _split(value: str) -> tuple[str, ...]:
    return tuple(v for v in value.split(";") if v)


def read_members(stream: Iterable[str]) -> OmimpsIndex:
    """Parse the membership TSV, skipping ``#`` comment lines.

    >>> rows = ["# a comment", "\\t".join(COLUMNS),
    ...         "OMIMPS:1\\tS\\tMONDO:9\\tOMIM:2\\tt\\tMONDO:3\\tABC;DEF"]
    >>> idx = read_members(rows)
    >>> s = idx.series["OMIMPS:1"]
    >>> s.mondo_ids, s.members[0].genes, idx.by_mondo()
    (('MONDO:9',), ('ABC', 'DEF'), {'MONDO:9': {'OMIMPS:1'}})
    """
    index = OmimpsIndex()
    lines = (line for line in stream if not line.startswith("#"))
    for row in csv.DictReader(lines, delimiter="\t", restval=""):
        sid = row["series_id"]
        series = index.series.get(sid)
        if series is None:
            series = Series(sid, row["series_label"], _split(row["series_mondo_ids"]))
            index.series[sid] = series
        if row["member_omim_id"]:
            series.members.append(
                Member(
                    row["member_omim_id"],
                    row["member_title"],
                    _split(row["member_mondo_ids"]),
                    _split(row["genes"]),
                )
            )
    return index


def members_path(root: Path) -> Path:
    return root / "cache" / "omimps" / "series_members.tsv"


def load_members(root: Path) -> OmimpsIndex:
    path = members_path(root)
    with path.open(encoding="utf-8") as stream:
        return read_members(stream)


# --- building the table -------------------------------------------------


def _version(con: sqlite3.Connection) -> str:
    row = con.execute(
        "SELECT object FROM statements WHERE predicate = 'owl:versionIRI' LIMIT 1"
    ).fetchone()
    return row[0] if row else "unknown"


def build_members(omim_db: Path, mondo_db: Path) -> tuple[list[Series], dict[str, str]]:
    """Read every phenotypic series and its members from the local builds.

    Returns the series (sorted by id, members sorted by OMIM id) and the
    version IRIs of the two builds, for the file header.
    """
    omim = sqlite3.connect(f"file:{omim_db}?mode=ro", uri=True)
    mondo = sqlite3.connect(f"file:{mondo_db}?mode=ro", uri=True)

    def labels(con: sqlite3.Connection, ids: Sequence[str]) -> dict[str, str]:
        out: dict[str, str] = {}
        for chunk in range(0, len(ids), 500):
            part = list(ids[chunk : chunk + 500])
            marks = ",".join("?" * len(part))
            out.update(
                con.execute(
                    f"SELECT subject, value FROM rdfs_label_statement WHERE subject IN ({marks})",
                    part,
                ).fetchall()
            )
        return out

    series_ids = [
        r[0]
        for r in omim.execute(
            "SELECT DISTINCT subject FROM statements "
            "WHERE subject LIKE 'OMIMPS:%' AND predicate = 'rdfs:label' ORDER BY subject"
        )
    ]
    series_labels = labels(omim, series_ids)

    def exact_mondo(subject: str) -> tuple[str, ...]:
        return tuple(
            sorted(
                r[0]
                for r in omim.execute(
                    "SELECT object FROM statements WHERE subject = ? "
                    "AND predicate = 'skos:exactMatch' AND object LIKE 'MONDO:%'",
                    (subject,),
                )
            )
        )

    out: list[Series] = []
    gene_ids: set[str] = set()
    raw: dict[str, list[tuple[str, tuple[str, ...], tuple[str, ...]]]] = {}
    for sid in series_ids:
        members = sorted(
            r[0]
            for r in omim.execute(
                "SELECT DISTINCT subject FROM statements WHERE object = ? "
                "AND predicate = 'rdfs:subClassOf' AND subject LIKE 'OMIM:%'",
                (sid,),
            )
        )
        raw[sid] = []
        for m in members:
            genes = tuple(
                sorted(
                    r[0]
                    for r in omim.execute(
                        "SELECT object FROM owl_subclass_of_some_values_from "
                        "WHERE subject = ? AND predicate = 'RO:0004003' "
                        "AND object LIKE 'HGNC:%'",
                        (m,),
                    )
                )
            )
            gene_ids.update(genes)
            raw[sid].append((m, exact_mondo(m), genes))
    member_titles = labels(omim, [m for rows in raw.values() for m, _, _ in rows])
    symbols = labels(mondo, sorted(gene_ids))
    for sid in series_ids:
        series = Series(sid, series_labels.get(sid, ""), exact_mondo(sid))
        for m, mondo_ids, genes in raw[sid]:
            series.members.append(
                Member(
                    m,
                    member_titles.get(m, ""),
                    mondo_ids,
                    tuple(symbols.get(g, g) for g in genes),
                )
            )
        out.append(series)
    versions = {"omim": _version(omim), "mondo": _version(mondo)}
    return out, versions


def write_members(
    series: Sequence[Series], versions: dict[str, str], stream: IO[str]
) -> int:
    """Write the membership TSV; return the number of member rows.

    A series with no members still gets one row with empty member columns, so
    a lookup from its MONDO class still finds it.
    """
    stream.write(
        "# OMIM phenotypic series members. Generated by "
        "`just build-omimps-series-members`; do not hand-edit.\n"
        f"# Membership and titles: {versions.get('omim', 'unknown')}\n"
        f"# Gene symbols: {versions.get('mondo', 'unknown')}\n"
    )

    def write(fields: list[str]) -> None:
        # Trailing empty fields are dropped rather than written as trailing
        # tabs, which the whitespace pre-commit hook would strip anyway; the
        # reader fills them back in as empty.
        while fields and not fields[-1]:
            fields.pop()
        stream.write("\t".join(fields) + "\n")

    write(list(COLUMNS))
    rows = 0
    for s in series:
        head = [s.id, s.label, ";".join(s.mondo_ids)]
        if not s.members:
            write(head)
        for m in s.members:
            write(head + [m.omim_id, m.title, ";".join(m.mondo_ids), ";".join(m.genes)])
            rows += 1
    return rows


# --- the context table for one dismech series ---------------------------


#: Mapping predicates under which a dismech item names, or covers, a MONDO class.
COVERING_PREDICATES = ("skos:exactMatch", "skos:narrowMatch")


def _mondo_ids(doc: dict, predicates: Sequence[str] = ("skos:exactMatch",)) -> set[str]:
    """MONDO ids for ``doc``: its disease or subtype term, plus mappings under ``predicates``.

    >>> doc = {"disease_term": {"term": {"id": "MONDO:1"}},
    ...     "mappings": {"mondo_mappings": [
    ...         {"term": {"id": "MONDO:2"}, "mapping_predicate": "skos:exactMatch"},
    ...         {"term": {"id": "MONDO:3"}, "mapping_predicate": "skos:narrowMatch"},
    ...         {"term": {"id": "MONDO:4"}, "mapping_predicate": "skos:broadMatch"}]}}
    >>> sorted(_mondo_ids(doc)), sorted(_mondo_ids(doc, COVERING_PREDICATES))
    (['MONDO:1', 'MONDO:2'], ['MONDO:1', 'MONDO:2', 'MONDO:3'])
    """
    ids: set[str] = set()
    for slot in ("disease_term", "subtype_term"):
        term = ((doc.get(slot) or {}).get("term") or {}).get("id")
        if term:
            ids.add(term)
    for m in (doc.get("mappings") or {}).get("mondo_mappings") or []:
        tid = ((m or {}).get("term") or {}).get("id")
        if tid and m.get("mapping_predicate") in predicates:
            ids.add(tid)
    return {str(i) for i in ids if str(i).startswith("MONDO:")}


def _gene_labels(descriptors) -> frozenset[str]:
    return frozenset(
        str(
            ((d or {}).get("term") or {}).get("label")
            or (d or {}).get("preferred_term")
            or ""
        )
        for d in descriptors or []
    ) - {""}


def _omimps_ids(doc: dict) -> set[str]:
    return {
        str(((m or {}).get("term") or {}).get("id"))
        for m in (doc.get("mappings") or {}).get("omimps_mappings") or []
        if ((m or {}).get("term") or {}).get("id")
    }


def series_omimps(root_doc: dict, index: OmimpsIndex) -> list[tuple[str, str]]:
    """The OMIM phenotypic series of a dismech series root, with how each was found.

    A series is found from the root's own ``omimps_mappings``, or from Mondo:
    a MONDO id naming the root that is ``exactMatch`` to an ``OMIMPS:`` id.

    >>> idx = OmimpsIndex({"OMIMPS:1": Series("OMIMPS:1", "one", ("MONDO:1",))})
    >>> series_omimps({"disease_term": {"term": {"id": "MONDO:1"}}}, idx)
    [('OMIMPS:1', 'Mondo: MONDO:1 exactMatch OMIMPS:1')]
    >>> series_omimps({"mappings": {"omimps_mappings": [{"term": {"id": "OMIMPS:1"}}]}}, idx)
    [('OMIMPS:1', 'omimps_mappings on the series')]
    """
    found: dict[str, str] = {}
    for sid in sorted(_omimps_ids(root_doc)):
        found[sid] = "omimps_mappings on the series"
    by_mondo = index.by_mondo()
    for mid in sorted(_mondo_ids(root_doc)):
        for sid in sorted(by_mondo.get(mid, ())):
            found.setdefault(sid, f"Mondo: {mid} exactMatch {sid}")
    return sorted(found.items())


@dataclass(frozen=True)
class DismechItem:
    """An entry, or one subtype row of an entry, with the MONDO ids and genes it covers."""

    entry: str
    path: str
    subtype: str = ""
    mondo_ids: frozenset[str] = frozenset()
    genes: frozenset[str] = frozenset()

    @property
    def label(self) -> str:
        return f"{self.entry} → subtype {self.subtype}" if self.subtype else self.entry


def dismech_items(
    entries: Sequence[Entry], root: Path | None = None
) -> list[DismechItem]:
    """Each entry and each of its subtype rows, as matchable items.

    An entry's genes are its causative ``genetic`` rows, used only when it has
    no subtype rows; otherwise each row carries its own ``genes``.

    >>> e = Entry("E", Path("E.yaml"), {"disease_term": {"term": {"id": "MONDO:1"}},
    ...     "has_subtypes": [{"name": "T1", "genes": [{"term": {"label": "ABC"}}],
    ...         "mappings": {"mondo_mappings": [{"term": {"id": "MONDO:2"},
    ...                                          "mapping_predicate": "skos:narrowMatch"}]}}]})
    >>> [(i.label, sorted(i.mondo_ids), sorted(i.genes)) for i in dismech_items([e])]
    [('E', ['MONDO:1'], []), ('E → subtype T1', ['MONDO:2'], ['ABC'])]
    """
    items: list[DismechItem] = []
    for e in entries:
        path = (
            str(e.path.relative_to(root))
            if root and e.path.is_absolute()
            else str(e.path)
        )
        rows = [
            r
            for r in e.data.get("has_subtypes") or []
            if isinstance(r, dict) and r.get("name")
        ]
        genes = (
            frozenset()
            if rows
            else _gene_labels(
                g.get("gene_term")
                for g in e.data.get("genetic") or []
                if isinstance(g, dict) and g.get("relationship_type") == "CAUSATIVE"
            )
        )
        items.append(
            DismechItem(
                e.name,
                path,
                "",
                frozenset(_mondo_ids(e.data, COVERING_PREDICATES)),
                genes,
            )
        )
        for row in rows:
            items.append(
                DismechItem(
                    e.name,
                    path,
                    str(row["name"]),
                    frozenset(_mondo_ids(row, COVERING_PREDICATES)),
                    _gene_labels(row.get("genes")),
                )
            )
    return items


#: MONDO mapping predicates that tie an entry anywhere in the KB to an OMIM
#: member's MONDO class, for the "has an entry elsewhere" state. ``broadMatch``
#: is included so a narrower entry is still found; the predicate is shown.
ELSEWHERE_PREDICATES = ("skos:exactMatch", "skos:narrowMatch", "skos:broadMatch")


def _mondo_matches(doc: dict, predicates: Sequence[str]) -> dict[str, str]:
    """MONDO ids for ``doc`` with how each was found.

    >>> _mondo_matches({"subtype_term": {"term": {"id": "MONDO:1"}},
    ...     "mappings": {"mondo_mappings": [
    ...         {"term": {"id": "MONDO:2"}, "mapping_predicate": "skos:broadMatch"}]}},
    ...     ELSEWHERE_PREDICATES)
    {'MONDO:1': 'subtype_term', 'MONDO:2': 'skos:broadMatch'}
    """
    found: dict[str, str] = {}
    for slot in ("disease_term", "subtype_term"):
        term = ((doc.get(slot) or {}).get("term") or {}).get("id")
        if term and str(term).startswith("MONDO:"):
            found.setdefault(str(term), slot)
    for m in (doc.get("mappings") or {}).get("mondo_mappings") or []:
        tid = ((m or {}).get("term") or {}).get("id")
        pred = (m or {}).get("mapping_predicate")
        if tid and str(tid).startswith("MONDO:") and pred in predicates:
            found.setdefault(str(tid), str(pred))
    return found


@dataclass(frozen=True)
class KbMatch:
    """An entry or subtype row anywhere in the KB, and how it names a MONDO class."""

    label: str
    path: str
    how: str

    def describe(self) -> str:
        return f"{self.label} (`{self.path}`, {self.how})"


def kb_mondo_index(
    entries: Sequence[Entry], root: Path | None = None
) -> dict[str, list[KbMatch]]:
    """Map each MONDO id named by any entry or subtype row onto those items.

    >>> e = Entry("E", Path("E.yaml"), {"disease_term": {"term": {"id": "MONDO:1"}},
    ...     "has_subtypes": [{"name": "T", "subtype_term": {"term": {"id": "MONDO:2"}}}]})
    >>> {k: [m.describe() for m in v] for k, v in kb_mondo_index([e]).items()}
    {'MONDO:1': ['E (`E.yaml`, disease_term)'], 'MONDO:2': ['E → subtype T (`E.yaml`, subtype_term)']}
    """
    index: dict[str, list[KbMatch]] = {}
    for e in entries:
        path = (
            str(e.path.relative_to(root))
            if root and e.path.is_absolute()
            else str(e.path)
        )
        docs = [(e.name, e.data)] + [
            (f"{e.name} → subtype {r['name']}", r)
            for r in e.data.get("has_subtypes") or []
            if isinstance(r, dict) and r.get("name")
        ]
        for label, doc in docs:
            for mid, how in _mondo_matches(doc, ELSEWHERE_PREDICATES).items():
                index.setdefault(mid, []).append(KbMatch(label, path, how))
    return index


#: The three states of an OMIM member against the KB.
IN_SERIES = "in series"
ELSEWHERE = "entry elsewhere"
MISSING = "no entry"


def _cell(text: str) -> str:
    return str(text).replace("|", "\\|")


@dataclass
class MemberRow:
    """One OMIM member and the dismech items covering it (empty when none)."""

    member: Member
    hits: list[DismechItem]
    gene_match: bool = False
    elsewhere: list[KbMatch] = field(default_factory=list)

    @property
    def status(self) -> str:
        """:data:`IN_SERIES`, :data:`ELSEWHERE` or :data:`MISSING`."""
        if self.hits:
            return IN_SERIES
        return ELSEWHERE if self.elsewhere else MISSING

    @property
    def where(self) -> str:
        if self.elsewhere and not self.hits:
            return "; ".join(k.describe() for k in self.elsewhere)
        suffix = " (gene match)" if self.gene_match else ""
        return "; ".join(f"{i.label}{suffix}" for i in self.hits)


@dataclass
class SeriesBlock:
    """One OMIM phenotypic series of a dismech series, with how it was found."""

    id: str
    label: str
    how: str
    rows: list[MemberRow]


@dataclass
class SeriesContext:
    """Everything :func:`render_context` and :func:`render_compact` print."""

    name: str
    kind: str
    path: str
    entries: int
    classification: SeriesKind
    blocks: list[SeriesBlock]
    unmatched: list[DismechItem]
    #: The ``just series-context`` argument that reprints this context.
    key: str = ""
    #: For an OMIM phenotypic series context, the dismech entries and groupings
    #: modelling the series (possibly none); ``None`` for a dismech series.
    modelled_by: list[str] | None = None
    #: The disorder entries counted in ``entries``.
    entry_list: list[Entry] = field(default_factory=list)

    @property
    def command(self) -> str:
        return f'just series-context "{self.key or self.name}"'

    @property
    def is_omimps(self) -> bool:
        return self.modelled_by is not None

    def counts(self) -> dict[str, int]:
        """How many OMIM members are in each of the three states."""
        out = {IN_SERIES: 0, ELSEWHERE: 0, MISSING: 0}
        for b in self.blocks:
            for r in b.rows:
                out[r.status] += 1
        return out

    def counts_line(self) -> str:
        c = self.counts()
        return (
            f"OMIM members: {c[IN_SERIES]} covered in the series, "
            f"{c[ELSEWHERE]} with an entry elsewhere in kb/disorders "
            f"(not in the series), {c[MISSING]} with no entry anywhere."
        )


def _match_members(
    found: Sequence[tuple[str, str]],
    items: Sequence[DismechItem],
    index: OmimpsIndex,
    kb_index: dict[str, list[KbMatch]],
) -> tuple[list[SeriesBlock], set[DismechItem]]:
    """One :class:`SeriesBlock` per OMIM phenotypic series in ``found``.

    Each member is matched to ``items`` on MONDO id; failing that, to an entry
    anywhere else in the KB (``kb_index``); failing that, to an item sharing
    a causal gene. Returns the blocks and the items that matched a member.
    """
    series_paths = {i.path for i in items}
    by_mondo: dict[str, list[DismechItem]] = {}
    for item in items:
        for mid in item.mondo_ids:
            by_mondo.setdefault(mid, []).append(item)
    matched: set[DismechItem] = set()
    blocks: list[SeriesBlock] = []
    for sid, how in found:
        series = index.series.get(sid)
        label = series.label if series else "(not in cache/omimps/series_members.tsv)"
        rows: list[MemberRow] = []
        for m in series.members if series else []:
            hits = sorted(
                {i for mid in m.mondo_ids for i in by_mondo.get(mid, [])},
                key=lambda i: i.label,
            )
            gene_match = False
            elsewhere: list[KbMatch] = []
            if not hits:
                elsewhere = sorted(
                    {
                        k
                        for mid in m.mondo_ids
                        for k in kb_index.get(mid, [])
                        if k.path not in series_paths
                    },
                    key=lambda k: k.label,
                )
            if not hits and not elsewhere and m.genes:
                hits = sorted(
                    {i for i in items if i.genes & set(m.genes)}, key=lambda i: i.label
                )
                gene_match = bool(hits)
            matched.update(hits)
            rows.append(MemberRow(m, hits, gene_match, elsewhere))
        blocks.append(SeriesBlock(sid, label, how, rows))
    return blocks, matched


def build_context(
    name: str,
    kb: KB,
    index: OmimpsIndex,
    series_index: SeriesIndex | None = None,
    root: Path | None = None,
    kb_index: dict[str, list[KbMatch]] | None = None,
) -> SeriesContext:
    """Match the OMIM members of a dismech series' phenotypic series to dismech.

    A member no series item covers is looked up across all of ``kb`` (pass
    ``kb_index`` from :func:`kb_mondo_index` to reuse one across calls).
    Raises ``KeyError`` when ``name`` is not a dismech series.
    """
    sx = series_index or build_series_index(kb)
    kb_index = kb_mondo_index(kb.entries, root) if kb_index is None else kb_index
    node = sx.resolve(name)
    entries = sx.entries_under(node)
    items = dismech_items(entries, root)
    found = series_omimps(sx.document(node), index)
    blocks, matched = _match_members(found, items, index, kb_index)

    series_mondo = {
        m
        for sid, _ in found
        if sid in index.series
        for m in index.series[sid].mondo_ids
    }
    return SeriesContext(
        name=name,
        kind="grouping" if node.startswith("grouping:") else "disorder entry",
        path=sx.path(node, root),
        entries=len(entries),
        classification=classify_series(node, sx, index),
        blocks=blocks,
        unmatched=[
            i for i in items if i not in matched and not (i.mondo_ids & series_mondo)
        ],
    )


# --- the context table for one OMIM phenotypic series ---------------------

OMIMPS_ID = re.compile(r"OMIMPS:\d+")


def omimps_display(series: Series) -> str:
    """How a phenotypic series is named in lists and prompts: label, then id.

    >>> omimps_display(Series("OMIMPS:209900", "Bardet-Biedl syndrome"))
    'Bardet-Biedl syndrome (OMIMPS:209900)'
    """
    return f"{series.label} ({series.id})"


def resolve_omimps(name: str, index: OmimpsIndex) -> str:
    """The ``OMIMPS:`` id named by ``name``: an id, a display name, or a label.

    An ``OMIMPS:`` id anywhere in ``name`` wins; otherwise ``name`` must equal
    one series label, ignoring case. Raises ``KeyError`` otherwise.

    >>> idx = OmimpsIndex({"OMIMPS:1": Series("OMIMPS:1", "One syndrome")})
    >>> resolve_omimps("OMIMPS:1", idx), resolve_omimps("one SYNDROME", idx)
    ('OMIMPS:1', 'OMIMPS:1')
    >>> resolve_omimps("One syndrome (OMIMPS:1)", idx)
    'OMIMPS:1'
    >>> resolve_omimps("OMIMPS:2", idx)
    Traceback (most recent call last):
    ...
    KeyError: 'OMIMPS:2 is not in cache/omimps/series_members.tsv'
    """
    found = OMIMPS_ID.search(name)
    if found:
        if found.group(0) in index.series:
            return found.group(0)
        raise KeyError(f"{found.group(0)} is not in cache/omimps/series_members.tsv")
    folded = [
        s.id for s in index.series.values() if s.label.casefold() == name.casefold()
    ]
    if len(folded) == 1:
        return folded[0]
    raise KeyError(f"{name!r} is not an OMIM phenotypic series label")


def omimps_model_index(kb: KB, index: OmimpsIndex) -> dict[str, list[tuple[str, str]]]:
    """For every phenotypic series, the dismech entries and groupings modelling it.

    A node models a series when it (or one of its subtype rows) carries the
    series in ``omimps_mappings``, or when its own MONDO id (``disease_term``
    or an ``exactMatch`` mapping) is ``exactMatch`` to the series in Mondo.
    Grouping nodes are prefixed ``grouping:``, as in :class:`SeriesIndex`.

    >>> idx = OmimpsIndex({"OMIMPS:1": Series("OMIMPS:1", "one", ("MONDO:9",))})
    >>> a = Entry("A", Path("A.yaml"), {"disease_term": {"term": {"id": "MONDO:9"}}})
    >>> g = {"name": "G", "mappings": {"omimps_mappings": [{"term": {"id": "OMIMPS:1"}}]}}
    >>> omimps_model_index(KB([a], {"G": g}), idx)
    {'OMIMPS:1': [('A', 'MONDO:9 exactMatch OMIMPS:1'), ('grouping:G', 'omimps_mappings')]}
    """
    from dismech.partition import _walk_omimps

    by_mondo = index.by_mondo()
    docs = [(e.name, e.data) for e in kb.entries] + [
        (f"grouping:{g}", d) for g, d in kb.groupings.items()
    ]
    found: dict[str, dict[str, str]] = {}
    for node, doc in docs:
        for k in _walk_omimps(doc):
            found.setdefault(k.id, {})[node] = "omimps_mappings"
        for mid in sorted(_mondo_ids(doc)):
            for sid in by_mondo.get(mid, ()):
                found.setdefault(sid, {}).setdefault(node, f"{mid} exactMatch {sid}")
    return {sid: sorted(nodes.items()) for sid, nodes in sorted(found.items())}


def build_omimps_context(
    name: str,
    kb: KB,
    index: OmimpsIndex,
    series_index: SeriesIndex | None = None,
    root: Path | None = None,
    kb_index: dict[str, list[KbMatch]] | None = None,
    model_index: dict[str, list[tuple[str, str]]] | None = None,
) -> SeriesContext:
    """Match the OMIM members of one phenotypic series to dismech.

    ``name`` is an ``OMIMPS:`` id or a series label (:func:`resolve_omimps`).
    A member is *in series* when an entry or subtype row at or below a node
    modelling the series (:func:`omimps_model_index`; pass one to reuse it) covers it, *entry elsewhere*
    when some other entry names its MONDO class, and *no entry* otherwise.
    Raises ``KeyError`` when ``name`` names no series.
    """
    sid = resolve_omimps(name, index)
    series = index.series[sid]
    sx = series_index or build_series_index(kb)
    kb_index = kb_mondo_index(kb.entries, root) if kb_index is None else kb_index
    if model_index is None:
        model_index = omimps_model_index(kb, index)
    models = model_index.get(sid, [])
    entries = sorted(
        {e for node, _ in models for e in sx.entries_under(node)},
        key=lambda e: e.name,
    )
    items = dismech_items(entries, root)
    blocks, matched = _match_members(
        [(sid, "cache/omimps/series_members.tsv")], items, index, kb_index
    )
    return SeriesContext(
        name=omimps_display(series),
        kind="OMIM phenotypic series",
        path=sid,
        entries=len(entries),
        classification=SeriesKind(
            series.label, "mendelian", "OMIM phenotypic series", len(entries)
        ),
        blocks=blocks,
        unmatched=[
            i
            for i in items
            if i not in matched and not (i.mondo_ids & set(series.mondo_ids))
        ],
        key=sid,
        entry_list=entries,
        modelled_by=[
            f"{node.removeprefix('grouping:')} "
            f"({'grouping' if node.startswith('grouping:') else 'disorder entry'} "
            f"`{sx.path(node, root)}`, {how})"
            for node, how in models
        ],
    )


def omimps_units(contexts: dict[str, SeriesContext], index: OmimpsIndex) -> list[Unit]:
    """One partition unit per OMIM phenotypic series.

    ``contexts`` maps each ``OMIMPS:`` id to its :func:`build_omimps_context`.
    A unit's entries are the disorder entries modelling the series (often
    none), and ``members`` its OMIM member count, the ``omim-members`` weight.
    """
    units = []
    for sid, series in sorted(index.series.items()):
        ctx = contexts[sid]
        units.append(
            Unit(
                id=sid,
                label=ctx.name,
                entries=list(ctx.entry_list),
                keys=[GroupKey(sid, ctx.name)],
                members=len(series.members),
            )
        )
    return units


def context_for(
    name: str,
    kb: KB,
    index: OmimpsIndex,
    series_index: SeriesIndex | None = None,
    root: Path | None = None,
) -> SeriesContext:
    """The context for ``name``: an ``OMIMPS:`` id, a dismech series, or an OMIM label.

    An ``OMIMPS:`` id is always an OMIM phenotypic series. Otherwise a dismech
    series of that name wins, and an OMIM series label is tried last.
    """
    if OMIMPS_ID.search(name):
        return build_omimps_context(name, kb, index, series_index, root)
    try:
        return build_context(name, kb, index, series_index, root)
    except KeyError:
        try:
            return build_omimps_context(name, kb, index, series_index, root)
        except KeyError:
            raise KeyError(
                f"{name!r} is neither a dismech series nor an OMIM phenotypic series"
            ) from None


NO_OMIMPS = (
    "No OMIM phenotypic series: the series carries no `omimps_mappings`, and "
    "no MONDO id naming it is exactMatch to an `OMIMPS:` id in "
    "`cache/omimps/series_members.tsv`."
)


def _unmatched_heading(ctx: SeriesContext) -> str:
    return (
        "dismech entries and subtype rows matching no OMIM member"
        if ctx.blocks
        else "dismech entries and subtype rows in the series"
    )


def _modelled_line(ctx: SeriesContext) -> str:
    models = "; ".join(ctx.modelled_by or []) or (
        "nothing yet (no entry or grouping carries this OMIMPS id in "
        "`omimps_mappings`, or its MONDO class)"
    )
    return (
        f"OMIM phenotypic series {ctx.path}. Modelled in dismech by: {models}. "
        f"Disorder entries at or below those: {ctx.entries}."
    )


def render_context(ctx: SeriesContext) -> str:
    """The full Markdown table ``just series-context`` prints."""
    lines = [f"# Series context: {ctx.name}", ""]
    if ctx.is_omimps:
        lines.append(_modelled_line(ctx))
    else:
        lines.append(
            f"dismech series: {ctx.kind} `{ctx.path}`; disorder entries: {ctx.entries}"
        )
        sk = ctx.classification
        lines.append(f"Classification: {sk.kind} ({sk.reason})")
    if ctx.blocks:
        lines.append(ctx.counts_line())
    else:
        lines += ["", NO_OMIMPS]
    for b in ctx.blocks:
        lines += [
            "",
            f"## {b.id} {b.label}",
            "",
            f"Found via {b.how}. {len(b.rows)} OMIM members.",
            "",
        ]
        if not b.rows:
            continue
        lines += [
            "| OMIM | Title | Gene(s) | MONDO | Status | dismech |",
            "|---|---|---|---|---|---|",
        ]
        for r in b.rows:
            m = r.member
            lines.append(
                f"| {m.omim_id} | {_cell(m.title)} | {', '.join(m.genes) or '-'} | "
                f"{', '.join(m.mondo_ids) or '-'} | {r.status} | "
                f"{_cell(r.where or 'no dismech entry yet')} |"
            )
    lines += ["", f"## {_unmatched_heading(ctx)}", ""]
    if not ctx.unmatched:
        lines.append("None.")
    for i in ctx.unmatched:
        mondo = ", ".join(sorted(i.mondo_ids)) or "no MONDO id"
        lines.append(f"- {i.label} (`{i.path}`; {mondo})")
    return "\n".join(lines) + "\n"


def render_compact(ctx: SeriesContext, limit: int | None = None) -> str:
    """A shorter table: OMIM id, title and dismech entry (or ``none``) per member.

    ``limit`` keeps only the first ``limit`` rows, OMIM members first and then
    the unmatched dismech items, and says how many were left out and which
    command prints them all.
    """
    budget = [limit]

    def take() -> bool:
        if budget[0] is None:
            return True
        if budget[0] <= 0:
            return False
        budget[0] -= 1
        return True

    lines = (
        [f"Series context for {ctx.name}.", _modelled_line(ctx)]
        if ctx.is_omimps
        else [
            (
                f"Series context for {ctx.name} ({ctx.kind} `{ctx.path}`, "
                f"{ctx.entries} disorder entries; {ctx.classification.kind})."
            )
        ]
    )
    if ctx.blocks:
        lines.append(ctx.counts_line())
    else:
        lines += ["", NO_OMIMPS]
    hidden = 0
    for b in ctx.blocks:
        lines += ["", f"{b.id} {b.label}: {len(b.rows)} OMIM members.", ""]
        if not b.rows:
            continue
        lines += ["| OMIM | Title | Status | dismech |", "|---|---|---|---|"]
        for r in b.rows:
            if not take():
                hidden += 1
                continue
            lines.append(
                f"| {r.member.omim_id} | {_cell(r.member.title)} | {r.status} | "
                f"{_cell(r.where or 'none')} |"
            )
    lines += ["", f"{_unmatched_heading(ctx)}:"]
    if not ctx.unmatched:
        lines.append("None.")
    for i in ctx.unmatched:
        if take():
            lines.append(f"- {i.label}")
        else:
            hidden += 1
    if hidden:
        lines += [
            "",
            (f"{hidden} more rows not shown: run `{ctx.command}` for the rest."),
        ]
    return "\n".join(lines) + "\n"


def series_context(
    name: str,
    kb: KB,
    index: OmimpsIndex,
    series_index: SeriesIndex | None = None,
    root: Path | None = None,
) -> str:
    """Markdown context for a dismech series or an OMIM phenotypic series (:func:`context_for`).

    Raises ``KeyError`` when ``name`` is neither.
    """
    return render_context(context_for(name, kb, index, series_index, root))


# --- Mendelian vs thematic series ----------------------------------------

#: Modes of inheritance that make an entry a single-gene (or few-gene) disorder.
#: Polygenic, sporadic, non-Mendelian and penetrance terms are deliberately
#: absent. Somatic mosaicism and "typically de novo" are present: both describe
#: disorders caused by a variant in one gene, which is what an OMIM-style
#: phenotypic series groups.
MENDELIAN_INHERITANCE = {
    "HP:0034345": "Mendelian inheritance",
    "HP:0000006": "Autosomal dominant inheritance",
    "HP:0000007": "Autosomal recessive inheritance",
    "HP:0001417": "X-linked inheritance",
    "HP:0001419": "X-linked recessive inheritance",
    "HP:0001423": "X-linked dominant inheritance",
    "HP:0001450": "Y-linked inheritance",
    "HP:0012274": "Autosomal dominant inheritance with paternal imprinting",
    "HP:0012275": "Autosomal dominant inheritance with maternal imprinting",
    "HP:0032113": "Semidominant inheritance",
    "HP:0001427": "Mitochondrial inheritance",
    "HP:0010984": "Digenic inheritance",
    "HP:0010983": "Oligogenic inheritance",
    "HP:0001442": "Typified by somatic mosaicism",
    "HP:0025352": "Typically de novo",
    "HP:0034338": "Imprinted",
}

#: Gene-disease validity tiers that count as an established single-gene cause.
#: Limited, disputed, refuted and no-known-relationship tiers do not.
SUPPORTED_VALIDITY = {"DEFINITIVE", "STRONG", "MODERATE", "SUPPORTIVE"}

#: ``Genetic.variant_origin`` values that make a causative gene a germline one.
GERMLINE_ORIGINS = {"GERMLINE", "DE_NOVO", "GERMLINE_AND_SOMATIC"}


#: Words that name a Mendelian mode in an ``inheritance`` block recorded by name only.
MENDELIAN_WORDS = re.compile(
    r"autosomal|x-linked|y-linked|mitochondrial|mendelian|digenic|oligogenic|"
    r"imprint|semidominant|somatic mosaic",
    re.IGNORECASE,
)


def _inheritance_blocks(obj) -> Iterable[dict]:
    """Every item of every ``inheritance`` list anywhere under ``obj``."""
    if isinstance(obj, dict):
        for key, value in obj.items():
            if key == "inheritance" and isinstance(value, list):
                yield from (v for v in value if isinstance(v, dict))
            else:
                yield from _inheritance_blocks(value)
    elif isinstance(obj, list):
        for item in obj:
            yield from _inheritance_blocks(item)


def _is_mendelian_mode(block: dict) -> bool:
    term = block.get("inheritance_term") or {}
    tid = (term.get("term") or {}).get("id")
    if tid:
        return tid in MENDELIAN_INHERITANCE
    text = " ".join(
        str(v) for v in (block.get("name"), term.get("preferred_term")) if v
    )
    return bool(MENDELIAN_WORDS.search(text))


def entry_is_mendelian(doc: dict) -> bool:
    """True when an entry records a single-gene cause.

    That is: a Mendelian mode of inheritance (bound to a term in
    :data:`MENDELIAN_INHERITANCE`, or, when unbound, named in words matching
    :data:`MENDELIAN_WORDS`); a causative gene of germline origin; or a
    gene-disease validity tier copied from ClinGen or another GenCC submitter,
    which only classify germline Mendelian pairs.

    >>> entry_is_mendelian({"inheritance": [{"inheritance_term": {"term": {"id": "HP:0000007"}}}]})
    True
    >>> entry_is_mendelian({"inheritance": [{"inheritance_term": {"term": {"id": "HP:0010982"}}}]})
    False
    >>> entry_is_mendelian({"genetic": [{"inheritance": [{"name": "X-linked inheritance"}]}]})
    True
    >>> entry_is_mendelian({"genetic": [{"relationship_type": "CAUSATIVE", "variant_origin": "GERMLINE"}]})
    True
    >>> entry_is_mendelian({"genetic": [{"relationship_type": "CAUSATIVE", "variant_origin": "SOMATIC"}]})
    False
    >>> entry_is_mendelian({"genetic": [{"gene_disease_validity": [
    ...     {"classified_by": "CLINGEN", "validity_classification": "MODERATE"}]}]})
    True
    >>> entry_is_mendelian({"genetic": [{"gene_disease_validity": [
    ...     {"classified_by": "CLINGEN", "validity_classification": "REFUTED"}]}]})
    False
    """
    if any(_is_mendelian_mode(b) for b in _inheritance_blocks(doc)):
        return True
    for g in doc.get("genetic") or []:
        if not isinstance(g, dict):
            continue
        if (
            g.get("relationship_type") == "CAUSATIVE"
            and g.get("variant_origin") in GERMLINE_ORIGINS
        ):
            return True
        if any(
            isinstance(a, dict)
            and a.get("validity_classification") in SUPPORTED_VALIDITY
            for a in g.get("gene_disease_validity") or []
        ):
            return True
    return False


@dataclass(frozen=True)
class SeriesKind:
    name: str
    kind: str  # "mendelian" or "thematic"
    reason: str
    entries: int


def classify_series(node: str, sx: SeriesIndex, index: OmimpsIndex) -> SeriesKind:
    """Call a dismech series Mendelian or thematic.

    Mendelian when it has an OMIM phenotypic series (:func:`series_omimps`),
    or when more than half of its disorder entries are Mendelian
    (:func:`entry_is_mendelian`). Otherwise thematic: a grouping of diseases by
    organ, mechanism or treatment response rather than by gene.
    """
    name = node.removeprefix("grouping:")
    entries = sx.entries_under(node)
    found = series_omimps(sx.document(node), index)
    if found:
        return SeriesKind(
            name, "mendelian", f"phenotypic series {found[0][0]}", len(entries)
        )
    n = sum(entry_is_mendelian(e.data) for e in entries)
    kind = "mendelian" if entries and 2 * n > len(entries) else "thematic"
    return SeriesKind(
        name, kind, f"{n} of {len(entries)} entries Mendelian", len(entries)
    )


# --- Session links carrying the context ---------------------------------

#: Longest session link written, in characters. Browsers and mail clients
#: handle far longer URLs, but some link shorteners, chat clients and proxies
#: cut off around 8,000; staying under it keeps a link usable when forwarded.
MAX_LINK_LENGTH = 8000


def context_prompt(series: str, context: str, key: str | None = None) -> str:
    """A session's first message with the series context embedded.

    ``key`` is the ``just series-context`` argument when it differs from
    ``series``; an ``OMIMPS:`` key names the series as an OMIM phenotypic series.

    >>> print(context_prompt("S", "TABLE"))
    Use the comprehensively-curate-phenotypic-series skill on the series: S. Its series context, the output of `just series-context "S"` when this link was made, is below; rerun that command if you need the current state.
    <BLANKLINE>
    TABLE
    >>> print(context_prompt("Bardet-Biedl syndrome (OMIMPS:209900)", "T", "OMIMPS:209900"))
    Use the comprehensively-curate-phenotypic-series skill on the OMIM phenotypic series: Bardet-Biedl syndrome (OMIMPS:209900). Its series context, the output of `just series-context "OMIMPS:209900"` when this link was made, is below; rerun that command if you need the current state.
    <BLANKLINE>
    T
    """
    key = key or series
    what = "OMIM phenotypic series" if OMIMPS_ID.fullmatch(key) else "series"
    return (
        f"Use the {SERIES_SKILL} skill on the {what}: {series}. "
        f'Its series context, the output of `just series-context "{key}"` '
        "when this link was made, is below; rerun that command if you need the "
        f"current state.\n\n{context}"
    )


@dataclass(frozen=True)
class FittedLink:
    """A session link, its prompt, and how much of the series context it carries.

    ``mode`` is ``full`` (the whole table), ``compact`` (OMIM id, title and
    dismech entry per member), ``truncated`` (compact, cut short with a
    pointer to ``just series-context``) or ``command`` (no table at all; only
    when even the header does not fit).
    """

    series: str
    url: str
    mode: str
    prompt: str = ""


def fit_link(ctx: SeriesContext, cap: int = MAX_LINK_LENGTH) -> FittedLink:
    """The most complete session link for ``ctx`` that stays within ``cap`` characters."""

    def fitted(context: str | None, mode: str) -> FittedLink:
        prompt = (
            session_prompt(ctx.name)
            if context is None
            else context_prompt(ctx.name, context, ctx.key)
        )
        return FittedLink(ctx.name, session_link(ctx.name, prompt), mode, prompt)

    link = fitted(render_context(ctx), "full")
    if len(link.url) <= cap:
        return link
    link = fitted(render_compact(ctx), "compact")
    if len(link.url) <= cap:
        return link
    lo, hi, best = 0, sum(len(b.rows) for b in ctx.blocks) + len(ctx.unmatched), None
    while lo <= hi:
        mid = (lo + hi) // 2
        candidate = fitted(render_compact(ctx, mid), "truncated")
        if len(candidate.url) <= cap:
            best, lo = candidate, mid + 1
        else:
            hi = mid - 1
    if best is not None:
        return best
    return fitted(None, "command")


SHEET_COLUMNS = [
    "name",
    "omimps",
    "series",
    "omim_members",
    "covered",
    "existing_elsewhere",
    "truly_missing",
    "prompt",
    "url",
]


def write_sheet(
    assignment: dict[str, list[Unit]],
    contexts: dict[str, SeriesContext],
    fitted: dict[str, FittedLink],
    stream: IO[str],
) -> int:
    """One TSV row per assigned OMIM phenotypic series; return the row count.

    ``contexts`` and ``fitted`` are keyed by the series display name. The
    multi-line prompt is quoted, so the file opens as one row per series in a
    spreadsheet.
    """
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow(SHEET_COLUMNS)
    rows = 0
    for person, units in assignment.items():
        for unit in sorted(units, key=lambda u: (-u.weight, u.id)):
            ctx = contexts[unit.label]
            c = ctx.counts()
            series = ctx.classification.name
            link = fitted[unit.label]
            writer.writerow(
                [
                    person,
                    ctx.key,
                    series,
                    sum(len(b.rows) for b in ctx.blocks),
                    c[IN_SERIES],
                    c[ELSEWHERE],
                    c[MISSING],
                    link.prompt,
                    link.url,
                ]
            )
            rows += 1
    return rows


def link_report(links: Sequence[FittedLink], cap: int) -> str:
    """How many links carry each amount of context, and their length spread.

    >>> print(link_report([FittedLink("A", "x" * 10, "full"),
    ...                    FittedLink("B", "x" * 30, "compact")], 8000))
    session links (cap 8000 chars): full 1, compact 1, truncated 0, command 0; length min 10, median 20, max 30
    """
    counts = {m: 0 for m in ("full", "compact", "truncated", "command")}
    for f in links:
        counts[f.mode] += 1
    lengths = sorted(len(f.url) for f in links)
    if lengths:
        n = len(lengths)
        median = (
            lengths[n // 2] if n % 2 else (lengths[n // 2 - 1] + lengths[n // 2]) // 2
        )
        spread = f"; length min {lengths[0]}, median {median}, max {lengths[-1]}"
    else:
        spread = ""
    modes = ", ".join(f"{m} {c}" for m, c in counts.items())
    return f"session links (cap {cap} chars): {modes}{spread}"
