"""Rebuild the two committed ontology tables the gold standard reads.

Both need a local OAK SQLite build (``just fetch-ontology-dbs mondo hp``) and are
run by hand after an ontology release; everything else reads the committed TSVs.
"""

from __future__ import annotations

import csv
import sqlite3
from collections import defaultdict
from pathlib import Path

IEM_ROOT = "MONDO:0019052"
INCREASED = {"PATO:0000470"}
DECREASED = {"PATO:0001997", "PATO:0000462"}
_FOLLOW = {"owl:equivalentClass", "owl:intersectionOf", "rdf:first", "rdf:rest",
           "owl:someValuesFrom"}  # fmt: skip


def _write(path: Path, header: list[str], rows: list[tuple]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(sorted(rows))
    return len(rows)


def write_iem_terms(db: Path, out: Path) -> int:
    """Every non-obsolete MONDO term under *inborn errors of metabolism*."""
    with sqlite3.connect(db) as con:
        rows = con.execute(
            "select distinct e.subject, l.value from entailed_edge e "
            "join rdfs_label_statement l on l.subject = e.subject "
            "where e.predicate = 'rdfs:subClassOf' and e.object = ? "
            "and e.subject like 'MONDO:%'",
            (IEM_ROOT,),
        ).fetchall()
    return _write(out, ["mondo_id", "label"], rows)


def write_hp_definitions(db: Path, out: Path) -> int:
    """HPO terms defined as an increased or decreased amount of one chemical."""
    with sqlite3.connect(db) as con:
        labels = dict(con.execute("select subject, value from rdfs_label_statement"))
        triples: dict[str, list[tuple[str, str]]] = defaultdict(list)
        for subject, predicate, obj in con.execute(
            "select subject, predicate, object from statements where object is not null"
        ):
            if predicate in _FOLLOW:
                triples[subject].append((predicate, obj))

    def fillers(node: str, seen: set[str]) -> set[str]:
        found: set[str] = set()
        for _, obj in triples[node]:
            if not obj.startswith("_:"):
                found.add(obj)
            elif obj not in seen:
                seen.add(obj)
                found |= fillers(obj, seen)
        return found

    rows = []
    for hp_id in [s for s in triples if s.startswith("HP:")]:
        found = {
            filler
            for predicate, node in triples[hp_id]
            if predicate == "owl:equivalentClass"
            for filler in fillers(node, {node})
        }
        chemicals = [f for f in found if f.startswith("CHEBI:")]
        up, down = bool(found & INCREASED), bool(found & DECREASED)
        if len(chemicals) == 1 and up != down:
            sites = sorted(labels.get(f, f) for f in found if f.startswith("UBERON:"))
            rows.append((hp_id, labels[hp_id], chemicals[0], labels.get(chemicals[0], ""),
                         "|".join(sites), "INCREASED" if up else "DECREASED"))  # fmt: skip
    return _write(
        out,
        ["hp_id", "hp_label", "chebi_id", "chebi_label", "specimen", "direction"],
        rows,
    )
