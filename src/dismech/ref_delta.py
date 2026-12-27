"""Find what differs between a git ref and the working tree, cheaply.

The ratchet gates (``check_snippet_length``, ``check_title_snippets``,
``check_retired_support_prose``, ``check_reference_titles``,
``check_gene_activity_grounding``, ``check_snippet_grading``) fail only on
findings a change *adds* over its base branch. Each used to work that out by
extracting the base branch's whole ``kb/`` and scanning it a second time. On a
merge-queue build the two trees differ in a handful of files out of several
thousand, so nearly all of that second scan re-derived findings the first scan
had just produced.

:func:`ref_delta` says which files are byte-identical at the ref and in the
working tree, and extracts the ref's copy of only the ones that are not. A gate
then builds the *same* baseline it built before: the working-tree findings of
the identical files, plus a scan of the extracted ref copies.

"Identical" is decided by content -- the ref's blob id against a hash of the
file on disk -- not by ``git diff``. A file that is untracked, ignored, or
modified but uncommitted is therefore never mistaken for one the base branch
already holds, which would grandfather its findings and let the gate pass.
A file whose hash cannot be matched (a checkout filter, a symlink) is treated
as differing; that costs a scan of one file and cannot change a result.
"""

from __future__ import annotations

import hashlib
import io
import subprocess
import sys
import tarfile
import tempfile
from collections.abc import Callable, Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

__all__ = ["MAX_DIFFERING_PATHS", "RefDelta", "findings_at_ref", "ref_delta"]

# Above this many differing files the per-path extraction is not worth it (and
# the argument list gets long): the caller falls back to its whole-tree path.
MAX_DIFFERING_PATHS = 1500

_REGULAR_FILE_MODES = frozenset({"100644", "100755"})


@dataclass(frozen=True)
class RefDelta:
    """Which scanned files match the ref, and where the ref's other copies are.

    ``identical`` holds repo-relative POSIX paths whose content is the same at
    the ref and on disk. ``base_dir`` is a temporary directory laid out like the
    repository root and holding the ref's copy of every scanned file that is
    *not* identical (changed on disk, or absent from disk). ``scan_dir`` is the
    scanned subtree inside it; it always exists, and is empty when nothing
    differs.
    """

    identical: frozenset[str]
    base_dir: Path
    scan_dir: Path
    differing_at_ref: tuple[str, ...]


def _git(root: Path, *args: str) -> bytes | None:
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, check=False
        )
    except (FileNotFoundError, OSError) as exc:
        print(f"ref delta: git {args[0]} could not run: {exc}", file=sys.stderr)
        return None
    if proc.returncode != 0:
        detail = (
            proc.stderr.decode("utf-8", "replace").strip() or f"exit {proc.returncode}"
        )
        print(f"ref delta: git {args[0]} failed: {detail}", file=sys.stderr)
        return None
    return proc.stdout


def _blob_id(data: bytes, hex_length: int) -> str:
    digest = hashlib.sha256() if hex_length == 64 else hashlib.sha1()
    digest.update(b"blob %d\0" % len(data))
    digest.update(data)
    return digest.hexdigest()


def _tree_at_ref(root: Path, ref: str, scan_rel: str, suffix: str):
    """``{path: (mode, blob id)}`` for the scanned files at *ref*, or ``None``."""
    out = _git(root, "ls-tree", "-r", "-z", ref, "--", scan_rel)
    if out is None:
        return None
    tree: dict[str, tuple[str, str]] = {}
    for entry in out.split(b"\0"):
        if not entry:
            continue
        meta, _, raw_path = entry.partition(b"\t")
        mode, kind, blob = meta.decode("ascii").split()
        path = raw_path.decode("utf-8", "surrogateescape")
        if kind == "blob" and path.endswith(suffix):
            tree[path] = (mode, blob)
    return tree


@contextmanager
def ref_delta(
    ref: str,
    root: Path,
    scan_rel: str,
    suffix: str = ".yaml",
    max_paths: int = MAX_DIFFERING_PATHS,
) -> Iterator[RefDelta | None]:
    """Yield a :class:`RefDelta` for *scan_rel* at *ref*, or ``None``.

    ``None`` means "no shortcut available" -- the ref is unreadable, git is
    missing, *scan_rel* holds no scanned file at the ref, or too many files
    differ -- and the caller should do what it did before this existed. It
    never means "nothing differs".
    """
    tree = _tree_at_ref(root, ref, scan_rel, suffix)
    if not tree:
        # ``git ls-tree`` succeeds with no output when *scan_rel* is absent at
        # the ref, where ``git archive`` fails. Hand an empty listing back to
        # the caller's whole-tree path so that case keeps its old outcome (the
        # committed baseline) and does not become an empty baseline here.
        yield None
        return
    identical: set[str] = set()
    differing: list[str] = []
    for path, (mode, blob) in tree.items():
        on_disk = root / path
        same = False
        if (
            mode in _REGULAR_FILE_MODES
            and on_disk.is_file()
            and not on_disk.is_symlink()
        ):
            try:
                same = _blob_id(on_disk.read_bytes(), len(blob)) == blob
            except OSError:
                same = False
        if same:
            identical.add(path)
        else:
            differing.append(path)
    if len(differing) > max_paths:
        print(
            f"ref delta: {len(differing)} file(s) differ from {ref!r} (more than "
            f"{max_paths}); scanning the whole tree at the ref instead",
            file=sys.stderr,
        )
        yield None
        return
    differing.sort()
    with tempfile.TemporaryDirectory() as tmp:
        base_dir = Path(tmp)
        scan_dir = base_dir / scan_rel
        scan_dir.mkdir(parents=True, exist_ok=True)
        if differing:
            archive = _git(root, "archive", "--format=tar", ref, "--", *differing)
            if archive is None:
                yield None
                return
            try:
                with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
                    tar.extractall(base_dir, filter="data")
            except tarfile.TarError as exc:
                print(
                    f"ref delta: unreadable archive for {ref!r}: {exc}",
                    file=sys.stderr,
                )
                yield None
                return
        yield RefDelta(frozenset(identical), base_dir, scan_dir, tuple(differing))


def findings_at_ref(
    ref: str,
    root: Path,
    scan_rel: str,
    head_findings: Iterable[tuple],
    scan_tree: Callable[[Path, Path], Iterable[tuple]],
) -> list[tuple] | None:
    """The findings a per-file scan would report for *scan_rel* at *ref*.

    *head_findings* are the findings of the working tree under *root*, each a
    tuple whose first element is the repo-relative path. *scan_tree* is called
    as ``scan_tree(scan_dir, rel_to)`` on the extracted ref copies and must
    return findings of the same shape. Only valid for a scan whose findings for
    a file depend on that file's content alone (plus resources read from the
    working tree on both sides, such as ``references_cache/``).

    Returns ``None`` when no shortcut is available; see :func:`ref_delta`.
    """
    with ref_delta(ref, root, scan_rel) as delta:
        if delta is None:
            return None
        kept = [finding for finding in head_findings if finding[0] in delta.identical]
        return kept + list(scan_tree(delta.scan_dir, delta.base_dir))
