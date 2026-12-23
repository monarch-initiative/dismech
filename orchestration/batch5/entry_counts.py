#!/usr/bin/env python3
"""Print mechanical counts for one dismech disorder entry, for use in a pull-request description.

Usage: uv run python entry_counts.py kb/disorders/<Name>.yaml
"""
import sys
import yaml

path = sys.argv[1]
d = yaml.safe_load(open(path, encoding="utf-8"))


def items(key):
    return d.get(key) or []


def walk(node, found):
    if isinstance(node, dict):
        if "reference" in node and ("snippet" in node or "supports" in node):
            found.append(node)
        for value in node.values():
            walk(value, found)
    elif isinstance(node, list):
        for value in node:
            walk(value, found)


evidence = []
walk(d, evidence)
patho = items("pathophysiology")
phenos = items("phenotypes")
targets = set()
for node in patho:
    for edge in node.get("downstream") or []:
        targets.add(edge.get("target"))
for ph in phenos:
    for edge in ph.get("sequelae") or []:
        targets.add(edge.get("target"))
for env in items("environmental"):
    for edge in env.get("influences_mechanisms") or []:
        if edge.get("environmental_effect") in ("TRIGGERS", "EXACERBATES"):
            targets.add(edge.get("target"))
print("name:", d.get("name"))
term = (d.get("disease_term") or {}).get("term") or {}
print("disease_term:", term.get("id"), "|", term.get("label"))
print("synonyms:", len(items("synonyms")))
print("pathophysiology nodes:", len(patho))
print("causal edges (downstream):", sum(len(n.get("downstream") or []) for n in patho))
print("phenotype-to-phenotype edges (sequelae):", sum(len(p.get("sequelae") or []) for p in phenos))
print("nodes conforming to a module:", sum(1 for n in patho if n.get("conforms_to")))
print("phenotypes:", len(phenos))
print("phenotypes with a frequency band:", sum(1 for p in phenos if p.get("frequency")))
print("phenotypes with no incoming causal edge:", sum(1 for p in phenos if p.get("name") not in targets))
genetic = items("genetic")
print("genetic rows:", len(genetic), [g.get("name") for g in genetic])
print("variant rows:", sum(len(g.get("variants") or []) for g in genetic))
print("inheritance blocks:", [i.get("name") for i in items("inheritance")])
print("subtypes:", [s.get("name") for s in items("has_subtypes")])
for key in ("treatments", "diagnosis", "differential_diagnoses", "animal_models", "experimental_models",
            "computational_models", "prevalence", "environmental", "datasets", "clinical_trials"):
    if items(key):
        print(f"{key}:", len(items(key)), [x.get("name") for x in items(key)])
kinds = {}
for disc in items("discussions"):
    kinds[disc.get("kind")] = kinds.get(disc.get("kind"), 0) + 1
print("discussions by kind:", kinds)
print("evidence items:", len(evidence))
print("distinct references cited as evidence:", len({e.get("reference") for e in evidence}))
