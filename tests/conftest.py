"""Shared pytest fixtures.

The one thing here is the OAK hierarchy stub. Rendering a disorder page walks
`hierarchical_parents` up the ICD10CM/NCIT tree for every mapping and labels each
node, which costs roughly 75 s per page against the local OAK SQLite builds. The
PDAC render test alone took 107 s of the fast suite because of it (issue #11186).

Two things now keep that out of the fast suite. `cache/<prefix>/hierarchy.csv`
answers the lookup for every CURIE mapped in `kb/`, and this fixture stubs the
adapter factory so even a cache miss cannot reach a real database.

The fixture is autouse and exempts tests marked `kb_data` or `oak_db`, rather
than being opt-in per test, because opt-in only protects the tests that remember
to ask: a render test added later would silently reintroduce the cost. The
`oak_db`-marked tests in `tests/test_render_hierarchy_cache.py` are what still
exercise the real adapter.

**The stub is adapter-string-aware, and must stay that way.** `_get_oak_adapter`
is not hierarchy-only — `render` also opens `sqlite:obo:mondo` for MONDO
descendant and label lookups. Returning a hierarchy stub for that string hands
those call sites a truthy object with no `descendants()` method, which their own
`except Exception` swallows, so `_exact_mondo_descendant_terms` stops taking its
`adapter is None` branch and silently drops its "MONDO descendant lookup
unavailable." warning. That is a changed rendered result that nothing asserts on.
So the stub answers only for the adapter strings in `STRICT_HIERARCHIES` and
delegates every other string to the real factory.

Delegation rather than returning `None`, deliberately: a fixture whose job is to
neutralise the *hierarchy* lookups should leave every other lookup exactly as it
was. What that delegation used to cost is the point of issue #11299 — reaching
the real factory for `sqlite:obo:mondo` made semsql fetch a 588 MB build, with no
error and no log line, on any runner that rendered a grouping. That is no longer
this fixture's problem to solve: `render._mondo_adapter` now asks
`oak_db.local_build_present` first and returns `None` when the build is absent,
so the delegated call is free on a machine that has no mondo.db and honest on one
that does.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

# scripts/ is not a package. Its files import each other as siblings, which works
# when one is run directly; appended (not prepended) so nothing is shadowed.
sys.path.append(str(Path(__file__).resolve().parents[1] / "scripts"))

# The real committed ancestries for two CURIEs, lifted verbatim out of
# `cache/<prefix>/hierarchy.csv` so the stub agrees with what OAK actually
# returns rather than inventing a plausible-looking chain. Each entry maps a
# CURIE to its parent; a CURIE absent from the map has no parent, so the walk
# stops there.
STUB_PARENTS: dict[str, str] = {
    # NCIT:C9120 (Pancreatic Ductal Adenocarcinoma) up to the disease root.
    "NCIT:C9120": "NCIT:C8294",
    "NCIT:C8294": "NCIT:C210140",
    "NCIT:C210140": "NCIT:C2852",
    "NCIT:C2852": "NCIT:C2916",
    "NCIT:C2916": "NCIT:C3709",
    "NCIT:C3709": "NCIT:C4741",
    "NCIT:C4741": "NCIT:C3262",
    "NCIT:C3262": "NCIT:C2991",
    "NCIT:C2991": "NCIT:C7057",
    # ICD10CM:C22.0, which tops out at its chapter rather than at the root
    # `STRICT_HIERARCHIES` declares. See the note in CLAUDE.md.
    "ICD10CM:C22.0": "ICD10CM:C22",
    "ICD10CM:C22": "ICD10CM:C15-C26",
    "ICD10CM:C15-C26": "ICD10CM:C00-D49",
}

STUB_LABELS: dict[str, str] = {
    "NCIT:C9120": "Pancreatic Ductal Adenocarcinoma",
    "NCIT:C8294": "Pancreatic Adenocarcinoma",
    "NCIT:C210140": "Digestive System Adenocarcinoma",
    "NCIT:C2852": "Adenocarcinoma",
    "NCIT:C2916": "Carcinoma",
    "NCIT:C3709": "Epithelial Neoplasm",
    "NCIT:C4741": "Neoplasm by Morphology",
    "NCIT:C3262": "Neoplasm",
    "NCIT:C2991": "Disease or Disorder",
    "NCIT:C7057": "Disease, Disorder or Finding",
    "ICD10CM:C22.0": "Liver cell carcinoma",
    "ICD10CM:C22": "Malignant neoplasm of liver and intrahepatic bile ducts",
    "ICD10CM:C15-C26": "Malignant neoplasms of digestive organs (C15-C26)",
    "ICD10CM:C00-D49": "Neoplasms (C00-D49)",
}


class StubHierarchyAdapter:
    """Stands in for an OAK adapter over the fixed ancestry above."""

    def hierarchical_parents(self, term_id: str) -> list[str]:
        parent = STUB_PARENTS.get(term_id)
        return [parent] if parent else []

    def label(self, term_id: str) -> str:
        return STUB_LABELS.get(term_id, term_id)


@pytest.fixture(autouse=True)
def stub_oak_hierarchy(request, monkeypatch):
    """Keep mapping-breadcrumb lookups off the real OAK databases.

    Also clears the render module's per-process memo, the committed-cache
    reader, and the two MONDO lookup caches that sit behind the same adapter
    factory, so a value resolved under the stub cannot leak into a test that
    expects the real adapter, or the reverse.
    """
    from dismech import hierarchy_cache, render

    real_get_oak_adapter = render._get_oak_adapter
    hierarchy_adapters = {h["adapter"] for h in render.STRICT_HIERARCHIES.values()}

    # Captured now, while `_get_oak_adapter` is still the memoised original. On
    # teardown the monkeypatch finalizer has not yet run, so the module
    # attribute is the plain stub function, which has no `cache_clear` — going
    # through the attribute there would silently clear nothing. Holding the
    # bound method makes teardown independent of finalizer ordering.
    real_factory_clear = getattr(real_get_oak_adapter, "cache_clear", None)

    def clear_caches() -> None:
        for target in (
            render._resolve_hierarchy_path,
            render._get_oak_adapter,
            render._mondo_adapter,
            render._cached_mondo_descendants,
            render._cached_mondo_label,
            hierarchy_cache.load_hierarchy_cache,
        ):
            clear = getattr(target, "cache_clear", None)
            if clear is not None:
                clear()
        if real_factory_clear is not None:
            real_factory_clear()

    clear_caches()

    exempt = any(
        request.node.get_closest_marker(m) is not None for m in ("kb_data", "oak_db")
    )
    if not exempt:

        def _stub_factory(adapter_str: str):
            if adapter_str in hierarchy_adapters:
                return StubHierarchyAdapter()
            return real_get_oak_adapter(adapter_str)

        monkeypatch.setattr(render, "_get_oak_adapter", _stub_factory)

    yield

    clear_caches()


# What DISMECH_KB_CACHE was when pytest started. An operator's explicit
# `DISMECH_KB_CACHE=0 pytest ...` is captured here and so still wins.
_KB_CACHE_ENV_AT_START = os.environ.get("DISMECH_KB_CACHE")


def _reset_kb_cache_env() -> None:
    if _KB_CACHE_ENV_AT_START is None:
        os.environ.pop("DISMECH_KB_CACHE", None)
    else:
        os.environ["DISMECH_KB_CACHE"] = _KB_CACHE_ENV_AT_START


@pytest.fixture(autouse=True)
def preserve_kb_cache_environment():
    """Give every test the ``DISMECH_KB_CACHE`` value pytest started with.

    A single-walk scanner's ``main()`` calls ``kb_cache.default_off()``, which
    writes ``DISMECH_KB_CACHE=0`` straight into ``os.environ`` (CLAUDE.md asks
    for that call, and it is right for the CLI). A test that calls such a
    ``main()`` in-process then leaves the parsed-KB cache disabled for every
    later test in the same pytest process, and the failures land somewhere
    else: five cache-state assertions in ``tests/test_kb_cache.py``, which only
    go red when the offending file sorts before it (issue #11942).

    Autouse for the same reason as ``stub_oak_hierarchy`` above: an opt-in
    guard only protects the test files that remember to ask for it, and eight
    test files had each grown their own copy before this one existed. Function
    scope, so no test sees a value an earlier test in its own module left
    behind.

    The value is reset at **setup** as well as teardown, to the value captured
    at import rather than to a per-test snapshot. Today the teardown alone is
    enough: this fixture is set up before ``stub_oak_hierarchy`` and the test's
    own ``monkeypatch``, so it is torn down after them, which matters because
    ``default_off()`` bypasses ``monkeypatch``, so a test that calls it and then
    sets the variable through ``monkeypatch`` has ``monkeypatch`` restore the
    polluted ``0``. That ordering is just the order pytest happens to set up
    same-level autouse fixtures in, so it is not something to lean on; the
    setup reset means every test starts clean whatever ran last.
    ``tests/test_kb_cache.py`` documented the ``monkeypatch`` trap before this
    fixture existed, and ``tests/test_kb_cache_env_isolation.py`` pins both
    leaks.

    The name is kept from when this was an opt-in, module-scoped fixture, so a
    test file that still lists it in ``usefixtures`` keeps working.
    """
    _reset_kb_cache_env()
    try:
        yield
    finally:
        _reset_kb_cache_env()


@pytest.fixture(autouse=True)
def clear_lazy_repo_path_overrides():
    """Undo what ``monkeypatch`` leaves behind on a ``LazyRepoPaths`` name.

    Patching a path constant served by a module ``__getattr__`` (such as
    ``browser_export.HPO_CATEGORY_CACHE_PATH``) and then undoing the patch
    writes the pre-patch value into the module's ``__dict__``, so for the rest
    of the process that constant no longer follows the working directory. A
    later test that changes directory then reads the repository's own file and
    fails, but only when the two tests share a worker, which is how #15396
    ejected PRs from the merge queue at random.

    Cleared at setup as well as teardown, for the reason
    ``preserve_kb_cache_environment`` gives: teardown runs after the test's own
    ``monkeypatch`` undo only because of the order pytest happens to set
    fixtures up in.
    """
    from dismech.repo_root import LazyRepoPaths

    LazyRepoPaths.clear_all_overrides()
    try:
        yield
    finally:
        LazyRepoPaths.clear_all_overrides()


@pytest.fixture(scope="session", autouse=True)
def isolate_stub_coverage_cache(tmp_path_factory):
    """Keep the persistent stub coverage cache out of the checkout's ``tmp/``.

    ``build_coverage_index()`` keeps the ids and labels each KB file contributes
    in a JSON file between runs (#15116). Its records are validated against
    file content, so sharing the developer's copy would not give a wrong
    answer, but a test run should neither depend on nor rewrite it. One file
    per session (per worker under xdist), so the tests that index the live KB
    still build it once and reuse it. Tests of the cache itself pass their own
    ``cache_path``.
    """
    from dismech.stubs.model import COVERAGE_CACHE_ENV

    previous = os.environ.get(COVERAGE_CACHE_ENV)
    os.environ[COVERAGE_CACHE_ENV] = str(
        tmp_path_factory.mktemp("stub_coverage") / "stub_coverage_index.json"
    )
    try:
        yield
    finally:
        if previous is None:
            os.environ.pop(COVERAGE_CACHE_ENV, None)
        else:
            os.environ[COVERAGE_CACHE_ENV] = previous


# --- CI step twins ------------------------------------------------------------
#
# A few whole-repo gate tests run the same check as an ungated step in
# .github/workflows/main.yaml -- the same script in a subprocess, or the same
# scan function the script's CLI calls. In that workflow both run in one job,
# so the pytest copy repeats work the job has already done and passed: ~900s
# of the ~2,700s serial lane, measured 2026-09-24.
#
# The test is marked `ci_step_twin("<the step's command>")`, and the workflow
# sets DISMECH_SKIP_CI_STEP_TWINS=1 on its pytest step to deselect them there.
# Everywhere else they run as before: `just test-code` locally, and the
# nightly sweep. tests/test_ci_step_twins.py checks that every twin's command
# is still an ungated step in main.yaml, so removing or path-gating the step
# brings its twin back into the lane.
#
# Only exact twins qualify. A test that is stricter than its step in any
# corner (test_committed_kb_waivers_say_what_was_searched fails a thin waiver
# that the script lets pass when real evidence supersedes it) is not a twin.
# For a ratchet, "exact" includes the baseline: its gate passes
# --against-ref origin/<base>, so the pytest step must set the script's
# BASELINE_REF_ENV to the same ref, or the test would grandfather against the
# committed baseline file instead. tests/test_ci_step_twins.py checks that too.
# Outside that workflow the test falls back to the committed file.

SKIP_CI_STEP_TWINS_ENV = "DISMECH_SKIP_CI_STEP_TWINS"


def pytest_collection_modifyitems(config, items):
    if os.environ.get(SKIP_CI_STEP_TWINS_ENV) != "1":
        return
    kept, twins = [], []
    for item in items:
        (twins if item.get_closest_marker("ci_step_twin") else kept).append(item)
    if twins:
        config.hook.pytest_deselected(items=twins)
        items[:] = kept
