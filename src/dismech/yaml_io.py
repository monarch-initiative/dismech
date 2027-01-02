"""Shared YAML loading helpers backed by libyaml.

PyYAML ships two SafeLoader implementations: a pure-Python one (``yaml.SafeLoader``,
what ``yaml.safe_load`` uses) and a C one built on libyaml (``yaml.CSafeLoader``).
They accept the same documents and produce the same Python objects; the C loader is
simply an order of magnitude faster.

That gap is not academic here. The KB is ~1700 disorder files, and a single walk of
the corpus costs ~89s under the pure-Python loader versus ~7s under libyaml. Several
tests walk the whole corpus, so the parser choice dominated CI wall-clock time
(issue #7502).

``render.py``, ``export/utils.py``, and ``reference_snippet_audit.py`` each grew their
own copy of the loader shim (issue #5198). This module consolidates them so there is
one place to import from and one place to test.

Use :func:`safe_load` anywhere ``yaml.safe_load`` would have been used. When libyaml
is unavailable the module falls back to the pure-Python loader, so behaviour is
correct everywhere and merely slower.
"""

from __future__ import annotations

import hashlib
import os
import pickle
import tempfile
from collections.abc import Iterator
from pathlib import Path
from typing import IO, Any

import yaml

try:  # pragma: no cover - exercised implicitly wherever YAML is loaded
    from yaml import CSafeLoader as SafeLoader
except ImportError:  # pragma: no cover - only when libyaml is not built
    from yaml import SafeLoader  # type: ignore[assignment]

__all__ = [
    "HAVE_LIBYAML",
    "PARSE_CACHE_ENV",
    "SafeLoader",
    "find_duplicate_keys",
    "safe_load",
    "safe_load_path",
]

#: Whether the fast libyaml-backed loader is in use. Informational only — callers
#: get correct results either way.
HAVE_LIBYAML = SafeLoader is not yaml.SafeLoader


#: Environment variable naming a directory in which to share parses between
#: processes. Unset (the default) means every call parses.
#:
#: CI runs some 45 whole-repo gates as separate processes, and most of them parse
#: every KB file. Unpickling a parsed document is about 25 times faster than
#: parsing its YAML, so with this set only the first process to reach a file pays
#: for it. Entries are keyed on the text itself, so an edited file is a different
#: entry and never a stale one. The directory holds pickles: point it at one that
#: is private to the job, and do not carry it from one job to another.
PARSE_CACHE_ENV = "DISMECH_PARSE_CACHE_DIR"

#: Shorter documents are parsed directly; a file per tiny document is not worth it.
_PARSE_CACHE_MIN_BYTES = 2048


def safe_load(stream: str | bytes | IO[str] | IO[bytes]) -> Any:
    """Drop-in replacement for :func:`yaml.safe_load` using the fastest safe loader.

    Every call returns its own copy of the document, whether or not
    :data:`PARSE_CACHE_ENV` is set.
    """
    cache_dir = os.environ.get(PARSE_CACHE_ENV)
    if cache_dir:
        return _load_through_cache(stream, Path(cache_dir))
    return yaml.load(stream, Loader=SafeLoader)


def _load_through_cache(
    stream: str | bytes | IO[str] | IO[bytes], cache_dir: Path
) -> Any:
    if isinstance(stream, (str, bytes)):
        content = stream
    elif stream.seekable():
        # Rewound so that a parse error still names the file it came from.
        start = stream.tell()
        content = stream.read()
        stream.seek(start)
    else:
        return yaml.load(stream, Loader=SafeLoader)

    raw = content.encode("utf-8") if isinstance(content, str) else content
    if len(raw) < _PARSE_CACHE_MIN_BYTES:
        return yaml.load(stream, Loader=SafeLoader)

    entry = cache_dir / f"{hashlib.blake2b(raw, digest_size=20).hexdigest()}.pickle"
    if entry.exists():
        return pickle.loads(entry.read_bytes())

    document = yaml.load(stream, Loader=SafeLoader)
    cache_dir.mkdir(parents=True, exist_ok=True)
    # Written under a temporary name and renamed, so that a process reading at
    # the same moment sees a whole entry or none.
    with tempfile.NamedTemporaryFile(dir=cache_dir, delete=False) as handle:
        pickle.dump(document, handle, protocol=pickle.HIGHEST_PROTOCOL)
    os.replace(handle.name, entry)
    return document


def safe_load_path(path: str | Path, encoding: str = "utf-8") -> Any:
    """Read and parse a YAML file.

    Convenience for the very common ``safe_load(path.read_text())`` pairing, and
    the reason it pins ``utf-8`` rather than inheriting the platform's locale
    default the way a bare ``read_text()`` does.
    """
    return safe_load(Path(path).read_text(encoding=encoding))


def _walk_nodes(node: Any, path: str) -> Iterator[tuple[str, str, int]]:
    """Yield ``(path, key, line)`` for every duplicated key at or below ``node``."""
    if isinstance(node, yaml.MappingNode):
        seen: set[str] = set()
        for key_node, value_node in node.value:
            raw = getattr(key_node, "value", None)
            # A scalar key composes to a str. A YAML *complex* key (``? [a, b]``)
            # composes to a sequence/mapping node whose value is a list, which is
            # unhashable — fall back to its repr so an exotic document cannot
            # crash a check that runs over the whole corpus on every build.
            key = raw if isinstance(raw, str) else repr(raw)
            if key in seen:
                yield (path or "<document root>", key, key_node.start_mark.line + 1)
            seen.add(key)
            yield from _walk_nodes(value_node, f"{path}.{key}" if path else key)
    elif isinstance(node, yaml.SequenceNode):
        for index, child in enumerate(node.value):
            yield from _walk_nodes(child, f"{path}[{index}]")


def find_duplicate_keys(text: str) -> list[tuple[str, str, int]]:
    """Return every duplicated mapping key in ``text`` as ``(path, key, line)``.

    PyYAML's safe loaders — the ones the rest of this codebase uses — accept a
    duplicated mapping key silently and keep the *last* value. That makes a
    duplicate invisible to every test and renderer here, while the ruamel-backed
    ``linkml-reference-validator`` rejects the same file outright.

    The gap has teeth because duplicates arrive by *merge*, not by authoring: two
    concurrent PRs each adding a ``classifications:`` block at a different point in
    one file merge without a git conflict and produce a document no strict parser
    will read. Both PRs pass their own CI; main goes red afterwards (issue #8623).

    This composes the node tree rather than constructing objects, so it stays cheap
    enough to run over the whole corpus.
    """
    return list(_walk_nodes(yaml.compose(text, Loader=SafeLoader), ""))
