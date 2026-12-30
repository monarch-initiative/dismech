Note that this repo is mostly geared around Claude Code.

You MUST read the full contents of @CLAUDE.md

Use the locally installed TypeSafe skill at
`.claude/skills/typesafe-ai/SKILL.md` when working on AI-powered features in
this project, following its live-documentation guidance for integrations.

For Codex and any other agent: never create or hand-edit `references_cache/*.md`.
Regenerate cache files with `just fetch-reference <ID>` instead.

For Codex and any other agent: `cache/dataset_accessions.json` is retired and
deleted. Never read, recreate, refresh, or restore it. If an old PR carries it,
keep its deletion when resolving conflicts; do not merge its contents. Dataset
accessions are verified by fetching them into `references_cache/` (`just
verify-datasets <file>`, which writes `references_cache/GEO_<ID>.md`); commit
that file instead. The shared blob was a single sorted JSON file that every
verifier run rewrote in full, so it collided between concurrent curation PRs.

For Codex and any other agent: never write a test (or a QC check's test) whose
outcome depends on the current content of curated data, such as a named entry
having a given node or a record count. Use an inline dict, `tmp_path`, or a frozen
copy in `tests/fixtures/kb/`; see "Testing" in `CLAUDE.md`.

For the rationale behind project scope, schema, ontology, BioLink/KGX, and evidence
decisions, consult the decision register at `docs/explanation/design-decisions.md`.
