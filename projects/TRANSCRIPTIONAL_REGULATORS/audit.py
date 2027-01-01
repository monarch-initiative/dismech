"""How do disease entries describe a lesion in a transcriptional regulator?

Reads ``kb/disorders`` and the role table written by ``build_roles.py`` and
writes, under ``results/``:

* ``pairs.tsv``           one row per (entry, causal regulator gene)
* ``cis_regulatory.tsv``  one row per (entry, regulator gene) whose lesion is in
  the gene's regulatory DNA
* ``aigr_leads.tsv``      regulator genes that cause a germline disease here but have
  no core function in ai-gene-review to compare with
* ``summary.yaml``        the counts quoted in ``projects/TRANSCRIPTIONAL_REGULATORS.md``

Every row is a lead for a curator, not a defect. Offline; takes seconds::

    uv run python projects/TRANSCRIPTIONAL_REGULATORS/audit.py
    uv run python projects/TRANSCRIPTIONAL_REGULATORS/audit.py kb/disorders/Aniridia.yaml

With file arguments it prints the rows for those entries and writes nothing.
"""

from __future__ import annotations

import csv
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
CAUSAL = {"CAUSATIVE", "SOMATIC_DRIVER", None}
HOPS = 3  # one step per claim: activity, partner or binding, target genes
REGULATOR_MF = {"dbTF", "coregulator", "basal", "tf_inhibitor", "chromatin"}
GENERIC_DBTF = "GO:0003700"
EXPRESSION_CHANGE = {"LOE", "mLOE", "GOE"}
LESION_CLASSES = {
    "DOSAGE",
    "PATHOGENIC_SEQUENCE_VARIANT",
    "STRUCTURAL_VARIANT",
    "CIS_REGULATORY_VARIANT",
    "GENETIC_PREDISPOSITION",
}


def read_tsv(name: str) -> list[dict]:
    with (HERE / "data" / name).open() as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


ROLES = {row["hgnc_id"]: row for row in read_tsv("regulator_roles.tsv")}
TERMS = {row["term_id"]: row for row in read_tsv("go_terms.tsv")}


def roles_of(gene: str) -> set[str]:
    return set(filter(None, ROLES.get(gene, {}).get("roles", "").split("|")))


def ancestors(term: str) -> set[str]:
    return set(filter(None, TERMS.get(term, {}).get("ancestors", "").split("|")))


def term_id(descriptor: object) -> str | None:
    if not isinstance(descriptor, dict):
        return None
    return (descriptor.get("term") or {}).get("id")


def node_genes(node: dict) -> set[str]:
    found = [node.get("gene"), *(node.get("genes") or [])]
    return {t for t in map(term_id, found) if t}


def families(node: dict, slot: str) -> set[str]:
    ids = (term_id(d) for d in node.get(slot) or [])
    return {TERMS[i]["family"] for i in ids if i in TERMS}


def targets(node: dict) -> list[str]:
    return [e["target"] for e in node.get("downstream") or [] if e.get("target")]


def within(nodes: dict[str, dict], start: list[str], hops: int) -> list[dict]:
    """Mechanism nodes reachable from ``start`` in at most ``hops`` edges."""
    seen, frontier = list(start), list(start)
    for _ in range(hops):
        frontier = [
            t
            for name in frontier
            for t in targets(nodes[name])
            if t in nodes and t not in seen
        ]
        seen += [t for t in dict.fromkeys(frontier)]
    return [nodes[name] for name in dict.fromkeys(seen)]


def bundled_claims(node: dict) -> set[str]:
    """Claims, besides the activity itself, that one activity node also makes.

    ``lesion``: the node is classed as the variant or the dose. ``process``: it
    also binds a biological process other than transcription, so it has already
    jumped to the cell or tissue.
    """
    found = {"lesion"} if node.get("node_class") in LESION_CLASSES else set()
    processes = {term_id(d) for d in node.get("biological_processes") or []} - {None}
    if any(
        TERMS.get(p, {}).get("family") != "transcription_process" for p in processes
    ):
        found.add("process")
    return found


def compare(stated: set[str], core: set[str]) -> str:
    """Relation of the entry's activity terms to ai-gene-review's core function."""
    if not core:
        return "NO_AIGR_CORE"
    if not stated:
        return "ENTRY_STATES_NONE"
    if stated & core:
        return "SAME_TERM"
    if any(s in ancestors(c) for s in stated for c in core):
        return "ENTRY_BROADER"
    if any(c in ancestors(s) for s in stated for c in core):
        return "ENTRY_NARROWER"
    return "DIFFERENT_TERMS"


def activity_node_classes(nodes: dict[str, dict]) -> Counter:
    """(role stated, node_class) for every node that binds a regulator activity."""
    return Counter(
        (role, node.get("node_class") or "not_classed")
        for node in nodes.values()
        for role in families(node, "molecular_functions") & REGULATOR_MF
    )


def audit(path: str) -> tuple[list[dict], list[dict], Counter]:
    data = yaml.load(Path(path).read_text(), LOADER) or {}
    entry = Path(path).stem
    nodes = {
        n["name"]: n
        for n in data.get("pathophysiology") or []
        if isinstance(n, dict) and n.get("name")
    }
    genetic = [g for g in data.get("genetic") or [] if isinstance(g, dict)]
    causal: dict[str, list[dict]] = defaultdict(list)
    for item in genetic:
        gene = term_id(item.get("gene_term"))
        if gene and item.get("relationship_type") in CAUSAL and roles_of(gene):
            causal[gene].append(item)

    pairs = []
    for gene, items in causal.items():
        row = ROLES[gene]
        roles = roles_of(gene)
        landing = [name for name, n in nodes.items() if gene in node_genes(n)]
        alone = [n for n in landing if node_genes(nodes[n]) == {gene}]
        mfs = [
            (name, term_id(d), d.get("modifier"))
            for name in landing
            for d in nodes[name].get("molecular_functions") or []
            if term_id(d)
        ]
        role_mfs = [m for m in mfs if TERMS.get(m[1], {}).get("family") in roles]
        solo_families = set().union(
            *(families(nodes[n], "molecular_functions") for n in alone), set()
        )
        # A chromatin enzyme may also be stated as a coregulator, so only the
        # two directions that contradict the gene's role are called conflicts.
        conflict = ("dbTF" in solo_families and "dbTF" not in roles) or (
            "coregulator" in solo_families and roles == {"dbTF"}
        )
        bundled = any(
            len({frozenset(roles_of(g)) for g in node_genes(nodes[n])}) > 1
            and families(nodes[n], "molecular_functions") & REGULATOR_MF
            for n in landing
        )
        if not landing:
            state = "UNWIRED"
        elif role_mfs:
            state = "ROLE_ACTIVITY_STATED"
        elif mfs:
            state = "OTHER_ACTIVITY_ONLY"
        else:
            state = "NO_ACTIVITY"
        near = within(nodes, landing, HOPS)
        programme = any(
            n.get("node_class") == "TRANSCRIPT_LEVEL"
            or "transcription_process" in families(n, "biological_processes")
            for n in near
        )
        named_targets = any(node_genes(n) - set(causal) for n in near)
        activity_nodes = [
            nodes[n]
            for n in landing
            if families(nodes[n], "molecular_functions") & REGULATOR_MF
        ]
        bundles = set().union(*map(bundled_claims, activity_nodes), set())
        # A partner is captured when a nearby node states a regulator activity, or
        # the lost contact, for a gene that is not itself a cause of the disease
        # on that node. Causal genes lumped together do not count as partners.
        partner = any(
            (node_genes(n) - set(causal) if gene in node_genes(n) else node_genes(n))
            and families(n, "molecular_functions") & (REGULATOR_MF | {"tf_binding"})
            for n in near
        )
        core = set(
            filter(
                None,
                (row["aigr_core_mf"] + "|" + row["aigr_contributes_to_mf"]).split("|"),
            )
        )
        somatic = all(
            i.get("relationship_type") == "SOMATIC_DRIVER"
            or i.get("variant_origin") == "SOMATIC"
            for i in items
        )
        role_terms = {m[1] for m in role_mfs}
        pairs.append(
            {
                "entry": entry,
                "symbol": row["symbol"],
                "hgnc_id": gene,
                "relationship": (
                    "SOMATIC"
                    if somatic
                    else "CAUSATIVE"
                    if any(i.get("relationship_type") for i in items)
                    else "UNTYPED"
                ),
                "roles": row["roles"],
                "role_basis": row["basis"],
                "activity_state": state,
                "stated_mf": "|".join(sorted({m[1] for m in mfs})),
                "role_conflict": "yes" if conflict else "",
                "mixed_role_node": "yes" if bundled else "",
                "generic_dbtf_term": "yes"
                if GENERIC_DBTF in role_terms
                and not any(GENERIC_DBTF in ancestors(t) for t in role_terms)
                else "",
                "no_direction": "yes"
                if role_mfs and not any(m[2] for m in role_mfs)
                else "",
                "transcription_step": "yes" if programme else "",
                "names_target_gene": "yes" if named_targets else "",
                "activity_node_also_states": "|".join(sorted(bundles)),
                "partner_function_node": "yes" if partner else "",
                "vs_aigr": compare({m[1] for m in mfs}, core)
                if landing
                else "ENTRY_UNWIRED",
                "aigr_core_mf": "|".join(sorted(core)),
            }
        )
    return pairs, cis_rows(entry, nodes, genetic), activity_node_classes(nodes)


def cis_rows(entry: str, nodes: dict[str, dict], genetic: list[dict]) -> list[dict]:
    """Regulator genes whose expression a noncoding lesion is said to change."""
    sources: dict[str, set[str]] = defaultdict(set)
    for item in genetic:
        for variant in item.get("variants") or []:
            gene = term_id(variant.get("regulatory_target_gene"))
            if gene:
                sources[gene].add("variant")
    for node in nodes.values():
        lesion = node.get("node_class") == "CIS_REGULATORY_VARIANT"
        if not lesion and node.get("regulatory_category") not in EXPRESSION_CHANGE:
            continue
        found = node_genes(node)
        if lesion and not found:
            for name in targets(node):
                found |= node_genes(nodes.get(name, {}))
        for gene in found:
            sources[gene].add("mechanism_node")
    rows = []
    for gene, where in sources.items():
        if not roles_of(gene):
            continue
        carrying = [n for n in nodes.values() if gene in node_genes(n)]
        activity = any(
            families(n, "molecular_functions") & roles_of(gene) for n in carrying
        )
        expression = any(
            n.get("regulatory_category") in EXPRESSION_CHANGE
            or n.get("node_class")
            in {
                "TRANSCRIPT_LEVEL",
                "PROTEIN_ABUNDANCE_EXCESS",
                "PROTEIN_ABUNDANCE_LOSS",
            }
            or "transcription_process" in families(n, "biological_processes")
            for n in carrying
        )
        rows.append(
            {
                "entry": entry,
                "symbol": ROLES[gene]["symbol"],
                "roles": ROLES[gene]["roles"],
                "recorded_on": "|".join(sorted(where)),
                "expression_change_node": "yes" if expression else "",
                "regulator_activity_stated": "yes" if activity else "",
            }
        )
    return rows


def partition(row: dict) -> str:
    """One bucket per pair, so the role table adds up; roles themselves overlap."""
    roles = set(row["roles"].split("|"))
    return next(
        (r for r in ("dbTF", "coregulator", "chromatin") if r in roles),
        "basal_or_tf_inhibitor",
    )


def summarise(pairs: list[dict], cis: list[dict], classes: Counter) -> dict:
    def count(rows: list[dict], key: str) -> dict:
        return dict(Counter(r[key] for r in rows).most_common())

    def flags(rows: list[dict]) -> dict:
        wired = [r for r in rows if r["activity_state"] != "UNWIRED"]
        stated = [r for r in rows if r["activity_state"] == "ROLE_ACTIVITY_STATED"]
        return {
            "pairs": len(rows),
            "genes": len({r["hgnc_id"] for r in rows}),
            "entries": len({r["entry"] for r in rows}),
            "activity_state": count(rows, "activity_state"),
            "wired": len(wired),
            **{
                key: sum(r[key] == "yes" for r in wired)
                for key in (
                    "transcription_step",
                    "names_target_gene",
                    "role_conflict",
                    "mixed_role_node",
                    "generic_dbtf_term",
                    "no_direction",
                )
            },
            "states_activity": len(stated),
            "activity_node_bundled": sum(
                bool(r["activity_node_also_states"]) for r in stated
            ),
            "activity_node_bundles_lesion": sum(
                "lesion" in r["activity_node_also_states"] for r in stated
            ),
            "activity_node_bundles_process": sum(
                "process" in r["activity_node_also_states"] for r in stated
            ),
            "partner_function_node": sum(
                r["partner_function_node"] == "yes" for r in wired
            ),
            "vs_aigr": count(rows, "vs_aigr"),
        }

    # Headline counts use typed, germline, causative claims. Untyped rows mix
    # old Mendelian records with association signals, and somatic drivers ask a
    # different question, so both are totalled but not broken down by role.
    core = [r for r in pairs if r["relationship"] == "CAUSATIVE"]
    groups: dict[str, list[dict]] = {"all_roles": core}
    for row in core:
        groups.setdefault(partition(row), []).append(row)
    return {
        "pairs_by_relationship": count(pairs, "relationship"),
        "germline_causative": {name: flags(rows) for name, rows in groups.items()},
        "somatic": flags([r for r in pairs if r["relationship"] == "SOMATIC"]),
        "untyped": flags([r for r in pairs if r["relationship"] == "UNTYPED"]),
        "genes_by_role_basis": dict(
            Counter(
                basis for _, basis in {(r["hgnc_id"], r["role_basis"]) for r in pairs}
            ).most_common()
        ),
        "node_class_of_activity_nodes": {
            role: {c: n for (r, c), n in classes.most_common() if r == role}
            for role in ("dbTF", "coregulator")
        },
        "cis_regulatory": {
            "pairs": len(cis),
            "entries": len({r["entry"] for r in cis}),
            "expression_change_node": sum(
                r["expression_change_node"] == "yes" for r in cis
            ),
            "regulator_activity_stated": sum(
                r["regulator_activity_stated"] == "yes" for r in cis
            ),
        },
    }


def aigr_leads(pairs: list[dict]) -> list[dict]:
    """Genes ai-gene-review would have to review before the two can be compared."""
    entries: dict[str, set[str]] = defaultdict(set)
    for row in pairs:
        if row["relationship"] == "CAUSATIVE" and not row["aigr_core_mf"]:
            entries[row["hgnc_id"]].add(row["entry"])
    rows = [
        {
            "symbol": ROLES[gene]["symbol"],
            "hgnc_id": gene,
            "roles": ROLES[gene]["roles"],
            "role_basis": ROLES[gene]["basis"],
            "aigr_review": ROLES[gene]["aigr_status"] or "none",
            "entry_count": len(found),
            "entries": "|".join(sorted(found)),
        }
        for gene, found in entries.items()
    ]
    return sorted(rows, key=lambda r: (-r["entry_count"], r["symbol"]))


def write(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, list(rows[0]), delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    chosen = sys.argv[1:]
    paths = chosen or sorted(map(str, (ROOT / "kb/disorders").glob("*.yaml")))
    if chosen:
        for path in chosen:
            pairs, cis, _ = audit(path)
            print(
                yaml.safe_dump({"pairs": pairs, "cis_regulatory": cis}, sort_keys=False)
            )
        return
    with ProcessPoolExecutor() as pool:
        results = list(pool.map(audit, paths, chunksize=50))
    pairs = [row for found, _, _ in results for row in found]
    cis = [row for _, found, _ in results for row in found]
    classes = sum((found for _, _, found in results), Counter())
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    write(out / "pairs.tsv", pairs)
    write(out / "cis_regulatory.tsv", cis)
    write(out / "aigr_leads.tsv", aigr_leads(pairs))
    summary = {"entries_scanned": len(paths), **summarise(pairs, cis, classes)}
    text = yaml.safe_dump(summary, sort_keys=False)
    (out / "summary.yaml").write_text("# Written by audit.py; do not edit.\n" + text)
    print(text)


if __name__ == "__main__":
    main()
