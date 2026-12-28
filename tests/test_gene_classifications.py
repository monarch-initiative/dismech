"""Regression tests for the gene-classification collections under ``kb/gene_classifications/``.

These are transcriptions of external gene-classification systems (see
``GeneClassificationCollection``). The tests check the structural contract and
the things that silently go wrong in a scraped transcription: values that are
not members of the declared enum, CURIEs in the wrong prefix casing, duplicated
genes, and the symbol-resolution regressions described in
``scripts/fetch_nmd_gene_table.py``.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest
from linkml_runtime.utils.schemaview import SchemaView

from dismech.yaml_io import safe_load_path


def _load_scraper():
    """Import the scraper by path; ``scripts/`` is not an importable package."""
    spec = importlib.util.spec_from_file_location(
        "fetch_nmd_gene_table", Path("scripts/fetch_nmd_gene_table.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SCHEMA_PATH = Path("src/dismech/schema/dismech.yaml")
GENE_CLASSIFICATION_DIR = Path("kb/gene_classifications")

#: Classification system identifier -> the enum its ``values`` are drawn from.
SYSTEM_ENUMS = {"GENE_TABLE_NMD": "GeneTableNMDGroupEnum"}

COLLECTION_PATHS = sorted(GENE_CLASSIFICATION_DIR.glob("*.yaml"))


@pytest.fixture(scope="module")
def schema_view() -> SchemaView:
    return SchemaView(str(SCHEMA_PATH))


def _collection(path: Path) -> dict:
    return safe_load_path(path)


def test_gene_classification_directory_is_not_empty() -> None:
    assert COLLECTION_PATHS, f"no collections found under {GENE_CLASSIFICATION_DIR}"


@pytest.mark.parametrize("path", COLLECTION_PATHS, ids=lambda p: p.stem)
def test_collection_has_source_provenance(path: Path) -> None:
    """Provenance lives at file level, so every collection must carry it."""
    collection = _collection(path)
    for field in (
        "name",
        "classification_system",
        "source_url",
        "retrieved_date",
        "genes",
    ):
        assert collection.get(field), f"{path.name} is missing {field}"
    assert collection["classification_system"] in SYSTEM_ENUMS, (
        f"{path.name} declares unknown classification_system "
        f"{collection['classification_system']!r}; add it to SYSTEM_ENUMS "
        "together with the enum its values come from"
    )


@pytest.mark.parametrize("path", COLLECTION_PATHS, ids=lambda p: p.stem)
def test_collection_values_are_enum_members(
    path: Path, schema_view: SchemaView
) -> None:
    """Every value must be a permissible value of the declared enum.

    ``GeneClassification.values`` has range ``string`` because each collection
    draws from a different enum, so this is the check that keeps it honest.
    """
    collection = _collection(path)
    enum_name = SYSTEM_ENUMS[collection["classification_system"]]
    permissible = set(schema_view.get_enum(enum_name).permissible_values)

    bad: list[str] = []
    for row in collection["genes"]:
        label = row["gene"]["term"]["id"]
        assert row.get("values"), f"{path.name}: {label} has no values"
        for value in row["values"]:
            if value not in permissible:
                bad.append(f"{label}: {value!r}")
    assert not bad, f"{path.name}: values not in {enum_name}: {bad}"


@pytest.mark.parametrize("path", COLLECTION_PATHS, ids=lambda p: p.stem)
def test_collection_genes_are_unique_and_well_formed(path: Path) -> None:
    """One row per gene, each bound to a lowercase-prefixed HGNC CURIE.

    dismech uses the lowercase ``hgnc:`` prefix (see CLAUDE.md); an uppercase
    one silently fails term validation.
    """
    collection = _collection(path)
    seen: dict[str, str] = {}
    for row in collection["genes"]:
        term = row["gene"]["term"]
        curie, label = term["id"], term["label"]
        assert curie.startswith("hgnc:"), (
            f"{path.name}: {curie} is not a lowercase hgnc: CURIE"
        )
        assert curie not in seen, (
            f"{path.name}: {curie} appears twice ({seen[curie]} and {label}); "
            "rows for one gene should be merged, not repeated"
        )
        seen[curie] = label
        assert row["gene"]["preferred_term"] == label
        # A source_label is only meaningful when it differs from the approved symbol.
        assert row.get("source_label") != label


def test_run_together_symbols_prefer_an_approved_symbol() -> None:
    """Guard the two symbol-resolution regressions the scraper was built around.

    The gene table renders a gene cell as symbol-plus-protein-name with no
    separator, so resolution is by prefix. Matching on length alone picks
    ``LAMB2L`` (a pseudogene alias) over LAMB2, and ``ARA`` (an ABCC6 alias)
    over AR.
    """
    resolve = _load_scraper().resolve_symbol
    approved = {"AR": ("hgnc:644", "AR"), "LAMB2": ("hgnc:6487", "LAMB2")}
    secondary = {"ARA": ("hgnc:57", "ABCC6"), "LAMB2L": ("hgnc:6488", "LAMB2P1")}

    assert resolve("ARAndrogen receptor", approved, secondary) == ("AR", approved["AR"])
    assert resolve("LAMB2Laminin, beta 2", approved, secondary) == (
        "LAMB2",
        approved["LAMB2"],
    )


def test_collection_membership_is_set_valued() -> None:
    """A gene appears once, with one value per clinically distinct presentation.

    This is the property that makes gene classification a separate axis from
    disease classification: TTN sits in several groups, DMPK in one.
    """
    scraper = _load_scraper()
    approved = {"TTN": ("hgnc:12403", "TTN"), "DMPK": ("hgnc:2933", "DMPK")}
    secondary = {"DM1": approved["DMPK"]}

    collection, unresolved = scraper.build_collection(
        # Two cells for DMPK, one under a retired symbol, merge into one row.
        {"TTNTitin": {1, 4, 10}, "DMPKMyotonin": {5}, "DM1Myotonin": {5}, "??": {1}},
        approved,
        secondary,
        version="GT_NMD 2026",
        current_as_of="2026-05-18",
        retrieved="2026-06-01",
    )

    values = {
        row["gene"]["term"]["label"]: row["values"] for row in collection["genes"]
    }
    assert values == {
        "TTN": [scraper.GROUPS[g] for g in (1, 4, 10)],
        "DMPK": [scraper.GROUPS[5]],
    }
    # A symbol nothing resolves is reported in the notes, never dropped silently.
    assert unresolved == ["??"]
    assert "??" in collection["notes"]


def test_group_coordinates_are_read_only_inside_parentheses() -> None:
    """Coordinates are parenthesised; decimals in disease or locus names are not.

    TAZ is listed with its old locus designation "G4.5". A bare
    ``\\d{1,2}\\.\\d+`` scan over the whole cell reads that as group 4 and puts
    TAFAZZIN -- a cardioskeletal myopathy with proximal weakness -- into distal
    myopathies. This is the exact cell text from the live table.
    """
    parse = _load_scraper().parse_group_coordinates

    taz_cell = (
        "* Barth syndrome - BTHS (10.103, 10.90)"
        "* Endocardial fibroelastosis-2 - G4.5 (10.103, 10.90)"
        "* Noncompaction of left ventricular myocardium, isolated - INVM (10.103, 10.90)"
    )
    assert parse(taz_cell) == {10}, "G4.5 must not be read as a group coordinate"

    # A genuinely multi-group cell still parses every coordinate.
    assert parse("* A - X (4.4, 1.2)* B - Y (10.9)") == {1, 4, 10}
    # Out-of-range group numbers are dropped rather than emitted.
    assert parse("* C - Z (99.1)") == set()


def test_short_symbols_resolve_only_via_the_allow_list() -> None:
    """The resolution floor must make an unhandled pattern loud, not silent.

    Without a minimum prefix length, resolution walks down to a one- or
    two-letter match and `None` becomes unreachable, so a mis-resolution looks
    exactly like a correct one. KY (kyphoscoliosis peptidase) is the worked
    case: it is a real two-letter symbol in the table and is allow-listed.
    """
    scraper = _load_scraper()
    approved = {"KY": ("hgnc:21208", "KY"), "ZZ": ("hgnc:99999", "ZZ")}

    resolved = scraper.resolve_symbol("KYKyphoscoliosis peptidase", approved, {})
    assert resolved is not None and resolved[1][1] == "KY"

    # Same shape, but not allow-listed: must fail rather than resolve.
    assert scraper.resolve_symbol("ZZSome protein", approved, {}) is None


def test_header_assertion_covers_every_positional_column() -> None:
    """The header guard must cover every column read by index, including cells[2].

    The scraper takes the gene from ``cells[0]`` and the coordinates from
    ``cells[2]``. Asserting only the first two headers would let a column
    inserted at position 2 pass while silently changing what is parsed as
    coordinates -- the exact failure the assertion exists to prevent.
    """
    scraper = _load_scraper()
    assert len(scraper._EXPECTED_HEADER) >= 3, (
        "header assertion must cover cells[2], the coordinate column"
    )
    assert "allelic disease phenotypes" in scraper._EXPECTED_HEADER[2]


def test_short_symbol_allow_list_has_no_unreachable_entries() -> None:
    """Only symbols shorter than the floor are ever consulted.

    An entry at or above ``_MIN_SYMBOL_LEN`` is dead config: the floor never
    rejects a prefix that long, so the allow-list is not read for it.
    """
    scraper = _load_scraper()
    unreachable = sorted(
        s for s in scraper._SHORT_SYMBOLS if len(s) >= scraper._MIN_SYMBOL_LEN
    )
    assert not unreachable, (
        f"_SHORT_SYMBOLS entries never consulted (len >= "
        f"{scraper._MIN_SYMBOL_LEN}): {unreachable}"
    )
