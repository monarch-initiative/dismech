#!/usr/bin/env python3
"""Check ``animal_models[].allele_terms`` and ``repository_stocks`` against committed caches.

What the slots hold
-------------------
``allele_terms`` names the alleles a model carries by their model organism
database record (MGI allele, ZFIN ``ZDB-ALT-``, RGD allele). ``repository_stocks``
names the repository stocks that distribute the model (``MMRRC:000209-UNC``,
``JAX:017343``), as listed in the International Mouse Strain Resource (IMSR).

Why ``validate-terms`` cannot check them
----------------------------------------
No OAK adapter serves either record type, so a fabricated label passes the term
validator. MGI and RGD use one ID space for genes, alleles and genotypes:
``MGI:1194504`` is the Kcnj10 *gene*, ``MGI:2182467`` the ``Kcnj10<tm1Lst>``
*allele*, and the schema's id pattern accepts both. So this check reads each
allele record's **type** as well as its label.

The caches
----------
``cache/mod_models/alleles.csv`` has the same columns as Kevin Schaper's
genotype cache (``check_model_mappings.py``) and is filled the same way, from
the Monarch KG entity API; the label normalization is the same function.

``cache/mod_models/repository_stocks.csv`` has one row per stock:
``stock,provider,designation,alleles,states,retrieved_at``, where ``alleles`` is
a ``;``-joined list of the MGI/ZFIN/RGD allele IDs IMSR lists for the stock.
IMSR answers a query by allele ID with every stock, in every repository, that
carries the allele, so ``--resolve`` fetches stocks through the model's own
``allele_terms``. That is why a stock needs an allele term next to it.

Never hand-edit a row in either cache; delete it and re-run ``--resolve``.

Findings (every one exits 1)
----------------------------
``UNCACHED``             an allele record is not in the cache; run with ``--resolve``.
``UNKNOWN_RECORD``       the API does not know the allele identifier.
``NOT_AN_ALLELE``        the record is not a ``biolink:SequenceVariant`` (a gene or genotype ID).
``LABEL_MISMATCH``       ``term.label`` is not the normalized allele symbol.
``ALLELE_GENE_MISMATCH`` the allele's gene symbol is not among the model's MOD ``genes`` labels.
``DUPLICATE``            one model lists the same allele or stock twice.
``STOCK_WITHOUT_ALLELE`` a model lists a stock but no allele term to check it through.
``STOCK_UNCACHED``       the stock is not in the stock cache; run with ``--resolve``.
``STOCK_ALLELE_MISMATCH`` IMSR does not list any of the model's alleles for the stock.

Usage
-----
    python scripts/check_model_alleles.py                 # gate, offline
    python scripts/check_model_alleles.py kb/disorders/EAST_Syndrome.yaml
    python scripts/check_model_alleles.py --resolve       # fetch uncached records
"""

from __future__ import annotations

import argparse
import csv
import html
import json
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from check_model_mappings import (
    CACHE_FIELDS,
    PATTERNS,
    fetch_record,
    load_cache,
    write_cache,
)

from dismech import kb_cache
from dismech.yaml_io import safe_load

ALLELE_CACHE = ROOT / "cache" / "mod_models" / "alleles.csv"
STOCK_CACHE = ROOT / "cache" / "mod_models" / "repository_stocks.csv"
STOCK_FIELDS = ("stock", "provider", "designation", "alleles", "states", "retrieved_at")
ALLELE_CATEGORY = "biolink:SequenceVariant"
IMSR = "https://www.findmice.org/report.json"
MOD_GENE_PREFIXES = ("MGI:", "ZFIN:", "RGD:")

_ALLELE_LINK = re.compile(r"/allele/((?:MGI|RGD):\d+|ZFIN:ZDB-ALT-[\d-]+)")
_STATE = re.compile(r'class="state ([^"]+)"')
_TAG = re.compile(r"<[^>]+>")


class Finding:
    __slots__ = ("detail", "kind", "location", "path")

    def __init__(self, path: Path, location: str, kind: str, detail: str) -> None:
        self.path = path
        self.location = location
        self.kind = kind
        self.detail = detail


# ---------------------------------------------------------------- stock cache
def load_stocks(path: Path = STOCK_CACHE) -> dict[str, dict[str, str]]:
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        return {row["stock"]: row for row in csv.DictReader(handle)}


def write_stocks(rows: dict[str, dict[str, str]], path: Path = STOCK_CACHE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=STOCK_FIELDS, lineterminator="\n")
        writer.writeheader()
        for stock in sorted(rows):
            writer.writerow({f: rows[stock].get(f, "") for f in STOCK_FIELDS})


def fetch_stocks_for_allele(allele: str) -> list[dict[str, str]]:
    """Every IMSR stock, in any repository, that carries ``allele``."""
    query = urllib.parse.urlencode({"query": allele, "results": 500, "startIndex": 0})
    req = urllib.request.Request(f"{IMSR}?{query}", headers={"User-Agent": "dismech"})
    with urllib.request.urlopen(req, timeout=120) as response:
        rows = json.load(response)["report"]["summaryRows"]
    now = datetime.now().isoformat()
    out = []
    for r in rows:
        alleles = sorted(set(_ALLELE_LINK.findall(r.get("alleles", ""))))
        if allele not in alleles:
            continue  # IMSR's text search can match more loosely than the ID
        out.append(
            {
                "stock": r["strainId"],
                "provider": r.get("provider", ""),
                "designation": html.unescape(
                    _TAG.sub("", r.get("designation", ""))
                ).strip(),
                "alleles": ";".join(alleles),
                "states": ";".join(sorted(set(_STATE.findall(r.get("states", ""))))),
                "retrieved_at": now,
            }
        )
    return out


# ---------------------------------------------------------------- walking
def iter_models(data: object):
    """(location label, model) for every animal model carrying either slot."""
    if not isinstance(data, dict):
        return
    for i, model in enumerate(data.get("animal_models") or []):
        if isinstance(model, dict) and (
            model.get("allele_terms") or model.get("repository_stocks")
        ):
            label = model.get("name") or model.get("genotype") or f"[{i}]"
            yield f"animal_models[{i}] ({label})", model


def _allele_ids(model: dict) -> list[str]:
    return [
        (a.get("term") or {}).get("id")
        for a in model.get("allele_terms") or []
        if isinstance(a, dict) and (a.get("term") or {}).get("id")
    ]


def _mod_gene_labels(model: dict) -> set[str]:
    out = set()
    for g in model.get("genes") or []:
        term = (g or {}).get("term") or {}
        if str(term.get("id", "")).startswith(MOD_GENE_PREFIXES) and term.get("label"):
            out.add(term["label"])
    return out


def allele_gene_symbol(label: str) -> str | None:
    """``Kcnj10<tm1Lst>`` -> ``Kcnj10``; None for transgenes and bare symbols."""
    if label.startswith("Tg(") or "<" not in label:
        return None
    return label.split("<", 1)[0] or None


# ---------------------------------------------------------------- checking
def check_document(path, data, alleles, stocks) -> list[Finding]:
    findings: list[Finding] = []
    for location, model in iter_models(data):
        seen: set[str] = set()
        gene_labels = _mod_gene_labels(model)
        for j, item in enumerate(model.get("allele_terms") or []):
            term = (item or {}).get("term") or {}
            curie = term.get("id")
            loc = f"{location}.allele_terms[{j}]"
            if not curie:
                continue  # a missing term is linkml-validate's job
            if curie in seen:
                findings.append(Finding(path, loc, "DUPLICATE", curie))
            seen.add(curie)
            row = alleles.get(curie)
            if row is None:
                findings.append(
                    Finding(path, loc, "UNCACHED", f"{curie}; run with --resolve")
                )
                continue
            if not row.get("category"):
                findings.append(Finding(path, loc, "UNKNOWN_RECORD", curie))
                continue
            if row["category"] != ALLELE_CATEGORY:
                findings.append(
                    Finding(
                        path,
                        loc,
                        "NOT_AN_ALLELE",
                        f"{curie} is {row['category']} ({row['label']})",
                    )
                )
                continue
            if term.get("label") != row["label"]:
                findings.append(
                    Finding(
                        path,
                        loc,
                        "LABEL_MISMATCH",
                        f"{curie}: {term.get('label')!r} != {row['label']!r}",
                    )
                )
            symbol = allele_gene_symbol(row["label"])
            if symbol and gene_labels and symbol not in gene_labels:
                findings.append(
                    Finding(
                        path,
                        loc,
                        "ALLELE_GENE_MISMATCH",
                        f"{row['label']} is an allele of {symbol}; model genes are {sorted(gene_labels)}",
                    )
                )

        model_alleles = set(_allele_ids(model))
        for j, stock in enumerate(model.get("repository_stocks") or []):
            loc = f"{location}.repository_stocks[{j}]"
            if stock in seen:
                findings.append(Finding(path, loc, "DUPLICATE", stock))
            seen.add(stock)
            if not model_alleles:
                findings.append(Finding(path, loc, "STOCK_WITHOUT_ALLELE", stock))
                continue
            row = stocks.get(stock)
            if row is None:
                findings.append(
                    Finding(path, loc, "STOCK_UNCACHED", f"{stock}; run with --resolve")
                )
                continue
            carried = set(filter(None, row.get("alleles", "").split(";")))
            if not carried & model_alleles:
                findings.append(
                    Finding(
                        path,
                        loc,
                        "STOCK_ALLELE_MISMATCH",
                        f"IMSR lists {stock} with {sorted(carried) or 'no alleles'}, "
                        f"none of {sorted(model_alleles)}",
                    )
                )
    return findings


def _display(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def _load_documents(paths: list[Path] | None) -> list[tuple[Path, object]]:
    explicit = {p.resolve() for p in paths} if paths else set()
    seen: dict[Path, None] = {}
    for pattern in PATTERNS:
        for candidate in sorted(ROOT.glob(pattern)):
            seen.setdefault(candidate, None)
    files = [f for f in seen if not explicit or f.resolve() in explicit]
    documents = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        if "allele_terms" not in text and "repository_stocks" not in text:
            continue
        try:
            documents.append((path, safe_load(text)))
        except Exception as exc:  # malformed YAML is check-duplicate-keys' job
            print(f"{_display(path)}: could not parse ({exc})", file=sys.stderr)
    return documents


def resolve_uncached(documents, alleles, stocks) -> tuple[int, int]:
    """Fetch uncached allele records, then the IMSR stocks for every allele whose
    model lists an uncached stock. Returns (alleles added, stocks added)."""
    wanted = sorted(
        {c for _, d in documents for _, m in iter_models(d) for c in _allele_ids(m)}
        - set(alleles)
    )
    for curie in wanted:
        row = fetch_record(curie)
        if row is None:
            row = dict.fromkeys(CACHE_FIELDS, "")
            row.update(curie=curie, retrieved_at=datetime.now().isoformat())
        alleles[curie] = row
    if wanted:
        write_cache(alleles, ALLELE_CACHE)

    n_before = len(stocks)
    queried: set[str] = set()
    for _, data in documents:
        for _, model in iter_models(data):
            if not any(s not in stocks for s in model.get("repository_stocks") or []):
                continue
            for curie in _allele_ids(model):
                if curie in queried:
                    continue
                queried.add(curie)
                for row in fetch_stocks_for_allele(curie):
                    stocks[row["stock"]] = row
    if len(stocks) != n_before:
        write_stocks(stocks)
    return len(wanted), len(stocks) - n_before


def scan_repo(paths=None, alleles=None, stocks=None) -> list[Finding]:
    alleles = load_cache(ALLELE_CACHE) if alleles is None else alleles
    stocks = load_stocks() if stocks is None else stocks
    findings: list[Finding] = []
    for path, data in _load_documents(paths):
        findings.extend(check_document(path, data, alleles, stocks))
    return findings


def main() -> int:
    kb_cache.default_off()
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("paths", nargs="*", type=Path)
    parser.add_argument(
        "--resolve",
        action="store_true",
        help="fetch uncached alleles (Monarch) and stocks (IMSR)",
    )
    args = parser.parse_args()

    alleles = load_cache(ALLELE_CACHE)
    stocks = load_stocks()
    documents = _load_documents(args.paths or None)
    if args.resolve:
        a, s = resolve_uncached(documents, alleles, stocks)
        print(f"added {a} allele record(s) and {s} stock record(s)")

    findings: list[Finding] = []
    n_alleles = n_stocks = 0
    for path, data in documents:
        for _, model in iter_models(data):
            n_alleles += len(model.get("allele_terms") or [])
            n_stocks += len(model.get("repository_stocks") or [])
        findings.extend(check_document(path, data, alleles, stocks))
    for f in findings:
        print(f"{_display(f.path)}: {f.location}: {f.kind}: {f.detail}")
    print(
        f"{n_alleles} allele term(s), {n_stocks} repository stock(s) in {len(documents)} file(s); "
        f"{len(findings)} finding(s)"
    )
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
