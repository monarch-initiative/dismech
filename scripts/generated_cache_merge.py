"""Lossless, additive reconciliation of conflicted generated CSV blobs.

This module never fetches, reads, or writes a cache file. Its caller supplies
Git blobs and remains responsible for validating Git paths, modes, merge state,
and the final tree before publishing anything. Generated files outside the three
documented CSV shapes are deliberately unsupported.

The three shapes are ``cache/<prefix>/terms.csv``, ``cache/enums/*.csv``, and
``cache/mod_models/genotypes.csv``. The last carries six columns rather than
three, and its CURIE prefix names a model-organism database (``MGI:``, ``ZFIN:``)
rather than the cache directory it sits in, so it needs its own row check.

Every surviving row comes from an input, unchanged as parsed CSV fields.
Deletions, edits (including timestamp edits), malformed input, and competing
rows for one CURIE require the shepherd's judgement; none are auto-resolved.

One competing case needs no judgement, and a caller may opt into it by naming
the side that is the base branch: two tips that each added the same CURIE with
the same label and differ only in ``retrieved_at``. That is two validation runs
caching one term on the same day (#14333), and the row already on the base
branch is kept, which is what rebasing the other tip by hand produces.
"""

from __future__ import annotations

import csv
import io
import re
import sys
from datetime import datetime
from pathlib import Path

# Reuse the repository's structural contract without installing the project or
# its ontology dependencies. This module and term_cache_integrity are stdlib-only.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from dismech.term_cache_integrity import (
    _CURIE_RE,
    _TIMESTAMP_RE,
    EXPECTED_ENUM_HEADER,
    EXPECTED_HEADER,
    _check_enum_row,
    _check_row,
)

_TERM_PATH = re.compile(r"cache/([A-Za-z][A-Za-z0-9._]*)/terms\.csv")
_ENUM_PATH = re.compile(r"cache/enums/[A-Za-z0-9][A-Za-z0-9_.-]*\.csv")
# Exactly one file, not a directory glob: a sibling added later would have to be
# shown to share this contract before it could be reconciled (#15395).
_GENOTYPE_PATH = re.compile(r"cache/mod_models/genotypes\.csv")

EXPECTED_GENOTYPE_HEADER = [
    "curie",
    "label",
    "category",
    "taxon",
    "source_label",
    "retrieved_at",
]
# The model-organism databases this cache records a record from. `check-model-
# mappings` keeps no allowlist of its own, so this one is sourced from the
# documented scope of `model_mappings`: an MGI genotype, a ZFIN fish, or an RGD
# strain. A further MOD needs a deliberate one-line addition here, and until it
# gets one the job refuses the conflict rather than reconciling a shape nobody
# has checked.
# Exact case, unlike the term caches' prefix check. There the comparison target
# is the cache directory name and the canonical spelling genuinely varies
# (`hgnc:` lowercase, `NCBITaxon:` mixed), so it folds case. Here the set is
# three fixed prefixes whose spelling CLAUDE.md prescribes exactly ("spell
# prefixes as Biolink does": `Xenbase:` not `XENBASE:`), so a mis-cased row is
# itself a defect to fix by hand rather than something to reconcile silently.
_MOD_PREFIXES = frozenset({"MGI", "RGD", "ZFIN"})
_GENOTYPE_TAXON_PREFIX = "NCBITaxon"


class UnsafeMerge(ValueError):
    """The input cannot be reconciled without choosing or discarding data."""


def is_supported_cache_path(path: str) -> bool:
    """Whether an exact repository-relative path has a supported CSV shape.

    This is a lexical allowlist, not a filesystem or Git-mode safety check.
    No normalization is performed: traversal, absolute paths, and backslashes
    must never become a supported path through normalization.
    """
    return bool(
        _ENUM_PATH.fullmatch(path)
        or _TERM_PATH.fullmatch(path)
        or _GENOTYPE_PATH.fullmatch(path)
    )


def _check_genotype_row(row: list[str]) -> list[str]:
    """Return structural problems with one model-organism genotype row.

    Deliberately says nothing about whether the record *is* a genotype.
    `category` is cached precisely so `check-model-mappings` can report a gene
    identifier used in a genotype slot as NOT_A_GENOTYPE; requiring
    `biolink:Genotype` here would make this job refuse to reconcile the very
    rows that gate exists to surface.
    """
    if len(row) > len(EXPECTED_GENOTYPE_HEADER):
        # Same signature as #7682 in the term caches: an unquoted comma in the
        # label truncates it and shifts its tail along the remaining columns.
        return [
            (
                f"row parses to {len(row)} fields, expected 6 "
                "(unquoted comma in a label truncates it — see #7682); "
                f"fields: {row!r}"
            )
        ]
    if len(row) < len(EXPECTED_GENOTYPE_HEADER):
        return [f"row parses to {len(row)} fields, expected 6; fields: {row!r}"]

    curie, label, category, taxon, source_label, retrieved_at = row
    reasons: list[str] = []

    if not _CURIE_RE.match(curie):
        reasons.append(f"curie {curie!r} is not a PREFIX:LOCALID CURIE")
    elif curie.split(":", 1)[0] not in _MOD_PREFIXES:
        reasons.append(
            f"curie {curie!r} has prefix {curie.split(':', 1)[0]!r}, expected one "
            "of MGI, RGD, ZFIN (this cache holds model-organism database records, "
            "so its prefix is not the cache directory name)"
        )
    for name, value in (
        ("label", label),
        ("category", category),
        ("source_label", source_label),
    ):
        if not value.strip():
            reasons.append(f"{name} is empty")

    # Pinned rather than merely required to be a CURIE: a field shift that keeps
    # the arity at six would otherwise slide `category` into this column, and
    # `biolink:Genotype` is itself a well-formed CURIE.
    if not taxon.strip():
        reasons.append("taxon is empty")
    elif not _CURIE_RE.match(taxon):
        reasons.append(f"taxon {taxon!r} is not a PREFIX:LOCALID CURIE")
    elif taxon.split(":", 1)[0] != _GENOTYPE_TAXON_PREFIX:
        reasons.append(
            f"taxon {taxon!r} has prefix {taxon.split(':', 1)[0]!r}, expected "
            "'NCBITaxon'"
        )

    if not retrieved_at.strip():
        reasons.append("retrieved_at is empty")
    else:
        try:
            datetime.fromisoformat(retrieved_at)
        except ValueError:
            reasons.append(
                f"retrieved_at {retrieved_at!r} is not a parseable ISO-8601 timestamp"
            )
        else:
            if not _TIMESTAMP_RE.match(retrieved_at):
                reasons.append(
                    f"retrieved_at {retrieved_at!r} is missing its time component "
                    "(the cache writer always emits an ISO-8601 date and time)"
                )

    return reasons


def _shape(path: str) -> str:
    """Which of the three supported CSV shapes an exact path carries."""
    if _ENUM_PATH.fullmatch(path):
        return "enum"
    if _GENOTYPE_PATH.fullmatch(path):
        return "genotype"
    return "term"


def _expected_header(shape: str) -> list[str]:
    if shape == "enum":
        return EXPECTED_ENUM_HEADER
    if shape == "genotype":
        return EXPECTED_GENOTYPE_HEADER
    return EXPECTED_HEADER


def _check_shape_row(shape: str, path: str, row: list[str]) -> list[str]:
    if shape == "enum":
        return _check_enum_row(row)
    if shape == "genotype":
        return _check_genotype_row(row)
    return _check_row(row, path.split("/")[1])


def _check_quoting(text: str) -> None:
    """Reject bare quotes that even csv.reader(strict=True) accepts.

    Keep valid escaped quotes and quoted multiline labels; CSV reserialization
    must never turn an ambiguously malformed input into a clean-looking row.
    """
    state = "start"
    for character in text:
        if state == "quoted":
            if character == '"':
                state = "closed"
        elif state == "closed":
            if character == '"':
                state = "quoted"
            elif character in ",\r\n":
                state = "start"
            else:
                raise UnsafeMerge("unexpected character after closing CSV quote")
        elif character == '"':
            if state != "start":
                raise UnsafeMerge("bare quote in an unquoted CSV field")
            state = "quoted"
        elif character in ",\r\n":
            state = "start"
        else:
            state = "unquoted"
    if state == "quoted":
        raise UnsafeMerge("unterminated quoted CSV field")


def _parse(path: str, blob: bytes, side: str) -> dict[str, tuple[str, ...]]:
    """Validate an entire blob before permitting any reconciliation."""
    shape = _shape(path)
    expected_header = _expected_header(shape)
    try:
        text = blob.decode("utf-8", errors="strict")
        if "\x00" in text:
            raise UnsafeMerge("NUL byte in CSV")
        _check_quoting(text)
        reader = csv.reader(io.StringIO(text, newline=""), strict=True)
        header = next(reader, None)
        if header != expected_header:
            raise UnsafeMerge(f"expected header {expected_header!r}, got {header!r}")
        rows: dict[str, tuple[str, ...]] = {}
        for row in reader:
            problems = _check_shape_row(shape, path, row)
            # The shared check uses a regex ending in $, which also matches
            # before a final newline. Identifiers themselves must have no
            # whitespace, even inside an otherwise legal quoted CSV field.
            if row and any(character.isspace() for character in row[0]):
                problems.append("whitespace in CURIE")
            if problems:
                raise UnsafeMerge(f"line {reader.line_num}: {'; '.join(problems)}")
            key = row[0].casefold()
            if key in rows:
                raise UnsafeMerge(f"line {reader.line_num}: duplicate CURIE {row[0]!r}")
            rows[key] = tuple(row)
        return rows
    except (UnicodeDecodeError, csv.Error, UnsafeMerge) as error:
        raise UnsafeMerge(f"{path} ({side}): {error}") from error


def _serialize(header: list[str], rows: list[tuple[str, ...]]) -> bytes:
    """Write canonical LF record endings without changing quoted label text."""
    record = io.StringIO(newline="")
    # CRLF makes csv.writer quote labels containing either CR or LF. Strip
    # only each record's terminator; global newline replacement would alter a
    # multiline label, and a bare-LF writer need not quote embedded CRs.
    # All output records intentionally use LF, even for CRLF input, matching
    # the cache CSV invariant in .gitattributes; quoted field values stay intact.
    writer = csv.writer(record, lineterminator="\r\n")
    output: list[str] = []
    for row in [header, *rows]:
        record.seek(0)
        record.truncate(0)
        writer.writerow(row)
        output.append(record.getvalue()[:-2] + "\n")
    return "".join(output).encode("utf-8")


def _differ_only_in_timestamp(
    left: tuple[str, ...], right: tuple[str, ...], width: int
) -> bool:
    """Whether two rows agree on every field but their trailing timestamp.

    ``width`` is the shape's column count. Enum rows have one field, so two
    differing enum rows never qualify. The term and genotype shapes both carry
    ``retrieved_at`` last, so the same comparison serves them unchanged.
    """
    return (
        width > 1
        and len(left) == len(right) == width
        and left[:-1] == right[:-1]
        and left[-1] != right[-1]
    )


def merge_cache_csv(
    path: str,
    base: bytes | None,
    ours: bytes,
    theirs: bytes,
    *,
    base_branch_side: str | None = None,
) -> bytes:
    """Return an additive union, or raise UnsafeMerge without side effects.

    ``base=None`` is allowed only for an add/add conflict whose ancestor has
    no file. Both tips must supply complete blobs. All ancestor rows must occur
    unchanged on both tips, and shared CURIEs must have identical fields,
    including their original timestamp. Case variants of one CURIE collide.

    ``base_branch_side`` (``"ours"`` or ``"theirs"``) relaxes exactly one of
    those rules. A CURIE that both tips *added*, spelled identically and with
    the same label, may differ in ``retrieved_at``; the named side's row is
    kept. The choice is by side, never by earliest or latest timestamp, so the
    result is the row the base branch already carries. Ancestor rows stay
    strict: a timestamp change to a row both tips inherited is an edit. This
    applies to the term and genotype shapes alike, since both carry
    ``retrieved_at`` last; enum caches have no timestamp column and are
    unaffected.

    Output uses the repository's codepoint CURIE sort and LF record endings;
    CSV quoting may be normalized, while every field value is preserved.
    """
    if not is_supported_cache_path(path):
        raise UnsafeMerge(f"unsupported cache path: {path!r}")
    if base_branch_side not in (None, "ours", "theirs"):
        raise UnsafeMerge(f"unknown base_branch_side: {base_branch_side!r}")
    ancestor = {} if base is None else _parse(path, base, "base")
    left = _parse(path, ours, "ours")
    right = _parse(path, theirs, "theirs")

    for side, rows in (("ours", left), ("theirs", right)):
        for key, row in ancestor.items():
            if key not in rows:
                raise UnsafeMerge(f"{path} ({side}): deleted ancestor CURIE {row[0]!r}")
            if rows[key] != row:
                raise UnsafeMerge(f"{path} ({side}): changed ancestor CURIE {row[0]!r}")

    merged = left.copy()
    for key, row in right.items():
        if key in merged and merged[key] != row:
            if not _differ_only_in_timestamp(
                merged[key], row, len(_expected_header(_shape(path)))
            ) or (base_branch_side is None):
                raise UnsafeMerge(f"{path}: competing rows for CURIE {row[0]!r}")
            if base_branch_side == "ours":
                continue
        merged[key] = row

    header = _expected_header(_shape(path))
    output = _serialize(header, sorted(merged.values(), key=lambda row: row[0]))
    # Guard the serialization boundary as well as the union: no source field
    # may disappear or change even for unusual but valid CSV quoting.
    if _parse(path, output, "result") != merged:
        raise UnsafeMerge(f"{path}: CSV round trip changed a source row")
    return output
