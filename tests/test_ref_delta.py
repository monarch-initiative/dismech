"""The ratchet gates' delta baseline equals their whole-tree baseline.

``dismech.ref_delta`` lets a ratchet gate rebuild its base-branch baseline from
the working-tree findings of unchanged files plus a scan of the changed files'
ref copies. These tests pin the two properties that makes safe: the result is
the same Counter the whole-tree scan gives, and a file the ref does not hold
byte for byte is never treated as unchanged.
"""

import subprocess
from collections import Counter
from pathlib import Path

import pytest
import yaml

from dismech.ref_delta import findings_at_ref, ref_delta
from scripts import check_snippet_grading as csg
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


def test_ref_without_the_scanned_directory_gives_no_shortcut(repo):
    # `git ls-tree` exits 0 with no output for a path the ref does not hold.
    # That must not read as "an empty baseline": the gate's own `git archive`
    # fails there, and it falls back to its committed baseline.
    _git(repo, "rm", "-r", "-q", "kb")
    _git(repo, "commit", "-q", "-m", "no kb")
    _write(repo, "Untracked.yaml", SHORT)
    with ref_delta("HEAD", repo, "kb") as delta:
        assert delta is None
    assert csl.baseline_from_ref("HEAD", root=repo, head_findings=_scan(repo)) is None


# --- check_snippet_grading: its baseline is not per-file ----------------------
#
# The grading gate compares one quoted sentence across every file, so it cannot
# reuse per-file findings. It rebuilds the ref's corpus instead: the working
# tree's parsed documents, with each differing file swapped for its ref copy.

SENTENCE = "HAGH functions in a pathway to detoxify methylglyoxal in the brain."


def _write_graded(root: Path, name: str, *sources: str) -> None:
    path = root / "kb" / "disorders" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    items = [
        {"reference": "PMID:1", "evidence_source": source, "snippet": SENTENCE}
        for source in sources
    ]
    entry = {"name": name, "pathophysiology": [{"name": "N", "evidence": items}]}
    path.write_text(yaml.safe_dump(entry), encoding="utf-8")


def _graded_repo(tmp_path: Path, modified_source: str) -> Path:
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "t@example.org")
    _git(tmp_path, "config", "user.name", "t")
    _write_graded(tmp_path, "Unchanged.yaml", "HUMAN_CLINICAL")
    _write_graded(tmp_path, "Modified.yaml", modified_source)
    _git(tmp_path, "add", "kb")
    _git(tmp_path, "commit", "-q", "-m", "base")
    return tmp_path


def _grading_baselines(root: Path, documents=None):
    """``(per-file, cross-file)`` baselines at HEAD, bypassing the in-process memo."""
    csg._REF_FINDINGS.clear()
    within = csg.baseline_from_ref("HEAD", root=root, documents=documents)
    cross = csg.baseline_from_ref(
        "HEAD", root=root, cross_file=True, documents=documents
    )
    csg._REF_FINDINGS.clear()
    return within, cross


def _grading_head(root: Path):
    documents = csg.collect_items(root / "kb", rel_to=root)
    excerpt_fields, reference_fields = csg._field_names(None)
    cross = sorted(
        csg.find_cross_file_violations(documents, excerpt_fields, reference_fields)
    )
    return documents, cross


def test_grading_swap_in_baseline_equals_whole_tree_baseline(tmp_path):
    # Base: one sentence graded two ways across an unchanged and a modified
    # file, and two ways inside the modified file. Head: the modified file is
    # edited again. Both baselines must come out the same either way.
    repo = _graded_repo(tmp_path, "IN_VITRO")
    _write_graded(repo, "Modified.yaml", "IN_VITRO", "MODEL_ORGANISM")
    _git(repo, "add", "kb")
    _git(repo, "commit", "-q", "-m", "second grading")
    _write_graded(repo, "Modified.yaml", "IN_VITRO", "MODEL_ORGANISM", "IN_VITRO")
    _write_graded(repo, "Untracked.yaml", "COMPUTATIONAL")
    documents, _ = _grading_head(repo)

    whole_tree = _grading_baselines(repo)
    swapped = _grading_baselines(repo, documents)

    assert swapped == whole_tree
    within, cross = whole_tree
    assert sum(within.values()) == 1
    assert sum(cross.values()) == 2
    assert not any("Untracked.yaml" in key for key in cross)


def test_grading_edit_that_creates_a_cross_file_pair_is_not_grandfathered(tmp_path):
    # The pair's other half sits in a file this change never touched. If the
    # head copy of the modified file leaked into the baseline, the pair would
    # be grandfathered and the gate would pass.
    repo = _graded_repo(tmp_path, "HUMAN_CLINICAL")
    _write_graded(repo, "Modified.yaml", "IN_VITRO")
    documents, cross = _grading_head(repo)

    _, cross_baseline = _grading_baselines(repo, documents)

    assert cross_baseline == Counter()
    new = csg.new_cross_file_findings(cross, cross_baseline)
    assert [(f.path_a, f.path_b) for f in new] == [
        ("kb/disorders/Modified.yaml", "kb/disorders/Unchanged.yaml")
    ]


def test_grading_edit_that_fixes_a_cross_file_pair_keeps_its_baseline(tmp_path):
    repo = _graded_repo(tmp_path, "IN_VITRO")
    _write_graded(repo, "Modified.yaml", "HUMAN_CLINICAL")
    documents, cross = _grading_head(repo)

    _, cross_baseline = _grading_baselines(repo, documents)

    assert sum(cross_baseline.values()) == 1
    assert cross == []
