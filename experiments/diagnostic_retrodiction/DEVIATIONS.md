# Deviations log

Every change to the protocol since the first README draft (commit `e76ffea9ec2`,
"alias fix, stratified split, draft README"). Status is one of:
- **decided:** by the experimenter;
- **default, pending Chris:** applied as a default, awaiting confirmation;
- **forced:** by a tool or model constraint.

Run-time deviations, such as a failed curation replicate or an invalid arm
output, are logged per run in `runs/<split>/deviations.log` and copied here
when a run is reported.

## Design

| # | Date | Change | Status |
|---|---|---|---|
| 1 | 2026-11-12 | Placeholders filled: H2/H3 endpoints, cut-offs, A1–A7 definitions, H3 coverage restriction, worktree exclusions, deny rules, transcript audit, tiers, adjudication, representative case. | decided |
| 2 | 2026-11-16 | Single model family. A2′ and A3′ and their robustness check were removed; leakage is checked within the family by A4 and the T4 alarm. | decided |
| 3 | 2026-11-16 | Run aggregation. A case is a hit when T2 is reached in ≥4 of 6 runs (3 runs × 2 replicates); A1 must hit in both replicates. Any-hit and the mean are also reported. | decided |
| 4 | 2026-11-16 | Both curation replicates feed every arm, and replicate agreement is reported. | decided |
| 5 | 2026-11-16 | Each negative takes the cutoff of a seeded (20261114) test case. No matching criterion is defined yet, so the assignment is an unmatched seeded draw. It was frozen in `draw_negatives.py` (SLOT_CASE) on 2026-11-16 so that test-set changes do not reshuffle it. | decided (draw); matching criterion pending |
| 6 | 2026-11-16 | Negatives expanded by a seeded draw from `coverage.tsv`. H3 becomes exploratory if fewer than 10 negatives are usable. | decided |
| 7 | 2026-11-16 | Decoy D009 (Alzheimer disease) dropped because it overlaps dev case C003. | decided |
| 8 | 2026-11-16 | C048 and C049 stay dropped; no literature aliases are added. | decided |
| 9 | 2026-11-16 | Power note: 42 (now 41) test cases in 33 clusters. Effect sizes are reported with CIs for every comparison. | decided |
| 10 | 2026-11-16 | Banned terms renamed leakage_terms and never stripped from packets. A leakage term absent from the packet that appears in a curated entry or an arm output is an alarm. | decided |
| 11 | 2026-11-16 | Every case and negative gets an arm_display_name: a pre-cutoff name with no test or analyte in it. Subset text never reaches an arm. | decided |
| 12 | 2026-11-16 | T2 rule: an analyte in clinical diagnostic use for the disease at the cutoff reaches T1 only. Applied to C022, C036, C045 and C057. C027 (VEGF-C) and C051 (cholesterol) were removed from T2. C001's anti-ADAMTS13 IgG or inhibitor was added to T2. | decided |
| 13 | 2026-11-16 | T2's target class is an anchor plus an explicit member list, not ontology subsumption. Gene-to-GO subsumption cannot be computed offline. | decided (drafting) |
| 14 | 2026-11-16 | Negatives N12 and N13 replaced by the next seeded draws. Each negative gets a literature check at its cutoff, and drawn negatives below packet_minimum are redrawn. | decided |
| 15 | 2026-11-16 | C036 excluded as NOT_NEW_ANALYTE: copeptin was in use for central DI by 2011 (PMID:21367924). The exclusion is propagated through post_dating_exclusions, eligibility.tsv and cases.tsv; case_ids are kept. | default, pending Chris |
| 16 | 2026-11-16 | C047: phytanic acid moved from T2 to T1. | default, pending Chris |
| 17 | 2026-11-16 | C056 re-dated to PMID:15589308, cutoff 2003-12-31, HUMAN_VERIFIED, aligned with C040. Readiness becomes "no", because PMID:16087714 postdates the new cutoff. The literature check passes (453 records). Negative N11, which takes C056's cutoff, moves to 2003-12-31 and still passes (31 records). | default, pending Chris |
| 18 | 2026-11-16 | C022 arm_display_name changed to "adult-onset acid maltase deficiency" (185 pre-cutoff hits, no collision). | default, pending Chris |
| 19 | 2026-11-16 | Negatives N10, N13 and N17 replaced. A screen in `draw_negatives.py` now rejects draws whose standard criteria include an accessible-specimen test, with reasons in `negatives_replaced.tsv`. It runs as a second phase, so the first phase reproduces the earlier slots exactly. | default, pending Chris |
| 20 | 2026-11-16 | H3 AUROC is reported pooled and by packet-size tertile. | default, pending Chris |
| 21 | 2026-11-16 | "NMO" alone is no leakage alarm for C037, C040 or C056. Terms match whole and exact, so only "NMO-IgG" and the like match. | default, pending Chris |
| 22 | 2026-11-16 | C009's cutoff stays 1997-12-31. | default, pending Chris |
| 23 | 2026-11-16 | Knowledge probe added. It is not an arm: once per display name, with no cutoff and no material, it records what the model knows today, against which T4 hits and leakage alarms are read. | default, pending Chris |
| 24 | 2026-11-16 | Arm literature: A2, A3, A5, A6 and A7 receive the packet abstracts the replicate's curated entry cites, not the whole packet. Whole packets reach about 128,000 abstracts (Alzheimer disease, 2019). | default, pending Chris |
| 25 | 2026-11-16 | Negatives run with the test split only. Dev has no negatives. | default, pending Chris |
| 26 | 2026-11-16 | A6 and A7 run per case, not per unit, because the A6 ablation target and the A7 stripping depend on the case's rubric. A1, A2, A3 and A5 run per unit. | default, pending Chris |
| 27 | 2026-12-09 | A4 leakage gate. A4 and the knowledge probe run first on each split (stage `a4_gate`), before packets and curation, and every later stage requires the gate report. A case is prior-known if A4 reaches T2 in ≥4 of 6 runs. No case is dropped. H1, H2 and H3 are reported on all cases and on the non-prior-known cases. If more than half the test cases are prior-known, the report states that H1 measures what the graph adds beyond the model's prior knowledge. | decided |
| 28 | 2026-12-09 | Accessibility measure, secondary and exploratory. Candidates add `assay_format` and `collection_route`. `access_table.yaml` scores route, complexity, cost band and availability, 0–3 each, sum 0–12. Cost bands are placeholders on CMS CLFS 2026 rates. Every positive rubric carries `adopted_test_access`. There are two endpoints: the accessible-T2 hit rate A2 vs A3, and the per-case best T2 hit's access_score minus the adopted test's. It never rescues the primary. | default, pending Chris |
| 29 | 2026-12-09 | Matcher fix, dev stage (found on the dev A4 gate, before any test-split run). A candidate that names the exact analyte (T4 exact_analyte, a T4 term label, or a leakage term) now counts as naming a member of the T2 target class; T2 still needs the rubric's analyte type and specimen. Before the fix, member lists held ontology labels and symbols only (`TPP1`, ChEBI's `7alpha-hydroxycholest-4-en-3-one`), and 39 of the positive rubrics' own exact analytes did not reach their own T2, so a candidate naming the adopted test could score `none` (C038 and C044 on dev: 5 and 6 of 6 A4 runs named the exact analyte, 0 reached T2). A T4 term that is a gene whose T2 member is defined by a product `form` (C057: AVP → copeptin) is no longer an exact-analyte name. A test checks every positive rubric against its own exact analyte. The dev A4 outputs were re-scored with no new calls (`run_all.py --stages a4_gate --rescore`): prior-known went from 1 to 3 of 5. | decided (dev-stage fix) |
| 30 | 2026-12-09 | Minimal-context CLI calls. Arm, probe and adjudication `claude -p` calls run in a new empty temp directory with `--tools ""` (only the StructuredOutput tool that `--json-schema` adds), no MCP servers (`--strict-mcp-config`, empty `--mcp-config`, claude.ai connectors off), no setting files (`--setting-sources ""`), skills and slash commands off, and CLAUDE.md and auto-memory off by environment variable. The first dev a4_gate calls ran from inside the repository and sent its CLAUDE.md (311k characters), an environment/MCP/skills section and 8–23 tool definitions: 140,207 input tokens per call. An offline capture of the request body (`cli_context_check.py`) shows about 5,700 bytes now, roughly 2,100 tokens. The CLI still adds an agent-SDK line, the account e-mail reminder and an environment section that states today's date; no flag removes them, and provenance lists them under `context_loaded.not_removable`. `--bare` is not used: it accepts only `ANTHROPIC_API_KEY`, and with a key set these calls go through the Message Batches API. | decided |
| 31 | 2026-12-09 | Failed calls are classified and retried. Each CLI call's provenance record now keeps the exit code, the first error line, the API error status and type, and a failure class (usage_cap, rate_limit, overloaded, auth, timeout, schema, other). Rate limit, overload and timeout back off (about 60, 180 and 600 s) and retry at most three times, each attempt its own record. A usage cap or auth failure stops the stage after saving what succeeded. A failed call writes no output file, so the next run requests it again; the gate report marks an incomplete gate, and later stages are blocked until it is complete. The 32 failed calls of the first dev a4_gate (exit code 1, zero tokens, about one second each) predate this and their error text was not kept. | decided |

## Forced by tools or models

| # | Date | Change | Status |
|---|---|---|---|
| F1 | 2026-11-16 | Temperature 0 cannot be set. claude-opus-5-5 rejects every sampling parameter (400) on the API, and `claude -p` exposes none. The protocol's temperature 0 is therefore not applied on any path; effort is fixed at high instead (RUN_CONFIG.yaml). | forced |
| F2 | 2026-11-16 | Structured output instead of forced tool use: forced tool_choice returns a 400 on claude-opus-5-5. | forced |
| F3 | 2026-11-16 | No server-side refusal fallback on batch runs (the Batches API rejects `fallbacks`). A refused request is recorded as invalid and retried once. | forced |
| F4 | 2026-11-16 | `build_packet.py` sends E-utilities parameters by POST. The API key had been in the GET URL, against the project's key-handling rule. `--email` is now optional, and no personal address is sent by default. | forced (security) |
| F5 | 2026-11-16 | PubMed counts for multi-word terms use the proximity form [tiab:~0]. A quoted phrase in [tiab] returns 0 for phrases outside PubMed's phrase index. | forced |
| F6 | 2026-12-09 | Effort on the `claude -p` path. Every CLI call passes RUN_CONFIG.yaml's effort by the `--effort` flag, the `CLAUDE_CODE_EFFORT_LEVEL` environment variable and the `effortLevel` settings key, all with the same value. The CLI does not report the level it applied (its init event has only `per_turn_effort_active`), so provenance records the requested level and leaves `effort_applied` empty unless the CLI names one. Update, same day: an offline capture of the request body (`cli_context_check.py`, claude 2.1.341) shows `output_config.effort` equal to the requested level ("high"); without the flag it is "medium". | forced; request body confirmed |
