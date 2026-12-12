"""Full-text requests: collect them, triage them, and do what the caller's access allows.

    just full-text-requests                    # every tier the caller can run
    just full-text-requests --dry-run          # say what each tier would do
    just full-text-requests --deposit          # also run the claimstore deposit tier
    just full-text-requests kb/disorders/X.yaml --check   # states only, as validation prints them

An evidence item carries a ``full_text_request`` when its claim needs someone
with the full text: to read the snippet in context, to find support the
abstract lacks, or to check a figure or table. Its optional
``claims_to_check`` lists the specific claims to check against the full text,
each a target for an excerpt; they are printed under the request and passed to
claimstore. Only the request is stored.
Whether full text is available is never written into an entry; it is worked
out from the reference's linkml-reference-validator cache entry
(``content_type``, ``full_text_attempted``, ``full_text_declined``,
``oa_status``, ``license``), here and on the rendered pages. A request is
resolved, never by an edit, but when its snippet validates against cached full
text (VERIFY_SNIPPET_IN_CONTEXT only) or a signed excerpt; the request can
then be removed. A request no one can
fill is marked ``status: UNOBTAINABLE`` and is not retried.

States (shared with the mechmaker template):

  resolved      the snippet matches a signed excerpt, or (VERIFY_SNIPPET_IN_CONTEXT
                only) validates against cached full text
  read          full text is cached and the request still needs someone to read it
  refetch       open access or never tried, but no full text cached: the public fetch may have missed it
  needs access  closed or unknown: needs someone with access to the full text
  not cached    the reference is not in references_cache/: ``just fetch-reference`` it
  unobtainable  marked so; not retried

Tiers, each run only when the caller has the access it needs:

  1. anyone: list and triage; re-run the public full-text fetch for ``refetch``.
  2. claimstore read (a local clone, or ``gh`` access to the private
     monarch-initiative/claimstore, which is then shallow-cloned into tmp/):
     sync the signed excerpts (``just sync-signed-excerpts``) and report which
     requested references claimstore holds in full.
  3. claimstore write plus a full-text source (a Zotero library), with
     ``--deposit``: hand the open requests to claimstore's ``just
     ingest-requests``, run its validation, push claimstore, sync the signed
     excerpts back and open a dismech pull request with them.

Full texts never enter this repository: tier 3 commits only ``signed_excerpts/``.
See docs/full-text-requests.md.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from datetime import UTC, datetime
from functools import cache, lru_cache
from pathlib import Path
from typing import Any

import typer
import yaml
from linkml_reference_validator.cli.shared import load_validation_config
from linkml_reference_validator.etl.reference_fetcher import (
    NEEDS_FULL_TEXT_TYPES,
    ReferenceFetcher,
    _load_frontmatter_mapping,
)
from linkml_reference_validator.validation.supporting_text_validator import (
    SupportingTextValidator,
)

from dismech.frontmatter import split_frontmatter
from dismech.reference_snippet_audit import CachedReferenceIndex
from dismech.repo_root import repo_root

STATES = ("resolved", "read", "refetch", "needs access", "not cached", "unobtainable")
CLAIMSTORE_REPO = "monarch-initiative/claimstore"
CONFIG = Path("conf/reference_validator_config.yaml")


def _config(offline: bool) -> Any:
    """linkml-reference-validator's settings, with paths resolved against the checkout.

    Offline, the cache is served as it stands, as ``trust_cached_entries`` does
    for validation.
    """
    root = repo_root()
    config = load_validation_config(root / CONFIG)
    config.cache_dir = root / config.cache_dir
    config.reference_base_dir = root
    if config.signed_excerpts_dir is not None:
        config.signed_excerpts_dir = root / config.signed_excerpts_dir
    config.trust_cached_entries = offline
    return config


@lru_cache(maxsize=1)
def _fetcher() -> ReferenceFetcher:
    return ReferenceFetcher(_config(offline=True))


@cache
def cached_meta(reference: str) -> dict | None:
    """The frontmatter of a reference's cache entry, or None when it is not cached."""
    path = _fetcher().find_cache_file(reference)
    if not path.is_file():
        return None
    # Read up to the closing delimiter only: a cached full text can be long,
    # and a page build asks about every reference it cites.
    lines: list[str] = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            lines.append(line)
            if len(lines) > 1 and line.rstrip() == "---":
                break
    split = split_frontmatter("".join(lines))
    if split is None:
        return None
    # The validator's own loader, so a header it accepts (a title with a U+2028
    # line separator, which PyYAML rejects) reads the same here, and one it
    # cannot read is treated as uncached in both places.
    return _load_frontmatter_mapping(split.frontmatter)


def availability(meta: dict | None) -> str | None:
    """A short badge for a source's full text, worked out from its cache entry.

    None for a source that is not a paper (a web page, a structured record) or
    is not cached.

    >>> availability({"content_type": "abstract_only", "oa_status": "closed", "full_text_attempted": True})
    'abstract only · closed'
    >>> availability({"content_type": "full_text_xml", "oa_status": "green", "license": "cc-by"})
    'full text · green OA · CC-BY'
    >>> availability({"content_type": "abstract_only", "oa_status": "bronze", "full_text_declined": "landing_page_only"})
    'abstract only · bronze OA · declined'
    >>> availability({"content_type": "abstract_only", "oa_status": "green"})
    'abstract only · green OA · not yet tried'
    >>> availability({"content_type": "full_text_pdf"})
    'full text'
    >>> availability({"content_type": "structured_record"}) is None
    True
    >>> availability(None) is None
    True
    """
    if not meta:
        return None
    kind = str(meta.get("content_type", ""))
    if kind.startswith("full_text"):
        parts = ["full text"]
    elif kind in NEEDS_FULL_TEXT_TYPES:
        parts = [kind.replace("_", " ")]
    else:
        return None
    oa = meta.get("oa_status")
    if oa:
        parts.append("closed" if oa == "closed" else f"{oa} OA")
    licence = meta.get("license")
    if licence:
        parts.append(
            str(licence).upper()
            if str(licence).lower().startswith("cc")
            else str(licence)
        )
    if kind in NEEDS_FULL_TEXT_TYPES:
        if meta.get("full_text_declined"):
            parts.append("declined")
        elif not meta.get("full_text_attempted"):
            parts.append("not yet tried")
    return " · ".join(parts)


def reference_availability(reference: str | None) -> str | None:
    """The availability badge for a reference CURIE, for the page renderer."""
    if not reference or ":" not in reference:
        return None
    return availability(cached_meta(reference))


@dataclass
class Request:
    """One evidence item's full-text request, with what the cache says about its source."""

    path: Path
    where: str
    reference: str
    snippet: str | None
    reason: str
    note: str | None
    status: str
    claim: str | None = None
    requested_by: str | None = None
    meta: dict | None = field(default=None, repr=False)
    claims_to_check: list[str] = field(default_factory=list)

    @property
    def badge(self) -> str | None:
        return availability(self.meta)

    @property
    def rel_path(self) -> str:
        root = repo_root()
        return str(
            self.path.relative_to(root) if self.path.is_relative_to(root) else self.path
        )


def iter_requests(data: Any, path: Path) -> Iterator[Request]:
    """Every evidence item carrying a ``full_text_request`` in one loaded entry.

    The claim is the nearest enclosing object's ``description`` or ``name``.

    >>> doc = {"phenotypes": [{"name": "Seizures", "evidence": [
    ...     {"reference": "PMID:1", "snippet": "a quote",
    ...      "full_text_request": {"reason": "FIND_SUPPORT", "note": "Table 2",
    ...                            "claims_to_check": ["Onset is before age 2"]}}]}]}
    >>> [(r.where, r.reference, r.reason, r.claim, r.status, r.claims_to_check)
    ...  for r in iter_requests(doc, Path("x.yaml"))]
    [('phenotypes[0].evidence[0]', 'PMID:1', 'FIND_SUPPORT', 'Seizures', 'OPEN', ['Onset is before age 2'])]
    """

    def walk(node: Any, where: str, claim: str | None) -> Iterator[Request]:
        if isinstance(node, dict):
            req = node.get("full_text_request")
            if isinstance(req, dict) and node.get("reference"):
                ref = str(node["reference"])
                yield Request(
                    path=path,
                    where=where,
                    reference=ref,
                    snippet=node.get("snippet"),
                    reason=req["reason"],
                    note=req.get("note"),
                    status=req.get("status", "OPEN"),
                    claim=claim,
                    requested_by=req.get("requested_by"),
                    meta=cached_meta(ref),
                    claims_to_check=list(req.get("claims_to_check") or []),
                )
            own = node.get("description") or node.get("name")
            here = own if isinstance(own, str) else claim
            for key, value in node.items():
                yield from walk(value, f"{where}.{key}" if where else str(key), here)
        elif isinstance(node, list):
            for index, value in enumerate(node):
                yield from walk(value, f"{where}[{index}]", claim)

    yield from walk(data, "", None)


def collect(paths: list[Path]) -> list[Request]:
    """Every full-text request in these files, in file order.

    Only files that mention the slot are parsed, so a whole-KB run stays fast.
    """
    found: list[Request] = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        if "full_text_request" not in text:
            continue
        found.extend(iter_requests(yaml.safe_load(text), path))
    return found


def kb_paths() -> list[Path]:
    return sorted((repo_root() / "kb").rglob("*.yaml"))


def state(
    req: Request,
    check: Callable[[str, str], Any],
    signed: Callable[[str, str], bool] = lambda snippet, reference: False,
) -> str:
    """Where a request stands.

    ``check(snippet, reference)`` is the validator's result. ``signed(snippet,
    reference)`` says whether the snippet is exactly a signed excerpt, which
    claimstore verified against the full text for this claim; it is asked
    separately because the validator stops at the first match, and a snippet
    also found in the abstract never reaches the signed excerpts.

    A signed excerpt resolves any request. Public full text in the cache
    resolves only VERIFY_SNIPPET_IN_CONTEXT, when the snippet validates against
    it: a cached full text also holds the abstract, so a snippet validating
    there says nothing about a table or about support the abstract lacked.
    FIND_SUPPORT and CHECK_FIGURES_TABLES on a cached full text stay ``read``
    until someone reads it and removes the request.

    >>> found = lambda s, r: type("R", (), {"is_valid": True, "match_result": None})()
    >>> missing = lambda s, r: type("R", (), {"is_valid": False, "match_result": None})()
    >>> full = {"content_type": "full_text_xml"}
    >>> def req(reason, meta, snippet="a quote", status="OPEN"):
    ...     return Request(Path("x"), "evidence[0]", "PMID:1", snippet, reason, None, status, meta=meta)
    >>> state(req("VERIFY_SNIPPET_IN_CONTEXT", full), found)
    'resolved'
    >>> state(req("FIND_SUPPORT", full), found), state(req("CHECK_FIGURES_TABLES", full), found)
    ('read', 'read')
    >>> state(req("VERIFY_SNIPPET_IN_CONTEXT", full), missing)
    'read'
    >>> state(req("FIND_SUPPORT", full), found, lambda s, r: True)
    'resolved'
    >>> via_signed = lambda s, r: type("R", (), {"is_valid": True,
    ...     "match_result": type("M", (), {"match_location": "signed_excerpts"})()})()
    >>> state(req("FIND_SUPPORT", {"content_type": "abstract_only"}), via_signed)
    'resolved'
    >>> green = {"content_type": "abstract_only", "oa_status": "green"}
    >>> state(req("VERIFY_SNIPPET_IN_CONTEXT", green), found), state(req("FIND_SUPPORT", green), missing)
    ('refetch', 'refetch')
    >>> tried = {"content_type": "abstract_only", "full_text_attempted": True}
    >>> state(req("FIND_SUPPORT", tried), missing)
    'needs access'

    A reference the public fetch never tried is worth one more fetch, whatever
    its (often unrecorded) OA status:

    >>> state(req("FIND_SUPPORT", {"content_type": "abstract_only"}), missing)
    'refetch'
    >>> state(req("FIND_SUPPORT", {"content_type": "abstract_only", "full_text_declined": "x"}), missing)
    'needs access'
    >>> state(req("FIND_SUPPORT", None, None, "UNOBTAINABLE"), missing)
    'unobtainable'
    """
    if req.status == "UNOBTAINABLE":
        return "unobtainable"
    if req.meta is None:
        return "not cached"
    full = str(req.meta.get("content_type", "")).startswith("full_text")
    if req.snippet:
        result = check(req.snippet, req.reference)
        via_signed = (
            getattr(result.match_result, "match_location", None) == "signed_excerpts"
        )
        if via_signed or signed(req.snippet, req.reference):
            return "resolved"
        if result.is_valid and full and req.reason == "VERIFY_SNIPPET_IN_CONTEXT":
            return "resolved"
    if full:
        return "read"
    if req.meta.get("full_text_declined"):
        return "needs access"
    # Never tried: the public fetch has not looked for full text at all.
    if not req.meta.get("full_text_attempted"):
        return "refetch"
    oa = req.meta.get("oa_status")
    if oa and oa != "closed":
        return "refetch"
    return "needs access"


def triage(requests: list[Request]) -> dict[str, list[Request]]:
    """Group requests by state, checking each snippet offline against the cache."""
    config = _config(offline=True)
    check = SupportingTextValidator(config).validate
    index = CachedReferenceIndex(
        config.cache_dir, signed_excerpts_dir=config.signed_excerpts_dir
    )
    by_state: dict[str, list[Request]] = {s: [] for s in STATES}
    for req in requests:
        by_state[
            state(req, check, lambda s, r: index.matches_signed_excerpt(r, s))
        ].append(req)
    return by_state


# --- access detection -------------------------------------------------------


def _run(cmd: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=False)


def _gh(*args: str) -> subprocess.CompletedProcess | None:
    """Run ``gh``, or None when it is not installed."""
    if shutil.which("gh") is None:
        return None
    return _run(["gh", *args])


@dataclass
class Access:
    """What the caller can reach, and why a tier is unavailable when it is."""

    claimstore_dir: Path | None
    claimstore_remote_read: bool
    claimstore_write: bool
    zotero_dir: Path | None
    notes: list[str] = field(default_factory=list)

    @property
    def claimstore_read(self) -> bool:
        return self.claimstore_dir is not None or self.claimstore_remote_read


def claimstore_candidates(root: Path) -> list[Path]:
    """Where a local claimstore clone is looked for, in order."""
    env = os.environ.get("CLAIMSTORE_DIR")
    candidates = [Path(env).expanduser()] if env else []
    return candidates + [
        root.parent / "claimstore",
        Path.home() / "repos" / "claimstore",
        root / "tmp" / "claimstore",
    ]


def detect_access() -> Access:
    """Find a claimstore clone, ask GitHub what the caller may do there, and look for Zotero."""
    root = repo_root()
    local = next(
        (p for p in claimstore_candidates(root) if (p / "signed_excerpts").is_dir()),
        None,
    )
    notes: list[str] = []
    perms = _gh("api", f"repos/{CLAIMSTORE_REPO}", "--jq", ".permissions.push")
    if perms is None:
        notes.append("gh is not installed, so claimstore access on GitHub is unknown")
        remote_read = write = False
    elif perms.returncode != 0:
        notes.append(f"gh cannot read {CLAIMSTORE_REPO}: {perms.stderr.strip()[:200]}")
        remote_read = write = False
    else:
        remote_read = True
        write = perms.stdout.strip() == "true"
    zotero = Path(os.environ.get("ZOTERO_DIR", Path.home() / "Zotero")).expanduser()
    return Access(
        claimstore_dir=local,
        claimstore_remote_read=remote_read,
        claimstore_write=write,
        zotero_dir=zotero if (zotero / "zotero.sqlite").is_file() else None,
        notes=notes,
    )


def claimstore_holdings(claimstore_dir: Path) -> set[str]:
    """Reference ids claimstore holds in full (its references_cache/*.md stems, upper-cased)."""
    return {p.stem.upper() for p in (claimstore_dir / "references_cache").glob("*.md")}


def cache_stem(reference: str) -> str:
    """The cache filename stem for a reference id, upper-cased for comparison.

    >>> cache_stem("DOI:10.1002/art.43269")
    'DOI_10.1002_ART.43269'
    """
    return _fetcher().get_cache_path(reference).stem.upper()


# --- tiers ------------------------------------------------------------------


def refetch(references: list[str]) -> None:
    """Fetch these references again, so the public full-text chain gets another try."""
    fetcher = ReferenceFetcher(_config(offline=False))
    for ref in references:
        fetcher.fetch(ref, force_refresh=True)
        cached_meta.cache_clear()
        typer.echo(f"  {ref}: {reference_availability(ref)}")


def sync_signed_excerpts(claimstore_dir: Path) -> None:
    """``just sync-signed-excerpts`` against this claimstore clone."""
    subprocess.run(
        ["just", "sync-signed-excerpts"],
        cwd=repo_root(),
        env={**os.environ, "CLAIMSTORE_DIR": str(claimstore_dir)},
        check=True,
    )


def request_rows(requests: list[Request]) -> list[dict]:
    """Requests as claimstore's ``just ingest-requests`` reads them.

    >>> r = Request(Path("kb/disorders/X.yaml"), "phenotypes[0].evidence[0]", "PMID:1",
    ...             "a quote", "FIND_SUPPORT", "Table 2", "OPEN", claim="Seizures")
    >>> row = request_rows([r])[0]
    >>> sorted(row)
    ['claim', 'claims_to_check', 'location', 'note', 'reason', 'reference_id', 'snippet', 'target']
    >>> row["target"].endswith("X.yaml"), row["location"]
    (True, 'phenotypes[0].evidence[0]')
    """
    return [
        {
            "reference_id": r.reference,
            "claim": r.claim,
            "snippet": r.snippet,
            "reason": r.reason,
            "note": r.note,
            "claims_to_check": r.claims_to_check,
            "target": f"dismech:{r.rel_path}",
            "location": r.where,
        }
        for r in requests
    ]


def claimstore_env(base: dict[str, str] | None = None, **extra: str) -> dict[str, str]:
    """The environment for claimstore's own recipes: ``base`` (default the
    current one) without dismech's ``VIRTUAL_ENV``, plus ``extra``.

    claimstore's ``uv run`` uses its own environment, and an inherited
    ``VIRTUAL_ENV`` only makes uv warn.

    >>> claimstore_env({"VIRTUAL_ENV": "/x/.venv", "PATH": "/bin"}, ZOTERO_DIR="/z")
    {'PATH': '/bin', 'ZOTERO_DIR': '/z'}
    """
    env = {
        k: v
        for k, v in (os.environ if base is None else base).items()
        if k != "VIRTUAL_ENV"
    }
    env.update(extra)
    return env


def deposit(claimstore_dir: Path, requests: list[Request], zotero_dir: Path) -> None:
    """Run claimstore's ``just ingest-requests`` and ``just validate``; commit and push.

    The caller has checked the clone is clean (:func:`claimstore_not_ready`), so
    only what this run wrote is committed.
    """
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    requests_file = repo_root() / "tmp" / f"full-text-requests-{stamp}.yaml"
    requests_file.parent.mkdir(exist_ok=True)
    requests_file.write_text(yaml.safe_dump(request_rows(requests), sort_keys=False))
    env = claimstore_env(ZOTERO_DIR=str(zotero_dir), DISMECH_DIR=str(repo_root()))
    worklist = requests_file.with_name(f"full-text-requests-{stamp}-worklist.yaml")
    subprocess.run(
        ["just", "ingest-requests", str(requests_file), "--worklist", str(worklist)],
        cwd=claimstore_dir,
        env=env,
        check=True,
    )
    typer.echo(f"  requests still needing a curator: {worklist}")
    subprocess.run(["just", "validate"], cwd=claimstore_dir, env=env, check=True)
    paths = ["excerpts", "signed_excerpts", "references_cache", "cache"]
    subprocess.run(["git", "add", "--", *paths], cwd=claimstore_dir, check=True)
    if _run(["git", "diff", "--cached", "--quiet"], cwd=claimstore_dir).returncode == 0:
        typer.echo("  claimstore: nothing new to deposit")
        return
    message = f"Deposit full texts and excerpts for {len(requests)} dismech full-text request(s)"
    subprocess.run(["git", "commit", "-m", message], cwd=claimstore_dir, check=True)
    subprocess.run(["git", "push"], cwd=claimstore_dir, check=True)


def open_signed_excerpts_pr(resolved: list[Request]) -> None:
    """Commit changed ``signed_excerpts/`` in a fresh worktree off origin/main and open a PR.

    A worktree, so the caller's checkout (which may be the primary one, on main)
    is never switched.
    """
    root = repo_root()
    changed = _run(
        ["git", "status", "--porcelain", "--", "signed_excerpts"], cwd=root
    ).stdout
    if not changed.strip():
        typer.echo("  no signed excerpt changed; no pull request")
        return
    stamp = datetime.now(UTC).strftime("%Y%m%d%H%M%S")
    branch = f"full-text-requests/signed-excerpts-{stamp}"
    tree = root / "tmp" / f"ftr-{stamp}"
    subprocess.run(["git", "fetch", "origin", "main"], cwd=root, check=True)
    subprocess.run(
        ["git", "worktree", "add", "-b", branch, str(tree), "origin/main"],
        cwd=root,
        check=True,
    )
    try:
        # Only the paths the sync changed, so excerpts that reached main since the
        # caller's checkout was made are not dropped.
        for path in changed_paths(changed):
            source, dest = root / path, tree / path
            if source.exists():
                shutil.copy2(source, dest)
            else:
                dest.unlink(missing_ok=True)
        subprocess.run(
            ["git", "add", "--all", "--", "signed_excerpts"], cwd=tree, check=True
        )
        subprocess.run(
            [
                "git",
                "commit",
                "-m",
                "Sync signed excerpts answering full-text requests",
            ],
            cwd=tree,
            check=True,
        )
        subprocess.run(["git", "push", "-u", "origin", branch], cwd=tree, check=True)
    except subprocess.CalledProcessError:
        # A failed commit (a pre-commit hook) or push leaves nothing behind, so
        # the next run starts from the same clean state.
        _run(["git", "worktree", "remove", "--force", str(tree)], cwd=root)
        _run(["git", "branch", "-D", branch], cwd=root)
        raise
    subprocess.run(["git", "worktree", "remove", str(tree)], cwd=root, check=True)
    body = "Signed excerpts synced from claimstore by `just full-text-requests --deposit`.\n\n"
    body += "".join(f"- {r.reference} ({r.rel_path}:{r.where})\n" for r in resolved)
    subprocess.run(
        [
            "gh",
            "pr",
            "create",
            "--base",
            "main",
            "--head",
            branch,
            "--title",
            "Sync signed excerpts answering full-text requests",
            "--body",
            body,
        ],
        cwd=root,
        check=True,
    )


def changed_paths(porcelain: str) -> list[str]:
    r"""Paths in ``git status --porcelain`` output, untracked directories excluded.

    >>> changed_paths(" M signed_excerpts/PMID_1.yaml\n?? signed_excerpts/PMID_2.yaml\n D signed_excerpts/PMID_3.yaml\n")
    ['signed_excerpts/PMID_1.yaml', 'signed_excerpts/PMID_2.yaml', 'signed_excerpts/PMID_3.yaml']
    """
    return [
        line[3:]
        for line in porcelain.splitlines()
        if line[3:] and not line.endswith("/")
    ]


def claimstore_not_ready(claimstore_dir: Path) -> str | None:
    """Why a claimstore clone cannot take a deposit, or None once it is fast-forwarded.

    It must be a full clone with no local changes, so tier 3 commits only what
    it wrote, and up to date with its upstream, so its push is not rejected.
    """
    if _run(["git", "status", "--porcelain"], cwd=claimstore_dir).stdout.strip():
        return f"{claimstore_dir} has uncommitted changes"
    pull = _run(["git", "pull", "--ff-only"], cwd=claimstore_dir)
    if pull.returncode != 0:
        return f"{claimstore_dir} cannot fast-forward: {pull.stderr.strip()[:200]}"
    return None


# --- report -----------------------------------------------------------------


def citation(meta: dict | None) -> str:
    """Journal, year and DOI from a cache entry, for the request listing.

    >>> citation({"journal": "Haematologica", "year": "2020", "doi": "10.3324/x"})
    'Haematologica 2020 doi:10.3324/x'
    >>> citation(None)
    ''
    """
    meta = meta or {}
    parts = [str(meta[k]) for k in ("journal", "year") if meta.get(k)]
    if meta.get("doi"):
        parts.append(f"doi:{meta['doi']}")
    return " ".join(parts)


def print_states(
    by_state: dict[str, list[Request]], held: set[str] | None = None
) -> None:
    for name in STATES:
        if not by_state[name]:
            continue
        typer.echo(f"\n{name} ({len(by_state[name])})")
        for req in by_state[name]:
            badge = f"  [{req.badge}]" if req.badge else ""
            in_cs = (
                "  [claimstore holds full text]"
                if held is not None and cache_stem(req.reference) in held
                else ""
            )
            cite = f"  ({citation(req.meta)})" if citation(req.meta) else ""
            note = f"  {req.note}" if req.note else ""
            typer.echo(
                f"  {req.reference}{badge}{in_cs}  {req.reason}  {req.rel_path}:{req.where}{cite}{note}"
            )
            for claim in req.claims_to_check:
                typer.echo(f"      check: {claim}")
    if by_state["resolved"]:
        typer.echo(
            "\nResolved requests can be removed: the snippet now validates against "
            "full text or a signed excerpt."
        )


def summary(by_state: dict[str, list[Request]]) -> str:
    total = sum(len(v) for v in by_state.values())
    return (
        f"{total} request(s): "
        + ", ".join(f"{len(v)} {k}" for k, v in by_state.items() if v)
        + "."
    )


app = typer.Typer(add_completion=False, help=__doc__.splitlines()[0])


@app.command()
def main(
    files: list[Path] = typer.Argument(
        None, help="KB files; default every file under kb/"
    ),
    check: bool = typer.Option(
        False, "--check", help="Print request states only (no tiers); for validation."
    ),
    dry_run: bool = typer.Option(
        False, "--dry-run", help="Report what each tier would do; change nothing."
    ),
    deposit_tier: bool = typer.Option(
        False,
        "--deposit",
        help="Run tier 3 (claimstore deposit, push, dismech PR) when access allows.",
    ),
) -> None:
    paths = [p.resolve() for p in files] if files else kb_paths()
    requests = collect(paths)
    if not requests:
        if not check:
            typer.echo("No full-text requests.")
        return
    by_state = triage(requests)
    if check:
        print_states(by_state)
        typer.echo(f"\nFull-text requests: {summary(by_state)}")
        return

    access = detect_access()
    skipped: list[str] = []

    typer.echo("Tier 1 (anyone): triage and public refetch")
    to_refetch = sorted({r.reference for r in by_state["refetch"]})
    if to_refetch and not dry_run:
        refetch(to_refetch)
        by_state = triage(collect(paths))
    elif to_refetch:
        typer.echo(f"  would refetch {len(to_refetch)} open-access reference(s)")

    # A request whose reference is not cached yet needs `just fetch-reference` first.
    open_requests = by_state["needs access"] + by_state["refetch"]
    claimstore_dir = access.claimstore_dir

    if not access.claimstore_read:
        skipped.append(
            "tier 2: no claimstore clone found and gh cannot read " + CLAIMSTORE_REPO
        )
    elif claimstore_dir is None:
        target = repo_root() / "tmp" / "claimstore"
        if dry_run:
            typer.echo(f"  would shallow-clone {CLAIMSTORE_REPO} into {target}")
        else:
            subprocess.run(
                [
                    "gh",
                    "repo",
                    "clone",
                    CLAIMSTORE_REPO,
                    str(target),
                    "--",
                    "--depth",
                    "1",
                ],
                check=True,
            )
            claimstore_dir = target

    deposited = False
    if not deposit_tier:
        skipped.append("tier 3: not requested (pass --deposit)")
    elif not access.claimstore_write:
        skipped.append(f"tier 3: no write access to {CLAIMSTORE_REPO}")
    elif access.zotero_dir is None:
        skipped.append(
            "tier 3: no full-text source (no Zotero library at $ZOTERO_DIR or ~/Zotero)"
        )
    elif claimstore_dir is None:
        skipped.append("tier 3: no local claimstore clone")
    elif not dry_run and (why := claimstore_not_ready(claimstore_dir)):
        skipped.append(f"tier 3: {why}")
    elif not open_requests:
        typer.echo("\nTier 3: no open request lacks full text")
    elif dry_run:
        typer.echo(
            f"\nTier 3: would hand {len(open_requests)} request(s) to claimstore ingest-requests"
        )
    else:
        typer.echo(
            f"\nTier 3 (claimstore write + Zotero): deposit {len(open_requests)} request(s)"
        )
        deposit(claimstore_dir, open_requests, access.zotero_dir)
        deposited = True

    held: set[str] | None = None
    if claimstore_dir is not None:
        typer.echo(f"\nTier 2 (claimstore read, {claimstore_dir})")
        held = claimstore_holdings(claimstore_dir)
        if dry_run:
            typer.echo("  would run just sync-signed-excerpts")
        else:
            sync_signed_excerpts(claimstore_dir)
            typer.echo(
                "  commit any changed signed_excerpts/ with the entries that quote them"
            )
            by_state = triage(collect(paths))

    print_states(by_state, held)
    if deposited:
        typer.echo("\nTier 3: sync back")
        open_signed_excerpts_pr(by_state["resolved"])

    typer.echo("")
    for note in access.notes:
        typer.echo(f"note: {note}")
    for reason in skipped:
        typer.echo(f"skipped {reason}")
    typer.echo(summary(by_state))


if __name__ == "__main__":
    app()
