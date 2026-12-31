"""Tests for dismech.partition and the `dismech partition-entries` CLI."""

from __future__ import annotations

import csv
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from dismech import partition as part
from dismech.cli import app


def _ps(ps_id: str, label: str, predicate: str = "skos:exactMatch") -> dict:
    return {
        "omimps_mappings": [
            {"term": {"id": ps_id, "label": label}, "mapping_predicate": predicate}
        ]
    }


def _entry(name: str, data: dict | None = None) -> part.Entry:
    return part.Entry(name, Path(f"{name}.yaml"), {"name": name, **(data or {})})


@pytest.fixture
def kb() -> part.KB:
    entries = [
        _entry("Alpha", {"mappings": _ps("OMIMPS:100000", "Alpha series")}),
        _entry("Beta 1"),
        _entry("Beta 2"),
        _entry("Beta 3"),
        # tied to its series only through a subtype mapping
        _entry(
            "Gamma",
            {
                "has_subtypes": [
                    {
                        "name": "G1",
                        "mappings": _ps("OMIMPS:300000", "Gamma", "skos:broadMatch"),
                    }
                ]
            },
        ),
        # tied to the Beta series by grouping AND to Gamma by its own mapping
        _entry(
            "Bridge", {"mappings": _ps("OMIMPS:300000", "Gamma", "skos:relatedMatch")}
        ),
        _entry("Unmapped"),
    ]
    groupings = {
        "Betas": {
            "name": "Betas",
            "mappings": _ps("OMIMPS:200000", "Beta series"),
            "members": [
                {"member": "Beta 1", "member_type": "DISEASE"},
                {"member": "Nested", "member_type": "GROUPING"},
            ],
        },
        "Nested": {
            "name": "Nested",
            "members": [{"member": n} for n in ("Beta 2", "Beta 3", "Bridge")],
        },
    }
    return part.KB(entries, groupings)


def test_omim_ps_criterion_sources(kb):
    crit = part.CRITERIA["omim-ps"](kb)
    keys = {e.name: [k.id for k in crit(e)] for e in kb.entries}
    assert keys["Alpha"] == ["OMIMPS:100000"]
    assert keys["Beta 3"] == ["OMIMPS:200000"]  # via nested grouping
    assert keys["Gamma"] == ["OMIMPS:300000"]  # via subtype mapping
    assert keys["Bridge"] == ["OMIMPS:200000", "OMIMPS:300000"]
    assert keys["Unmapped"] == []


def test_overlapping_series_merge_into_one_unit(kb):
    units, unkeyed = part.build_units(kb.entries, part.CRITERIA["omim-ps"](kb))
    by_id = {u.id: [e.name for e in u.entries] for u in units}
    assert by_id == {
        "OMIMPS:100000": ["Alpha"],
        "OMIMPS:200000+OMIMPS:300000": [
            "Beta 1",
            "Beta 2",
            "Beta 3",
            "Bridge",
            "Gamma",
        ],
    }
    assert [e.name for e in unkeyed] == ["Unmapped"]


def _units(weights: list[int]) -> list[part.Unit]:
    return [
        part.Unit(f"U{i}", "", [_entry(f"U{i}-{j}") for j in range(w)])
        for i, w in enumerate(weights)
    ]


@pytest.mark.parametrize(
    "weights,people,spread",
    [
        ([5, 4, 3, 3, 2, 1], ["a", "b"], 0),
        ([1] * 10, ["a", "b", "c"], 1),
        ([10, 1, 1], ["a", "b"], 8),  # a unit is never split
    ],
)
def test_lpt_balance(weights, people, spread):
    out = part.partition(_units(weights), people)
    loads = [sum(u.weight for u in v) for v in out.values()]
    assert max(loads) - min(loads) == spread
    assert sum(len(v) for v in out.values()) == len(weights)


def test_seed_is_deterministic_and_matters():
    people = [f"p{i}" for i in range(5)]
    runs = {
        seed: {
            p: sorted(u.id for u in v)
            for p, v in part.partition(_units([1] * 10), people, seed=seed).items()
        }
        for seed in range(6)
    }
    assert runs[1] == {
        p: sorted(u.id for u in v)
        for p, v in part.partition(_units([1] * 10), people, seed=1).items()
    }
    assert len({str(r) for r in runs.values()}) > 1


def test_pluggable_weight():
    units = _units([1, 1, 1])
    units[0].label = "heavy"
    out = part.partition(
        units, ["a", "b"], weight=lambda u: 10 if u.label == "heavy" else 1
    )
    loads = sorted(sum(u.weight for u in v) for v in out.values())
    assert loads == [2, 10]


def test_duplicate_people_rejected():
    with pytest.raises(ValueError):
        part.partition(_units([1]), ["a", "a"])


def test_parse_people_file(tmp_path):
    f = tmp_path / "people.txt"
    f.write_text("participant-1\n\n# comment\n participant two \n")
    assert part.parse_people(str(f)) == ["participant-1", "participant two"]


MEMBERS_HEADER = (
    "# test table\n"
    "series_id\tseries_label\tseries_mondo_ids\tmember_omim_id\tmember_title"
    "\tmember_mondo_ids\tgenes\n"
)


def _write_kb(root: Path, kb: part.KB, members: str = "") -> None:
    (root / "justfile").write_text("")
    (root / "cache" / "omimps").mkdir(parents=True)
    (root / "cache" / "omimps" / "series_members.tsv").write_text(
        MEMBERS_HEADER + members
    )
    for sub in ("disorders", "groupings"):
        (root / "kb" / sub).mkdir(parents=True)
    for e in kb.entries:
        (root / "kb" / "disorders" / f"{e.name.replace(' ', '_')}.yaml").write_text(
            yaml.safe_dump(e.data)
        )
    for name, g in kb.groupings.items():
        (root / "kb" / "groupings" / f"{name}.yaml").write_text(yaml.safe_dump(g))


def test_cli_partition_entries(tmp_path, kb, monkeypatch):
    _write_kb(tmp_path, kb)
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    out = tmp_path / "out.tsv"
    summary = tmp_path / "summary.txt"
    result = CliRunner().invoke(
        app,
        [
            "partition-entries",
            "--people",
            "2",
            "-o",
            str(out),
            "--summary",
            str(summary),
            "--unassigned",
            str(tmp_path / "unassigned.txt"),
        ],
    )
    assert result.exit_code == 0, result.output
    rows = list(csv.DictReader(out.open(), delimiter="\t"))
    assert {r["entry_name"] for r in rows} == {e.name for e in kb.entries} - {
        "Unmapped"
    }
    assert {r["person"] for r in rows} == {"participant-1", "participant-2"}
    big = {r["person"] for r in rows if r["group_id"] == "OMIMPS:200000+OMIMPS:300000"}
    assert len(big) == 1  # the merged unit went to one person
    assert (tmp_path / "unassigned.txt").read_text() == "Unmapped\n"
    text = summary.read_text()
    assert "2 units, 6 entries assigned to 2 people; 1 of 7 entries" in text
    assert "spread: max 5 - min 1 = 4" in text


def test_cli_rejects_unknown_criterion(tmp_path, kb, monkeypatch):
    _write_kb(tmp_path, kb)
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    result = CliRunner().invoke(
        app, ["partition-entries", "--people", "participant-1", "--by", "nope"]
    )
    assert result.exit_code != 0


@pytest.fixture
def series_kb() -> part.KB:
    def subs(*rows: dict) -> dict:
        return {"has_subtypes": list(rows)}

    entries = [
        # disorder series with a pointer subtype and a term-linked subtype
        _entry(
            "Parent",
            subs(
                {"name": "P1", "curated_in": "Child_A"},
                {"name": "P2", "subtype_term": {"term": {"id": "MONDO:2"}}},
                {"name": "P3"},
            ),
        ),
        part.Entry("Child A", Path("Child_A.yaml"), {"name": "Child A"}),
        _entry("Child B", {"disease_term": {"term": {"id": "MONDO:2"}}}),
        # series grouping, with a nested grouping and a subtyped member
        _entry("Member 1", subs({"name": "x"}, {"name": "y"})),
        _entry("Member 2"),
        _entry("Member 3"),
        # cross-cut grouping members
        _entry("Cross 1"),
        _entry("Cross 2"),
        # one subtype only: not a series
        _entry("Single", subs({"name": "only"})),
    ]
    groupings = {
        "Series G": {
            "name": "Series G",
            "members": [
                {"member": "Member 1"},
                {"member": "Inner G", "member_type": "GROUPING"},
            ],
        },
        "Inner G": {
            "name": "Inner G",
            "members": [{"member": "Member 2"}, {"member": "Member 3"}],
        },
        "Theme X": {
            "name": "Theme X",
            "members": [{"member": "Cross 1"}, {"member": "Cross 2"}],
        },
        "Theme Y": {
            "name": "Theme Y",
            "members": [{"member": "Cross 2"}, {"member": "Child B"}],
        },
    }
    return part.KB(entries, groupings)


def test_series_groupings_exclude_cross_cuts(series_kb):
    assert part.series_groupings(series_kb.groupings) == {"Series G", "Inner G"}


def test_dismech_series_units(series_kb):
    crit = part.CRITERIA["dismech-series"](series_kb)
    units, unkeyed = part.build_units(series_kb.entries, crit)
    by_id = {u.id: [e.name for e in u.entries] for u in units}
    assert by_id == {
        "Parent": ["Child A", "Child B", "Parent"],
        "Series G": ["Member 1", "Member 2", "Member 3"],
    }
    assert sorted(e.name for e in unkeyed) == ["Cross 1", "Cross 2", "Single"]


def test_series_lists_written_per_participant(tmp_path, series_kb):
    crit = part.CRITERIA["dismech-series"](series_kb)
    units, _ = part.build_units(series_kb.entries, crit)
    assignment = part.partition(units, ["participant-1", "participant-2"])
    paths = part.write_series_lists(assignment, tmp_path / "lists")
    listed = sorted(line for p in paths for line in p.read_text().splitlines() if line)
    assert listed == ["Parent", "Series G"]
    assert {p.name for p in paths} == {"participant-1.txt", "participant-2.txt"}


def test_cli_dismech_series(tmp_path, series_kb, monkeypatch):
    _write_kb(tmp_path, series_kb)
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    result = CliRunner().invoke(
        app,
        [
            "partition-entries",
            "--people",
            "2",
            "--by",
            "dismech-series",
            "--thematic",
            "include",
            "-o",
            str(tmp_path / "out.tsv"),
            "--series-dir",
            str(tmp_path / "series"),
        ],
    )
    assert result.exit_code == 0, result.output
    assert sorted(p.name for p in (tmp_path / "series").iterdir()) == [
        "_thematic-series.tsv",
        "participant-1.txt",
        "participant-2.txt",
    ]


def test_cli_rejects_clashing_series_filenames(tmp_path, series_kb, monkeypatch):
    _write_kb(tmp_path, series_kb)
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    result = CliRunner().invoke(
        app,
        [
            "partition-entries",
            "--people",
            "Team A,team-a",
            "--by",
            "dismech-series",
            "--series-dir",
            str(tmp_path / "series"),
        ],
    )
    assert result.exit_code != 0
    assert not (tmp_path / "series").exists()


def test_series_link_files(tmp_path, series_kb):
    crit = part.CRITERIA["dismech-series"](series_kb)
    units, _ = part.build_units(series_kb.entries, crit)
    assignment = part.partition(units, ["participant-1"])
    paths = part.write_series_lists(assignment, tmp_path / "lists", links=True)
    assert sorted(p.name for p in paths) == [
        "participant-1.links.md",
        "participant-1.txt",
    ]
    lines = (tmp_path / "lists" / "participant-1.links.md").read_text().splitlines()
    names = (tmp_path / "lists" / "participant-1.txt").read_text().splitlines()
    assert len(lines) == len(names) == 2
    for name, line in zip(names, lines):
        assert line == f"- [{part._md_link_text(name)}]({part.session_link(name)})"


@pytest.mark.parametrize("series", ["Series A", "A + B", "Type 1/2 & more"])
def test_session_link_round_trips_prompt(series):
    from urllib.parse import parse_qs, urlsplit

    url = urlsplit(part.session_link(series))
    assert (url.scheme, url.netloc, url.path) == ("https", "claude.ai", "/code")
    query = parse_qs(url.query)
    assert query["repositories"] == ["monarch-initiative/dismech"]
    assert query["prompt"] == [part.session_prompt(series)]
    assert query["prompt"][0].startswith(
        f"Use the comprehensively-curate-phenotypic-series skill on the series: {series}."
    )
    assert f'just series-context "{series}"' in query["prompt"][0]
    assert "environment" not in query


def test_cli_links_require_series_dir(tmp_path, series_kb, monkeypatch):
    _write_kb(tmp_path, series_kb)
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    result = CliRunner().invoke(
        app, ["partition-entries", "--people", "2", "--by", "dismech-series", "--links"]
    )
    assert result.exit_code != 0


def test_cli_writes_link_files(tmp_path, series_kb, monkeypatch):
    _write_kb(tmp_path, series_kb)
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    result = CliRunner().invoke(
        app,
        [
            "partition-entries",
            "--people",
            "2",
            "--by",
            "dismech-series",
            "--thematic",
            "include",
            "-o",
            str(tmp_path / "out.tsv"),
            "--series-dir",
            str(tmp_path / "series"),
            "--links",
        ],
    )
    assert result.exit_code == 0, result.output
    assert sorted(p.name for p in (tmp_path / "series").iterdir()) == [
        "_links.tsv",
        "_thematic-series.tsv",
        "participant-1.links.md",
        "participant-1.txt",
        "participant-2.links.md",
        "participant-2.txt",
    ]
