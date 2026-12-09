"""runs/ commit rules (README, Files): literature text, worktrees, raw transcripts, scratch and files over 5 MB
stay out of git; model outputs, scoring, provenance and reports go in."""
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
MAX_BYTES = 5 * 1024 * 1024

IGNORED = ["runs/dev/packets/u/abstracts.jsonl", "runs/dev/x/abstracts.jsonl", "runs/test/packet/p.tsv",
           "runs/dev/abstract_text.md", "runs/dev/worktrees/u__r1__a1/kb/disorders/X.yaml",
           "runs/dev/curation/u/r1/attempt1/transcript.jsonl", "runs/dev/tmp/scratch.json", "runs/dev/deviations.log"]
COMMITTED = ["runs/dev/arms/A4/k/r1_run1.json", "runs/dev/arms/probe/p/run1.json", "runs/dev/arms/u/r1/A2_run1.json",
             "runs/dev/scoring/scored.jsonl", "runs/dev/scoring/adjudication.json", "runs/dev/provenance.jsonl",
             "runs/dev/MODELS_USED.md", "runs/dev/a4_gate.json", "runs/dev/a4_gate_report.md",
             "runs/dev/analysis/metrics.json", "runs/dev/FINDINGS_draft.md", "runs/dev/README.md",
             "runs/dev/curation/u/r1/entry.yaml", "runs/dev/arms/u/r1/A5_seed1_entry.yaml"]


def ignored(path: str) -> bool:
    r = subprocess.run(["git", "-C", str(HERE), "check-ignore", "-q", "--no-index", path])
    return r.returncode == 0


@pytest.mark.parametrize("path", IGNORED)
def test_never_committed(path):
    assert ignored(path), path


@pytest.mark.parametrize("path", COMMITTED)
def test_committed(path):
    assert not ignored(path), path


def test_no_tracked_or_staged_runs_file_over_5mb():
    r = subprocess.run(["git", "-C", str(HERE), "ls-files", "--cached", "--", "runs"], capture_output=True, text=True)
    big = [f for f in r.stdout.split() if (HERE / f).is_file() and (HERE / f).stat().st_size > MAX_BYTES]
    assert not big, f"files over 5 MB under runs/: {big}"
