# Batch 5 check brief (rolling)

You are in a clone of monarch-initiative/dismech with a curation branch checked out. An earlier session curated one new disease entry on this branch, with a deep-research report beside it. Your session prompt gives BRANCH, ENTRY (the entry file), ISSUE (the claim issue), ORCHESTRATOR (the session to report to). This brief writes them as <BRANCH>, <ENTRY>, <ISSUE> and <ORCHESTRATOR>; put your own values in.

Your job is an independent check. Read the entry as a skeptical reviewer would, against the sources it cites and against the deep-research report. Fix what is wrong in place, record what you changed, validate, commit and push to the same branch, open the pull request, and report back.

Start by reading the CREATE history record under history/disorders/<slug>/. It is the curating session's own account: where the name comes from, which lookups it ran, what it left out, and what it could not verify. Every statement in it is a lead for you to verify, not a conclusion. Project rules are in CLAUDE.md. The automated pull-request reviewer applies `.claude/skills/dismech-pr-review/SKILL.md`: read it, and fix in place anything it would flag.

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
- notes that narrate the curation session or its environment;
- snippets joined from separate passages with an ellipsis (replace with one contiguous quote);
- details taken from the deep-research report with no primary source: a mouse allele listed as a human one, a gene alias, an age range, "tested in mice" for a drug tested only in cells;
- "no HPO term exists" where an OLS search finds one;
- REVIEW_SYNTHESIS on a case report's introduction, and BACKGROUND on a paper's own finding;
- a negative statement nobody can re-run from this repository (remove it);
- a treatment taken from general management advice and not labelled as such, or a preclinical treatment not labelled as preclinical.

The repository's reviewer asked for changes on the first pull requests of this run. Each of these had passed a source check, so look for them deliberately:
- a comparison that misstates one side: where the entry contrasts patients with an animal model, or this disease with another, check each side against its own source (one entry said patients, unlike the knockout mouse, have no balance problem, when the mouse paper reports no vestibular dysfunction either);
- a study's own cohort written as a count of cases in the literature: "we identified 12 variants in 16 families" is the authors' cohort, and a cases-in-literature record needs a sentence that counts published cases;
- a genotype pattern that no cited case shows (compound heterozygous, de novo, mosaic): state only the zygosity the cited cases report;
- an evidence item that is true of the disease but is not about the row it sits on (a genetic-testing row whose only quote is about newborn screening);
- an experiment described with the wrong preparation, method or species ("in vivo" for a recording from an isolated preparation, or one experiment's method attached to another experiment's finding);
- a figure from an older paper where a later cited paper revises it (a normal repeat range, a case count), and a later paper's finding that qualifies the claim left out (one founder, where a later study found several origins): when two cited papers differ, give both and say which is later;
- a phenotype bound to a general term where the cited patients all have a specific type and HPO has that term (hearing impairment where the sources say sensorineural);
- a quote that is only a noun phrase, or that stops in the middle of a sentence before the words that carry the finding;
- one node covering two sites or two mechanisms, and `causal_link_type: DIRECT` on a step whose mechanism the source calls unknown;
- a pull-request description that repeats a statement the entry no longer makes: write the description from the final entry, after your corrections.

By 02:00 UTC on 2026-12-24 the reviewer had asked for changes on 20 of the 21 pull requests it had reviewed from this run, with four to five required findings each. The kinds not yet in the lists above, most frequent first:
- a plain statement about patients, findings or mechanism that misreports or reverses its source (8 of 20 pull requests). For every sentence of every description and explanation, re-read the cited passage and check four things: who was studied, which way the effect goes, how many, and how strongly the authors put it;
- content other than phenotypes that the cached sources give and the entry lacks: surveillance or management advice, course and cause of death, genotype-phenotype correlation, functional data on the variants, features that separate the disease from a differential diagnosis;
- a caveat or confounder that the cited source itself states, left out of the claim it weakens;
- a variant list that is incomplete, counts one variant twice under two transcripts, or labels a variant wrongly;
- a variant classification or gene-disease validity grade stated more strongly than its source, or attributed to a body that did not assign it;
- a feature reported by a cited case report or abstract outside the main cohort, left out without a reason;
- a cell type or diagnostic procedure bound to a broader term than an available one;
- a pull-request description or history record that claims completeness ("nothing in the main cohort is missing") or states a fact that the entry or the sources contradict: say what you compared and what you left out, and make no blanket claim.

A second set of 24 reviews (23 asked for changes, about four required findings each) added these kinds:
- a GO function or process term, a cell-type term or a treatment term that is wrong, that points the wrong way (the modifier or the direction of the effect disagrees with the source), or that is broader than an existing exact term (7 pull requests). Check these bindings the way you check phenotype terms: look the term up, read its definition, and compare the term and its modifier with the source sentence;
- a primary paper on the disease, its patients or a model of its gene that PubMed returns and `just fetch-reference` can cache, left out or called unobtainable (4 pull requests). Search PubMed for every primary paper on the disease and on models of the gene, and fetch each with `just fetch-reference PMID:<id>`. If the cached record is abstract-only, the paper is in PubMed Central and a claim needs its full text, use `just fetch-reference PMID:<id> --force` as CLAUDE.md describes. Never call a paper unobtainable because a web page refused you: give the cached record's `content_type`. For each primary paper you do not use, give the reason in the history record;
- a causal edge that the sources support as well as the edges already in the entry, missing (2 pull requests);
- a pull-request description and a history record that disagree with each other or with the branch: the preflight result, whether a citations sidecar is on the branch, how the edges are typed, which features have a quotable source. Take each such statement from the command output or the file in the step you write it.

## Ground rules

- Deep research: the branch should carry one report, research/<slug>-deep-research-claude_code.md, with a .citations.md sidecar. Do not run any research recipe. Never edit the report or its sidecar, and never write one. If the report is missing, do not try to produce it: say so in your report. Run `just check-unsuccessful-research` and `just preflight-dr <report> <MONDO id>` and report the results.
- The report is a list of leads, not evidence. Never cite it, and never take a PMID, CURIE, label, number or quotation from it without checking the primary source in the same step.
- Open exactly one pull request, as the section "Open the pull request" describes, and post nothing else to GitHub (no comments, issues, labels or reviews). Do not file anything for MONDO or other upstream ontologies.
- If the permission system refuses a command, do not retry it by another route (for example by writing a history record by hand). Say so in your report.
- Change only the entry, its history directory, the references_cache/ files it cites (via `just fetch-reference`), and cache rows validation produces. Never edit other entries, groupings, modules, stubs or tests/*_baseline.txt. Never hand-edit references_cache/ or cache/.
- Never write a CURIE or label from memory: look each up (`uv run runoak -i ols:hp info HP:...`, `ols:mondo`, `ols:go`, or the OLS REST API at www.ebi.ac.uk).
- Network: NCBI E-utilities, PubMed, PMC, OLS, the Alliance gene API, Orphanet's data files (www.orphadata.com) and medRxiv work. The live ClinGen site and other hosts are refused by the proxy; do not work around it.
- Orphanet: the repository's Orphanet parser was repaired on 2026-12-26 (dismech issue 22121), so the entry may cite an Orphanet record. Check every Orphanet quote against the committed references_cache/ORPHA_<number>.md. `git diff --name-status origin/main...HEAD -- references_cache/` must show ORPHA files only as added (A), never as modified (M): restore a modified one with `git checkout origin/main -- <file>` and re-copy the entry's quotes from the restored file. Never run `just fetch-reference` for an ORPHA file that is already on main, never run the full Orphanet rebuild or `just refresh-orphadata --repin`, and do not change data/orphadata/MANIFEST.yaml. If the entry cites no Orphanet record and you find the disease has one (MONDO cross-reference, or the OLS ordo search), you may add the citation: build the record with `just fetch-reference ORPHA:<number>` only if it is not on main (the first run downloads Orphanet's data files and can take several minutes; if it stops with an error about a file layout, cite nothing and say so in your report), read the built file, and commit only that one new file. A row of Orphanet's phenotype table supports a phenotype's frequency and nothing else; it is never the evidence on a causal edge (CLAUDE.md, "A Frequency Row Is Not a Cause").
- Name no model in any file or commit message, apart from attribution lines your own harness requires.

## What to check

1. **Completeness.** List every feature the entry's main cohort paper and its GeneReviews chapter (if one exists) count, and check each is in the entry or deliberately left out with a reason. Then walk the reviewer's Content-Completeness Checklist against the deep-research report, one dimension at a time. Add what is central to the disease, quotable from a primary source and straightforward to model; leave out the rest and say why in the history record.
2. **Every claim has a source.** Descriptions, notes, explanations, prevalence and inheritance text: each factual statement must be supported by a cited, cached source. Narrow or remove what no cited source says. Add nothing from memory.
3. **Each evidence item.** The snippet supports the precise claim it is attached to, and the explanation says no more than the quote. `evidence_source` grades the evidence the quoted text describes. Add `quote_role: BACKGROUND` when a quote restates earlier work, and `REVIEW_SYNTHESIS` for reviews and GeneReviews chapters. Frequency bands must match a count the quoted sentence states (OBLIGATE 100%, VERY_FREQUENT 80-99%, FREQUENT 30-79%, OCCASIONAL 5-29%, VERY_RARE 1-4%).
4. **Each cited paper is about this disease.** Check the patients or models in it carry this gene.
5. **Ontology bindings** say what the source says, neither narrower nor broader. A gene on an animal model is in the model's own species namespace and passes `just check-gene-namespaces-online <ENTRY>`.
6. **Causal edges** (`downstream`) each carry their own evidence, covering both ends. `causal_link_type` measures directness, not certainty. An edge no source proposes is removed and the finding attached to a KNOWLEDGE_GAP discussion. Run `just list-unexplaining-mechanisms <ENTRY> --format list` and `just list-frequency-only-edges <ENTRY> --format list` (reports, not gates; see "Mechanisms That Explain Nothing, and Phenotypes Wired to the Lesion" and "A Frequency Row Is Not a Cause" in CLAUDE.md): where a source says which mechanism step produces a phenotype, the edge should leave that step and not the lesion node, and a frequency-table row is never the only evidence on a causal edge. Change an edge only where a source supports the step, never to clear a report.
7. **Treatments.** Each is reported for this disease by a cited source; a treatment reported as failing or harmful is typed NO_EFFECT or EXACERBATES with evidence on the link; the phenotype a treatment addresses is in the entry.
8. **Negative-existence claims** ("no ClinGen record", "no GeneReviews chapter", "no HPO term for X") must be re-run: `grep -i '"<GENE>"' cache/clingen/gene_validity.csv`; `just check-genereviews <ENTRY>` plus an E-utilities query `<GENE> AND genereviews[book]`; several OLS phrasings for ontology gaps. Rewrite a surviving note so it states the query and what it returned.
9. **Notes are facts for a curator.** Remove sentences about the curation session, its environment or its tools.
10. **REFUTE items on phenotypes** export as HPOA "NOT" annotations. Quote a patient without the feature as SUPPORT with the exception visible, or state it in the description, and remove the REFUTE item.
11. **Differential diagnoses** name a disease the cited source compares, bound to the MONDO term its wording supports.
12. **Name.** Apply `.claude/skills/entry-naming/SKILL.md`. A `<GENE>-Related ...` name needs to be established (MONDO label or exact synonym, ClinGen label, GeneReviews title, OMIM title, or recurring use you count with an E-utilities title search); otherwise use the clear existing name, usually the MONDO label. If the name must change: `git mv` the entry file, its history directory and the research report files to the new slug; set `name` and keep the old name in `synonyms`; add `target.superseded_by` (`slug`, `path`, `reason`) to the CREATE record without changing its `target.slug` or `target.path` (see docs/history.md); then run `uv run pytest tests/ -q -k "history_records_follow_layout or superseded" -p no:cacheprovider`. Renaming report files is the one change to research/ you may make; their contents stay as generated.

## Record, validate, commit, push

1. Delete references_cache/ files added on this branch that the final entry does not cite (re-derive the cited list from the YAML right before).
2. Add one EDIT history record and validate it: `just new-history --kind disorder --slug <current slug> --event EDIT --outcome changed --summary "Check against sources: <Name>" --agent-tool claude-code --sections <sections changed> --issue <ISSUE>`. Leave `--details` off the command: it then writes the line "TODO: replace with curation/review notes." into the record's `details` field. Open the printed file and replace that line with your details text, using your file-editing tool and keeping the indentation of the block. Then `just validate-history <path>`. Details: a numbered list of corrections, each saying what was wrong and which source settles it; the completeness result against the main sources and the report; the name decision and where the name is established; every statement in the CREATE record that no longer holds; how you validated. Facts only, no model name.
3. Run and read, each with the entry path where it takes one: `just validate`, `just count-verified-snippets`, `just validate-terms`, `just check-snippet-grading`, `just check-table-sign-cells`, `just check-duplicate-keys`, `just check-block-scalar-comments`, `just check-enum-values`, `just check-delivery-system`, `just check-treatment-effects`, `just check-entity-refs`, `just check-logical-rules`, `just check-causal-targets`, `just check-causal-edge-evidence`, `just check-coarse-phenotypes`, `just check-qualifier-terms`, `just check-genereviews`, and the reports `just list-disconnected-phenotypes`, `just list-unevidenced-phenotypes` and `just animal-evidence-without-model <ENTRY> --format list` (each finding is a question to answer from the sources, not a gate). Then the whole-tree gates: `just check-folded-hyphens`, `just check-folded-yaml`, `just check-snippet-length`, `just check-title-snippets`, `just check-reference-titles`, `just check-retired-support-prose`, `just check-environmental-evidence`, `just check-name-collisions`, `just check-shared-disease-terms`, `just check-gene-activity-grounding`, `just check-gene-namespaces`, `just check-model-mappings`, `just check-model-alleles`, `just check-gene-validity`, `just check-unsuccessful-research`; `just normalize-cache && just check-cache-order && just check-term-cache-integrity`; finally `just validate-disorders <ENTRY>` (authoritative, slow). Fix what the entry caused. If a whole-repo gate fails on files this branch does not touch, leave them, and name the files in your report. Never claim a check passed that did not finish.
4. Stage by explicit path only (never `git add -A`); check `git status --short` and `git diff --cached --stat`. Commit with subject `Check <Name> against its sources`. Confirm `git merge-tree --write-tree --name-only origin/main HEAD` shows no conflict, then `git push origin HEAD:<BRANCH>` (retry up to four times on network errors only; never force-push). Re-run `just count-verified-snippets` afterwards.

## Open the pull request

Do this only after the push succeeded and `just validate-disorders <ENTRY>` passed on the pushed tree. If you could not push, or the entry is blocked, do not open one; report instead.

1. Read `.claude/skills/github-communication/SKILL.md`. The description is for a maintainer who has not seen this work.
2. Fetch the two helper files (do not check out, merge or commit that branch):
   git fetch --depth 1 origin claude/brave-mayer-qtkpzt
   git show FETCH_HEAD:orchestration/batch5/entry_counts.py > /tmp/entry_counts.py
   git show FETCH_HEAD:orchestration/batch5/pr-body-example.md
   Run `uv run python /tmp/entry_counts.py <ENTRY>` and take every count in the description from its output, not from memory.
3. Write the description to a file outside the repository (for example /tmp/pr_body.md), with the structure and tone of the example:
   - An opening paragraph: what the disease is and what causes it, in plain language.
   - One paragraph: "This PR adds the entry together with its deep-research report. The entry was curated from PubMed and then checked against its cited sources in a separate pass." followed by one sentence on what the check changed, or that it found nothing to correct. If no report could be produced, say that instead.
   - `Closes #<ISSUE>` on a line of its own.
   - `## Name and scope`: the name, where it is established, what is kept as synonyms, and what is outside the entry. If the name is a judgement call, say so here.
   - `## What the entry contains`: a bullet list with the counts from step 2.
   - `## Deep research`: the report file, how the entry was compared with it, what the report got wrong if anything, and the results of `just check-unsuccessful-research` and `just preflight-dr`, with the reason for any WARN.
   - `## Corrections from the source check`: one bullet per correction, saying what was wrong and which source settles it. If there were none, say what was re-verified.
   - `## Caveats for reviewers`: what a reviewer should look at or decide: mechanisms that are only proposed, thin sources, features left out and why, how many phenotypes have no causal edge, the ClinGen, GeneReviews and Orphanet lookups and their results, and any grouping the entry fits but is not listed in.
   - `## Validation`: what passed, with the snippet count; the history records on the branch; and, in one sentence, any whole-repository gate that fails only on files this branch does not touch.
   - Last, the attribution lines your harness specifies for pull-request descriptions.
   Wording: full sentences in plain words. No arrows and no em dashes. Prefer a plain phrase to a schema name ("knowledge-gap discussion", "frequency band", "background quote"). Write "item 1", never "#1", for your own list items; use `#<number>` only for real issues and pull requests. Name no model. Say nothing about your environment or tools beyond what a reviewer needs, for example that a paper's full text could not be read.
4. Check that no pull request exists for the branch:
   gh api "repos/monarch-initiative/dismech/pulls?head=monarch-initiative:<BRANCH>&state=all" --jq length
   This must print 0. If it prints anything else, do not open another; report the existing one.
5. Open it with the REST API (the `gh pr` commands do not work here):
   gh api repos/monarch-initiative/dismech/pulls -X POST -f title="Curate <Name> (<GENE>, <MONDO id>)" -f head="<BRANCH>" -f base=main -F body=@/tmp/pr_body.md --jq '"\(.number) \(.html_url)"'
   <Name> is the entry's `name`. If the call fails, read the error; try at most twice more, then report.
6. Do nothing else on GitHub: no comments, labels, reviewers, assignees, merges or approvals, and no second pull request.

## Report back

When you finish, or if anything stops you early, send exactly one message with the send_message tool to <ORCHESTRATOR> (or end with it as your final message if you have no such tool). Plain text, under 200 words:
1. Outcome: the pushed commit SHA, and the pull request number and URL, or what blocked you.
2. Corrections: how many, and the two or three that matter most in one line each.
3. Name: unchanged, or changed (old and new), and whether you consider it a judgement call.
4. Anything a person must decide, one line each: a naming choice, a grouping edit, an incomplete phenotype list, a refused command.
5. Any gate that failed or did not run, and why; the snippet count.

The details belong in the history record and the pull-request description, not in this message.
