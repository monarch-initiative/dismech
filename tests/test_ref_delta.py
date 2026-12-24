"""The ratchet gates' delta baseline equals their whole-tree baseline.

``dismech.ref_delta`` lets a ratchet gate rebuild its base-branch baseline from
the working-tree findings of unchanged files plus a scan of the changed files'
ref copies. These tests pin the two properties that makes safe: the result is
the same Counter the whole-tree scan gives, and a file the ref does not hold
byte for byte is never treated as unchanged.
"""

import subprocess
from pathlib import Path

import pytest
import yaml

from dismech.ref_delta import findings_at_ref, ref_delta
from scripts import check_snippet_length as csl

SHORT = "Too short"
LONG = "This sentence is comfortably long enough to pass the gate."


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)


def _write(root: Path, name: str, *snippets: str) -> None:
    path = root / "kb" / "disorders" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    entry = {"evidence": [{"reference": "PMID:1", "snippet": s} for s in snippets]}
    path.write_text(yaml.safe_dump(entry), encoding="utf-8")


@pytest.fixture
def repo(tmp_path):
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "t@example.org")
    _git(tmp_path, "config", "user.name", "t")
    _write(tmp_path, "Unchanged.yaml", SHORT, LONG)
    _write(tmp_path, "Modified.yaml", SHORT)
    _write(tmp_path, "Deleted.yaml", SHORT)
    _git(tmp_path, "add", "kb")
    _git(tmp_path, "commit", "-q", "-m", "base")
    return tmp_path


def _scan(root: Path):
    return csl.scan_repo(scan_dir=root / "kb", rel_to=root)


def _new(root: Path):
    head = _scan(root)
    baseline = csl.baseline_from_ref("HEAD", root=root, head_findings=head)
    return [(rel, snippet) for rel, _, _, snippet in csl.new_findings(head, baseline)]


def test_clean_tree_matches_everything_and_extracts_nothing(repo):
    with ref_delta("HEAD", repo, "kb") as delta:
        assert delta.identical == {
            "kb/disorders/Unchanged.yaml",
            "kb/disorders/Modified.yaml",
            "kb/disorders/Deleted.yaml",
        }
        assert delta.differing_at_ref == ()
        assert list(delta.scan_dir.rglob("*.yaml")) == []
    assert _new(repo) == []


def test_delta_baseline_equals_whole_tree_baseline(repo):
    _write(repo, "Modified.yaml", SHORT, "Also short")
    (repo / "kb" / "disorders" / "Deleted.yaml").unlink()
    _write(repo, "Untracked.yaml", "Brand new")
    head = _scan(repo)
    whole_tree = csl.baseline_from_ref("HEAD", root=repo)
    delta = csl.baseline_from_ref("HEAD", root=repo, head_findings=head)
    assert delta == whole_tree
    assert sum(whole_tree.values()) == 3


def test_untracked_file_is_not_grandfathered(repo):
    _write(repo, "Untracked.yaml", "Brand new")
    assert _new(repo) == [("kb/disorders/Untracked.yaml", "Brand new")]


def test_uncommitted_edit_is_not_grandfathered(repo):
    _write(repo, "Modified.yaml", SHORT, "Also short")
    assert _new(repo) == [("kb/disorders/Modified.yaml", "Also short")]


def test_second_copy_of_a_grandfathered_snippet_fails(repo):
    _write(repo, "Modified.yaml", SHORT, SHORT)
    assert _new(repo) == [("kb/disorders/Modified.yaml", SHORT)]


def test_deleted_file_keeps_its_baseline_entry_and_adds_no_finding(repo):
    (repo / "kb" / "disorders" / "Deleted.yaml").unlink()
    head = _scan(repo)
    baseline = csl.baseline_from_ref("HEAD", root=repo, head_findings=head)
    assert any(key.startswith("kb/disorders/Deleted.yaml\t") for key in baseline)
    assert csl.new_findings(head, baseline) == []


def test_unreadable_ref_gives_no_shortcut(repo):
    with ref_delta("no-such-ref", repo, "kb") as delta:
        assert delta is None
    assert findings_at_ref("no-such-ref", repo, "kb", [], lambda *_: []) is None


def test_too_many_differing_files_gives_no_shortcut(repo):
    _write(repo, "Modified.yaml", LONG)
    with ref_delta("HEAD", repo, "kb", max_paths=0) as delta:
        assert delta is None
    # ...and the gate still answers, through its whole-tree path.
    assert csl.baseline_from_ref(
        "HEAD", root=repo, head_findings=_scan(repo)
    ) == csl.baseline_from_ref("HEAD", root=repo)
