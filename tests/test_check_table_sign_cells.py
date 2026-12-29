"""Tests for the table sign-cell check (issue #16120).

The snippet validator deletes ``+`` and ``−`` before comparing, so a quoted
table row with its patient values flipped verifies. These tests pin that the
check catches the flip, and that it leaves alone every sign the validator
already reads correctly.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest
from linkml_reference_validator.validation.supporting_text_validator import (
    SupportingTextValidator,
)

from dismech.reference_snippet_audit import CachedReferenceIndex

ROOT = Path(__file__).resolve().parents[1]
_SCRIPT = ROOT / "scripts" / "check_table_sign_cells.py"
_spec = importlib.util.spec_from_file_location("check_table_sign_cells", _SCRIPT)
mod = importlib.util.module_from_spec(_spec)
# Registered before exec so the module's dataclasses can resolve their module.
sys.modules["check_table_sign_cells"] = mod
_spec.loader.exec_module(mod)

TABLE = (
    "Table 1 Clinical features of patients\n"
    "| Feature | P1 | P2 | P3 | P4 | P5 |\n"
    "| Postnatal growth retardation | + | NA | − | − | + |\n"
    "| Rest tremor | ++ | ++ | – | − | ++ |\n"
    "| Microcephaly | - | + | ± | NA | + |\n"
    "Patients were Wdr26+/– and ER+ with a −2.5 fold change.\n"
)


def _index(tmp_path: Path, body: str = TABLE) -> CachedReferenceIndex:
    cache_dir = tmp_path / "references_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    (cache_dir / "PMID_1.md").write_text(
        "---\n"
        'reference_id: "PMID:1"\n'
        'title: "A real paper"\n'
        "content_type: full_text_xml\n"
        "---\n\n"
        f"{body}\n",
        encoding="utf-8",
    )
    return CachedReferenceIndex(cache_dir)


def _scan(tmp_path: Path, *snippets: str):
    lines = ["name: Test Disease", "evidence:"]
    for snippet in snippets:
        lines += [
            "- reference: PMID:1",
            "  supports: SUPPORT",
            f"  snippet: {json.dumps(snippet)}",
        ]
    entry = tmp_path / "entry.yaml"
    entry.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return mod.scan([entry], index=_index(tmp_path))


def test_the_validator_alone_cannot_tell_a_flipped_row() -> None:
    """The defect the check exists for, against the installed validator."""
    normalize = SupportingTextValidator.normalize_text
    assert normalize("growth | + | NA | − | − | +") == normalize(
        "growth | − | NA | + | + | −"
    )


def test_a_faithful_row_passes(tmp_path: Path) -> None:
    report = _scan(tmp_path, "Postnatal growth retardation | + | NA | − | − | +")
    assert report.findings == []
    assert report.counts["sign_verified"] == 1


def test_a_flipped_row_fails(tmp_path: Path) -> None:
    report = _scan(tmp_path, "Postnatal growth retardation | − | NA | + | + | −")
    assert [f.pair.snippet for f in report.findings] == [
        "Postnatal growth retardation | − | NA | + | + | −"
    ]
    assert report.counts["sign_mismatch"] == 1


@pytest.mark.parametrize(
    "snippet",
    [
        "Rest tremor | ++ | ++ | − | − | ++",  # en dash in source, minus sign in quote
        "Rest tremor | ++ | ++ | - | - | ++",  # hyphen-minus for the same cells
        "| Microcephaly | − | + | ± | NA | +",  # hyphen in source, minus in quote
        "Clinical features of patients ... Rest tremor | ++ | ++",  # elided parts
    ],
)
def test_dash_spellings_of_absent_compare_equal(tmp_path: Path, snippet: str) -> None:
    assert _scan(tmp_path, snippet).findings == []


@pytest.mark.parametrize(
    "snippet",
    [
        "Rest tremor | + | ++ | − | − | ++",  # ++ is not +
        "Microcephaly | + | + | ± | NA | +",  # a dash is not +
        "Feature | P1 | P2 ... Microcephaly | + | +",  # flip inside an elided part
    ],
)
def test_each_kind_of_flip_fails(tmp_path: Path, snippet: str) -> None:
    assert len(_scan(tmp_path, snippet).findings) == 1


@pytest.mark.parametrize(
    "snippet",
    [
        "Rest tremor | +",  # quote stops partway through the ++ cell
        "+ | ++ | – | − | ++",  # quote starts partway through the ++ cell
    ],
)
def test_a_cell_cut_short_at_a_quote_edge_fails(tmp_path: Path, snippet: str) -> None:
    assert len(_scan(tmp_path, snippet).findings) == 1


def test_plus_does_not_match_plus_minus_at_a_quote_edge(tmp_path: Path) -> None:
    """``+`` and ``±`` are different words, not a word and its prefix."""
    report = _scan(tmp_path, "Microcephaly | - | + | +")
    assert len(report.findings) == 1


def test_plus_minus_is_already_caught_by_the_validator(tmp_path: Path) -> None:
    """The validator spells ``±`` as ``pm``, so a ``±`` swap never reaches this check."""
    report = _scan(tmp_path, "Microcephaly | - | + | + | NA | +")
    assert report.findings == []
    assert report.counts["not_cache_verified"] == 1


def test_signs_inside_text_are_left_to_the_validator(tmp_path: Path) -> None:
    """``Wdr26+/–``, ``ER+`` and ``−2.5`` are not sign cells and are not re-checked."""
    report = _scan(tmp_path, "Patients were Wdr26+/– and ER+ with a −2.5 fold change.")
    assert report.findings == []
    assert report.counts["no_sign_cell"] == 1


def test_an_unverified_snippet_is_not_this_checks_finding(tmp_path: Path) -> None:
    """A plain mismatch already fails validate-disorders; reporting it twice adds nothing."""
    report = _scan(tmp_path, "Hearing loss | + | + | − | − | +")
    assert report.findings == []
    assert report.counts["not_cache_verified"] == 1


def test_tokenizing_leaves_hyphens_and_ranges_alone() -> None:
    text = "T-cell | 5 - 10 | IL-6 | Wdr26+/–"
    assert mod.tokenize_sign_cells(text) == text


def test_main_exit_codes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(mod, "build_index", lambda *a, **k: _index(tmp_path))
    good = tmp_path / "good.yaml"
    bad = tmp_path / "bad.yaml"
    for path, snippet in (
        (good, "growth retardation | + | NA | − | − | +"),
        (bad, "growth retardation | − | NA | + | + | −"),
    ):
        path.write_text(
            "name: X\nevidence:\n- reference: PMID:1\n  supports: SUPPORT\n"
            f"  snippet: {json.dumps(snippet)}\n",
            encoding="utf-8",
        )
    assert mod.main([str(good)]) == 0
    assert mod.main([str(bad)]) == 1
    assert mod.main([str(bad), "--count"]) == 0
