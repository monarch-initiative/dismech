---
name: initiate-new-disorder-creation
description: >
  Skill for initiating new disorder YAML files in the dismech knowledge base.
  Use this skill when the user asks to create a new disorder entry. Also useful
  for enhancing existing entries.
---

# Initiate New Disorder Creation Skill

## Overview

Guide the creation of new disorder YAML files in the dismech knowledge base. This skill
emphasizes a **research-first approach** to ensure scientific accuracy and prevent
AI hallucinations by requiring deep research queries before file creation.

## When to Use

- User asks to create a new disorder/disease entry
- User names a disorder that doesn't exist in `kb/disorders/`

This skill can also be consulted for ongoing curation of existing disorders.

## Workflow

### Step 1: Select Disorder Name and Run Duplicate Preflight

Choose the clinically preferred name for the disorder, use title case (e.g. `Foo Bar Syndrome`).
Follow the `entry-naming` skill: the name must be no broader than the entry, and a
single-gene Mendelian entry takes an established `<GENE>-Related <Phenotype>` name where
one exists. A stub's `label` is the MONDO label; treat it as one candidate, not the
answer, and keep it in `synonyms` if you choose a different name.
For file names, spaces will. be replaced by underscores, and characters such as apostrophes removed.

Before creating a new disorder file, check all three duplicate surfaces:

1. **Most recent knowledgebase**: fetch `origin/main` and search the current
   upstream disorder YAMLs by MONDO ID, preferred label, and important synonyms.
2. **All pull requests**: search open, closed, and merged PRs for the same ID
   and names.
3. **All issues**: search open and closed issues for the same ID and names.

Use specific identifiers first, then human-readable labels and synonyms:

```bash
git fetch origin main

# Knowledgebase on the latest origin/main, not just the local working tree.
git grep -n -i -e "<MONDO_ID>" -e "<preferred disorder name>" origin/main -- kb/disorders || true
git grep -n -i -e "<important synonym>" origin/main -- kb/disorders || true

# PRs and issues across all states.
gh pr list --repo monarch-initiative/dismech --state all \
  --search "\"<MONDO_ID>\" OR \"<preferred disorder name>\"" \
  --json number,title,state,url,headRefName --limit 100
gh issue list --repo monarch-initiative/dismech --state all \
  --search "\"<MONDO_ID>\" OR \"<preferred disorder name>\"" \
  --json number,title,state,url,labels --limit 100
```

Repeat the PR and issue searches for important synonyms if the first search is
empty. If the disorder already exists in the knowledgebase, edit the existing
file instead of creating a new one. If an open PR or issue already covers the
same disorder, continue there rather than starting duplicate work. If a closed
PR or issue appears relevant, inspect it before deciding whether new curation is
still needed.

### Step 2a: Setup git worktree

The preferred mode of working is to use git worktrees, unless the user has expressed
a preference not to do this in advance.

### Step 2b: Create initial YAML file

Create an initial yaml file using the underscore form of the disease, e.g.

kb/disorders/Foo_Bar.yaml:
```yaml
name: Foo Bar
creation_date: "2025-06-12T20:16:27Z"
category: Complex
disease_term:
  term:
    id: MONDO:nnnnnnn
    label: foo bar  ## mondo name will follow OBO case conventions
parents:
  <yaml list of strings>
has_subtypes:
  <optional yaml list of Subtype objects>
pathophysiology:
  <yaml list of Pathophysiology objects>
phenotypes:
  <yaml list of Phenotype objects>
biochemical:
  <optional yaml list of Biochemical objects>
genetic:
  <optional yaml list of Genetic objects>
environmental:
  <optional yaml list of Environmental objects>
treatments:
  <optional yaml list of Treatment objects>
datasets:
```

`creation_date` must be an ISO 8601/RFC 3339 datetime string. When editing an
existing file, preserve `creation_date`. Do not add `updated_date`: the field is
deprecated, git history is the authoritative change log, and entries that still
carry it may keep it until a bulk cleanup (see CLAUDE.md and the schema's
`updated_date` description).

The objects must follow the LinkML schema in src/dismech/schema.

It can be validated with `just validate kb/disorders/Foo_Bar.yaml`

This first pass should use textbook knowledge about the disease: you will later refine this.

### Step 3: Perform Deep Research (REQUIRED)

Execute at least one deep research query. Always do this via the `just` command, do
not perform your own deep research.

Depending on user preference, use one or more of the following commands

- `just research-disorder asta DISORDER_NAME`
- `just research-disorder perplexity DISORDER_NAME`
- `just research-disorder falcon DISORDER_NAME`
- `just research-disorder openai DISORDER_NAME`
- `just research-disorder cyberian DISORDER_NAME`
- `just research-disorder openscientist DISORDER_NAME`
- `just research-disorder claude_code DISORDER_NAME`
- `just research-disorder antigravity DISORDER_NAME`
- `just research-disorder unsloth DISORDER_NAME` (local model; see below)

Use the filesystem-friendly name here.

For an entry about a chemical exposure, a ToxIndex document search can be run
**as well**, with `just research-disorder toxindex DISORDER_NAME` (see
*ToxIndex* below). It is a document search, not a deep-research report, and
does not count as this step.

Every recipe names its provider. If you call
`scripts/run_deep_research_client.sh research` directly, pass `--provider`:
since `deep-research-client` 0.2.18 the client picks a provider for you only
inside a Claude Code session, and then only `claude_code`. Elsewhere it stops
with an error listing the available providers.

**If the provider you were asked to use is unavailable**, do not substitute one
by hand and write a paragraph about it into the history record — six committed
records already do that, and the substitution is invisible to every query. Ask
for a fallback and let the run record it:

```bash
just dr_fallback='--fallback' research-disorder falcon DISORDER_NAME
```

The report is then renamed to whoever actually produced it, and carries
`fell_back`, `requested_provider` and `provider_attempts` in its frontmatter. Say
in the history record which report you used; the report says who wrote it. See
[`docs/deep-research-provider-fallback.md`](../../../docs/deep-research-provider-fallback.md).

`claude_code` needs **no separate API key**. It wraps the local `claude` CLI as
a subprocess (`claude --print --output-format json`), reusing the Claude Code
credential that is already present — `CLAUDE_CODE_OAUTH_TOKEN` is exported in
both `dragon-ai.yml` and `curation-scanner.yml`, so it works in CI with no new
secret. The provider **auto-enables whenever `claude` is on PATH** (disable it
with `DISABLE_CLAUDE_CODE_PROVIDER=true`). For security it restricts the
subprocess to read-only research tools (`WebSearch`, `WebFetch`) — no
filesystem mutations from the research prompt. It captures run provenance (the
model used, cost, turn count, web-search count) in a `run_metadata` field and
forces the report inline rather than deferring to a background workflow
artifact. This makes it the natural default when you are already inside a Claude
Code agentic session and just want a web-grounded report without standing up
extra credentials. Requires `deep-research-client >= 0.2.7`.

**Exit code 4 means the run did not produce a report.** Since
`deep-research-client` 0.2.14, `claude_code` (and `antigravity`) mark a run
unsuccessful when the agent answered from memory without retrieving anything,
declined the task, or wrote a line beginning `**Incomplete report:**`. The
output is still placed in `research/` so a paid run is not lost, but the
command exits 4, the report's frontmatter says `answer_status: unsuccessful`,
and its first line is a warning. Do not commit such a file as the entry's
deep-research report and do not take evidence from it: delete it (with its
`.citations.md` sidecar) and re-run, or use another provider.
`just check-unsuccessful-research` fails while one is in `research/`, and
`just preflight-dr` refuses it. An unsuccessful answer is not a missing
credential, so `--fallback` does not hand it to another provider. (`unsloth`
does not apply this check: a Studio run that fails or finishes without a report
raises an error, and no report is written.)

`antigravity` drives Google's local Antigravity CLI (`agy`) the same way
`claude_code` drives `claude`. It needs no API key: authenticate once by
running `agy` interactively. It registers whenever `agy` is on PATH (opt out
with `DISABLE_ANTIGRAVITY_PROVIDER=true`), runs in `agy`'s default
`request-review` permission mode, which skips file writes and shell commands,
and is allowed 30 minutes per run. It is not installed in CI. Requires
`deep-research-client >= 0.2.14`. Before 0.2.15, a run started from a
directory holding agent-instruction files (this repository's root, with its
`CLAUDE.md`) could come back as an empty report; 0.2.15 fixes that
(deep-research-client#113), so no empty-directory workaround is needed.

`unsloth` runs deep research on a **local, open model** through
[Unsloth Studio](https://unsloth.ai)'s own Deep Research feature: the model
Studio has loaded plans, searches the web, reads pages, and writes a report
whose links point at the pages it collected. Requires
`deep-research-client >= 0.2.17` and a running Studio:

1. Start Unsloth Studio and load a chat model in it.
2. Create an API key in Studio's settings.
3. `export UNSLOTH_API_KEY=<key>` in your shell (`just` reads
   `config.public.mk`, not `.env`), and `export UNSLOTH_BASE_URL=<url>` if
   Studio is not at the default `http://127.0.0.1:8888`, for example when
   Studio runs on Windows and dismech in WSL.
4. Check it with `scripts/run_deep_research_client.sh providers --check`, which
   says whether Studio is running, whether the key is accepted, and which model
   is loaded.

The provider registers only when `UNSLOTH_API_KEY` is set, so it is never
available in CI, and a bare `--fallback` never chooses it (name it with
`--fallback-provider unsloth`). Useful parameters: `--param llm=<Studio model
ID>` refuses to run unless that model is the loaded one; `--param max_steps=N`
(default 12) and `--param max_sources=N` (default 40) bound the searches and
pages; `--param keep_thread=true` keeps the run's chat thread in Studio to read
afterwards. A run is cancelled in Studio after `--timeout` (default 1800 s) so
it stops using the GPU.

Read an `unsloth` report with its model in mind. The frontmatter `model` is
Studio's ID for the model that wrote it, and `run_metadata` records
`interface: Unsloth Studio`, Studio's release, the `unsloth` version, the
quantization, and how many pages were collected and cited. Its citations are
**web pages**, not a PubMed bibliography, so a report with few or no PMIDs is
not thereby truncated, and reference validation has fewer identifiers to check.
Upstream has tested one model so far, `unsloth/gemma-4-E4B-it-qat-GGUF` (a
small one), on Studio v0.1.924-beta; other local chat models are untried. The
provider drives the routes Studio's own interface uses, which are not a
documented public API, so a Studio update can break it until the client
catches up. (Upstream also describes using a Studio model as the LLM behind
the `tooluniverse` provider, through Studio's OpenAI-compatible `/v1`
endpoint. dismech does not install the `tooluniverse` extra, so that route is
not available here.)

`falcon` requires `EDISON_API_KEY` **or** `FUTUREHOUSE_API_KEY` to be exported
in the environment — both names refer to the same key and are accepted
interchangeably by `deep-research-client`.  The provider was originally named
"FutureHouse Falcon" and later rebranded as "Edison Scientific"; the `falcon`
provider slug in `just research-disorder` is unchanged.  Since
`deep-research-client` 0.2.14 the Edison client libraries are an optional
`edison` extra; dismech's dev dependencies request it, so `just install` covers
it, but a hand-built environment without it reports falcon as not installed
even with the key set.  Use whichever key name
your environment/secrets manager provides; if you have `FUTUREHOUSE_API_KEY`
that is sufficient.  Edison is a large-scale literature agent that performs
deep bibliographic research.  `falcon` runs may take 20 minutes or longer.
In addition to the narrative report, Edison runs frequently produce **artifacts**
— structured tables, figures, or supplementary documents — that summarise key
findings in machine-readable form.  When `EDISON_API_KEY` is set, artifact
retrieval happens automatically at the end of `just research-disorder falcon …`.
Artifacts are written to a sub-directory alongside the report:

    research/DISORDER_NAME-deep-research-falcon_artifacts/

The report's YAML frontmatter records the `trajectory_id` used to retrieve them
and lists each artifact under the `artifacts` key.  An `## Artifacts` section
is inserted into the report body for any image artifacts so they render in
Markdown viewers.  If artifact retrieval was skipped (e.g. `EDISON_API_KEY` was
not set at the time), you can run it later with:

    just fetch-research-artifacts <trajectory_id> research/DISORDER_NAME-deep-research-falcon.md

`asta` requires `ASTA_API_KEY` to be exported in the environment. Asta behaves
more like a literature search agent than a full narrative deep-research agent:
its outputs are primarily lists of relevant papers, usually with summaries,
evidence snippets, and relevance scores. The `just research-disorder asta ...`
command automatically uses an Asta-specific template tailored for this output
style.

`openscientist` requires `OPENSCIENTIST_API_KEY` to be exported in the
environment. OpenScientist (https://www.openscientist.io) is an autonomous AI
research agent from Berkeley Lab that runs iterative hypothesis-driven research
using PubMed search and code execution. It produces markdown reports with PMID
citations. To set up:

1. Sign up at https://www.openscientist.io
2. Wait for admin approval (required before jobs can run)
3. Generate an API key (shown once in `name:secret` format)
4. `export OPENSCIENTIST_API_KEY="name:secret"`

OpenScientist jobs are asynchronous — the provider submits a job, then polls
until completion. Jobs are queued server-side and processed sequentially, so
wait times depend on queue depth. The API's `/report` endpoint returns PDF;
the provider automatically extracts the markdown `final_report.md` from the
`/artifacts` ZIP. The artifacts ZIP also contains provenance data (iteration
transcripts, generated plots as PNG/JSON) and agent logs.

Timing varies by provider. As a rule of thumb:

- `asta` usually completes in seconds
- `openai` and `perplexity` usually complete within a few minutes
- `falcon` may take 20 minutes or longer
- `cyberian` runtime varies with workflow complexity and can also be long-running
- `openscientist` typically takes 60–90 minutes. The research recipes wait up to two
  hours for it (the client's own default is one hour, after which it cancels the job);
  pass `--param timeout=<seconds>` to choose another limit, 7200 at most
- `claude_code` typically completes in a few minutes — it runs a single bounded
  agentic session of web searches/fetches rather than a long iterative pipeline,
  so it is usually faster than `falcon`/`openscientist` but with web-grounded
  (not exhaustive bibliographic) coverage. A representative run (Sarcoidosis,
  #4761) took ~4m50s, did 11 web searches over 13 turns, returned 24 citations,
  and cost ~$2 in Claude Code usage. The report's YAML frontmatter records this
  provenance under `run_metadata` (models used, `web_search_requests`,
  `num_turns`, `total_cost_usd`, `session_id`).
- `antigravity` is a single agentic session like `claude_code`, capped at 30
  minutes; there is no representative dismech timing yet.
- `unsloth` depends on the local model and hardware; it is capped at 30
  minutes by default and there is no representative dismech timing yet.
- `toxindex` is a search plus metadata lookups, not an agent run; the client
  rates it fast and allows 60 s per request by default. There is no
  representative dismech timing yet.

On completion, this will create a file here:

`./research/DISORDER_NAME-deep-research-PROVIDER.md`

and a separate citations file here:

`./research/DISORDER_NAME-deep-research-PROVIDER.md.citations.md`

For Edison (falcon) runs, artifacts (figures, structured tables, etc.) are also
saved in:

`./research/DISORDER_NAME-deep-research-falcon_artifacts/`

and referenced in the report's YAML frontmatter under the `artifacts` key.

For example:

- `research/Urticaria-deep-research-openai.md`
- `research/Urticaria-deep-research-openai.md.citations.md`
- `research/Urticaria-deep-research-falcon_artifacts/` *(falcon only)*

You MUST read this before progressing.

#### ToxIndex, for chemical-exposure entries

`toxindex` searches ToxIndex's index of toxicology literature (including PMC
full text), regulatory opinions and agency bulletins
([ToxIndex](https://toxindex.com/), from Insilica). It is a search engine, not
a deep-research agent. It returns ranked documents with the passages that
matched, and writes no synthesis. Use it only for an entry where a chemical
exposure is part of the disease (a poisoning, a drug or chemical toxicity, an
occupational or environmental exposure in `environmental:`). Run it **in addition to** a deep-research report from the
list above, never instead of one. Requires `deep-research-client >= 0.2.18` and
`TOXINDEX_API_KEY` exported in your shell. The key is not set in CI, so the
provider is never available there.

```bash
just research-disorder toxindex Arsenic_Poisoning
just research-disorder toxindex Arsenic_Poisoning --param limit=50
```

- **Its own template, like `asta`.** The recipe sends
  `templates/disease_pathophysiology_research_toxindex.md`, which is one line:
  `<disease name> pathophysiology`. The search needs every word of its query
  to match, works best with about 2-15 words, and condenses a longer prompt to
  at most 160 characters, so the full disorder template would become a query
  about the template's own instructions rather than the disease. For the same
  reason the recipe runs ToxIndex **without** the ontology-term section that
  term validation adds to the prompt: the search folded that section into its
  query and returned one off-topic document where the bare query returned a
  dozen on-topic ones. A search result names no ontology terms to check, so
  nothing is lost. Reference validation still runs.
- **What a run looks like.** `Arsenic_Poisoning` (2026-12-09) took about 20
  seconds and returned 15 documents for `Arsenic Poisoning pathophysiology`,
  all about arsenic: five papers with a PMID, four more with only a DOI, and
  six ATSDR site health consultations and assessments.
- **Optional, and only with a key.** Without `TOXINDEX_API_KEY` (always the case
  in CI) skip it: do not substitute another provider, and no note is needed.
  Do not set `dr_fallback` for a ToxIndex run: a fallback provider would
  receive the one-line template and its output would be placed as the entry's
  deep-research report.
- **Parameters.** `--param limit=N` (default 20, maximum 100) sets how many
  documents come back. `--param bricks=...` restricts the search to named
  document collections ("bricks"); the provider's own examples are `lit-pmc` and
  `sccs-opinions`. Leave it off to search every collection your key is licensed
  for.
- **Where it lands.** `research/<Slug>-deep-research-toxindex.md`, placed
  like any other report (a second run gets the run date appended). `just
  research-status` counts it as a provider for the entry, but it is not the
  entry's required deep-research report.
- **Reading it.** Each hit carries its collection, its document id and a
  SHA-256 of the document. A PMID, PMCID, DOI or agency URL is shown where the
  index holds one. A hit with only collection and SHA-256 provenance cannot be
  cited. A file with few PMIDs is not truncated; that is what this source
  looks like.
- **Every hit is a lead.** For a hit with a PMID or DOI, cite the paper the
  normal way: `just fetch-reference`, and an exact snippet from the
  `references_cache/` file, not from the ToxIndex passage. A regulatory opinion,
  agency bulletin or test guideline is not an evidence reference (design
  decisions §6e). Read it, then cite the primary literature it relies on.
- **Sage.** ToxIndex also has a conversational agent, Sage. The client cannot
  submit a question to it (`--model sage` raises an error), but a conversation
  finished in the ToxIndex web app can be saved with
  `scripts/run_deep_research_client.sh toxindex-conversation <id> --output
  <file>`. Its citations are ToxIndex tool-call ids, not PMIDs or DOIs, so it
  too is a lead.
- **Fallback.** With the key set, a bare `--fallback` can choose `toxindex`,
  and a disorder recipe would then place a passage list under the entry's
  name. Where the key is set, name the order with `--fallback-provider`
  instead (see
  [`docs/deep-research-provider-fallback.md`](../../../docs/deep-research-provider-fallback.md)).

#### Provider parameters (`--param`)

Every research recipe passes its trailing arguments to the client, so
`--param key=value` works on all of them
(`just research-disorder falcon X --param max_tokens=12000`).
`scripts/run_deep_research_client.sh providers --show-params` lists each
provider's parameters. Since `deep-research-client` 0.2.18, a parameter that
takes a list (`allowed_domains`, `search_domain_filter`, `add_dirs`,
`allowed_tools`, `bricks`, and others) can be written three ways, all meaning
the same thing:

```bash
--param bricks=lit-pmc,sccs-opinions
--param 'bricks=["lit-pmc", "sccs-opinions"]'    # JSON: use when a value contains a comma
--param bricks=lit-pmc --param bricks=sccs-opinions
```

An empty value (`--param bricks=`) means "not set" for a parameter whose
default is not set (so `bricks=` searches every collection), and an empty list
otherwise. The `artifact_*` list parameters still take only the comma form.
The client's cache now treats the three spellings as one, so after upgrading
from 0.2.17 a cached run that had passed a list parameter as a string runs once
more instead of being answered from the cache.

### Step 3a: Read the report's validation results (REQUIRED)

#### Reference validation

Every `just research-*` recipe now resolves the report's citations as part of
generating it (`deep-research-client >= 0.2.10`, backed by the same
`linkml-reference-validator` the KB validators use). **The answer is already in
the report — read it before you cite anything from that report.**

Two places to look:

1. **The frontmatter** carries a machine-readable summary:

   ```yaml
   reference_validation:
     total_references: 24
     verified: 22
     not_found: 2
     confabulation_rate: 0.083
     quotes_checked: 9
     quotes_valid: 8
     relevance_assessed: 22
     on_topic: 19
     off_topic: 1
     off_topic_references:
     - PMID:28123456
     unresolved_references:
     - PMID:99999999
     needs_review: true
   ```

2. **A `## Reference Validation` section** at the end of the body, with a counts
   table, an `### Unresolved references` list naming each failing identifier, and
   a `### References that may not be about this subject` list.

**What to do with it:**

- **A block reading `status: failed` has no results.** Since
  deep-research-client 0.2.16, a validator that stopped (usually a network
  failure) is recorded as `status: failed`, an `error`, and `needs_review: true`
  in place of the counts. Nothing was checked. Re-run validation alone with
  `just validate-research-reference <report>` (or
  `just validate-research-terms <report>` for a failed `term_validation:`);
  do not re-run the provider.
- **Read `needs_review` first.** It is set when any identifier failed to
  resolve, *or* any quote failed to match, *or* any reference looks off topic.
  Do **not** read `confabulation_rate` as the whole-report signal — it measures
  identifier resolution and nothing else, so a report whose every PMID exists but
  whose quotes do not match still reports `0.0`.
- **An absent `needs_review` is not an all-clear on its own.** The key is written
  only when true, and nine committed reports omit it although their own block
  meets a trigger (`Bone_Giant_Cell_Tumor` has `quotes_valid: 0` of
  `quotes_checked: 4`; #11794). When the key is absent, check the triggers
  yourself: `not_found`, `unresolved_references`, `quotes_valid` against
  `quotes_checked`, and `off_topic`. `just dr-validation-census --needs-review`
  lists every report that meets a trigger, with or without the key.
- Anything under `unresolved_references` — **do not cite it.** Either find a
  different source for the claim or drop the claim. Do not "verify it yourself"
  by fetching it again and moving on if it happens to work the second time
  without saying so; if you do re-check one, say in the history record which
  identifiers you re-checked and what you found.
- A high `confabulation_rate` (say, above ~0.1) is a signal about the whole
  report's *identifiers*, not just the listed ones. Treat the rest of it with
  extra suspicion and prefer claims you can independently anchor. A low one
  clears nothing else.
- `quotes_valid` < `quotes_checked` means the report attributed a quote to a
  paper that does not contain it. Read which one before reusing any quoted
  material from that report.
- Anything under `off_topic_references` resolved, so it is not a fabrication —
  it just shares almost none of the report's vocabulary. That is **evidence, not
  a verdict**: read the paper before citing or dropping it, since a paper can be
  relevant in ways its title and abstract do not spell out. Note also that
  `off_topic: 0` is not "all cleared" — a record with no abstract can never be
  called off topic, so some references are simply undecided.

**Reports generated before this existed** (most of `research/`) have no
validation section. Add one:

```bash
just validate-research-reference research/DISORDER_NAME-deep-research-PROVIDER.md
```

That rewrites the report in place with a `## Reference Validation` section (it
does **not** add a frontmatter summary — on a retro-fitted report, read the
section at the bottom). Re-running is safe.

**This does not replace anything downstream.** It checks the *report's*
citations. The snippet you paste into the KB entry is a different quote in a
different file and still needs the normal checks (Step 4 onwards), and none of
it catches Named Entity Confusion — run `just preflight-dr` as usual. **The
relevance check is not a substitute for that**: references are scored against
*the report's own* vocabulary, so a report built around the wrong disease has
wrong-disease vocabulary too and scores all of its wrong-disease citations as
on topic. Term validation cannot see it either, because a wrong-disease
report's identifiers are correct *for the disease it is actually about*. So a
clean validation table does not tell you the report is about your disease.
The first openscientist report for CMD2H (GET3/ASNA1) was about CMD2D
(RPL3L). It mentioned RPL3L 44 times and GET3 never, yet it came back with
19/19 references resolved and 0 off topic. One failed quote match was the only
warning ([#10495](https://github.com/monarch-initiative/dismech/issues/10495)).
Run `just preflight-dr`; do not assume it would pass because the table is
clean. See
[`docs/deep-research-reference-validation.md`](../../../docs/deep-research-reference-validation.md).

#### Term validation

The same recipes also resolve every **ontology CURIE** the report suggests
(`deep-research-client >= 0.2.11`, backed by the same `linkml-term-validator`
`just validate-terms` runs). This is a separate check from the one above, and it
catches a different failure: the CMTX report in
[#9729](https://github.com/monarch-initiative/dismech/issues/9729) had 26/26
citations verified and still offered `MONDO:0010674` — Hunter syndrome — as the
Charcot-Marie-Tooth X-linked term.

Two places to look, as before: a `term_validation:` frontmatter block and a
`## Term Validation` section at the end of the body.

**What to do with it:**

- **Never bind a CURIE listed under `unresolved_terms`.** It does not exist. Find
  the right term with the `dismech-terms` skill instead.
- **Read `needs_review`, not `confabulation_rate`.** The rate measures identifier
  resolution only, so a report whose every CURIE resolves but whose labels name
  different terms still shows `0.0`.
- **`mislabelled_terms` is where the wrong bindings surface.** Each entry gives
  the report's name and the ontology's. Some are harmless paraphrase ("distal
  weakness" for `HP:0002460`, *Distal muscle weakness*). Look for the ones where
  the ontology label names a **different disease, or a different term in the
  same ontology** — a sibling, a parent, a near-miss. The second kind is easy to
  skim past: the CMTX report writes "areflexia" beside `HP:0001265`, which HPO
  calls *Hyporeflexia* (*Areflexia* is `HP:0001284`), and those are clinically
  distinct.
- `unresolvable_prefixes` means nothing was checked for that prefix — not that
  anything is wrong. `HGNC` is skipped by default; verify gene CURIEs the usual
  way.
- A clean section is **not** permission to copy terms across. Term validation
  says a CURIE exists and is named consistently; it does not say the term is the
  right one for your claim. Step 5 is unchanged.

Reports generated before this existed have no term section. Add one:

```bash
just validate-research-terms research/DISORDER_NAME-deep-research-PROVIDER.md
```

Like the reference retro-fit, this adds the markdown section but not a
frontmatter summary, and re-running is safe. See
[`docs/deep-research-term-validation.md`](../../../docs/deep-research-term-validation.md).

### Step 3b: GeneReviews Baseline (REQUIRED when applicable)

GeneReviews (https://www.ncbi.nlm.nih.gov/books/NBK1116/) is the authoritative
expert-curated clinical reference for Mendelian disorders. Before curating
phenotypes, you MUST check whether a GeneReviews article exists for the disease.
If one exists, it is the mandatory phenotype baseline — not just a convenient
source. The step has three outcomes, not two: a chapter that carries clinical
characteristics (items 2–6), a chapter that exists but carries none (item 7),
and no chapter (item 8).

> **Scope:** This step applies primarily to **Mendelian (single-gene) disorders**.
> For complex, multifactorial, infectious, or cancer entries where GeneReviews
> coverage is unlikely, skip directly to Step 4 — the PubMed search below will
> confirm either way.

#### 1. Check for a GeneReviews chapter

Once the YAML carries its `name`, `synonyms` and `disease_term`, run the offline
check against the committed Bookshelf index (`--online` adds a live PubMed
title search when you have network, for chapters newer than the snapshot):

```bash
just check-genereviews --online kb/disorders/<Entry>.yaml
```

`UNTAGGED_CHAPTER` or `CITED_UNTAGGED` on the `GeneReviews` line names the
chapter (PMID and title); `TAGGED_RETIRED` means the only chapter you tagged is
one GeneReviews has retired, so look for a current chapter that covers the
disease before relying on it; `TAGGED_OVERVIEW` means every current chapter you
tagged caches as a statement of purpose (`[purpose statement only]`), so item 7
applies; `CANDIDATE_CHAPTER` lists partial title matches and
chapters scoped to one of the entry's causal genes (`GENE_SCOPED`) for you to
read; `NO_CHAPTER` means none names the disease. If the report adds
`note: entry has no synonyms`, the check matched only the name and
`disease_term`, so its `NO_CHAPTER` proves nothing yet: chapters are often
titled by a synonym (#12075). Add the synonyms and re-run before writing that
no chapter exists. If the disease has no synonyms anywhere, write
`synonyms: []` to record that. The reviewer runs the
same check, so its verdict is what the review will see. The `StatPearls` line
is informational — a StatPearls chapter may be cited for orientation but is
never the baseline (see `docs/genereviews-baseline-check.md`).

Ask from **both sides**: the disease name *and* the causal gene. GeneReviews
often scopes a chapter to a gene's whole spectrum, so a name search misses it:
SED Maroteaux type is covered by *Autosomal Dominant TRPV4-Related Disorders*,
which no search for the disease name finds (#9694). The check does this
offline once the entry's `genetic:` block names the gene: such a chapter is
listed as a `GENE_SCOPED` candidate, and `--online` also searches each causal
gene's symbol in chapter titles and abstracts, which is the only way to reach
an overview that names the gene in its abstract alone (SURF1 → *Nuclear
Gene-Encoded Leigh Syndrome Spectrum Overview*).

Before the file exists, put both questions to PubMed directly. The `[book]`
field selects GeneReviews chapters exactly; "GeneReviews" is the book's title,
never a chapter's, so the old `GeneReviews[TI]` form returned zero for every
disease:

```bash
for q in '"<DISEASE_NAME>"[TI]' '<GENE_SYMBOL>[TIAB]'; do
  curl -sG "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi" \
    --data-urlencode "db=pubmed" --data-urlencode "retmode=json" \
    --data-urlencode "term=${q} AND genereviews[book] NOT retired[TI]"
done
# then read every hit's title before deciding anything:
curl -sG "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi" \
  --data-urlencode "db=pubmed" --data-urlencode "retmode=json" \
  --data-urlencode "id=<PMIDs>"
```

- **A non-zero count is a candidate list, not a verdict.** Read the titles and
  judge whether the chapter's scope covers this disease. Searching
  `congenital disorders of glycosylation` returns chapters for *other* CDG
  genes (*NGLY1-Related Congenital Disorder of Deglycosylation* among them),
  none of which covers ALG3-CDG. Both false negatives and false positives
  happen.
- **`NOT retired[TI]` drops withdrawn chapters.** 68 of the ~960 are titled
  `… – RETIRED CHAPTER, FOR HISTORICAL REFERENCE ONLY` and must not be used as
  a baseline: the only `ALG3` hit is a retired CDG overview. Do not write
  `NOT "RETIRED CHAPTER"[TI]` instead. PubMed's title index does not hold that
  phrase, so it returns a `warninglist` and excludes nothing.
- **`GeneReviews[All Fields]` is a cross-check only.** It over-retrieves:
  `"Marfan syndrome" GeneReviews[All Fields]` returns 3, against 2 with
  `genereviews[book]`, the extra being a journal paper that cites GeneReviews.

#### 2. If a PMID is found, fetch and cache it

```bash
just fetch-reference PMID:XXXXXXXX
```

#### 3. Tag it in the top-level `references:` block

```yaml
references:
  - reference: PMID:XXXXXXXX
    title: "<GeneReviews article title>"
    tags:
      - GeneReviews
```

You can also run `just tag-references` after adding the PMID to inline
evidence items — the script detects GeneReviews PMIDs from the cached
abstract and writes the top-level tag automatically.

#### 4. Cross-reference Clinical Characteristics against your YAML

- Read the cached abstract at `references_cache/PMID_XXXXXXXX.md`
- Identify every phenotype, anomaly, and comorbidity listed in the
  Clinical Characteristics section of the abstract
- Compare against your YAML `phenotypes:` section
- Any GeneReviews-documented phenotype **absent** from your YAML must
  either be added (with an HPO term and evidence item quoting the
  GeneReviews abstract) or explicitly explained as out of scope

> **Note:** The cached abstract captures only the structured PubMed abstract,
> which is a condensed summary of the full GeneReviews chapter. The full
> *Clinical Characteristics* section in the chapter body often lists additional
> phenotypes not in the abstract. Cross-reference the deep-research artifact
> (from Step 3) for comprehensive coverage — treat the abstract as the minimum
> baseline, not the ceiling. That is for a disease- or gene-specific chapter.
> An *Overview*-format chapter's abstract carries no clinical characteristics
> at all, so there is no minimum to work from: see item 7.

#### 5. Capture drug-safety warnings

GeneReviews often has an *Agents/Circumstances to Avoid* section.
If the abstract mentions any, add a note in the relevant treatment entry's
`description:` and include a GeneReviews evidence item quoting it exactly.

#### 6. Frequency mapping — prose → FrequencyEnum

GeneReviews uses narrative frequency language. Map to the enum as follows:

| GeneReviews phrase | FrequencyEnum | HPO range |
|---|---|---|
| "virtually all", "most individuals", ">80%" | `VERY_FREQUENT` | 80–100% |
| "many", "majority", "common", "~50%–79%", ">30%" | `FREQUENT` | 30–79% |
| "some", "occasional", "uncommon", "~5%–29%" | `OCCASIONAL` | 5–29% |
| "rare", "few", "<5%", "infrequently reported" | `VERY_RARE` | 1–4% |
| "isolated reports", "single case" | (omit frequency) | <1% |

When frequency is ambiguous, **omit `frequency:`** rather than guessing.

#### 7. A chapter that is not a baseline: Overview-format and retired chapters

**A GeneReviews chapter in the *Overview* format is not a phenotype
baseline.** Its PubMed abstract, which is all `references_cache/` holds, is the
chapter's statement of purpose ("The purpose of this overview is to: 1..
Describe the clinical characteristics of …") and lists no clinical
characteristics, so item 4 has nothing to cross-reference and nothing to
quote. This is what PubMed publishes for the format, so re-fetching does not
change it. The format is not always in the title: *Primary Ciliary Dyskinesia*
and *Joubert Syndrome* are written as overviews too.

You do not have to read the file to find out. `just fetch-reference` prints a
`WARNING: PMID:… is a GeneReviews chapter in the Overview format` line, and
`just check-genereviews` marks the row `[purpose statement only]` and reports
`TAGGED_OVERVIEW` when every current chapter you tagged is one (#11848).

When that happens:

- Still tag the chapter `GeneReviews` if you cite it. The tag records the
  source type, which is correct.
- Look for a disease- or gene-specific chapter first: a `GENE_SCOPED` row, or
  the `[TIAB]` gene search in item 1. If one exists, it is the baseline.
- Otherwise take the baseline from the best available cohort or review, and
  record in `notes:` that the Overview is not usable as a baseline and where
  the phenotypes came from instead.

The same applies to a chapter whose title ends `RETIRED CHAPTER, FOR
HISTORICAL REFERENCE ONLY` (`TAGGED_RETIRED`; the fetch prints a retired-chapter
warning too). A retired chapter may still carry a structured abstract and be
the fullest description of its disease, so read it before setting it aside;
but look for a current chapter first, and say in `notes:` why you kept it.

#### 8. No GeneReviews article? Document it

If no GeneReviews article exists for the disease, proceed to Step 4
without this baseline. No action needed — the absence itself is not a
problem. A one-line `notes:` sentence recording it is still worth writing,
and the reviewer's `just check-genereviews` run is what verifies it.

---

### Step 4: Enhance YAML file with evidence for assestions

Use the results of deep research to enhance the yaml file, providing evidence for as many assertions as possible.

Find the pubmed IDs or DOIs for the papers in the deep research and retrieve these:

- `just fetch-reference PMID:nnnnnnn`
- `just fetch-reference DOI:...`

The `just fetch-reference` command can accept multiple identifiers of different types, such as:

- `just fetch-reference PMID:nnnnnnn DOI:nn.nnnn`

You can also find additional references relevant to individual assertions, on top of what is in the deep research.

#### Which citations to take

Work from the report's `.citations.md` companion file, not from whichever
identifiers happened to appear in the prose you read most closely. The report
body cites the same paper in several places and omits some of its sources from
the narrative entirely, so reading the body alone gives you an arbitrary subset.

Most reports have one; `--fallback` runs often do not. When the sidecar is
missing, sweep the body for identifiers rather than reading linearly, so the set
you work from is still the report's and not your reading path's:

```bash
grep -oE "PMIDs?:? ?[0-9]{6,9}\b" research/DISORDER-deep-research-PROVIDER.md \
  | grep -oE "[0-9]{6,9}" | sort -u
```

The pattern accepts `PMID:123`, `PMID: 123`, `PMID 123` and `PMIDs 123`,
because providers do not agree on a separator. `openscientist` report bodies
write `PMID 23023331` with a space, so a colon-only pattern returns nothing on
them, and that empty result looks exactly like a report with no PMIDs (#10979).
Its sidecar, when there is one, uses the colon form, but it is not written on
every run of the same command. So an empty result from the sidecar *or* from
this sweep is not evidence that the report has no fetchable identifiers. Check
the other one before concluding that.

Two limits. In a list such as `(PMID 29112224, 23023331)` only the first number
follows the word `PMID`, so only the first is caught; read the lines the sweep
matched for trailing numbers. And the trailing `\b` drops a digit run longer
than nine characters rather than truncating it into a plausible-looking PMID.

That covers about nine in ten sidecar-less reports. Where it returns nothing,
look for DOIs before giving up. `falcon` reports are the usual case: they cite
by author-year key (`martelli2024clinicalspectrumof`), which is not a fetchable
identifier, and the sidecar-less ones carry no PMID strings at all — but most
do carry DOI links, which are fetchable.

```bash
grep -oE "doi\.org/10\.[^ ;|,)]+" research/DISORDER-deep-research-PROVIDER.md | sort -u
```

Fetch those with `just fetch-reference DOI:<id>`. Then look each one up in
PubMed and cite the PMID in preference — a DOI-keyed item is not checked by the
gating validator, so the PMID is worth the extra lookup. Only for keys with no
DOI beside them do you have to search PubMed by author, year and title words.

Re-running the report is the last resort, not the first: a sidecar-less report
usually still names its sources, and a re-run costs a provider call for
identifiers already sitting in the file.

Let the *claims you are curating* choose the references, not a target count. Every
assertion you write needs its own citation, so the number falls out of how much of
the entry the report actually supports. If a well-covered report leaves you with
two or three references, you have almost certainly dropped claims it supported.

Two preferences that are not just taste:

- **Prefer a PMID over a DOI for the same paper.** `DOI:` is in `skip_prefixes`
  in `conf/reference_validator_config.yaml`, so a DOI-keyed evidence item is not
  snippet-checked by the gating validator — CI will not catch a bad quote there.
  Look the paper up and cite its PMID when it has one.

  When there is genuinely no PubMed record, `DOI:` is fine, but check the quote
  yourself rather than leaving it unverified. The body is cached like any other,
  and the audit tool takes a flag for exactly this:

  ```bash
  just count-verified-snippets --unskip-prefix DOI kb/disorders/YourFile.yaml
  ```

  Say in the history record that you ran it, since the PR's own CI will not.
- **Prefer the peer-reviewed version of a `PPR:` preprint** when one exists —
  for a different reason: a preprint's text can differ from the published
  paper's, so a quote taken from it may not survive. This is not a validation
  gap; `PPR:` is *not* in `skip_prefixes` and its snippets are checked normally.
  When only the preprint exists, cite it and say so in the `explanation`.
- **Prefer the primary report over the review that cites it** for a specific
  finding — a number, a cohort frequency, an experimental result. Reviews are
  the right citation for a synthesis claim ("X is the dominant mechanism"), and
  they are often the only place a pooled figure exists, in which case cite the
  review and let the snippet say it is pooled.

A citation the report listed but you could not use is worth a line in the history
record when the reason is substantive — the paper turned out to be about a
different disease, or reported a negative result the report read as positive.

Note that a validated report (Step 3a) has already fetched most of these — its
lookups are cached into the same `references_cache/` — so `just fetch-reference`
on a reference the report resolved is a cache hit and returns immediately. Run it
anyway rather than assuming; it costs nothing when the file is already there, and
it is still required for any reference you found outside the report.

#### Build the pathophysiology as a chain, not a list

The research template asks for mechanism content by *category* — molecular
pathways, cellular processes, protein dysfunction, tissue damage — so a report
comes back sorted into those buckets. That grouping is an artifact of how the
question was asked. It is not the structure the entry wants, and transcribing it
one bucket to one node produces a flat list of disconnected mechanisms.

The entry wants a causal chain. Read across the report's buckets and ask what
causes what, then connect the nodes with `downstream`:

```yaml
pathophysiology:
- name: FBN1 Haploinsufficiency
  biological_scale: MOLECULAR
  downstream:
  - target: Excess TGF-beta Signaling
    causal_link_type: DIRECT
    evidence:
    - reference: PMID:nnnnnnnn
      supports: SUPPORT
      evidence_source: MODEL_ORGANISM
      snippet: "exact quote showing this step causes the next one"
      explanation: Why this supports the edge, not merely either node.
- name: Excess TGF-beta Signaling
  biological_scale: CELLULAR
  downstream:
  - target: Medial Elastic Fiber Fragmentation
- name: Medial Elastic Fiber Fragmentation
  biological_scale: TISSUE
```

`target` is a foreign key to another node's `name` in the same file, so it must
match exactly. A node may name several downstream targets where the mechanism
genuinely branches.

The `evidence` on an edge is a **different claim** from the evidence on either
node it connects: the schema's own wording is "evidence that supports this
specific edge (not just the parent node-level claim)". Two well-cited nodes do
not establish that one causes the other, so cite the edge separately where a
source actually makes the causal claim. It is not required, and an uncited edge
the report clearly asserts is fine — but do not reach for a node's citation to
paper over an edge you cannot source.

The report usually states the causality even when its layout hides it — "leads
to", "resulting in", "consequently", or a pathway described in order within one
bucket. Where it does not, and you cannot source the link, leave the edge out
rather than inventing it: an unconnected node is honest, a fabricated edge is
not.

Two failure modes to watch for while you do this:

- **A node that would take two `biological_scale` values is bundling two
  claims.** Split it and put an edge between the halves. That tag is
  single-valued precisely so this shows up.
- **A node with no upstream and no downstream** is either the initiating lesion,
  a genuine gap, or a phenotype that wandered into the wrong section. Decide
  which before leaving it.

`just check-entity-refs kb/disorders/YourFile.yaml` verifies every `target`
resolves. It does not check that the chain is complete — only a reader can.

#### Including Images from Deep Research Artifacts

When an Edison (falcon) run produces artifacts, check whether any images in the
artifact directory directly support a specific evidence claim you are curating.
If so, include the image path in the `images` slot on the evidence item.

**CRITICAL relevance rule:** Only include an image if it **directly illustrates
the specific claim** made in that evidence item.  Do NOT include images for
general background, unrelated figures, or mere "this might be interesting"
reasons.  Every listed image must be clearly connected to the snippet or
explanation it accompanies.

To check available artifacts for a falcon report:
```bash
ls research/DISORDER_NAME-deep-research-falcon_artifacts/
```

The `images` slot is a list of paths **relative to the `research/` directory**:

```yaml
evidence:
  - reference: PMID:35533128
    supports: SUPPORT
    evidence_source: HUMAN_CLINICAL
    snippet: "Exactly quoted text from the abstract..."
    explanation: "Why this supports the claim."
    images:
      - Dimethylglycine_Dehydrogenase_Deficiency-deep-research-falcon_artifacts/figure-01.png
```

Multiple images per evidence item are allowed when each is distinctly relevant:

```yaml
evidence:
  - reference: PMID:35533128
    supports: SUPPORT
    snippet: "..."
    images:
      - MyDisorder-deep-research-falcon_artifacts/pathway-diagram.png
      - MyDisorder-deep-research-falcon_artifacts/clinical-data-table.png
```

**Do not invent image paths.** Only reference files that actually exist in the
artifact directory and have been committed to the repository.  Non-image
artifacts (e.g., `.md` tables, `.json` data) should generally not be listed
under `images`; they are already linked in the report's `## Artifacts` section.

#### Finding Additional References

Use PubMed first whenever possible. Use Semantic Scholar as a backup discovery
tool if PubMed search is not finding the paper you want.

##### Search the PubMed API

Use the NCBI E-utilities API to search PubMed directly. A typical workflow is:

1. Search for candidate papers with `esearch`
2. Inspect metadata with `esummary`
3. Retrieve the abstract text with `efetch` if needed
3. Cache the paper locally with `just fetch-reference`

Example search:

```bash
curl -sG "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi" \
  --data-urlencode "db=pubmed" \
  --data-urlencode "retmode=json" \
  --data-urlencode "term=<SEARCH_TERMS>"
```

Example summary lookup once you have one or more PMIDs:

```bash
curl -sG "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi" \
  --data-urlencode "db=pubmed" \
  --data-urlencode "retmode=json" \
  --data-urlencode "id=<PMID1>,<PMID2>"
```

Example abstract fetch:

```bash
curl -sG "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi" \
  --data-urlencode "db=pubmed" \
  --data-urlencode "id=<PMID>" \
  --data-urlencode "rettype=abstract" \
  --data-urlencode "retmode=text"
```

Once you identify the paper you want, cache it with:

```bash
just fetch-reference PMID:nnnnnnn
```

##### Search the Semantic Scholar API as a backup

If PubMed search is sparse or the deep research output only gives you a title,
DOI, or Semantic Scholar paper ID, use the Semantic Scholar API to find the
paper and recover identifiers.

Important: the Semantic Scholar search endpoint may return `429 Too
Many Requests` without an API key, even for simple queries. If you have a
Semantic Scholar API key, include it as an `x-api-key` header. If you do not,
use Semantic Scholar as a secondary/manual fallback rather than your primary
search method.

Example paper search (often requires an API key):

```bash
curl -sG "https://api.semanticscholar.org/graph/v1/paper/search" \
  -H "x-api-key: <SEMANTIC_SCHOLAR_API_KEY>" \
  --data-urlencode "query=<SEARCH_TERMS>" \
  --data-urlencode "limit=10" \
  --data-urlencode "fields=title,year,externalIds,url"
```

Example lookup by Semantic Scholar paper ID (this should work without an
API key):

```bash
curl -s "https://api.semanticscholar.org/graph/v1/paper/<S2_PAPER_ID>?fields=title,year,externalIds,url"
```

Prefer records that expose `externalIds` such as DOI, PubMed, or PMC.

##### Get a PMID and PMCID from a DOI or Semantic Scholar ID

If you have a DOI, use the PMC ID Converter API to recover PubMed/PMC IDs when
available:

```bash
curl -sG "https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/" \
  --data-urlencode "ids=<DOI>" \
  --data-urlencode "format=json" \
  --data-urlencode "tool=dismech" \
  --data-urlencode "email=<YOUR_EMAIL>"
```

This can return:

- `pmid`
- `pmcid`
- the normalized `doi`

If you start from a Semantic Scholar paper ID:

1. Query the Semantic Scholar paper endpoint and inspect `externalIds`
2. If `PubMed` is present, use that PMID directly
3. If `PMC` is present, keep the PMCID as supporting metadata
4. If only `DOI` is present, run the DOI through the PMC ID Converter API above

Then cache the article locally with whichever identifier you recovered:

```bash
just fetch-reference PMID:nnnnnnn
just fetch-reference DOI:10.xxxx/xxxxx
```

Use PMID-based references in YAML evidence whenever possible. Keep PMCID as
useful supporting metadata, but DisMech evidence validation is centered on PMID
abstracts.

Then use this to provide snippets/excerpts and explanations for assertions. For example, for a phenotype assertion:

```
phenotypes:
- name: <Phenotype Name>
  description: <Description from research>
  evidence:
  - reference: PMID:XXXXXXXX
    supports: <SUPPORT | REFUTE | NO_EVIDENCE>
    directness: <DIRECT | INDIRECT>   # optional; omit unless actually assessed
    evidence_source: <HUMAN_CLINICAL | MODEL_ORGANISM | IN_VITRO | COMPUTATIONAL>
    snippet: "<Exact quote from abstract>"
    explanation: "<Why this supports the phenotype>"
```

**IMPORTANT**: The `evidence_source` field classifies **the type of evidence in the cited publication** (human study, animal model, cell culture, computational simulation), NOT whether the curation was performed by an AI agent. Always classify based on what the paper reports, regardless of who or what is doing the curation.

The same generic `evidence` list schema is used for most types.

### Step 5: Add term objects

Add term objects using ontology term IDs; for example, for a `pathophsyiology` object, it might look like this:

The `downstream` and `biological_scale` lines below are the ones covered under
"Build the pathophysiology as a chain, not a list" in Step 4 — that section says
how to choose them; this one is only the shape.

```
pathophysiology:
- name: <Mechanism Name>
  description: >
    <Detailed mechanism description from research>
  biological_scale: MOLECULAR | CELLULAR | TISSUE | ORGANISM
  downstream:
  - target: <name of the node this one causes>
  cell_types:
  - preferred_term: <Cell Type>
    term:
      id: CL:XXXXXXX
      label: <exact CL label>
  biological_processes:
  - preferred_term: <Process Name>
    term:
      id: GO:XXXXXXX
      label: <exact GO label>
```      

Consult the LinkML schema to see what terms are appropriate for any given object type. These will be validated.

You can use OAK commands to find relevant terms.

General term search (use mondo for diseases)

```bash
uv run runoak -i sqlite:obo:mondo info "l~<disease name>"
```

starts-with queries (use hp for phenotypes)

```bash
uv run runoak -i sqlite:obo:hp info "l^<phenotype>"
```

exact:

```
uv run runoak -i sqlite:obo:cl info CL:nnnnnnn
```

relationships (up and down):

```
uv run runoak -i sqlite:obo:go relationships --direction both GO:nnnnnnn
```


### Step 6: Validation

Strict validation check (adherence to schema, term and reference checks):

```bash
just validate kb/disorders/<Disease_Name>.yaml
```

Compliance report (completeness, term and evidence coverage):

```bash
just compliance kb/disorders/<Disease_Name>.yaml
```

### Step 6b: Record a history entry

Add an append-only curation history record so provenance keeps pace with the KB
entry. CI posts an advisory warning when a KB entry changes without one. Scaffold
it with the helper (never hand-write the path, timestamp, or session id):

```bash
just new-history --kind disorder --slug <Disease_Name> \
  --event CREATE --outcome changed \
  --summary "Create: <Disease_Name>" \
  --agent-tool claude-code --model <model-id> \
  --sections phenotypes,pathophysiology,evidence,treatments \
  --details "What was curated, which deep-research provider(s) were used, and how it was validated."
```

Use `--event EDIT` when augmenting an existing entry. Then validate and stage it:

```bash
just validate-history <path-printed-by-new-history>
git add history/
```

See `docs/history.md` for the full format and event/outcome vocabularies.

### Step 7: Review

Use the `dismech-pr-review/` to do an initial round of review. Use a subagent for fresh context
(note that we haven't made the PR yet, but we want to do our own "red team" before making the actual PR

### Step 8: Make a PR

IF THE USER asks, then go ahead and make a PR on behalf of the user

### Step 9: Check reviews on the PR

Some time (~5 mins) after making the PR, a review will appear. You should prioritize in order:

1. reviews from a human/curator -- always take precedence
2. reviews from claude -- high quality but sometimes focuses on wrong thing
3. copilot -- useful for targeted line-level edits but in general lower quality

Follow these priorities but use judgment. If something doesn't sit right, ask for clarification on the PR.
Be proactive. If the review says "moderate" go ahead and fix it as you are fixing things anyway.
Ignore things that seem super-minor but if there is no cost in making a fix and you agree, do it.

Once you have made the changes:

1. **Stage ONLY disorder-relevant files** — never use `git add -A` or `git add .`:
   ```bash
   git add kb/disorders/ references_cache/ research/
   ```
   This prevents committing unrelated generated files (HTML, schema docs, cache CSVs) that cause merge conflicts.

2. **Commit and push**:
   ```bash
   git commit --no-verify -m "feat: Add <Disease Name> (<gene>) with deep research and validated evidence"
   git push
   ```

3. **Post a PR comment** summarizing what you did:
   - What was created/changed
   - Key PMIDs used
   - Validation results
   - Any issues you found but intentionally did NOT fix (with reasoning)


## File Naming Convention

Convert the disease name to a file-safe format:
- Replace spaces with underscores
- Remove special characters
- Use title case

Examples:
- "Type 2 Diabetes" → `Type_2_Diabetes.yaml`
- "Alzheimer's Disease" → `Alzheimers_Disease.yaml`
- "COVID-19" → `COVID-19.yaml`

## Minimum Required Fields

A new disorder file MUST include at minimum:

| Field | Source | Notes |
|-------|--------|-------|
| `name` | - | Human-readable disease name |
| `category` | Research | Mendelian, Complex, Infectious, etc. |
| `disease_term` | OAK lookup | MONDO term binding |
| `phenotypes` (1+) | Research | At least one phenotype with HPO term |
| `pathophysiology` (1+) | Research | At least one mechanism |
| `evidence` (1+) | Research | At least one PMID reference |

## Evidence Requirements

All evidence items MUST:
1. Use real PMIDs from the research query results
2. Have snippets that are exact quotes from abstracts
3. Include explanations linking evidence to claims
4. Set `evidence_source` based on the **publication's evidence type** (human clinical, animal model, in vitro, computational), NOT based on whether an AI agent performed the curation

**NEVER fabricate PMIDs or paraphrase snippets.**

**Evidence Source Classification**: When adding `evidence_source`, ask "What kind of study does this paper report?" not "How was this entry curated?" A computational fluid dynamics study gets `COMPUTATIONAL`, a mouse model study gets `MODEL_ORGANISM`, a human clinical trial gets `HUMAN_CLINICAL` - regardless of whether the curation was done by a human or an AI agent.

## Validation Errors and Fixes

### "Term not found in ontology"
- Re-run OAK lookup with fuzzy search: `info "l~<term>"`
- Use the exact label from the ontology

### "Snippet not found in reference"
- The quoted text must be from the PMID's abstract
- Fetch, then check against the cache: `just count-verified-snippets <file>` —
  seconds, offline, and it names each snippet it could not find
- `just validate-kb-references <file>` is the slow full check; use
  `--fix-threshold 0.80` there to auto-repair minor mismatches

### "Required field missing"
- Check the schema for required fields
- Ensure `name`, `category`, and at least one `pathophysiology` entry

## Integration with Other Skills

Use all loaded skills, including:

- Use **dismech-terms** to add additional ontology term bindings
- Use **dismech-references** to validate/repair evidence items
- Use **dismech-compliance** to check completeness and identify gaps

## Responding to PR Review Comments

When asked to address review comments on an existing PR:

1. **Read the full review carefully** — understand each issue before making changes
2. **Address ALL 🔴 CRITICAL and 🟡 IMPORTANT issues** — don't skip any
3. **For issues you disagree with**, don't silently ignore them. Post a PR comment explaining why:
   - e.g. "The reviewer flagged X as a typo, but this matches the canonical MONDO label (verified with OAK). Filed upstream issue."
4. **After pushing fixes, post a PR comment** with a table summarizing:
   - Each reviewer issue and how you addressed it
   - Any issues you intentionally did NOT fix, with reasoning
   - Validation results after fixes
5. **Use `directness: INDIRECT`** when the quote supports the claim through an inference
   step rather than stating it — `supports` stays `SUPPORT`. If the quote instead supports
   one part of the claim and contradicts another, that is two evidence items, not one
6. **If evidence doesn't support a claim, find better evidence** rather than arguing about evidence_source classification
7. **Verify ontology terms with OAK** when the reviewer questions them — don't assume

### Git discipline for review fixes

```bash
# ONLY stage disorder-relevant files
git add kb/disorders/ references_cache/ research/ history/

# NEVER do this — picks up generated files from other disorders
# git add -A
# git add .

git commit --no-verify -m "fix: Address PR review comments"
git push
```

## Anti-Hallucination Checklist

Before finalizing a new disorder file, verify:

- [ ] Deep research query was performed (document which tool)
- [ ] GeneReviews article searched for this disease
  - [ ] If found: PMID fetched, cached, and tagged `GeneReviews` in top-level `references:`
  - [ ] If found: all Clinical Characteristics phenotypes either captured in YAML or explicitly noted as out of scope
  - [ ] If found: any drug-safety warnings (Agents to Avoid) reflected in relevant treatment entries
  - [ ] If the only chapter is an Overview-format (`TAGGED_OVERVIEW`) or retired one: a specific chapter looked for, and `notes:` says where the phenotype baseline came from instead
  - [ ] If not found: no action needed
- [ ] All PMIDs exist and are for relevant papers
- [ ] All snippets are exact quotes from abstracts
- [ ] MONDO term exists and label matches exactly
- [ ] HPO terms exist and labels match exactly
- [ ] CL terms exist and labels match exactly
- [ ] GO terms exist and labels match exactly
- [ ] NCIT treatment terms (if used) exist and labels match exactly
- [ ] `just validate` passes
- [ ] `just validate-terms` passes
- [ ] `just count-verified-snippets <file>` reports N/N verified (fast, per-edit)
- [ ] `just validate-disorders <every changed file>` passes — one batched run at
      the end, the same check CI runs. Tick this only after reading its output;
      naming a check that was killed partway is what #8119 was filed about.
- [ ] History record scaffolded (`just new-history`) and `just validate-history` passes
