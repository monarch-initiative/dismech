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
