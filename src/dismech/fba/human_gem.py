"""Human-GEM in the layout the rest of :mod:`dismech.fba` reads.

Recon3D arrives as a COBRA JSON document whose gene rules use Entrez ids and
whose metabolites carry ChEBI ids. Human-GEM keeps its genes as Ensembl ids and
its cross-references in separate tables, so it is rewritten into the same shape
once, on loading.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Any

from dismech.yaml_io import safe_load_path

_GENE_ID = re.compile(r"ENSG\d+")


def _table(path: Path, key: str) -> dict[str, dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return {row[key]: row for row in csv.DictReader(handle, delimiter="\t")}


def _values(cell: str) -> list[str]:
    return [value for value in cell.split(";") if value]


def to_cobra_json(
    model: dict[str, Any],
    genes: dict[str, dict[str, str]],
    metabolites: dict[str, dict[str, str]],
) -> dict[str, Any]:
    """Rewrite a Human-GEM document as COBRA JSON with Entrez ids and ChEBI ids.

    A gene with no Entrez id keeps its Ensembl id, so its reactions still need it.

    >>> document = to_cobra_json(
    ...     {"genes": [[("id", "ENSG1"), ("name", "PAH")]],
    ...      "metabolites": [[("id", "MAM1e"), ("name", "phenylalanine"), ("compartment", "e")]],
    ...      "reactions": [[("id", "MAR1"), ("metabolites", [("MAM1e", -1.0)]),
    ...                     ("lower_bound", -1000.0), ("upper_bound", 1000.0)]]},
    ...     {"ENSG1": {"geneEntrezID": "5053"}},
    ...     {"MAM1": {"metChEBIID": "CHEBI:58095", "metBiGGID": "phe__L", "metRecon3DID": ""}})
    >>> document["metabolites"][0]["id"], document["metabolites"][0]["annotation"]["chebi"]
    ('MAM1_e', ['CHEBI:58095'])
    >>> document["reactions"][0]["metabolites"], document["genes"][0]["id"]
    ({'MAM1_e': -1.0}, '5053')
    """

    def entrez(match: re.Match[str]) -> str:
        found = _values(genes.get(match.group(0), {}).get("geneEntrezID", ""))
        return found[0] if found else match.group(0)

    compartment = {}
    out_metabolites = []
    for item in map(dict, model["metabolites"]):
        base = item["id"][: -len(item["compartment"])]
        compartment[item["id"]] = f"{base}_{item['compartment']}"
        row = metabolites.get(base, {})
        aliases = {
            *_values(row.get("metBiGGID", "")),
            *_values(row.get("metRecon3DID", "")),
        }
        out_metabolites.append(
            {
                "id": compartment[item["id"]],
                # YAML reads an unquoted NO, nitric oxide, as false.
                "name": "NO" if item["name"] is False else item["name"],
                "compartment": item["compartment"],
                "formula": item.get("formula", ""),
                "annotation": {
                    "chebi": _values(row.get("metChEBIID", "")),
                    "bigg.metabolite": sorted(aliases),
                },
            }
        )
    out_reactions = [
        {
            "id": item["id"],
            "name": item.get("name", ""),
            "metabolites": {compartment[m]: float(v) for m, v in item["metabolites"]},
            "lower_bound": item["lower_bound"],
            "upper_bound": item["upper_bound"],
            "gene_reaction_rule": _GENE_ID.sub(
                entrez, item.get("gene_reaction_rule", "")
            ),
        }
        for item in map(dict, model["reactions"])
    ]
    out_genes = [
        {"id": _GENE_ID.sub(entrez, item["id"]), "name": item.get("name", "")}
        for item in map(dict, model["genes"])
    ]
    return {
        "genes": out_genes,
        "metabolites": out_metabolites,
        "reactions": out_reactions,
    }


def load(folder: Path) -> dict[str, Any]:
    """Human-GEM and its two annotation tables, from the pinned download folder."""
    return to_cobra_json(
        dict(safe_load_path(folder / "Human-GEM.yml")),
        _table(folder / "genes.tsv", "genes"),
        _table(folder / "metabolites.tsv", "metsNoComp"),
    )
