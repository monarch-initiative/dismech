"""Which subtypes a curated item is about, and what may be said of each one.

An item (a phenotype, gene, biomarker, ...) can be scoped to subtypes of its
entry with ``subtype: A``, with ``subtypes: [A, B]``, or with both. Every
exporter has to answer the same two questions about such an item, and they are
answered here so the exporters cannot drift apart:

* **Who is it about?** :func:`subtype_scopes` reads both slots.
* **Does its frequency still hold?** A frequency belongs to the group it was
  recorded for. One recorded for A and B together is not known for A alone
  (:func:`for_one_subtype`), and one recorded for A is not the frequency in the
  disease as a whole (:func:`for_whole_disease`).
"""

from __future__ import annotations

import re
from typing import Any

# Frequencies that hold for each member of a group when they hold for the group:
# "always" and "never".
_TRUE_OF_EVERY_MEMBER = frozenset({"OBLIGATE", "EXCLUDED", "HP:0040280", "HP:0040285"})


def _frequency_key(item: dict[str, Any]) -> str:
    value = str(item.get("frequency") or "").strip().upper()
    return value.replace("HP_", "HP:")


def subtype_scopes(item: dict[str, Any]) -> list[str]:
    """Subtype names ``item`` is scoped to, distinct and in the order given.

    Empty for an item about the disease as a whole.

    >>> subtype_scopes({"subtype": "A", "subtypes": ["B", "A"]})
    ['A', 'B']
    >>> subtype_scopes({})
    []
    """
    plural = item.get("subtypes") or []
    if isinstance(plural, str):
        plural = [plural]
    names = [item.get("subtype"), *plural]
    return list(dict.fromkeys(n for n in names if isinstance(n, str) and n))


def for_one_subtype(item: dict[str, Any]) -> dict[str, Any]:
    """``item`` as it may be stated of any one subtype it names.

    Unchanged when it names a single subtype. When it names several, the
    frequency goes, unless the ``frequency`` slot says always or never. So does
    the description, because some exporters read a percentage out of it and that
    percentage may describe only one of the subtypes.

    >>> for_one_subtype({"subtypes": ["A", "B"], "frequency": "FREQUENT"})
    {'subtypes': ['A', 'B']}
    >>> for_one_subtype({"subtypes": ["A"], "frequency": "FREQUENT"})["frequency"]
    'FREQUENT'
    """
    if len(subtype_scopes(item)) < 2:
        return item
    dropped = {"description"}
    if _frequency_key(item) not in _TRUE_OF_EVERY_MEMBER:
        dropped.add("frequency")
    return {k: v for k, v in item.items() if k not in dropped}


def for_whole_disease(item: dict[str, Any]) -> dict[str, Any] | None:
    """A subtype-scoped ``item`` as it may be stated of the whole disease.

    For an exporter that has nowhere to put the subtype. A feature of one
    subtype is a feature of some cases of the disease, so the item itself still
    holds, but its frequency does not: "68% of the behavioral variant" says
    nothing about 68% of Alzheimer disease, and "always" in one subtype is not
    always in the disease. ``None`` when the item says the feature is *absent*
    from the subtype, since without its frequency it would read as present.

    >>> for_whole_disease({"subtype": "A", "frequency": "OBLIGATE"})
    {'subtype': 'A'}
    >>> for_whole_disease({"subtype": "A", "frequency": "EXCLUDED"}) is None
    True
    """
    if not subtype_scopes(item):
        return item
    if _frequency_key(item) in {"EXCLUDED", "HP:0040285"}:
        return None
    return {k: v for k, v in item.items() if k not in {"frequency", "description"}}


# ---------------------------------------------------------------------------
# Subtype contexts (``phenotypes[].phenotype_contexts[].subtype``)
# ---------------------------------------------------------------------------
#
# A phenotype can sit once on the parent disease and say, in a context, how it
# shows in one subtype: "Ataxia, FREQUENT; in type A 3/8". The context is a
# claim that the subtype has the phenotype, with its own frequency and evidence.
# Unlike ``subtype:``, it does not take the phenotype away from the parent.

# Slots that narrow a context to a group *within* its subtype. A frequency
# measured in the men with subtype A is not the frequency in subtype A.
_STRATUM_SLOTS = ("sex", "age_range")

# A frequency that *starts* with a zero count or a zero percentage says the
# phenotype was not seen, whatever words follow ("0/5 confirmed", "0/12 (0%)").
_ZERO_COUNT = re.compile(r"^\s*0+\s*/\s*\d+(?!\d)")
_ZERO_PERCENT = re.compile(r"^\s*0+(?:\.0+)?\s*%")


def _context_gene_ids(context: dict[str, Any]) -> set[str]:
    genetic = context.get("genetic_context")
    if not isinstance(genetic, dict):
        return set()
    genes = list(genetic.get("genes") or [])
    if genetic.get("gene"):
        genes.append(genetic["gene"])
    return {
        g["term"]["id"]
        for g in genes
        if isinstance(g, dict) and isinstance(g.get("term"), dict) and g["term"].get("id")
    }


def context_is_absent(context: dict[str, Any]) -> bool:
    """True when the context says the subtype does *not* have the phenotype.

    ``EXCLUDED``, ``HP:0040285``, and a frequency starting with a zero count or
    a zero percentage (``0/5``, ``0/5 confirmed``, ``0%``) all say so.

    >>> frequencies = ("EXCLUDED", "0/5", "0/5 confirmed", "0%", "3/8", "0.5%", "10/12", None)
    >>> [context_is_absent({"frequency": f}) for f in frequencies]
    [True, True, True, True, False, False, False, False]
    """
    if _frequency_key(context) in {"EXCLUDED", "HP:0040285"}:
        return True
    text = str(context.get("frequency") or "")
    return bool(_ZERO_COUNT.match(text) or _ZERO_PERCENT.match(text))


def context_frequency_holds(context: dict[str, Any], subtype_genes: set[str]) -> bool:
    """Whether the context's frequency is a frequency in its subtype as a whole.

    It is not when the context is also limited by sex or age, or names a gene
    the subtype is not defined by (``subtype_genes``, from ``has_subtypes[].genes``).
    A gene context that repeats the subtype's own gene, which is the usual case,
    and a ``population`` naming the cohort, leave the frequency standing.

    >>> context_frequency_holds({"sex": "MALE"}, set())
    False
    >>> ctx = {"genetic_context": {"gene": {"term": {"id": "hgnc:1"}}}}
    >>> context_frequency_holds(ctx, {"hgnc:1"}), context_frequency_holds(ctx, {"hgnc:2"})
    (True, False)
    """
    if any(context.get(slot) for slot in _STRATUM_SLOTS):
        return False
    genes = _context_gene_ids(context)
    return not (genes and subtype_genes and not genes <= subtype_genes)


def subtype_contexts(phenotype: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    """The phenotype's contexts that name a subtype, grouped by subtype name.

    >>> subtype_contexts({"phenotype_contexts": [{"subtype": "A"}, {"sex": "MALE"}]})
    {'A': [{'subtype': 'A'}]}
    """
    out: dict[str, list[dict[str, Any]]] = {}
    for context in phenotype.get("phenotype_contexts") or []:
        if isinstance(context, dict) and isinstance(context.get("subtype"), str):
            out.setdefault(context["subtype"], []).append(context)
    return out


def context_frequency(
    contexts: list[dict[str, Any]], subtype_genes: set[str]
) -> str | None:
    """The one frequency the contexts give for their subtype, or ``None``.

    Only contexts whose frequency holds for the whole subtype
    (:func:`context_frequency_holds`) count. When they disagree (two studies,
    "3/8" and "8/8"), none is chosen: picking one would hide the other.

    >>> context_frequency([{"frequency": "3/8"}], set())
    '3/8'
    >>> context_frequency([{"frequency": "3/8"}, {"frequency": "8/8"}], set()) is None
    True
    >>> context_frequency([{"frequency": "FREQUENT", "sex": "MALE"}], set()) is None
    True
    """
    values = {
        str(c["frequency"]).strip()
        for c in contexts
        if c.get("frequency") and context_frequency_holds(c, subtype_genes)
    }
    return values.pop() if len(values) == 1 else None
