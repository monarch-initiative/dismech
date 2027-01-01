"""Build the pinned role table for causal genes that regulate transcription.

"Transcription factor" is not one class. This script gives every causal gene in
``kb/disorders`` the transcription-regulator roles that Gene Ontology
distinguishes, so ``audit.py`` can compare a gene's role with the molecular
function its disease entry states.

Roles (one gene may hold several):

* ``dbTF``       sequence-specific DNA-binding transcription factor (GO:0003700)
* ``coregulator`` coactivator or corepressor, acts through a dbTF (GO:0003712)
* ``chromatin``  histone-modifying enzyme, remodeler, reader, DNA
  methyltransferase or loop anchor
* ``basal``      general initiation or elongation factor
* ``tf_inhibitor`` holds a transcription regulator inactive (GO:0140416)

Sources, strongest first:

1. the ``core_functions`` of the gene's ai-gene-review review,
2. the GREEKC curated dbTF set (committed in ai-gene-review), added to 1,
3. only when the gene has no usable review: experimental GOA annotations.

GOA coregulator annotations are deliberately not trusted on a reviewed gene:
they include kinases, adhesion proteins and proteases seen to alter a reporter.

Network (QuickGO) plus a local ai-gene-review checkout and a go-basic.obo::

    curl -sLO https://current.geneontology.org/ontology/go-basic.obo
    uv run python projects/TRANSCRIPTIONAL_REGULATORS/build_roles.py \
        --aigr ../ai-gene-review --obo go-basic.obo
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import re
import subprocess
import urllib.request
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = HERE / "data"
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

CAUSAL = {"CAUSATIVE", "SOMATIC_DRIVER", None}
EXPERIMENTAL = {
    "EXP",
    "IDA",
    "IPI",
    "IMP",
    "IGI",
    "IEP",
    "HDA",
    "HMP",
    "HTP",
    "HGI",
    "HEP",
    "TAS",
    "IC",
}

# First match wins, so the specific roots precede the general ones.
FAMILIES = [
    ("dbTF", "GO:0003700"),
    ("coregulator", "GO:0003712"),
    ("basal", "GO:0140223"),
    ("basal", "GO:0003711"),
    ("tf_inhibitor", "GO:0140416"),
    ("chromatin", "GO:0140993"),
    ("chromatin", "GO:0140658"),
    ("chromatin", "GO:0140566"),
    ("chromatin", "GO:0009008"),
    ("chromatin", "GO:0140587"),
    ("dna_or_chromatin_binding", "GO:0003677"),
    ("dna_or_chromatin_binding", "GO:0003682"),
    ("tf_binding", "GO:0008134"),
    ("transcription_process", "GO:0006351"),
    ("transcription_process", "GO:0006355"),
    ("transcription_process", "GO:0010467"),
    ("transcription_process", "GO:0010468"),
]
ROLES = {"dbTF", "coregulator", "basal", "tf_inhibitor", "chromatin"}
QUICKGO = (
    "https://www.ebi.ac.uk/QuickGO/services/annotation/downloadSearch?goId={}"
    "&goUsage=descendants&goUsageRelationships=is_a&taxonId=9606&taxonUsage=exact"
    "&geneProductType=protein&geneProductSubset=Swiss-Prot&downloadLimit=50000"
    "&selectedFields=geneProductId&selectedFields=qualifier"
    "&selectedFields=goEvidence"
)


def read_obo(path: Path) -> tuple[dict, dict, str]:
    parents: dict[str, set[str]] = defaultdict(set)
    labels: dict[str, str] = {}
    version, current = "", None
    for line in path.open():
        line = line.rstrip("\n")
        if line.startswith("data-version: "):
            version = line.split("releases/")[-1]
        elif line == "[Typedef]":
            break
        elif line.startswith("id: "):
            current = line[4:]
        elif line.startswith("name: ") and current:
            labels[current] = line[6:]
        elif line.startswith("is_a: ") and current:
            parents[current].add(line[6:].split(" ")[0])
    return parents, labels, version


def ancestors(term: str, parents: dict, memo: dict) -> set[str]:
    if term not in memo:
        found = {term}
        for parent in parents.get(term, ()):
            found |= ancestors(parent, parents, memo)
        memo[term] = found
    return memo[term]


def family(up: set[str]) -> str:
    return next((name for name, root in FAMILIES if root in up), "other")


def fetch_goa(root: str) -> tuple[str, dict[str, set[str]]]:
    request = urllib.request.Request(
        QUICKGO.format(root), headers={"Accept": "text/tsv"}
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        text = response.read().decode()
    found: dict[str, set[str]] = defaultdict(set)
    for row in csv.DictReader(io.StringIO(text), delimiter="\t"):
        if not row["QUALIFIER"].startswith("NOT"):
            accession = re.split(r"[-:]", row["GENE PRODUCT ID"])[0]
            found[accession].add(row["GO EVIDENCE CODE"])
    return root, found


def kb_terms(path: str) -> tuple[set[str], set[str]]:
    """Causal HGNC ids and every GO id bound on a pathophysiology node."""
    data = yaml.load(Path(path).read_text(), LOADER) or {}
    genes, terms = set(), set()
    for item in data.get("genetic") or []:
        term = (item.get("gene_term") or {}).get("term") or {}
        if term.get("id") and item.get("relationship_type") in CAUSAL:
            genes.add(term["id"])
    for node in data.get("pathophysiology") or []:
        for slot in ("molecular_functions", "biological_processes"):
            for descriptor in node.get(slot) or []:
                if (descriptor.get("term") or {}).get("id"):
                    terms.add(descriptor["term"]["id"])
    return genes, terms


def aigr_core(path: str) -> tuple[str, str, list[str], list[str]]:
    data = yaml.load(Path(path).read_text(), LOADER) or {}
    own, shared = [], []
    for function in data.get("core_functions") or []:
        for slot, bucket in (
            ("molecular_function", own),
            ("contributes_to_molecular_function", shared),
        ):
            term = function.get(slot) or {}
            if term.get("id") and term["id"] not in bucket:
                bucket.append(term["id"])
    return data["id"], data.get("status") or "", own, shared


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--aigr", type=Path, required=True)
    parser.add_argument("--obo", type=Path, required=True)
    args = parser.parse_args()

    parents, labels, go_version = read_obo(args.obo)
    memo: dict[str, set[str]] = {}

    symbols, accession_of = {}, {}
    hgnc = ROOT / "kb/genes/ingest/hgnc.tsv"
    for row in csv.DictReader(hgnc.open(), delimiter="\t"):
        symbols[row["hgnc_id"]] = row["symbol"]
        accession_of[row["hgnc_id"]] = [
            a for a in re.split(r"[|, ]+", row["uniprot_ids"] or "") if a
        ]

    greekc_file = (
        args.aigr / "projects/TRANSCRIPTION_FACTORS/greekc-dbTF-list-final.txt"
    )
    greekc = {
        line.strip().split(":")[1].split("-")[0]
        for line in greekc_file.open()
        if line.strip()
    }
    reviews = sorted(args.aigr.glob("genes/human/*/*-ai-review.yaml"))
    entries = sorted((ROOT / "kb/disorders").glob("*.yaml"))
    role_roots = [(name, root) for name, root in FAMILIES if name in ROLES]
    with ProcessPoolExecutor() as pool, ThreadPoolExecutor(8) as web:
        goa_jobs = web.map(fetch_goa, [root for _, root in role_roots])
        core = {
            row[0]: row[1:]
            for row in pool.map(aigr_core, map(str, reviews), chunksize=50)
        }
        causal, used = set(), set()
        for genes, terms in pool.map(kb_terms, map(str, entries), chunksize=50):
            causal |= genes
            used |= terms
        goa = dict(goa_jobs)

    rows, wanted = [], set(used)
    for gene in sorted(causal, key=lambda g: symbols.get(g, g)):
        accessions = accession_of.get(gene, [])
        status, own, shared = next(
            (core[a] for a in accessions if a in core), ("", [], [])
        )
        core_terms = own + shared
        experimental, other = set(), set()
        for name, root in role_roots:
            for accession in accessions:
                codes = goa[root].get(accession)
                if codes:
                    (experimental if codes & EXPERIMENTAL else other).add(name)
        curated = any(a in greekc for a in accessions)
        reviewed = {family(ancestors(t, parents, memo)) for t in core_terms} & ROLES
        if core_terms:
            roles, basis = reviewed, "AIGR"
        elif curated:
            # GREEKC already settles a dbTF; GOA coregulator rows on one are
            # usually the dbTF's own activation or repression.
            roles, basis = experimental - {"coregulator"}, "GREEKC"
        else:
            roles, basis = experimental - {"dbTF"}, "GOA_EXPERIMENTAL"
        if curated:
            roles = roles | {"dbTF"}
        if not (roles or experimental or other):
            continue
        if not roles:
            basis = "AIGR_NOT_A_REGULATOR" if core_terms else "UNRESOLVED"
        wanted |= set(core_terms)
        rows.append(
            {
                "hgnc_id": gene,
                "symbol": symbols.get(gene, ""),
                "roles": "|".join(sorted(roles)),
                "basis": basis,
                "greekc_dbtf": "yes" if curated else "",
                "goa_experimental": "|".join(sorted(experimental)),
                "goa_other": "|".join(sorted(other - experimental)),
                "aigr_status": status,
                "aigr_core_mf": "|".join(own),
                "aigr_contributes_to_mf": "|".join(shared),
            }
        )

    DATA.mkdir(exist_ok=True)
    write(DATA / "regulator_roles.tsv", rows)
    roots = {root for _, root in FAMILIES}
    wanted |= {t for t in labels if ancestors(t, parents, memo) & roots}
    terms = [
        {
            "term_id": term,
            "label": labels[term],
            "family": family(ancestors(term, parents, memo)),
            "ancestors": "|".join(sorted(ancestors(term, parents, memo) - {term})),
        }
        for term in sorted(wanted)
        if term in labels
        and (
            term in used
            or family(ancestors(term, parents, memo)) != "other"
            or any(
                term in r["aigr_core_mf"] + r["aigr_contributes_to_mf"] for r in rows
            )
        )
    ]
    # Ancestors matter only for molecular functions; drop the rest.
    for row in terms:
        if "GO:0003674" not in row["ancestors"]:
            row["ancestors"] = ""
    terms = [r for r in terms if r["family"] != "other" or r["ancestors"]]
    write(DATA / "go_terms.tsv", terms)

    commit = subprocess.run(
        ["git", "-C", str(args.aigr), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    manifest = {
        "built": dt.datetime.now(dt.UTC).date().isoformat(),
        "go_basic_release": go_version,
        "goa_source": "QuickGO downloadSearch, human Swiss-Prot, queried on the built date",
        "ai_gene_review_commit": commit,
        "human_reviews_read": len(reviews),
        "greekc_dbtf_proteins": len(greekc),
        "causal_genes_scanned": len(causal),
        "regulator_rows": len(rows),
    }
    (DATA / "MANIFEST.yaml").write_text(
        "# Written by build_roles.py; do not edit.\n"
        + yaml.safe_dump(manifest, sort_keys=False)
    )
    print(yaml.safe_dump(manifest, sort_keys=False))


def write(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
