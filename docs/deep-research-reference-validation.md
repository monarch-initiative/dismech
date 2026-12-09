# Deep-Research Reference Validation

## How we use deep research

Deep-research reports seed curation with candidate mechanisms, publications, and
ontology terms. They do not undergo the same validation as the main records and
may contain errors. Before promoting a claim into a main record, curators must
independently check its sources, exact evidence quotes, and ontology bindings.
A report passing identifier checks does not establish that its claims are true
or that its citations support them.

The Deep Research section on disorder pages includes expandable evaluations and
curation notes when available: record-level `notes` and `review_notes` that
explicitly mention deep research, similarly identified curation-history entries,
and links to separate [cross-provider assessments](research-synthesis.md).
These notes preserve the curator's wording and may include broader curation
context; their presence is not a validation badge for the report. Absence of
displayed notes does not mean a report has passed review.

## Report citation checks

Deep-research (DR) providers routinely emit identifiers that look plausible and
do not resolve, and quotes attributed to papers that do not contain them. Until
`deep-research-client` 0.2.9 the only way to find out was to curate first and
check later: pull each PMID out of the report by hand, `just fetch-reference`
it, paste a snippet into a `kb/` entry, and discover the problem when
`just validate-disorders` finally ran — by which point the entry had been built
around a source that does not exist.

Since 0.2.9 the check happens where the report is made. Every research recipe in
`project.justfile` now resolves the report's citations as part of generating it,
and writes the answer into the report.

## What gets checked

`deep-research-client[validation]` delegates to `linkml-reference-validator` —
the same library behind `just fetch-reference` and `just validate-kb-references` —
so the rules are the ones dismech already uses. Same library, different
question: `validate-kb-references` asks whether the snippets *inside a KB
entry* appear in the papers they cite, while the check described here asks
whether a *report's* citations exist and its quotes hold up. (The
deep-research-client subcommand doing the latter is itself called
`validate-references`, which is why the dismech recipe carries `kb` in its
name — issue #8841.)

Because this path both reads and writes `references_cache/`, the recipes invoke
it through `scripts/run_deep_research_client.sh`, which applies dismech's Biomni
opt-in policy before provider discovery.

The cache repairs that wrapper used to apply are now upstream in
`linkml-reference-validator`. The one worth knowing about is the issue #7697
delimiter-aware frontmatter read: without it, a cached record whose frontmatter
contains a literal `---` is truncated on read and reported as a **false
unresolved reference**, and the guidance below tells you
not to cite unresolved references. Do not call `deep-research-client` directly
for anything that validates; go through the wrapper or the recipes.

The wrapper also keeps Biomni out of provider discovery and automatic fallback
unless `DISMECH_ENABLE_BIOMNI=1` is set. This positive opt-in is required even
when the Biomni package and an underlying model credential are installed.

- **Every PMID and DOI in the report body and citation list** is resolved
  against PubMed, Crossref and DataCite. An identifier that returns nothing is
  reported as unresolved (a possible confabulation).
- **Quotes attributed to a reference** are checked against the text of that
  reference.
- **Topical relevance of each resolved reference** (since 0.2.10). The report's
  own most characteristic vocabulary is extracted — term frequency weighted by
  how many sections a term appears across, with the echoed prompt and duplicate
  lines removed first — and each reference's already-fetched record (title,
  journal, MeSH terms, abstract) is scored against it. `>= 0.35` is `ON_TOPIC`,
  `<= 0.08` is `OFF_TOPIC`, and anything between, or a record with too little
  metadata to judge, is uncertain and reported as neither. The thresholds were
  fixed empirically upstream against real report/bibliography pairs.

The verdict is **asymmetric on purpose**, and it is worth knowing which way. A
high score is good evidence a reference belongs; a low score only counts as
evidence when there was an abstract it could have matched in. A record that
resolved to a title and a MeSH list and nothing else is never called off topic,
however little it shares — convicting on controlled vocabulary alone would flag
papers that are squarely on topic. So `off_topic: 0` does not mean "every
citation was weighed and cleared"; part of it is "some had nothing to convict
on." `relevance_assessed` minus `on_topic` minus `off_topic` is the size of that
undecided remainder.

The relevance check **costs nothing extra** — no additional lookups, since it
reads records the existence check already fetched. It is on by default; disable
it with `--validation-no-relevance` on a research run, or
`--no-check-relevance` on the client's `validate-references` subcommand.

An off-topic flag is **a clue, not a verdict.** The reference resolved, so it is
not a fabrication; it simply shares almost none of the report's vocabulary. A
paper can be genuinely relevant in a way its title and abstract do not spell
out. Correspondingly, off-topic references do **not** count as confabulations
and do **not** trip `--fail-on-unresolved` — they set `needs_review` instead, so
they cannot fail a build but also cannot be missed by someone reading a
reassuring `confabulation_rate`.

Lookups are cached into `references_cache/`, the same directory the KB
validators read. A reference checked at report time does not need re-fetching
when it is later cited from a `kb/` entry.

**A research run does not rewrite committed cache files.** Both paths pass
deep-research-client's trust flag (0.2.16 and later): `--validation-trust-cache`
on the research recipes and `--trust-cache` on `just validate-research-reference`.
A reference already in `references_cache/` is read exactly as committed; only a
reference not yet cached is fetched and written, as a new file to commit with the
report. Before this, a run that cited a cached reference with no extractor stamp
re-fetched it and rewrote its frontmatter (dismech#9963,
deep-research-client#122), the problem `trust_cached_entries` in
`conf/reference_validator_config.yaml` had already fixed for the KB validators.
A tracked `references_cache/` file modified after a research run is therefore a
bug to report, not a change to commit.

### Dataset and computation boundary

Reference validation is intentionally literature-focused. It does not establish
that a dataset accession exists, that the dataset is about the right disease, or
that a provider downloaded or analyzed it. Dataset identifiers skipped by the
reference resolver are not thereby validated.

For a provider report or hypothesis assessment, verify supported accessions
separately:

```bash
just verify-datasets --accession geo:GSE197406
```

Then inspect the repository metadata for disease/entity identity, organism,
tissue, cohort, assay, and comparison relevance. The resolver answers "does this
record exist?", not "is it the correct input?" A real gene-only or sibling-
disease record can pass accession verification and still be unsuitable.

Nor does citation validation prove that a reported computation ran. Preserve an
input -> method/software/parameters -> code/environment -> output chain in the
provider artifacts and structured hypothesis assessment. Distinguish a source
that was cited but not accessed, a scoped search with no result, and data that
were actually accessed. An accessed source or negative search needs a committed
query response, input manifest, or search log; prose alone is not an auditable
access record. Distinguish a successful analysis from a partial, failed,
skipped, or prose-only reported run. See
[Hypothesis Report Assessments and Reconciliation](hypothesis-report-assessments.md).

## Where to read the results

### In the report's frontmatter

A report generated with validation carries a machine-readable summary at the
top:

```yaml
---
provider: claude_code
citation_count: 24
reference_validation:
  total_references: 24
  verified: 22
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.083
  quotes_checked: 9
  quotes_valid: 8
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:26543210
  quotes_not_checkable: 2
  relevance_assessed: 22
  on_topic: 19
  off_topic: 1
  off_topic_references:
  - PMID:28123456
  unresolved_references:
  - PMID:99999999
  - PMID:31234567
  needs_review: true
---
```

`confabulation_rate` is computed over the references a lookup actually answered
about (`verified + not_found`); `unverifiable` ones — skipped prefixes, or
identifier types with no resolver — are excluded, because nothing was learned
about them. **Read `unresolved_references` before anything else**: those are the
identifiers not to build on.

Several of these keys only appear when there is something to say. The
`quotes_*`/`unsupported_quote_references` keys need at least one quote to have
been checked; `off_topic`/`off_topic_references` appear only when something was
flagged, so a report with `relevance_assessed` and `on_topic` but no `off_topic`
is a clean relevance pass. `relevance_assessed` + `on_topic` are absent entirely
if relevance checking was disabled.

Note that the two failure lists never overlap: a quote attributed to a reference
that did not resolve is not *contradicted* by its source, it simply has no source
to check against, so it is counted under `quotes_not_checkable` rather than
`quotes_unsupported`. `unsupported_quote_references` therefore only ever names
references that *did* resolve. The example above shows both — one quote checked
against a real paper and not found in it, and two quotes stranded on the two
unresolved identifiers. `quotes_checked` counts only the ones there was something
to check against, so the example's eleven quoted claims appear as `9` plus a
separate `quotes_not_checkable: 2`, not as a total of eleven.

**`needs_review: true` is the one flag to grep for.** It is set whenever any
identifier failed to resolve, *or* any quote failed to match, *or* any reference
looks off topic — deliberately wider than `confabulation_rate`, which measures
the resolution of *cited* identifiers and nothing else. A report whose every
identifier resolved but whose quotes did not match still reports
`confabulation_rate: 0.0`; that is how a CHILD-syndrome report with six
mismatched quotes was once read as clean. Treat `needs_review` as "go and look",
not as a failure.

**An identifier written in the report's prose is not a cited reference, so
`confabulation_rate` never sees it.** The key-identifiers table at the top of a
report is entirely such identifiers. The MRD30 report gave `HGNC:29316` for
ZMYND11 with `confabulation_rate: 0.0`; `HGNC:29316` is ZSWIM6 (#9845).
`just preflight-dr` checks HGNC identifiers in the prose: one written beside the
intended gene must be the identifier MONDO records for it, and one written beside
any other gene symbol must be that gene's own HGNC identifier. Either mismatch
gives `WARN` and names the gene the identifier really belongs to. It checks only
`HGNC:` identifiers, and only those with a gene symbol on the same line. A
symbol HGNC lists only as a previous symbol (`GBA1`, while the OBO build still
says `GBA`) cannot be compared and is skipped, so no finding for such a gene is
not a clean result.

**The key is written only when it is true, so its absence is not always an
all-clear.** Nine committed reports meet a trigger in their own block and still
omit the key: four with mismatched quotes and five with unresolved identifiers
(#11794). All nine were written by validator 0.2.1, which set the key correctly
on 211 other reports, so the version alone does not explain it. No report
written by a 0.3.0 release candidate omits it so far (23 flagged, none missing).
Upstream decides whether to write the key, and these reports are not
hand-edited. Instead:

- `just dr-validation-census --needs-review` checks each report against the
  triggers directly (`not_found`, `unresolved_references`, `quotes_valid` below
  `quotes_checked` or `quotes_unsupported`, `off_topic` or
  `off_topic_references`) and lists the reports that meet one but omit the key
  under their own heading. The summary prints the count as
  `trigger met, key absent`, and `--format tsv` adds `needs_review_missing` and
  `review_triggers` columns.
- `tests/test_dr_reference_validation_census.py` pins the nine known cases. A
  newly committed report that omits the key fails it, and so does a known case
  once it has been regenerated with the key, so the list can only shrink or be
  extended on purpose.

The undecided relevance band (assessed, neither on nor off topic) is not a
trigger, for the reason given in the relevance section earlier on this page: a
reference nobody ruled on has not been ruled off topic.

### In the report body

A `## Reference Validation` section is appended at the end:

```markdown
## Reference Validation

Checked with `linkml-reference-validator` 0.2.1.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| References weighed for topical relevance | 22 |
| On topic | 19 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup
that failed for transport reasons is indistinguishable from one that failed
because the record does not exist, so spot-check before acting on them:

- `PMID:99999999` (1 mention) - Could not fetch reference

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they
resolve to share almost none of this report's vocabulary. That is a clue and not
a verdict - a paper can be relevant in ways its title and abstract do not spell
out - so read them before deciding:

- `PMID:28123456` (1 mention) - Some unrelated-looking paper title
  - shared terms: none

Weighed against this report's own most characteristic terms: `abcc9`, `sur2`, ...
```

That last caveat is the honest one and worth keeping in mind: a network failure
and a fabricated identifier look identical from here. Treat "unresolved" as
"check this by hand", not as proof of fabrication.

### Across the whole tree

The per-report blocks add up. `just dr-validation-census` walks every
`*-deep-research-*.md` under `research/` (including the `modules/` and
`surrogacy/` subdirectories the module and surrogacy recipes write to), sums the frontmatter counters, and prints
totals plus a per-provider table — offline, from what is already on disk:

```bash
just dr-validation-census                  # totals + per-provider table
just dr-validation-census --format tsv     # one row per report
just dr-validation-census --needs-review   # the reports flagged for a look
```

It distinguishes reports validated at generation time (frontmatter block)
from those whose validation failed before producing results (a block reading
`status: failed`, written since deep-research-client 0.2.16, listed on their own
by `--needs-review`), from retro-fitted ones (body section only, whose counters
are not machine-readable) and from the unvalidated majority. Rates come from the sums;
a key a report omits counts as zero. The same blind spots as the per-report
block apply — it cannot see NEC, misattribution, or the snippet later pasted
into `kb/`.

## Generating a validated report

Nothing to remember — it is on by default in every research recipe:

```bash
just research-disorder falcon Marfan_Syndrome
just research-module falcon fibrotic_response
just research-comorbidity openai com_Foo__Bar
```

The report is written to disk **before** validation runs, so a network failure
during validation costs you the validation results, never the report. Since
deep-research-client 0.2.16 the failure is recorded in the report itself: its
`reference_validation:` block reads `status: failed` with the error and
`needs_review: true`, and the run exits 3. Re-run validation alone with
`just validate-research-reference <report>`; do not re-run the provider.
The recipe prints that command at the end of the run, with the path the report
was placed at, whenever the report has no `reference_validation:` block or one that
reads `status: failed` (#18772). The client's own failure section names the
temporary staging path instead, which no longer exists once the report is in
`research/`.
`just dr-validation-census` counts such reports as
`validation failed`, apart from the validated ones.

That preservation behavior is not permission for weak fallback. If a provider's
scientific tools, data lake, or dataset access fail, retain the report but make
the failure and any literature/model-knowledge fallback explicit. Do not present
the fallback as a completed computational analysis.

To skip it — quick iteration, or no network:

```bash
just dr_validation='--no-validate-references' research-disorder falcon Marfan_Syndrome
```

Since deep-research-client 0.2.15 the client validates references by default,
so emptying the variable (`dr_validation=''`) no longer skips anything: it
only drops `--validation-cache-dir`, and the run then validates into the
client's own `~/.deep_research_cache/references` instead of `references_cache/`.
Pass `--no-validate-references` to turn it off. Term validation is still
opt-in, so `dr_term_validation=''` does still skip it.

The flags live in one place, the `dr_validation` variable in `project.justfile`:

```
dr_validation := "--validate-references --validation-cache-dir references_cache --validation-trust-cache"
```

Other options `deep-research-client` accepts, if you need them for a one-off
(pass them through the recipe's trailing `*args`, or override `dr_validation`):

| Flag | Effect |
|---|---|
| `--validation-full-text` | Fetch full text as well as abstracts. ~23x slower; much better quote checking. |
| `--validation-max-references N` | Stop after N references. The report records `truncated: true`. |
| `--validation-skip-prefix DOI` | Report a prefix as unverifiable instead of resolving it. The largest saving after caching. |
| `--validation-rate-limit-delay S` | Seconds between lookups (default 0.5). Lowering it risks rate-limit errors being reported as unresolved references. |
| `--validation-no-relevance` | Turn off the topical-relevance check. It is free and on by default, so there is rarely a reason to. |
| `--fail-on-unresolved` | Exit non-zero when anything failed to resolve *or* any quote is unsupported. Off-topic references are excluded on purpose. For pipelines, not interactive runs. |

(On the client's standalone `validate-references` subcommand the relevance switch is
spelled `--no-check-relevance`.)

## Checking a report that already exists

Reports generated before 0.2.9 — the bulk of `research/` — can be checked after
the fact:

```bash
just validate-research-reference research/Marfan_Syndrome-deep-research-falcon.md
```

This rewrites each report in place, replacing any previous
`## Reference Validation` section, so it is safe to re-run.

**One report at a time, as you come to curate it** — that is the intended use.
The recipe accepts a glob, but pointing it at the whole tree rewrites ~1400
committed files and re-resolves tens of thousands of references against PubMed
for reports nobody is reading today. A report earns its validation section when
someone is about to build an entry on it.

**One asymmetry to know about:** the retro-fit path adds the markdown section
but **not** a `reference_validation:` frontmatter block. Upstream only *refreshes*
a frontmatter summary that is already there, deliberately — so that a tool asked
to check citations never reformats a file's frontmatter. On a legacy report,
read the section at the bottom; the frontmatter will not mention validation.

For a non-destructive look, or JSON for tooling, call the underlying command:

```bash
scripts/run_deep_research_client.sh validate-references research/Foo-deep-research-falcon.md
scripts/run_deep_research_client.sh validate-references research/Foo.md --json /tmp/report.json
```

## What this does **not** replace

A clean counts table is not permission to skip the evidence SOP. Four distinct
things stay exactly as they were:

**1. KB snippet validation.** This checks the *report's* citations. It says
nothing about the snippet you later paste into `kb/disorders/*.yaml` — that is a
different quote, in a different file, and it still needs
`just count-verified-snippets` in the curation loop and `just validate-disorders`
before the PR. A report can pass validation completely and still be the source of
a mis-transcribed snippet.

**2. Named Entity Confusion.** A report about the *wrong disease* cites real
papers and quotes them correctly, so every counter here comes back green. **The
0.2.10 relevance check does not help here either, and it is worth being precise
about why:** relevance is scored against *the report's own* characteristic
vocabulary. If the report is about the wrong disease, so is its vocabulary, and
its wrong-disease citations score as perfectly on topic. The two checks look for
different things — relevance catches one stray citation in an otherwise sound
report; `preflight-dr` catches a report that is internally consistent and about
the wrong entity. Passing one says nothing about the other. The MONDO
gene/OMIM/synonym preflight is unchanged and still mandatory:

```bash
just preflight-dr research/My_Disease-deep-research-falcon.md MONDO:XXXXXXX
```

See CLAUDE.md §2b.

`just research-disorder` now lowers the odds of this before the run starts: the
disease prompt names the causal gene(s), OMIM entry and exact synonyms, so a
serial-number name such as "spermatogenic failure 26" is no longer left for the
provider to guess (issue #14907). These come from MONDO: the local build when
it is on disk, and OLS otherwise (#15436). Where MONDO records nothing, or
cannot be read at all (which the recipe logs), they fall back to the curation
stub's `genes:` block or the entry's own causative gene and synonyms, and read
"not recorded" when none of those has one. The preflight is still required
afterwards.

**3. Misattribution.** A real, resolvable paper cited for a claim it does not
make survives an existence check untouched. Quote checking catches some of this
where the report actually quotes its source, but a report that *paraphrases* a
paper into a claim the paper never made is not detectable here (issue #7791).

**4. Dataset and analysis provenance.** A report can cite a real GEO accession
without accessing it, or report a numerical result without preserving code or
outputs. Reference validation does not detect either problem. Verify accessions
and relevance separately, inventory the provider's data sources and analyses,
and downgrade any computation that lacks an auditable input-to-output chain.

The one-line version: this closes the "does the citation exist" gap and part of
the "does the quote appear in it" gap, at report time instead of hours later. It
does not close "is it about the right disease", "does it say what the report
claims", or "did the provider actually run the reported analysis".

## Related

- CLAUDE.md §2a (DR outputs need extra verification) and §2b (Named Entity
  Confusion)
- [Hypothesis Report Assessments and Reconciliation](hypothesis-report-assessments.md)
- [Quality Control & Compliance](quality-control.md)
- Issue #8432 (this integration), #8685 (the 0.2.10 relevance check),
  #4525 (recording hallucinated DR citation IDs), #7791 (misattribution the
  snippet layer cannot catch)
