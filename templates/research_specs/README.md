# One-off deep-research specs

A spec written for a single research question, rather than a reusable prompt that
every disease or module run goes through.

Put a new one here, not in `templates/` directly. The distinction is not
cosmetic: the curation-scope CI check in `.github/workflows/main.yaml` allows a
curation PR to carry a file from this directory, and does not allow one to carry
a file from `templates/` itself. A shared prompt such as
`disease_pathophysiology_research.md` governs every future report, so editing it
is an infra change and keeps needing infra review; a spec in here describes one
run and belongs with the report it produced.

## Why the spec is committed at all

A deep-research report records its prompt as a bare path in `template_file` plus
a `template_sha`, the git blob hash of that file. If the report is committed and
the spec is not, the report's own provenance is a dangling reference: `just
template-version-audit` cannot resolve it, and nothing reconstructs the question
that produced the result. So the spec is committed in the same PR as its report,
at exactly the content the report records.

Check it resolved:

```bash
just template-version-audit --format list
```

A row reading `stamped` and `current` is what you want. `undetermined` means the
path did not resolve, which usually means the spec was never committed.

## Existing specs outside this directory

Several one-off specs predate the convention and sit in `templates/` directly
(`skin_sensitization_aop_mechanisms.md`,
`skin_sensitization_aop_models.md`, `lead_cardiovascular_aop_evidence.md`).
**Do not move them.** Their reports record those paths, and relocating a spec
changes neither the recorded path nor the recorded blob hash — it only breaks the
lookup. They stay where they are; the convention applies to new specs.
