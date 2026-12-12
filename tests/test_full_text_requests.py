"""Tests for `just full-text-requests` and the `full_text_request` slot (mechmaker#122)."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml
from pydantic import ValidationError
from typer.testing import CliRunner

from dismech import full_text_requests as ftr
from dismech.datamodel.dismech_pydantic import EvidenceItem

BODY = "Alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu."


def _cache(root: Path, stem: str, **frontmatter: object) -> None:
    fm = {
        "reference_id": stem.replace("_", ":", 1),
        "title": f"Paper {stem}",
        **frontmatter,
    }
    text = f"---\n{yaml.safe_dump(fm, sort_keys=False)}---\n\n# Paper {stem}\n\n## Content\n\n{BODY}\n"
    (root / "references_cache" / f"{stem}.md").write_text(text)


def _ev(ref: str, snippet: str | None, **request: object) -> dict:
    ev = {
        "reference": ref,
        "reference_title": f"Paper {ref}",
        "supports": "SUPPORT",
        "full_text_request": {"reason": "VERIFY_SNIPPET_IN_CONTEXT", **request},
    }
    if snippet:
        ev["snippet"] = snippet
    return ev


@pytest.fixture
def tiny_repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A checkout with a request in every state."""
    for sub in ("conf", "references_cache", "signed_excerpts", "kb/disorders"):
        (tmp_path / sub).mkdir(parents=True)
    (tmp_path / "conf/reference_validator_config.yaml").write_text(
        "signed_excerpts_dir: signed_excerpts\n"
    )
    _cache(
        tmp_path,
        "PMID_1",
        content_type="full_text_xml",
        oa_status="gold",
        license="cc-by",
        journal="J Test",
        year="2020",
        doi="10.1/one",
    )
    _cache(
        tmp_path,
        "PMID_2",
        content_type="abstract_only",
        oa_status="green",
        full_text_attempted=True,
    )
    _cache(tmp_path, "PMID_3", content_type="abstract_only", full_text_attempted=True)
    _cache(tmp_path, "PMID_4", content_type="abstract_only", full_text_attempted=True)
    signed = "A sentence from the full text that only claimstore holds verbatim."
    (tmp_path / "signed_excerpts/PMID_4.yaml").write_text(
        yaml.safe_dump({"reference_id": "PMID:4", "excerpts": [{"text": signed}]})
    )
    # Signed, and also in the abstract: the validator stops at the abstract.
    _cache(tmp_path, "PMID_6", content_type="abstract_only", full_text_attempted=True)
    (tmp_path / "signed_excerpts/PMID_6.yaml").write_text(
        yaml.safe_dump(
            {
                "reference_id": "PMID:6",
                "excerpts": [{"text": "beta gamma delta epsilon"}],
            }
        )
    )
    entry = {
        "name": "Tiny",
        "phenotypes": [
            {
                "name": "Seizures",
                "evidence": [
                    _ev(
                        "PMID:1",
                        "gamma delta epsilon zeta",
                        note="check Table 2",
                        claims_to_check=[
                            "Onset is before age 2",
                            "Penetrance is complete",
                        ],
                    ),
                    _ev("PMID:1", "words that are not there at all"),
                    _ev("PMID:2", "omicron pi rho sigma"),
                    _ev("PMID:3", "omicron pi rho sigma"),
                    _ev("PMID:4", signed),
                    _ev("PMID:5", "never fetched yet"),
                    _ev("PMID:3", None, status="UNOBTAINABLE"),
                    _ev("PMID:6", "beta gamma  delta epsilon"),
                    _ev("PMID:1", "gamma delta epsilon zeta", reason="FIND_SUPPORT"),
                ],
            }
        ],
    }
    (tmp_path / "kb/disorders/Tiny.yaml").write_text(
        yaml.safe_dump(entry, sort_keys=False)
    )
    monkeypatch.setenv("DISMECH_ROOT", str(tmp_path))
    ftr._fetcher.cache_clear()
    ftr.cached_meta.cache_clear()
    yield tmp_path
    ftr._fetcher.cache_clear()
    ftr.cached_meta.cache_clear()


def test_triage_assigns_each_state(tiny_repo: Path) -> None:
    by_state = ftr.triage(ftr.collect(ftr.kb_paths()))
    got = {
        name: [(r.reference, r.where[-11:]) for r in reqs]
        for name, reqs in by_state.items()
    }
    assert got == {
        "resolved": [
            ("PMID:1", "evidence[0]"),
            ("PMID:4", "evidence[4]"),
            ("PMID:6", "evidence[7]"),
        ],
        # A cached full text holds the abstract too, so a snippet validating
        # there does not answer FIND_SUPPORT: someone still has to read it.
        "read": [("PMID:1", "evidence[1]"), ("PMID:1", "evidence[8]")],
        "refetch": [("PMID:2", "evidence[2]")],
        "needs access": [("PMID:3", "evidence[3]")],
        "not cached": [("PMID:5", "evidence[5]")],
        "unobtainable": [("PMID:3", "evidence[6]")],
    }


def test_request_carries_cache_join_and_claim(tiny_repo: Path) -> None:
    req = ftr.collect(ftr.kb_paths())[0]
    assert req.claim == "Seizures"
    assert req.note == "check Table 2"
    assert req.badge == "full text · gold OA · CC-BY"
    assert req.claims_to_check == ["Onset is before age 2", "Penetrance is complete"]
    assert ftr.request_rows([req])[0]["claims_to_check"] == req.claims_to_check
    assert (req.meta["journal"], req.meta["year"], req.meta["doi"]) == (
        "J Test",
        "2020",
        "10.1/one",
    )


@pytest.mark.parametrize(
    ("reference", "badge"),
    [
        ("PMID:1", "full text · gold OA · CC-BY"),
        ("PMID:2", "abstract only · green OA"),
        ("PMID:3", "abstract only"),
        ("PMID:5", None),
        ("not-a-curie", None),
    ],
)
def test_reference_availability(
    tiny_repo: Path, reference: str, badge: str | None
) -> None:
    assert ftr.reference_availability(reference) == badge


def test_check_cli_prints_states_only(tiny_repo: Path) -> None:
    result = CliRunner().invoke(
        ftr.app, ["--check", str(tiny_repo / "kb/disorders/Tiny.yaml")]
    )
    assert result.exit_code == 0, result.output
    assert "resolved (3)" in result.output
    assert "Resolved requests can be removed" in result.output
    assert "      check: Onset is before age 2" in result.output
    assert "Tier" not in result.output
    assert "9 request(s): 3 resolved, 2 read, 1 refetch" in result.output


def test_dry_run_without_access_reports_skipped_tiers(
    tiny_repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    no_access = ftr.Access(None, False, False, None, ["gh is not installed"])
    monkeypatch.setattr(ftr, "detect_access", lambda: no_access)
    result = CliRunner().invoke(ftr.app, ["--dry-run", "--deposit"])
    assert result.exit_code == 0, result.output
    assert "would refetch 1 open-access reference(s)" in result.output
    assert "skipped tier 2: no claimstore clone found" in result.output
    assert "skipped tier 3: no write access" in result.output
    assert "note: gh is not installed" in result.output


def test_dry_run_with_local_claimstore_reports_holdings(
    tiny_repo: Path,
    tmp_path_factory: pytest.TempPathFactory,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    claimstore = tmp_path_factory.mktemp("claimstore")
    (claimstore / "signed_excerpts").mkdir()
    (claimstore / "references_cache").mkdir()
    (claimstore / "references_cache/PMID_3.md").write_text(
        "---\nreference_id: PMID:3\n---\n"
    )
    access = ftr.Access(claimstore, True, False, None)
    monkeypatch.setattr(ftr, "detect_access", lambda: access)
    result = CliRunner().invoke(ftr.app, ["--dry-run"])
    assert result.exit_code == 0, result.output
    assert "would run just sync-signed-excerpts" in result.output
    assert "[claimstore holds full text]" in result.output
    assert "skipped tier 3: not requested (pass --deposit)" in result.output


def test_no_requests(tiny_repo: Path) -> None:
    (tiny_repo / "kb/disorders/Tiny.yaml").write_text("name: Tiny\n")
    result = CliRunner().invoke(ftr.app, [])
    assert result.output.strip() == "No full-text requests."


def test_schema_accepts_request_and_rejects_unknown_reason() -> None:
    base = {"reference": "PMID:1", "reference_title": "T", "supports": "SUPPORT"}
    ev = EvidenceItem(
        **base, full_text_request={"reason": "FIND_SUPPORT", "status": "UNOBTAINABLE"}
    )
    assert ev.full_text_request.reason == "FIND_SUPPORT"
    listed = EvidenceItem(
        **base,
        full_text_request={
            "reason": "CHECK_FIGURES_TABLES",
            "claims_to_check": ["a", "b"],
        },
    )
    assert listed.full_text_request.claims_to_check == ["a", "b"]
    with pytest.raises(ValidationError):
        EvidenceItem(**base, full_text_request={"reason": "RESOLVED"})
    with pytest.raises(ValidationError):
        EvidenceItem(
            **base, full_text_request={"reason": "FIND_SUPPORT", "status": "RESOLVED"}
        )


def test_evidence_partial_renders_badge_and_request(tiny_repo: Path) -> None:
    from dismech.render import _get_shared_env

    env = _get_shared_env(str(Path(ftr.__file__).parent / "templates"))
    env.filters.setdefault("curie_to_url", lambda ref: f"https://example.org/{ref}")
    macro = env.from_string(
        "{% macro render_evidence(evidence_list, max_visible=3) %}"
        '{% include "_evidence.html.j2" %}{% endmacro %}{{ render_evidence(evs) }}'
    )
    html = macro.render(
        evs=[
            _ev(
                "PMID:1",
                "gamma delta",
                note="check Table 2",
                claims_to_check=["Onset is early"],
            )
        ]
    )
    assert '<span class="badge-full-text"' in html
    assert "full text · gold OA · CC-BY" in html
    assert "Full text requested: Verify snippet in context. check Table 2" in html
    assert "<li>Check: Onset is early</li>" in html


def test_frontmatter_the_validator_accepts_is_read(tiny_repo: Path) -> None:
    """A U+2028 in a title breaks PyYAML but not the validator's loader (PMID:27951541)."""
    path = tiny_repo / "references_cache/PMID_7.md"
    path.write_text(
        '---\nreference_id: PMID:7\ntitle: "Two\u2028lines"\ncontent_type: abstract_only\n'
        "full_text_attempted: true\n---\n\n## Content\n\nText.\n"
    )
    assert ftr.reference_availability("PMID:7") == "abstract only"


def test_unreadable_frontmatter_reads_as_uncached(tiny_repo: Path) -> None:
    (tiny_repo / "references_cache/PMID_8.md").write_text(
        "---\ntitle: a: b: c\n---\nText\n"
    )
    assert ftr.reference_availability("PMID:8") is None


@pytest.mark.parametrize(
    ("meta", "expected"),
    [
        # The public fetch never looked for full text: worth a fetch even with
        # no OA status recorded (most abstract-only cache entries have none).
        ({"content_type": "abstract_only"}, "refetch"),
        ({"content_type": "abstract_only", "oa_status": "closed"}, "needs access"),
        (
            {"content_type": "abstract_only", "full_text_attempted": True},
            "needs access",
        ),
        (
            {
                "content_type": "abstract_only",
                "full_text_declined": "landing_page_only",
            },
            "needs access",
        ),
        (
            {
                "content_type": "abstract_only",
                "full_text_attempted": True,
                "oa_status": "gold",
            },
            "refetch",
        ),
    ],
)
def test_never_tried_reference_is_refetched(meta: dict, expected: str) -> None:
    req = ftr.Request(
        Path("x.yaml"),
        "evidence[0]",
        "PMID:1",
        None,
        "FIND_SUPPORT",
        None,
        "OPEN",
        meta=meta,
    )
    assert ftr.state(req, lambda s, r: None) == expected


def test_failed_pr_commit_leaves_no_worktree_or_branch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A pre-commit hook rejecting the sync commit must not strand a worktree."""
    import subprocess

    origin, root = tmp_path / "origin.git", tmp_path / "checkout"
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.org"]
    subprocess.run(
        ["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True
    )
    subprocess.run(["git", "clone", "-q", str(origin), str(root)], check=True)
    (root / "justfile").write_text("")
    (root / "kb").mkdir()
    (root / "signed_excerpts").mkdir()
    (root / "kb/.keep").write_text("")
    (root / "signed_excerpts/PMID_1.yaml").write_text("excerpts: []\n")
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    subprocess.run([*git, "commit", "-qm", "init"], cwd=root, check=True)
    subprocess.run(["git", "push", "-q", "origin", "main"], cwd=root, check=True)
    hook = root / ".git/hooks/pre-commit"
    hook.write_text("#!/bin/sh\nexit 1\n")
    hook.chmod(0o755)
    (root / "signed_excerpts/PMID_2.yaml").write_text("excerpts: []\n")
    monkeypatch.setenv("DISMECH_ROOT", str(root))

    with pytest.raises(subprocess.CalledProcessError):
        ftr.open_signed_excerpts_pr([])

    worktrees = subprocess.run(
        ["git", "worktree", "list"],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    branches = subprocess.run(
        ["git", "branch", "--list", "full-text-requests/*"],
        check=True,
        cwd=root,
        capture_output=True,
        text=True,
    ).stdout
    assert worktrees.count("\n") == 1
    assert branches == ""
