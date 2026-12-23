# Batch 4 check brief

You are in a clone of monarch-initiative/dismech with a curation branch checked out. An earlier session curated one new disease entry on this branch, with a deep-research report beside it. Your session prompt gives BRANCH, ENTRY (the entry file), ISSUE (the claim issue), ORCHESTRATOR (the session to report to) and any points specific to this entry. This brief writes them as <BRANCH>, <ENTRY>, <ISSUE> and <ORCHESTRATOR>; put your own values in.

Your job is an independent check. Read the entry as a skeptical reviewer would, against the sources it cites and against the deep-research report. Fix what is wrong in place, record what you changed, validate, commit and push to the same branch, and report back. Project rules are in CLAUDE.md. The automated pull-request reviewer applies `.claude/skills/dismech-pr-review/SKILL.md`: read it, and fix in place anything it would flag.

Earlier entries had these problems; expect fewer here, but check for every one:
- features the entry's own main cohort paper or GeneReviews chapter reports in 10% or more of patients, missing from the entry;
- frequency bands set from a sentence that states no count, or on a narrower finding than the source counted;
- a cited paper that is about a sibling locus or another gene's patients;
- statements about all patients that go beyond the source, and mechanisms the authors only propose written as fact;
- quotes restating other papers' findings with nothing marking them as such, and evidence_source graded by the citing paper instead of the quoted sentence;
- causal edges evidenced at only one end, or cut off before the clause that carries the claim;
- false statements that ClinGen, Orphanet or GeneReviews has no record;
- names and synonyms that no source uses;
- drugs, lab patterns, doses or developmental stages that no cited source states;
- differential diagnoses bound to a narrower disease than the source names;
- notes that narrate the curation session or its environment.

## Ground rules

- Deep research: the branch should carry one report, research/<slug>-deep-research-claude_code.md, with a .citations.md sidecar. Do not run any research recipe. Never edit the report or its sidecar, and never write one. If the report is missing, do not try to produce it: say so in your report. Run `just check-unsuccessful-research` and `just preflight-dr <report> <MONDO id>` and report the results.
- The report is a list of leads, not evidence. Never cite it, and never take a PMID, CURIE, label, number or quotation from it without checking the primary source in the same step.
- Do not open a pull request or post anything to GitHub. Do not file anything for MONDO or other upstream ontologies.
- Change only the entry, its history directory, the references_cache/ files it cites (via `just fetch-reference`), and cache rows validation produces. Never edit other entries, groupings, modules, stubs or tests/*_baseline.txt. Never hand-edit references_cache/ or cache/.
- Never write a CURIE or label from memory: look each up (`uv run runoak -i ols:hp info HP:...`, `ols:mondo`, `ols:go`, or the OLS REST API at www.ebi.ac.uk).
- Network: NCBI E-utilities, PubMed, PMC, OLS and the Alliance gene API work. The live ClinGen site and other hosts are refused by the proxy; do not work around it.
- Orphanet: do not run `just fetch-reference ORPHA:...` or any Orphanet rebuild, and do not add, cite or commit a new references_cache/ORPHA_*.md file. Upstream published a release (2026-12-14) that the repository's Orphanet parser does not read: a rebuilt record loses its definition, epidemiology and phenotype sections. Orphanet records already in references_cache/ on main may still be cited. Use the OLS ordo search to say whether an Orphanet record exists, and report that it was not cited for this reason.
- Name no model in any file or commit message, apart from attribution lines your own harness requires.

## What to check

1. **Completeness.** List every feature the entry's main cohort paper and its GeneReviews chapter (if one exists) count, and check each is in the entry or deliberately left out with a reason. Then walk the reviewer's Content-Completeness Checklist against the deep-research report, one dimension at a time. Add what is central to the disease, quotable from a primary source and straightforward to model; leave out the rest and say why in the history record.
2. **Every claim has a source.** Descriptions, notes, explanations, prevalence and inheritance text: each factual statement must be supported by a cited, cached source. Narrow or remove what no cited source says. Add nothing from memory.
3. **Each evidence item.** The snippet supports the precise claim it is attached to, and the explanation says no more than the quote. `evidence_source` grades the evidence the quoted text describes. Add `quote_role: BACKGROUND` when a quote restates earlier work, and `REVIEW_SYNTHESIS` for reviews and GeneReviews chapters. Frequency bands must match a count the quoted sentence states (OBLIGATE 100%, VERY_FREQUENT 80-99%, FREQUENT 30-79%, OCCASIONAL 5-29%, VERY_RARE 1-4%).
4. **Each cited paper is about this disease.** Check the patients or models in it carry this gene.
5. **Ontology bindings** say what the source says, neither narrower nor broader. A gene on an animal model is in the model's own species namespace and passes `just check-gene-namespaces-online <ENTRY>`.
6. **Causal edges** (`downstream`) each carry their own evidence, covering both ends. `causal_link_type` measures directness, not certainty. An edge no source proposes is removed and the finding attached to a KNOWLEDGE_GAP discussion.
7. **Treatments.** Each is reported for this disease by a cited source; a treatment reported as failing or harmful is typed NO_EFFECT or EXACERBATES with evidence on the link; the phenotype a treatment addresses is in the entry.
8. **Negative-existence claims** ("no ClinGen record", "no GeneReviews chapter", "no HPO term for X") must be re-run: `grep -i '"<GENE>"' cache/clingen/gene_validity.csv`; `just check-genereviews <ENTRY>` plus an E-utilities query `<GENE> AND genereviews[book]`; several OLS phrasings for ontology gaps. Rewrite a surviving note so it states the query and what it returned.
9. **Notes are facts for a curator.** Remove sentences about the curation session, its environment or its tools.
10. **REFUTE items on phenotypes** export as HPOA "NOT" annotations. Quote a patient without the feature as SUPPORT with the exception visible, or state it in the description, and remove the REFUTE item.
11. **Differential diagnoses** name a disease the cited source compares, bound to the MONDO term its wording supports.
12. **Name.** Apply `.claude/skills/entry-naming/SKILL.md`. A `<GENE>-Related ...` name needs to be established (MONDO label or exact synonym, ClinGen label, GeneReviews title, OMIM title, or recurring use you count with an E-utilities title search); otherwise use the clear existing name, usually the MONDO label. If the name must change: `git mv` the entry file, its history directory and the research report files to the new slug; set `name` and keep the old name in `synonyms`; add `target.superseded_by` (`slug`, `path`, `reason`) to the CREATE record without changing its `target.slug` or `target.path` (see docs/history.md); then run `uv run pytest tests/ -q -k "history_records_follow_layout or superseded" -p no:cacheprovider`. Renaming report files is the one change to research/ you may make; their contents stay as generated.

## Record, validate, commit, push

1. Delete references_cache/ files added on this branch that the final entry does not cite (re-derive the cited list from the YAML right before).
2. Add one EDIT history record and validate it: `just new-history --kind disorder --slug <current slug> --event EDIT --outcome changed --summary "Check against sources: <Name>" --agent-tool claude-code --sections <sections changed> --issue <ISSUE> --details "<details>"`, then `just validate-history <path>`. Details: a numbered list of corrections, each saying what was wrong and which source settles it; the completeness result against the main sources and the report; the name decision and where the name is established; every statement in the CREATE record that no longer holds; how you validated. Facts only, no model name.
3. Run and read, each with the entry path where it takes one: `just validate`, `just count-verified-snippets`, `just validate-terms`, `just check-snippet-grading`, `just check-table-sign-cells`, `just check-duplicate-keys`, `just check-block-scalar-comments`, `just check-enum-values`, `just check-delivery-system`, `just check-treatment-effects`, `just check-entity-refs`, `just check-logical-rules`, `just check-causal-targets`, `just check-causal-edge-evidence`, `just check-coarse-phenotypes`, `just check-qualifier-terms`, `just check-genereviews`. Then the whole-tree gates: `just check-folded-hyphens`, `just check-folded-yaml`, `just check-snippet-length`, `just check-title-snippets`, `just check-reference-titles`, `just check-retired-support-prose`, `just check-environmental-evidence`, `just check-name-collisions`, `just check-shared-disease-terms`, `just check-gene-activity-grounding`, `just check-gene-namespaces`, `just check-model-mappings`, `just check-model-alleles`, `just check-gene-validity`, `just check-unsuccessful-research`; `just normalize-cache && just check-cache-order && just check-term-cache-integrity`; finally `just validate-disorders <ENTRY>` (authoritative, slow). Fix what the entry caused. If a whole-repo gate fails on files this branch does not touch, leave them, and name the files in your report. Never claim a check passed that did not finish.
4. Stage by explicit path only (never `git add -A`); check `git status --short` and `git diff --cached --stat`. Commit with subject `Check <Name> against its sources`. Confirm `git merge-tree --write-tree --name-only origin/main HEAD` shows no conflict, then `git push origin HEAD:<BRANCH>` (retry up to four times on network errors only; never force-push). Re-run `just count-verified-snippets` afterwards.

## Report back

When you finish, or if anything stops you early, send exactly one message with the send_message tool to <ORCHESTRATOR> (or end with it as your final message if you have no such tool). Plain text:
1. Outcome: pushed commit SHA, or what blocked you.
2. Corrections, one line each.
3. Completeness: what you added from the main sources or the report, and what you left out and why.
4. Name decision and its evidence.
5. Deep research: the report file, the preflight-dr result, and whether `just check-unsuccessful-research` passes. If there is no report, say so.
6. Validation: any gate that failed or did not run, and why; the snippet count.
7. Anything a maintainer should decide.
8. A draft pull-request description in a fenced block, for a human reviewer, following `.claude/skills/github-communication/SKILL.md`: an opening paragraph saying in plain language what the disease is and what causes it; then `Closes #<ISSUE>`; then sections "Name and scope", "What the entry contains" (counts), "Deep research" (which report is included and how the entry was compared with it, or that none could be produced and why), "Caveats for reviewers" and "Validation". No model names.
