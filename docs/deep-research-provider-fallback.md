# Deep-Research Provider Fallback

A brief asks for falcon. No `EDISON_API_KEY` is set, the run fails, and the
curator substitutes `claude_code` by hand and writes a paragraph about it into
the history record. At least six committed history records say exactly that:

> DEEP-RESEARCH PROVIDER SUBSTITUTION. The brief specified falcon, but falcon is
> unavailable in this environment […] so the claude_code provider was
> substituted.

`deep-research-client` 0.2.11 can do that handoff itself, and record which
provider produced the report. This page covers how to ask for it and what the
repository does afterwards so the substitution stays visible in the data rather
than in prose.

## Asking for a fallback

```bash
# let the client choose who takes over
just dr_fallback='--fallback' research-disorder falcon Marfan_Syndrome

# name the order yourself
just dr_fallback='--fallback-provider openai --fallback-provider perplexity' \
    research-disorder falcon Marfan_Syndrome
```

A fallback is taken only when the provider cannot do the work at all — missing
or rejected credentials, no credit, spent quota. Since 0.2.11 those failures are
classified as non-retryable, so a run with a missing key gives up and hands over
instead of retrying its way through the timeout. Since 0.2.16 that includes a
spent Claude Code usage limit (`You've hit your limit · resets 8pm`,
`5-hour limit reached`): `claude_code` reports it as a quota error with its reset
time, so a `--fallback` run hands over instead of failing.

`scripts/run_deep_research_client.sh providers --check` tells you beforehand
which providers can run. Since 0.2.16 a provider that passes its probe is
reported as `OK (capacity unverified)` rather than `OK`: the credential is
accepted, but the probe cannot see the remaining credit or quota, so the run can
still stop for lack of it.

## Why it is off by default

`dr_fallback` is empty unless you set it, and that is a judgement rather than
caution.

`just research-missing-provider falcon` skips a disorder only when the **falcon**
report already exists. With fallback always on and no `EDISON_API_KEY`, a sweep
over 50 disorders would produce 50 `claude_code` reports, and the next sweep
would produce 50 more: falcon never becomes present, so nothing is ever skipped.
The queue would never drain and the reports would pile up.

Turning it on for a single run you are watching is the case it is built for.

## Who takes over

With a bare `--fallback`, the client tries the other providers in the order it
registers them, skipping any that are not available and any that do not write
real reports (the mock provider). As of 0.2.19 that order is:

openai, falcon, asta, perplexity, openrouter, consensus, openscientist,
cyberian, biomni, tooluniverse, claude_code, antigravity, rss_agent, toxindex

so on a machine with only the local CLI providers, `claude_code` is chosen
before `antigravity`. `rss_agent` registers only when its local checkout is
configured, and `toxindex` only when `TOXINDEX_API_KEY` is set, so on most
machines the list ends at `antigravity`, as it did in 0.2.14.

**`toxindex` can be chosen by a bare `--fallback` from 0.2.18.** Until 0.2.17
it was a stub that was never available. It is now a working provider that
registers whenever `TOXINDEX_API_KEY` is set, and the client does not exclude
it from automatic fallback. But it is a search engine, not a deep-research
agent: it returns ranked documents and matched passages for a short query and
writes no synthesis. A disorder recipe that falls back to it would place a
passage list, searched with the disorder prompt condensed to 160 characters,
under the entry's name. On a machine where the key is set, name the order with
`--fallback-provider` rather than using a bare `--fallback`. Use ToxIndex
through `just research-disorder toxindex <Slug>`, which sends it a one-line
template, instead (see the
`initiate-new-disorder-creation` skill).

**`openrouter` can be chosen by a bare `--fallback` from 0.2.19.** It is a new
provider that sends the question to any model OpenRouter serves, by default
`perplexity/sonar-deep-research`, and it sits right after `perplexity` in the
order. It registers only when `OPENROUTER_API_KEY` is set. No workflow in this
repository sets that key, so scheduled runs are unaffected. On a machine that
has it, a bare `--fallback` reaches it after `openai`, `falcon`, `asta` and
`perplexity`, whichever of those are available, and what it then runs is the
same Sonar model `perplexity` runs. Its request is one streamed call held open for
the whole run. The async-job transport that `scripts/run_deep_research_client.sh`
installs for `perplexity` (dismech#9357) does not apply to it, so behind a proxy
that drops idle connections it can fail the way `perplexity` used to. No recipe
here names `openrouter`, and no report from it is committed yet.

`claude_managed` (Claude Managed Agents, new in 0.2.15) is **never** chosen by a
bare `--fallback`, even though it registers whenever `ANTHROPIC_API_KEY` is set,
which it is in this repository's agent workflows. The client marks it as too
costly to stand in for another provider (`automatic_fallback = False`); name it
with `--provider` or `--fallback-provider` to use it. The `deeper_med` stub is
registered but never available, so it is never chosen either. Biomni stays out of the list unless `DISMECH_ENABLE_BIOMNI=1`
is set. Name the order with `--fallback-provider` when it matters which one runs.

`unsloth` (Unsloth Studio, new in 0.2.17) is also **never** chosen by a bare
`--fallback`, for a different reason: it runs whichever local model Studio has
loaded, often a small one, and the client will not quietly replace a hosted
provider's report with that model's (`automatic_fallback = False`). It registers
only when `UNSLOTH_API_KEY` is set. Name it with `--fallback-provider unsloth`
to use it as a fallback.

## A run must name its provider (0.2.18)

From 0.2.18 the client picks a provider for you only inside an active Claude
Code session (`CLAUDECODE=1` or `CLAUDE_CODE_ENTRYPOINT` set), and then only
`claude_code`. Anywhere else, a `research` call with no `--provider` (and no
`--fallback-provider`) stops with an error listing the available providers,
where earlier releases ran the first configured one. Every `just research-*`
recipe already names its provider (`cborg` passes `--use-cborg`, which counts),
so this changes nothing for the recipes; it matters only for a direct
`scripts/run_deep_research_client.sh research ...` call.

A small local model may not fit the full research prompt. The full template is
about 6,400 tokens before any source is read, and Studio has served models in
8,192 tokens; such a run plans and fetches, then fails with "Local model never
started producing output". `research-disorder` sends the full template to every
provider (Asta gets its own bare-topic template) unless the `dr_template`
setting names another: `short` for a template of about 800 tokens, `full`, or a
path to a template file.

```bash
just dr_template=short research-disorder unsloth Sarcoidosis
DISMECH_RESEARCH_TEMPLATE=short just research-disorder unsloth Sarcoidosis
```

Use it only when the endpoint or model limits prompt or context size.

## An unsuccessful answer is not a fallback

From 0.2.14, `claude_code` and `antigravity` mark a run unsuccessful when the
agent answered from memory without retrieving anything, declined the task, or
wrote a line beginning `**Incomplete report:**`. Such a run is not handed to
another provider, because the provider did run; it just did not produce a
report. The client still writes the output, so the recipe still places it in
`research/`, but:

- the command exits with code 4, which the recipe passes through;
- the report's frontmatter carries `answer_status: unsuccessful` and its first
  line is a warning saying it is not a finished report;
- the result is not cached, so re-running asks the provider again.

`unsloth` does not apply this check. A Studio run that fails, is cancelled, or
finishes without a report raises an error instead, and no report is written, so
there is nothing to place or delete.

Do not commit such a file as an entry's deep-research report. Delete it, with
its `.citations.md` sidecar and any `_artifacts/` directory, and re-run or run
another provider. Do not edit `answer_status` away: it is the provider's record
of what happened. The repository reads the field in four places:

| Where | What it does with an unsuccessful run |
|---|---|
| `just check-unsuccessful-research` (in `just qc`, and an ungated CI step) | fails while one is anywhere under `research/` |
| `just research-status` / `research-missing-provider` | does not count it for its provider; lists it in the `unsuccessful_reports` column, so the missing-provider sweep runs that provider again, and labels a run that exits 4 `UNSUCCESSFUL` |
| `just qc-deep-research` | leaves it, and its citations sidecar, out of provider coverage |
| `just preflight-dr` | refuses it with exit code 2 before any lookup: there is no report to vet |

## What the repository does afterwards

The provider is in the filename — `<Disorder>-deep-research-<provider>.md` — and
`scripts/deep_research_coverage.py` reads it back out of there. A fallback that
left the name alone would leave a `claude_code` report called `-falcon.md`, and
`just research-status` would then report falcon coverage that does not exist.

So every research recipe has the client write into a **staging directory**
(`tmp/research-staging/run.XXXXXX/`, which git ignores) and then runs one
placement step that moves the run's output into `research/`:

```
uv run python scripts/align_research_provider.py "$staged_file" \
    --requested "$provider" --into research
```

On a report that fell back, it names the report for the provider that wrote it:

| | |
|---|---|
| the report | `Foo-deep-research-falcon.md` → `Foo-deep-research-claude_code.md` |
| its citations sidecar | `…falcon.md.citations.md` → `…claude_code.md.citations.md` |
| its artifacts directory | `Foo-deep-research-falcon_artifacts/` → `…claude_code_artifacts/` |

and rewrites the report's links to that directory, in the body and in the
frontmatter `artifacts:` block, so nothing is left pointing at a path that no
longer exists.

The step is wired into `research-disorder`, `research-datasets`,
`research-module`, `research-comorbidity`, `research-surrogacy` and
`research-disorder-cyberian-codex`; the hypothesis path in
`scripts/hypothesis_deep_research.py` aligns in place instead (see below). Tests
(`test_every_research_recipe_aligns_the_provider_after_running`,
`test_no_research_recipe_lets_the_client_write_into_research`) keep it that way.

## A run never replaces an existing report

If the name the report should carry is already in use — by an earlier report,
its citations sidecar, or its `_artifacts/` directory — the new report is placed
**beside** it with the run date appended, and the existing files are not
touched:

| Already in `research/` | New run | Placed as |
|---|---|---|
| `Foo-deep-research-falcon.md` | falcon succeeds | `Foo-deep-research-falcon-2026-10-08.md` |
| `Foo-deep-research-falcon.md` | falcon fails, claude_code answers | `Foo-deep-research-claude_code.md` |
| `…-falcon.md` and `…-claude_code.md` | falcon fails, claude_code answers | `Foo-deep-research-claude_code-2026-10-08.md` |
| the above plus `…-claude_code-2026-10-08.md` | a second run the same day | `…-claude_code-2026-10-08-2.md` |

The citations sidecar and artifacts directory take the same dated stem, and the
artifact links are rewritten to match. `scripts/deep_research_coverage.py`
strips the `-YYYY-MM-DD[-N]` suffix when it reads the provider back out of the
name, so a dated report still counts as that provider's. The renderer takes the
provider from the frontmatter and lists every report.

**Why this exists (#12700).** The client used to write straight onto
`research/<Disorder>-deep-research-<provider>.md`. Re-running a provider for a
disorder that already had its report therefore overwrote the committed report
before anything else ran, and on a fallback the alignment step then renamed the
overwritten file — together with the *previous* run's `_artifacts/`, which it
found beside the report by name — onto the fallback provider's name. The
committed falcon report vanished and its artifacts were re-attributed to
claude_code. This was caught by eye on `RPE65-Related_Retinopathy` (PR #12699).

If placement fails, nothing in `research/` changes; the run's output stays in
its staging directory and the error names it, so a paid run is never lost.

## The trigger is `fell_back`, not a name mismatch

This is the part worth knowing before changing any of it. A filename slug that
differs from the frontmatter `provider` is **normal** and does not mean a
fallback happened:

- `just research-disorder edison Foo` writes `-edison.md` for a report whose
  provider is `falcon` — `edison` is an alias.
- `just research-disorder-cyberian-codex Foo` writes `-cyberian-codex.md` for a
  run whose provider is `cyberian` with an `agent_type` parameter.

Renaming whenever the name disagreed with the frontmatter would rewrite both of
those. The alignment step keys on `fell_back: true`, which upstream sets only
when a provider other than the first choice produced the report — exactly the
case where the filename is a lie.

## What a fallback leaves in the report

`fell_back`, `requested_provider` and `provider_attempts` appear in the
frontmatter **only** when a fallback was taken; their presence is the finding.
`provider` always names whoever produced the report.

```yaml
provider: claude_code
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
- provider: claude_code
  succeeded: true
```

Upstream withholds the provider's raw error text from `provider_attempts`, so
the record says that falcon did not run, not why. If the reason matters, it is
in the run's own output.

**This replaces the hand-written history paragraph.** Record the substitution by
letting the report carry it; a history record can then say what was curated
instead of re-explaining which key was missing.

## When alignment refuses

It exits non-zero and moves nothing, in these cases:

- **The source is committed content this run did not write.** In-place
  alignment (the hypothesis path, or calling the script without `--into`)
  refuses to move a report, citations sidecar or `_artifacts/` directory that
  git tracks and that nothing has modified since the last commit: it cannot be
  the output of the run that just finished. The case that matters is an
  `_artifacts/` directory left by an earlier provider beside a report the new
  run rewrote — moving it would attach one provider's artifacts to another's
  report (#12700). Restore or remove the stale file deliberately, then re-run
  the alignment.
- **The destination is taken** (in-place alignment only; placement with `--into`
  dates the name instead). A `claude_code` report for that disorder already
  exists. Both files stay on disk; decide which to keep rather than letting one
  overwrite the other.
- **The requested slug is not in the filename.** There is then no way to tell
  which part of the name is the provider, and guessing is worse than stopping.
- **The report records a fallback but names no provider.** Nothing to rename it
  to.

A failure here is loud on purpose: the file on disk is a report by one provider
carrying another's name, which is the defect the step exists to prevent.

## Related

- [`docs/deep-research-reference-validation.md`](deep-research-reference-validation.md)
- [`docs/deep-research-term-validation.md`](deep-research-term-validation.md)
- `just research-status` — the coverage table this keeps honest.
