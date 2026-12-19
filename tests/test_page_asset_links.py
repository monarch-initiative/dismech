"""Every ``../assets/...`` stylesheet or script a page links must be committed.

Pages are rendered by several workflows, and each one stages its own section
directory. When a workflow stages ``pages/<section>/`` but not the shared
``pages/assets/`` its renderer wrote to, the deployed pages link CSS that
returns 404 (issue #21514: every project page and the project index were
unstyled). These checks read the templates and a sample of committed pages,
so they run in well under a second.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from dismech.page_assets import PAGE_SECTION_DIRS, TEMPLATE_ASSETS

REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = REPO_ROOT / "src" / "dismech" / "templates"
PAGES_DIR = REPO_ROOT / "pages"
ASSETS_DIR = PAGES_DIR / "assets"

TEMPLATE_LINK_RE = re.compile(r"\{\{\s*assets_href\s*\}\}/([A-Za-z0-9_.-]+)")
PAGE_LINK_RE = re.compile(r"""(?:href|src)=["']\.\./assets/([^"'?#]+)""")

#: Pages sampled per section directory: the index plus the first and last page
#: by name. Links come from one template per page type, so a sample covers
#: every link a section uses without reading all ~12,000 pages (~40 s).
_SAMPLE_EDGE = 2


def _template_links() -> dict[str, set[str]]:
    links: dict[str, set[str]] = {}
    for path in sorted(TEMPLATE_DIR.glob("*.j2")):
        found = set(TEMPLATE_LINK_RE.findall(path.read_text(encoding="utf-8")))
        if found:
            links[path.name] = found
    return links


def _sampled_pages() -> list[Path]:
    sampled: list[Path] = []
    for section in sorted(PAGE_SECTION_DIRS):
        section_dir = PAGES_DIR / section
        if not section_dir.is_dir():
            continue
        pages = sorted(p for p in section_dir.glob("*.html") if p.name != "index.html")
        sampled.extend(pages[:_SAMPLE_EDGE] + pages[-_SAMPLE_EDGE:])
        index = section_dir / "index.html"
        if index.is_file():
            sampled.append(index)
    return sorted(set(sampled))


def test_template_asset_links_are_declared() -> None:
    """A template may only link assets the asset writer is told to emit."""
    for template_name, linked in _template_links().items():
        declared = {name for name, _ in TEMPLATE_ASSETS.get(template_name, ())}
        missing = linked - declared
        assert not missing, (
            f"{template_name} links {sorted(missing)} under assets_href, but "
            "TEMPLATE_ASSETS in dismech.page_assets does not declare them, so "
            "they are never written"
        )


def test_declared_asset_templates_exist() -> None:
    for template_name, specs in TEMPLATE_ASSETS.items():
        assert (TEMPLATE_DIR / template_name).is_file(), template_name
        for _, asset_template in specs:
            assert (TEMPLATE_DIR / asset_template).is_file(), asset_template


@pytest.mark.parametrize(
    "asset", sorted({name for specs in TEMPLATE_ASSETS.values() for name, _ in specs})
)
def test_template_assets_are_committed(asset: str) -> None:
    """Every asset a page template links exists in ``pages/assets/``."""
    assert (ASSETS_DIR / asset).is_file(), (
        f"pages/assets/{asset} is missing; the workflow that renders the pages "
        "linking it must stage pages/assets/ as well as its own section"
    )


def test_committed_page_asset_links_resolve() -> None:
    """A sample of committed pages links only assets that exist."""
    pages = _sampled_pages()
    assert pages, "no committed pages found under pages/"
    broken: list[str] = []
    for page in pages:
        for asset in PAGE_LINK_RE.findall(page.read_text(encoding="utf-8")):
            if not (ASSETS_DIR / asset).is_file():
                broken.append(f"{page.relative_to(REPO_ROOT)} -> ../assets/{asset}")
    assert not broken, "pages link missing assets:\n" + "\n".join(broken)
