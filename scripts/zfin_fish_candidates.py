#!/usr/bin/env python3
"""Find the ZFIN fish records that could be a dismech zebrafish animal model.

`animal_models[].model_mappings` names the model organism database record for
the same model (#15395). For zebrafish that is a **fish** -- `ZFIN:ZDB-FISH-...`
-- and the Monarch KG holds roughly 56,000 of them. Searching that haystack by
gene alone returns the whole allelic series of a locus, so the gene is not
enough to pick one.

The constraint that is enough is the **publication**. ZFIN records which fish a
paper used, so restricting candidates to the fish ZFIN attributes to the paper
the dismech model already cites usually leaves one to three records, which a
curator can then read against the model's recorded allele.

    just zfin-fish-candidates --pmid 28681861
    just zfin-fish-candidates --gene mymk
    just zfin-fish-candidates --pmid 28681861 --gene mymk      # the usual call

This reports candidates. It never decides a mapping and never writes to `kb/`:
a fish that shares a gene and a paper can still be the wrong arm of the
experiment (a knockdown where the model is an overexpression), which only
reading the record settles. See CLAUDE.md, "Animal Models in Model Organism
Databases".

Needs the ZFIN tables pinned in data/zfin/MANIFEST.yaml: `just zfin-refresh`.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from dismech.repo_root import repo_root

DATA = "data/zfin"

# ZFIN ships headerless, tab-separated tables. Column positions, read off the
# files themselves; a short row is skipped rather than guessed at.
FISH_PUB = "fishPub.txt"                       # pub id, PMID, fish id
PUB_PMID = "pub_to_pubmed_id_translation.txt"  # pub id, PMID
COMPONENTS = "fish_components_fish.txt"        # fish id, fish name, gene id, gene symbol, alt id, allele, ...
ALIASES = "aliases.txt"                        # record id, current name, current symbol, alias, SO term
MORPHOLINOS = "Morpholinos.txt"                # gene id, SO, gene symbol, MO id, SO, MO name, sequence, pubs, note
CRISPRS = "CRISPR.txt"                         # gene id, SO, gene symbol, crispr id, ...
FEATURES = "features.txt"                      # alt id, SO, abbreviation, name, allele type, mutagen, mutagee, ...

REQUIRED = (FISH_PUB, PUB_PMID, COMPONENTS, ALIASES, MORPHOLINOS, CRISPRS, FEATURES)


@dataclass
class Fish:
    fish_id: str
    name: str = ""
    genes: set[str] = field(default_factory=set)
    symbols: set[str] = field(default_factory=set)
    alleles: set[str] = field(default_factory=set)

    @property
    def curie(self) -> str:
        return f"ZFIN:{self.fish_id}"


def _rows(path: Path):
    """Yield the rows of a ZFIN table, skipping blanks and comment lines."""
    with path.open(encoding="utf-8", errors="replace", newline="") as handle:
        for row in csv.reader(handle, delimiter="\t", quoting=csv.QUOTE_NONE):
            if row and row[0] and not row[0].startswith("#"):
                yield row


def _missing(base: Path) -> list[str]:
    return [name for name in REQUIRED if not (base / name).exists()]


def load_pmid_to_fish(base: Path) -> dict[str, set[str]]:
    """PMID -> the fish ZFIN attributes to that publication.

    `fishPub.txt` carries the PMID in its own second column, but leaves it
    empty for a publication PubMed does not index; `pub_to_pubmed_id_
    translation.txt` fills some of those in, so both are consulted. A fish
    whose only publication has no PMID is unreachable by this route -- that is
    a real gap, not a bug, and it is why `--gene` exists as a fallback.
    """
    translation: dict[str, str] = {}
    for row in _rows(base / PUB_PMID):
        if len(row) >= 2 and row[1].strip():
            translation[row[0]] = row[1].strip()

    out: dict[str, set[str]] = defaultdict(set)
    for row in _rows(base / FISH_PUB):
        if len(row) < 3:
            continue
        pub, pmid, fish = row[0], row[1].strip(), row[2]
        if not pmid:
            pmid = translation.get(pub, "")
        if pmid and fish.startswith("ZDB-FISH-"):
            out[pmid].add(fish)
    return out


def load_fish(base: Path) -> dict[str, Fish]:
    """Every fish record, with the genes and alleles it is built from."""
    out: dict[str, Fish] = {}
    for row in _rows(base / COMPONENTS):
        if len(row) < 2 or not row[0].startswith("ZDB-FISH-"):
            continue
        fish = out.setdefault(row[0], Fish(row[0]))
        if row[1]:
            fish.name = row[1]
        if len(row) > 2 and row[2].startswith("ZDB-GENE-"):
            fish.genes.add(row[2])
        if len(row) > 3 and row[3]:
            fish.symbols.add(row[3])
        if len(row) > 5 and row[5]:
            fish.alleles.add(row[5])
    return out


def resolve_symbol(base: Path, symbol: str) -> tuple[set[str], list[str]]:
    """Gene IDs for a symbol, following ZFIN's renames.

    ZFIN renames genes and keeps the old symbol only as an alias, so a symbol
    straight out of a paper often resolves to nothing by current name --
    `fam65b` is now `ripor2`, `bbs3` is `arl6`, `ankrd26` is `aard`. Missing
    this reads as "ZFIN has no such gene" when the record is there under
    another name, so the alias table is consulted for every lookup, not only
    on a miss.
    """
    wanted = symbol.casefold()
    ids: set[str] = set()
    notes: list[str] = []

    for row in _rows(base / COMPONENTS):
        if len(row) > 3 and row[3].casefold() == wanted and row[2].startswith("ZDB-GENE-"):
            ids.add(row[2])

    # The reagent tables carry the gene symbol too, and they are the only place
    # a gene appears when ZFIN has curated its morpholinos or guides but has not
    # yet built a fish from them. Without this the reagent-lag case -- the one
    # worth explaining -- reports "no such gene" instead of "no fish yet".
    for name in (MORPHOLINOS, CRISPRS):
        path = base / name
        if not path.exists():
            continue
        for row in _rows(path):
            if len(row) > 2 and row[2].casefold() == wanted and row[0].startswith("ZDB-GENE-"):
                ids.add(row[0])

    for row in _rows(base / ALIASES):
        if len(row) < 4 or not row[0].startswith("ZDB-GENE-"):
            continue
        if row[3].casefold() == wanted:
            ids.add(row[0])
            current = row[2] or row[1]
            if current and current.casefold() != wanted:
                notes.append(f"{symbol} is an alias; ZFIN's current symbol is {current} ({row[0]})")
    return ids, sorted(set(notes))


def load_allele_detail(base: Path) -> dict[str, tuple[str, str]]:
    """Allele abbreviation -> (allele type, mutagen), from `features.txt`.

    What a candidate's allele *is* decides whether it is the model's allele: a
    point mutation and a small deletion of the same locus are different records
    and often different papers' fish. ZFIN keeps that in the feature record
    rather than in the fish, so the fish name alone (`dkc1<sup>elu3/elu3</sup>`)
    does not say it.
    """
    out: dict[str, tuple[str, str]] = {}
    for row in _rows(base / FEATURES):
        if len(row) < 6 or not row[0].startswith("ZDB-ALT-"):
            continue
        detail = (row[4].strip(), row[5].strip())
        for key in (row[2].strip(), row[3].strip()):
            if key:
                out.setdefault(key, detail)
    return out


def load_allele_aliases(base: Path) -> dict[str, list[str]]:
    """Allele abbreviation -> the former names ZFIN keeps for it.

    The same rename problem `resolve_symbol` handles for genes applies to
    alleles, and it bites here rather than at lookup time: the dkc1 paper names
    its allele `elu8`, ZFIN registers that record as `elu3`, so the candidate
    reads as a different allele than the model's until the alias is shown
    beside it.
    """
    out: dict[str, list[str]] = defaultdict(list)
    current: dict[str, str] = {}
    aliases: list[tuple[str, str]] = []
    for row in _rows(base / ALIASES):
        if len(row) < 4 or not row[0].startswith("ZDB-ALT-"):
            continue
        name = (row[2] or row[1]).strip()
        if name:
            current[row[0]] = name
        if row[3].strip():
            aliases.append((row[0], row[3].strip()))
    for alt_id, alias in aliases:
        name = current.get(alt_id)
        if name and alias != name:
            out[name].append(alias)
    return {k: sorted(set(v)) for k, v in out.items()}


def describe_allele(allele: str, detail: dict[str, tuple[str, str]],
                    aliases: dict[str, list[str]]) -> str:
    """`elu3 (Allele with one small deletion, CRISPR; formerly elu8)`."""
    parts = []
    kind, mutagen = detail.get(allele, ("", ""))
    # ZFIN writes "Unknown" and "not specified" where it has no answer, so
    # printing them would read as a fact about the allele.
    facts = [f for f in (kind, mutagen) if f and f.lower() not in {"unknown", "not specified"}]
    if facts:
        parts.append(", ".join(facts))
    former = aliases.get(allele)
    if former:
        parts.append("formerly " + ", ".join(former))
    return f"{allele} ({'; '.join(parts)})" if parts else allele


def load_reagents(base: Path) -> dict[str, list[str]]:
    """Gene ID -> morpholinos and CRISPRs ZFIN has curated for it.

    A curated reagent is **not** a fish record. ZFIN loads morpholinos and
    CRISPR guides well ahead of the fish they were injected into, so a gene can
    have seven guides from the model's own paper and still no fish to map to.
    Reporting the reagents alongside tells a curator that the absence is ZFIN
    curation lag rather than the wrong gene.
    """
    out: dict[str, list[str]] = defaultdict(list)
    for name, kind in ((MORPHOLINOS, "MO"), (CRISPRS, "CRISPR")):
        path = base / name
        if not path.exists():
            continue
        for row in _rows(path):
            if len(row) > 5 and row[0].startswith("ZDB-GENE-"):
                out[row[0]].append(f"{kind} {row[5]}")
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pmid", help="restrict to fish ZFIN attributes to this publication")
    parser.add_argument("--gene", help="restrict to fish carrying this gene (symbol or ZDB-GENE id)")
    parser.add_argument("--format", choices=("text", "tsv"), default="text")
    parser.add_argument("--data-dir", default=None, help=f"defaults to {DATA}/ in the repo")
    args = parser.parse_args()

    if not args.pmid and not args.gene:
        parser.error("give --pmid, --gene, or both (both is the useful call)")

    base = Path(args.data_dir) if args.data_dir else repo_root() / DATA
    missing = _missing(base)
    if missing:
        print(f"ZFIN tables missing from {base}: {', '.join(missing)}", file=sys.stderr)
        print("Run `just zfin-refresh` first.", file=sys.stderr)
        return 2

    fish = load_fish(base)
    selected: set[str] | None = None
    notes: list[str] = []

    if args.pmid:
        pmid = args.pmid.removeprefix("PMID:").strip()
        by_pmid = load_pmid_to_fish(base)
        selected = set(by_pmid.get(pmid, ()))
        if not selected:
            notes.append(f"ZFIN attributes no fish to PMID:{pmid}. "
                         "Either it has curated the paper's reagents but not its fish, "
                         "or the paper is not in ZFIN.")

    gene_ids: set[str] = set()
    if args.gene:
        if args.gene.startswith(("ZDB-GENE-", "ZFIN:ZDB-GENE-")):
            gene_ids = {args.gene.removeprefix("ZFIN:")}
        else:
            gene_ids, alias_notes = resolve_symbol(base, args.gene)
            notes.extend(alias_notes)
            if not gene_ids:
                notes.append(f"No ZFIN gene matches '{args.gene}', by current symbol or alias.")
        matching = {fid for fid, rec in fish.items() if rec.genes & gene_ids}
        selected = matching if selected is None else (selected & matching)

    records = sorted((fish[f] for f in sorted(selected or ())
                      if f in fish), key=lambda r: r.fish_id)

    detail = load_allele_detail(base) if records else {}
    allele_aliases = load_allele_aliases(base) if records else {}

    if args.format == "tsv":
        print("curie\tname\tgenes\talleles\tallele_type\tmutagen\tformer_allele_names")
        for rec in records:
            alleles = sorted(rec.alleles)
            kinds = [detail.get(a, ("", ""))[0] for a in alleles]
            mutagens = [detail.get(a, ("", ""))[1] for a in alleles]
            former = [n for a in alleles for n in allele_aliases.get(a, ())]
            print(f"{rec.curie}\t{rec.name}\t{','.join(sorted(rec.symbols))}\t{','.join(alleles)}\t"
                  f"{','.join(kinds)}\t{','.join(mutagens)}\t{','.join(former)}")
    else:
        if records:
            print(f"{len(records)} candidate fish record(s):\n")
            for rec in records:
                print(f"  {rec.curie}")
                print(f"    name    : {rec.name}")
                if rec.symbols:
                    print(f"    genes   : {', '.join(sorted(rec.symbols))}")
                if rec.alleles:
                    described = [describe_allele(a, detail, allele_aliases)
                                 for a in sorted(rec.alleles)]
                    print(f"    alleles : {'; '.join(described)}")
                print()
        else:
            print("No candidate fish record.\n")
            if gene_ids:
                reagents = load_reagents(base)
                curated = [r for gid in sorted(gene_ids) for r in reagents.get(gid, ())]
                if curated:
                    print(f"  ZFIN has curated {len(curated)} reagent(s) for this gene but no fish record:")
                    for item in curated[:12]:
                        print(f"    {item}")
                    print("  That is ZFIN curation lag, not a wrong gene. Revisit after a future load.\n")

    for note in notes:
        print(f"note: {note}")

    print("A candidate is a lead, not a mapping. Confirm the allele and the direction of "
          "the perturbation against the record before writing one.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
