"""Extract the dismech inputs uploaded to OpenScientist for the coverage audit.

Writes two TSVs to inputs/:
  dismech_cell_types.tsv  CL term, label, number of disorder entries citing it
  dismech_diseases.tsv    entry file stem, MONDO disease_term id and label

    uv run python analyses/single_cell_openscientist/extract_dismech_inputs.py
"""

from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).parent / "inputs"


def walk_cell_types(node, found):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "cell_types" and isinstance(v, list):
                for ct in v:
                    term = (ct or {}).get("term") if isinstance(ct, dict) else None
                    if term and str(term.get("id", "")).startswith("CL:"):
                        found[term["id"]] = term.get("label", "")
            walk_cell_types(v, found)
    elif isinstance(node, list):
        for x in node:
            walk_cell_types(x, found)


def main():
    OUT.mkdir(exist_ok=True)
    labels, users = {}, defaultdict(set)
    diseases = []
    for f in sorted((ROOT / "kb/disorders").glob("*.yaml")):
        doc = yaml.safe_load(f.read_text())
        found = {}
        walk_cell_types(doc, found)
        for cid, lab in found.items():
            labels[cid] = lab
            users[cid].add(f.stem)
        dt = (doc.get("disease_term") or {}).get("term") or {}
        if str(dt.get("id", "")).startswith("MONDO:"):
            diseases.append((f.stem, dt["id"], dt.get("label", "")))
    with open(OUT / "dismech_cell_types.tsv", "w") as fh:
        fh.write("cl_id\tlabel\tn_entries\n")
        for cid in sorted(users, key=lambda c: -len(users[c])):
            fh.write(f"{cid}\t{labels[cid]}\t{len(users[cid])}\n")
    with open(OUT / "dismech_diseases.tsv", "w") as fh:
        fh.write("entry\tmondo_id\tmondo_label\n")
        fh.writelines("\t".join(row) + "\n" for row in diseases)
    print(len(users), "CL terms;", len(diseases), "MONDO-bound entries")


if __name__ == "__main__":
    main()
