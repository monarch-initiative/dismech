"""Tests for the FDA surrogate endpoint table import.

The importer runs on a small workbook laid out like FDA's, so re-importing a
newer FDA table or remapping a row in ``kb/surrogate_endpoints/`` changes no
test. Only the closing sweep reads the committed collection, for properties
every import must have.
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path

import openpyxl
import pytest

from dismech.yaml_io import safe_load_path
from scripts.import_fda_surrogate_endpoints import TABLES, import_workbook

FDA_ENDPOINTS_PATH = Path("kb/surrogate_endpoints/fda_surrogate_endpoints.yaml")

HEADER = ("Disease or Use", "Patient Population", "Endpoint", "Approval", "Mechanism", "Age")
WORKBOOK_ROWS = {
    "ADULT_NONCANCER": [
        ("Alzheimer's disease", "Early AD", "Reduction in amyloid beta plaques", "Accelerated", "mAb"),
        ("Type 1 diabetes mellitus", "Stage 3", "C-peptide", "Accelerated", "mAb"),
        (None, None, None, None, None),
        ("Anemia", "Patients with sickle cell disease", "Hemoglobin", "Traditional", "Small molecule"),
        ("Example  Disease", "Adults", "Marker A", "Traditional", "Enzyme"),
        ("Smallpox vaccine", "Adults", "Antibody titer", "Traditional", "Vaccine"),
        ("Unmapped condition", "Adults", "Marker B", "Traditional", "Enzyme"),
    ],
    "ADULT_CANCER": [],
    "PEDIATRIC_NONCANCER": [
        ("Fabry disease", "Children", "GL-3 inclusions", "Accelerated", "Enzyme", "2 years and older"),
    ],
    "PEDIATRIC_CANCER": [
        ("Solid tumors", "Children", "Progression-free survival(PFS)§", "Accelerated/Traditional", "Agnostic*", "1 month"),
    ],
}


@pytest.fixture(scope="module")
def collection(tmp_path_factory) -> dict:
    tmp = tmp_path_factory.mktemp("fda")
    workbook = openpyxl.Workbook()
    workbook.remove(workbook.active)
    for sheet_name, config in TABLES.items():
        sheet = workbook.create_sheet(sheet_name)
        sheet.append(HEADER)
        for row in WORKBOOK_ROWS[config["code"]]:
            sheet.append(row)
    path = tmp / "table.xlsx"
    workbook.save(path)
    disorders = tmp / "disorders"
    disorders.mkdir()
    (disorders / "Example_Disease.yaml").write_text("name: Example Disease\n")
    return import_workbook(path, disorders, "2026-04-29", "2026-05-01")


@pytest.fixture(scope="module")
def by_endpoint(collection: dict) -> dict[str, dict]:
    return {row["surrogate_endpoint"]: row for row in collection["surrogate_endpoints"]}


def test_every_worksheet_row_is_imported(collection: dict) -> None:
    """All four worksheets are read; a blank row neither imports nor takes an id."""
    rows = collection["surrogate_endpoints"]
    assert Counter(row["source_table"] for row in rows) == {
        "ADULT_NONCANCER": 6,
        "PEDIATRIC_NONCANCER": 1,
        "PEDIATRIC_CANCER": 1,
    }
    adult = [row for row in rows if row["source_table"] == "ADULT_NONCANCER"]
    assert [row["row_id"][-3:] for row in adult] == [f"{i:03d}" for i in range(1, 7)]
    assert [row["source_row_number"] for row in adult] == [2, 3, 5, 6, 7, 8]


def test_approval_type_drives_clinical_benefit_linkage(by_endpoint: dict) -> None:
    """Approval type should drive the BEST-aligned clinical-benefit linkage."""
    found = {
        endpoint: (
            by_endpoint[endpoint]["approval_type"],
            by_endpoint[endpoint]["endpoint_validation_level"],
            by_endpoint[endpoint]["clinical_benefit_linkage"],
        )
        for endpoint in ("Reduction in amyloid beta plaques", "Hemoglobin")
    }
    assert found == {
        "Reduction in amyloid beta plaques": (
            "ACCELERATED",
            "REASONABLY_LIKELY_SURROGATE_ENDPOINT",
            "REASONABLY_LIKELY_TO_PREDICT_CLINICAL_BENEFIT",
        ),
        "Hemoglobin": (
            "TRADITIONAL",
            "VALIDATED_SURROGATE_ENDPOINT",
            "KNOWN_TO_PREDICT_CLINICAL_BENEFIT",
        ),
    }

    tumor_burden = next(
        row for name, row in by_endpoint.items() if name.startswith("Progression-free")
    )
    assert tumor_burden["approval_type"] == "ACCELERATED_OR_TRADITIONAL"
    assert tumor_burden["clinical_benefit_linkage"] == "CONTEXT_DEPENDENT"
    assert tumor_burden["footnotes"] == [
        "MECHANISM_AGNOSTIC",
        "TUMOR_BURDEN_CONTEXT_DEPENDENT",
    ]
    assert tumor_burden["age_range"] == "1 month"


@pytest.mark.parametrize(
    ("endpoint", "status", "diseases"),
    [
        ("C-peptide", "CURATED_DISMECH_MAPPING", ["Type I Diabetes"]),
        ("GL-3 inclusions", "EXACT_DISMECH_MATCH", ["Fabry disease"]),
        ("Marker A", "EXACT_DISMECH_MATCH", ["Example Disease"]),
        ("Hemoglobin", "CANDIDATE_DISMECH_MAPPING", ["Sickle Cell Disease"]),
        ("Antibody titer", "NOT_DISEASE_SPECIFIC", None),
        ("Marker B", "NEEDS_CURATION", None),
    ],
)
def test_rows_are_mapped_to_disease_entries(
    by_endpoint: dict, endpoint: str, status: str, diseases: list[str] | None
) -> None:
    row = by_endpoint[endpoint]
    assert row["mapping_status"] == status
    assert row.get("mapped_diseases") == diseases


def _assert_has_provenance(collection: dict) -> None:
    """Each imported row should preserve row-level FDA source provenance."""
    rows = collection["surrogate_endpoints"]
    required = {
        "row_id",
        "source_table",
        "source_sheet",
        "source_row_number",
        "disease_or_use",
        "patient_population",
        "surrogate_endpoint",
        "approval_type",
        "drug_mechanism_of_action",
        "endpoint_validation_level",
        "clinical_benefit_linkage",
        "clinical_benefit_linkage_basis",
        "context_of_use",
        "mapping_status",
        "source_url",
        "source_workbook_url",
        "source_workbook_sha256",
        "source_content_current_as_of",
        "retrieved_date",
    }

    assert collection["source_content_current_as_of"]
    assert collection["source_workbook_sha256"]
    assert all(required <= row.keys() for row in rows)
    assert len({row["row_id"] for row in rows}) == len(rows)


def test_imported_rows_have_required_provenance(collection: dict) -> None:
    _assert_has_provenance(collection)


def test_committed_collection_has_required_provenance() -> None:
    _assert_has_provenance(safe_load_path(FDA_ENDPOINTS_PATH))
