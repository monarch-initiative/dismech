"""Mapping follow-up to merged SCID, Alport and D-2-HGA phenotype curation.

Capture pins KB blobs and six source builds. Build and solve use frozen JSON.
Full models are never pruned; the IL7R witness is a separately labelled subproblem.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import subprocess
import sys
from pathlib import Path

import fastobo
import omimps_fhh as resources
import omimps_pilots as pilot
import proxy_merges
import yaml
from omimps_followup import source_records

OUT = pilot.REPO / "analyses/boomer/phenotype-series-mapping"
BASE = "01fe6da53ffedcc23c96b36571c3dc3ef5a33e76"
MONDO_REV = "370ecab30b18153b52dbb359f50a209f2e3fea55"
MONDO_SHA = "6698d855ddb0b044d3129297e802595ab0c799c5385846a2bcd3ac265e552904"
MONDO_URL = f"https://raw.githubusercontent.com/monarch-initiative/mondo/{MONDO_REV}/src/ontology/mondo-edit.obo"
CASES = {
    "scid": ("601457", "Severe_Combined_Immunodeficiency", 19856),
    "alport": ("301050", "Alport_Syndrome", 20186),
    "d2hga": ("600721", "D-2-Hydroxyglutaric_Aciduria", 20322),
}


def ancestor_closure(term, parents):
    seen, todo = set(), list(parents.get(term, []))
    while todo:
        node = todo.pop()
        if node not in seen:
            seen.add(node)
            todo.extend(parents.get(node, []))
    return sorted(seen - {term})


def capture(out, oak, obo, commit):
    if pilot.sha(obo.read_bytes()) != MONDO_SHA:
        raise ValueError("MONDO source differs from the pinned revision")
    sources = {ns: pilot.Source(oak / f"{db}.db") for ns, db in resources.DBS.items()}
    provenance = {ns: source.provenance for ns, source in sources.items()}
    if (out / "sources.json").exists() and json.loads(
        (out / "sources.json").read_text()
    )["sql"] != provenance:
        raise ValueError("SQL source changed; preserve the existing experiment")
    commit = pilot.git("rev-parse", commit).decode().strip()
    catalogs = {"before": pilot.catalog(BASE), "after": pilot.catalog(commit)}
    all_parents, all_omim, all_ps = {}, {}, {}
    for frame in fastobo.iter(obo):
        term = str(frame.id)
        if not term.startswith("MONDO:"):
            continue
        all_parents[term] = [
            str(c.term) for c in frame if isinstance(c, fastobo.term.IsAClause)
        ]
        for clause in frame:
            if isinstance(clause, fastobo.term.XrefClause):
                target = str(clause.xref.id)
                if target.startswith("OMIM:"):
                    all_omim.setdefault(target, []).append(term)
                elif target.startswith("OMIMPS:"):
                    all_ps.setdefault(target, []).append(term)
    for case, (number, slug, pr) in CASES.items():
        root, series = f"kb/disorders/{slug}.yaml", f"OMIMPS:{number}"
        paths = sorted(
            set(pilot.dependencies(catalogs["before"], root))
            | set(pilot.dependencies(catalogs["after"], root))
        )
        members = sorted(
            {
                s
                for (s,) in sources["OMIM"].con.execute(
                    "select subject from statements where predicate='rdfs:subClassOf' and object=?",
                    (series,),
                )
                if s.startswith("OMIM:")
            }
        )
        subjects = set(all_ps.get(series, []))
        for member in members:
            subjects.update(all_omim.get(member, []))
        for catalog in catalogs.values():
            for path in paths:
                data = catalog[path]["data"]
                subjects.update(
                    g["term"] for g in pilot.grounded({path: catalog[path]})
                )
                for entry in [data, *data.get("has_subtypes", [])]:
                    subjects.update(
                        pilot.term_id(m)
                        for m in entry.get("mappings", {}).get("mondo_mappings", [])
                    )
        subjects = {t for t in subjects if t and t.startswith("MONDO:")}
        original = proxy_merges.EXTERNAL.copy()
        try:
            proxy_merges.EXTERNAL.add("OMIMPS")
            annotations = proxy_merges.extract(obo, subjects, MONDO_URL)
        finally:
            proxy_merges.EXTERNAL.clear()
            proxy_merges.EXTERNAL.update(original)
        current = source_records(obo, subjects)
        targets = {series, *members, *subjects}
        for record in annotations["terms"].values():
            targets.update(record["mappings"])
        ontology = {}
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
                editorial = current[term]
                record.update(
                    label=editorial["label"],
                    definitions=[editorial["definition"]]
                    if editorial["definition"]
                    else [],
                    parents=editorial["parents"],
                    ancestors=ancestor_closure(term, all_parents),
                    deprecated=annotations["terms"][term]["obsolete"],
                )
                record["disjoint_with"] = [
                    line.split()[1]
                    for line in editorial["stanza"].splitlines()
                    if line.startswith("disjoint_from:")
                ]
                record["exact_matches"] = [
                    target
                    for target, a in annotations["terms"][term]["mappings"].items()
                    if target.startswith(("OMIM:", "OMIMPS:"))
                    and not record["deprecated"]
                    and "MONDO:equivalentTo" in a["qualifiers"].get("source", [])
                ]
            ontology[term] = record
        snapshots = {}
        for phase, catalog in catalogs.items():
            candidates = list(pilot.grounded(catalog))
            coverage = {}
            for member in members:
                matches = sorted(
                    t for t in subjects if member in ontology[t]["exact_matches"]
                )
                coverage[member] = {
                    "mondo_exact_matches": matches,
                    "curated_candidates": [
                        g for g in candidates if g["term"] in matches
                    ],
                }
            snapshots[phase] = {
                "commit": BASE if phase == "before" else commit,
                "records": {p: catalog[p] for p in paths},
                "coverage": coverage,
                "missing_paths": [],
            }
        projection = {
            "series": series,
            "root": root,
            "phenotype_pr": pr,
            "subjects": sorted(subjects),
            "context_terms": sorted(subjects),
            "series_members": members,
            "series_mondo_exact_matches": sorted(
                t for t in subjects if series in ontology[t]["exact_matches"]
            ),
            "ontology": ontology,
            "annotations": annotations,
            "current_mondo": current,
            "snapshots": snapshots,
            "scope": "Complete curated entry, its pointer dependencies, every enumerated OMIM member and current MONDO crosswalks; six-resource mapping model. Gene restrictions and text definitions are inspected separately, not encoded as logical axioms.",
        }
        for phase in snapshots:
            for member in members:
                snapshots[phase]["coverage"][member]["scoped_mappings_in_series"] = (
                    pilot.scoped_member_mappings(projection, phase, member)
                )
        pilot.write_json(out / case / "projection.json", projection)
    pilot.write_json(
        out / "sources.json",
        {
            "checked_at": "2026-12-07",
            "sql": provenance,
            "mondo_editorial": {
                "url": MONDO_URL,
                "revision": MONDO_REV,
                "sha256": MONDO_SHA,
            },
            "hierarchy_policy": "MONDO labels, definitions, hierarchy, disjointness and qualified mappings use the pinned editorial OBO. Other resource hierarchy and labels use the pinned SQL builds.",
        },
    )


def build_model(projection, phase):
    return resources.build_variant(
        projection, "all", phase, subjects=projection["subjects"]
    )


def il7r_witness(kb):
    ids = {"MONDO:0015701", "MONDO:0012163"}
    pfacts = [
        copy.deepcopy(p)
        for p in kb["pfacts"]
        if p["fact"]["fact_type"] == "EquivalentTo"
        and p["fact"].get("equivalent") in ids
        and p["fact"]["sub"].startswith("dismech:")
    ]
    if len(pfacts) != 2 or len({p["fact"]["sub"] for p in pfacts}) != 1:
        raise ValueError("Expected the two asserted IL7R subtype groundings")
    nodes = ids | {pfacts[0]["fact"]["sub"]}
    return {
        "name": "IL7R duplicate-grounding diagnostic subproblem (not whole SCID)",
        "facts": [
            {"fact_type": "MemberOfDisjointGroup", "sub": t, "group": "MONDO"}
            for t in sorted(ids)
        ],
        "pfacts": pfacts,
        "labels": {t: kb["labels"][t] for t in sorted(nodes)},
    }


def build(out):
    for case in CASES:
        projection = json.loads((out / case / "projection.json").read_text())
        phases = ("before", "after") if case == "scid" else ("after",)
        for phase in phases:
            kb, audit = build_model(projection, phase)
            folder = out / case / phase
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "kb.yaml").write_text(
                yaml.safe_dump(kb, sort_keys=False, allow_unicode=True)
            )
            pilot.write_json(folder / "audit.json", audit)
            print(case, phase, len(kb["pfacts"]), "hypotheses", flush=True)
            if case == "scid" and phase == "after":
                witness = out / "scid/il7r-witness"
                witness.mkdir(parents=True, exist_ok=True)
                (witness / "kb.yaml").write_text(
                    yaml.safe_dump(
                        il7r_witness(kb), sort_keys=False, allow_unicode=True
                    )
                )
                pilot.write_json(
                    witness / "audit.json",
                    {
                        "parent_input_sha256": pilot.sha(
                            (folder / "kb.yaml").read_bytes()
                        ),
                        "scope": "Two IL7R subtype equivalences and the distinct-MONDO-ID assumption only; not a result for the full series.",
                    },
                )


def run(out, source, timeout, verify=False, certify=False):
    source = source.resolve()
    rev = subprocess.check_output(
        ["git", "-C", str(source.parent), "rev-parse", "HEAD"], text=True
    ).strip()
    if subprocess.check_output(
        ["git", "-C", str(source.parent), "status", "--porcelain"], text=True
    ).strip():
        raise ValueError("Use a clean Boomer checkout")
    for path in sorted(out.glob("*/*/kb.yaml")):
        folder = path.parent
        meta = {
            "input_sha256": pilot.sha(path.read_bytes()),
            "boomer_commit": rev,
            "timeout_seconds": timeout,
            "hash_seed": 0,
        }
        if verify or certify:
            prior = json.loads((folder / "result.json").read_text())
            if (
                prior["input_sha256"] != meta["input_sha256"]
                or prior["boomer_commit"] != rev
            ):
                raise ValueError("Stale result or different solver")
            if not certify and len(yaml.safe_load(path.read_text())["pfacts"]) > 18:
                pilot.write_json(
                    folder / "enumeration.json",
                    {
                        **meta,
                        "status": "NOT_ENUMERATED",
                        "reason": "More than 18 hypotheses; full input retained without pruning.",
                    },
                )
                continue
            output = folder / ("certificate.json" if certify else "enumeration.json")
            command = [
                sys.executable,
                str(Path(pilot.__file__)),
                "certify-worker" if certify else "verify-worker",
                "--input",
                str(folder),
                "--boomer-src",
                str(source),
            ]
        else:
            for name in (
                "result.json",
                "enumeration.json",
                "certificate.json",
                "solution.yaml",
                "solution.md",
            ):
                (folder / name).unlink(missing_ok=True)
            output = folder / "result.json"
            command = [
                sys.executable,
                str(Path(pilot.__file__).with_name("solve_pending.py")),
                "--worker",
                str(path),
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
                "status": "CERTIFICATION_TIMED_OUT"
                if certify
                else ("ENUMERATION_TIMED_OUT" if verify else "TIMED_OUT_NO_RESULT")
            }
        pilot.write_json(output, {**result, **meta})
        print(folder.relative_to(out), result["status"], flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "stage", choices=["capture", "build", "solve", "verify", "certify"]
    )
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--oak", type=Path, default=Path.home() / ".data/oaklib")
    parser.add_argument("--mondo-obo", type=Path)
    parser.add_argument("--commit", default="HEAD")
    parser.add_argument("--boomer-src", type=Path)
    parser.add_argument("--timeout", type=float, default=60)
    args = parser.parse_args()
    if args.stage == "capture":
        if args.mondo_obo is None:
            parser.error("capture needs --mondo-obo")
        capture(args.out, args.oak, args.mondo_obo, args.commit)
    elif args.stage == "build":
        build(args.out)
    else:
        if args.boomer_src is None or args.timeout <= 0:
            parser.error("solve/verify need --boomer-src and positive --timeout")
        run(
            args.out,
            args.boomer_src,
            args.timeout,
            args.stage == "verify",
            args.stage == "certify",
        )


if __name__ == "__main__":
    main()
