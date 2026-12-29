# Frozen KB entries for tests

Cut-down copies of a few entries, for tests that need a realistic whole entry.
They are inputs to code under test, not KB content: do not sync them with
`kb/`, do not cite them, and do not "fix" their curation. Text ending in `...`
was shortened on purpose. `../model_runs/` holds the matching frozen model runs.

A test must not read a live entry from `kb/` to check what it currently says
(see "Testing" in `CLAUDE.md`). Prefer a small inline dict; add a file here only
when that would be unreadable.
