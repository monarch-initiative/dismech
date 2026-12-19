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
        # The dkc1 paper, whose allele the paper calls elu8 and ZFIN calls elu3.
        ["ZDB-PUB-200620-13", "32554502", "ZDB-FISH-210219-1"],
    ])
    _write(tmp_path, zfc.PUB_PMID, [["ZDB-PUB-990101-1", "11111111"]])
    _write(tmp_path, zfc.COMPONENTS, [
        ["ZDB-FISH-170831-8", "mymk<sup>cl201/cl201</sup> (AB)",
         "ZDB-GENE-040625-66", "mymk", "ZDB-ALT-170608-19", "cl201", "", "", "", "", ""],
        ["ZDB-FISH-170831-13", "AB + MO1-mymk",
         "ZDB-GENE-040625-66", "mymk", "ZDB-MRPHLNO-150106-1", "MO1-mymk", "", "", "", "", ""],
        ["ZDB-FISH-990101-1", "other<sup>x1/x1</sup>",
         "ZDB-GENE-999999-1", "other", "ZDB-ALT-999999-1", "x1", "", "", "", "", ""],
        ["ZDB-FISH-210219-1", "dkc1<sup>elu3/elu3</sup> (TU)",
         "ZDB-GENE-031118-120", "dkc1", "ZDB-ALT-210217-10", "elu3", "", "",
         "ZDB-GENO-990623-3", "TU", "ZDB-GENO-210219-1"],
    ])
    # ankrd26 is an alias of aard; aard itself has no fish record.
    _write(tmp_path, zfc.ALIASES, [
        ["ZDB-GENE-081104-135", "aard", "aard", "ankrd26", "SO:0000704"],
        ["ZDB-GENE-081104-135", "aard", "aard", "si:ch211-272n13.3", "SO:0000704"],
        # An allele rename, which is a separate row type: the record is elu3 and
        # elu8 is the published name kept as its alias.
        ["ZDB-ALT-210217-10", "elu3", "elu3", "elu8", "SO:0000159"],
    ])
    _write(tmp_path, zfc.MORPHOLINOS, [])
    _write(tmp_path, zfc.FEATURES, [
        ["ZDB-ALT-170608-19", "SO:0000667", "cl201", "cl201",
         "Allele with one insertion", "CRISPR", "embryos", "", "", "", "", "", ""],
        ["ZDB-ALT-210217-10", "SO:0000159", "elu3", "elu3",
         "Allele with one small deletion", "CRISPR", "embryos", "", "", "", "",
         "ZDB-CRISPR-210216-2", "CRISPR2-dkc1"],
        ["ZDB-ALT-999999-1", "SO:0001059", "x1", "x1", "Unknown", "not specified",
         "not specified", "", "", "", "", "", ""],
    ])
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


def test_the_allele_record_says_what_the_fish_name_does_not(zfin: Path) -> None:
    """An insertion and a small deletion of one locus are different records, and
    the fish name carries neither. `features.txt` is where that lives. These are
    the real ZFIN values for cl201 and elu3."""
    detail = zfc.load_allele_detail(zfin)
    assert detail["cl201"] == ("Allele with one insertion", "CRISPR")
    assert detail["elu3"] == ("Allele with one small deletion", "CRISPR")


def test_an_allele_renamed_since_publication_is_shown_under_both_names(zfin: Path) -> None:
    """The other half of the rename problem. `resolve_symbol` follows gene
    renames; this follows allele renames, which are separate rows in the same
    file. PMID:32554502 names its allele elu8 and ZFIN registers it as elu3, so
    without the former name the one candidate the PMID selects reads as a
    different allele than the model's."""
    selected = zfc.load_pmid_to_fish(zfin)["32554502"]
    gene_ids, _ = zfc.resolve_symbol(zfin, "dkc1")
    fish = zfc.load_fish(zfin)
    assert {f for f in selected if fish[f].genes & gene_ids} == {"ZDB-FISH-210219-1"}

    described = zfc.describe_allele("elu3", zfc.load_allele_detail(zfin),
                                    zfc.load_allele_aliases(zfin))
    assert described == "elu3 (Allele with one small deletion, CRISPR; formerly elu8)"


def test_an_allele_whose_type_zfin_does_not_know_is_not_dressed_up(zfin: Path) -> None:
    """`Unknown` / `not specified` are ZFIN saying it has no answer, so printing
    them would read as a fact about the allele."""
    assert zfc.describe_allele("x1", zfc.load_allele_detail(zfin),
                               zfc.load_allele_aliases(zfin)) == "x1"
