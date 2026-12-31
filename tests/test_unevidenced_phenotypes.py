"""Report of phenotype rows that carry no evidence (issue #22288)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from check_unevidenced_phenotypes import assess, main

ENTRY = """
name: Test Disorder
phenotypes:
- name: Sourced
  frequency: FREQUENT
  evidence:
  - reference: PMID:1
- name: Banded
  frequency: VERY_FREQUENT
  review_notes: Searched and found nothing.
- name: Unbanded
  evidence: []
- name: Context sourced
  frequency: OCCASIONAL
  phenotype_contexts:
  - evidence:
    - reference: PMID:2
"""


def _write(tmp_path, body, name="Test.yaml"):
    path = tmp_path / name
    path.write_text(body)
    return path


def test_lists_rows_without_their_own_evidence(tmp_path):
    report = assess(_write(tmp_path, ENTRY))
    assert report is not None
    assert (report.total, report.total_with_frequency) == (4, 3)
    assert [row.name for row in report.rows] == [
        "Banded",
        "Unbanded",
        "Context sourced",
    ]
    banded, unbanded, context = report.rows
    assert banded.review_notes and not banded.context_evidence
    assert unbanded.frequency == ""
    assert context.context_evidence


def test_entry_without_phenotypes_is_skipped(tmp_path):
    assert assess(_write(tmp_path, "name: Empty\n")) is None


def test_with_frequency_drops_unbanded_rows_and_exits_zero(tmp_path, capsys):
    path = _write(tmp_path, ENTRY)
    assert main([str(path), "--format", "tsv", "--with-frequency"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert [line.split("\t")[1] for line in lines[1:]] == ["Banded", "Context sourced"]


def test_summary_counts(tmp_path, capsys):
    assert main([str(_write(tmp_path, ENTRY))]) == 0
    out = capsys.readouterr().out
    assert "with no evidence: 3 in 1 entry(ies)" in out
    assert "with a frequency: 2" in out


def test_missing_path_is_a_usage_error(tmp_path):
    assert main([str(tmp_path / "absent.yaml")]) == 2
