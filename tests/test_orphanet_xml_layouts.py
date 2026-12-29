"""The Orphanet source reads both Orphadata XML layouts, and refuses any other.

Orphadata's release dated 2026-12-14 renamed most elements below ``Disorder``.
The parser kept running against the old names and read every renamed field as
empty, so a rebuilt record lost its definition, inheritance, onset,
epidemiology, phenotypes and cross-references, and its gene rows came out as
dashes (dismech#22121). Three things are pinned here:

- records built from the current layout have every section, in the layout the
  committed ``references_cache/ORPHA_*.md`` files have;
- the layout served up to mid-2026 is still read;
- a file in neither layout stops the build with a message naming the file, and
  no cache file is written.

The current-layout fixtures are excerpts of the real product files; see
``tests/fixtures/orphadata_2026_12/README.md`` (Orphadata, CC BY 4.0).
"""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from typer.testing import CliRunner

from dismech.structured_sources import cli
from dismech.structured_sources.orphanet import (
    _PRODUCT_FILES,
    OrphanetSource,
    UnrecognisedBulkDataError,
)

FIXTURES = Path(__file__).parent / "fixtures" / "orphadata_2026_12"


@pytest.fixture(scope="module")
def current() -> OrphanetSource:
    src = OrphanetSource(FIXTURES)
    src.index()
    return src


def _body(src: OrphanetSource, code: str) -> str:
    return src.serialize(code).body


def _section(body: str, heading: str) -> list[str]:
    """The non-blank lines under ``## heading``."""
    lines = body.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]
    return [line for line in lines.splitlines() if line.strip()]


# ----- the current layout -----


def test_fixture_files_are_in_the_current_layout():
    for name in _PRODUCT_FILES:
        head = (FIXTURES / name).read_text(encoding="utf-8")[:600]
        assert "<NJDBOR " in head and 'model="legacy"' in head, name


def test_leaf_disorders_and_subtypes_are_indexed_and_groups_are_not(
    current: OrphanetSource,
):
    assert sorted(current.index(), key=int) == [
        "511",
        "558",
        "2108",
        "2109",
        "2266",
        "284963",
        "391330",
        "1793332",
    ]


def test_marfan_record_has_every_section_the_committed_record_has(
    current: OrphanetSource,
):
    """ORPHA:558 is the record the issue shows emptied."""
    body = _body(current, "558")

    assert body.startswith(
        "# ORPHA:558  Marfan syndrome\n\n"
        "**ORPHA:558** — Marfan syndrome (Disease, Disorder)\n"
    )
    assert _section(body, "Synonyms") == ["- MFS"]
    # Orphanet reworded this definition between the two releases.
    assert _section(body, "Definition") == [
        ("A rare systemic disease of connective tissue characterized by a variable "
        "combination of cardiovascular, musculo-skeletal, ophthalmic and pulmonary "
        "manifestations.")
    ]
    assert _section(body, "Inheritance") == ["- Autosomal dominant"]
    assert _section(body, "Natural history") == ["- Age of onset: All ages"]
    assert _section(body, "Epidemiology") == [
        "| Class | Region | Type | Source |",
        "|---|---|---|---|",
        "| 1-5 / 10 000 | Europe | Annual incidence | PMID:16325700 |",
        "| 1-5 / 10 000 | Europe | Point prevalence | EXPERT |",
        "| 1-9 / 100 000 | United Kingdom | Point prevalence | PMID:8151638 |",
        "| 1-5 / 10 000 | United Kingdom | Prevalence at birth | PMID:8151638 |",
        "| 1-5 / 10 000 | United States | Point prevalence | PMID:3788757 |",
        "| 1-5 / 10 000 | Worldwide | Point prevalence | PMID:20301510 |",
    ]
    phenotypes = _section(body, "Phenotypes")
    assert phenotypes[:2] == ["| HPO ID | Phenotype | Frequency |", "|---|---|---|"]
    assert "| HP:0002616 | Aortic root aneurysm | Very frequent (99-80%) |" in phenotypes
    assert len(phenotypes) > 50
    xrefs = _section(body, "Cross-references")
    assert xrefs[:2] == ["| Reference | Mapping |", "|---|---|"]
    assert "| MONDO:0007947 | Exact |" in xrefs
    assert "| ICD-10:Q87.4 | Exact |" in xrefs
    assert "| ICD-11:LD2B | Narrower |" in _section(
        _body(current, "2108"), "Cross-references"
    )
    assert "| OMIM:248600 | Broader |" in _section(
        _body(current, "511"), "Cross-references"
    )
    assert _section(body, "Source") == [
        ("Orphadata snapshot **2026-12-14** (`en_product1+4+6+9_prev+9_ages`). "
        "Licensed under [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/)."),
        ("[Orpha.net entry]"
        "(https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=558)"),
    ]


def test_sections_come_in_the_committed_order(current: OrphanetSource):
    headings = [
        line[3:] for line in _body(current, "2108").splitlines() if line.startswith("## ")
    ]
    assert headings == [
        "Synonyms",
        "Definition",
        "Inheritance",
        "Natural history",
        "Epidemiology",
        "Genes",
        "Phenotypes",
        "Cross-references",
        "Related disorders",
        "Source",
    ]


def test_gene_row_has_symbol_hgnc_and_association(current: OrphanetSource):
    """The row the issue shows as ``| - | chromodomain ... | - | - |``."""
    assert _section(_body(current, "2108"), "Genes") == [
        "| Symbol | Name | HGNC | Association |",
        "|---|---|---|---|",
        ("| CHD6 | chromodomain helicase DNA binding protein 6 | hgnc:19057 | "
        "Disease-causing germline mutation(s) (loss of function) in |"),
    ]
    assert "| FBN1 | fibrillin 1 | hgnc:3603 | Disease-causing germline mutation(s) in |" in (
        _body(current, "284963")
    )


def test_related_disorders_and_status_use_the_earlier_wording(
    current: OrphanetSource,
):
    severe = _body(current, "2109")
    assert (
        "**ORPHA:2109** — Severe Hallermann-Streiff syndrome "
        "(Malformation syndrome, Disorder)\n\n"
        "**Status:** Deprecated entity; Inactive"
    ) in severe
    row = (
        "| ORPHA:2109 | Severe Hallermann-Streiff syndrome | Moved to | "
        "ORPHA:2108 | Hallermann-Streiff syndrome |"
    )
    assert row in severe
    assert row in _body(current, "2108")

    obsolete = _body(current, "2266")
    assert "**Status:** Historical entity; Inactive; Obsolete entity" in obsolete
    assert "| Referred to | ORPHA:79373 | Ectodermal dysplasia syndrome |" in obsolete
    assert "**Status:**" not in _body(current, "558")


def test_prevalence_cells_keep_the_earlier_wording(current: OrphanetSource):
    msud = _section(_body(current, "511"), "Epidemiology")
    # A country, out of the capitals the current layout prints it in.
    assert (
        "| 1-9 / 1 000 000 | Taiwan, Province of China | Prevalence at birth | "
        "PMID:2056791 |"
    ) in msud
    # A continent, a non-PubMed reference, and expert validation with no reference.
    assert "| 1-9 / 1 000 000 | Europe | Point prevalence | OTHER |" in msud
    assert "| 1-9 / 1 000 000 | Worldwide | Prevalence at birth | EXPERT |" in msud
    # Neither a country nor a continent: the release names no region, so none
    # is printed.
    assert "| 1-5 / 10 000 | - | Prevalence at birth | PMID:33239050 |" in msud

    # "Family(ies)" and "Case(s)" are both the earlier "Cases/families" type;
    # several references on one row come in a stable order.
    assert _section(_body(current, "391330"), "Epidemiology")[2:] == [
        ("| - | Worldwide | Cases/families | "
        "PMID:24088043,PMID:24616189,PMID:25209159 |"),
        ("| <1 / 1 000 000 | Worldwide | Point prevalence | "
        "PMID:24088043,PMID:24616189,PMID:25209159 |"),
    ]
    types = {p[:2] for p in current.index()["391330"].prevalence}
    assert types == {("Cases/families", "Family(ies)"), ("Point prevalence", "")}
    assert "| OMIM:300910 | Not yet decided |" in _body(current, "391330")


def test_a_disorder_with_little_data_still_builds(current: OrphanetSource):
    """Absent sections are fine when Orphanet has nothing for the disorder."""
    body = _body(current, "2109")
    for heading in ("Definition", "Epidemiology", "Genes", "Phenotypes", "Inheritance"):
        assert f"## {heading}" not in body
    assert "## Cross-references" in body

    # A gene association that names no gene gives no gene row, not a dash row.
    assert "## Genes" not in _body(current, "1793332")


def test_no_cell_of_any_fixture_record_is_a_dash_where_data_exists(
    current: OrphanetSource,
):
    """No gene or phenotype row may come out without its identifying cell."""
    for code in current.index():
        body = _body(current, code)
        for line in body.splitlines():
            assert not line.startswith("| - |") or "## Epidemiology" in body, line
        for heading in ("Genes", "Phenotypes", "Cross-references"):
            if f"## {heading}" in body:
                assert all(not row.startswith("| - ") for row in _section(body, heading))


# ----- the layout served up to mid-2026 -----

_OLD_HEAD = '<?xml version="1.0" encoding="UTF-8"?>\n<JDBOR date="2026-06-23 07:53:50">\n'

OLD_PRODUCTS = {
    "en_product1.xml": _OLD_HEAD
    + """<DisorderList count="1"><Disorder id="17601">
  <OrphaCode>558</OrphaCode>
  <ExpertLink lang="en">http://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&amp;Expert=558</ExpertLink>
  <Name lang="en">Marfan syndrome</Name>
  <SynonymList count="1"><Synonym lang="en">MFS</Synonym></SynonymList>
  <DisorderType id="21394"><Name lang="en">Disease</Name></DisorderType>
  <DisorderGroup id="36547"><Name lang="en">Disorder</Name></DisorderGroup>
  <ExternalReferenceList count="1">
    <ExternalReference id="1">
      <Source>MONDO</Source><Reference>0007947</Reference>
      <DisorderMappingRelation id="21527"><Name lang="en">E (Exact mapping: the two concepts are equivalent)</Name></DisorderMappingRelation>
    </ExternalReference>
  </ExternalReferenceList>
  <SummaryInformationList count="1"><SummaryInformation id="2" lang="en">
    <TextSectionList count="1"><TextSection id="3" lang="en">
      <TextSectionType id="16907"><Name lang="en">Definition</Name></TextSectionType>
      <Contents>Marfan syndrome is a systemic disease of connective tissue.</Contents>
    </TextSection></TextSectionList>
  </SummaryInformation></SummaryInformationList>
</Disorder></DisorderList></JDBOR>
""",
    "en_product4.xml": _OLD_HEAD
    + """<HPODisorderSetStatusList count="1"><HPODisorderSetStatus id="1"><Disorder id="17601">
  <OrphaCode>558</OrphaCode>
  <HPODisorderAssociationList count="1"><HPODisorderAssociation id="4">
    <HPO id="5"><HPOId>HP:0002616</HPOId><HPOTerm>Aortic root aneurysm</HPOTerm></HPO>
    <HPOFrequency id="28405"><Name lang="en">Very frequent (99-80%)</Name></HPOFrequency>
    <DiagnosticCriteria/>
  </HPODisorderAssociation></HPODisorderAssociationList>
</Disorder></HPODisorderSetStatus></HPODisorderSetStatusList></JDBOR>
""",
    "en_product6.xml": _OLD_HEAD
    + """<DisorderList count="1"><Disorder id="17601">
  <OrphaCode>558</OrphaCode>
  <DisorderGeneAssociationList count="1"><DisorderGeneAssociation>
    <SourceOfValidation>1852208[PMID]</SourceOfValidation>
    <Gene id="6">
      <Name lang="en">fibrillin 1</Name><Symbol>FBN1</Symbol>
      <ExternalReferenceList count="1"><ExternalReference id="7">
        <Source>HGNC</Source><Reference>3603</Reference>
      </ExternalReference></ExternalReferenceList>
    </Gene>
    <DisorderGeneAssociationType id="17949"><Name lang="en">Disease-causing germline mutation(s) in</Name></DisorderGeneAssociationType>
  </DisorderGeneAssociation></DisorderGeneAssociationList>
</Disorder></DisorderList></JDBOR>
""",
    "en_product9_prev.xml": _OLD_HEAD
    + """<DisorderList count="1"><Disorder id="17601">
  <OrphaCode>558</OrphaCode>
  <PrevalenceList count="1"><Prevalence id="8">
    <Source>8151638[PMID]_[EXPERT]</Source>
    <PrevalenceType id="21205"><Name lang="en">Point prevalence</Name></PrevalenceType>
    <PrevalenceQualification id="21212"><Name lang="en">Value and class</Name></PrevalenceQualification>
    <PrevalenceClass id="21233"><Name lang="en">1-9 / 100 000</Name></PrevalenceClass>
    <PrevalenceGeographic id="1"><Name lang="en">United Kingdom</Name></PrevalenceGeographic>
  </Prevalence></PrevalenceList>
</Disorder></DisorderList></JDBOR>
""",
    "en_product9_ages.xml": _OLD_HEAD
    + """<DisorderList count="1"><Disorder id="17601">
  <OrphaCode>558</OrphaCode>
  <AverageAgeOfOnsetList count="1"><AverageAgeOfOnset id="9"><Name lang="en">All ages</Name></AverageAgeOfOnset></AverageAgeOfOnsetList>
  <AverageAgeOfDeathList count="1"><AverageAgeOfDeath id="10"><Name lang="en">adult</Name></AverageAgeOfDeath></AverageAgeOfDeathList>
  <TypeOfInheritanceList count="1"><TypeOfInheritance id="11"><Name lang="en">Autosomal dominant</Name></TypeOfInheritance></TypeOfInheritanceList>
</Disorder></DisorderList></JDBOR>
""",
}


def _write_old(data_dir: Path, **replacements: tuple[str, str]) -> Path:
    """Write the pre-2026-12 products; ``name=(old, new)`` edits one of them."""
    data_dir.mkdir(parents=True, exist_ok=True)
    for name, text in OLD_PRODUCTS.items():
        key = name.removesuffix(".xml")
        if key in replacements:
            old, new = replacements[key]
            assert old in text
            text = text.replace(old, new)
        (data_dir / name).write_text(text, encoding="utf-8")
    return data_dir


def test_the_earlier_layout_is_still_read(tmp_path: Path):
    body = _body(OrphanetSource(_write_old(tmp_path)), "558")

    assert _section(body, "Definition") == [
        "Marfan syndrome is a systemic disease of connective tissue."
    ]
    assert _section(body, "Inheritance") == ["- Autosomal dominant"]
    assert _section(body, "Natural history") == [
        "- Age of onset: All ages",
        "- Age of death: adult",
    ]
    assert _section(body, "Epidemiology")[2:] == [
        "| 1-9 / 100 000 | United Kingdom | Point prevalence | PMID:8151638,EXPERT |"
    ]
    assert _section(body, "Genes")[2:] == [
        "| FBN1 | fibrillin 1 | hgnc:3603 | Disease-causing germline mutation(s) in |"
    ]
    assert _section(body, "Phenotypes")[2:] == [
        "| HP:0002616 | Aortic root aneurysm | Very frequent (99-80%) |"
    ]
    assert _section(body, "Cross-references")[2:] == ["| MONDO:0007947 | Exact |"]


# ----- a layout that is neither -----


def _copy_current(data_dir: Path, product: str, *edits: tuple[str, str]) -> Path:
    """Copy the current-layout fixtures, applying ``(old, new)`` edits to one file."""
    shutil.copytree(FIXTURES, data_dir, ignore=shutil.ignore_patterns("*.md"))
    text = (data_dir / product).read_text(encoding="utf-8")
    for old, new in edits:
        assert old in text
        text = text.replace(old, new)
    (data_dir / product).write_text(text, encoding="utf-8")
    return data_dir


def _failure(data_dir: Path) -> UnrecognisedBulkDataError:
    with pytest.raises(UnrecognisedBulkDataError) as excinfo:
        OrphanetSource(data_dir).index()
    return excinfo.value


@pytest.mark.parametrize(
    ("product", "edits", "expected_in_message"),
    [
        pytest.param(
            "en_product4.xml",
            [("HpoDisorderAssociationList", "PhenotypeAssociationList")],
            "unknown element <PhenotypeAssociationList> below <Disorder>",
            id="a list under Disorder is renamed",
        ),
        pytest.param(
            "en_product4.xml",
            [
                ("<HpoDisorderAssociation ", "<PhenotypeAssociation "),
                ("</HpoDisorderAssociation>", "</PhenotypeAssociation>"),
            ],
            "unknown element <PhenotypeAssociation> below <HpoDisorderAssociationList>",
            id="the items of a list are renamed",
        ),
        pytest.param(
            "en_product6.xml",
            [("Smb>", "GeneSymbol>")],
            "unknown element <GeneSymbol> below <Gene>",
            id="a field is renamed",
        ),
        pytest.param(
            "en_product9_prev.xml",
            [("PrevalenceContinent", "PrevalenceRegion")],
            "unknown element <PrevalenceRegion> below <Prevalence>",
            id="an optional field is renamed",
        ),
        pytest.param(
            "en_product9_ages.xml",
            [("DisorderTypeOfInheritanceAssociationList", "InheritanceList")],
            "unknown element <InheritanceList> below <Disorder>",
            id="a list is renamed in the smallest product",
        ),
        pytest.param(
            "en_product1.xml",
            [('model="legacy"', 'model="v2"')],
            '<NJDBOR model="v2">',
            id="the root declares another model",
        ),
        pytest.param(
            "en_product1.xml",
            [("NJDBOR", "OrphaExport")],
            "root element <OrphaExport>",
            id="the root element is renamed",
        ),
        pytest.param(
            "en_product6.xml",
            [('<DisorderGeneAssociationList count="1">', '<DisorderGeneAssociationList count="3">')],
            '<DisorderGeneAssociationList count="3"> with 1 child element(s)',
            id="a list holds fewer items than it declares",
        ),
    ],
)
def test_an_unrecognised_layout_stops_the_build(
    tmp_path: Path,
    product: str,
    edits: list[tuple[str, str]],
    expected_in_message: str,
):
    exc = _failure(_copy_current(tmp_path / "data", product, *edits))

    assert exc.product == product
    assert product in str(exc)
    assert expected_in_message in str(exc)
    assert "Expected " in str(exc)


def test_a_list_removed_from_every_disorder_stops_the_build(tmp_path: Path):
    """Dropping an element is caught too, not only renaming it."""
    shutil.copytree(FIXTURES, tmp_path / "data", ignore=shutil.ignore_patterns("*.md"))
    path = tmp_path / "data" / "en_product9_ages.xml"
    text = path.read_text(encoding="utf-8")
    start = text.index("<DisorderTypeOfInheritanceAssociationList")
    end = text.index("</DisorderTypeOfInheritanceAssociationList>", start)
    path.write_text(
        text[:start] + text[end + len("</DisorderTypeOfInheritanceAssociationList>") :],
        encoding="utf-8",
    )

    exc = _failure(tmp_path / "data")

    assert exc.product == "en_product9_ages.xml"
    assert "has no <DisorderTypeOfInheritanceAssociationList>" in str(exc)


@pytest.mark.parametrize(
    ("product", "old", "new", "field"),
    [
        ("en_product6", "Symbol>", "Smbl>", "gene symbol"),
        ("en_product6", "DisorderGeneAssociationType", "AssociationKind", "gene association type"),
        ("en_product4", "HPOId>", "TermId>", "phenotype HPO id"),
        ("en_product9_prev", "PrevalenceGeographic", "Geography", "prevalence region"),
        ("en_product9_ages", "<Name lang=\"en\">All ages</Name>", "<Label>All ages</Label>", "age of onset"),
        ("en_product1", "<Contents>", "<Text>", "summary text section contents"),
    ],
)
def test_a_field_found_in_no_item_stops_the_build_in_the_earlier_layout_too(
    tmp_path: Path, product: str, old: str, new: str, field: str
):
    """The earlier layout has no element list to check against, so it relies on
    this: a field read from every item and found in none was renamed."""
    replacement = (old, new)
    if old.startswith("<Contents"):
        _write_old(tmp_path, **{product: replacement})
        path = tmp_path / f"{product}.xml"
        path.write_text(
            path.read_text(encoding="utf-8").replace("</Contents>", "</Text>"),
            encoding="utf-8",
        )
    else:
        _write_old(tmp_path, **{product: replacement})

    exc = _failure(tmp_path)

    assert exc.product == f"{product}.xml"
    assert f"{field}: read 1 and found a value in none" in str(exc)


def test_product1_with_no_disorders_stops_the_build(tmp_path: Path):
    _write_old(
        tmp_path, en_product1=("<Disorder id", "<Entity id")
    )
    path = tmp_path / "en_product1.xml"
    path.write_text(
        path.read_text(encoding="utf-8").replace("</Disorder>", "</Entity>"),
        encoding="utf-8",
    )

    assert "no <Disorder> with an <OrphaCode>" in str(_failure(tmp_path))


def test_cli_rebuild_names_the_file_and_writes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    """What a curator sees: exit 1, the file named, and no emptied record."""
    _copy_current(tmp_path / "orphadata", "en_product6.xml", ("Smb>", "GeneSymbol>"))
    monkeypatch.setattr(cli, "_data_dir", lambda: tmp_path)
    monkeypatch.setattr(OrphanetSource, "bulk_files", ())
    out = tmp_path / "out"

    result = CliRunner().invoke(
        cli.app, ["rebuild", "orphanet", "--id", "ORPHA:2108", "--cache-dir", str(out)]
    )

    assert result.exit_code == 1
    assert isinstance(result.exception, SystemExit)
    assert "en_product6.xml" in result.output
    assert "unknown element <GeneSymbol> below <Gene>" in result.output
    assert "No cache file was written" in result.output
    assert not list(out.glob("*.md"))


def test_cli_rebuild_from_the_current_layout_writes_a_full_record(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    shutil.copytree(FIXTURES, tmp_path / "orphadata", ignore=shutil.ignore_patterns("*.md"))
    monkeypatch.setattr(cli, "_data_dir", lambda: tmp_path)
    monkeypatch.setattr(OrphanetSource, "bulk_files", ())
    out = tmp_path / "out"

    result = CliRunner().invoke(
        cli.app, ["rebuild", "orphanet", "--id", "ORPHA:558", "--cache-dir", str(out)]
    )

    assert result.exit_code == 0, result.output
    text = (out / "ORPHA_558.md").read_text(encoding="utf-8")
    for heading in (
        "Definition",
        "Inheritance",
        "Natural history",
        "Epidemiology",
        "Phenotypes",
        "Cross-references",
    ):
        assert f"## {heading}" in text
