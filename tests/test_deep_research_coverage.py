"""Tests for deep-research provider coverage reporting."""

from __future__ import annotations

import importlib.util
import sys
from io import StringIO
from pathlib import Path

ROOT = Path(__file__).parent.parent
SCRIPT_PATH = ROOT / "scripts" / "deep_research_coverage.py"
SPEC = importlib.util.spec_from_file_location("deep_research_coverage", SCRIPT_PATH)
assert SPEC and SPEC.loader
deep_research_coverage = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = deep_research_coverage
SPEC.loader.exec_module(deep_research_coverage)


def write_report(path: Path, provider: str, end_time: str, citation_count: int) -> None:
    path.write_text(
        f"""---
provider: {provider}
end_time: '{end_time}'
citation_count: {citation_count}
---

## Output
""",
        encoding="utf-8",
    )


def test_build_coverage_reports_one_row_per_disorder(tmp_path: Path) -> None:
    kb_dir = tmp_path / "kb" / "disorders"
    research_dir = tmp_path / "research"
    kb_dir.mkdir(parents=True)
    research_dir.mkdir()
    (kb_dir / "Foo_Disease.yaml").write_text(
        "name: Foo Disease\ncategory: Genetic\n", encoding="utf-8"
    )
    (kb_dir / "Bar_Disease.yaml").write_text(
        "name: Bar Disease\ncategory: Complex\n", encoding="utf-8"
    )
    (kb_dir / "Old_Disease.history.yaml").write_text(
        "name: Old Disease\n", encoding="utf-8"
    )

    falcon = research_dir / "Foo_Disease-deep-research-falcon.md"
    openscientist = research_dir / "Foo_Disease-deep-research-openscientist.md"
    write_report(falcon, "falcon", "2026-05-01T00:00:00", 3)
    write_report(openscientist, "openscientist", "2026-05-02T00:00:00", 4)
    Path(f"{falcon}.citations.md").write_text("PMID:1\n", encoding="utf-8")
    Path(f"{openscientist}.citations.md").write_text("", encoding="utf-8")
    (research_dir / "Foo_Disease-deep-research-fallback.citations.md").write_text(
        "PMID:2\n", encoding="utf-8"
    )
    write_report(
        research_dir / "com_Foo__Bar-deep-research-falcon.md",
        "falcon",
        "2026-05-03T00:00:00",
        1,
    )

    rows = deep_research_coverage.build_coverage(kb_dir, research_dir)

    assert [row.disorder.slug for row in rows] == ["Bar_Disease", "Foo_Disease"]
    foo = next(row for row in rows if row.disorder.slug == "Foo_Disease")
    assert foo.providers == ("falcon", "openscientist")
    assert foo.report_count == 2
    assert foo.citation_file_count == 1
    assert foo.latest_report.provider == "openscientist"


def test_status_output_is_tsv_with_comment_summary(tmp_path: Path) -> None:
    kb_dir = tmp_path / "kb" / "disorders"
    research_dir = tmp_path / "research"
    kb_dir.mkdir(parents=True)
    research_dir.mkdir()
    (kb_dir / "Foo_Disease.yaml").write_text("name: Foo Disease\n", encoding="utf-8")
    (kb_dir / "Bar_Disease.yaml").write_text("name: Bar Disease\n", encoding="utf-8")
    write_report(
        research_dir / "Foo_Disease-deep-research-openscientist.md",
        "openscientist",
        "2026-05-02T00:00:00",
        4,
    )

    rows = deep_research_coverage.build_coverage(kb_dir, research_dir)
    out = StringIO()
    deep_research_coverage.write_status(
        rows,
        rows,
        target_provider="openscientist",
        missing_provider=None,
        out=out,
        include_summary=True,
    )

    lines = out.getvalue().splitlines()
    assert lines[0].split("\t")[:4] == [
        "disorder",
        "name",
        "category",
        "providers",
    ]
    assert "\ttarget_provider\thas_target_provider\t" in lines[0]
    assert len(lines[0].split("\t")) == len(lines[1].split("\t"))
    assert any(line.startswith("# provider\topenscientist\t1\t1\t0") for line in lines)
    assert any(line == "# target_provider_missing\t1" for line in lines)


def test_missing_provider_filter_and_research_commands(tmp_path: Path) -> None:
    kb_dir = tmp_path / "kb" / "disorders"
    research_dir = tmp_path / "research"
    kb_dir.mkdir(parents=True)
    research_dir.mkdir()
    (kb_dir / "Foo_Disease.yaml").write_text("name: Foo Disease\n", encoding="utf-8")
    (kb_dir / "Bar_Disease.yaml").write_text("name: Bar Disease\n", encoding="utf-8")
    write_report(
        research_dir / "Foo_Disease-deep-research-openscientist.md",
        "openscientist",
        "2026-05-02T00:00:00",
        4,
    )

    rows = deep_research_coverage.build_coverage(kb_dir, research_dir)
    missing = deep_research_coverage.filter_rows(
        rows,
        missing_provider="openscientist",
    )

    assert [row.disorder.slug for row in missing] == ["Bar_Disease"]
    assert deep_research_coverage.build_research_command(
        "openscientist", "Bar_Disease", ["--param", "max_iterations=1"]
    ) == [
        "just",
        "research-disorder",
        "openscientist",
        "Bar_Disease",
        "--param",
        "max_iterations=1",
    ]
    assert deep_research_coverage.build_research_command(
        "cyberian-codex", "Bar_Disease", []
    ) == ["just", "research-disorder-cyberian-codex", "Bar_Disease"]


def test_run_missing_dry_run_writes_attempt_report(tmp_path: Path) -> None:
    kb_dir = tmp_path / "kb" / "disorders"
    research_dir = tmp_path / "research"
    output_dir = tmp_path / "output"
    kb_dir.mkdir(parents=True)
    research_dir.mkdir()
    (kb_dir / "Foo_Disease.yaml").write_text("name: Foo Disease\n", encoding="utf-8")

    rows = deep_research_coverage.build_coverage(kb_dir, research_dir)
    status = deep_research_coverage.run_missing(
        rows,
        provider="openscientist",
        research_dir=research_dir,
        output_dir=output_dir,
        max_disorders=None,
        only=None,
        dry_run=True,
        timeout_seconds=1,
        stop_on_error=False,
        extra_args=[],
    )

    assert status == 0
    reports = list(output_dir.glob("deep_research_missing_openscientist_*.tsv"))
    assert len(reports) == 1
    assert "DRY_RUN" in reports[0].read_text(encoding="utf-8")


def test_run_missing_parser_keeps_wrapper_args_separate_from_research_args() -> None:
    args = deep_research_coverage.parse_args(
        [
            "run-missing",
            "openscientist",
            "--dry-run",
            "--max-disorders",
            "2",
            "--",
            "--param",
            "max_iterations=1",
        ]
    )

    assert args.provider == "openscientist"
    assert args.dry_run is True
    assert args.max_disorders == 2
    assert args.research_args == ["--param", "max_iterations=1"]


def _unmatched_tree(tmp_path: Path) -> tuple[Path, Path, Path]:
    """A kb with one report under each kind of key the summary tells apart."""
    kb_dir = tmp_path / "kb" / "disorders"
    groupings = tmp_path / "kb" / "groupings"
    research_dir = tmp_path / "research"
    stubs_dir = tmp_path / "stubs"
    for directory in (kb_dir, groupings, research_dir, stubs_dir):
        directory.mkdir(parents=True)
    for slug in ("Foo_Disease", "ATRX_Syndrome", "Ehlers-Danlos_Syndrome"):
        (kb_dir / f"{slug}.yaml").write_text(f"name: {slug}\n", encoding="utf-8")
    (groupings / "Foo_Group.yaml").write_text("name: Foo Group\n", encoding="utf-8")
    (stubs_dir / "Queued_Disease.yaml").write_text("label: queued\n", encoding="utf-8")
    for key in (
        "Foo_Disease",
        "Foo_Group",
        "ATR-X_Syndrome",
        "Ehlers-Danlos_Syndrome-phenotype-wiring",
        "PMID_35429626-paper-review",
        "Queued_Disease",
        "Fooo_Disease",
    ):
        write_report(
            research_dir / f"{key}-deep-research-falcon.md",
            "falcon",
            "2026-05-01T00:00:00",
            1,
        )
    return kb_dir, research_dir, stubs_dir


def test_reports_under_a_key_that_is_no_disorder_are_classified(tmp_path: Path) -> None:
    """Coverage rows are built per disorder; the rest used to vanish (#16581)."""
    kb_dir, research_dir, stubs_dir = _unmatched_tree(tmp_path)
    reports = deep_research_coverage.collect_reports(research_dir)
    rows = deep_research_coverage.build_coverage(kb_dir, research_dir, reports)

    unmatched = deep_research_coverage.find_unmatched_keys(
        reports, rows, kb_root=kb_dir.parent, stubs_dir=stubs_dir
    )

    assert [(item.kind, item.key, item.related) for item in unmatched] == [
        ("ENTRY", "Foo_Group", str(kb_dir.parent / "groupings" / "Foo_Group.yaml")),
        ("SPELLING", "ATR-X_Syndrome", str(kb_dir / "ATRX_Syndrome.yaml")),
        # The slug's own hyphen is not where the topic starts.
        (
            "TOPIC",
            "Ehlers-Danlos_Syndrome-phenotype-wiring",
            str(kb_dir / "Ehlers-Danlos_Syndrome.yaml"),
        ),
        ("PAPER", "PMID_35429626-paper-review", ""),
        ("STUB", "Queued_Disease", str(stubs_dir / "Queued_Disease.yaml")),
        ("UNKNOWN", "Fooo_Disease", ""),
    ]
    assert [len(item.reports) for item in unmatched] == [1] * 6
    # Listing them changes no coverage: the matched report still counts.
    foo = next(row for row in rows if row.disorder.slug == "Foo_Disease")
    assert foo.providers == ("falcon",)


def test_unmatched_keys_are_summary_lines_not_table_rows(tmp_path: Path) -> None:
    kb_dir, research_dir, stubs_dir = _unmatched_tree(tmp_path)
    reports = deep_research_coverage.collect_reports(research_dir)
    rows = deep_research_coverage.build_coverage(kb_dir, research_dir, reports)
    unmatched = deep_research_coverage.find_unmatched_keys(
        reports, rows, kb_root=kb_dir.parent, stubs_dir=stubs_dir
    )

    def status(listed) -> list[str]:
        out = StringIO()
        deep_research_coverage.write_status(
            rows,
            rows,
            target_provider=None,
            missing_provider=None,
            out=out,
            include_summary=True,
            unmatched=listed,
        )
        return out.getvalue().splitlines()

    with_unmatched, without = status(unmatched), status(())

    assert [line for line in with_unmatched if not line.startswith("# unmatched")] == [
        line for line in without if not line.startswith("# unmatched")
    ]
    assert "# unmatched_research_keys\t6" in with_unmatched
    assert "# unmatched_research_keys\t0" in without
    assert "# unmatched\tkind\tkey\trelated\treports" in with_unmatched
    assert (
        "# unmatched\tUNKNOWN\tFooo_Disease\t\t"
        f"{research_dir / 'Fooo_Disease-deep-research-falcon.md'}"
    ) in with_unmatched


def test_research_status_cli_lists_unmatched_keys_and_exits_zero(
    tmp_path: Path, capsys
) -> None:
    kb_dir, research_dir, stubs_dir = _unmatched_tree(tmp_path)
    paths = [
        "--kb-dir",
        str(kb_dir),
        "--research-dir",
        str(research_dir),
        "--stubs-dir",
        str(stubs_dir),
    ]

    assert deep_research_coverage.main(["status", *paths]) == 0
    output = capsys.readouterr().out
    assert "# unmatched_research_keys\t6" in output
    assert "# unmatched\tPAPER\tPMID_35429626-paper-review\t" in output

    assert deep_research_coverage.main(["status", "--no-summary", *paths]) == 0
    assert "unmatched" not in capsys.readouterr().out
