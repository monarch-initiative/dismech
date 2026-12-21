# Deep-Research Term Validation

Deep-research (DR) reports suggest ontology terms because our templates ask them
to — "Suggest HPO terms for each phenotype", "Suggest GO terms for biological
processes and CL terms for cell types", "suggest NCIT clinical-intervention
terms", and a closing summary line of term suggestions across HPO, GO, CL,
UBERON, CHEBI, NCIT and MONDO. Until `deep-research-client` 0.2.11 nothing
checked any of them.

Citation validation does not reach them. The OpenScientist report on
Charcot-Marie-Tooth X-linked had 26 of 26 citations verified and a 0%
confabulation rate, and offered `MONDO:0010674` — mucopolysaccharidosis type 2,
Hunter syndrome — as the MONDO term for the disease
([#9729](https://github.com/monarch-initiative/dismech/issues/9729)). A report
can be citation-clean and still carry a wrong CURIE in a summary table.

Since 0.2.11 every research recipe in `project.justfile` resolves the report's
ontology terms as part of generating it, and writes the answer into the report.

## What gets checked

`deep-research-client[terms]` delegates to `linkml-term-validator` — the same
library behind `just validate-terms` — so the rules are the ones dismech already
uses on `kb/`.

Every CURIE in the report body is resolved through OAK, and three things are
reported:

- **Existence.** An identifier no ontology contains is reported as unresolved —
  a likely confabulation. `HP:0106487`, offered by the CMTX report as "impaired
  distal sensation", is one: HPO has no such term.
- **The name the report gave it.** The label written beside a CURIE is compared
  with the term's own label and its synonyms. This is the check that catches a
  real identifier used for the wrong thing, which existence checking cannot see.
- **Obsolescence.** A real term the ontology has since retired.

Label matching is strict about *where* it looks and lenient about *what* it
accepts: only labels in table cells, emphasized text, or immediately beside the
identifier are compared, and every synonym counts as a match. It undercounts
rather than inventing errors.

The results are graded, and the grades matter when you read them:

| Section | What it means |
|---|---|
| Unresolved terms | The identifier does not exist. Do not use it. |
| Terms the report names something else | The identifier resolves to a term the report calls something else — a different disease, or a different term in the same ontology. Usually the wrong identifier. |
| Terms whose name is worth a second look | The report's name is recognisably related without being the term's own name — a paraphrase, or a *related* synonym. Listed, not judged. |
| Terms named inconsistently | The report gives one identifier more than one name of its own. |
| Prefixes with no resolver | Not checked either way. Not evidence of anything. |
| Terms from ontologies not configured (`NOT_CONFIGURED`) | The CURIE's prefix is not in `conf/dr_ontologies.yaml`, so the report reached outside the ontologies it was asked to use. Not looked up, and not evidence of fabrication. Disease databases (OMIM, ORPHA, MedGen) land here by design. |

Some of the middle two categories are noise on a well-behaved report — a report
writing "distal weakness" next to `HP:0002460` (*Distal muscle weakness*) is
right, and gets flagged. Read the unresolved list first, then work the "names
something else" list for entries where the ontology label names **a different
disease, or a different term in the same ontology** — a sibling, a parent, a
near-miss.

The second kind is easy to skim past and is the more common wrong-term failure.
The CMTX report has one: it writes "areflexia" beside `HP:0001265`, which HPO
calls *Hyporeflexia* — *Areflexia* is `HP:0001284`. Reduced reflexes and absent
reflexes are distinct HPO terms with a real clinical distinction, so a curator
who reads that line as paraphrase binds the wrong CURIE while writing the right
`preferred_term`. This is the granularity problem `dismech-terms` exists to
catch, arriving through a report rather than through a search.

## Where the results go

Two places, the same as reference validation:

- a `## Term Validation` section appended to the report body, and
- a `term_validation:` block in the report's YAML frontmatter:

```yaml
# the real summary for research/Charcot-Marie-Tooth_Disease_Type_X-deep-research-openscientist.md,
# with the mislabelled list trimmed to its first entry
term_validation:
  total_terms: 24
  verified: 21
  not_found: 1
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.045
  labels_checked: 20
  labels_matching: 5
  labels_mismatched: 8
  mislabelled_terms:
  - term_id: MONDO:0010674
    reported_labels:
    - MONDO
    ontology_label: mucopolysaccharidosis type 2
  labels_variant: 7
  unresolved_terms:
  - HP:0106487
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
```

`confabulation_rate` measures identifier resolution and **nothing else** — a
report whose every CURIE resolves but whose labels name different terms still
shows `0.0`. That is why `labels_mismatched` and `needs_review` are stated
outright. Do not read the rate alone as an all-clear.

## The ontology config, and two choices in it

Which ontologies a report is asked to cite, and how each is looked up, is set in
`conf/dr_ontologies.yaml` and passed as `--ontology-config`
(deep-research-client 0.2.17 or later). That flag does three things:

- it appends a section to the research prompt asking for `PREFIX:ID (term
  label)` CURIEs from those ontologies only;
- it turns term validation on (it implies `--validate-terms`);
- it limits validation to those ontologies, reporting a CURIE from any other
  ontology as `NOT_CONFIGURED` without a lookup.

The file lists MONDO, HP, GO, CL, UBERON, CHEBI, NCIT and NCBITaxon with an empty
value, meaning the default `ols:` adapter, and HGNC with `""`, meaning named in
the prompt but never checked. Prefix matching is case-insensitive, so the HGNC
entry also covers the lowercase `hgnc:` this repository uses.

Both choices were settled by running the validator, not by preference.

**Not `conf/oak_config.yaml`.** That config routes the prefixes reports
actually cite — MONDO, HP, GO, CL, UBERON, CHEBI, NCIT — to OLS, which is
exactly what the default `ols:` adapter already does. But it also maps HGNC,
GENO, ECTO, XCO, OPL and the ICD prefixes to `sqlite:obo:`, and using it made a
validation run download a 380 MB `hgnc.db` mid-report. For a run where ECTO or
GENO terms matter and you will take the local builds, pass a config that lists
them with an explicit adapter:

```bash
just dr_term_validation='--ontology-config my_ontologies.yaml --term-cache-dir terms_cache' \
    research-disorder falcon Silicosis
```

**HGNC is listed with `""`**, because gene CURIEs cannot be checked reliably
either way, and both failure modes are false alarms on a real gene:

| Adapter | `HGNC:4283` (which is GJB1) |
|---|---|
| `sqlite:obo:hgnc` | does not resolve — the build holds genes under the lowercase `hgnc:` this repo uses, so an uppercase CURIE is reported as invented |
| `ols:` | resolves to **"mitochondrial chromosome"** |

Not checking it reports the prefix as unverifiable instead, which is honest. Gene identifiers in a report
still need checking — do it the way you already do, against HGNC itself, when
you bind one into a `kb/` entry.

## What it does not do

- **It does not validate the knowledge base.** `just validate-terms` on
  `kb/**.yaml` is unchanged and is still the gate. This checks a provider
  artifact.
- **It does not check dynamic-enum membership.** dismech bindings must be
  reachable from an enum root — `regimen_term` from `NCIT:C15697`, and so on. A
  report suggesting `NCIT:C66930` for a regimen passes the existence check here
  and still fails `just validate`.
- **It does not know what the report is about.** A term that exists, is current,
  and is named correctly can still be the wrong term for this disease. That is
  Named Entity Confusion, and `just preflight-dr` is the check for it. The CMTX
  case was caught here only because the report wrote `| MONDO | MONDO:0010674 |`
  and "MONDO" is not what the ontology calls Hunter syndrome — a label mismatch,
  not a topic judgement.

### MeSH and Orphanet identifiers are not checked

OLS cannot look up a `MESH:`, `ORDO:` or `Orphanet:` identifier through OAK's
adapter. Under the ontology config these prefixes are not listed, so they are
reported as `NOT_CONFIGURED` and never looked up. In a run without the config
(`--validate-terms` alone, or `validate-terms` with no `--ontology-config`),
deep-research-client 0.2.19 and later report them as unverifiable, under
"Prefixes with no resolver", with the message "the OLS adapter cannot look up
MeSH identifiers". A label for one of these prefixes left in `terms_cache/` by
an earlier version is ignored; delete `terms_cache/mesh` and `terms_cache/ordo`
to clear them.

Before 0.2.19 such a run counted every MeSH identifier as resolved with the
label "bevonium" and every ORDO identifier with the label "CC BY 4.0", whether
or not the identifier existed. Reports checked before the ontology config
arrived can still carry those labels in their `## Term Validation` section,
and usually in the `term_validation` block too. Ten committed reports do
(`grep -lE 'calls it \*\*(bevonium|CC BY 4\.0)\*\*' research/*.md`). Read a MeSH or
ORDO line in such a report as unchecked, and re-run
`just validate-research-terms <report>` to replace the section.

### A CURIE printed with no label beside it is never label-compared

The label check needs a label next to the identifier. A CURIE printed bare is
resolved for existence and obsolescence, and nothing else. So `labels_checked`
against `total_terms` in the frontmatter is the line between the CURIEs that
were compared and the ones that were not. It is a coverage figure, not a
quality score.

Identifier lists ("Key identifiers:", "Identifiers:") are where a report most
often prints the disease's own MONDO term, and they print it bare. The CURIE
that matters most is therefore the one least often checked.

The worked example is the OpenScientist report on autosomal dominant
hypocalcemia 1
(`research/Autosomal_Dominant_Hypocalcemia_1-deep-research-openscientist.md`).
It gives `MONDO:0008833` twice as the disease's identifier, both times in an
identifier list. `MONDO:0008833` is renal-hepatic-pancreatic dysplasia 1, an
unrelated ciliopathy; the entry binds `MONDO:0011013`. The report's frontmatter
says `total_terms: 28`, `verified: 26`, `labels_checked: 7`, and its one
mislabelled term is a CL term. The wrong MONDO term is not mentioned. The
curator caught it by anchoring on the stub rather than the report.

`just dr-mondo-audit` checks this one case across the whole of `research/`. It
compares every MONDO CURIE a report names against the entry's `disease_term`
(or the stub's `mondo_id`) and lists the report when a cited label shares no
content word with the expected one. It is offline: labels come from
`cache/mondo/terms.csv`, so a CURIE that nothing in the KB has bound is reported
as `UNCACHED` rather than compared. The ADH1 report is one of those today,
because `MONDO:0008833` has no cache row. It is report-only, because a report
can legitimately name a differential diagnosis or a comorbidity. See
[#9949](https://github.com/monarch-initiative/dismech/issues/9949); the
per-report version of the same check is
[#9729](https://github.com/monarch-initiative/dismech/issues/9729).

## Turning it off, and the flags

The flags live in one place, the `dr_term_validation` variable in
`project.justfile`:

```
dr_term_validation := "--ontology-config conf/dr_ontologies.yaml --term-cache-dir terms_cache"
```

To skip it — quick iteration, or no network:

```bash
just dr_term_validation='' research-disorder falcon Marfan_Syndrome
```

Validation runs **after** the report is written to disk, so a network failure
during it costs you the validation results, never the report. Since
deep-research-client 0.2.16 the report records the failure: its
`term_validation:` block reads `status: failed` with the error and
`needs_review: true`, and the run exits 3. Recover with
`just validate-research-terms <the report that was written>`. The recipe
prints that command, with the path the report was placed at, whenever the
report has no `term_validation:` block or one that reads `status: failed`.

Other options `deep-research-client` accepts (pass them through the recipe's
trailing `*args`, or override `dr_term_validation`):

| Flag | Effect |
|---|---|
| `--term-adapter TEXT` | OAK adapter to resolve through. Default `ols:`; `sqlite:obo:` downloads each ontology once and answers locally. |
| `--term-oak-config PATH` | Per-prefix adapter map. Ignored when `--ontology-config` is given, which already says how each ontology is looked up. |
| `--term-offline` | Resolve only from the label cache; uncached terms are reported as unverifiable. |
| `--term-max-terms N` | Stop after N terms. The report records `truncated: true`. |
| `--ontology-config PATH` | Ontologies to ask for and check, with an adapter each (`conf/dr_ontologies.yaml` by default). Implies `--validate-terms`. |
| `--term-skip-prefix PREFIX` | Report a prefix as unverifiable instead of resolving it. Repeatable. With the ontology config, prefer listing the prefix with `""`. |
| `--no-term-labels` | Existence checking only. Turns off the check that catches most real errors, so rarely worth it. |
| `--fail-on-unresolved` | Exit non-zero on an unresolved or mislabelled term. For pipelines, not interactive runs. |

The check is deliberately **not** gated by default. A bad CURIE in a provider
artifact is information, not a reason to discard a 20-minute run.

## Checking a report that already exists

Every report generated before 0.2.11 — effectively all of `research/` — can be
checked after the fact:

```bash
just validate-research-terms research/Marfan_Syndrome-deep-research-falcon.md
```

This rewrites the report in place, replacing any previous `## Term Validation`
section, so it is safe to re-run. Resolved labels are cached in `terms_cache/`,
so a second pass over the same report is offline and instant
(`just validate-research-terms <report> --offline` never touches the network).

**One report at a time, as you come to curate it.** The recipe accepts a glob,
but pointing it at the whole tree rewrites ~1400 committed files and re-resolves
tens of thousands of terms for reports nobody is reading today.

**The same asymmetry `validate-research-reference` has:** on a report that
predates term validation, the retro-fit path adds the markdown section but
**not** a `term_validation:` frontmatter block. Upstream only *refreshes* a
frontmatter summary that is already there, so that a tool asked to check terms
never reformats a file's frontmatter. On a legacy report, read the section at
the bottom.

For a non-destructive look, or JSON for tooling:

```bash
scripts/run_deep_research_client.sh validate-terms research/Foo-deep-research-falcon.md
scripts/run_deep_research_client.sh validate-terms research/Foo.md --json /tmp/terms.json
```

## The label cache

Resolved labels land in `terms_cache/`, which is **gitignored** and in the same
per-prefix `curie,label,retrieved_at` format as the committed `cache/` CSVs.

They are kept apart on purpose. `cache/<prefix>/terms.csv` is committed so that
KB term validation is deterministic offline, and its rows correspond to terms
actually bound in `kb/`. A provider's suggestion list is a different thing:
pointing research runs at `cache/` would add committed-cache churn for terms
nobody curated, arriving through a path no reviewer is looking at.

Because the format is identical, a curator who wants the pre-warm can opt in for
a run:

```bash
just dr_term_validation='--ontology-config conf/dr_ontologies.yaml --term-cache-dir cache' \
    research-disorder falcon Marfan_Syndrome
```

Review the resulting `cache/` diff before committing it, and run
`just normalize-cache` and `just check-term-cache-integrity` as you would for any
other cache change.

## Also in 0.2.11

Two other changes arrived in the same release.

**Provider fallback** (`--fallback`) lets a run hand off to another provider when
the chosen one has no credentials or credit, and records which provider actually
produced the report. It is wired in as an opt-in, with an alignment step that
renames a report that fell back to the provider named in its own frontmatter —
otherwise a `claude_code` report would keep the `-falcon.md` name that
`scripts/deep_research_coverage.py` reads coverage out of. See
[`docs/deep-research-provider-fallback.md`](deep-research-provider-fallback.md).

**Auth and billing failures are now non-retryable, and "available" means
reachable.** Nothing in this repo reads provider availability programmatically —
no workflow shells out to `research-providers` — so this changes what you see
when you run it by hand and how quickly a run with a missing key gives up,
and needs no change here.

## Related

- [`docs/deep-research-reference-validation.md`](deep-research-reference-validation.md)
  — the citation-side counterpart, wired the same way.
- `just preflight-dr` — the Named Entity Confusion check, which asks a question
  this one cannot.
- `.claude/skills/dismech-terms` — how to choose and validate a binding once you
  are putting it in a `kb/` entry.
