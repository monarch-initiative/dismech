# analyses/

Generated analysis artifacts, organised by the thing analysed rather than by the
run that produced them.

Each subdirectory is one analysis *kind*; within it, results are laid out per
entity so a curator can navigate straight to the disease they care about:

```
analyses/<kind>/<entity-type>/<NAME>/
```

Every folder holds a human-readable `README.md` summary alongside the raw inputs
and outputs, so a result can be read without rerunning anything, and rerun
without reconstructing anything. The scripts that generate each tree are
committed under `<kind>/scripts/` — nothing here should be hand-edited, and
everything here should regenerate.

Regeneration is not always byte-stable: where a generator calls a solver whose
search is non-deterministic, the human-readable summaries and the inputs are
reproducible while the raw solver output drifts. Each kind's README states
exactly which of its files are stable.

| Kind | What it analyses |
|---|---|
| [`boomer/`](boomer/) | Whether dismech's curated structure is logically consistent with MONDO's and with the external vocabularies MONDO confirms equivalencies into, resolved with the BOOMER probabilistic ontology-alignment solver. |
| [`mondo_scope/`](mondo_scope/) | Whether a MONDO class's label, definition, parents and equivalence xrefs describe one disease. Saves the pinned MONDO stanzas, OMIM build rows and MedGen summaries behind an `ontology_changes/` proposal. |
| [`single_cell_openscientist/`](single_cell_openscientist/) | Cell-type and gene-expression claims in dismech entries, tested against CELLxGENE Census single-cell data by OpenScientist jobs (cystic fibrosis ionocytes, Census coverage of dismech terms, disease-versus-normal claim checks). Holds prompts, the executed code and job outputs; the analyses run on the OpenScientist platform. |
| [`ntc_abm/`](ntc_abm/) | Noggin dose-response in the published neural tube closure agent-based model (S-ONTX34), testing a spina bifida hypothesis. Scripts only; the simulations run on your own compute. |
| [`rdc_brugada/`](rdc_brugada/) | Tests propagation of a single beat from a narrow strand into a sheet under reduced depolarizing reserve. Includes the rdc rules, runner, scenarios and seeded results. |

## Running things

Each kind has its own recipes in [`justfile`](justfile) — `cd analyses && just --list`.

It is deliberately **not** wired into the repo's top-level justfile. Nothing here
runs in CI, and every recipe needs local semantic-sql ontology builds under
`~/.data/oaklib/` (plus, for the solver recipes, a `boomer-py` checkout).
Advertising them at the root would put recipes in `just --list` that fail for
most people. `just check-deps` reports which builds are present.

## How this differs from the neighbouring trees

`CLAUDE.md` already fixes the meaning of several directories, and this one sits
deliberately between them:

- **`research/`** is *only* deep-research provider outputs consumed as curation
  inputs. Nothing generated belongs there.
- **`docs/reports/`** is prose analysis *of the KB's content* — what the
  knowledge base says about biology.
- **`experiments/`** is measurements *about* the KB as an artifact —
  inter-annotator agreement, curation-methodology pilots. One question, one run,
  one `FINDINGS.md`.
- **`analyses/`** (here) is standing, regenerable, per-entity output. Not a
  finished study with a conclusion, but a tree you re-run against the current KB
  and browse by disease.

The distinction that matters in practice: an `experiments/` run is a snapshot
that stays fixed once written, because its `FINDINGS.md` reports what was true
that day. An `analyses/` tree is meant to be regenerated and to drift with the
KB.

## Derived, but committed

These outputs are generated, and committed anyway, for the same reason
`references_cache/` and `cache/**/*.csv` are: so a result is reviewable in a diff
and reproducible without the local ontology builds the generators need. Regenerate
them with the scripts rather than editing them by hand.
