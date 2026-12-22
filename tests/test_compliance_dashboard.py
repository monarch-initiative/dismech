"""Tests for the curation dashboard front page (``dismech.compliance_dashboard``)."""

from __future__ import annotations

import itertools
import json
import re
from pathlib import Path

import pytest
import yaml
from linkml_data_qc.analyzer import ComplianceAnalyzer
from linkml_data_qc.config import QCConfig

from dismech import compliance_dashboard as cd
from dismech import phenotype_systems, priority_dashboard
from dismech.export.utils import discover_disorder_files, slugify
from dismech.qc_dashboard import (
    CAPABILITY_BLOCK_START,
    SECTION_COVERAGE_FIELDS,
    generate_capability_metrics_report,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = REPO_ROOT / "src" / "dismech" / "schema" / "dismech.yaml"
CONFIG = REPO_ROOT / "conf" / "qc_config.yaml"

# Thin on purpose: two phenotypes with no HPO term, a causal edge with no
# evidence, a phenotype nothing points at, and no datasets.
SPARSE = """
name: Sparse Disease
creation_date: "2026-01-01T00:00:00Z"
disease_term:
  preferred_term: sparse disease
  term:
    id: MONDO:1000001
    label: sparse disease
pathophysiology:
- name: Upstream Lesion
  description: A lesion.
  downstream:
  - target: Fever
phenotypes:
- name: Fever
  description: Raised temperature.
- name: Rash
  description: Skin eruption.
"""

# Same shape with the term and evidence gaps closed.
FULLER = """
name: Fuller </script> Disease
creation_date: "2026-01-01T00:00:00Z"
disease_term:
  preferred_term: fuller disease
  term:
    id: MONDO:1000002
    label: fuller disease
datasets:
- accession: geo:GSE1
  title: A dataset
phenotypes:
- name: Fever
  phenotype_term:
    preferred_term: Fever
    term:
      id: HP:0001945
      label: Fever
  evidence:
  - reference: PMID:1
    supports: SUPPORT
    snippet: "Fever was present in every patient described."
"""


@pytest.fixture
def kb_dir(tmp_path: Path) -> Path:
    kb = tmp_path / "kb" / "disorders"
    kb.mkdir(parents=True)
    (kb / "Sparse_Disease.yaml").write_text(SPARSE.strip() + "\n", encoding="utf-8")
    (kb / "Fuller_Disease.yaml").write_text(FULLER.strip() + "\n", encoding="utf-8")
    (kb / "Sparse_Disease.history.yaml").write_text("not: an entry\n", encoding="utf-8")
    return kb


@pytest.fixture
def entries(kb_dir: Path) -> list[cd.EntryReport]:
    return cd.analyze_entries(discover_disorder_files(kb_dir), SCHEMA, CONFIG)


def _by_file(entries: list[cd.EntryReport]) -> dict[str, cd.EntryReport]:
    return {entry.file: entry for entry in entries}


def _payload(html: str) -> dict:
    match = re.search(
        r'<script type="application/json" id="dashboard-data">(.*?)</script>',
        html,
        flags=re.DOTALL,
    )
    assert match, "embedded data block not found"
    return json.loads(match.group(1))


def _chart_keys(html: str) -> list[str]:
    """Check keys drawn in the corpus chart, in page order."""
    chart = html.split('<ol class="gap-chart"', 1)[1].split("</ol>", 1)[0]
    return [
        re.sub(r"<wbr>", "", key)
        for key in re.findall(r'<div class="gap-label">\s*<code>(.*?)</code>', chart)
    ]


def test_check_key_normalizes_indices_and_root() -> None:
    assert (
        cd.check_key("pathophysiology[3].downstream[0]", "evidence")
        == "pathophysiology[].downstream[].evidence"
    )
    assert cd.check_key("(root)", "creation_date") == "creation_date"
    assert cd.check_key("disease_term", "term") == "disease_term.term"


def test_history_sidecars_are_not_entries(
    kb_dir: Path, entries: list[cd.EntryReport]
) -> None:
    assert sorted(entry.file for entry in entries) == [
        "Fuller_Disease.yaml",
        "Sparse_Disease.yaml",
    ]


def test_page_link_follows_the_entry_name_not_the_file(
    entries: list[cd.EntryReport],
) -> None:
    """Pages are named from ``name``, so the YAML stem is often the wrong link."""
    by_file = _by_file(entries)
    assert by_file["Sparse_Disease.yaml"].page == "Sparse_Disease.html"
    fuller = by_file["Fuller_Disease.yaml"]
    assert fuller.page == f"{slugify(fuller.name)}.html" != "Fuller_Disease.html"

    payload = cd.build_page_payload(entries, cd.summarize_checks(entries))
    pages = {row[0]: row[9] for row in payload["entries"]}
    assert pages == {"Sparse_Disease": None, "Fuller_Disease": fuller.page}


def test_entry_gaps_list_only_what_is_missing(entries: list[cd.EntryReport]) -> None:
    sparse = _by_file(entries)["Sparse_Disease.yaml"]
    gap_keys = {gap.key for gap in sparse.gaps}

    assert (
        "phenotypes[].phenotype_term.term" not in gap_keys
    )  # no descriptor, nothing to check
    assert "pathophysiology[].downstream[].evidence" in gap_keys
    assert "datasets" in gap_keys
    # Satisfied checks are recorded but never reported as gaps.
    assert "creation_date" in {check.key for check in sparse.checks}
    assert "creation_date" not in gap_keys
    assert all(gap.missing > 0 for gap in sparse.gaps)
    assert sparse.open_gaps == sum(gap.missing for gap in sparse.gaps)


def test_recommended_slot_totals_match_the_analyzer(
    kb_dir: Path, entries: list[cd.EntryReport]
) -> None:
    """The legacy figures stay the analyzer's own; only the weighted score moves."""
    analyzer = ComplianceAnalyzer(str(SCHEMA), QCConfig.from_yaml(CONFIG))
    for entry in entries:
        report = analyzer.analyze_file(str(kb_dir / entry.file), "Disease")
        assert entry.total_checks == report.total_checks
        assert entry.total_populated == report.total_populated
        assert entry.global_compliance == report.global_compliance
        assert entry.violations == len(report.threshold_violations)
        slot_checks = [check for check in entry.checks if not check.computed]
        assert sum(check.total for check in slot_checks) == report.total_checks
        assert sum(check.populated for check in slot_checks) == report.total_populated


def test_graph_metrics_are_gaps_but_never_threshold_flags(
    entries: list[cd.EntryReport],
) -> None:
    sparse = _by_file(entries)["Sparse_Disease.yaml"]
    inlink = next(
        check for check in sparse.checks if check.key == "phenotypes[].causal_inlink"
    )

    assert inlink.computed
    assert (inlink.populated, inlink.total) == (1, 2)  # Rash is not reached by any edge
    assert not inlink.below_threshold

    summaries = cd.summarize_checks(entries, QCConfig.from_yaml(CONFIG))
    pooled = {summary.key: summary for summary in summaries}
    assert pooled["phenotypes[].causal_inlink"].min_compliance is None
    assert pooled["phenotypes[].causal_inlink"].computed


def test_a_recommended_slot_violation_is_flagged_on_its_check(kb_dir: Path) -> None:
    """The analyzer's violation paths and the dashboard's check keys must agree.

    The flag is matched by string, so a change to how the analyzer spells a
    violation's path would turn every flag off without failing anything else.
    """
    config = QCConfig.from_yaml(CONFIG)
    path = kb_dir / "Sparse_Disease.yaml"
    report = ComplianceAnalyzer(str(SCHEMA), config).analyze_file(str(path), "Disease")
    violating = {violation.path for violation in report.threshold_violations}
    assert "pathophysiology[].evidence" in violating
    slots_only = report.weighted_compliance

    entry = cd.build_entry_report(
        report, yaml.safe_load(path.read_text(encoding="utf-8")), config
    )
    assert {check.key for check in entry.checks if check.below_threshold} == violating
    assert entry.violations == len(violating)
    # The analyzer's own weighted score is kept beside the one the graph
    # metrics have been folded into.
    assert entry.slot_weighted_compliance == slots_only
    assert entry.weighted_compliance != slots_only
    row = cd.build_reports_rows([entry])[0]
    assert row["weighted_compliance_slots_only"] == slots_only
    assert row["weighted_compliance"] == entry.weighted_compliance


def test_graph_metrics_can_be_left_out(kb_dir: Path) -> None:
    entries = cd.analyze_entries(
        discover_disorder_files(kb_dir), SCHEMA, CONFIG, plugins=()
    )
    assert not any(check.computed for entry in entries for check in entry.checks)


def test_section_inventory_partitions_the_inventoried_sections(
    entries: list[cd.EntryReport],
) -> None:
    sparse = _by_file(entries)["Sparse_Disease.yaml"]
    assert sparse.present_sections == ["phenotypes", "pathophysiology"]
    assert "datasets" in sparse.absent_sections
    assert sorted(sparse.present_sections + sparse.absent_sections) == sorted(
        slot for slot, _ in SECTION_COVERAGE_FIELDS
    )


def test_summaries_are_ordered_by_missing_values(entries: list[cd.EntryReport]) -> None:
    summaries = cd.summarize_checks(entries, QCConfig.from_yaml(CONFIG))
    missing = [summary.missing for summary in summaries]
    assert missing == sorted(missing, reverse=True)
    assert missing[0] > 0 and missing[-1] == 0


def test_generated_page_and_reports(kb_dir: Path, tmp_path: Path) -> None:
    dashboard = tmp_path / "dashboard"
    dashboard.mkdir()
    for legacy in ("comparison.png", "detail_0.png", "detail_9.png"):
        (dashboard / legacy).write_bytes(b"png")
    (dashboard / "keep.png").write_bytes(b"png")

    result = cd.generate_compliance_dashboard(kb_dir, dashboard, SCHEMA, CONFIG)

    # The charts the old generator wrote are gone; unrelated files are left alone.
    assert sorted(path.name for path in dashboard.glob("*.png")) == ["keep.png"]
    assert len(result["removed_charts"]) == 3

    rows = json.loads((dashboard / "reports.json").read_text(encoding="utf-8"))
    assert [row["file"] for row in rows] == sorted(
        (row["file"] for row in rows),
        key=lambda name: next(
            r["global_compliance"] for r in rows if r["file"] == name
        ),
    )
    for row in rows:
        # Keys the previous reports.json carried, which qc_dashboard still reads.
        assert {
            "file",
            "global_compliance",
            "weighted_compliance",
            "total_checks",
            "total_populated",
            "violations",
        } <= set(row)
        assert row["open_gaps"] == sum(g["total"] - g["populated"] for g in row["gaps"])
        assert all(g["populated"] < g["total"] for g in row["gaps"])
        assert len(row["present_sections"]) + len(row["absent_sections"]) == len(
            SECTION_COVERAGE_FIELDS
        )

    html = (dashboard / "index.html").read_text(encoding="utf-8")
    chart_keys = _chart_keys(html)
    assert "pathophysiology[].downstream[].evidence" in chart_keys
    # A check every entry satisfies is not charted; it is listed as satisfied.
    assert "creation_date" not in chart_keys
    satisfied = html.split('<details class="satisfied">', 1)[1].split("</details>", 1)[
        0
    ]
    assert "<code>creation_date</code>" in satisfied
    assert "comparison.png" not in html and "detail_0.png" not in html

    payload = _payload(html)
    names = [row[1] for row in payload["entries"]]
    assert set(names) == {"Sparse Disease", "Fuller </script> Disease"}
    scores = [row[10] for row in payload["entries"]]
    assert scores == sorted(scores, reverse=True)  # highest priority score first
    assert names[0] == "Sparse Disease"
    assert [part["key"] for part in payload["priority"]] == [
        component.key for component in cd.PRIORITY_COMPONENTS
    ]
    for row in payload["entries"]:
        # The score and its parts are appended; the page link keeps its place.
        assert len(row) == 14
        assert row[9] is None or row[9].endswith(".html")
        assert len(row[11]) == len(cd.PRIORITY_COMPONENTS)
        assert all(0 <= value <= 1000 for value in row[11])
        for check_index, populated, total, _flag in row[7]:
            assert 0 <= check_index < len(payload["checks"])
            assert populated < total
    # An entry name cannot close the data block early.
    assert html.count("</script>") == 2


def test_report_generators_fill_the_reports_section(
    kb_dir: Path, tmp_path: Path
) -> None:
    """The other dashboard reports still find their place in the new page."""
    dashboard = tmp_path / "dashboard"
    cd.generate_compliance_dashboard(kb_dir, dashboard, SCHEMA, CONFIG)
    index = dashboard / "index.html"
    before = index.read_text(encoding="utf-8")
    for start, end in (
        (cd.CAPABILITY_BLOCK_START, cd.CAPABILITY_BLOCK_END),
        (cd.UNCURATED_BLOCK_START, cd.UNCURATED_BLOCK_END),
        (cd.PHENOTYPE_SYSTEMS_BLOCK_START, cd.PHENOTYPE_SYSTEMS_BLOCK_END),
        (cd.PRIORITY_BLOCK_START, cd.PRIORITY_BLOCK_END),
    ):
        assert before.count(start) == 1 and before.count(end) == 1

    result = generate_capability_metrics_report(
        kb_dir=kb_dir,
        dashboard_dir=dashboard,
        reports_path=dashboard / "reports.json",
        dashboard_index_path=index,
    )

    assert result["index_updated"]
    assert result["summary"]["average_weighted_compliance"] is not None
    after = index.read_text(encoding="utf-8")
    grid = after.split('<div class="reports-grid">', 1)[1].split("<footer", 1)[0]
    assert CAPABILITY_BLOCK_START in grid
    assert 'href="capability_metrics.html"' in grid
    assert after.count(CAPABILITY_BLOCK_START) == 1


def test_copied_sentinels_match_the_generators_that_use_them() -> None:
    assert cd.PRIORITY_BLOCK_START == priority_dashboard.PRIORITY_BLOCK_START
    assert cd.PRIORITY_BLOCK_END == priority_dashboard.PRIORITY_BLOCK_END
    assert (
        cd.PHENOTYPE_SYSTEMS_BLOCK_START
        == phenotype_systems.PHENOTYPE_SYSTEMS_BLOCK_START
    )
    assert (
        cd.PHENOTYPE_SYSTEMS_BLOCK_END == phenotype_systems.PHENOTYPE_SYSTEMS_BLOCK_END
    )


def test_reports_json_is_one_row_per_line() -> None:
    text = cd.format_reports_json([{"file": "a.yaml"}, {"file": "b.yaml"}])
    assert text.splitlines() == ["[", '{"file":"a.yaml"},', '{"file":"b.yaml"}', "]"]
    assert json.loads(text) == [{"file": "a.yaml"}, {"file": "b.yaml"}]
    assert json.loads(cd.format_reports_json([])) == []


def test_breakable_adds_no_characters_and_escapes() -> None:
    marked = str(cd.breakable("a[].b<x>.term"))
    assert marked == "a[].<wbr>b&lt;x&gt;.<wbr>term"


def test_main_writes_the_dashboard(kb_dir: Path, tmp_path: Path, capsys) -> None:
    dashboard = tmp_path / "out"
    code = cd.main(
        [
            "--kb-dir",
            str(kb_dir),
            "--dashboard-dir",
            str(dashboard),
            "--schema",
            str(SCHEMA),
            "--config",
            str(CONFIG),
            "--history-dir",
            str(tmp_path / "history"),
        ]
    )
    assert code == 0
    assert (dashboard / "index.html").is_file()
    captured = capsys.readouterr()
    assert "2 entries" in captured.out
    assert "--limit" not in captured.err

    # A limited run says, on stderr, that what it wrote is partial.
    code = cd.main(
        [
            "--kb-dir",
            str(kb_dir),
            "--dashboard-dir",
            str(tmp_path / "partial"),
            "--schema",
            str(SCHEMA),
            "--config",
            str(CONFIG),
            "--history-dir",
            str(tmp_path / "history"),
            "--limit",
            "1",
        ]
    )
    captured = capsys.readouterr()
    assert code == 0
    assert "1 entries" in captured.out
    assert "partial dashboard covering 1 of 2 entries" in captured.err


def _entry(file: str, **overrides) -> cd.EntryReport:
    """A hand-built entry that is middling on every priority measure."""
    values = {
        "file": file,
        "name": file.removesuffix(".yaml"),
        "global_compliance": 80.0,
        "weighted_compliance": 80.0,
        "total_checks": 10,
        "total_populated": 8,
        "violations": 0,
        "checks": [cd.Check("phenotypes[].evidence", 8, 10)],
        "present_sections": ["phenotypes", "genetic"],
        "references_cited": 5,
        "last_pass": "2026-06-01T00:00:00Z",
    }
    values.update(overrides)
    return cd.EntryReport(**values)


def test_priority_weights_keep_the_requested_order() -> None:
    keys = [component.key for component in cd.PRIORITY_COMPONENTS]
    assert keys == [
        "largest_gap",
        "below_threshold",
        "weighted_score",
        "open_gaps",
        "sections",
        "last_pass",
        "references_cited",
    ]
    weights = [component.weight for component in cd.PRIORITY_COMPONENTS]
    assert all(a > b > 0 for a, b in itertools.pairwise(weights))


def test_standing_shares_ties_and_ignores_the_size_of_an_outlier() -> None:
    assert cd.standing([0, 0, 5, 10, 10]) == [0.0, 0.0, 0.5, 0.75, 0.75]
    # One enormous value does not push the others towards zero.
    assert cd.standing([1, 2, 3, 3000])[:3] == cd.standing([1, 2, 3, 4])[:3]
    assert cd.standing([7]) == [0.0]
    assert cd.standing([]) == []


def test_priority_score_rises_with_each_measure_by_its_weight() -> None:
    """Worse on exactly one measure earns that measure's share of the score."""
    worse = {
        "largest_gap": {"checks": [cd.Check("phenotypes[].evidence", 1, 10)]},
        "below_threshold": {"violations": 3},
        "weighted_score": {"weighted_compliance": 40.0},
        "sections": {"present_sections": ["phenotypes"]},
        "last_pass": {"last_pass": "2025-01-01T00:00:00Z"},
        "references_cited": {"references_cited": 1},
    }
    total = sum(component.weight for component in cd.PRIORITY_COMPONENTS)
    weight = {component.key: component.weight for component in cd.PRIORITY_COMPONENTS}
    gained = {}
    for key, change in worse.items():
        entries = [
            _entry("Base.yaml"),
            _entry("Other.yaml"),
            _entry("Worse.yaml", **change),
        ]
        cd.score_entries(entries)
        base, _other, changed = entries
        assert base.priority_score == 0.0
        assert changed.priority_ranks[key] == 1.0
        gained[key] = changed.priority_score
        # A larger single gap is also more open gaps, so it earns both shares.
        expected = weight[key] + (weight["open_gaps"] if key == "largest_gap" else 0)
        assert changed.priority_score == pytest.approx(100 * expected / total)
    assert (
        gained["largest_gap"]
        > gained["below_threshold"]
        > gained["weighted_score"]
        > gained["sections"]
        > gained["last_pass"]
        > gained["references_cited"]
        > 0
    )


def test_an_entry_with_no_recorded_pass_counts_as_the_stalest() -> None:
    entries = [
        _entry("Dated.yaml", last_pass="2024-01-01T00:00:00Z"),
        _entry("Recent.yaml", last_pass="2026-11-01T00:00:00Z"),
        _entry("Undated.yaml", last_pass=None),
    ]
    cd.score_entries(entries)
    ranks = {entry.file: entry.priority_ranks["last_pass"] for entry in entries}
    assert ranks == {"Recent.yaml": 0.0, "Dated.yaml": 0.5, "Undated.yaml": 1.0}

    # With no dates at all the measure cannot tell entries apart, and adds nothing.
    undated = [_entry("A.yaml", last_pass=None), _entry("B.yaml", last_pass=None)]
    cd.score_entries(undated)
    assert [entry.priority_ranks["last_pass"] for entry in undated] == [0.0, 0.0]


def test_count_references_counts_each_reference_once() -> None:
    data = {
        "evidence": [{"reference": "PMID:1"}, {"reference": " PMID:1 "}],
        "phenotypes": [{"evidence": [{"reference": "DOI:10.1/x"}, {"reference": ""}]}],
        "datasets": [{"publication": "PMID:9"}],
    }
    assert cd.count_references(data) == 2


def _history_record(
    root: Path, slug: str, stamp: str, summary: str, outcome: str = "changed"
) -> None:
    folder = root / "disorders" / slug
    folder.mkdir(parents=True, exist_ok=True)
    name = (
        stamp.replace(":", "").replace("-", "") + f"-{len(list(folder.iterdir()))}.yaml"
    )
    (folder / name).write_text(
        "\n".join(
            [
                "target:",
                "  kind: disorder",
                f"  slug: {slug}",
                "session:",
                f'  timestamp: "{stamp}"',
                "  actors:",
                "  - type: ai_agent",
                "    name: test",
                "events:",
                "- type: CURATE",
                f"  outcome: {outcome}",
                f'  summary: "{summary}"',
                "",
            ]
        ),
        encoding="utf-8",
    )


def test_last_pass_is_the_newest_substantive_history_record(
    kb_dir: Path, tmp_path: Path
) -> None:
    history = tmp_path / "history"
    _history_record(history, "Sparse_Disease", "2026-02-01T00:00:00Z", "Create: Sparse")
    _history_record(history, "Sparse_Disease", "2026-03-01T00:00:00Z", "Add phenotypes")
    # A later review that changed nothing, and a later sweep over many entries.
    _history_record(
        history, "Sparse_Disease", "2026-05-01T00:00:00Z", "Review", outcome="unchanged"
    )
    for index in range(20):
        _history_record(
            history, f"Other_{index}", "2026-06-01T00:00:00Z", "Backfill a slot"
        )
    _history_record(
        history, "Sparse_Disease", "2026-06-01T00:00:00Z", "Backfill a slot"
    )

    passes = cd.last_substantive_passes(history)
    assert passes["Sparse_Disease"] == "2026-03-01T00:00:00Z"
    assert "Fuller_Disease" not in passes
    assert cd.last_substantive_passes(tmp_path / "absent") == {}
    assert cd.last_substantive_passes(None) == {}

    dashboard = tmp_path / "dashboard"
    cd.generate_compliance_dashboard(
        kb_dir, dashboard, SCHEMA, CONFIG, history_dir=history
    )
    rows = {
        row["file"]: row
        for row in json.loads((dashboard / "reports.json").read_text(encoding="utf-8"))
    }
    sparse, fuller = rows["Sparse_Disease.yaml"], rows["Fuller_Disease.yaml"]
    assert sparse["last_pass"] == "2026-03-01T00:00:00Z"
    assert fuller["last_pass"] is None
    assert fuller["priority_components"]["last_pass"] == 1.0
    assert sparse["priority_components"]["last_pass"] == 0.0
    assert sparse["references_cited"] == 0 and fuller["references_cited"] == 1
    assert list(sparse["priority_components"]) == [
        component.key for component in cd.PRIORITY_COMPONENTS
    ]
    assert sparse["priority_score"] > fuller["priority_score"]
    payload = _payload((dashboard / "index.html").read_text(encoding="utf-8"))
    by_stem = {row[0]: row for row in payload["entries"]}
    assert by_stem["Sparse_Disease"][13] == "2026-03-01"
    assert by_stem["Fuller_Disease"][13] is None
