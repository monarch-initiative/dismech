"""Places where a disorder entry looks wrong or thin, found through the models.

A prediction is never enough on its own to question an entry. Each kind of lead
needs something further from dismech's own material:

``MISSING_BIOMARKER``
    The lost reaction handles a metabolite, a model moves it, the entry has no
    biomarker row for it, and a paper the entry already cites reports the change.
``UNATTRIBUTED_GENE``
    An entry with several causal genes does not say which one a biomarker belongs
    to, and the models move it for some of those genes and not others.
``CHECK_DIRECTION``
    The recorded direction is the reverse of what losing the reaction does to its
    own substrate or product.

Leads are for a curator to read. None of them edits an entry.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from dismech.fba.gold_standard import direction_of
from dismech.fba.network import Network

REFERENCES = Path("references_cache")
#: A metabolite in more reactions than this is a cofactor or a common carrier.
COMMON_CARRIER = 60

# "Deficiency" is left out: next to a metabolite it names an enzyme's disease.
_RAISED = r"(?:elevat\w*|increase[sd]?|accumulat\w*|excess\w*|raised|high(?:er)?)"
_LOWERED = (
    r"(?:decrease[sd]?|reduced|reduction|low(?:er|ered)?|deplet\w*|absent|undetectable)"
)
#: How many words may stand between a metabolite and the word for its change.
NEARBY = 6
_SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z])")


def search_names(name: str) -> set[str]:
    """Spellings to look for in text: without D/L, and the acid beside its anion.

    >>> sorted(search_names("L-Argininosuccinate"))
    ['argininosuccinate', 'argininosuccinic acid']
    >>> sorted(search_names("Uracil"))
    ['uracil']
    """
    plain = re.sub(
        r"^(?:[DL]-|\(?[RS]\)?-|alpha-|beta-)+", "", name, flags=re.IGNORECASE
    )
    plain = re.sub(r"\s*\(.*?\)$", "", plain).strip().lower()
    names = {plain}
    if plain.endswith("ate"):
        names.add(f"{plain[:-3]}ic acid")
    return {n for n in names if len(n) > 4}


def sentences(body: str) -> list[str]:
    """A paper's sentences, without its headings and very long runs of text.

    >>> sentences("# A title. Uracil was high.\\n\\nIt fell later.")
    ['Uracil was high.', 'It fell later.']
    """
    found = _SENTENCE.split(re.sub(r"\s+", " ", body))
    return [s.strip() for s in found if len(s) < 500 and "#" not in s and "**" not in s]


def reports(sentence: str, names: Iterable[str], direction: str) -> bool:
    """Whether a sentence says one of these moved that way, with the words close by.

    >>> reports("Uracil was markedly elevated in urine.", ["uracil"], "INCREASED")
    True
    >>> reports("Dihydrouracil was elevated.", ["uracil"], "INCREASED")
    False
    >>> reports("Uracil fell and, after a long delay of several more weeks, serine was high.",
    ...         ["uracil"], "INCREASED")
    False
    >>> reports("Elevated aspartate aminotransferase was seen.", ["aspartate"], "INCREASED")
    False
    """
    text = sentence.lower()
    word = _RAISED if direction == "INCREASED" else _LOWERED
    gap = rf"\W+(?:[\w-]+\W+){{0,{NEARBY}}}?"
    for name in names:
        if name not in text:
            continue
        # A metabolite followed by an enzyme word is part of the enzyme's name.
        whole = rf"(?<![\w-]){re.escape(name)}(?![\w-])(?!\s+\w+ase\b)"
        if re.search(rf"{whole}{gap}{word}\b|\b{word}{gap}{whole}", text):
            return True
    return False


def cited_references(node: Any) -> set[str]:
    """Every ``reference`` cited anywhere in an entry.

    >>> sorted(cited_references({"a": [{"reference": "PMID:1"}], "b": {"reference": "PMID:2"}}))
    ['PMID:1', 'PMID:2']
    """
    if isinstance(node, dict):
        here = {node["reference"]} if isinstance(node.get("reference"), str) else set()
        return here.union(*(cited_references(v) for v in node.values()), set())
    if isinstance(node, list):
        return set().union(*(cited_references(v) for v in node), set())
    return set()


def reference_body(root: Path, reference: str) -> str:
    """The cached text of a reference, or nothing when it is not cached."""
    path = root / REFERENCES / f"{reference.replace(':', '_').replace('/', '_')}.md"
    return (
        path.read_text(encoding="utf-8").split("\n---\n", 1)[-1]
        if path.is_file()
        else ""
    )


def carriers(network: Network) -> set[str]:
    """Metabolites too widely used for a lost reaction to say anything about them."""
    count = Counter(
        base
        for reaction in network.reactions.values()
        for base in {m[:-2] for m in reaction["metabolites"]}
    )
    return {base for base, uses in count.items() if uses > COMMON_CARRIER}


def handled(
    network: Network, reactions: Iterable[str], skip: set[str]
) -> dict[str, str]:
    """Metabolites the lost reactions turn over, with the direction losing them implies.

    A substrate should build up and a product run short. A metabolite on both
    sides, or in a reaction that runs either way, implies nothing.

    >>> from dismech.fba.network import toy_document
    >>> handled(Network(toy_document()), ["AB"], set())
    {'A': 'INCREASED', 'B': 'DECREASED'}
    """
    implied: dict[str, set[str]] = {}
    for rid in reactions:
        if network.reactions[rid]["lower_bound"] < 0:
            continue
        net: Counter[str] = Counter()
        for metabolite, coefficient in network.reactions[rid]["metabolites"].items():
            net[metabolite[:-2]] += coefficient
        for base, coefficient in net.items():
            if base not in skip and abs(coefficient) > 1e-6:
                implied.setdefault(base, set()).add(
                    "DECREASED" if coefficient > 0 else "INCREASED"
                )
    return {
        base: ways.pop() for base, ways in sorted(implied.items()) if len(ways) == 1
    }


def rows_without_direction(entries: dict[str, dict]) -> list[dict[str, str]]:
    """``biochemical`` rows whose name gives a direction their ``presence`` does not.

    >>> rows_without_direction({"CAH": {"biochemical": [
    ...     {"name": "Elevated 17-hydroxyprogesterone"}, {"name": "Cortisol", "presence": "Low"}]}})
    [{'entry': 'CAH', 'biomarker': 'Elevated 17-hydroxyprogesterone', 'presence': '', 'name_says': 'INCREASED'}]
    """
    return [
        {
            "entry": stem,
            "biomarker": row["name"],
            "presence": str(row.get("presence") or ""),
            "name_says": named,
        }
        for stem, entry in sorted(entries.items())
        for row in entry.get("biochemical") or []
        if direction_of(row.get("presence")) is None
        and (named := direction_of(row["name"]))
    ]


def quote_problems(root: Path, reviewed: list[dict[str, Any]]) -> list[str]:
    """Reviewed leads whose quote is not in the cached reference they cite."""
    problems = []
    for lead in reviewed:
        body = re.sub(r"\s+", " ", reference_body(root, lead["reference"]))
        if re.sub(r"\s+", " ", lead["quote"]) not in body:
            problems.append(f"{lead['entry']}: quote not found in {lead['reference']}")
    return problems
