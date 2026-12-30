"""ProteomeXchange records can be hosted outside PRIDE."""

import sys
from pathlib import Path

import pytest
import yaml

from dismech.render import curie_to_url, render_disorder

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import verify_dataset_accessions as verifier  # isort: skip

CENTRAL = "https://proteomecentral.proteomexchange.org/api/proxi/v0.1/datasets/"
IPROX = "https://www.iprox.cn/proxi/datasets/"
PRIDE = "https://www.ebi.ac.uk/pride/ws/archive/v2/projects/"
ACCESSION = "PXD073681"


def _verify(accession):
    return verifier.verify_one(accession, {}, None, None, False)


def _mock_json(monkeypatch, responses):
    seen = []

    def fetch(url, throttle=None):
        seen.append(url)
        value = responses[url]
        if isinstance(value, Exception):
            raise value
        return value

    monkeypatch.setattr(verifier, "http_json", fetch)
    return seen


def _identifier(accession):
    return {"accession": "MS:1001919", "value": accession}


def test_consortium_accepts_a_central_record(monkeypatch):
    seen = _mock_json(
        monkeypatch,
        {
            CENTRAL + ACCESSION: {
                "identifiers": [_identifier(ACCESSION)],
                "datasetSummary": {"hostingRepository": "iProX"},
                "title": "A consortium dataset",
            }
        },
    )
    result = _verify("proteomexchange:pxd073681")
    assert (result.status, result.title, result.extra) == (
        verifier.OK,
        "A consortium dataset",
        {"repository": "iProX"},
    )
    assert seen == [CENTRAL + ACCESSION]


def test_consortium_falls_back_to_iprox_after_central_404(monkeypatch):
    seen = _mock_json(
        monkeypatch,
        {
            CENTRAL + ACCESSION: None,
            IPROX + ACCESSION: {
                "accession": _identifier(ACCESSION),
                "title": "An iProX dataset",
            },
        },
    )
    result = _verify(f"proteomexchange:{ACCESSION}")
    assert (result.status, result.extra) == (verifier.OK, {"repository": "iProX"})
    assert seen == [CENTRAL + ACCESSION, IPROX + ACCESSION]


@pytest.mark.parametrize(
    ("partner_response", "expected"),
    [
        (None, verifier.NOT_FOUND),
        (RuntimeError("partner unavailable"), verifier.ERROR),
        ({"accession": _identifier("PXD000001"), "title": "Wrong ID"}, verifier.ERROR),
        ({"accession": _identifier(ACCESSION)}, verifier.ERROR),
    ],
)
def test_missing_unavailable_and_invalid_partner_records_are_not_ok(
    monkeypatch, partner_response, expected
):
    _mock_json(
        monkeypatch, {CENTRAL + ACCESSION: None, IPROX + ACCESSION: partner_response}
    )
    assert _verify(f"proteomexchange:{ACCESSION}").status == expected


def test_central_outage_is_not_a_404(monkeypatch):
    seen = _mock_json(
        monkeypatch, {CENTRAL + ACCESSION: RuntimeError("central unavailable")}
    )
    assert _verify(f"proteomexchange:{ACCESSION}").status == verifier.ERROR
    assert seen == [CENTRAL + ACCESSION]


def test_central_identifier_mismatch_does_not_fall_back(monkeypatch):
    seen = _mock_json(
        monkeypatch,
        {
            CENTRAL + ACCESSION: {
                "identifiers": [_identifier("PXD000001")],
                "title": "Wrong ID",
            }
        },
    )
    assert _verify(f"proteomexchange:{ACCESSION}").status == verifier.ERROR
    assert seen == [CENTRAL + ACCESSION]


@pytest.mark.parametrize("accession", ["pride:PXD026182", "PXD026182"])
def test_explicit_pride_and_legacy_bare_pxd_still_use_pride(monkeypatch, accession):
    seen = _mock_json(monkeypatch, {PRIDE + "PXD026182": {"title": "A PRIDE dataset"}})
    assert _verify(accession).status == verifier.OK
    assert seen == [PRIDE + "PXD026182"]


def test_reader_links_use_central_unless_dataset_specifies_its_host(tmp_path: Path):
    curie = f"proteomexchange:{ACCESSION}"
    central_page = f"https://proteomecentral.proteomexchange.org/dataset/{ACCESSION}"
    partner_page = "https://www.iprox.org/page/project.html?id=IPX0015427000"
    assert curie_to_url(curie) == central_page
    assert curie_to_url("pride:PXD026182") == (
        "https://www.ebi.ac.uk/pride/archive/projects/PXD026182"
    )
    path = tmp_path / "Dataset_Disorder.yaml"
    out = tmp_path / "Dataset_Disorder.html"
    for source_url, expected in [
        (partner_page, partner_page),
        (None, central_page),
        ("javascript:alert(1)", central_page),
    ]:
        dataset = {"title": "Test dataset", "accession": curie}
        if source_url is not None:
            dataset["source_url"] = source_url
        path.write_text(
            yaml.safe_dump({"name": "Dataset Disorder", "datasets": [dataset]})
        )
        render_disorder(path, output_path=out)
        assert f'href="{expected}" target="_blank">{curie}</a>' in out.read_text()
