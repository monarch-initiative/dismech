#!/usr/bin/env python3
"""Which entries cite animal evidence that no model record accounts for.

Step 2 of dismech#22095. 1,227 entries carry `MODEL_ORGANISM` evidence and
declare no `animal_models` at all, so the animal sits in the entry only inside
evidence snippets: no mechanism node knows it exists, and none of the model
checks has anything to look at. Netherton syndrome's Spink5 conditional
knock-out (#22101) was one of them.

The raw count is not a defect count, and this report exists to be read rather
than cleared. It puts three cases together that have different right outcomes:

  1. The paper is a model of this disease and the entry has a node it bears
     on. Promote it to `animal_models` with a `modeled_mechanisms` link.
  2. The paper used an animal to study something that is not a model of this
     disease -- a drug's biochemistry, a general cell-biological mechanism.
     Leave it as evidence. #14255 names two of these in Bipolar Disorder.
  3. The grading is itself wrong: a background sentence about human biology,
     quoted from an animal paper. Fix the grading, or add
     `quote_role: BACKGROUND`, and add no model.

**Nothing here decides which case a reference is in**, because nothing
available to a script can. So this is report-only and exits 0, for the reason
`just list-disconnected-phenotypes` is: a model record added to clear a report
is worse than no model record. `--sample` draws the hand-read worklist that
dismech#22095 step 2 asks for, and the three cases are a curator's to assign.

**Species is read from the cited paper, not guessed from the entry.** An
evidence item cannot say which organism produced it (dismech#13120), so the
only signal is the animal MeSH descriptors on the cached reference, which is
why a reference with no cached record, or one PubMed has not indexed, is
reported as carrying no species signal rather than as having none. Descriptors
are mapped to a clade through `model_taxon_census.classify`, which owns that
mapping -- a second normaliser here could disagree with it.

**A reference a model record already cites is not in the worklist.** That is
what separates "the mouse is in the entry but only as a quote" from "the mouse
is curated and this is a second citation of its paper".

Usage:
    animal_evidence_without_model.py
    animal_evidence_without_model.py --format tsv --out worklist.tsv
    animal_evidence_without_model.py --sample 20
    animal_evidence_without_model.py kb/disorders/Netherton_Syndrome.yaml

Needs PyYAML; run it with uv from the repo root.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import sys
from collections import Counter
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from model_taxon_census import classify as clade_of

from dismech import kb_cache
from dismech.frontmatter import split_frontmatter
from dismech.kb_cache import load_document
from dismech.model_links import MODEL_SECTIONS
from dismech.reference_snippet_audit import CachedReferenceIndex
from dismech.yaml_io import safe_load

SCAN_DIR = ROOT / "kb"
CACHE_DIR = ROOT / "references_cache"

#: The file kinds the census covers, in the order the issue reports them.
SCAN_KINDS = ("disorders", "modules", "comorbidities")

#: The grade that marks an evidence item as describing animal work. It is
#: coarse -- it cannot name the organism, the strain or the genotype
#: (dismech#13120) -- and it is the only signal available.
ANIMAL_GRADE = "MODEL_ORGANISM"

# Which MeSH descriptors name a non-human animal is `check_background_citations`'
# question, and this imports its answer rather than restating it, so the two
# reports cannot drift apart on what counts as an animal paper. No fallback if
# the import fails: a stub would report every animal paper in the corpus as
# `no_animal_mesh`, a plausible-looking number of exactly the kind this report
# exists to avoid, where a crash says what happened.
from check_background_citations import (
    HUMAN_MESH_DESCRIPTOR,
    descriptor_of,
    is_animal_descriptor,
)

#: Heads of the descriptors that say "an animal was used" without naming
#: which. Matched on the part before the first comma, because MeSH inverts its
#: narrower terms: that covers `Animals, Newborn` and `Animals, Wild` alike,
#: and `Animals, Zoo`, which the first version of this report filed as an
#: organism no clade covers.
UNSPECIFIC_DESCRIPTOR_HEADS = frozenset({"Animals", "Models", "Disease Models"})

#: MeSH spells several organisms in a form `model_taxon_census` does not
#: match, because that mapping was written for the `species` strings curators
#: type: it knows "mouse" and not MeSH's "Mice", "hamster" and not
#: "Cricetinae", "avian" and not the bare "Birds". These bridge the spelling
#: only. Adding a clade here instead would make this a second clade mapping
#: that could disagree with the one that owns the question -- so a descriptor
#: still gets its clade from `classify`, just under a word it recognises.
DESCRIPTOR_SPELLINGS: dict[str, str] = {
    "Mice": "mouse",
    "Cricetinae": "hamster",
    "Birds": "avian",
}


def is_unspecific_descriptor(descriptor: str) -> bool:
    """Whether *descriptor* says an animal was used without naming which."""
    return descriptor.split(",", 1)[0].strip() in UNSPECIFIC_DESCRIPTOR_HEADS


def clade_for_descriptor(descriptor: str) -> str:
    """The clade a MeSH descriptor names, or `unclassified`.

    Tries the descriptor as MeSH writes it and then its inverted head, each
    through the spelling bridge: `is_animal_descriptor` already falls back the
    same way, and without it every strain form -- `Mice, Inbred C57BL`,
    `Mice, Knockout`, `Mice, Transgenic` -- misses the bridge and reports as an
    organism no clade covers. PubMed indexes plenty of papers with the strain
    form and no bare `Mice`, so that was 74 of the 75 such references in the
    first run of this report.
    """
    head = descriptor.split(",", 1)[0].strip()
    for candidate in (descriptor, head):
        clade = clade_of(DESCRIPTOR_SPELLINGS.get(candidate, candidate))
        if clade != "unclassified":
            return clade
    return "unclassified"


#: Reference-count bands, as dismech#22095 reports them. A band is how many
#: distinct animal references an entry carries, which is a rough proxy for how
#: much work a promotion pass would be.
BANDS: tuple[tuple[str, int, int], ...] = (
    ("1", 1, 1),
    ("2-4", 2, 4),
    ("5-9", 5, 9),
    ("10+", 10, 10**9),
)

TSV_COLUMNS = (
    "entry",
    "kind",
    "reference",
    "status",
    "items",
    "sections",
    "clades",
    "descriptors",
    "species_signal",
    "humans_indexed",
    "animal_models",
    "experimental_models",
    "band",
    "file",
)


def band_of(count: int) -> str:
    for name, low, high in BANDS:
        if low <= count <= high:
            return name
    return "0"


@dataclass
class ReferenceRow:
    """One animal-evidence reference in one entry."""

    reference: str
    items: int = 0
    sections: set[str] = field(default_factory=set)
    modelled_in: set[str] = field(default_factory=set)
    descriptors: list[str] = field(default_factory=list)
    clades: list[str] = field(default_factory=list)
    species_signal: str = "no_cached_record"
    humans_indexed: bool = False

    @property
    def modelled(self) -> bool:
        return bool(self.modelled_in)

    @property
    def status(self) -> str:
        """`MODELLED` only when an `animal_models` record carries it.

        `MODELLED_ELSEWHERE` is a lead rather than a verdict: an
        `experimental_models` record citing an animal paper is sometimes a
        cell or yeast model quoting one, and sometimes a whole-organism model
        filed in the wrong section -- the #8199 workaround CLAUDE.md says is no
        longer needed, since `AnimalModel` now carries `modeled_mechanisms`.
        """
        if "animal_models" in self.modelled_in:
            return "MODELLED"
        return "MODELLED_ELSEWHERE" if self.modelled_in else "UNMODELLED"


@dataclass
class EntryRow:
    """One KB entry carrying at least one animal-evidence item."""

    entry: str
    file: str
    kind: str
    has_animal_models: bool
    has_experimental_models: bool
    references: list[ReferenceRow]

    @property
    def unmodelled(self) -> list[ReferenceRow]:
        return [r for r in self.references if not r.modelled]

    @property
    def modelled_elsewhere(self) -> list[ReferenceRow]:
        """Accounted for only by a non-animal model record -- a lead."""
        return [r for r in self.references if r.status == "MODELLED_ELSEWHERE"]

    @property
    def items(self) -> int:
        return sum(r.items for r in self.references)

    @property
    def band(self) -> str:
        return band_of(len(self.unmodelled))

    @property
    def clades(self) -> set[str]:
        return {c for r in self.unmodelled for c in r.clades}


@dataclass
class SpeciesFacts:
    """What the cached record says about the organism, and how firmly."""

    descriptors: list[str] = field(default_factory=list)
    clades: list[str] = field(default_factory=list)
    #: One of: `clade` (an organism named and mapped), `animal_unmapped` (animal
    #: MeSH naming an organism no clade covers), `animal_unspecified` (only
    #: "Animals"-type descriptors, which say an animal was used without saying
    #: which), `no_animal_mesh`, `not_mesh_indexed`, `no_cached_record`.
    signal: str = "no_cached_record"
    #: Whether the same record is also indexed with `Humans`. A separate axis
    #: from the clade, not a weaker version of it: a paper can report both.
    humans_indexed: bool = False


class ReferenceSpecies:
    """Memoized per-reference species signal, read from the cached record.

    Reuses `CachedReferenceIndex` so "which file is this reference" means what
    it means to the reference validator, including its DOI case folding.
    """

    def __init__(self, cache_dir: Path = CACHE_DIR) -> None:
        self._index = CachedReferenceIndex(cache_dir)
        self._facts: dict[str, SpeciesFacts] = {}

    def _load(self, reference: str) -> SpeciesFacts:
        try:
            path = self._index.resolve_cache_path(reference)
        except Exception:
            path = None
        if path is None:
            return SpeciesFacts(signal="no_cached_record")
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return SpeciesFacts(signal="no_cached_record")
        split = split_frontmatter(text)
        try:
            frontmatter = safe_load(split.frontmatter) if split is not None else {}
        except Exception:
            # A malformed cache file is `check-reference-cache-frontmatter`'s
            # gate, not this report's; treat it as carrying no signal.
            frontmatter = {}
        keywords = (frontmatter or {}).get("keywords") or []
        descriptors = [
            descriptor_of(str(keyword)) for keyword in keywords if str(keyword).strip()
        ]
        if not descriptors:
            return SpeciesFacts(signal="not_mesh_indexed")

        humans = HUMAN_MESH_DESCRIPTOR in descriptors
        animal = sorted(
            {d for d in descriptors if is_animal_descriptor(d)},
            key=lambda d: (is_unspecific_descriptor(d), d),
        )
        named = [d for d in animal if not is_unspecific_descriptor(d)]
        clades = sorted(
            {
                clade
                for d in named
                for clade in (clade_for_descriptor(d),)
                if clade != "unclassified"
            }
        )
        if not animal:
            signal = "no_animal_mesh"
        elif clades:
            signal = "clade"
        elif named:
            # An organism is named and no clade covers it -- a gap in the
            # mapping, which is a different thing from MeSH not naming one.
            signal = "animal_unmapped"
        else:
            signal = "animal_unspecified"
        return SpeciesFacts(
            descriptors=animal,
            clades=clades,
            signal=signal,
            humans_indexed=humans,
        )

    def facts(self, reference: str) -> SpeciesFacts:
        if reference not in self._facts:
            self._facts[reference] = self._load(reference)
        return self._facts[reference]


def _as_str(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ""


def iter_evidence(data: Any) -> Iterator[tuple[str, dict[str, Any]]]:
    """Yield `(location, item)` for every evidence-shaped mapping in *data*.

    Shape-based rather than slot-name based, as `check_background_citations`
    does it: an evidence item is a mapping carrying both `reference` and
    `snippet`, which reaches every block embedding `EvidenceItem` without this
    report enumerating them.
    """

    def walk(node: Any, location: str) -> Iterator[tuple[str, dict[str, Any]]]:
        if isinstance(node, dict):
            if _as_str(node.get("reference")) and _as_str(node.get("snippet")):
                yield location, node
            for key, value in node.items():
                yield from walk(value, f"{location}.{key}" if location else str(key))
        elif isinstance(node, list):
            for index, value in enumerate(node):
                yield from walk(value, f"{location}[{index}]")

    yield from walk(data, "")


def kb_section(location: str) -> str:
    """The top-level KB slot a location sits in, e.g. `pathophysiology`."""
    return location.split(".", 1)[0].split("[", 1)[0] or "(root)"


def references_cited_by_models(doc: dict) -> dict[str, set[str]]:
    """Which model sections cite each reference, across all three of them.

    Walks the whole model subtree rather than named slots, so a reference
    reaches this set whether it sits on the model's `publication`, on a
    `modeled_mechanisms` link, or on one of that link's readouts -- the two
    evidence layers plus the model's own citation.
    """
    found: dict[str, set[str]] = {}

    def walk(node: Any, section: str) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                if key in ("reference", "publication") and _as_str(value):
                    found.setdefault(_as_str(value), set()).add(section)
                else:
                    walk(value, section)
        elif isinstance(node, list):
            for value in node:
                walk(value, section)

    for section in MODEL_SECTIONS:
        walk(doc.get(section) or [], section)
    return found


def scan_entry(rel: str, doc: dict, species: ReferenceSpecies) -> EntryRow | None:
    """The row for one entry, or None when it cites no animal evidence."""
    rows: dict[str, ReferenceRow] = {}
    for location, item in iter_evidence(doc):
        if _as_str(item.get("evidence_source")) != ANIMAL_GRADE:
            continue
        reference = _as_str(item.get("reference"))
        row = rows.setdefault(reference, ReferenceRow(reference=reference))
        row.items += 1
        row.sections.add(kb_section(location))
    if not rows:
        return None

    modelled = references_cited_by_models(doc)
    for reference, row in rows.items():
        row.modelled_in = modelled.get(reference, set())
        facts = species.facts(reference)
        row.descriptors = facts.descriptors
        row.clades = facts.clades
        row.species_signal = facts.signal
        row.humans_indexed = facts.humans_indexed

    kind = rel.split("/")[1] if rel.startswith("kb/") else "(other)"
    return EntryRow(
        entry=_as_str(doc.get("name")) or rel,
        file=rel,
        kind=kind,
        has_animal_models=bool(doc.get("animal_models")),
        has_experimental_models=bool(doc.get("experimental_models")),
        references=sorted(rows.values(), key=lambda r: r.reference),
    )


def scan_repo(
    scan_dir: Path = SCAN_DIR,
    cache_dir: Path = CACHE_DIR,
    rel_to: Path = ROOT,
    paths: Iterable[Path] | None = None,
) -> list[EntryRow]:
    """Every entry in *scan_dir* (or *paths*) that cites animal evidence."""
    species = ReferenceSpecies(cache_dir)
    if paths is not None:
        targets = sorted(paths)
    else:
        targets = sorted(
            path for kind in SCAN_KINDS for path in (scan_dir / kind).glob("*.yaml")
        )
    entries: list[EntryRow] = []
    for path in targets:
        try:
            doc = load_document(path)
        except Exception as exc:
            # Gating on malformed YAML is `validate-all`'s job; skipping
            # silently would make the file invisible rather than unchecked.
            print(
                f"warning: skipping unparseable {path}: {exc.__class__.__name__}",
                file=sys.stderr,
            )
            continue
        if not isinstance(doc, dict):
            continue
        try:
            rel = path.relative_to(rel_to).as_posix()
        except ValueError:
            rel = path.as_posix()
        row = scan_entry(rel, doc, species)
        if row is not None:
            entries.append(row)
    entries.sort(key=lambda e: e.file)
    return entries


def sample(entries: list[EntryRow], size: int, seed: str = "22095") -> list[EntryRow]:
    """A reproducible spread of *size* entries across the bands and kinds.

    Spread by a stable hash rather than by anything that looks like a score,
    the way `just next-stubs` spreads within a priority band: there is no
    ranking here to respect, and ordering the worklist by reference count would
    read as one.
    """
    pool = [e for e in entries if not e.has_animal_models and e.unmodelled]
    strata: dict[tuple[str, str], list[EntryRow]] = {}
    for entry in pool:
        strata.setdefault((entry.kind, entry.band), []).append(entry)
    for rows in strata.values():
        rows.sort(key=lambda e: hashlib.sha256(f"{seed}:{e.file}".encode()).hexdigest())

    # Round-robin the strata so a band holding four entries is still
    # represented against one holding six hundred.
    order = sorted(strata, key=lambda k: (-len(strata[k]), k))
    picked: list[EntryRow] = []
    while len(picked) < size and any(strata[k] for k in order):
        for key in order:
            if strata[key] and len(picked) < size:
                picked.append(strata[key].pop(0))
    return sorted(picked, key=lambda e: (e.kind, e.band, e.file))


HEADER = """Animal evidence with no model record (issue #22095) -- REPORT ONLY.

An entry with no `animal_models` is NOT automatically a defect. A cited animal
paper can be a model of the disease (promote it), animal work that is not a
model of this disease (leave it as evidence), or evidence whose grading is
itself wrong (fix the grade, add no model). Nothing in this report decides
which, so a count here is a worklist, never a defect count.

Species is read from the cited paper's animal MeSH descriptors, since an
evidence item cannot say which organism produced it (dismech#13120). A
reference with no cached record, or one PubMed has not indexed, carries no
species signal rather than no species.
"""


def _counted_table(
    out: list[str], header: str, counts: Counter, total: int, noun: str = "Entries"
) -> None:
    out += [f"### {header}", "", f"| Value | {noun} | Share |", "|---|---|---|"]
    for value, count in counts.most_common():
        share = f"{100 * count / total:.1f}%" if total else "--"
        out.append(f"| {value} | {count} | {share} |")
    out.append("")


def render_summary(entries: list[EntryRow]) -> str:
    unmodelled = [e for e in entries if e.unmodelled]
    no_animal = [e for e in unmodelled if not e.has_animal_models]
    neither = [e for e in no_animal if not e.has_experimental_models]

    out = [
        HEADER,
        f"Entries carrying `{ANIMAL_GRADE}` evidence: {len(entries)}",
        f"  ...with a reference no model record cites: {len(unmodelled)}",
        f"  ...of which declare no `animal_models`: {len(no_animal)}",
        f"  ...of which declare neither model section: {len(neither)}",
        "",
        (
            f"Unmodelled animal-evidence items in those {len(no_animal)} entries: "
            f"{sum(r.items for e in no_animal for r in e.unmodelled)}"
        ),
        "",
    ]

    elsewhere = [
        e
        for e in entries
        if not e.has_animal_models and not e.unmodelled and e.modelled_elsewhere
    ]
    out += [
        (
            f"Entries with no `animal_models` whose animal evidence is accounted "
            f"for only by an `experimental_models` or `computational_models` "
            f"record: {len(elsewhere)}"
        ),
        "",
        (
            "That is the gap between this report's count and the raw "
            "no-`animal_models` census in #22095. It is a lead both ways: some are "
            "cell or yeast models citing an animal paper, and some are "
            "whole-organism models filed in the wrong section -- the #8199 "
            "workaround, which `AnimalModel.modeled_mechanisms` has made "
            "unnecessary. `--all-references` lists them."
        ),
        "",
        "## The entries with no `animal_models`",
        "",
    ]
    _counted_table(
        out,
        "By file kind",
        Counter(e.kind for e in no_animal),
        len(no_animal),
    )
    out += [
        "### By distinct unmodelled references",
        "",
        "| Band | Entries |",
        "|---|---|",
    ]
    bands = Counter(e.band for e in no_animal)
    for name, _, _ in BANDS:
        out.append(f"| {name} | {bands.get(name, 0)} |")
    out.append("")

    _counted_table(
        out,
        "Species signal on the cited papers",
        Counter(r.species_signal for e in no_animal for r in e.unmodelled),
        sum(len(e.unmodelled) for e in no_animal),
        noun="References",
    )
    clades = Counter(c for e in no_animal for c in e.clades)
    if clades:
        out += [
            "### Clades named by those papers' MeSH",
            "",
            "An entry appears under every clade its papers name.",
            "",
            "| Clade | Entries |",
            "|---|---|",
        ]
        for value, count in clades.most_common():
            out.append(f"| {value} | {count} |")
        out.append("")

    out += [
        "### Which sections cite them",
        "",
        "One reference cited from two sections is counted under both.",
        "",
        "| Section | References |",
        "|---|---|",
    ]
    sections = Counter(s for e in no_animal for r in e.unmodelled for s in r.sections)
    for value, count in sections.most_common(15):
        out.append(f"| `{value}` | {count} |")
    out.append("")

    out += [
        "## Largest, by distinct unmodelled references",
        "",
        (
            "Size is how much reading a promotion pass would be, not how wrong the "
            "entry is."
        ),
        "",
        "| Entry | Kind | References | Items | Clades |",
        "|---|---|---|---|---|",
    ]
    for entry in sorted(no_animal, key=lambda e: (-len(e.unmodelled), e.file))[:20]:
        out.append(
            f"| {entry.entry} | {entry.kind} | {len(entry.unmodelled)} "
            f"| {sum(r.items for r in entry.unmodelled)} "
            f"| {', '.join(sorted(entry.clades)) or '--'} |"
        )
    out.append("")
    return "\n".join(out)


def render_list(entries: list[EntryRow], *, unmodelled_only: bool) -> str:
    out: list[str] = []
    for entry in entries:
        rows = entry.unmodelled if unmodelled_only else entry.references
        if not rows:
            continue
        flags = []
        if entry.has_animal_models:
            flags.append("has animal_models")
        if entry.has_experimental_models:
            flags.append("has experimental_models")
        out.append(
            f"{entry.entry} ({entry.file}) -- {len(rows)} reference(s)"
            + (f" [{'; '.join(flags)}]" if flags else "")
        )
        for row in rows:
            out.append(
                f"  {row.reference} {row.status} items={row.items} "
                f"sections={','.join(sorted(row.sections))} "
                f"species={row.species_signal}"
                + (f" clades={','.join(row.clades)}" if row.clades else "")
                + (f" mesh={'; '.join(row.descriptors[:4])}" if row.descriptors else "")
            )
        out.append("")
    return "\n".join(out)


def render_tsv(entries: list[EntryRow], *, unmodelled_only: bool) -> str:
    rows = ["\t".join(TSV_COLUMNS)]
    for entry in entries:
        for row in entry.references:
            if unmodelled_only and row.modelled:
                continue
            rows.append(
                "\t".join(
                    [
                        entry.entry,
                        entry.kind,
                        row.reference,
                        row.status,
                        str(row.items),
                        ",".join(sorted(row.sections)),
                        ",".join(row.clades),
                        "; ".join(row.descriptors),
                        row.species_signal,
                        str(row.humans_indexed),
                        str(entry.has_animal_models),
                        str(entry.has_experimental_models),
                        entry.band,
                        entry.file,
                    ]
                )
            )
    return "\n".join(rows) + "\n"


def render_sample(entries: list[EntryRow], size: int, seed: str) -> str:
    picked = sample(entries, size, seed)
    pool = [e for e in entries if not e.has_animal_models and e.unmodelled]
    strata = Counter((e.kind, e.band) for e in pool)
    drawn = Counter((e.kind, e.band) for e in picked)

    out = [
        f"# Hand-read sample of {len(picked)} entries (issue #22095, step 2)",
        "",
        f"- Drawn on: {datetime.datetime.now(datetime.UTC).date().isoformat()}",
        (
            f"- Seed: `{seed}` -- re-drawing with the same seed and the same "
            "corpus gives the same entries"
        ),
        f"- Drawn from a pool of {len(pool)} entries",
        "",
        (
            "**Stratified, not proportional.** #22095 asks for a spread across "
            "the reference-count bands, so each kind-and-band stratum is drawn "
            "from in turn until the sample is full. That over-represents the "
            "small strata on purpose -- 17 entries cite ten or more references "
            "and a proportional draw would miss them -- which means the raw "
            "ratio of outcomes across these 20 entries is **not** a corpus "
            "estimate. Read it per stratum, and reweight with the pool sizes "
            "below if a corpus figure is wanted."
        ),
        "",
        (
            "Within a stratum the order is a stable hash of the file path, as "
            "`just next-stubs` spreads within a priority band: there is no "
            "ranking here, and ordering by reference count would read as one."
        ),
        "",
        (
            "For each reference below, record one of: **promote** (a model of "
            "this disease, with a node it bears on), **leave** (animal work "
            "that is not a model of this disease), or **regrade** (the "
            "`evidence_source` or `quote_role` is what is wrong). Nothing in "
            "the report decides which."
        ),
        "",
        "## Strata",
        "",
        "| Kind | Band | Pool | Drawn |",
        "|---|---|---|---|",
    ]
    for key in sorted(strata, key=lambda k: (k[0], [b[0] for b in BANDS].index(k[1]))):
        out.append(f"| {key[0]} | {key[1]} | {strata[key]} | {drawn.get(key, 0)} |")

    out += [
        "",
        "## The sample",
        "",
        "| Entry | Kind | Band | Refs | Clades | File |",
        "|---|---|---|---|---|---|",
    ]
    for entry in picked:
        out.append(
            f"| {entry.entry} | {entry.kind} | {entry.band} "
            f"| {len(entry.unmodelled)} "
            f"| {', '.join(sorted(entry.clades)) or '--'} "
            f"| `{entry.file}` |"
        )
    out += ["", "## References to read", ""]
    for entry in picked:
        out.append(f"### {entry.entry}")
        out.append("")
        out.append(f"`{entry.file}`")
        out.append("")
        out += [
            "| Reference | Items | Sections | MeSH animal descriptors |",
            "|---|---|---|---|",
        ]
        for row in entry.unmodelled:
            out.append(
                f"| {row.reference} | {row.items} "
                f"| {', '.join(sorted(row.sections))} "
                f"| {'; '.join(row.descriptors) or '(' + row.species_signal + ')'} |"
            )
        out.append("")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    # One corpus walk, so the parsed-KB cache has no second walk to serve and
    # is pure cost (CLAUDE.md, "Parsed-KB Cache"). An explicit
    # DISMECH_KB_CACHE still wins.
    kb_cache.default_off()
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "paths",
        nargs="*",
        type=Path,
        help="specific YAML files to scan (default: kb/{disorders,modules,comorbidities})",
    )
    parser.add_argument(
        "--format",
        choices=("summary", "list", "tsv", "sample"),
        default="summary",
        help="summary (default), per-entry list, TSV detail, or the sample worklist",
    )
    parser.add_argument(
        "--sample",
        type=int,
        default=0,
        help="draw this many entries for hand-reading (implies --format sample)",
    )
    parser.add_argument(
        "--seed",
        default="22095",
        help="sample seed; the same seed and corpus redraw the same entries",
    )
    parser.add_argument(
        "--all-references",
        action="store_true",
        help="also report references a model record already cites",
    )
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)

    entries = scan_repo(paths=args.paths or None)
    unmodelled_only = not args.all_references

    if args.sample:
        text = render_sample(entries, args.sample, args.seed)
    elif args.format == "sample":
        text = render_sample(entries, 20, args.seed)
    elif args.format == "tsv":
        text = render_tsv(entries, unmodelled_only=unmodelled_only)
    elif args.format == "list":
        text = render_list(entries, unmodelled_only=unmodelled_only)
    else:
        text = render_summary(entries)

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
        print(f"wrote {args.out}", file=sys.stderr)
    else:
        print(text)
    # Report-only: a finding is a worklist entry, never a failure.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
