"""The pinned genome-scale model files, and an index over their annotations.

Nothing here needs COBRApy: the coverage report and the gold standard read the
model's gene rules and metabolite annotations straight from the document.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import re
import urllib.request
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from dismech.fba import human_gem
from dismech.repo_root import repo_root
from dismech.yaml_io import safe_load_path

MANIFEST = Path("data/recon3d/MANIFEST.yaml")
#: The manifest behind each supported ``model_id``.
MANIFESTS = {"Recon3D": MANIFEST, "Human-GEM": Path("data/human_gem/MANIFEST.yaml")}

_TOKEN = re.compile(r"[^\s()]+")
_FORMULA_SUFFIX = re.compile(r"\s+(?:[A-Z][a-z]?\d*){2,}$")


def model_path(root: Path | None = None, manifest: Path = MANIFEST) -> Path:
    """Where a pinned model file is kept, whether or not it is there."""
    path = (root or repo_root()) / manifest
    return path.parent / safe_load_path(path)["bulk_files"][0]["name"]


def fetch(root: Path | None = None, manifest: Path = MANIFEST) -> Path:
    """Return the pinned model file, downloading what is absent from its manifest.

    The bytes are checked against the manifest before a file is written, so a bad
    download never lands under the pinned name.
    """
    path = (root or repo_root()) / manifest
    for entry in safe_load_path(path)["bulk_files"]:
        dest = path.parent / entry["name"]
        present = dest.is_file()
        if present:
            data = dest.read_bytes()
        else:
            with urllib.request.urlopen(entry["url"], timeout=120) as response:
                data = response.read()
        digest = hashlib.sha256(data).hexdigest()
        if digest != entry["sha256"]:
            raise ValueError(
                f"{entry['name']}: sha256 {digest} is not the pinned {entry['sha256']}"
            )
        if not present:
            dest.write_bytes(data)
    return model_path(root, manifest)


def load_model(model_id: str, root: Path | None = None) -> dict[str, Any]:
    """A supported model as a COBRA JSON document, fetching it if needed."""
    path = fetch(root, MANIFESTS[model_id])
    return load_raw(path) if path.suffix == ".gz" else human_gem.load(path.parent)


def load_raw(path: Path) -> dict[str, Any]:
    """The COBRA JSON document."""
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        return json.load(handle)


def rule_genes(rule: str) -> set[str]:
    """Entrez ids named in a gene rule, with transcript suffixes dropped.

    >>> sorted(rule_genes("(1629_AT1 and (594_AT1 or 594_AT2)) or 593_AT1"))
    ['1629', '593', '594']
    >>> rule_genes("")
    set()
    """
    return {
        token.split("_")[0]
        for token in _TOKEN.findall(rule)
        if token not in {"and", "or"}
    }


def normalize_name(name: str) -> str:
    """A metabolite name reduced to what an exact comparison should see.

    Case, spacing and a trailing molecular formula are dropped; stereochemistry
    and locants are kept, because they distinguish compounds.

    >>> normalize_name("Orotate C5H3N2O4")
    'orotate'
    >>> normalize_name("Octanoyl  carnitine") == normalize_name("octanoyl-carnitine")
    True
    >>> normalize_name("L-Tyrosine")
    'l tyrosine'
    """
    return re.sub(r"[\s\-]+", " ", _FORMULA_SUFFIX.sub("", name)).strip().lower()


@dataclass
class ModelIndex:
    """Lookups over one genome-scale model, by compartment-free metabolite id."""

    reactions_by_gene: dict[str, set[str]] = field(default_factory=dict)
    metabolites_by_chebi: dict[str, set[str]] = field(default_factory=dict)
    metabolites_by_name: dict[str, set[str]] = field(default_factory=dict)
    names: dict[str, str] = field(default_factory=dict)
    exchanged: set[str] = field(default_factory=set)
    entrez_by_symbol: dict[str, str] = field(default_factory=dict)

    @classmethod
    def from_raw(cls, raw: dict[str, Any]) -> ModelIndex:
        """Index a COBRA JSON document.

        >>> index = ModelIndex.from_raw({
        ...     "genes": [{"id": "5053_AT1", "name": "PAH"}],
        ...     "reactions": [
        ...         {"id": "R1", "gene_reaction_rule": "5053_AT1", "metabolites": {}},
        ...         {"id": "EX_phe__L_e", "gene_reaction_rule": "",
        ...          "metabolites": {"phe__L_e": -1}}],
        ...     "metabolites": [
        ...         {"id": "phe__L_e", "name": "L-Phenylalanine",
        ...          "annotation": {"chebi": ["CHEBI:17295"]}}]})
        >>> index.reactions_by_gene["5053"], index.exchanged
        ({'R1'}, {'phe__L'})
        """
        by_gene: dict[str, set[str]] = defaultdict(set)
        by_chebi: dict[str, set[str]] = defaultdict(set)
        by_name: dict[str, set[str]] = defaultdict(set)
        names: dict[str, str] = {}
        for met in raw["metabolites"]:
            base = met["id"].rsplit("_", 1)[0]
            names.setdefault(base, met["name"])
            by_name[normalize_name(met["name"])].add(base)
            for chebi in met.get("annotation", {}).get("chebi", []):
                by_chebi[chebi].add(base)
        exchanged = set()
        for rxn in raw["reactions"]:
            for gene in rule_genes(rxn["gene_reaction_rule"]):
                by_gene[gene].add(rxn["id"])
            if len(rxn["metabolites"]) == 1:
                base, _, compartment = next(iter(rxn["metabolites"])).rpartition("_")
                if compartment == "e":
                    exchanged.add(base)
        symbols = {g["name"]: g["id"].split("_")[0] for g in raw["genes"] if g["name"]}
        return cls(
            dict(by_gene), dict(by_chebi), dict(by_name), names, exchanged, symbols
        )

    def map_by_name(self, name: str) -> set[str]:
        """Metabolites whose model name is ``name``, or its only D/L form.

        ``glucose`` finds ``D-Glucose`` because the model has no L form. A name
        with both forms returns both, and the caller treats that as unmapped.

        >>> index = ModelIndex(metabolites_by_name={
        ...     "d glucose": {"glc__D"}, "l serine": {"ser__L"}, "d serine": {"ser__D"}})
        >>> index.map_by_name("Glucose"), sorted(index.map_by_name("serine"))
        ({'glc__D'}, ['ser__D', 'ser__L'])
        """
        key = normalize_name(name)
        exact = self.metabolites_by_name.get(key, set())
        if exact:
            return exact
        return self.metabolites_by_name.get(
            f"l {key}", set()
        ) | self.metabolites_by_name.get(f"d {key}", set())
