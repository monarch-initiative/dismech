"""Ratchet: a gene wired into the pathograph must land on a molecular function.

GO names three levels between a gene and what a cell can no longer do --
**gene -> molecular function -> biological process**. A pathograph edge running
from a ``genetic:`` node to a ``pathophysiology`` node that carries
``biological_processes:`` but no ``molecular_functions:`` skips the middle one:
the graph states what the *cell* can no longer do without ever stating what the
*protein* can no longer do::

    - name: SLC25A20 transporter molecular function deficiency
      description: >-
        Biallelic SLC25A20 pathogenic variants reduce mitochondrial inner
        membrane carnitine-acylcarnitine translocase activity.
      genes: [{term: {id: hgnc:1421, label: SLC25A20}}]
      biological_processes:
      - term: {id: GO:0015879, label: carnitine transport}   # and nothing else

The node is *named* a molecular function deficiency and its description asserts
the activity; only the term is missing. That is the common shape, and it is
invisible to recommended-slot compliance, which asks whether a slot is filled on
an object and cannot ask what the object one edge away is annotated with.

This guard is the CI half of the ``genetic[].mechanism_activity_grounding``
metric in :mod:`dismech.qc_plugins`. The metric reports graded coverage (23.8%
KB-wide when it was added, so far too low to gate on an absolute threshold);
this ratchets it, failing only on genes a change *adds* over the base branch.

Scope: only genes already wired into the mechanism graph. An unwired gene is a
different defect, counted by ``genetic[].mechanism_outlink``, and charging it
here as well would report one problem twice.

**Not every finding wants a term.** Two cases where binding one would be wrong,
and the fix is elsewhere:

* **A landing node carrying many genes.** ``Primary_Ciliary_Dyskinesia`` /
  "Ciliary Dysfunction" collects 21 -- dynein motors, radial-spoke structural
  constituents, axonemal rulers, transcription factors. No single MF term is
  true of that set; the node wants splitting.
* **A class with no shared molecular function.**
  ``Autosomal_Recessive_Non-Syndromic_Intellectual_Disability`` has a node whose
  description states outright that the affected protein functions are very
  diverse. The absence of a term there is the finding.

Both are in the baseline. Adding a *new* node of either kind is the case for
grandfathering a line in ``tests/gene_activity_grounding_baseline.txt`` and
saying why in the PR -- never for binding a term that overstates what the node
claims. The repo rule holds: no term beats a bad one.

That committed baseline is honored in **both** modes: the fallback run that
reads it directly, and the ref-mode run (CI, and by default locally) that
grandfathers against ``origin/main``. In ref
mode :func:`resolve_baseline` honors only the lines a branch *adds or raises*
over the base branch's own copy of the file (``committed_head -
committed_ref``), unioned onto the base-branch findings -- so a PR grandfathers
a genuinely-ungroundable node it adds by adding its line, while the file's
deliberate stale-high drift (a line for a gene since grounded) grandfathers
nothing and cannot silently un-fix it. Without this, ``--against-ref`` offered
no way to pass CI for such a node, contradicting the advice just above -- see
dismech#12669.

**Which base a run compares against.** An explicit ``--against-ref`` wins, then
``$GENE_ACTIVITY_BASELINE_REF``; CI passes the former. With neither, the run
compares against the merge base of ``HEAD`` and ``origin/main``
(:func:`default_base_ref`): a branch is judged on what it added since it forked,
neither blamed for a gene grounded on ``main`` after that nor excused by one
added there. Only when ``origin/main`` is missing or shares no merge base with
``HEAD`` (a shallow clone) does it fall back to the committed baseline file, and
it says so on stderr. Before dismech#15446 that file was the local default, and
it drifts by hundreds of genes between resets, so ``just qc`` failed on a clean
checkout with findings in entries the branch never touched.

Usage::

    uv run python scripts/check_gene_activity_grounding.py
    uv run python scripts/check_gene_activity_grounding.py --against-ref origin/main
    uv run python scripts/check_gene_activity_grounding.py --all
    uv run python scripts/check_gene_activity_grounding.py --count
    uv run python scripts/check_gene_activity_grounding.py --update-baseline
"""

from __future__ import annotations

import argparse
import io
import os
import subprocess
import sys
import tarfile
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:  # pragma: no cover - import bootstrap
    sys.path.insert(0, str(ROOT / "src"))

from dismech.qc_plugins import gene_activity_grounding_coverage
from dismech.ref_delta import findings_at_ref
from dismech.yaml_io import safe_load

# Scan all of kb/, matching check_environmental_evidence.py: `genetic:` appears
# under kb/disorders/ today, but kb/modules/ and kb/comorbidities/ validate
# against the same `Disease` class and would otherwise be a silent blind spot.
SCAN_DIR = ROOT / "kb"
BASELINE_PATH = ROOT / "tests" / "gene_activity_grounding_baseline.txt"

# When set (CI sets it to ``origin/main``), the grandfather baseline is derived
# live from that git ref instead of the committed snapshot -- see
# baseline_from_ref(). Mirrors ENVIRONMENTAL_EVIDENCE_BASELINE_REF.
BASELINE_REF_ENV = "GENE_ACTIVITY_BASELINE_REF"

# With no ref given at all, grandfather against the merge base of HEAD and this
# ref (see default_base_ref), not against the committed file (dismech#15446).
DEFAULT_BASE_REF = "origin/main"


def scan_repo(scan_dir: Path = SCAN_DIR, rel_to: Path = ROOT):
    """Return a sorted list of ``(relpath, gene_node_name)`` findings.

    ``rel_to`` is the base the reported relative paths are computed against, so
    :func:`baseline_from_ref` can scan an extracted copy of ``kb/`` under a temp
    dir and still report ``kb/disorders/X.yaml`` keys.
    """
    findings = []
    for path in sorted(scan_dir.rglob("*.yaml")):
        try:
            with path.open(encoding="utf-8") as handle:
                data = safe_load(handle)
        except Exception as exc:
            # Not this check's job to gate on malformed YAML (`validate-all`
            # does that), but skipping silently would make the file invisible
            # rather than merely unchecked.
            print(
                f"warning: skipping unparseable {path.relative_to(rel_to).as_posix()}: "
                f"{exc.__class__.__name__}",
                file=sys.stderr,
            )
            continue
        if not isinstance(data, dict):
            continue
        _grounded, _total, ungrounded = gene_activity_grounding_coverage(data)
        rel = path.relative_to(rel_to).as_posix()
        findings.extend((rel, name) for name in ungrounded)
    return sorted(findings)


def _baseline_key(rel: str, name: str) -> str:
    # Keyed on (file, genetic-entry name) rather than a YAML location, which
    # shifts whenever the list above it grows or reorders.
    return f"{rel}\t{' '.join(name.split())}"


def count_by_key(findings) -> Counter:
    """How many times each ``(file, gene name)`` appears in *findings*."""
    return Counter(_baseline_key(rel, name) for rel, name in findings)


def parse_baseline(lines) -> Counter:
    """Parse baseline *lines* into ``{key: grandfathered occurrence count}``.

    The count matters: one file may carry two `genetic:` entries with the same
    name (a gene and its variant-specific sibling), and grandfathering one must
    not silently admit a third.
    """
    counts: Counter = Counter()
    for line in lines:
        if not line or line.startswith("#"):
            continue
        count, tab, key = line.partition("\t")
        if tab and count.isdigit():
            counts[key] = int(count)
        else:  # tolerate a pre-count baseline
            counts[line] = counts.get(line, 0) + 1
    return counts


def load_baseline(path: Path = BASELINE_PATH) -> Counter:
    """Read the committed baseline file as ``{key: count}``."""
    if not path.exists():
        return Counter()
    return parse_baseline(path.read_text(encoding="utf-8").splitlines())


def baseline_at_ref(ref: str, root: Path = ROOT) -> Counter:
    """The committed baseline file as it stands at a git *ref*.

    Read with ``git show <ref>:<path>`` -- the same ref ``baseline_from_ref``
    archives ``kb/`` from, so it resolves in the same (possibly shallow)
    checkout. Returns an empty Counter when the blob cannot be read (no git,
    ref absent, file not yet on that ref): the caller then treats every
    committed line as added-by-this-branch, which is the pre-scoping behaviour
    and errs toward honoring exemptions rather than dropping a legitimate one.
    """
    rel = BASELINE_PATH.relative_to(ROOT).as_posix()
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "show", f"{ref}:{rel}"],
            capture_output=True,
            check=False,
        )
    except (FileNotFoundError, OSError):
        return Counter()
    if proc.returncode != 0:
        return Counter()
    return parse_baseline(proc.stdout.decode("utf-8", "replace").splitlines())


def write_baseline(findings, path: Path = BASELINE_PATH) -> None:
    counts = count_by_key(findings)
    header = (
        "# Grandfathered genes wired into the pathograph whose landing node\n"
        "# names no molecular function (see\n"
        "# scripts/check_gene_activity_grounding.py).\n"
        "# Each line is `count<TAB>path<TAB>genetic entry name`. A gene fails\n"
        "# the guard if it is absent here OR appears MORE often than the count\n"
        "# recorded. Remove lines as the backlog is fixed by curation (bind\n"
        "# molecular_functions: on the node the gene lands on); add one only\n"
        "# for a node that genuinely has no single molecular function -- a\n"
        "# many-gene bundle, or a class whose members share none -- and say so\n"
        "# in the PR.\n"
        "#\n"
        "# To grandfather ONE such node, add its line by hand: in CI (ref mode)\n"
        "# only the lines a branch adds or raises over the base branch's copy\n"
        "# are honored, so a hand-added line is exactly the exemption and no\n"
        "# more. Do NOT reach for `just update-gene-activity-baseline` for that\n"
        "# -- it regenerates from the whole working tree and would sweep in the\n"
        "# file's stale-high drift (local runs can lag main by hundreds of\n"
        "# findings). Regenerate wholesale only for a deliberate backlog reset.\n"
    )
    lines = [f"{counts[key]}\t{key}" for key in sorted(counts)]
    path.write_text(header + "\n".join(lines) + "\n", encoding="utf-8")


def baseline_from_ref(
    ref: str, root: Path = ROOT, head_findings=None
) -> Counter | None:
    """Grandfather baseline derived live from a git *ref* (e.g. ``origin/main``).

    Because the grandfather set is computed from the base branch rather than a
    committed snapshot, there is nothing to keep in sync and nothing for
    parallel merges to clobber: the base branch is green by construction, and a
    PR fails only on ungrounded genes it *adds* over the base. This stays the
    primary, churn-free mechanism; :func:`resolve_baseline` then adds, on top,
    only the committed-baseline lines the branch itself adds or raises over the
    base branch's copy (via :func:`baseline_at_ref`) as an acknowledged-
    exemption layer -- a rare, deliberate, reviewer-visible edit for a node that
    genuinely has no molecular function, not the per-PR churn the ref
    grandfathering exists to avoid, and never the file's stale-high backlog.

    Returns ``None`` if *ref* cannot be read (no git, ref absent in a shallow
    checkout, ...), so the caller can fall back to the committed baseline.
    """
    scan_rel = SCAN_DIR.relative_to(ROOT).as_posix()
    if head_findings is not None:
        # Same baseline, without re-scanning files the ref and the working tree
        # hold byte for byte: see dismech.ref_delta.
        at_ref = findings_at_ref(
            ref,
            root,
            scan_rel,
            head_findings,
            lambda scan_dir, rel_to: scan_repo(scan_dir=scan_dir, rel_to=rel_to),
        )
        if at_ref is not None:
            return count_by_key(at_ref)
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "archive", "--format=tar", ref, "--", scan_rel],
            capture_output=True,
            check=False,
        )
    except (FileNotFoundError, OSError) as exc:
        print(
            f"gene activity baseline: git archive for {ref!r} could not run: {exc}",
            file=sys.stderr,
        )
        return None
    if proc.returncode != 0:
        detail = (
            proc.stderr.decode("utf-8", "replace").strip() or f"exit {proc.returncode}"
        )
        print(
            f"gene activity baseline: git archive {ref!r} failed: {detail}",
            file=sys.stderr,
        )
        return None
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        try:
            with tarfile.open(fileobj=io.BytesIO(proc.stdout)) as tar:
                tar.extractall(tmp_path, filter="data")
        except tarfile.TarError as exc:
            print(
                f"gene activity baseline: unreadable archive for {ref!r}: {exc}",
                file=sys.stderr,
            )
            return None
        findings = scan_repo(scan_dir=tmp_path / scan_rel, rel_to=tmp_path)
    return count_by_key(findings)


def default_base_ref(root: Path = ROOT, base: str | None = None) -> str | None:
    """The merge base of ``HEAD`` and *base* (``origin/main``), or ``None``.

    The merge base rather than *base* itself, because a local branch is usually
    behind ``main``: comparing against the tip would blame the branch for a gene
    ``main`` grounded after it forked (the branch still carries the old,
    ungrounded copy), and comparing against the committed file blames it for
    every gene merged since that file was last reset. The merge base is the
    tree the branch started from, so only the branch's own additions count.

    ``None`` when *base* does not resolve or shares no history with ``HEAD`` (a
    shallow clone), or when git cannot run; the caller then falls back to the
    committed baseline.
    """
    base = base or DEFAULT_BASE_REF
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "merge-base", "HEAD", base],
            capture_output=True,
            check=False,
        )
    except (FileNotFoundError, OSError):
        return None
    if proc.returncode != 0:
        return None
    sha = proc.stdout.decode("utf-8", "replace").strip()
    return sha or None


def resolve_baseline(ref: str | None = None, head_findings=None) -> Counter:
    """The grandfather baseline.

    In order: live from *ref* when given; else from ``$GENE_ACTIVITY_BASELINE_REF``;
    else from the merge base of ``HEAD`` and ``origin/main``. The committed file
    is used only when none of those can be read.
    """
    if ref is None:
        ref = os.environ.get(BASELINE_REF_ENV) or None
    if ref is None:
        ref = default_base_ref()
        if ref is None:
            print(
                f"gene activity baseline: no ref given and {DEFAULT_BASE_REF!r} "
                "is missing or shares no merge base with HEAD (shallow clone?); "
                f"falling back to the committed {BASELINE_PATH.relative_to(ROOT)}, "
                "which may be stale",
                file=sys.stderr,
            )
            return load_baseline()
        print(
            f"gene activity baseline: no ref given; using the merge base of HEAD "
            f"and {DEFAULT_BASE_REF!r} ({ref[:12]})",
            file=sys.stderr,
        )
    if ref:
        from_ref = baseline_from_ref(ref, head_findings=head_findings)
        if from_ref is not None:
            # The committed baseline doubles as an *acknowledged-exemption* list,
            # honored in ref mode too -- not only in local runs -- so that a PR
            # adding a node which genuinely has no single molecular function (a
            # many-gene structural bundle, a class whose members share none) can
            # pass CI, as the gate's own docstring tells the curator it should
            # (dismech#12669). The base branch stays the churn-free grandfather
            # set; the committed file covers only what the base branch does not.
            #
            # But the committed file is the whole backlog and is deliberately
            # allowed to drift stale-high (see test_committed_baseline_is_well
            # formed): a line for a gene since grounded on the base branch
            # grandfathers nothing. Merging the file *whole* would resurrect
            # every such line as a live exemption, letting a later PR strip that
            # molecular function with CI still green -- the ratchet turning
            # backward unnoticed. So honor only the lines THIS branch adds or
            # raises over the base branch's own copy of the file: take the
            # branch's own count for every key it raised (n > committed_ref[k],
            # which is 0 for a key absent at the ref), and drop the stale-high
            # lines that are identical on both sides. Then union onto the
            # base-branch findings (per-key max). A stale line equal on both
            # sides contributes nothing, so a gene fixed on the base branch
            # cannot be silently un-fixed here; a raised line is honored at its
            # full new count, not merely its increment.
            committed_head = load_baseline()
            committed_ref = baseline_at_ref(ref)
            exemptions = Counter(
                {k: n for k, n in committed_head.items() if n > committed_ref[k]}
            )
            merged = from_ref | exemptions
            print(
                f"gene activity baseline: grandfathered against ref {ref!r} "
                f"({len(from_ref)} distinct gene(s)), plus {len(exemptions)} "
                "exemption(s) this branch adds to the committed baseline",
                file=sys.stderr,
            )
            return merged
        print(
            f"gene activity baseline: could not read ref {ref!r}; "
            "falling back to the committed baseline",
            file=sys.stderr,
        )
    return load_baseline()


def new_findings(findings, baseline: Counter):
    """Findings not covered by *baseline*, including extra reuses of a known one."""
    seen: Counter = Counter()
    new = []
    for finding in findings:
        key = _baseline_key(*finding)
        seen[key] += 1
        if seen[key] > baseline.get(key, 0):
            new.append(finding)
    return new


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--check", action="store_true", help="(default) fail on non-baselined findings"
    )
    group.add_argument("--all", action="store_true", help="list every finding")
    group.add_argument("--count", action="store_true", help="print summary counts")
    group.add_argument(
        "--update-baseline",
        action="store_true",
        help="rewrite the baseline from current findings",
    )
    parser.add_argument(
        "--against-ref",
        metavar="REF",
        default=None,
        help=(
            "grandfather against this git ref's kb/ (default: "
            f"${BASELINE_REF_ENV}, else the merge base of HEAD and "
            f"{DEFAULT_BASE_REF}, else the committed baseline file)"
        ),
    )
    args = parser.parse_args(argv)

    findings = scan_repo()

    if args.update_baseline:
        write_baseline(findings)
        print(f"wrote {BASELINE_PATH.relative_to(ROOT)} ({len(findings)} finding(s))")
        return 0

    if args.all:
        for rel, name in findings:
            print(f"{rel}: {name}")
        return 0

    if args.count:
        files = {rel for rel, _ in findings}
        baseline = resolve_baseline(args.against_ref, head_findings=findings)
        print(f"total findings: {len(findings)} across {len(files)} file(s)")
        print(f"baseline: {len(baseline)} distinct gene(s)")
        print(f"new (non-baselined): {len(new_findings(findings, baseline))}")
        return 0

    baseline = resolve_baseline(args.against_ref, head_findings=findings)
    new = new_findings(findings, baseline)
    if new:
        print("Gene(s) newly wired into the pathograph with no molecular function")
        print("on the node they land on. GO puts a molecular function between a")
        print("gene and a biological process; without it the graph says what the")
        print("cell can no longer do but not what the protein can no longer do.\n")
        for rel, name in new:
            print(f"{rel}: {name}")
        print(
            f"\n{len(new)} new finding(s). Bind `molecular_functions:` on the "
            "pathophysiology\nnode the gene reaches."
        )
        print("If the node genuinely has no single molecular function -- a")
        print("many-gene bundle, or a class whose members share none -- then")
        print("grandfather it in tests/gene_activity_grounding_baseline.txt and")
        print("say why in the PR. The committed baseline is honored in ref mode")
        print("(CI) too, not only locally, so add the line(s) for the exempt")
        print("node(s) only -- not a blanket --update-baseline that would also")
        print("grandfather a node that should carry a real molecular function.")
        print()
        print("Many of these in entries your change does not touch? Then they")
        print("were compared against a stale baseline: check the stderr line")
        print("above saying which one was used. Run `git fetch origin main` and")
        print("rerun with no ref, which compares against the merge base. Only")
        print("use --against-ref origin/main after rebasing onto it: on a branch")
        print("that is behind main, the tip of main blames you for genes main")
        print("grounded after you branched.")
        return 1
    print(
        f"OK: no newly ungrounded genes ({sum(baseline.values())} "
        "grandfathered in baseline)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
