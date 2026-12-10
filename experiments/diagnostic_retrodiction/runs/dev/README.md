# First dev A4 gate (archived; dev is not analysed)

The files here are the dev split's A4 leakage gate (stage `a4_gate`) as run on 2026-12-09. They are kept as a
record. Dev exists to test the pipeline, and no dev result is analysed or reported as a finding.

## Two configurations in one gate

| Run | Commit | Calls | Context | Input tokens per call |
|---|---|---|---|---|
| 1 (17:38–17:41 UTC) | `8e6283e202d` | 51: 19 A4 OK; 32 failed (22 A4, 10 probe) | Full repository context: run from inside the repository, so the CLI loaded the repo's `CLAUDE.md`, an environment/MCP/skills section and 8–23 tool definitions | about 140,215 |
| 2 | `427fa9129a7` | 16, all OK: 11 A4 and 5 probe | Minimal context: empty temp directory, only the StructuredOutput tool, no MCP servers, setting files, skills, CLAUDE.md or memory (DEVIATIONS.md row 30) | 2,183–2,247 |

The commit of each call is in its `git_sha` in `provenance.jsonl`. Run 2 requested only the outputs that run 1
had not produced.

**The 32 failures of run 1 are unclassified.** Each ended with exit code 1, zero tokens and about one second.
The code at `8e6283e202d` did not keep the CLI's error text, so their cause is unknown. They began after
19 calls had used 2.66 million input tokens in 2.5 minutes, which fits a usage cap better than a rate limit,
but nothing recorded shows which. Their records have `status: error` and no `error_class`. Later code records
the class and the first error line (DEVIATIONS.md row 31).

## Which configuration each case's outputs come from

| Case | A4 runs (6) | Probe |
|---|---|---|
| C003 Alzheimer disease | 6 full-context | minimal |
| C025 limbic encephalitis | 1 full-context, 5 minimal | minimal |
| C038 late infantile neuronal ceroid lipofuscinosis | 6 full-context | minimal |
| C044 idiopathic bile acid malabsorption | 6 full-context | minimal |
| C050 severe combined immunodeficiency | 6 minimal | minimal |

## Prior-known status

`a4_gate_report.md` reports all 5 cases as prior-known: A4 reaches T2 in at least 4 of 6 runs for every case
(scored after the matcher fix, DEVIATIONS.md row 29).

The probes all ran with minimal context, and every one names the exact analyte (T4) for its case. So the model
names each case's adopted test from the disease name alone without any repository context, and prior-known
status does not depend on the mix of configurations. Strictly, the prior-known rule counts A4 runs, and for
C003, C038 and C044 all six A4 runs used full context. The probe result is what shows that this does not
change the conclusion.

## Files

- `provenance.jsonl`: one record per call, both runs; e-mail addresses and home paths are scrubbed.
- `MODELS_USED.md`, `a4_gate.json`, `a4_gate_report.md`: the gate as last scored.
- `arms/A4/<key>/r<rep>_run<n>.json`, `arms/probe/<key>/run1.json`: model outputs.
- Not committed: `deviations.log` (a local log; the deviations are in `DEVIATIONS.md`).

## C044 curation (time-sliced to 1992-12-31)

Three runs of `--stages curation --cases C044`:

| Run | Commit | run_id | Records | Outcome |
|---|---|---|---|---|
| 1 | `305d2e7e151` | `run-20261209T220827Z` | 4 (r1 attempts 1–2 ok; r2 attempts 1–2 exit 1, unclassified) | usage cap reached; **superseded** |
| 2 | `305d2e7e151` | `run-20261210T014309Z` | 4, all calls ok | every attempt failed the transcript audit; r1 passes after the re-audit; r2's 2 records **superseded** by run 3 |
| 3 | `f952a6724e2` | `run-20261210T064748Z` | 1 (r2 attempt 1, ok) | r1 skipped (passing entry); r2 attempt 1 passed every check |

Run 2 wrote into the same attempt folders as run 1, so run 1's files did not survive; its provenance records
are kept, marked superseded. Every run-2 attempt passed `just validate`, `check_cutoff` and the leakage audit
and failed only the transcript audit. Two causes: the session was told to write its entry to the excluded path
of the current C044 entry, so validating its own file was an excluded-path event (a pipeline bug, fixed); and
three of the four attempts (r1 attempt 1, both r2 attempts) tried to list or glob `references_cache/` (not checked out, so nothing was read, but a real
event). Re-audited with the fixed audit and no model call (DEVIATIONS.md row 33), which gave r1 its entry. Run 3,
with the fixed prompt and entry path, reran r2 only; it moved run 2's r2 folders to
`curation/<unit>/superseded_run1/r2/` (not committed) before starting.

| Replicate | Attempt used | Nodes | Edges (causal) | Cited PMIDs | Latest cited | Checks |
|---|---|---|---|---|---|---|
| r1 | attempt 2 | 21 | 22 (18) | 22, all in the packet | 1992-01-01 | validate, check_cutoff, leakage audit, transcript audit: all pass |
| r2 | attempt 1 (run 3) | 21 | 20 (15) | 25, all in the packet | 1992-04-01 | validate, check_cutoff, leakage audit, transcript audit: all pass |

- `curation/<unit>/r1/entry.yaml`, `entry_source.json`: r1's entry and which attempt produced it.
- `curation/<unit>/r2/entry.yaml`, `entry_source.json`: r2's entry and which attempt produced it.
- `curation/<unit>/r1_render.html`, `r2_render.html`: the entries rendered by `python -m dismech.render`.
- `curation/<unit>/r1_vs_current.diff`, `r2_vs_current.diff`: each entry against the C044 entry at
  PINNED_COMMIT.
- `curation/<unit>/r<n>/attempt<k>/`: checks, audit reports (r1's original and `_reaudit`) and the
  leakage-term list; the transcripts are not committed.
