"""Tests for the nightly whole-KB reference sweep (#13958)."""

from __future__ import annotations

from pathlib import Path

import pytest

from dismech.yaml_io import safe_load
from scripts import sweep_reference_validation as sweep

ROOT = Path(__file__).resolve().parents[1]

OUTPUT = """\
Cache directory: references_cache

Validating kb/disorders/A.yaml against schema s.yaml
  Validation Issues (2):
    [ERROR] Text part not found as substring: 'variants ofTRIP11are rare'
      Location: pathophysiology[0].evidence[0].snippet
      Reference: PMID:1
    [ERROR] Title mismatch: expected 'x' but got 'y'
      Location: evidence[1].reference_title
      Reference: PMID:2

Validating kb/disorders/B.yaml against schema s.yaml

Validation Summary:
  Input files: 2
  Files validated: 2
  Snippets checked: 1,234
  Issues found: 2
"""


def test_parse_output_attributes_findings_to_files() -> None:
    result = sweep.parse_output(OUTPUT, expected_files=2)
    assert (result.files, result.snippets) == (2, 1234)
    first, second = result.findings
    assert first.path == "kb/disorders/A.yaml"
    assert first.location == "pathophysiology[0].evidence[0].snippet"
    assert first.reference == "PMID:1"
    assert first.kind == "quote not found in the cached text"
    assert second.kind == "title differs from the cached title"


@pytest.mark.parametrize(
    ("output", "expected_files", "message"),
    [
        ("Traceback (most recent call last):\n", 2, "no summary"),
        (OUTPUT, 3, "2 of 3"),
        (OUTPUT.replace("Issues found: 2", "Issues found: 5"), 2, "format"),
    ],
)
def test_incomplete_run_is_an_error(
    output: str, expected_files: int, message: str
) -> None:
    with pytest.raises(sweep.SweepError, match=message):
        sweep.parse_output(output, expected_files)


def _stub(monkeypatch: pytest.MonkeyPatch, result: sweep.SweepResult) -> None:
    monkeypatch.setattr(sweep, "run_validator", lambda files, target: result)


def test_findings_are_reported_but_fail_only_under_strict(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _stub(monkeypatch, sweep.parse_output(OUTPUT, 2))
    page = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(page))
    assert sweep.main(["kb/disorders/A.yaml"]) == 0
    assert "| kb/disorders/A.yaml | 2 |" in page.read_text()
    assert sweep.main(["--strict", "kb/disorders/A.yaml"]) == 1


def test_a_sweep_that_checked_nothing_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    _stub(monkeypatch, sweep.SweepResult(files=1, snippets=0))
    assert sweep.main(["kb/disorders/A.yaml"]) == 2


def test_joined_words_are_rejected_by_the_real_validator(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """The defect from #13958, which `count-verified-snippets` accepts."""
    cache = tmp_path / "references_cache"
    cache.mkdir()
    (cache / "PMID_1.md").write_text(
        "---\nreference_id: PMID:1\ntitle: T\ncontent_type: abstract_only\n---\n\n"
        "## Content\n\nBiallelic variants of TRIP11 are a cause of this disease.\n"
    )
    config = tmp_path / "config.yaml"
    config.write_text(f"cache_dir: {cache}\ntrust_cached_entries: true\n")
    monkeypatch.setattr(sweep, "CONFIG", str(config))
    monkeypatch.chdir(ROOT)

    def findings(snippet: str) -> list[sweep.Finding]:
        entry = tmp_path / "Entry.yaml"
        entry.write_text(
            "name: Entry\npathophysiology:\n- name: Node\n  evidence:\n"
            f"  - reference: PMID:1\n    supports: SUPPORT\n    snippet: {snippet}\n"
        )
        return sweep.run_validator([str(entry)], "Disease").findings

    assert findings("Biallelic variants of TRIP11 are a cause") == []
    (broken,) = findings("Biallelic variants ofTRIP11are a cause")
    assert broken.kind == "quote not found in the cached text"


def test_every_pr_gated_directory_is_swept() -> None:
    """A KB directory the PR gate validates references in must be swept too."""
    workflow = (ROOT / ".github/workflows/main.yaml").read_text()
    gates = {
        "validate-disorders": "kb/disorders",
        "validate-module-batch": "kb/modules",
        "validate-comorbidity-batch": "kb/comorbidities",
        "validate-grouping-batch": "kb/groupings",
    }
    for recipe, directory in gates.items():
        assert f"just {recipe} " in workflow
        assert directory in sweep.TARGET_CLASSES


def test_nightly_workflow_runs_the_sweep_and_lets_it_fail() -> None:
    workflow = safe_load(
        (ROOT / ".github/workflows/nightly-kb-sweep.yaml").read_text()
    )
    (step,) = [
        step
        for step in workflow["jobs"]["sweep"]["steps"]
        if "just sweep-kb-references" in step.get("run", "")
    ]
    assert step["if"] == "always()"
    assert "continue-on-error" not in step
