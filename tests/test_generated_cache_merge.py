"""Fail-closed reconciliation of generated CSV conflicts without losing rows."""

import csv
import importlib.util
import io
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "generated_cache_merge", ROOT / "scripts/generated_cache_merge.py"
)
merge = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(merge)

HEADER = b"curie,label,retrieved_at\n"
ENUM_HEADER = b"curie\n"
STAMP = "2026-09-16T12:34:56.123456"
HP = "cache/hp/terms.csv"
ENUM = "cache/enums/phenotypeterm_abc123.csv"


def term(curie, label, stamp=STAMP):
    stream = io.StringIO(newline="")
    csv.writer(stream, lineterminator="\r\n").writerow([curie, label, stamp])
    return stream.getvalue().encode("utf-8")


A = term("HP:0000001", "first")
B = term("HP:0000002", "second")
C = term("HP:0000003", "third")


def read(blob):
    return list(csv.reader(io.StringIO(blob.decode(), newline=""), strict=True))


def test_additions_from_both_sides_preserve_every_field_and_sort():
    base = HEADER + A
    ours = HEADER + C + A
    theirs = HEADER + A + B
    result = merge.merge_cache_csv(HP, base, ours, theirs)
    assert read(result) == read(HEADER + A + B + C)
    assert result == (HEADER + A + B + C).replace(b"\r\n", b"\n")
    assert merge.merge_cache_csv(HP, base, theirs, ours) == result
    assert merge.merge_cache_csv(HP, result, result, result) == result


def test_add_add_conflict_with_no_ancestor():
    assert read(merge.merge_cache_csv(HP, None, HEADER + B, HEADER + A)) == read(
        HEADER + A + B
    )


def test_identical_addition_on_both_sides_is_retained_once():
    assert read(
        merge.merge_cache_csv(HP, HEADER + A, HEADER + A + B, HEADER + A + B)
    ) == read(HEADER + A + B)


def test_empty_but_headered_caches_are_valid():
    assert merge.merge_cache_csv(HP, HEADER, HEADER, HEADER) == HEADER
    assert merge.merge_cache_csv(ENUM, None, ENUM_HEADER, ENUM_HEADER) == ENUM_HEADER


def test_enum_union_keeps_mixed_prefixes_in_codepoint_order():
    base = ENUM_HEADER + b"HP:0000001\n"
    ours = base + b"hgnc:10\n"
    theirs = ENUM_HEADER + b"MONDO:0010001\nHP:0000001\n"
    assert merge.merge_cache_csv(ENUM, base, ours, theirs) == (
        ENUM_HEADER + b"HP:0000001\nMONDO:0010001\nhgnc:10\n"
    )


@pytest.mark.parametrize("ours,theirs", [(HEADER, HEADER + A), (HEADER, HEADER)])
def test_deletion_is_never_resurrected_by_union(ours, theirs):
    with pytest.raises(merge.UnsafeMerge, match="deleted ancestor"):
        merge.merge_cache_csv(HP, HEADER + A, ours, theirs)
    with pytest.raises(merge.UnsafeMerge, match="deleted ancestor"):
        merge.merge_cache_csv(HP, HEADER + A, theirs, ours)


def test_enum_deletion_is_also_refused():
    with pytest.raises(merge.UnsafeMerge, match="deleted ancestor"):
        merge.merge_cache_csv(ENUM, ENUM_HEADER + b"HP:1\n", ENUM_HEADER, ENUM_HEADER)


@pytest.mark.parametrize(
    "changed",
    [
        term("HP:0000001", "corrected label"),
        term("HP:0000001", "first", "2026-09-17T12:34:56.123456"),
        term("hp:0000001", "first"),
    ],
)
def test_existing_edits_are_refused_even_when_both_tips_agree(changed):
    for other in (A, changed):
        with pytest.raises(merge.UnsafeMerge, match="changed ancestor"):
            merge.merge_cache_csv(HP, HEADER + A, HEADER + changed, HEADER + other)


@pytest.mark.parametrize(
    "changed",
    [
        term("HP:0000002", "different label"),
        term("HP:0000002", "second", "2026-09-17T12:34:56.123456"),
        term("hp:0000002", "second"),
    ],
)
def test_competing_additions_never_choose_a_winner(changed):
    with pytest.raises(merge.UnsafeMerge, match="competing rows"):
        merge.merge_cache_csv(HP, HEADER + A, HEADER + A + B, HEADER + A + changed)


LATER = "2026-09-17T12:34:56.123456"
B_LATER = term("HP:0000002", "second", LATER)


@pytest.mark.parametrize(
    ("side", "ours", "theirs"),
    [("theirs", B_LATER, B), ("ours", B, B_LATER)],
)
def test_timestamp_only_collision_keeps_the_base_branch_row(side, ours, theirs):
    """#14333: the row already on the base branch wins, whichever is older."""
    result = merge.merge_cache_csv(
        HP,
        HEADER + A,
        HEADER + A + ours + C,
        HEADER + A + theirs,
        base_branch_side=side,
    )
    assert read(result) == read(HEADER + A + B + C)
    # By side, not by earliest timestamp: with the later row on the base
    # branch, the later row is the one kept.
    swapped = merge.merge_cache_csv(
        HP, HEADER + A, HEADER + A + theirs, HEADER + A + ours, base_branch_side=side
    )
    assert read(swapped) == read(HEADER + A + B_LATER)


def test_timestamp_only_collision_with_no_ancestor_file():
    assert read(
        merge.merge_cache_csv(
            HP, None, HEADER + B_LATER, HEADER + B, base_branch_side="theirs"
        )
    ) == read(HEADER + B)


@pytest.mark.parametrize(
    "changed",
    [
        term("HP:0000002", "different label"),
        term("HP:0000002", "different label", LATER),
        term("hp:0000002", "second", LATER),
    ],
)
def test_naming_the_base_branch_still_refuses_other_competing_fields(changed):
    for side in ("ours", "theirs"):
        with pytest.raises(merge.UnsafeMerge, match="competing rows"):
            merge.merge_cache_csv(
                HP,
                HEADER + A,
                HEADER + A + B,
                HEADER + A + changed,
                base_branch_side=side,
            )


def test_naming_the_base_branch_still_refuses_an_ancestor_timestamp_edit():
    restamped = term("HP:0000001", "first", LATER)
    with pytest.raises(merge.UnsafeMerge, match="changed ancestor"):
        merge.merge_cache_csv(
            HP,
            HEADER + A,
            HEADER + restamped,
            HEADER + A + B,
            base_branch_side="theirs",
        )


def test_unknown_base_branch_side_is_refused():
    with pytest.raises(merge.UnsafeMerge, match="base_branch_side"):
        merge.merge_cache_csv(
            HP, HEADER + A, HEADER + A, HEADER + A, base_branch_side="main"
        )


def test_enum_case_collision_across_tips_is_refused():
    with pytest.raises(merge.UnsafeMerge, match="competing rows"):
        merge.merge_cache_csv(
            ENUM, ENUM_HEADER, ENUM_HEADER + b"hgnc:10\n", ENUM_HEADER + b"HGNC:10\n"
        )


@pytest.mark.parametrize(
    "label", ["a, b", 'a "quoted" label', "β-cell", "a\nb", "a\rb", "a\r\nb"]
)
def test_csv_quoting_and_unicode_preserve_labels_exactly(label):
    unusual = term("HP:0000002", label)
    result = merge.merge_cache_csv(HP, HEADER + A, HEADER + A + unusual, HEADER + A + C)
    assert read(result) == read(HEADER + A + unusual + C)


def test_valid_alternative_quoting_is_semantically_identical():
    quoted = f'"HP:0000001","first","{STAMP}"'.encode()
    result = merge.merge_cache_csv(HP, HEADER + A, HEADER + quoted, HEADER + A)
    assert read(result) == read(HEADER + A)


@pytest.mark.parametrize(
    "bad",
    [
        b"",
        b"curie,label\n" + A,
        b"label,curie,retrieved_at\n" + A,
        b"curie,label,retrieved_at,extra\n" + A,
        b"\xef\xbb\xbf" + HEADER + A,
        HEADER + A + b"\n",
        HEADER + A + A,
        HEADER + A + term("hp:0000001", "first"),
        HEADER + term("GO:1", "wrong prefix"),
        HEADER + term("HP:1:2", "bad CURIE"),
        HEADER + term("HP:1\n", "newline in CURIE"),
        HEADER + term(" HP:1", "space in CURIE"),
        HEADER + term("HP:1", ""),
        HEADER + term("HP:1", " \t "),
        HEADER + term("HP:1", "label", ""),
        HEADER + term("HP:1", "label", "2026-09-16"),
        HEADER + term("HP:1", "label", "2026-99-16T12:34:56"),
        HEADER + b"HP:1,unquoted,comma," + STAMP.encode() + b"\n",
        HEADER + b'HP:1,bare"quote,' + STAMP.encode() + b"\n",
        HEADER + b'HP:1,"unclosed,' + STAMP.encode() + b"\n",
        HEADER + b'HP:1,"closed"junk,' + STAMP.encode() + b"\n",
        HEADER + term("HP:1", "nul\x00byte"),
        HEADER + b"HP:1,\xff," + STAMP.encode() + b"\n",
        HEADER + b"<<<<<<< HEAD\n" + A + b"=======\n" + B + b">>>>>>> main\n",
    ],
)
@pytest.mark.parametrize("side", ["base", "ours", "theirs"])
def test_every_blob_must_be_valid_even_if_unchanged_or_shared(bad, side):
    blobs = {"base": HEADER, "ours": HEADER, "theirs": HEADER}
    blobs[side] = bad
    with pytest.raises(merge.UnsafeMerge):
        merge.merge_cache_csv(HP, **blobs)


@pytest.mark.parametrize(
    "bad",
    [
        b"id\nHP:1\n",
        ENUM_HEADER + b"HP:1,label\n",
        ENUM_HEADER + b"HP:1\nHP:1\n",
        ENUM_HEADER + b"hgnc:10\nHGNC:10\n",
        ENUM_HEADER + b"HP:1:2\n",
        ENUM_HEADER + b'"HP:1\n"\n',
    ],
)
def test_malformed_enum_input_is_refused(bad):
    with pytest.raises(merge.UnsafeMerge):
        merge.merge_cache_csv(ENUM, ENUM_HEADER, bad, ENUM_HEADER)


@pytest.mark.parametrize(
    "path",
    [
        "cache/legacy.json",
        "cache/hp/hierarchy.csv",
        "cache/hp/other.csv",
        "references_cache/PMID_1.md",
        "pages/generated.html",
        "src/dismech/schema/dismech.yaml",
        "/cache/hp/terms.csv",
        "./cache/hp/terms.csv",
        "cache/../terms.csv",
        "cache/hp/../hp/terms.csv",
        "cache//hp/terms.csv",
        "cache/enums/nested/foo.csv",
        "cache/enums/../hp/terms.csv",
        "cache/enums/foo.csv\n",
        "cache/enums/foo.csv\x00",
        "cache\\hp\\terms.csv",
    ],
)
def test_unsupported_paths_are_refused_before_parsing(path):
    assert not merge.is_supported_cache_path(path)
    with pytest.raises(merge.UnsafeMerge, match="unsupported cache path"):
        merge.merge_cache_csv(path, None, b"", b"")


def test_enum_named_terms_is_still_single_column():
    path = "cache/enums/terms.csv"
    assert merge.merge_cache_csv(path, None, ENUM_HEADER, ENUM_HEADER) == ENUM_HEADER
    with pytest.raises(merge.UnsafeMerge):
        merge.merge_cache_csv(path, None, HEADER, HEADER)


@pytest.mark.parametrize(
    "prefix,curie", [("ncbitaxon", "NCBITaxon:9606"), ("hgnc", "hgnc:746")]
)
def test_actual_mixed_case_prefixes_are_supported(prefix, curie):
    row = term(curie, "label")
    result = merge.merge_cache_csv(
        f"cache/{prefix}/terms.csv", None, HEADER + row, HEADER
    )
    assert read(result) == read(HEADER + row)


# --- cache/mod_models/genotypes.csv: the third shape (#15395) -----------------

GENOTYPE_HEADER = b"curie,label,category,taxon,source_label,retrieved_at\n"
GENOTYPES = "cache/mod_models/genotypes.csv"


def genotype(
    curie,
    label,
    category="biolink:Genotype",
    taxon="NCBITaxon:10090",
    source_label=None,
    stamp=STAMP,
):
    stream = io.StringIO(newline="")
    csv.writer(stream, lineterminator="\r\n").writerow(
        [curie, label, category, taxon, source_label or label, stamp]
    )
    return stream.getvalue().encode("utf-8")


# A real row, copied from the committed cache: its label carries a comma inside
# a Tg(...) construct name, so it only survives as a quoted CSV field.
REAL_ARX = genotype(
    "MGI:3844352",
    "Arx<tm1Gldn>/Y Tg(mI56i-cre,-EGFP)1Kc/0",
    source_label=(
        "Arx<sup>tm1Gldn</sup>/Y Tg(mI56i-cre,-EGFP)1Kc/0  [background:] "
        "involves: 129/Sv * C57BL/6 * CD-1 * FVB/N"
    ),
    stamp="2026-10-23T13:08:48.081931",
)
REAL_ZFIN = genotype(
    "ZFIN:ZDB-FISH-150901-1", "dkc1<elu3/elu3>", taxon="NCBITaxon:7955"
)


def test_genotype_union_preserves_every_column_and_sorts():
    ours = GENOTYPE_HEADER + genotype("MGI:3038706", "Ror2<tm1Ymi>/Ror2<tm1Ymi>")
    theirs = GENOTYPE_HEADER + REAL_ARX
    result = merge.merge_cache_csv(GENOTYPES, GENOTYPE_HEADER, ours, theirs)
    rows = list(csv.reader(io.StringIO(result.decode())))
    assert rows[0] == merge.EXPECTED_GENOTYPE_HEADER
    assert [row[0] for row in rows[1:]] == ["MGI:3038706", "MGI:3844352"]
    # The comma inside the construct name survives the round trip intact.
    assert rows[2][1] == "Arx<tm1Gldn>/Y Tg(mI56i-cre,-EGFP)1Kc/0"
    assert rows[2][4].endswith("involves: 129/Sv * C57BL/6 * CD-1 * FVB/N")


def test_genotype_union_spans_two_model_organism_databases():
    ours = GENOTYPE_HEADER + REAL_ARX
    theirs = GENOTYPE_HEADER + REAL_ZFIN
    result = merge.merge_cache_csv(GENOTYPES, GENOTYPE_HEADER, ours, theirs)
    rows = list(csv.reader(io.StringIO(result.decode())))[1:]
    assert [row[0] for row in rows] == ["MGI:3844352", "ZFIN:ZDB-FISH-150901-1"]
    assert [row[3] for row in rows] == ["NCBITaxon:10090", "NCBITaxon:7955"]


def test_the_committed_genotype_cache_satisfies_the_merge_contract():
    """The real file on this branch must parse, or the job would refuse it."""
    blob = (ROOT / "cache/mod_models/genotypes.csv").read_bytes()
    result = merge.merge_cache_csv(GENOTYPES, blob, blob, blob)
    assert result == blob


@pytest.mark.parametrize(
    "changed",
    [
        genotype("MGI:3844352", "a different label"),
        genotype("MGI:3844352", "Arx<tm1Gldn>/Y", category="biolink:Gene"),
        genotype("MGI:3844352", "Arx<tm1Gldn>/Y", taxon="NCBITaxon:7955"),
        genotype("MGI:3844352", "Arx<tm1Gldn>/Y", source_label="other source"),
    ],
)
def test_genotype_competing_rows_never_choose_a_winner(changed):
    ours = GENOTYPE_HEADER + genotype("MGI:3844352", "Arx<tm1Gldn>/Y")
    with pytest.raises(merge.UnsafeMerge, match="competing rows"):
        merge.merge_cache_csv(
            GENOTYPES, GENOTYPE_HEADER, ours, GENOTYPE_HEADER + changed
        )
    # Naming the base branch must not buy a winner for any of these either.
    with pytest.raises(merge.UnsafeMerge, match="competing rows"):
        merge.merge_cache_csv(
            GENOTYPES,
            GENOTYPE_HEADER,
            ours,
            GENOTYPE_HEADER + changed,
            base_branch_side="ours",
        )


def test_genotype_timestamp_only_collision_keeps_the_base_branch_row():
    early = genotype(
        "MGI:3844352", "Arx<tm1Gldn>/Y", stamp="2026-10-23T13:08:48.081931"
    )
    late = genotype("MGI:3844352", "Arx<tm1Gldn>/Y", stamp="2026-12-18T09:00:00.000000")
    with pytest.raises(merge.UnsafeMerge, match="competing rows"):
        merge.merge_cache_csv(
            GENOTYPES, GENOTYPE_HEADER, GENOTYPE_HEADER + early, GENOTYPE_HEADER + late
        )
    for side, expected in (("ours", early), ("theirs", late)):
        result = merge.merge_cache_csv(
            GENOTYPES,
            GENOTYPE_HEADER,
            GENOTYPE_HEADER + early,
            GENOTYPE_HEADER + late,
            base_branch_side=side,
        )
        assert read(result) == read(GENOTYPE_HEADER + expected)


def test_genotype_deletion_is_never_resurrected_by_union():
    ancestor = GENOTYPE_HEADER + genotype("MGI:3844352", "Arx<tm1Gldn>/Y")
    with pytest.raises(merge.UnsafeMerge, match="deleted ancestor CURIE"):
        merge.merge_cache_csv(GENOTYPES, ancestor, GENOTYPE_HEADER, ancestor)


def test_genotype_ancestor_edits_are_refused():
    ancestor = GENOTYPE_HEADER + genotype("MGI:3844352", "Arx<tm1Gldn>/Y")
    edited = GENOTYPE_HEADER + genotype(
        "MGI:3844352", "Arx<tm1Gldn>/Y", stamp="2026-12-18T09:00:00.000000"
    )
    with pytest.raises(merge.UnsafeMerge, match="changed ancestor CURIE"):
        merge.merge_cache_csv(
            GENOTYPES, ancestor, edited, edited, base_branch_side="ours"
        )


@pytest.mark.parametrize(
    "bad,reason",
    [
        (
            b"MGI:3844352,label,biolink:Genotype,NCBITaxon:10090,"
            + STAMP.encode()
            + b"\n",
            "expected 6",
        ),
        (
            b"MGI:1,l,biolink:Genotype,NCBITaxon:10090,s,"
            + STAMP.encode()
            + b",extra\n",
            "expected 6",
        ),
        (
            genotype("HP:0000001", "not a model organism record"),
            "expected one of MGI, RGD, ZFIN",
        ),
        # Exact case: the canonical spelling is prescribed, so a mis-cased row
        # is a defect to fix by hand rather than a conflict to reconcile.
        (
            genotype("mgi:3844352", "lower-cased prefix"),
            "expected one of MGI, RGD, ZFIN",
        ),
        (
            genotype("Zfin:ZDB-FISH-1", "mis-cased prefix"),
            "expected one of MGI, RGD, ZFIN",
        ),
        (genotype("MGI:1", "x", taxon="ncbitaxon:10090"), "expected 'NCBITaxon'"),
        (genotype("notacurie", "x"), "not a PREFIX:LOCALID CURIE"),
        (genotype("MGI:1", "x", taxon="biolink:Genotype"), "expected 'NCBITaxon'"),
        (genotype("MGI:1", "x", taxon="10090"), "not a PREFIX:LOCALID CURIE"),
        (genotype("MGI:1", ""), "label is empty"),
        (genotype("MGI:1", "x", category=" "), "category is empty"),
        (genotype("MGI:1", "x", source_label=" "), "source_label is empty"),
        (genotype("MGI:1", "x", stamp="2026-12-18"), "missing its time component"),
        (genotype("MGI:1", "x", stamp="not-a-date"), "not a parseable ISO-8601"),
        (genotype("MGI:1", "x", stamp=""), "retrieved_at is empty"),
    ],
)
def test_malformed_genotype_input_is_refused(bad, reason):
    with pytest.raises(merge.UnsafeMerge, match=re.escape(reason)):
        merge.merge_cache_csv(GENOTYPES, None, GENOTYPE_HEADER + bad, GENOTYPE_HEADER)


def test_genotype_path_is_exact_and_not_a_directory_glob():
    assert merge.is_supported_cache_path(GENOTYPES)
    for path in (
        "cache/mod_models/other.csv",
        "cache/mod_models/genotypes.csv.bak",
        "cache/mod_models/nested/genotypes.csv",
        "cache/other/genotypes.csv",
    ):
        assert not merge.is_supported_cache_path(path)


def test_the_three_shapes_are_not_interchangeable():
    """A blob of one shape at another shape's path is refused on its header."""
    for path, wrong in (
        (GENOTYPES, HEADER + A),
        (GENOTYPES, ENUM_HEADER),
        (HP, GENOTYPE_HEADER + genotype("MGI:1", "x")),
        (ENUM, GENOTYPE_HEADER + genotype("MGI:1", "x")),
    ):
        with pytest.raises(merge.UnsafeMerge, match="expected header"):
            merge.merge_cache_csv(path, None, wrong, wrong)
