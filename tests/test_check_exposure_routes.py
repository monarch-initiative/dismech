"""Tests for scripts/check_exposure_routes.py on inline inputs."""

import importlib.util
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location(
    "check_exposure_routes", ROOT / "scripts" / "check_exposure_routes.py"
)
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)

VIA_INGESTION = ("ECTO:0080003", "exposure to lead in water via ingestion")


def _entry(term=None, routes=()):
    entry = {"name": "exposure"}
    if term:
        entry["exposure_term"] = {"term": {"id": term[0], "label": term[1]}}
    if routes:
        entry["exposure_classifications"] = {
            "exposure_route": [{"classification_value": r} for r in routes]
        }
    return entry


@pytest.mark.parametrize(
    "term,routes,expected",
    [
        (VIA_INGESTION, ("ORAL",), "AGREE"),
        # containment, not equality: a mixed-route exposure is fine
        (VIA_INGESTION, ("INHALATION", "ORAL"), "AGREE"),
        (VIA_INGESTION, ("INHALATION",), "DISAGREE"),
        (VIA_INGESTION, ("MULTIPLE",), "NONSPECIFIC"),
        (VIA_INGESTION, (), "LABEL_ONLY"),
        (("ECTO:1", "exposure to x via maternal"), ("LACTATIONAL",), "AGREE"),
        (("ECTO:1", "exposure to x via osmosis"), ("ORAL",), "UNRECOGNISED_ROUTE"),
        (("ECTO:1", "exposure to x"), ("ORAL",), "ENUM_ONLY"),
        (("ECTO:1", "exposure to x"), (), None),
        (None, ("ORAL",), "ENUM_ONLY"),
    ],
)
def test_classify(term, routes, expected):
    assert check.classify(_entry(term, routes)) == expected


@pytest.mark.parametrize("routes,code", [(("ORAL",), 0), (("DERMAL",), 1)])
def test_strict_exit_code(tmp_path, routes, code):
    path = tmp_path / "Example.yaml"
    path.write_text(
        yaml.safe_dump({"environmental": [_entry(VIA_INGESTION, routes)]})
    )
    assert check.main([str(path), "--strict"]) == code
    assert check.main([str(path)]) == 0


def test_schema_meanings_match_the_route_table():
    """Each value bound to an ExO route is one the label comparison accepts."""
    schema = yaml.safe_load(
        (
            ROOT
            / "src/dismech/schema/classifications/exposure_classification.yaml"
        ).read_text()
    )
    values = schema["enums"]["ExposureRouteEnum"]["permissible_values"]
    bound = {name: v for name, v in values.items() if v.get("meaning")}
    assert bound
    for name, value in bound.items():
        word = value["aliases"][0].removesuffix(" route")
        assert check.ROUTES[word] == {name}
