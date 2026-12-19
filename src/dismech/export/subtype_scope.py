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
