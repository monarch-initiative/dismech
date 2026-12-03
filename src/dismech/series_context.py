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
``skos:exactMatch`` MONDO mappings.
"""

from __future__ import annotations

import csv
import re
import sqlite3
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import IO

from dismech.partition import KB, Entry, SeriesIndex, build_series_index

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


def series_context(
    name: str,
    kb: KB,
    index: OmimpsIndex,
    series_index: SeriesIndex | None = None,
    root: Path | None = None,
) -> str:
    """Markdown context for one dismech series: OMIM members and their dismech match.

    Raises ``KeyError`` when ``name`` is not a dismech series.
    """
    sx = series_index or build_series_index(kb)
    node = sx.resolve(name)
    entries = sx.entries_under(node)
    root_doc = sx.document(node)
    kind = "grouping" if node.startswith("grouping:") else "disorder entry"
    lines = [f"# Series context: {name}", ""]
    lines.append(
        f"dismech series: {kind} `{sx.path(node, root)}`; disorder entries: {len(entries)}"
    )
    sk = classify_series(node, sx, index)
    lines.append(f"Classification: {sk.kind} ({sk.reason})")
    items = dismech_items(entries, root)
    by_mondo: dict[str, list[DismechItem]] = {}
    for item in items:
        for mid in item.mondo_ids:
            by_mondo.setdefault(mid, []).append(item)

    found = series_omimps(root_doc, index)
    matched: set[DismechItem] = set()
    kb_index = kb_mondo_index(kb.entries, root)
    series_paths = {i.path for i in items}
    counts = {IN_SERIES: 0, ELSEWHERE: 0, MISSING: 0}
    counts_at = len(lines)
    if not found:
        lines += [
            "",
            (
                "No OMIM phenotypic series: the series carries no `omimps_mappings`, and "
                "no MONDO id naming it is exactMatch to an `OMIMPS:` id in "
                "`cache/omimps/series_members.tsv`."
            ),
        ]
    for sid, how in found:
        series = index.series.get(sid)
        label = series.label if series else "(not in cache/omimps/series_members.tsv)"
        members = series.members if series else []
        lines += [
            "",
            f"## {sid} {label}",
            "",
            f"Found via {how}. {len(members)} OMIM members.",
            "",
        ]
        if not members:
            continue
        lines += [
            "| OMIM | Title | Gene(s) | MONDO | Status | dismech |",
            "|---|---|---|---|---|---|",
        ]
        rows = []
        for m in members:
            hits = sorted(
                {i for mid in m.mondo_ids for i in by_mondo.get(mid, [])},
                key=lambda i: i.label,
            )
            where = "; ".join(i.label for i in hits)
            status = IN_SERIES if hits else ""
            if not hits:
                outside = sorted(
                    {
                        k
                        for mid in m.mondo_ids
                        for k in kb_index.get(mid, [])
                        if k.path not in series_paths
                    },
                    key=lambda k: k.label,
                )
                if outside:
                    status = ELSEWHERE
                    where = "; ".join(k.describe() for k in outside)
            if not status and m.genes:
                hits = sorted(
                    {i for i in items if i.genes & set(m.genes)}, key=lambda i: i.label
                )
                if hits:
                    status = IN_SERIES
                    where = "; ".join(f"{i.label} (gene match)" for i in hits)
            matched.update(hits)
            status = status or MISSING
            counts[status] += 1
            rows.append(
                f"| {m.omim_id} | {_cell(m.title)} | {', '.join(m.genes) or '-'} | "
                f"{', '.join(m.mondo_ids) or '-'} | {status} | "
                f"{_cell(where or 'no dismech entry yet')} |"
            )
        lines += rows

    if found:
        lines.insert(
            counts_at,
            (
                f"OMIM members: {counts[IN_SERIES]} covered in the series, "
                f"{counts[ELSEWHERE]} with an entry elsewhere in kb/disorders "
                f"(not in the series), {counts[MISSING]} with no entry anywhere."
            ),
        )
    series_mondo = {
        m
        for sid, _ in found
        if sid in index.series
        for m in index.series[sid].mondo_ids
    }
    unmatched = [
        i for i in items if i not in matched and not (i.mondo_ids & series_mondo)
    ]
    heading = (
        "dismech entries and subtype rows matching no OMIM member"
        if found
        else "dismech entries and subtype rows in the series"
    )
    lines += ["", f"## {heading}", ""]
    if not unmatched:
        lines.append("None.")
    for i in unmatched:
        mondo = ", ".join(sorted(i.mondo_ids)) or "no MONDO id"
        lines.append(f"- {i.label} (`{i.path}`; {mondo})")
    return "\n".join(lines) + "\n"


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
    >>> entry_is_mendelian({"genetic": [{"gene_disease_validity": [{"classified_by": "CLINGEN"}]}]})
    True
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
        if g.get("gene_disease_validity"):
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
