"""Places where a disorder entry looks wrong or thin, found while scoring it.

The reviewed leads are in ``conf/fba_curation_leads.yaml``, whose header lists the
kinds. Each quotes a cached reference and says what the entry already has: a
prediction alone is never enough to question an entry. This module checks those
quotes, and makes the unreviewed tables a curator can start from.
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


PATTERN_NAME = re.compile("carbohydrate-deficient", re.IGNORECASE)


def rows_without_direction(entries: dict[str, dict]) -> list[dict[str, str]]:
    """``biochemical`` rows whose name gives a direction their ``presence`` does not.

    >>> rows_without_direction({"CAH": {"biochemical": [
    ...     {"name": "Elevated 17-hydroxyprogesterone"}, {"name": "Cortisol", "presence": "Low"}]}})
    [{'entry': 'CAH', 'biomarker': 'Elevated 17-hydroxyprogesterone', 'presence': '', 'name_says': 'INCREASED'}]

    A carbohydrate-deficient transferrin pattern is a shape, not a low amount.

    >>> rows_without_direction({"CDG": {"biochemical": [
    ...     {"name": "Carbohydrate-deficient transferrin profile", "presence": "ABNORMAL"}]}})
    []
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
        and (named := direction_of(PATTERN_NAME.sub("", row["name"])))
    ]


def quote_problems(root: Path, reviewed: list[dict[str, Any]]) -> list[str]:
    """Reviewed leads whose quote is not in the cached reference they cite."""
    problems = []
    for lead in reviewed:
        body = re.sub(r"\s+", " ", reference_body(root, lead["reference"]))
        if re.sub(r"\s+", " ", lead["quote"]) not in body:
            problems.append(f"{lead['entry']}: quote not found in {lead['reference']}")
    return problems
