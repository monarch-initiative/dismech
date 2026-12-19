# Run provenance: SCAN1 deep-research report (claude_code)

This file records how the report
`Spinocerebellar_Ataxia_Autosomal_Recessive_With_Axonal_Neuropathy_1-deep-research-claude_code.md`
was produced and what the report validators returned. The original run record is
distinguished from the subsequent source reconciliation and bounded KB consumption
documented below. The provider report and citation companion remain unedited.

## Files

| File | sha256 |
|---|---|
| `../Spinocerebellar_Ataxia_Autosomal_Recessive_With_Axonal_Neuropathy_1-deep-research-claude_code.md` (report, unedited) | `d244103b5f518a6d55b0c8140c7ebf285b4880d90333a0da5315393b22fe53e8` |
| `../Spinocerebellar_Ataxia_Autosomal_Recessive_With_Axonal_Neuropathy_1-deep-research-claude_code.md.citations.md` (citation companion, unedited) | `763c62b50790f1ad27adcc025fe94ba29913947087a11f08e5545d8e5f25aa03` |
| `claude-max-turns-25.sh` (byte copy of the executable wrapper used for the run) | `54a28301760c81331a4458041d78844729449f4ba802c22bccd4f3be4c03c23a` |
| `run_log.txt` (byte copy of the recipe's combined stdout/stderr) | `4b13f40ed418b2379f37d564ce9b6d0e7277aead121c9314e30955e4554bb0ea` |
| `run_start.txt` (byte copy of the wall-clock start record) | `457d54253fefb92ca61711210e38bccbe37f66fd0e5e25ba652abc93b0d76e64` |
| `validators.txt` (byte copy of the post-run validator output) | `d588cf4a3a1558d3a338577ef39c0ed292f18721b050961ac8bbd59e1bfb0c45` |
| `../../references_cache/PMID_16141202.md` (written by reference validation during the run, not edited) | `240f0ee1459fe29b9fcbf663de3ea332413ddfc87229872972c9fcd33c2061b8` |
| `../../references_cache/PMID_25331878.md` (written by reference validation during the run, not edited) | `2e6980051aa0ae0d86d435da91e7b0e4cedd7a858b9920b17a64a64e92531fd2` |

The originals of the four run records are in the gitignored workspace directory
`tmp/research-shims/` (`scan1_run.log`, `scan1_run_start.txt`,
`claude-max-turns-25`, `scan1_validators.txt`) with the same hashes. They were
read before being copied here. They contain no credentials, tokens or private
configuration; they do contain local filesystem paths (`/opt/node22/bin/claude`,
`/root/.data/oaklib/hgnc.db`), which are container paths and were kept. Nothing
was excluded.

## Route

- Recipe: `just research-disorder claude_code Spinocerebellar_Ataxia_Autosomal_Recessive_With_Axonal_Neuropathy_1`
  (`scripts/run_deep_research_client.sh`, the deep-research-client CLI).
- Provider: `claude_code` (subscription-backed Claude Code CLI in print mode).
  The models that served the run are listed by the provider itself in the
  report frontmatter under `model:` and `run_metadata.models_used`; they are not
  repeated here.
- Cross-provider fallback: disabled (the recipe's `dr_fallback` is empty). One
  attempt was launched. The provider configuration records `max_retries: 3`;
  the run records one `session_id` (`be584743-90d7-4b7f-92f5-e7428c964771`) and
  the run log shows no retry message.
- Template: `templates/disease_pathophysiology_research.md`,
  `template_sha f452f0a9c7e3536175154b9683c45663f686f283`, unchanged.
- Identity anchors passed by the recipe (from MONDO via OLS): causal gene TDP1,
  OMIM 607250, 3 synonyms. Intended entity MONDO:0011801.

## Turn bound and how it was enforced

The CLI's `--param` option cannot carry the list-valued `extra_args`, so the
turn bound was applied by setting the provider parameter `claude_executable` to
the wrapper `claude-max-turns-25.sh`. For print-mode invocations it executes
`/opt/node22/bin/claude "$@" --max-turns 25`; any other invocation passes
through unchanged. `--max-turns 25` was confirmed on the running process's
command line. Other enforced flags, from the report's `provider_config`:
`allowed_tools: [WebSearch, WebFetch]`, `skip_permissions: false`,
`timeout: 1800`, `extra_args: []`.

**The run reports `num_turns: 26`. The requested bound was 25. The run did not
stay within the requested 25-turn bound as counted by the provider's own
metadata.** Why the CLI's count exceeds the flag value by one was not
investigated.

## Timing and return codes

| Item | Value |
|---|---|
| Wall-clock start (`run_start.txt`) | 2026-12-04T12:06:21Z |
| Provider start / end (report frontmatter, no zone recorded) | 2026-12-04T12:06:23.703503 / 2026-12-04T12:11:19.239403 |
| Provider duration | 295.54 s (timeout 1800 s) |
| Recipe end (`run_log.txt`) | 2026-12-04T12:12:33Z |
| Recipe exit code | 0 |
| Provider `stop_reason` | `end_turn` |

## Tool use (report `run_metadata`)

- `tool_calls: 40`, `retrieval_calls: 36`, `web_search_requests: 18`,
  `assistant_text_blocks: 3`.
- `permission_denials: 4`; denied tools: `Bash`, `Write` (outside the allowed
  set).
- Recorded cost field: `total_cost_usd: 1.19` (a CLI-reported figure on a
  subscription route; no API key was used).

## Validation built into the run (report frontmatter and `run_log.txt`)

- Reference validation: 15 references, 14 verified, **1 not found**
  (`DOI:10.1007/s11033-024-10085-8`, "Failed to fetch … from both Crossref and
  DataCite"); confabulation rate 0.067; `needs_review: true`; 13 of 14 verified
  references judged on topic.
- Term validation: 56 terms, 53 verified, **1 obsolete** (HP:0002370 → HP:0002311),
  **2 unverifiable**, **3 label mismatches**: MONDO:0011801 called "MONDO",
  DOID:0090115 called "Disease Ontology", HP:0001250 called "Seizures
  (adult-onset generalized tonic-clonic)".
- Non-fatal warnings in `run_log.txt`: `agentapi not found in PATH`; NCBI contact
  email not set.

## Post-run validators (`validators.txt`)

| Command | Exit | Result |
|---|---|---|
| `just preflight-dr <report> MONDO:0011801 --strict` (`--strict` added by the operator) | **1** | **WARN.** TDP1 mentioned 32 times; "SCAN1" counted as a second gene at 28 mentions (88%). SCAN1 is the disease abbreviation, not a gene, but the check cannot tell and the finding stands as reported. Report cites OMIM 607198 and 607250; MONDO lists 607250. The local HGNC build was absent, so lexicon and alias lookups were skipped. |
| `just check-report-quotes <report>` | 0 | **0 quotes checked against 0 abstracts. This verified no quotes.** |
| `just check-unsuccessful-research` | 0 | No report in `research/` marked `answer_status: unsuccessful`. |
| `just dr-mondo-audit <report>` | 0 | OK 1, mismatch 0. |
| `just check-research Spinocerebellar_Ataxia_Autosomal_Recessive_With_Axonal_Neuropathy_1` | 0 | Report and citation companion present. |

## Known content problems (not corrected in the report)

These were noticed on reading the report against the cached sources. They are
listed so a reader does not take the report at face value; the report text is
unedited.

1. Adult-onset generalized seizures are attributed directly to PMID:12244316 in
   the report. That primary-paper full-text attribution has not been independently
   checked here. Full GeneReviews PMID:20301284 explicitly records one adult-onset
   epilepsy observation and attributes it to Takashima et al. (2002). This is
   separate from infantile seizures in the p.His478Tyr patient (PMID:39576382).
   The later 2024 comparison table lists seizures differently for the older cohort;
   the discrepancy remains unresolved. The earlier statement in this provenance
   note that cached sources record seizures only in the infantile case was incorrect.
   Retain the GR-backed adult observation without inferring an allele-specific rate.
2. The unresolved `DOI:10.1007/s11033-024-10085-8` is, per the cached PubMed
   record, the DOI of PMID:39576382; the report says that PMID was not
   retrieved.
3. Hypoalbuminemia (3/3 Saudi patients) and some figures come from the OMIM
   clinical synopsis and MedGen, which are not cached here.
4. PMIDs 29523818 and 31226795 (mitochondrial TDP1) were not independently
   retrieved by the run.
5. A bioRxiv preprint is cited.
6. The report itself notes inconsistent GeneReviews case counts. Whether the run
   read the full GeneReviews chapter text was not determined.

`run_log.txt` is stored under that name because the repository ignores
`*.log`; its bytes are identical to `tmp/research-shims/scan1_run.log`.

## Subsequent source reconciliation and bounded consumption (2026-12-04)

The genuine report was assessed against the previously curated SCAN1 clinical
baseline. The following finite corrections use existing sources; no second
research run was performed and neither raw provider file was edited.

- **Backup repair (R1):** [PMID:38761375](https://pubmed.ncbi.nlm.nih.gov/38761375/)
  separates extra transcriptional double-strand-break production caused by reduced
  TDP1 activity from inhibition of TDP2-dependent backup repair by mutant TDP1 in
  engineered human H493R SCAN1 cell models. The existing repair node now represents
  this distinction with an exact abstract quote and `IN_VITRO` evidence. G1-phase
  cells are not asserted to be post-mitotic neurons. This result does not establish
  a clinical TDP2 modifier association or demonstrate the entire downstream
  neuronal-degeneration mechanism; no new causal gene, node or edge was added.
- **Adult epilepsy (R2):** full [GeneReviews PMID:20301284](https://www.ncbi.nlm.nih.gov/books/NBK1105/)
  states, “One individual developed adult-onset epilepsy (grand mal)”. The existing
  clinical YAML already represents this separately from the infantile p.His478Tyr
  case and remains unchanged. Item 1 above is corrected; the conflict with the
  later comparison table and the unverified direct founding-paper attribution
  remain explicit. Neither observation supplies a gene-wide or allele-specific rate.
- **Fly-model disposition:** [PMID:25331878](https://pmc.ncbi.nlm.nih.gov/articles/PMC4226126/)
  studies the fly `gkt`/Tdp1 `c03958` insertion. The spontaneous reduced-lifespan and
  climbing phenotype is reported in females. The primary Methods identifies a
  Drosophila cDNA, LD37277, for neuronal rescue; the report's claim of rescue with
  human TDP1 is incorrect. This check used the cached primary abstract and the
  independently preserved indexed Methods representation, not a newly downloaded
  publisher full text. The three existing mouse models are retained; no new fly
  model or human treatment inference is needed for this bounded consumption.

The existing clinical, diagnostic, care, biochemical and allele-specific scope is
preserved. Do not import the obsolete wheelchair term, unverified synopsis
denominators, complete-penetrance/mosaicism generalizations or the speculative
requirement to suppress mutant TDP1 during a proposed replacement therapy. The
unidentified preprint remains a lead, not independently verified evidence. Native
validator failures and the zero-quote check above remain as originally recorded;
source-based corrections do not retroactively turn those results into passes.
