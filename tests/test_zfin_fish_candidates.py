"""The ZFIN fish candidate lookup behind `just zfin-fish-candidates`.

These run against small fixtures written here, not against the pinned ZFIN
tables, so they are offline and do not move when ZFIN publishes a new load.
The fixture rows are shaped like the real ones (headerless, tab-separated,
trailing empty columns) and carry the real identifiers of the cases they
stand for, so a reader can check them against ZFIN.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "zfin_fish_candidates.py"
spec = importlib.util.spec_from_file_location("zfin_fish_candidates", SCRIPT)
zfc = importlib.util.module_from_spec(spec)
# Register before exec: the module defines a @dataclass, and dataclasses
# resolves its field types through sys.modules[cls.__module__], which is None
# for a module loaded by path alone.
sys.modules[spec.name] = zfc
spec.loader.exec_module(zfc)


def _write(base: Path, name: str, rows: list[list[str]]) -> None:
    base.joinpath(name).write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")


@pytest.fixture
def zfin(tmp_path: Path) -> Path:
    """A miniature ZFIN load: the mymk paper, plus an alias and a reagent-only gene."""
    _write(tmp_path, zfc.FISH_PUB, [
        ["ZDB-PUB-170831-1", "28681861", "ZDB-FISH-170831-8"],
        ["ZDB-PUB-170831-1", "28681861", "ZDB-FISH-170831-13"],
        # PMID left blank here on purpose; it is recoverable from the translation table
        ["ZDB-PUB-990101-1", "", "ZDB-FISH-990101-1"],
    ])
    _write(tmp_path, zfc.PUB_PMID, [["ZDB-PUB-990101-1", "11111111"]])
    _write(tmp_path, zfc.COMPONENTS, [
        ["ZDB-FISH-170831-8", "mymk<sup>cl201/cl201</sup> (AB)",
         "ZDB-GENE-040625-66", "mymk", "ZDB-ALT-170831-2", "cl201", "", "", "", "", ""],
        ["ZDB-FISH-170831-13", "AB + MO1-mymk",
         "ZDB-GENE-040625-66", "mymk", "ZDB-ALT-170831-9", "MO1-mymk", "", "", "", "", ""],
        ["ZDB-FISH-990101-1", "other<sup>x1/x1</sup>",
         "ZDB-GENE-999999-1", "other", "ZDB-ALT-999999-1", "x1", "", "", "", "", ""],
    ])
    # ankrd26 is an alias of aard; aard itself has no fish record.
    _write(tmp_path, zfc.ALIASES, [
        ["ZDB-GENE-081104-135", "aard", "aard", "ankrd26", "SO:0000704"],
        ["ZDB-GENE-081104-135", "aard", "aard", "si:ch211-272n13.3", "SO:0000704"],
    ])
    _write(tmp_path, zfc.MORPHOLINOS, [])
    _write(tmp_path, zfc.CRISPRS, [
        ["ZDB-GENE-081104-135", "SO:0001217", "aard", "ZDB-CRISPR-1", "SO:0001", "CRISPR1-aard", "ACGT", "", ""],
    ])
    return tmp_path


def test_publication_is_what_narrows_the_candidates(zfin: Path) -> None:
    """The point of the tool: a PMID selects that paper's fish and nothing else."""
    by_pmid = zfc.load_pmid_to_fish(zfin)
    assert by_pmid["28681861"] == {"ZDB-FISH-170831-8", "ZDB-FISH-170831-13"}
    assert "ZDB-FISH-990101-1" not in by_pmid["28681861"]


def test_a_blank_pmid_is_recovered_from_the_translation_table(zfin: Path) -> None:
    assert zfc.load_pmid_to_fish(zfin)["11111111"] == {"ZDB-FISH-990101-1"}


def test_fish_carry_their_genes_and_alleles(zfin: Path) -> None:
    fish = zfc.load_fish(zfin)
    mutant = fish["ZDB-FISH-170831-8"]
    assert mutant.curie == "ZFIN:ZDB-FISH-170831-8"
    assert mutant.symbols == {"mymk"}
    assert mutant.alleles == {"cl201"}
    # A morphant is an ordinary fish record, not a gap.
    assert fish["ZDB-FISH-170831-13"].name == "AB + MO1-mymk"


def test_a_published_symbol_resolves_through_a_rename(zfin: Path) -> None:
    """`ankrd26` is the name in the paper; ZFIN files the locus as `aard`."""
    ids, notes = zfc.resolve_symbol(zfin, "ankrd26")
    assert ids == {"ZDB-GENE-081104-135"}
    assert any("current symbol is aard" in n for n in notes)


def test_a_gene_with_reagents_but_no_fish_is_still_found(zfin: Path) -> None:
    """The reagent-lag case is the one worth explaining, so it must not read as
    'no such gene'. `aard` appears only in CRISPR.txt here -- no fish is built
    from it -- and must still resolve, with its guides reportable."""
    ids, _ = zfc.resolve_symbol(zfin, "aard")
    assert ids == {"ZDB-GENE-081104-135"}
    assert zfc.load_reagents(zfin)["ZDB-GENE-081104-135"] == ["CRISPR CRISPR1-aard"]
    assert not any(rec.genes & ids for rec in zfc.load_fish(zfin).values())


def test_a_renamed_gene_and_a_pmid_narrow_together(zfin: Path) -> None:
    """The elu8/elu3 shape: the paper's symbol is an alias, and the PMID still
    has to do the narrowing. Each half is tested above; this is the combination
    a curator actually runs, where a rename must not swallow the publication
    filter or vice versa."""
    ids, notes = zfc.resolve_symbol(zfin, "ankrd26")
    by_pmid = zfc.load_pmid_to_fish(zfin)
    fish = zfc.load_fish(zfin)

    assert ids and notes                      # resolved, and said it was a rename
    carrying = {f for f, rec in fish.items() if rec.genes & ids}
    assert carrying == set()                  # aard has reagents but no fish

    # The same combination on a gene that does have fish keeps both filters.
    mymk_ids, _ = zfc.resolve_symbol(zfin, "mymk")
    carrying = {f for f, rec in fish.items() if rec.genes & mymk_ids}
    assert carrying & by_pmid["28681861"] == {"ZDB-FISH-170831-8", "ZDB-FISH-170831-13"}
    assert "ZDB-FISH-990101-1" not in carrying


def test_an_unknown_symbol_resolves_to_nothing(zfin: Path) -> None:
    ids, _ = zfc.resolve_symbol(zfin, "notagene")
    assert ids == set()


def test_missing_tables_are_reported_rather_than_guessed_at(tmp_path: Path) -> None:
    assert sorted(zfc._missing(tmp_path)) == sorted(zfc.REQUIRED)
