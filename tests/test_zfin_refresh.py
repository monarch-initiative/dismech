"""`just zfin-refresh --repin` must leave a reviewable manifest diff.

ZFIN publishes at unversioned URLs, so the pin in `data/zfin/MANIFEST.yaml` is
guaranteed to stop matching at the next load and `--repin` is the normal
recovery. That makes the repin path load-bearing for review: the manifest's
header carries the licence link, the lookup-not-citable explanation and the
drift procedure, and a repin that rewrote the file wholesale would delete all
of it while looking like a three-line checksum bump.

These exercise the contract `scripts/zfin_refresh.py` delegates to, against the
committed manifest, so they fail if the script ever goes back to dumping YAML.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
import yaml

from dismech.repo_root import repo_root
from dismech.structured_sources.base import ChecksumChange, repin_manifest

MANIFEST = repo_root() / "data" / "zfin" / "MANIFEST.yaml"


@pytest.fixture
def manifest_copy(tmp_path: Path) -> Path:
    target = tmp_path / "MANIFEST.yaml"
    shutil.copy(MANIFEST, target)
    return target


def _entry(path: Path, name: str) -> dict:
    data = yaml.safe_load(path.read_text())
    return next(e for e in data["bulk_files"] if e["name"] == name)


def test_a_repin_keeps_the_manifest_header(manifest_copy: Path) -> None:
    before = manifest_copy.read_text()
    old = _entry(manifest_copy, "fishPub.txt")

    repin_manifest(manifest_copy, [ChecksumChange(
        name="fishPub.txt", old_sha256=old["sha256"], new_sha256="f" * 64,
        size_bytes=old["size_bytes"] + 1024)], snapshot_date="2027-01-01")

    after = manifest_copy.read_text()
    assert "https://zfin.org/warranty.html" in after
    assert "LOOKUP source, not a citable one" in after
    assert "just zfin-refresh --repin" in after
    # Only the lines that changed: one sha, one size, the snapshot date.
    changed = [(a, b) for a, b in zip(before.splitlines(), after.splitlines(), strict=False) if a != b]
    assert len(changed) == 3, changed


def test_a_repin_records_the_new_checksum_and_date(manifest_copy: Path) -> None:
    old = _entry(manifest_copy, "aliases.txt")
    notes = repin_manifest(manifest_copy, [ChecksumChange(
        name="aliases.txt", old_sha256=old["sha256"], new_sha256="a" * 64,
        size_bytes=old["size_bytes"] + 10)], snapshot_date="2027-01-01")

    new = _entry(manifest_copy, "aliases.txt")
    assert new["sha256"] == "a" * 64
    assert new["size_bytes"] == old["size_bytes"] + 10
    assert yaml.safe_load(manifest_copy.read_text())["snapshot_date"] == "2027-01-01"
    assert any("aliases.txt" in note for note in notes)


def test_a_truncated_download_is_refused_rather_than_pinned(manifest_copy: Path) -> None:
    """A plain checksum comparison reads a half download as a new release."""
    old = _entry(manifest_copy, "fish_components_fish.txt")
    with pytest.raises(RuntimeError, match="refusing to repin"):
        repin_manifest(manifest_copy, [ChecksumChange(
            name="fish_components_fish.txt", old_sha256=old["sha256"],
            new_sha256="b" * 64, size_bytes=old["size_bytes"] // 10)])
    assert _entry(manifest_copy, "fish_components_fish.txt")["sha256"] == old["sha256"]


def test_every_pinned_table_is_one_the_lookup_reads() -> None:
    """A pinned file nothing reads is 10 MB downloaded on every refresh for no
    reason, which is what features.txt was before it fed the allele detail."""
    import importlib.util
    import sys

    script = repo_root() / "scripts" / "zfin_fish_candidates.py"
    spec = importlib.util.spec_from_file_location("zfin_fish_candidates_pinned", script)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    pinned = {e["name"] for e in yaml.safe_load(MANIFEST.read_text())["bulk_files"]}
    assert pinned == set(module.REQUIRED)
