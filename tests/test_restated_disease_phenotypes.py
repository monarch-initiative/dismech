"""Census of phenotype rows that only restate the entry's disease (issue #21635)."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from check_restated_disease_phenotypes import find_matches, main, normalise


def _entry(**phenotype):
    return {
        "name": "Example-Related Retinopathy",
        "synonyms": ["Example's retinal dystrophy"],
        "disease_term": {"term": {"id": "MONDO:0000001", "label": "example disease"}},
        "phenotypes": [phenotype],
    }


def test_normalise_ignores_case_punctuation_and_apostrophes():
    assert normalise("Example\u2019s  Retinal-Dystrophy") == normalise(
        "examples retinal dystrophy"
    )


@pytest.mark.parametrize(
    ("row", "field_name", "source"),
    [
        ({"name": "example related retinopathy"}, "name", "name"),
        ({"name": "Examples Retinal Dystrophy"}, "name", "synonym"),
        (
            {"name": "Row", "phenotype_term": {"preferred_term": "Example Disease"}},
            "preferred_term",
            "disease_term",
        ),
    ],
)
def test_matches_name_synonym_and_disease_term_label(row, field_name, source):
    [match] = find_matches(_entry(**row), "x.yaml")
    assert (match.matched_field, match.matched_against) == (field_name, source)
    assert match.connected is False


def test_narrower_feature_is_not_a_match():
    assert find_matches(_entry(name="Retinal dystrophy"), "x.yaml") == []


def test_connected_match_is_reported_as_connected():
    data = _entry(name="Example disease")
    data["pathophysiology"] = [
        {"name": "Lesion", "downstream": [{"target": "Example disease"}]}
    ]
    [match] = find_matches(data, "x.yaml")
    assert match.connected is True


def test_name_shared_with_another_section_is_not_connected_without_an_edge():
    data = _entry(name="Example disease")
    data["treatments"] = [{"name": "Example disease"}]
    [match] = find_matches(data, "x.yaml")
    assert match.connected is False


def test_unreadable_path_exits_2(tmp_path):
    assert main([str(tmp_path / "missing.yaml")]) == 2
