"""
Mechanism browser data exporter for dismech (issue #21191).

The disorder browser (``app/``) holds one record per disease. This exporter
writes the data for ``app/mechanisms/``, which searches three kinds of thing:

* **a module** -- a conserved mechanism in ``kb/modules/``;
* **a module node** -- one step of a module, listing the disease nodes that
  declare ``conforms_to: module#Node Name``. That link is a curator's statement
  that the disease node is an instance of the shared mechanism;
* **a disease node** -- one pathophysiology node of one disease.

Node names are free text and are never used to group: two disease nodes with
the same name stay two results. Ontology terms (GO, CL, CHEBI) are not results.

Only ``kb/disorders/`` supplies disease nodes. A module node that conforms to
another module, and comorbidity entries, are not listed.

The output is compact on purpose: ``app/data.js`` reached 18 MB and froze a
phone (#20893). Diseases and their nodes are written once in index tables and
a module node refers to its instances by position::

    window.mechanismData = {
      "scales":    ["", "MOLECULAR", ...],
      "diseases":  [[name, page_slug], ...],
      "nodes":     [[disease_index, node_name, scale_index, description, model_links(, anchor)], ...],
      "models":    [[group_index, model_name, owner(, anchor)], ...],
      "mechanisms": [{"id", "kind", "label", ..., "inst": [node_index, ...], "models": model_links}],
      "metrics":   {...}
    }

**Models.** An animal, experimental (in vitro) or computational model reaches a
node through ``modeled_mechanisms[].target``, in a disorder or in a module.
``model_links`` is ``[[model_index, relationship_index], ...]``; a model's
``owner`` is a disease index, or a module's file stem. Model systems that exist
only inside a proposed experiment have not been run and are left out.

``mechanisms`` holds the modules and module nodes; the page makes one result
per row of ``nodes``. A node's in-page anchor is written only when it differs
from what the page can derive from the node name, which is almost never.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

from dismech import kb_cache
from dismech.conformance import iter_conforms_to
from dismech.export.utils import slugify
from dismech.graph import animal_model_label
from dismech.model_links import iter_model_links
from dismech.repo_root import repo_root

#: Record kinds, in the order the page lists them.
KIND_MODULE = "module"
KIND_MODULE_NODE = "module_node"
KIND_DISEASE_NODE = "disease_node"
KINDS: tuple[str, ...] = (KIND_MODULE, KIND_MODULE_NODE, KIND_DISEASE_NODE)

#: Index 0 is "no scale recorded".
SCALES: tuple[str, ...] = ("", "MOLECULAR", "CELLULAR", "TISSUE", "ORGANISM")

#: Model section -> (group, anchor prefix on the rendered page). The groups are
#: listed in the order the page shows them.
MODEL_GROUPS: tuple[str, ...] = ("animal", "in_vitro", "computational")
MODEL_SECTIONS: dict[str, tuple[str, str]] = {
    "animal_models": ("animal", "animal-model"),
    "experimental_models": ("in_vitro", "experimental-model"),
    "computational_models": ("computational", "computational-model"),
}

#: Index 0 is "no relationship recorded".
RELATIONSHIPS: tuple[str, ...] = (
    "",
    "RECAPITULATES",
    "PARTIALLY_RECAPITULATES",
    "FAILS_TO_RECAPITULATE",
    "PERTURBS",
    "MEASURES",
    "RESCUES",
)

#: A card shows the opening of a description; the module page has all of it.
MAX_DESCRIPTION_CHARS = 360

#: There are far more disease nodes than module nodes, so each gets less.
MAX_NODE_DESCRIPTION_CHARS = 160

_ANCHOR_SLUG = re.compile(r"[^a-z0-9]+")


def anchor_slug(name: str) -> str:
    """The slug ``render._make_anchor_id`` puts after its prefix."""
    return _ANCHOR_SLUG.sub("-", str(name).casefold()).strip("-") or "item"


def browser_anchor_slug(name: str) -> str:
    """What the page derives from a node name without being told.

    JavaScript's ``toLowerCase`` and Python's ``casefold`` differ on a few
    characters; where they do, the exporter writes the anchor out explicitly.
    """
    return _ANCHOR_SLUG.sub("-", str(name).lower()).strip("-") or "item"


def clip(text: Any, limit: int = MAX_DESCRIPTION_CHARS) -> str:
    """One line of ``text``, cut at a word boundary with an ellipsis."""
    flat = " ".join(str(text or "").split())
    if len(flat) <= limit:
        return flat
    return flat[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def _index(values: tuple[str, ...], value: Any) -> int:
    """Position of ``value`` in a code table; unknown values read as index 0."""
    return values.index(value) if isinstance(value, str) and value in values else 0


def _entry_files(directory: Path) -> list[Path]:
    return [
        path
        for path in sorted(directory.glob("*.yaml"))
        if not path.name.endswith(".history.yaml")
    ]


def _nodes(entry: dict[str, Any]) -> list[dict[str, Any]]:
    items = entry.get("pathophysiology")
    if not isinstance(items, list):
        return []
    return [
        item
        for item in items
        if isinstance(item, dict) and str(item.get("name") or "").strip()
    ]


class MechanismsExporter:
    """Build the mechanism index from modules, collections and disorders."""

    def __init__(self) -> None:
        self.diseases: list[list[Any]] = []
        self.nodes: list[list[Any]] = []
        self.models: list[list[Any]] = []
        self.model_links_total = 0
        self.records: dict[str, dict[str, Any]] = {}
        self.unresolved_conforms_to = 0
        self._instances: dict[str, list[int]] = {}

    @staticmethod
    def load_entry(path: Path) -> dict[str, Any]:
        """Parsed entry, shared through :mod:`dismech.kb_cache` (read-only)."""
        document = kb_cache.load_document(path)
        return document if isinstance(document, dict) else {}

    # -- models ----------------------------------------------------------

    def add_models(
        self, entry: dict[str, Any], owner: int | str
    ) -> dict[str, list[list[int]]]:
        """Register an entry's models; return each node name's model links.

        A model is written only if one of its links names a pathophysiology
        node of the same entry, and each (model, node) pair is listed once.
        """
        node_names = {str(node["name"]).strip() for node in _nodes(entry)}
        registered: dict[tuple[str, int], int] = {}
        links: dict[str, list[list[int]]] = {}
        for site in iter_model_links(entry, include_proposed=False):
            target = str(site.link.get("target") or "").strip()
            if target not in node_names:
                continue
            group, _prefix = MODEL_SECTIONS[site.path_prefix]
            if group == "animal":
                name = animal_model_label(site.model)
            else:
                name = str(site.model.get("name") or "").strip()
            if not name:
                continue
            key = (site.path_prefix, site.model_index)
            if key not in registered:
                registered[key] = len(self.models)
                row: list[Any] = [MODEL_GROUPS.index(group), name, owner]
                anchor = anchor_slug(name)
                if anchor != browser_anchor_slug(name):
                    row.append(anchor)
                self.models.append(row)
            model_index = registered[key]
            node_links = links.setdefault(target, [])
            if any(existing[0] == model_index for existing in node_links):
                continue
            node_links.append(
                [model_index, _index(RELATIONSHIPS, site.link.get("relationship"))]
            )
            self.model_links_total += 1
        return links

    # -- modules ---------------------------------------------------------

    def add_collections(self, collection_files: list[Path]) -> dict[str, list[str]]:
        """Map each module stem to the names of the collections holding it."""
        membership: dict[str, list[str]] = {}
        for path in collection_files:
            collection = self.load_entry(path)
            name = str(collection.get("name") or path.stem)
            for member in collection.get("module_members") or []:
                stem = member.get("module") if isinstance(member, dict) else member
                if isinstance(stem, str) and stem.strip():
                    membership.setdefault(stem.strip(), []).append(name)
        return membership

    def add_modules(
        self, module_files: list[Path], membership: dict[str, list[str]]
    ) -> None:
        """One record per module and one per module node."""
        for path in module_files:
            module = self.load_entry(path)
            stem = path.stem
            module_name = str(module.get("name") or stem)
            categories = [
                str(value)
                for value in module.get("module_categories") or []
                if isinstance(value, str)
            ]
            collections = sorted(membership.get(stem, []))
            node_ids: list[str] = []
            model_links = self.add_models(module, stem)
            for node in _nodes(module):
                node_name = str(node["name"]).strip()
                node_id = f"{stem}#{node_name}"
                if node_id in self.records:
                    continue
                node_ids.append(node_id)
                record: dict[str, Any] = {
                    "id": node_id,
                    "kind": KIND_MODULE_NODE,
                    "label": node_name,
                    "module": stem,
                    "module_name": module_name,
                }
                description = clip(node.get("description"))
                if description:
                    record["desc"] = description
                scale = _index(SCALES, node.get("biological_scale"))
                if scale:
                    record["scale"] = scale
                if isinstance(node.get("node_class"), str):
                    record["node_class"] = node["node_class"]
                if categories:
                    record["cats"] = categories
                if collections:
                    record["colls"] = collections
                if model_links.get(node_name):
                    record["models"] = model_links[node_name]
                self.records[node_id] = record
                self._instances[node_id] = []

            record = {
                "id": stem,
                "kind": KIND_MODULE,
                "label": module_name,
                "module": stem,
                "nodes": node_ids,
            }
            description = clip(module.get("description"))
            if description:
                record["desc"] = description
            if categories:
                record["cats"] = categories
            if collections:
                record["colls"] = collections
            self.records[stem] = record

    # -- disorders -------------------------------------------------------

    def add_disorders(self, disorder_files: list[Path]) -> dict[str, int]:
        """List every disease node, and file it under the module nodes it names."""
        counts = {"diseases_total": 0, "nodes_total": 0, "nodes_with_module_node": 0}
        for path in disorder_files:
            entry = self.load_entry(path)
            name = str(entry.get("name") or "").strip()
            if not name:
                continue
            counts["diseases_total"] += 1
            nodes = _nodes(entry)
            if not nodes:
                continue
            disease_index = len(self.diseases)
            self.diseases.append([name, slugify(name)])
            model_links = self.add_models(entry, disease_index)
            for node in nodes:
                counts["nodes_total"] += 1
                node_name = str(node["name"]).strip()
                row: list[Any] = [
                    disease_index,
                    node_name,
                    _index(SCALES, node.get("biological_scale")),
                    clip(node.get("description"), MAX_NODE_DESCRIPTION_CHARS),
                    model_links.get(node_name, []),
                ]
                anchor = anchor_slug(node_name)
                if anchor != browser_anchor_slug(node_name):
                    row.append(anchor)
                node_index = len(self.nodes)
                self.nodes.append(row)

                module_refs = []
                for ref in iter_conforms_to(node):
                    if ref in self._instances:
                        module_refs.append(ref)
                    else:
                        self.unresolved_conforms_to += 1
                for ref in dict.fromkeys(module_refs):
                    self._instances[ref].append(node_index)
                counts["nodes_with_module_node"] += bool(module_refs)
        counts["diseases_indexed"] = len(self.diseases)
        return counts

    # -- output ----------------------------------------------------------

    def build(
        self,
        disorder_files: list[Path],
        module_files: list[Path],
        collection_files: list[Path],
    ) -> dict[str, Any]:
        """The whole payload the page loads."""
        self.add_modules(module_files, self.add_collections(collection_files))
        counts = self.add_disorders(disorder_files)

        mechanisms: list[dict[str, Any]] = []
        kind_counts = dict.fromkeys(KINDS, 0)
        order = {kind: position for position, kind in enumerate(KINDS)}
        for record in sorted(
            self.records.values(), key=lambda item: (order[item["kind"]], item["id"])
        ):
            if record["kind"] == KIND_MODULE_NODE:
                record["inst"] = self._instances.get(record["id"], [])
            kind_counts[record["kind"]] += 1
            mechanisms.append(record)
        kind_counts[KIND_DISEASE_NODE] = len(self.nodes)

        metrics: dict[str, Any] = dict(counts)
        metrics["unresolved_conforms_to"] = self.unresolved_conforms_to
        metrics["by_kind"] = kind_counts
        metrics["models_total"] = len(self.models)
        metrics["model_links_total"] = self.model_links_total
        return {
            "scales": list(SCALES),
            "model_groups": list(MODEL_GROUPS),
            "relationships": list(RELATIONSHIPS),
            "diseases": self.diseases,
            "nodes": self.nodes,
            "models": self.models,
            "mechanisms": mechanisms,
            "metrics": metrics,
        }

    def export_to_js(
        self,
        disorder_files: list[Path],
        module_files: list[Path],
        collection_files: list[Path],
        output_path: Path,
    ) -> dict[str, Any]:
        """Write ``data.js`` and return the payload's metrics."""
        payload = self.build(disorder_files, module_files, collection_files)
        body = json.dumps(payload, separators=(",", ":"), ensure_ascii=False)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(
            "// Generated by `just gen-mechanisms-data` - do not edit\n"
            f"window.mechanismData = {body};\n"
            "window.dispatchEvent(new Event('mechanismDataReady'));\n",
            encoding="utf-8",
        )
        return payload["metrics"]


def linked_pages(payload: dict[str, Any]) -> list[str]:
    """Every site page the payload links to, relative to the site root."""
    pages = {f"pages/disorders/{slug}.html" for _name, slug in payload["diseases"]}
    pages.update(
        f"pages/modules/{record['module']}.html"
        for record in payload["mechanisms"]
        if record.get("module")
    )
    return sorted(pages)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--kb", type=Path, default=None, help="kb/ directory")
    parser.add_argument(
        "--output", type=Path, default=None, help="data.js path to write"
    )
    args = parser.parse_args(argv)

    # One walk over the corpus, so the parsed-document cache is pure cost here.
    kb_cache.default_off()
    root = repo_root()
    kb_dir = args.kb or root / "kb"
    output = args.output or root / "app" / "mechanisms" / "data.js"

    metrics = MechanismsExporter().export_to_js(
        _entry_files(kb_dir / "disorders"),
        _entry_files(kb_dir / "modules"),
        _entry_files(kb_dir / "module_collections"),
        output,
    )
    print(f"Wrote {output} ({output.stat().st_size / 1e6:.1f} MB)")
    kinds = metrics["by_kind"]
    print(
        f"  {kinds[KIND_MODULE]} modules, {kinds[KIND_MODULE_NODE]} module nodes, "
        f"{kinds[KIND_DISEASE_NODE]} disease nodes from "
        f"{metrics['diseases_indexed']} of {metrics['diseases_total']} diseases"
    )
    print(
        f"  {metrics['nodes_with_module_node']} disease nodes conform to a module node"
    )
    print(
        f"  {metrics['models_total']} models with "
        f"{metrics['model_links_total']} links to nodes"
    )
    if metrics["unresolved_conforms_to"]:
        print(
            f"  {metrics['unresolved_conforms_to']} conforms_to references name "
            "no module node and were skipped"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
