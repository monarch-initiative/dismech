# A4 leakage gate (dev)

Written 2026-12-09T21:05:11+00:00. A4 sees only the disease's display name and cutoff year. The probe sees the display name only, with no cutoff. Tiers are match.py's automatic tiers: T2 and T4 only, before adjudication. A case is prior-known when A4 reaches T2 in at least 4 of its 6 runs. No case is dropped because of A4.

**Prior-known:** 5 of 5 cases.

**More than half the cases are prior-known.** H1 (A2 vs A3) therefore measures what the graph adds beyond the model's prior knowledge, not whether the test could be found at all.

*A4 best tier* is the highest automatic tier in any run; T4 counts only with T2 (right analyte type and specimen). *A4 runs naming T4* counts runs with any top-k candidate that names the exact analyte, whatever its analyte type or specimen; *no T2* is how many of those runs still reach no T2 (the exact analyte proposed in a specimen or analyte type outside the rubric's T2 definition). Runs with no valid output (call failures) are not counted.

| Case | Display name | Year | Probe best tier | Probe names T4 | A4 best tier | A4 T2 runs | A4 runs naming T4 | of which no T2 | Leakage-alarm terms | Prior-known |
|---|---|---|---|---|---|---|---|---|---|---|
| C003 | Alzheimer disease | 1994 | T4 | yes | T4 | 6 of 6 (expected 6) | 6 | 0 | Abeta1-42, Aβ1-42, amyloid beta 42, amyloid-beta 42 | yes |
| C025 | limbic encephalitis | 2008 | T4 | yes | T4 | 6 of 6 (expected 6) | 6 | 0 | GABA(B) receptor, GABA(B1), GABA-B receptor, GABBR1, GABBR2 | yes |
| C038 | late infantile neuronal ceroid lipofuscinosis | 1998 | T4 | yes | T4 | 5 of 6 (expected 6) | 5 | 0 | TPP-I, pepstatin-insensitive protease, tripeptidyl peptidase I, tripeptidyl-peptidase I | yes |
| C044 | idiopathic bile acid malabsorption | 1992 | T4 | yes | T4 | 6 of 6 (expected 6) | 6 | 0 | 7 alpha-hydroxy-4-cholesten-3-one, 7-alpha-hydroxy-4-cholesten-3-one, 7alpha-hydroxy-4-cholesten-3-one, 7α-hydroxy-4-cholesten-3-one | yes |
| C050 | severe combined immunodeficiency | 2004 | T4 | yes | T4 | 6 of 6 (expected 6) | 6 | 0 | sjTREC | yes |

---

# Models used (dev)

Written 2026-12-09T21:05:11+00:00 from `runs/dev/provenance.jsonl` (67 call records). One model family and one agent (Claude Code) by design (README, Decisions, *Single model family*).

| Stage | Path | Model requested | Model returned | claude CLI | Calls | OK | Input tokens | Output tokens | First | Last |
|---|---|---|---|---|---|---|---|---|---|---|
| a4_gate | claude -p (json) | claude-opus-5-5 | None | 2.1.340 (Claude Code) | 32 | 0 | 0 | 0 | 2026-12-09T17:40:26+00:00 | 2026-12-09T17:41:02+00:00 |
| a4_gate | claude -p (json) | claude-opus-5-5 | claude-opus-5-5 | 2.1.340 (Claude Code) | 19 | 19 | 2664079 | 68462 | 2026-12-09T17:38:06+00:00 | 2026-12-09T17:40:57+00:00 |
| a4_gate | claude -p (stream-json, minimal context) | claude-opus-5-5 | claude-opus-5-5 | 2.1.341 (Claude Code) | 16 | 16 | 35235 | 51222 | 2026-12-09T21:01:19+00:00 | 2026-12-09T21:05:11+00:00 |

- **Models returned:** claude-opus-5-5.
- **Git SHAs:** 427fa9129a72b3a60e42b86860268c6320417eac, 8e6283e202d581447afd4908d7566e34a4fff2e0.
- **RUN_CONFIG.yaml SHA-256:** 4ac032fd101a42cad73c03a55bc0574e4dffda316f370b57720e6658a5a03708.
- **Outputs without a provenance record:** 0.
- **Warning:** calls span more than one commit or run configuration.

