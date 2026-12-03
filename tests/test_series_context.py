"""Tests for dismech.series_context, `dismech series-context`, and the thematic filter."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from dismech import partition as part
from dismech import series_context as sc
from dismech.cli import app

MEMBERS = (
    "# test table\n"
    + "\t".join(sc.COLUMNS)
    + "\n"
    + "OMIMPS:100000\tSeries One\tMONDO:1\tOMIM:100001\tseries one, type 1\tMONDO:11\tGENEA\n"
    + "OMIMPS:100000\tSeries One\tMONDO:1\tOMIM:100002\tseries one, type 2\tMONDO:12\tGENEB\n"
    + "OMIMPS:100000\tSeries One\tMONDO:1\tOMIM:100003\tseries one, type 3\tMONDO:13\tGENEC\n"
    + "OMIMPS:100000\tSeries One\tMONDO:1\tOMIM:100004\tseries one, type 4\tMONDO:14\tGENED\n"
)

AR = {"inheritance": [{"inheritance_term": {"term": {"id": "HP:0000007"}}}]}


def _entry(name: str, data: dict) -> part.Entry:
    return part.Entry(
        name, Path(f"{name.replace(' ', '_')}.yaml"), {"name": name, **data}
    )


@pytest.fixture
def kb() -> part.KB:
    entries = [
        # Mendelian series found through Mondo: its disease term is exactMatch
        # to OMIMPS:100000 in the table.
        _entry(
            "Series One",
            {
                **AR,
                "disease_term": {"term": {"id": "MONDO:1"}},
                "has_subtypes": [
                    # covers type 1 through a narrowMatch mapping
                    {
                        "name": "T1",
                        "subtype_term": {"term": {"id": "MONDO:91"}},
                        "mappings": {
                            "mondo_mappings": [
                                {
                                    "term": {"id": "MONDO:11"},
                                    "mapping_predicate": "skos:narrowMatch",
                                }
                            ]
                        },
                    },
                    # covers type 2 only by gene
                    {"name": "T2", "genes": [{"term": {"label": "GENEB"}}]},
                    # matches no OMIM member
                    {"name": "Extra", "subtype_term": {"term": {"id": "MONDO:99"}}},
                ],
            },
        ),
        # thematic grouping: none of its members is Mendelian
        _entry(
            "Cancer A",
            {
                "genetic": [
                    {"relationship_type": "CAUSATIVE", "variant_origin": "SOMATIC"}
                ]
            },
        ),
        _entry("Cancer B", {}),
        # a Mendelian subtyped disorder nested inside the thematic grouping
        _entry(
            "Kidney Cysts",
            {**AR, "has_subtypes": [{"name": "A"}, {"name": "B"}]},
        ),
        # Mendelian grouping by majority, with no phenotypic series
        _entry("Dys A", AR),
        _entry(
            "Dys B", {"genetic": [{"inheritance": [{"name": "X-linked inheritance"}]}]}
        ),
        _entry("Dys C", {}),
        # outside every series, but covers type 3 through a narrowMatch mapping
        _entry(
            "Type Three Disease",
            {
                "disease_term": {"term": {"id": "MONDO:93"}},
                "mappings": {
                    "mondo_mappings": [
                        {
                            "term": {"id": "MONDO:13"},
                            "mapping_predicate": "skos:narrowMatch",
                        }
                    ]
                },
            },
        ),
    ]
    groupings = {
        "Responsive Cancers": {
            "name": "Responsive Cancers",
            "members": [
                {"member": "Cancer A"},
                {"member": "Cancer B"},
                {"member": "Kidney Cysts"},
            ],
        },
        "Dysplasias": {
            "name": "Dysplasias",
            "members": [{"member": n} for n in ("Dys A", "Dys B", "Dys C")],
        },
    }
    return part.KB(entries, groupings)


@pytest.fixture
def index() -> sc.OmimpsIndex:
    return sc.read_members(io.StringIO(MEMBERS))


def test_series_omimps_from_mondo(kb, index):
    doc = kb.by_name()["Series One"].data
    assert sc.series_omimps(doc, index) == [
        ("OMIMPS:100000", "Mondo: MONDO:1 exactMatch OMIMPS:100000")
    ]


@pytest.mark.parametrize(
    "series,kind,reason",
    [
        ("Series One", "mendelian", "phenotypic series OMIMPS:100000"),
        ("Dysplasias", "mendelian", "2 of 3 entries Mendelian"),
        ("Responsive Cancers", "thematic", "1 of 3 entries Mendelian"),
    ],
)
def test_classify_series(kb, index, series, kind, reason):
    sx = part.build_series_index(kb)
    got = sc.classify_series(sx.resolve(series), sx, index)
    assert (got.kind, got.reason) == (kind, reason)


def test_series_context_table(kb, index):
    text = sc.series_context("series one", kb, index)  # name match ignores case
    rows = {
        line.split(" | ")[0].strip("| "): line
        for line in text.splitlines()
        if line.startswith("| OMIM:")
    }
    assert rows["OMIM:100001"].endswith("| in series | Series One → subtype T1 |")
    assert rows["OMIM:100002"].endswith(
        "| in series | Series One → subtype T2 (gene match) |"
    )
    # in the KB, but not under the series: show the file and how it matched
    assert rows["OMIM:100003"].endswith(
        "| entry elsewhere | Type Three Disease "
        "(`Type_Three_Disease.yaml`, skos:narrowMatch) |"
    )
    assert rows["OMIM:100004"].endswith("| no entry | no dismech entry yet |")
    assert (
        "OMIM members: 2 covered in the series, 1 with an entry elsewhere in "
        "kb/disorders (not in the series), 1 with no entry anywhere." in text
    )
    assert "- Series One → subtype Extra" in text
    # the series root names the series' own MONDO class, so it is not unmatched
    assert "- Series One (" not in text
    assert "Classification: mendelian (phenotypic series OMIMPS:100000)" in text


def test_series_context_without_omimps(kb, index):
    text = sc.series_context("Dysplasias", kb, index)
    assert "No OMIM phenotypic series" in text
    assert "## dismech entries and subtype rows in the series" in text
    assert "- Dys A (" in text


def test_series_context_unknown_name(kb, index):
    with pytest.raises(KeyError):
        sc.series_context("Nope", kb, index)


def _prompt(url: str) -> str:
    from urllib.parse import parse_qs, urlsplit

    return parse_qs(urlsplit(url).query)["prompt"][0]


def test_compact_context_lists_every_member(kb, index):
    ctx = sc.build_context("Series One", kb, index)
    text = sc.render_compact(ctx)
    assert (
        "| OMIM:100001 | series one, type 1 | in series | Series One → subtype T1 |"
        in text
    )
    assert "| OMIM:100003 | series one, type 3 | entry elsewhere | Type Three" in text
    assert "| OMIM:100004 | series one, type 4 | no entry | none |" in text
    assert "1 with an entry elsewhere" in text
    assert "- Series One → subtype Extra" in text
    assert "not shown" not in text


def test_compact_context_truncation_points_at_the_command(kb, index):
    ctx = sc.build_context("Series One", kb, index)
    text = sc.render_compact(ctx, limit=1)
    assert "OMIM:100001" in text
    assert "OMIM:100002" not in text
    # three members and the one unmatched subtype row are held back
    assert '4 more rows not shown: run `just series-context "Series One"`' in text


@pytest.mark.parametrize(
    ("cap", "mode"),
    [(100_000, "full"), (None, "compact"), (None, "truncated"), (200, "command")],
)
def test_fit_link_degrades_to_fit_the_cap(kb, index, cap, mode):
    ctx = sc.build_context("Series One", kb, index)
    full = len(sc.fit_link(ctx, 100_000).url)
    compact = len(
        part.session_link(ctx.name, sc.context_prompt(ctx.name, sc.render_compact(ctx)))
    )
    if cap is None:
        cap = full - 1 if mode == "compact" else compact - 1
    fitted = sc.fit_link(ctx, cap)
    assert fitted.mode == mode
    assert len(fitted.url) <= cap or mode == "command"
    prompt = _prompt(fitted.url)
    assert prompt.startswith(
        "Use the comprehensively-curate-phenotypic-series skill on the series: Series One."
    )
    if mode == "full":
        assert "| OMIM | Title | Gene(s) | MONDO | Status | dismech |" in prompt
    if mode == "truncated":
        assert 'more rows not shown: run `just series-context "Series One"`' in prompt
    if mode == "command":
        assert fitted.url == part.session_link("Series One")


def test_cli_links_embed_the_context(tmp_path, kb, monkeypatch):
    _write(tmp_path, kb)
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    result = CliRunner().invoke(
        app,
        [
            "partition-entries",
            "--people",
            "1",
            "--by",
            "dismech-series",
            "-o",
            str(tmp_path / "out.tsv"),
            "--series-dir",
            str(tmp_path / "series"),
            "--links",
        ],
    )
    assert result.exit_code == 0, result.output
    assert "session links (cap 8000 chars): full 3" in result.output
    rows = (tmp_path / "series" / "_links.tsv").read_text().splitlines()
    assert rows[0] == "series\tmode\tlength"
    assert {r.split("\t")[0] for r in rows[1:]} == {
        "Dysplasias",
        "Kidney Cysts",
        "Series One",
    }
    links = (tmp_path / "series" / "participant-1.links.md").read_text()
    assert "OMIM%3A100001" in links


def test_write_members_round_trip(index):
    out = io.StringIO()
    rows = sc.write_members(
        list(index.series.values()), {"omim": "o", "mondo": "m"}, out
    )
    assert rows == 4
    again = sc.read_members(io.StringIO(out.getvalue()))
    assert again.series == index.series


def _write(root: Path, kb: part.KB) -> None:
    (root / "justfile").write_text("")
    (root / "cache" / "omimps").mkdir(parents=True)
    (root / "cache" / "omimps" / "series_members.tsv").write_text(MEMBERS)
    for sub in ("disorders", "groupings"):
        (root / "kb" / sub).mkdir(parents=True)
    for e in kb.entries:
        (root / "kb" / "disorders" / e.path.name).write_text(yaml.safe_dump(e.data))
    for name, g in kb.groupings.items():
        (root / "kb" / "groupings" / f"{name.replace(' ', '_')}.yaml").write_text(
            yaml.safe_dump(g)
        )


def test_cli_series_context(tmp_path, kb, monkeypatch):
    _write(tmp_path, kb)
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    result = CliRunner().invoke(app, ["series-context", "Series One"])
    assert result.exit_code == 0, result.output
    assert "OMIM:100003" in result.output
    assert "`kb/disorders/Series_One.yaml`" in result.output
    bad = CliRunner().invoke(app, ["series-context", "Nope"])
    assert bad.exit_code != 0


@pytest.mark.parametrize(
    "thematic,assigned",
    [
        # the Mendelian series nested in the dropped thematic grouping is kept
        ("exclude", {"Series One", "Dysplasias", "Kidney Cysts"}),
        ("include", {"Series One", "Dysplasias", "Responsive Cancers"}),
    ],
)
def test_cli_thematic_filter(tmp_path, kb, monkeypatch, thematic, assigned):
    _write(tmp_path, kb)
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    series_dir = tmp_path / "series"
    result = CliRunner().invoke(
        app,
        [
            "partition-entries",
            "--people",
            "2",
            "--by",
            "dismech-series",
            "--thematic",
            thematic,
            "-o",
            str(tmp_path / "out.tsv"),
            "--series-dir",
            str(series_dir),
        ],
    )
    assert result.exit_code == 0, result.output
    with (tmp_path / "out.tsv").open() as f:
        groups = {row["group_label"] for row in csv.DictReader(f, delimiter="\t")}
    assert groups == assigned
    with (series_dir / "_thematic-series.tsv").open() as f:
        thematic_rows = list(csv.DictReader(f, delimiter="\t"))
    assert [r["series"] for r in thematic_rows] == ["Responsive Cancers"]
    assert "1 thematic series" in result.output


def test_cli_rejects_unknown_thematic_mode(tmp_path, kb, monkeypatch):
    _write(tmp_path, kb)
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
            "maybe",
        ],
    )
    assert result.exit_code != 0


def test_rows_without_trailing_fields_parse():
    text = (
        "\t".join(sc.COLUMNS)
        + "\nOMIMPS:2\tTwo\tMONDO:2\tOMIM:3\tthree\tMONDO:3\n"  # no genes column
        + "OMIMPS:4\tFour\n"  # series with no members and no MONDO id
    )
    index = sc.read_members(io.StringIO(text))
    assert index.series["OMIMPS:2"].members[0].genes == ()
    assert index.series["OMIMPS:4"].members == []
    out = io.StringIO()
    sc.write_members(list(index.series.values()), {}, out)
    assert not any(line.endswith("\t") for line in out.getvalue().splitlines())
