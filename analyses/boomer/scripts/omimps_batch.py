"""Capture three PS boundary cases and compare six-resource mapping inputs.

The source projection is immutable evidence. Build/solve need only its JSON;
capture requires the pinned MONDO OBO, local SQL builds and KB git revisions.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import omimps_pilots as pilot
import proxy_merges
import yaml
from omimps_followup import source_records

OUT = pilot.REPO / "analyses/boomer/omimps-boundaries"
BASE = "fdca25af09e81f47850fef8499ca5ad0394e19d2"
MONDO_REV = "9edf2d6938ebd35bf3c1d416ea597ba6ce1a956a"
MONDO_URL = f"https://raw.githubusercontent.com/monarch-initiative/mondo/{MONDO_REV}/src/ontology/mondo-edit.obo"
MONDO_SHA = "3c53f906bf84425de92359a7033292c709a8834af94ff705efb50dbfb06ab05e"
DBS = {
    "MONDO": "mondo",
    "OMIM": "omim",
    "DOID": "doid",
    "ORDO": "ordo",
    "ICD10CM": "icd10cm",
    "icd11f": "icd11f",
}
VARIANTS = {
    "baseline": [],
    "ordo": ["ORDO"],
    "icd10cm": ["ICD10CM"],
    "icd11f": ["icd11f"],
    "all": ["ORDO", "ICD10CM", "icd11f"],
}
PRECISION = {
    "MONDO:equivalentTo": "skos:exactMatch",
    "MONDO:mondoIsNarrowerThanSource": "skos:broadMatch",
    "MONDO:mondoIsBroaderThanSource": "skos:narrowMatch",
}
CASES = {
    "lfs": {
        "series": "OMIMPS:151623",
        "subjects": ["MONDO:0018875", "MONDO:0700271"],
        "context": ["MONDO:0012233"],
        "paths": [
            "kb/disorders/Li-Fraumeni_Syndrome.yaml",
            "kb/disorders/CHEK2-related_Cancer_Predisposition.yaml",
        ],
    },
    "hypercalcemia": {
        "series": "OMIMPS:143880",
        "subjects": ["MONDO:0000212", "MONDO:0020739", "MONDO:0014851"],
        "context": [],
        "paths": ["kb/disorders/Infantile_Hypercalcemia.yaml"],
    },
    "fnait": {
        "series": "OMIMPS:621264",
        "subjects": [
            "MONDO:0019415",
            "MONDO:0980723",
            "MONDO:0980724",
            "MONDO:0980725",
        ],
        "context": [],
        "paths": [
            "kb/disorders/Fetomaternal_Alloimmune_Thrombocytopenia_1.yaml",
            "kb/disorders/Fetomaternal_Alloimmune_Thrombocytopenia_2.yaml",
        ],
    },
}


def capture(out, oak, obo, commit, member_commit=None, cases=CASES):
    if pilot.sha(obo.read_bytes()) != MONDO_SHA:
        raise ValueError("MONDO input differs from pinned source")
    sources = {ns: pilot.Source(oak / f"{name}.db") for ns, name in DBS.items()}
    if (out / "sources.json").exists():
        expected = json.loads((out / "sources.json").read_text())["sql"]
        for ns, source in sources.items():
            if source.provenance != expected[ns]:
                raise ValueError(f"{ns} SQL source differs from the pinned snapshot")
    commit = pilot.git("rev-parse", commit).decode().strip()
    catalogs = {"before": pilot.catalog(BASE), "after": pilot.catalog(commit)}
    supplemental = {}
    if member_commit:
        member_commit = pilot.git("rev-parse", member_commit).decode().strip()
        path = "kb/disorders/Fetomaternal_Alloimmune_Thrombocytopenia_2.yaml"
        content = pilot.git("show", member_commit + ":" + path)
        data = yaml.safe_load(content)
        catalogs["after"][path] = {
            "path": path,
            "blob_sha256": pilot.sha(content),
            "data": {k: data[k] for k in pilot.FIELDS if k in data},
        }
        supplemental[path] = member_commit
    selected = {t for c in CASES.values() for t in c["subjects"] + c["context"]}
    original = proxy_merges.EXTERNAL.copy()
    try:
        proxy_merges.EXTERNAL.add("OMIMPS")
        annotations = proxy_merges.extract(obo, selected, MONDO_URL)
    finally:
        proxy_merges.EXTERNAL.clear()
        proxy_merges.EXTERNAL.update(original)
    current = source_records(obo, selected)
    pilot.write_json(out / "current-mondo.json", current)
    pilot.write_json(
        out / "sources.json",
        {
            "checked_at": "2026-12-05",
            "sql": {ns: s.provenance for ns, s in sources.items()},
            "mondo_editorial": {
                "url": MONDO_URL,
                "revision": MONDO_REV,
                "sha256": MONDO_SHA,
            },
        },
    )
    for slug, case in cases.items():
        terms = set(case["subjects"] + case["context"])
        series = case["series"]
        members = (
            sources["OMIM"]
            .con.execute(
                "select distinct subject from statements where predicate='rdfs:subClassOf' and object=?",
                (series,),
            )
            .fetchall()
        )
        members = sorted(s for (s,) in members if s.startswith("OMIM:"))
        targets = {series, *members, *terms}
        for term in terms:
            targets.update(annotations["terms"][term]["mappings"])
        context = {}
        for term in sorted(targets):
            ns = term.split(":")[0]
            source = sources.get("OMIM" if ns == "OMIMPS" else ns)
            if source is None:
                continue
            record = source.record(term)
            record["definitions"] = [
                v
                for (v,) in source.con.execute(
                    "select value from statements where subject=? and predicate in ('IAO:0000115','skos:definition')",
                    (term,),
                )
                if v
            ]
            record["ancestors"] = sorted(
                {
                    v
                    for (v,) in source.con.execute(
                        "select object from entailed_edge where subject=? and predicate='rdfs:subClassOf'",
                        (term,),
                    )
                    if v.startswith(ns + ":")
                }
            )
            record["deprecated"] = any(
                str(o or v).lower() == "true"
                for o, v in source.con.execute(
                    "select object,value from statements where subject=? and predicate='owl:deprecated'",
                    (term,),
                )
            )
            record["disjoint_with"] = source.objects(term, "owl:disjointWith")
            if ns == "MONDO":
                # Source qualifiers govern precision; obsolete equivalents never enter.
                record["exact_matches"] = (
                    []
                    if annotations["terms"][term]["obsolete"]
                    else [
                        k
                        for k, v in annotations["terms"][term]["mappings"].items()
                        if k.startswith(("OMIM:", "OMIMPS:"))
                        and "MONDO:equivalentTo" in v["qualifiers"].get("source", [])
                    ]
                )
            context[term] = record
        snapshots = {}
        for phase, catalog in catalogs.items():
            grounded = list(pilot.grounded(catalog))
            coverage = {}
            for member in members:
                matches = sorted(
                    t for t in case["subjects"] if member in context[t]["exact_matches"]
                )
                coverage[member] = {
                    "active_mondo_exact_matches": matches,
                    "curated_candidates": [g for g in grounded if g["term"] in matches],
                }
            snapshots[phase] = {
                "commit": BASE if phase == "before" else commit,
                "records": {p: catalog[p] for p in case["paths"] if p in catalog},
                "coverage": coverage,
                "missing_paths": [p for p in case["paths"] if p not in catalog],
            }
            snapshots[phase]["supplemental_record_commits"] = {
                p: rev
                for p, rev in supplemental.items()
                if phase == "after" and p in case["paths"]
            }
        projection = {
            **case,
            "root": case["paths"][0],
            "series_members": members,
            "series_mondo_exact_matches": [
                t for t in case["subjects"] if series in context[t]["exact_matches"]
            ],
            "context_terms": case["subjects"],
            "ontology": context,
            "annotations": {
                **annotations,
                "terms": {t: annotations["terms"][t] for t in terms},
            },
            "snapshots": snapshots,
        }
        pilot.write_json(out / slug / "projection.json", projection)


def build_variant(projection, variant):
    kb, audit = pilot.compile_snapshot(projection, "after")
    selected, decisions = set(), []
    for subject in projection["subjects"]:
        record = projection["annotations"]["terms"][subject]
        for target, annotation in sorted(record["mappings"].items()):
            if target.split(":")[0] not in {"DOID", *VARIANTS[variant]}:
                continue
            external = projection["ontology"][target]
            qualifiers = set(annotation["qualifiers"].get("source", []))
            precision = qualifiers & PRECISION.keys()
            decision = {"subject": subject, "target": target, "annotation": annotation}
            if (
                record["obsolete"]
                or external["deprecated"]
                or "MONDO:equivalentObsolete" in qualifiers
            ):
                decision["decision"] = "EXCLUDE_OBSOLETE"
            elif not external["label"]:
                decision["decision"] = "EXCLUDE_TARGET_NOT_RETRIEVED"
            elif len(precision) != 1:
                decision["decision"] = (
                    "EXCLUDE_NON_ENTAILING_OR_UNQUALIFIED"
                    if not precision
                    else "REVIEW_CONFLICTING_PRECISION"
                )
            else:
                predicate = PRECISION[next(iter(precision))]
                if predicate == "skos:exactMatch":
                    fact = {
                        "fact_type": "EquivalentTo",
                        "sub": subject,
                        "equivalent": target,
                    }
                elif predicate == "skos:broadMatch":
                    fact = {"fact_type": "SubClassOf", "sub": subject, "sup": target}
                else:
                    fact = {"fact_type": "SubClassOf", "sub": target, "sup": subject}
                if not any(p["fact"] == fact for p in kb["pfacts"]):
                    kb["pfacts"].append({"fact": fact, "prob": 0.95})
                decision.update(decision="INCLUDE_QUALIFIED", predicate=predicate)
                selected.add(target)
            decisions.append(decision)
    for target in sorted(selected):
        record = projection["ontology"][target]
        kb["labels"][target] = record["label"]
        kb["facts"].append(
            {
                "fact_type": "MemberOfDisjointGroup",
                "sub": target,
                "group": target.split(":")[0],
            }
        )
        for parent in sorted(selected & set(record["ancestors"])):
            if parent != target:
                kb["facts"].append(
                    {"fact_type": "SubClassOf", "sub": target, "sup": parent}
                )
        for other in sorted(selected & set(record["disjoint_with"])):
            kb["facts"].append(
                {"fact_type": "DisjointWith", "sub": target, "sibling": other}
            )
    proxies = proxy_merges.ProxyPolicy(projection["annotations"]).apply(kb)
    kb["labels"] = dict(sorted(kb["labels"].items()))
    kb["name"] = f"{projection['series']} {variant}"
    audit.update(external_mapping_decisions=decisions, proxy_decisions=proxies)
    return kb, audit


def build(out, cases=CASES):
    for case in cases:
        projection = json.loads((out / case / "projection.json").read_text())
        for variant in VARIANTS:
            kb, audit = build_variant(projection, variant)
            folder = out / case / variant
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "kb.yaml").write_text(
                yaml.safe_dump(kb, sort_keys=False, allow_unicode=True)
            )
            pilot.write_json(folder / "audit.json", audit)
            print(case, variant, len(kb["pfacts"]), flush=True)


def run(out, source, timeout, verify, cases=CASES):
    source = source.resolve()
    rev = subprocess.check_output(
        ["git", "-C", str(source.parent), "rev-parse", "HEAD"], text=True
    ).strip()
    if subprocess.check_output(
        ["git", "-C", str(source.parent), "status", "--porcelain"], text=True
    ).strip():
        raise ValueError("Use a clean Boomer checkout")
    for case in cases:
        for variant in VARIANTS:
            folder = out / case / variant
            content = (folder / "kb.yaml").read_bytes()
            meta = {
                "input_sha256": pilot.sha(content),
                "boomer_commit": rev,
                "hash_seed": 0,
                "timeout_seconds": timeout,
            }
            if verify:
                result = json.loads((folder / "result.json").read_text())
                if (
                    result["input_sha256"] != meta["input_sha256"]
                    or result["boomer_commit"] != rev
                ):
                    raise ValueError("Stale result or changed solver")
                if len(yaml.safe_load(content)["pfacts"]) > 18:
                    raise ValueError(
                        "Enumeration limit exceeded; do not prune hypotheses"
                    )
                output = folder / "enumeration.json"
                command = [
                    sys.executable,
                    str(Path(pilot.__file__)),
                    "verify-worker",
                    "--input",
                    str(folder),
                    "--boomer-src",
                    str(source),
                ]
            else:
                output = folder / "result.json"
                for name in (
                    "result.json",
                    "solution.yaml",
                    "solution.md",
                    "enumeration.json",
                ):
                    (folder / name).unlink(missing_ok=True)
                command = [
                    sys.executable,
                    str(Path(pilot.__file__).with_name("solve_pending.py")),
                    "--worker",
                    str(folder / "kb.yaml"),
                    "--workdir",
                    str(folder),
                    "--timeout",
                    str(timeout),
                    "--boomer-src",
                    str(source),
                ]
            output.unlink(missing_ok=True)
            try:
                completed = subprocess.run(
                    command,
                    check=False,
                    capture_output=True,
                    text=True,
                    timeout=timeout + 15,
                    env={**os.environ, "PYTHONHASHSEED": "0"},
                )
                if completed.returncode:
                    raise RuntimeError(completed.stderr[-4000:])
                result = json.loads(output.read_text())
            except subprocess.TimeoutExpired:
                result = {
                    "status": "ENUMERATION_TIMED_OUT"
                    if verify
                    else "TIMED_OUT_NO_RESULT"
                }
            pilot.write_json(output, {**result, **meta})
            print(case, variant, result["status"], flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["capture", "build", "solve", "verify"])
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--oak-dir", type=Path, default=Path.home() / ".data/oaklib")
    parser.add_argument("--mondo-obo", type=Path)
    parser.add_argument("--commit")
    parser.add_argument(
        "--member-commit",
        help="Separate FNAIT2 PR commit to include in the proposed after-state",
    )
    parser.add_argument("--case", choices=list(CASES))
    parser.add_argument("--boomer-src", type=Path)
    parser.add_argument("--timeout", type=int, default=60)
    args = parser.parse_args()
    cases = {args.case: CASES[args.case]} if args.case else CASES
    if args.stage == "capture":
        if not args.commit or not args.mondo_obo:
            parser.error("capture requires --commit and --mondo-obo")
        capture(
            args.out,
            args.oak_dir,
            args.mondo_obo,
            args.commit,
            args.member_commit,
            cases,
        )
    elif args.stage == "build":
        build(args.out, cases)
    else:
        if not args.boomer_src:
            parser.error("solve/verify require --boomer-src")
        run(args.out, args.boomer_src, args.timeout, args.stage == "verify", cases)


if __name__ == "__main__":
    main()
