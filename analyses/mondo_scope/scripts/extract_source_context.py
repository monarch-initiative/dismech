"""Save the source records behind a MONDO class-scope question.

Writes, for one dismech entry, the verbatim MONDO stanzas at a pinned
mondo-edit.obo commit, the OMIM statements for the named OMIM records from the
local semantic-sql build, and the NCBI MedGen summaries for the named concepts.
Outputs are deterministic for fixed inputs: no retrieval timestamps are
written, and the pinned commit plus the full-file sha256 go in manifest.json.

Usage:
    uv run python analyses/mondo_scope/scripts/extract_source_context.py \
        --out analyses/mondo_scope/disorders/Stargardt_Disease \
        --mondo-commit 47e9d7c8a297b9752a28022f7e8e6d99f9fa8905 \
        --mondo-term MONDO:0009549 --mondo-term MONDO:0019353 \
        --omim OMIM:248200 --medgen 383691
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sqlite3
import urllib.request
from pathlib import Path

MONDO_URL = "https://raw.githubusercontent.com/monarch-initiative/mondo/{commit}/src/ontology/mondo-edit.obo"
MEDGEN_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&id={uid}&retmode=json"


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=300) as resp:
        return resp.read()


def stanzas(obo_text: str, ids: list[str]) -> str:
    wanted = set(ids)
    blocks: dict[str, str] = {}
    for block in obo_text.split("\n\n"):
        lines = block.strip("\n").splitlines()
        if len(lines) >= 2 and lines[0] == "[Term]" and lines[1].startswith("id: "):
            term = lines[1][4:].strip()
            if term in wanted:
                blocks[term] = "\n".join(lines)
    missing = wanted - blocks.keys()
    if missing:
        raise SystemExit(f"terms not found in mondo-edit.obo: {sorted(missing)}")
    return "\n\n".join(blocks[t] for t in ids) + "\n"


def omim_rows(db: Path, ids: list[str]) -> str:
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    out = ["subject\tpredicate\tobject"]
    for omim_id in ids:
        rows = con.execute(
            "SELECT subject, predicate, COALESCE(object, value) FROM statements "
            "WHERE subject = ? AND predicate NOT IN ('IAO:0000142', 'rdf:type') "
            "ORDER BY predicate, 3",
            (omim_id,),
        ).fetchall()
        out += ["\t".join(str(c) for c in r) for r in rows]
    return "\n".join(out) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--mondo-commit", required=True)
    ap.add_argument("--mondo-term", action="append", default=[])
    ap.add_argument("--omim", action="append", default=[])
    ap.add_argument("--medgen", action="append", default=[])
    ap.add_argument(
        "--omim-db",
        type=Path,
        default=Path(os.environ.get("OAK_DIR", Path.home() / ".data/oaklib"))
        / "omim.db",
    )
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    obo = fetch(MONDO_URL.format(commit=args.mondo_commit))
    (args.out / "mondo-stanzas.obo").write_text(
        stanzas(obo.decode("utf-8"), args.mondo_term)
    )
    manifest = {
        "mondo_edit_obo": {
            "commit": args.mondo_commit,
            "url": MONDO_URL.format(commit=args.mondo_commit),
            "sha256": hashlib.sha256(obo).hexdigest(),
            "terms": args.mondo_term,
        }
    }
    if args.omim:
        if not args.omim_db.exists():
            raise SystemExit(
                f"OMIM build not found at {args.omim_db}; run `just fetch-ontology-dbs omim`"
            )
        (args.out / "omim-records.tsv").write_text(omim_rows(args.omim_db, args.omim))
        manifest["omim"] = {"build": str(args.omim_db.name), "ids": args.omim}
    if args.medgen:
        summaries = {}
        for uid in args.medgen:
            result = json.loads(fetch(MEDGEN_URL.format(uid=uid)))["result"][uid]
            summaries[uid] = {
                k: result[k] for k in ("uid", "conceptid", "title", "definition")
            }
        (args.out / "medgen-summaries.json").write_text(
            json.dumps(summaries, indent=2, sort_keys=True) + "\n"
        )
        manifest["medgen"] = {"uids": args.medgen}
    (args.out / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n"
    )


if __name__ == "__main__":
    main()
