#!/usr/bin/env python3
"""Check the standalone HTML explainers under ``docs/explainers/``.

An explainer is a single, self-contained HTML page published beside the
Markdown docs. MkDocs copies it verbatim into the built site, and the page
build commits that site, so every byte in it is carried twice in git and
served as-is. The convention (``docs/explainers/index.md``) is what this
checks:

* every ``.html`` file under ``docs/explainers/``, subfolders included (the
  disease cards live in ``cards/``), is at most ``MAX_BYTES``;
* it is a full document: a doctype, a ``<meta charset>``, a viewport meta and
  a ``<title>`` -- a claude.ai artifact has none of these until it is wrapped;
* it embeds no ``data:`` URI longer than ``MAX_DATA_URI_CHARS``;
* it loads nothing relative to itself (it must be one file), no external
  image, and no external script except a pinned version from an allowed CDN;
  the only external stylesheet allowed is Google Fonts;
* it is linked from ``docs/explainers/index.md`` by its path relative to that
  page (``cards/<slug>.html`` for a file in a subfolder), and every explainer
  that page links to exists. That page is what makes an explainer findable: raw
  HTML is neither themed nor indexed by MkDocs search.

Whole-tree and ungated in CI, like ``check-skill-files``: an explainer arrives
in a ``docs/``-only PR, which selects no pytest lane.

Usage
-----
    python scripts/check_explainers.py               # gate: exit 1 on any finding
    python scripts/check_explainers.py --root PATH   # check another checkout

>>> _pinned("https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js")
True
>>> _pinned("https://cdn.jsdelivr.net/npm/d3@7/dist/d3.min.js")
False
>>> _pinned("https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js")
True
>>> _pinned("https://example.org/d3@7.9.0/d3.min.js")
False
"""

from __future__ import annotations

import re
from html.parser import HTMLParser
from pathlib import Path

import typer

MAX_BYTES = 300 * 1024
MAX_DATA_URI_CHARS = 10 * 1024
EXPLAINER_DIR = Path("docs/explainers")
INDEX_NAME = "index.md"

# A script must come from one of these, with an exact x.y.z version in the path.
CDN_PREFIXES = (
    "https://cdnjs.cloudflare.com/ajax/libs/",
    "https://cdn.jsdelivr.net/npm/",
    "https://unpkg.com/",
)
STYLESHEET_PREFIXES = ("https://fonts.googleapis.com/",)
_VERSION = re.compile(r"[@/]v?\d+\.\d+\.\d+(?:[-.+][\w.]+)?(?:/|$)")
_DATA_URI = re.compile(r"data:[^\"')\s]+")
_CSS_URL = re.compile(r"url\(\s*['\"]?([^'\")\s]+)")
_MD_LINK = re.compile(r"""href="([^"#?]+\.html)"|\]\(([^)#?\s]+\.html)\)""")
_EXTERNAL = re.compile(r"^(?:https?:)?//", re.IGNORECASE)


def _pinned(url: str) -> bool:
    """Is ``url`` an allowed CDN script carrying an exact version?"""
    if not url.startswith(CDN_PREFIXES):
        return False
    rest = url.split("://", 1)[1].split("/", 1)[1]
    return bool(_VERSION.search(rest))


class _Tags(HTMLParser):
    """Collect the tags and attributes an explainer check needs."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.doctype = self.charset = self.viewport = self.title = False
        self.loads: list[tuple[str, str, str]] = []

    def handle_decl(self, decl: str) -> None:
        if decl.lower().startswith("doctype html"):
            self.doctype = True

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: (v or "") for k, v in attrs}
        if tag == "meta":
            self.charset = self.charset or "charset" in a
            self.viewport = self.viewport or a.get("name") == "viewport"
        elif tag == "title":
            self.title = True
        elif tag == "script" and a.get("src"):
            self.loads.append(("script", a["src"], ""))
        elif tag == "link" and a.get("href"):
            self.loads.append(("link", a["href"], a.get("rel", "").lower()))
        elif tag in ("img", "source", "video", "audio", "iframe", "embed") and a.get(
            "src"
        ):
            self.loads.append((tag, a["src"], ""))
        elif tag == "object" and a.get("data"):
            self.loads.append((tag, a["data"], ""))

    handle_startendtag = handle_starttag


def check_explainer(path: Path) -> list[str]:
    """Return the findings for one explainer file (empty when it conforms)."""
    findings: list[str] = []
    size = path.stat().st_size
    if size > MAX_BYTES:
        findings.append(f"{size:,} bytes, over the {MAX_BYTES:,}-byte budget")
    text = path.read_text(encoding="utf-8")
    tags = _Tags()
    tags.feed(text)
    for ok, what in (
        (tags.doctype, "<!doctype html>"),
        (tags.charset, "<meta charset>"),
        (tags.viewport, '<meta name="viewport">'),
        (tags.title, "<title>"),
    ):
        if not ok:
            findings.append(
                f"missing {what}: wrap a claude.ai artifact into a full document"
            )
    for uri in _DATA_URI.findall(text):
        if len(uri) > MAX_DATA_URI_CHARS:
            findings.append(
                f"embeds a {len(uri):,}-character data: URI (limit {MAX_DATA_URI_CHARS:,})"
            )
    for tag, url, rel in tags.loads:
        if url.startswith(("data:", "#")):
            continue
        if tag == "link" and rel in ("preconnect", "dns-prefetch", "icon", "canonical"):
            continue
        if not _EXTERNAL.match(url):
            findings.append(
                f"<{tag}> loads {url!r}: an explainer must be one self-contained file"
            )
        elif tag == "script":
            if not _pinned(url):
                findings.append(
                    f"script {url!r} is not a pinned version on an allowed CDN"
                )
        elif tag == "link" and "stylesheet" in rel:
            if not url.startswith(STYLESHEET_PREFIXES):
                findings.append(
                    f"stylesheet {url!r}: only Google Fonts may be loaded externally"
                )
        else:
            findings.append(f"<{tag}> loads external {url!r}: inline it instead")
    for url in _CSS_URL.findall(text):
        if _EXTERNAL.match(url):
            findings.append(f"CSS url({url}) loads an external resource")
    return findings


def _explainers(directory: Path) -> list[Path]:
    """Every explainer under ``directory``, subfolders included."""
    return sorted(directory.rglob("*.html"))


def check_tree(root: Path) -> list[str]:
    """Check every explainer under ``root`` and their landing page."""
    directory = root / EXPLAINER_DIR
    if not directory.is_dir():
        return []
    findings: list[str] = []
    explainers = _explainers(directory)
    for path in explainers:
        findings += [f"{path.relative_to(root)}: {f}" for f in check_explainer(path)]
    index = directory / INDEX_NAME
    linked: set[str] = set()
    if index.exists():
        for html_href, md_href in _MD_LINK.findall(index.read_text(encoding="utf-8")):
            linked.add(html_href or md_href)
    elif explainers:
        findings.append(
            f"{index.relative_to(root)}: missing; it is how explainers are found"
        )
    names = {path.relative_to(directory).as_posix() for path in explainers}
    for path in explainers:
        if path.relative_to(directory).as_posix() not in linked:
            findings.append(f"{path.relative_to(root)}: not linked from {INDEX_NAME}")
    for name in sorted(linked - names):
        findings.append(
            f"{index.relative_to(root)}: links to {name}, which does not exist"
        )
    return findings


def main(
    root: Path = typer.Option(Path("."), help="Repository checkout to check."),
) -> None:
    """Gate the HTML explainers in docs/explainers/."""
    findings = check_tree(root)
    count = len(_explainers(root / EXPLAINER_DIR))
    for finding in findings:
        typer.echo(f"ERROR {finding}")
    typer.echo(f"{count} explainer(s) checked, {len(findings)} finding(s)")
    if findings:
        raise typer.Exit(1)


if __name__ == "__main__":
    typer.run(main)
