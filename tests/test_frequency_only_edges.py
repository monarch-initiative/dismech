"""Tests for the frequency-row-as-cause report.

An Orphanet frequency row says a feature occurs and how often. It cannot
support a causal step, and ``causal_link_type: DIRECT`` additionally claims
direct causal influence at the current graph granularity.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_frequency_only_edges.py"
sys.path.insert(0, str(ROOT / "scripts"))

from check_frequency_only_edges import (
    FINDING_DIRECT,
    FINDING_FREQUENCY_ONLY,
    FREQUENCY_BAND,
    assess,
    main,
)

ROW = "| HP:0002616 | Aortic root aneurysm | Very frequent (99-80%) |"


def _write(tmp_path: Path, body: str) -> Path:
    path = tmp_path / "Entry.yaml"
    path.write_text(body, encoding="utf-8")
    return path


def _entry(snippet: str, link_type: str | None = "DIRECT") -> str:
    typed = f"\n    causal_link_type: {link_type}" if link_type else ""
    return f"""
name: Entry
pathophysiology:
- name: Storage
  downstream:
  - target: A feature{typed}
    evidence:
    - reference: ORPHA:558
      supports: SUPPORT
      snippet: "{snippet}"
phenotypes:
- name: A feature
"""


@pytest.mark.parametrize(
    "band",
    [
        "Very frequent (99-80%)",
        "Frequent (79-30%)",
        "Occasional (29-5%)",
        "Very rare (<4-1%)",
        "Obligate (100%)",
        "Always present (100%)",
        "Excluded (0%)",
    ],
)
def test_every_orphadata_band_is_recognised(band):
    """Each Orphadata band, as it appears in a cached row.

    Both names for the 100% band are here: `Obligate` is what the cache holds
    today and `Always present` is what the December 2026 release renamed it to
    (docs/orphanet-xml-layout.md). Nothing cached carries the new spelling yet,
    so only this case fails if the pattern stops matching it -- the report
    would otherwise go quiet after the next Orphadata repin.
    """
    assert FREQUENCY_BAND.search(f"| HP:0001250 | Seizure | {band} |")


def test_prose_from_the_same_record_is_not_a_frequency_row():
    """An ORPHA record also holds a definition; quoting it is ordinary curation."""
    assert not FREQUENCY_BAND.search(
        "Marfan syndrome is a systemic disease of connective tissue"
    )
    assert not FREQUENCY_BAND.search("the condition is frequent in this population")


def test_a_direct_edge_evidenced_only_by_a_row_is_the_worklist(tmp_path):
    report = assess(_write(tmp_path, _entry(ROW)))
    assert report is not None
    assert len(report.rows) == 1
    assert report.rows[0].finding == FINDING_DIRECT
    assert report.findings == [FINDING_FREQUENCY_ONLY, FINDING_DIRECT]
    assert report.share == 100.0


def test_an_indirect_edge_is_reported_without_the_direct_finding(tmp_path):
    report = assess(
        _write(tmp_path, _entry(ROW, "INDIRECT_UNKNOWN_INTERMEDIATES"))
    )
    assert report is not None
    assert report.rows[0].finding == FINDING_FREQUENCY_ONLY
    assert report.direct == []


def test_an_edge_citing_a_real_finding_is_not_reported(tmp_path):
    report = assess(
        _write(
            tmp_path,
            _entry("Storage of oligosaccharides was demonstrated in hepatic tissue"),
        )
    )
    assert report is not None
    assert report.rows == []
    assert report.phenotype_edges == 1


def test_a_row_beside_a_real_finding_is_not_reported(tmp_path):
    """``all``, not ``any``: one genuine citation is what the edge needs."""
    path = _write(
        tmp_path,
        f"""
name: Entry
pathophysiology:
- name: Storage
  downstream:
  - target: A feature
    causal_link_type: DIRECT
    evidence:
    - reference: ORPHA:558
      supports: SUPPORT
      snippet: "{ROW}"
    - reference: PMID:415428
      supports: SUPPORT
      snippet: "extensive storage in the hepatic tissue"
phenotypes:
- name: A feature
""",
    )
    report = assess(path)
    assert report is not None
    assert report.rows == []


def test_an_edge_with_no_evidence_belongs_to_the_other_check(tmp_path):
    """``check-causal-edge-evidence`` owns that finding; double-counting it here
    would offer two different remedies for one edge."""
    report = assess(
        _write(
            tmp_path,
            """
name: Entry
pathophysiology:
- name: Storage
  downstream:
  - target: A feature
    causal_link_type: DIRECT
phenotypes:
- name: A feature
""",
        )
    )
    assert report is not None
    assert report.rows == []
    assert report.phenotype_edges == 1


def test_an_edge_to_a_mechanism_node_is_not_a_phenotype_edge(tmp_path):
    report = assess(
        _write(
            tmp_path,
            f"""
name: Entry
pathophysiology:
- name: Storage
  downstream:
  - target: Downstream mechanism
    causal_link_type: DIRECT
    evidence:
    - reference: ORPHA:558
      supports: SUPPORT
      snippet: "{ROW}"
- name: Downstream mechanism
phenotypes:
- name: A feature
""",
        )
    )
    assert report is None


def test_a_directory_with_no_entries_is_a_usage_error(tmp_path, capsys):
    (tmp_path / "empty").mkdir()
    assert main([str(tmp_path / "empty"), "--format", "tsv"]) == 2
    assert "contains no *.yaml entries" in capsys.readouterr().err


def test_filtering_to_direct_hides_the_indirect_rows(tmp_path, capsys):
    path = _write(
        tmp_path,
        f"""
name: Entry
pathophysiology:
- name: Storage
  downstream:
  - target: Direct feature
    causal_link_type: DIRECT
    evidence:
    - reference: ORPHA:558
      supports: SUPPORT
      snippet: "{ROW}"
  - target: Indirect feature
    causal_link_type: INDIRECT_UNKNOWN_INTERMEDIATES
    evidence:
    - reference: ORPHA:558
      supports: SUPPORT
      snippet: "{ROW}"
phenotypes:
- name: Direct feature
- name: Indirect feature
""",
    )
    assert (
        main([str(path), "--format", "list", "--finding", FINDING_DIRECT, "--strict"])
        == 1
    )
    out = capsys.readouterr().out
    assert "Direct feature" in out
    assert "Indirect feature" not in out


def test_filtering_to_direct_does_not_change_the_frequency_only_total(
    tmp_path, capsys
):
    """``--finding FREQUENCY_ONLY_DIRECT`` selects which entries are listed. The
    counts still describe the entry, so the FREQUENCY_ONLY total stays 2 here,
    not 1. Filtering used to overwrite the row list that every total is summed
    from, which understated the problem in ``summary``, ``tsv`` and ``json``."""
    path = _write(
        tmp_path,
        f"""
name: Entry
pathophysiology:
- name: Storage
  downstream:
  - target: Direct feature
    causal_link_type: DIRECT
    evidence:
    - reference: ORPHA:558
      supports: SUPPORT
      snippet: "{ROW}"
  - target: Indirect feature
    causal_link_type: UNKNOWN
    evidence:
    - reference: ORPHA:558
      supports: SUPPORT
      snippet: "{ROW}"
phenotypes:
- name: Direct feature
- name: Indirect feature
""",
    )
    main([str(path), "--finding", FINDING_DIRECT])
    out = capsys.readouterr().out
    assert "evidenced only by a frequency row: 2" in out
    assert "typed DIRECT:            1" in out


def test_the_cli_runs_as_a_subprocess(tmp_path):
    """The script runs end to end from the command line and reports.

    On an entry this test writes, not one in ``kb/``: the earlier version named
    ``Alpha_Mannosidosis``, which asserted nothing about that entry's content
    but still failed if it were ever renamed or merged away. A smoke test
    should own its input (CLAUDE.md, *Never write a test whose outcome depends
    on what curated data currently says*). The findings themselves are pinned
    on the synthetic documents above; this only covers the CLI path that
    ``main()`` is not exercised through -- argument parsing, the file walk and
    the exit code.
    """
    path = tmp_path / "Smoke_Test_Disease.yaml"
    path.write_text(
        f"""name: Smoke Test Disease
pathophysiology:
- name: Mechanism
  downstream:
  - target: Direct feature
    causal_link_type: DIRECT
    evidence:
    - reference: ORPHA:558
      supports: SUPPORT
      snippet: "{ROW}"
phenotypes:
- name: Direct feature
"""
    )
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), str(path)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert "Mechanism -> phenotype edges:" in proc.stdout
