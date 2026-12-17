"""Unified external asset writer and HTML whitespace compactor for generated pages.

Every full-page template under ``src/dismech/templates/`` renders its shared
CSS and static JS once into ``pages/assets/`` (or a sibling ``assets/`` folder
when rendered standalone in tests) and links them with content-hashed query
strings (``?v=<sha256[:10]>``). Keeping one asset pipeline across all page
types avoids duplicating stylesheets and scripts across thousands of HTML
files (issue #20632) and keeps rendering uniform across ``render.py``,
``genes/render.py``, and ``model_pages.py``.
"""

from __future__ import annotations

import hashlib
import re
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from jinja2 import Environment, Template

#: Declarative mapping from every full-page template to its external static
#: assets ``(output_filename, template_name)``.
TEMPLATE_ASSETS: dict[str, tuple[tuple[str, str], ...]] = {
    "classification.html.j2": (("classification.css", "_classification.css.j2"),),
    "classification_index.html.j2": (
        ("classification_index.css", "_classification_index.css.j2"),
    ),
    "comorbidity.html.j2": (
        ("comorbidity.css", "_comorbidity.css.j2"),
        ("comorbidity.js", "_comorbidity.js.j2"),
    ),
    "comorbidity_index.html.j2": (
        ("comorbidity_index.css", "_comorbidity_index.css.j2"),
    ),
    "disorder.html.j2": (
        ("disorder.css", "_disorder.css.j2"),
        ("pathograph.js", "_pathograph.js.j2"),
        ("disorder.js", "_disorder.js.j2"),
    ),
    "gene.html.j2": (("gene.css", "_gene.css.j2"),),
    "gene_index.html.j2": (
        ("gene_index.css", "_gene_index.css.j2"),
        ("gene_index.js", "_gene_index.js.j2"),
    ),
    "grouping.html.j2": (
        ("grouping.css", "_grouping.css.j2"),
        ("grouping.js", "_grouping.js.j2"),
    ),
    "grouping_index.html.j2": (("grouping_index.css", "_grouping_index.css.j2"),),
    "model_index.html.j2": (("model_index.css", "_model_index.css.j2"),),
    "model_page.html.j2": (("model_page.css", "_model_page.css.j2"),),
    "module.html.j2": (
        ("module.css", "_module.css.j2"),
        ("module_pathograph.js", "_module_pathograph.js.j2"),
        ("module.js", "_module.js.j2"),
    ),
    "module_collection.html.j2": (
        ("module_collection.css", "_module_collection.css.j2"),
    ),
    "module_collection_index.html.j2": (
        ("module_collection_index.css", "_module_collection_index.css.j2"),
    ),
    "module_index.html.j2": (
        ("module_index.css", "_module_index.css.j2"),
        ("module_index.js", "_module_index.js.j2"),
    ),
    "project.html.j2": (("project.css", "_project.css.j2"),),
    "project_index.html.j2": (("project_index.css", "_project_index.css.j2"),),
    "research_index.html.j2": (
        ("research_index.css", "_research_index.css.j2"),
        ("research_index.js", "_research_index.js.j2"),
    ),
    "research_report.html.j2": (("research_report.css", "_research_report.css.j2"),),
    "research_synthesis.html.j2": (
        ("research_synthesis.css", "_research_synthesis.css.j2"),
    ),
}

#: Output subdirectories directly under ``pages/`` whose pages share
#: ``pages/assets/`` via ``../assets``.
PAGE_SECTION_DIRS: frozenset[str] = frozenset(
    {
        "classifications",
        "comorbidities",
        "disorders",
        "genes",
        "groupings",
        "models",
        "module-collections",
        "modules",
        "projects",
        "research",
    }
)

_PRESERVE_WS_TAG_RE = re.compile(
    r"(<(?:pre|textarea|script|style)\b[^>]*>.*?</(?:pre|textarea|script|style)>)",
    re.IGNORECASE | re.DOTALL,
)

# Cache rendered (content, sha256[:10]) by (template_dir, template_name, context_key)
# so rendering thousands of pages renders each static asset exactly once.
_RENDERED_ASSET_CACHE: dict[tuple[str, str, str], tuple[str, str]] = {}


def strip_line_end_whitespace(text: str) -> str:
    """Remove renderer-introduced spaces at line ends without changing content."""
    return re.sub(r"[ \t]+(?=\r?\n|$)", "", text)


def compact_html_whitespace(text: str) -> str:
    """Remove redundant template indentation and blank lines outside raw blocks.

    Preserves text inside ``<pre>``, ``<textarea>``, ``<script>``, and
    ``<style>`` blocks. Outside those blocks, removes leading indentation on
    lines starting with ``<`` and collapses blank lines immediately after ``>``
    or directly before ``<`` while preserving internal paragraph breaks inside
    text nodes (such as ``white-space: pre-line`` tooltips or review notes).
    """
    parts = _PRESERVE_WS_TAG_RE.split(text)
    out: list[str] = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            out.append(strip_line_end_whitespace(part))
            continue
        cleaned = strip_line_end_whitespace(part)
        cleaned = re.sub(r"(?m)^[ \t]+(?=<)", "", cleaned)
        cleaned = re.sub(r">\n{2,}", ">\n", cleaned)
        cleaned = re.sub(r"\n{2,}(?=<)", "\n", cleaned)
        out.append(cleaned)
    return "".join(out)


def resolve_assets_target(output_path: Path) -> tuple[Path, str]:
    """Return ``(assets_dir, assets_href)`` for a generated HTML page path.

    Standard site pages live at ``pages/<section>/<page>.html`` and share
    ``pages/assets/`` via ``../assets``. Standalone/test outputs written outside
    a known section directory write to a sibling ``assets/`` directory so
    writes stay scoped to the caller's output directory.
    """
    if output_path.parent.name in PAGE_SECTION_DIRS:
        return output_path.parent.parent / "assets", "../assets"
    return output_path.parent / "assets", "assets"


def asset_version_key(filename: str) -> str:
    """Convert an asset filename such as ``disorder.css`` to ``disorder_css``."""
    return filename.replace(".", "_").replace("-", "_")


def _render_asset(
    env: Environment,
    template_name: str,
    context: Mapping[str, Any] | None = None,
) -> tuple[str, str]:
    template_dir = ""
    loader = getattr(env, "loader", None)
    searchpath = getattr(loader, "searchpath", None)
    if searchpath:
        template_dir = str(Path(searchpath[0]).resolve())
    ctx_key = "" if not context else repr(sorted(context.items()))
    cache_key = (template_dir, template_name, ctx_key)
    cached = _RENDERED_ASSET_CACHE.get(cache_key)
    if cached is not None:
        return cached
    rendered = strip_line_end_whitespace(
        env.get_template(template_name).render(**(context or {}))
    )
    digest = hashlib.sha256(rendered.encode("utf-8")).hexdigest()[:10]
    _RENDERED_ASSET_CACHE[cache_key] = (rendered, digest)
    return rendered, digest


def write_page_assets(
    output_path: Path,
    specs: Sequence[tuple[str, str]],
    *,
    env: Environment,
    context: Mapping[str, Any] | None = None,
) -> tuple[str, dict[str, str]]:
    """Write external CSS/JS assets for ``output_path`` if missing or changed.

    Args:
        output_path: Destination HTML file path (used to locate ``assets/``).
        specs: Sequence of ``(output_filename, template_name)`` pairs, e.g.
            ``[("gene.css", "_gene.css.j2")]``.
        env: Jinja2 environment holding the asset templates.
        context: Optional extra template context for static-per-build assets.

    Returns:
        ``(assets_href, asset_versions)`` where ``asset_versions`` maps
        ``asset_version_key(filename)`` (e.g. ``"gene_css"``) to its 10-char
        SHA-256 cache-busting digest.
    """
    assets_dir, assets_href = resolve_assets_target(output_path)
    assets_dir.mkdir(parents=True, exist_ok=True)
    versions: dict[str, str] = {}
    for filename, template_name in specs:
        content, digest = _render_asset(env, template_name, context=context)
        target = assets_dir / filename
        if not target.is_file() or target.read_text(encoding="utf-8") != content:
            target.write_text(content, encoding="utf-8")
        versions[asset_version_key(filename)] = digest
    return assets_href, versions


def render_page_to_file(
    template: Template,
    output_path: Path,
    *,
    asset_context: Mapping[str, Any] | None = None,
    **context: Any,
) -> Path:
    """Write external assets, render ``template`` with compacted whitespace, and save."""
    template_name = template.name or ""
    specs = TEMPLATE_ASSETS.get(template_name, ())
    assets_href, asset_versions = write_page_assets(
        output_path,
        specs,
        env=template.environment,
        context=asset_context,
    )
    html = compact_html_whitespace(
        template.render(
            assets_href=assets_href,
            asset_versions=asset_versions,
            **context,
        )
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")
    return output_path
