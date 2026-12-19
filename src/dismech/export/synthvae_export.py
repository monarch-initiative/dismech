"""Pathograph -> per-disease HPO frequency prior, for synthetic-patient generation.

This is the bridge between the dismech pathograph and the synthetic-patient VAE
generator (https://github.com/justaddcoffee/synthetic_vae_generator). It projects
each MONDO-anchored disorder into a compact, sampleable prior:

    {disease MONDO id, label, dismech_name, subtypes, genes:[{id, label,
     relationship_type, subtype, case_fraction}], phenotypes:[{hpo_id, label, probability,
     frequency_source, branch, subtype}], excluded:[...]}

* ``probability`` is the curated phenotype frequency converted to a numeric
  Bernoulli parameter (the curated marginal P(phenotype | disease)). It reuses
  the frequency parsing in :mod:`dismech.export.hpoa_export` (literal percent /
  ratio in the description, an HP Frequency term, or the dismech FrequencyEnum)
  and maps HP Frequency bands to their midpoint probability.
* ``branch`` is the nearest upstream ``pathophysiology`` node in the disease's
  pathograph (``pathographs/MONDO_*.json``), i.e. which mechanistic sub-pathway
  the phenotype hangs off. A downstream sampler can use it to induce *curated*
  within-branch co-occurrence (the structure the VAE otherwise has to learn from
  sparse case data) rather than sampling every phenotype independently. It is
  ``None`` when no causal edge reaches the phenotype.
* ``subtype`` carries the curated ``subtype`` / ``subtypes`` scope of a phenotype
  or gene, so a sampler can keep one patient within one subtype instead of
  pooling mutually exclusive presentations. A phenotype naming several subtypes
  is written once per subtype, with an unknown probability: the curated number
  was measured across them together and is not known for any one. ``excluded``
  items carry ``subtype`` too, since a feature absent from one subtype is not
  absent from the disease.
* ``genes`` lists the ``relationship_type: CAUSATIVE`` genes from
  ``genetic[]`` (or, for an entry with none, its untyped rows) -- modifier and
  susceptibility loci, and genes named on mechanism nodes, are not diagnoses.
  ``case_fraction`` is the first curated
  ``case_fractions[].case_fraction_percent`` (as a fraction), when recorded.

Several dismech entries can share one MONDO id (e.g. two gastric-cancer strata).
``pathograph_export`` then writes ``MONDO_<id>.json`` for the first and
``MONDO_<id>__<slug>.json`` for the rest, so the pathograph is resolved through
``pathographs/index.json`` by the entry's ``name`` (see
:func:`resolve_pathograph`), never by MONDO id alone.

The output is deliberately model-agnostic. It works three ways for the VAE
project: (a) a standalone knowledge-based sampler for cold-start / rare diseases
with no real cases (see ``scripts/synthvae_sampler.py``); (b) a structured prior
to regularize the VAE; (c) a biology-grounded plausibility check on VAE output.

Why a separate exporter from ``hpoa_export``: HPOA is an annotation file (one
row per evidence item, ordinal HP Frequency terms, human-evidence-only rules).
This emits a per-disease *generative* record with numeric probabilities and the
causal-branch grouping a sampler needs. The frequency parsing is shared, not
duplicated.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict, deque
from pathlib import Path
from typing import Any

from dismech import kb_cache
from dismech.export.hpoa_export import normalize_frequency_enum, parse_frequency
from dismech.export.subtype_scope import for_one_subtype, subtype_scopes

# HP Frequency band -> representative (midpoint) probability for sampling.
# Ranges are the HPO canonical bands; midpoints are used so the curated marginal
# is a single defensible number. OBLIGATE=1.0, EXCLUDED=0.0.
HP_FREQ_TO_PROB: dict[str, float] = {
    "HP:0040280": 1.0,    # Obligate (100%)
    "HP:0040281": 0.90,   # Very frequent (80-99%)
    "HP:0040282": 0.55,   # Frequent (30-79%)
    "HP:0040283": 0.17,   # Occasional (5-29%)
    "HP:0040284": 0.025,  # Very rare (1-4%)
    "HP:0040285": 0.0,    # Excluded (0%)
}

_PCT_RANGE = re.compile(r"^(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)\s*%$")
_PCT_SINGLE = re.compile(r"^(\d+(?:\.\d+)?)\s*%$")
_RATIO = re.compile(r"^(\d+)\s*/\s*(\d+)$")

# Causal predicates along which disease progression flows (used to walk a
# phenotype back to its mechanistic branch). variant_of / treats / targets /
# models are not progression edges and are ignored.
PROGRESSION_PREDICATES = frozenset({"causes", "leads_to", "contributes_to"})


def frequency_to_probability(phenotype: dict[str, Any]) -> tuple[float | None, str]:
    """Return (probability, source_label) for a phenotype's curated frequency.

    Source label records *where* the number came from so consumers can tell a
    literal percent ("12%") from a coarse band ("Frequent") from an unknown.
    Probability is ``None`` when the frequency is genuinely unspecified, leaving
    the choice of a default to the sampler.
    """
    # "X%" | "X-Y%" | "X/N" | "HP:00402xx" | None; never above 100%.
    freq = parse_frequency(phenotype)
    if freq is None:
        return None, "unknown"
    if freq in HP_FREQ_TO_PROB:
        return HP_FREQ_TO_PROB[freq], "band"
    m = _PCT_RANGE.match(freq)
    if m:
        return (float(m.group(1)) + float(m.group(2))) / 200.0, "literal"
    m = _PCT_SINGLE.match(freq)
    if m:
        return float(m.group(1)) / 100.0, "literal"
    m = _RATIO.match(freq)
    if m and int(m.group(2)):
        return int(m.group(1)) / int(m.group(2)), "literal"
    return None, "unknown"


def _scopes(entry: dict[str, Any]) -> list[str | None]:
    """Subtypes to record ``entry`` under; ``[None]`` when it holds for all of them."""
    return [*subtype_scopes(entry)] or [None]


def _case_fraction(entry: dict[str, Any]) -> float | None:
    """First curated per-gene case fraction, as a probability, if any."""
    for cf in entry.get("case_fractions") or []:
        pct = cf.get("case_fraction_percent")
        if isinstance(pct, (int, float)) and pct > 0:
            return min(float(pct) / 100.0, 1.0)
    return None


def _genes(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Collect the causal HGNC genes from ``genetic[]``, one per (gene, subtype).

    ``relationship_type: CAUSATIVE`` rows are used when the entry has any. About
    half the KB's ``genetic[]`` rows carry no ``relationship_type`` at all, so an
    entry with no CAUSATIVE row falls back to its untyped rows, recorded with
    ``relationship_type: None`` so a consumer can tell the two apart. Rows typed
    as anything else (modifier, susceptibility, risk factor, somatic driver, ...)
    are never diagnoses, and neither are the genes named on pathophysiology
    nodes, which are usually downstream pathway members.
    """
    rows = data.get("genetic") or []
    causative = [r for r in rows if r.get("relationship_type") == "CAUSATIVE"]
    chosen = causative or [r for r in rows if not r.get("relationship_type")]
    seen: dict[tuple[str, str | None], dict[str, Any]] = {}
    for entry in chosen:
        term = ((entry.get("gene_term") or {}).get("term") or {})
        gid = term.get("id")
        if not gid:
            continue
        for subtype in _scopes(entry):
            seen.setdefault(
                (gid, subtype),
                {
                    "id": gid,
                    "label": term.get("label") or "",
                    "relationship_type": entry.get("relationship_type"),
                    "subtype": subtype,
                    "case_fraction": _case_fraction(entry),
                },
            )
    return list(seen.values())


def _branch_index(pathograph_path: Path) -> dict[str, str]:
    """Map each phenotype HP id to its nearest upstream pathophysiology branch.

    Reads the exported pathograph JSON, walks causal edges backwards from each
    phenotype node to the closest ``pathophysiology`` ancestor, and keys the
    result by the phenotype node's HP ``term_id`` so it joins to the YAML.
    """
    try:
        graph = json.loads(pathograph_path.read_text())
    except (OSError, ValueError):
        return {}

    node_type = {n["id"]: n.get("node_type") for n in graph.get("nodes", [])}
    parents: dict[str, list[str]] = defaultdict(list)
    for e in graph.get("edges", []):
        if e.get("predicate") in PROGRESSION_PREDICATES:
            parents[e["target"]].append(e["source"])

    def nearest_branch(start: str) -> str | None:
        seen, q = {start}, deque(parents.get(start, []))
        while q:
            cur = q.popleft()
            if node_type.get(cur) == "pathophysiology":
                return cur
            if cur not in seen:
                seen.add(cur)
                q.extend(parents.get(cur, []))
        return None

    out: dict[str, str] = {}
    for n in graph.get("nodes", []):
        if n.get("node_type") != "phenotype":
            continue
        hp = (n.get("meta") or {}).get("term_id")
        if not hp:
            continue
        branch = nearest_branch(n["id"])
        if branch:
            out[hp] = branch
    return out


_INDEX_CACHE: dict[Path, dict[str, list[dict[str, str]]] | None] = {}


def _pathograph_index(pathograph_dir: Path) -> dict[str, list[dict[str, str]]] | None:
    """Read ``pathographs/index.json`` once per directory (None when absent)."""
    key = pathograph_dir.resolve()
    if key not in _INDEX_CACHE:
        try:
            _INDEX_CACHE[key] = json.loads((pathograph_dir / "index.json").read_text())
        except (OSError, ValueError):
            _INDEX_CACHE[key] = None
    return _INDEX_CACHE[key]


def resolve_pathograph(
    disease_id: str, entry_name: str, pathograph_dir: Path
) -> Path | None:
    """Locate the pathograph JSON written for this dismech entry.

    ``pathograph_export`` writes ``MONDO_<id>.json`` for the first entry bound
    to a MONDO id and ``MONDO_<id>__<slug>.json`` for each later one, recording
    every file with its entry ``name`` in ``index.json``. Resolve through that
    index by name, so two entries sharing a MONDO id never read each other's
    graph. Without an index, only an id held by a single file is accepted.
    """
    index = _pathograph_index(pathograph_dir)
    if index is not None:
        for row in index.get(disease_id) or []:
            if row.get("name") == entry_name:
                path = pathograph_dir / row["file"]
                return path if path.exists() else None
        return None
    stem = disease_id.replace(":", "_")
    exact = pathograph_dir / f"{stem}.json"
    if exact.exists() and not any(pathograph_dir.glob(f"{stem}__*.json")):
        return exact
    return None


def disease_prior(
    yaml_path: Path, pathograph_dir: Path = Path("pathographs")
) -> dict[str, Any] | None:
    """Project one disorder YAML to a sampleable per-disease prior, or None.

    Returns None when the disorder has no MONDO id (the sampler/VAE world keys
    on MONDO). MONDO-typed phenotype entries are disease-disease comorbidities,
    not features, and are skipped. Phenotypes with an ``EXCLUDED`` frequency are
    split out into ``excluded`` (asserted-absent constraints) rather than the
    sampleable list.
    """
    data = kb_cache.load_document(yaml_path) or {}
    disease = ((data.get("disease_term") or {}).get("term") or {})
    disease_id = disease.get("id") or ""
    if not disease_id.startswith("MONDO:"):
        return None

    entry_name = data.get("name") or yaml_path.stem
    pg = resolve_pathograph(disease_id, entry_name, pathograph_dir)
    branches = _branch_index(pg) if pg else {}

    phenotypes: list[dict[str, Any]] = []
    excluded: list[dict[str, str | None]] = []
    for phen in data.get("phenotypes") or []:
        term = ((phen.get("phenotype_term") or {}).get("term") or {})
        hpo_id = term.get("id") or ""
        if not hpo_id.startswith("HP:"):
            continue  # untyped/comorbidity entries are not sampleable HP features
        label = term.get("label") or phen.get("name") or ""
        if normalize_frequency_enum(phen.get("frequency")) == "EXCLUDED":
            excluded.extend(
                {"hpo_id": hpo_id, "label": label, "subtype": subtype}
                for subtype in _scopes(phen)
            )
            continue
        prob, source = frequency_to_probability(for_one_subtype(phen))
        phenotypes.extend(
            {
                "hpo_id": hpo_id,
                "label": label,
                "name": phen.get("name") or label,
                "probability": prob,
                "frequency_source": source,
                "branch": branches.get(hpo_id),
                "subtype": subtype,
            }
            for subtype in _scopes(phen)
        )

    if not phenotypes:
        return None

    genes = _genes(data)
    subtypes = sorted(
        {p["subtype"] for p in phenotypes if p["subtype"]}
        | {g["subtype"] for g in genes if g["subtype"]}
    )
    return {
        "disease_id": disease_id,
        "disease_name": disease.get("label") or entry_name,
        "dismech_name": entry_name,
        "subtypes": subtypes,
        "genes": genes,
        "pathograph": pg.name if pg else None,
        "phenotypes": phenotypes,
        "excluded": excluded,
    }


def export(
    kb_dir: Path, pathograph_dir: Path, out_path: Path
) -> tuple[int, int]:
    """Write a JSON array of per-disease priors. Returns (n_diseases, n_phenotypes)."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    priors = []
    n_phen = 0
    for yaml_path in sorted(kb_dir.glob("*.yaml")):
        rec = disease_prior(yaml_path, pathograph_dir)
        if rec:
            priors.append(rec)
            n_phen += len(rec["phenotypes"])
    out_path.write_text(json.dumps(priors, indent=2) + "\n")
    return len(priors), n_phen


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Project dismech disorders to per-disease HPO frequency priors for "
            "synthetic-patient generation (the pathograph<->VAE bridge)."
        )
    )
    parser.add_argument("--kb-dir", type=Path, default=Path("kb/disorders"))
    parser.add_argument(
        "--pathograph-dir", type=Path, default=Path("pathographs")
    )
    parser.add_argument(
        "--out", type=Path, default=Path("output/synthvae/disease_priors.json")
    )
    args = parser.parse_args()
    kb_cache.default_off()  # one corpus walk: the cache would be pure cost
    n_dis, n_phen = export(args.kb_dir, args.pathograph_dir, args.out)
    print(f"wrote {n_dis} disease priors ({n_phen} phenotypes) -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
