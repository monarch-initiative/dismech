"""Tests for the ``docs/explainers/`` gate (scripts/check_explainers.py)."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location(
    "check_explainers", ROOT / "scripts" / "check_explainers.py"
)
check_explainers = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = check_explainers
_SPEC.loader.exec_module(check_explainers)

HEAD = '<!doctype html>\n<html><head><meta charset="utf-8">\n<meta name="viewport" content="width=device-width">\n<title>T</title>\n'
VALID = (
    HEAD
    + "<style>body{font-family:system-ui}</style></head><body><p>Hi</p></body></html>\n"
)
INDEX = '- <a href="t.html" target="_self">T</a>: what it explains.\n'


def _tree(tmp_path: Path, html: str = VALID, index: str | None = INDEX) -> Path:
    directory = tmp_path / "docs" / "explainers"
    directory.mkdir(parents=True)
    (directory / "t.html").write_text(html)
    if index is not None:
        (directory / "index.md").write_text(index)
    return tmp_path


def test_valid_tree_passes(tmp_path):
    assert check_explainers.check_tree(_tree(tmp_path)) == []


def test_markdown_link_counts_as_an_entry(tmp_path):
    assert (
        check_explainers.check_tree(
            _tree(tmp_path, index="- [T](t.html): what it explains.\n")
        )
        == []
    )


def test_unwrapped_artifact_fails(tmp_path):
    artifact = "<title>T</title><style>body{}</style><p>Hi</p>"
    findings = check_explainers.check_tree(_tree(tmp_path, html=artifact))
    assert any("doctype" in f for f in findings)
    assert any("charset" in f for f in findings)
    assert any("viewport" in f for f in findings)


def test_over_budget_fails(tmp_path):
    big = VALID.replace(
        "<p>Hi</p>", "<p>" + "x" * (check_explainers.MAX_BYTES + 1) + "</p>"
    )
    assert any(
        "budget" in f for f in check_explainers.check_tree(_tree(tmp_path, html=big))
    )


def test_large_data_uri_fails(tmp_path):
    uri = "data:image/png;base64," + "A" * (check_explainers.MAX_DATA_URI_CHARS + 1)
    html = VALID.replace("<p>Hi</p>", f'<img src="{uri}">')
    assert any(
        "data: URI" in f
        for f in check_explainers.check_tree(_tree(tmp_path, html=html))
    )


def test_small_data_uri_passes(tmp_path):
    html = VALID.replace(
        "<p>Hi</p>", '<img src="data:image/svg+xml,%3Csvg/%3E" alt="">'
    )
    assert check_explainers.check_tree(_tree(tmp_path, html=html)) == []


@pytest.mark.parametrize(
    ("snippet", "expected"),
    [
        (
            '<script src="https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js"></script>',
            None,
        ),
        (
            '<script src="https://cdn.jsdelivr.net/npm/d3@7/dist/d3.min.js"></script>',
            "pinned",
        ),
        ('<script src="https://example.org/app.js"></script>', "pinned"),
        ('<script src="app.js"></script>', "self-contained"),
        ('<img src="https://example.org/a.png">', "external"),
        ('<img src="figure.png">', "self-contained"),
        (
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=X">',
            None,
        ),
        ('<link rel="stylesheet" href="https://example.org/a.css">', "Google Fonts"),
        ('<link rel="stylesheet" href="local.css">', "self-contained"),
        ("<style>div{background:url(https://example.org/a.png)}</style>", "external"),
    ],
)
def test_loads(tmp_path, snippet, expected):
    findings = check_explainers.check_tree(
        _tree(tmp_path, html=VALID.replace("<p>Hi</p>", snippet))
    )
    if expected is None:
        assert findings == []
    else:
        assert any(expected in f for f in findings), findings


def test_unlisted_explainer_fails(tmp_path):
    findings = check_explainers.check_tree(_tree(tmp_path, index="# Explainers\n"))
    assert any("not linked" in f for f in findings)


def test_missing_index_fails(tmp_path):
    assert any(
        "missing" in f for f in check_explainers.check_tree(_tree(tmp_path, index=None))
    )


def test_dangling_index_link_fails(tmp_path):
    findings = check_explainers.check_tree(
        _tree(tmp_path, index=INDEX + "- [Gone](gone.html): x\n")
    )
    assert any("gone.html" in f for f in findings)


def test_explainer_in_a_subfolder_is_checked_and_must_be_linked(tmp_path):
    root = _tree(tmp_path)
    cards = root / "docs" / "explainers" / "cards"
    cards.mkdir()
    (cards / "c.html").write_text("<title>C</title><p>Hi</p>")
    findings = check_explainers.check_tree(root)
    assert any("cards/c.html" in f and "doctype" in f for f in findings)
    assert any("cards/c.html: not linked" in f for f in findings)


def test_subfolder_explainer_is_linked_by_its_relative_path(tmp_path):
    root = _tree(tmp_path, index=INDEX + "- [C](cards/c.html): a card.\n")
    cards = root / "docs" / "explainers" / "cards"
    cards.mkdir()
    (cards / "c.html").write_text(VALID)
    assert check_explainers.check_tree(root) == []
    # A bare file name does not link a file that lives in a subfolder.
    (root / "docs" / "explainers" / "index.md").write_text(
        INDEX + "- [C](c.html): a card.\n"
    )
    findings = check_explainers.check_tree(root)
    assert any("cards/c.html: not linked" in f for f in findings)
    assert any("links to c.html" in f for f in findings)


def test_committed_explainers_are_clean():
    assert check_explainers.check_tree(ROOT) == []


def test_cli_exit_codes(tmp_path):
    script = str(ROOT / "scripts" / "check_explainers.py")
    ok = subprocess.run(
        [sys.executable, script, "--root", str(_tree(tmp_path))],
        capture_output=True,
        text=True,
        check=False,
    )
    assert ok.returncode == 0, ok.stdout + ok.stderr
    bad_root = tmp_path / "bad"
    _tree(bad_root, index="# none\n")
    bad = subprocess.run(
        [sys.executable, script, "--root", str(bad_root)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert bad.returncode == 1
    assert "not linked" in bad.stdout
