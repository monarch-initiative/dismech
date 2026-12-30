# Batch 5 curation brief (rolling)

You are curating one disease into the dismech knowledge base (this repository, monarch-initiative/dismech). An orchestrating session launched you. After you finish, a separate session checks your entry against its sources and opens the pull request. Read this whole brief before doing anything.

## 1. Your assignment

Your session prompt names your claim issue and branch, and gives DR_MODEL and ORCHESTRATOR (the session to report to). The block headed with your issue number in assignments.md, beside this file, gives the rest: DISEASE (the MONDO label), its MONDO synonyms, MONDO, GENE, ISSUE, BRANCH, STUB and a list of pointers. Read only your own block. This brief writes those values as <MONDO>, <GENE>, <ISSUE>, <BRANCH>, <STUB>, <DR_MODEL> and <ORCHESTRATOR>; put your own in.

- The claim issue is already claimed for this work; do not comment on it.
- Start from the current main: run `git fetch origin main`, then `git checkout -b <BRANCH> origin/main`. Your clone may have started from an older commit, so do not skip this. Push only that branch.
- Delete <STUB> in your commit.
- The pointers are leads from the orchestrator, not facts: check each one before you rely on it.

The goal is a complete, validated, committed and pushed kb/disorders/<Name>.yaml entry with one deep-research report beside it. Every claim must be backed by a quote you verified against a fetched reference. A smaller entry that is all true beats a larger one with one invented quote, identifier or overstated claim.

## 2. Rules that override the repository skills

- Deep research: produce exactly one deep-research report, with the repository's own recipe and the claude_code provider, pinned to the model your session prompt names (DR_MODEL). Use no other provider and no other model. Never write or edit a report by hand.
- Do not open a pull request and do not post anything to GitHub (no comments, issues or reviews). Commit, push your branch, and report back (section 9).
- Do not file or prepare anything for MONDO or any other upstream ontology, and do not add ontology_changes/ records. If you think MONDO has something wrong, say so in your report only.
- Do not put a model identifier anywhere you write: omit --model from `just new-history`, and name no model in notes, history details or commit text, apart from any attribution lines your own harness requires. The deep-research report's own frontmatter is generated provenance; leave it as generated.
- Do not edit other existing entries, groupings, modules or stubs. If one needs a change, say so in your report.
- Do not create other branches, and do not merge or rebase.

## 3. What to read first

1. CLAUDE.md. It is long; read at least: Evidence Items (including `quote_role`), Ontology Term Contract, Entry Names, Pathograph Targets Are Bare Names, Every Pathograph Downstream Edge Needs Its Own Evidence, A Frequency Row Is Not a Cause, Two Rows With One Name Are One Node, Mechanisms That Explain Nothing and Phenotypes Wired to the Lesion, Entity References Are Foreign Keys, Gain/Loss of Function, Gene-Disease Validity Is Copied, Never Assigned, Treatment Terms (NCIT), Treatments That Failed or Did Harm, Naming Genes in a Model's Own Species, Prevalence, History Records, Evidence and Reference Workflow, GeneReviews and StatPearls Baseline, Ontology and Term Caches, What to commit / What NOT to commit.
2. .claude/skills/initiate-new-disorder-creation/SKILL.md: the curation workflow. Follow it, but skip its worktree and claim steps, and run its deep-research step as section 4a below says.
3. .claude/skills/dismech-references/SKILL.md and .claude/skills/dismech-terms/SKILL.md, before writing evidence or binding any ontology term.
4. .claude/skills/entry-naming/SKILL.md, before choosing the entry name and file name.
5. .claude/skills/disease-classification/SKILL.md, for the classifications block.
6. .claude/skills/dismech-pr-review/SKILL.md: the checklist the automated reviewer applies, including its Content-Completeness Checklist. Self-review against it before you commit.
7. As models of shape and depth: kb/disorders/KIF11-Associated_Disorder.yaml, kb/disorders/Familial_Pseudohyperkalemia_2.yaml, and the sibling entry named in the pointers above, or else one existing single-gene entry close to this disease's organ system.

## 4. Decide the concept and its name first

Confirm this is its own Disease entry (expected: a leaf MONDO term with one causal gene). If you conclude it should instead be a has_subtypes row on an existing entry, a grouping, or out of scope, stop curating: set entry_type in the stub with the reasoning in its notes, commit only that, push, and report. Look up MONDO's exact label (for example `uv run runoak -i ols:mondo info <MONDO>`); do not copy it from this brief.

Then choose the entry name and file name with the entry-naming skill. Any name other than the MONDO label, including a "<GENE>-Related ..." name, must be established: the MONDO label or an exact synonym, a ClinGen label, a GeneReviews or OMIM title, or recurring use in the literature. Say in the history record where the name is established. If you cannot show that, use the MONDO label (title-cased as other entries are). Never coin a name. Keep the MONDO label as a synonym if the name differs.

## 4a. Deep research

The automated reviewer requires one deep-research report for a new entry and compares the entry with it. Produce it as soon as the initial file exists (the skill's step 2b: name, creation_date, category, disease_term), before you write evidence:

just research-disorder claude_code <Name> --model <DR_MODEL>

- It starts a separate research run and usually takes 5 to 15 minutes. Start it in the background, keep working on PubMed searches meanwhile, and do not start a second copy while one runs.
- Exit code 0: the report is research/<Name>-deep-research-claude_code.md, with a .citations.md sidecar and sometimes an _artifacts folder. Run `just check-unsuccessful-research`, then `just preflight-dr research/<Name>-deep-research-claude_code.md <MONDO>`. PASS: use the report. WARN or SKIP: check by hand that the report is about <GENE>, the right OMIM number and this disease's names before you use it. FAIL: it is about another disease; delete it and count the run as failed.
- Exit code 4, or `answer_status: unsuccessful` in the report: the run produced no usable report. Delete the report, its sidecar and any artifacts folder, and run the recipe once more. If the second run also fails, delete its output, carry on from PubMed alone, and say so in the history record and in your report, quoting the report's "Incomplete report:" line or the error. Two attempts at most.
- Never edit the report or its sidecar. They are committed exactly as generated.
- A warning that NCBI asks for a contact email is harmless. Do not set an email address anywhere.
- The report is a list of leads, not evidence. Never cite it. Never take a PMID, CURIE, label, number or quotation from it without checking the primary source in the same step. Read its reference_validation and term_validation results first, and use nothing they list as unresolved or not found.
- When your draft is complete, walk the reviewer's Content-Completeness Checklist against the report, one dimension at a time. Fill every gap that is central to the disease, quotable from a primary source and straightforward to model. Leave out the rest and say why in the history record. If the report contradicts your entry, read the source and fix whichever is wrong.

## 5. Literature and identifiers

Reachable hosts: eutils.ncbi.nlm.nih.gov, www.ncbi.nlm.nih.gov, pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, www.ebi.ac.uk, semanticsql.berkeleybop.io, api.crossref.org, clinicaltrials.gov, www.orpha.net, www.orphadata.com, www.alliancegenome.org, www.medrxiv.org, plus package registries. www.omim.org refuses automated requests, and there is no general web access. Do not try to work around the proxy.

- Find papers with NCBI E-utilities: esearch.fcgi?db=pubmed&retmode=json&retmax=40&term=<query>, then esummary.fcgi for titles. On HTTP 429, wait and retry; a 429 is not "no results". Search the gene's former symbols too.
- Cache a reference only with `just fetch-reference PMID:<id>`. Never create or edit references_cache/*.md by hand. Read the cached file and copy snippets from it. A cache that holds only the abstract cannot verify text from elsewhere in the paper. If a claim needs PMC full text, `just fetch-reference PMID:<id> --force` upgrades the cache; use it sparingly and say so in the history record.
- GeneReviews: run `just check-genereviews kb/disorders/<Name>.yaml` once the file exists, and also search PubMed with `<GENE> AND genereviews[book]` (esearch term `<GENE>+AND+genereviews%5Bbook%5D`). A spectrum or gene-scoped chapter counts. If a chapter covers the disease, fetch it, use it as the phenotype baseline, and tag it (`just tag-references kb/disorders/<Name>.yaml`).
- ClinGen: `grep -i '"<GENE>"' cache/clingen/gene_validity.csv` lists every ClinGen gene-disease validity record for the gene, with its MONDO term, mode of inheritance and classification. If a record exists, describe it accurately in the gene's notes. Record it in gene_disease_validity only when its MONDO term is this entry's disease_term, or the hearing-loss exception in CLAUDE.md applies (then fetch the CGGV: record with `just fetch-reference` and quote its row).
- Orphanet: the repository's Orphanet parser was repaired on 2026-12-26 (dismech issue 22121), so an Orphanet record may be cited again. Find the disease's ORPHA number from the MONDO term's cross-references or an OLS search (www.ebi.ac.uk/ols4/api/search?q=<disease name>&ontology=ordo), and state the query and what it returned. Then:
  - If references_cache/ORPHA_<number>.md is already on main, cite it as it is. Do not run `just fetch-reference` for it: that would rebuild it from a newer Orphanet release and change text that other entries quote.
  - If it is not on main, build it with `just fetch-reference ORPHA:<number>` and with nothing else. The first run downloads Orphanet's data files and can take several minutes; a warning that the files differ from the pinned release is expected. If the command stops with an error about a file layout or an element it does not recognise, the error is not about your entry: cite no Orphanet record and say so in your report. Read the built file before you quote it, and check that it has the sections you quote.
  - Commit only the one new ORPHA file your entry cites. Never run the full Orphanet rebuild or `just refresh-orphadata --repin`, and do not change data/orphadata/MANIFEST.yaml or any ORPHA file that is already on main.
  - A row of Orphanet's phenotype table supports that phenotype's frequency and nothing else. Never use it as the evidence on a causal (downstream) edge; see "A Frequency Row Is Not a Cause" in CLAUDE.md. Orphanet's phenotype list is a lead for completeness, not a substitute for the primary papers.
  - The committed ORPHA files cover a fraction of Orphanet, so their silence proves nothing.
- Never write that ClinGen, Orphanet or GeneReviews has no record without running the checks above, and when you do write it, give the query and its result in notes.
- Ontology terms: never write a CURIE or label from memory. Look each one up in the step you write it: grep cache/<prefix>/terms.csv, or `uv run runoak -i ols:hp search "<text>"` / `info <CURIE>` (likewise ols:go, ols:cl, ols:uberon, ols:mondo, ols:chebi, ols:ncit), or the OLS REST API at www.ebi.ac.uk/ols4/api/search?q=...&ontology=hp. Human gene CURIEs are lowercase hgnc:; `uv run runoak -i sqlite:obo:hgnc info hgnc:<n>` downloads the HGNC build once, which is fine. Do not run `just fetch-ontology-dbs`, and do not use sqlite:obo: for HP, GO, MONDO, NCIT, CHEBI, CL or UBERON (large downloads); use ols: for those.
- Genes on an animal or cell model are named in the model's own species: MGI, ZFIN, RGD and the other MOD prefixes, never the human hgnc: ID unless the model carries a human gene. Find the ID from NCBI Gene (esearch db=gene with `<symbol>[sym] AND <species>[orgn]`, then efetch db=gene&retmode=xml, which lists the MGI, ZFIN or RGD cross-reference), then run `just check-gene-namespaces-online kb/disorders/<Name>.yaml`, which checks the ID and its symbol against the Alliance and writes the cache rows to commit. Put the paper's own gene name in preferred_term and the database symbol in label. If you cannot verify an ID, leave the model's genes off.
- Leave model_mappings, allele_terms and repository_stocks off animal models: the genotype and allele records they need cannot be read from here.
- If you cannot source a term, leave term: off and keep a preferred_term. A note saying no term exists must quote the exact searches you ran and what they returned; re-run them immediately before committing.

## 6. What a good entry contains

Follow the skill's required fields, at the depth of a solid existing single-gene entry:
- name, creation_date (UTC, now), category, description, synonyms, disease_term (MONDO ID and exact label), classifications, inheritance (HPO-bound, with its own evidence).
- genetic: the causal gene (hgnc-bound), relationship type, the variant classes the literature reports, evidence.
- pathophysiology: a causal chain of atomic nodes from the gene defect to the tissue-level consequences, with ontology-bound genes, processes and cell types where real terms exist; downstream edges whose targets are bare node or phenotype names. Where the mechanism is unknown, say so with a discussions entry of kind KNOWLEDGE_GAP rather than inventing a step.
- Every downstream edge carries at least one evidence item of its own. This is now gated (`just check-causal-edge-evidence`), and a new file gets no exemption. If you cannot evidence an edge, remove the edge and attach the finding to a KNOWLEDGE_GAP discussion instead.
- phenotypes: HPO-bound, with evidence. At least the core phenotypes should be the target of a downstream edge.
- Wire each phenotype to the mechanism step that produces it, where a source says which step that is. An edge from the lesion node itself (the node that nothing points at) straight to a phenotype says only that patients with the variant have the feature, and one node that carries most of the phenotype edges asserts nothing. `just list-unexplaining-mechanisms kb/disorders/<Name>.yaml --format list` reports both, and also mechanism nodes that reach no phenotype. Read its findings as questions: add or move an edge only where a source supports the step, never to clear the report, and say in the history record what you left as it is and why.
- Two rows in one section whose names differ only in capital letters count as the same name (`just check-name-collisions`). Merge them.
- treatments, diagnosis, prevalence, animal_models / experimental_models (with modeled_mechanisms), differential_diagnoses, datasets: include each only where you have a verified source. Empty is better than padded.
- A treatment's target_mechanisms link says what the treatment does to that node. A treatment a source reports as not working, or as making a node worse, is typed NO_EFFECT or EXACERBATES with evidence on the link (`just check-treatment-effects`); do not link a treatment to a node nobody expected it to act on.
- Every snippet is an exact substring of the cached reference and actually supports the specific claim: not a title, not truncated to dodge a character. A quoted table row is copied cell by cell, signs included (`just check-table-sign-cells`). evidence_source describes the kind of study the quoted sentence reports (human, model organism, in vitro, computational); cultured cells or neurons taken from animals are IN_VITRO. reference_title is copied from the cache file's title:.
- Rare-disease literature is thin. Do not stretch one case report into a general claim; scope each assertion to what the source shows and give cohort sizes in the text where they matter.

What reviewers asked for on earlier entries (apply these up front):
- Completeness against your own main source. Reviewers blocked entries that left out features the entry's main cohort paper or GeneReviews chapter reports in 10% or more of patients. Before you finish, list every feature those sources count and check each is in the entry or deliberately left out with a reason.
- Frequency (FrequencyEnum): set it only from a sentence that states the count or proportion, quote that sentence, and give the count and cohort size in the description. Bands: OBLIGATE 100%, VERY_FREQUENT 80-99%, FREQUENT 30-79%, OCCASIONAL 5-29%, VERY_RARE 1-4%. "Almost all" or "most" supports no band. If two cohorts disagree, say so; do not pick one silently.
- Each cited paper must be about this gene's disease. A family mapped to a sibling locus, or patients with another gene in the same series, is not evidence here.
- Edge evidence must cover both ends. A quote on a downstream edge should mention both cause and effect; if one sentence does not, add a second quote from the same paper for the other end. Do not cut a quote off before the clause that carries the claim.
- A statement about all patients must not go beyond the source, and a mechanism the authors only propose is written as a proposal.
- A treatment in the entry should have the phenotype it treats in the entry too. Monitoring or surveillance is not a BEHAVIORAL modality.
- Zygosity, variant classes and variant_origin on nodes and genes must cover every reported family, not only the first. If the inheritance block records transmitted cases, the gene row must not read as always de novo.
- Split distinct findings into separate phenotypes with the most specific HPO term the source supports.
- An edge or node supported only by animal or cell work gets evidence_source MODEL_ORGANISM or IN_VITRO and directness INDIRECT. Where the model's phenotype differs from the human one, say how. Do not add a detail (a developmental stage, a dose) that no cited source states.
- When one paper reports two kinds of study (for example cells and mice), split evidence items so each carries one evidence_source.
- "Searched and found nothing" notes must quote the query verbatim and say what it returned.
- A figure that looks misprinted is quoted as printed; explain it in the explanation, never correct it inside the snippet.
- notes: are for a curator reading about the disease, not a log of your session or your environment. Process narrative goes in the history record.

What independent checks of earlier entries found (avoid these):
- Overstated mechanisms. If a source calls a mechanism "potential", "possible", "proposed" or "suggested", the entry must say so too. Do not set functional_impact_category (for example DOMINANT_NEGATIVE) or write a node as established fact on the strength of a hypothesis. Use the paper's own verb for animal-model comparisons ("seems to approximate", not "mirrors"), and RECAPITULATES only where the evidence shows a detailed match.
- Inexact counts. Write "18 individuals (PMID:...)", never "roughly a dozen". When you add counts from several papers, name the papers and show the sum.
- Phenotype terms more specific than the source. If 12 of 12 had cognitive impairment but only 4 had a formal intellectual disability diagnosis, bind cognitive impairment; if a count combines obesity and overweight, do not bind obesity.
- Unsourced negative statements ("no treatment exists", "no prevalence estimate", "no ClinGen record", "no GeneReviews chapter", "the only animal evidence is ..."). Each needs a source or the exact query and its result; otherwise leave it out.
- Unsourced generalities ("is common", "typically", "most families are consanguineous", "large doses are needed") and unsourced specifics (a cytogenetic band, a protein domain, a lab pattern, a drug no source reports for this disease, physical or occupational therapy added as standard care). Include only what a source states.
- A later paper's restatement of the founding paper's result presented as independent replication. Call a paper independent only if a different group reports new patients or data.
- Wording no source uses: "adult-onset" where the source says "late-onset", or added qualifiers such as "developmental arrest". Use the source's terms for onset, course and severity.
- Missing or wrong quote_role. Set quote_role: BACKGROUND for a sentence that restates earlier work (an introduction, an abstract's background sentence, a discussion sentence citing others, or a later paper restating the founding paper's result); REVIEW_SYNTHESIS for reviews and GeneReviews chapters, not for a case report's introduction; PRIMARY_RESULT, or nothing, where the paper reports its own finding. A background sentence about human patients inside an animal paper keeps evidence_source HUMAN_CLINICAL with quote_role BACKGROUND (CLAUDE.md, quote_role section).
- Coined synonyms or name rationales. Every synonym must come from MONDO, OMIM, Orphanet, ClinGen, GeneReviews or a cited paper; do not invent "<GENE>-related ..." variants, and do not claim a name is ClinGen's or OMIM's without checking.
- Frequencies or details attached to a narrower finding than the source counted. If a paper counts "aortic or pulmonary valve anomalies" together, a frequency on the aortic valve alone is unsupported. Likewise do not add variant classes or zygosities ("compound heterozygous", "frameshift") that no source reports.
- Causal edges no source proposes. If no paper proposes how a finding arises, leave it unconnected and attach it to a KNOWLEDGE_GAP discussion instead of inventing an edge. A mouse finding is written as a mouse finding.
- Differential diagnoses without a disease_term, bound to a narrower disease than the source names, or without a source that compares the two diseases. Bind the MONDO term the source's wording supports.
- A history record that disagrees with the final entry. Write the history details last, from the committed YAML: counts, sources, names and negative findings must match it.

What the source checks of the last batch corrected (avoid these too):
- Snippets joined from separate passages with an ellipsis. Quote one contiguous passage. Use an ellipsis only to bridge a bracketed span that the validator strips, as the dismech-references skill describes.
- Frequency bands on phenotypes whose quoted sentence states no count, bands that do not match the count (2 of 9 is OCCASIONAL), and a band below OBLIGATE where the source reports the feature in every patient of a defining series.
- A REFUTE evidence item on a phenotype that is present in some cohorts and absent in others. It exports as a statement that the disease lacks the feature. Describe the variability in the phenotype description instead.
- Details copied from the deep-research report with no primary source: a mouse allele listed as a human one, a gene alias, an age range, a protein domain, "tested in mice" for a drug tested only in cells. Every such detail needs the sentence that states it.
- "No HPO term exists" written without a search. Search OLS with several phrasings first; terms existed for nasal septum perforation, corneal degeneration and palpebral fissure shape. If a broad term is the best fit, bind it and keep the specific wording in preferred_term.
- quote_role REVIEW_SYNTHESIS on a case report's introduction (that is BACKGROUND), BACKGROUND on a paper's own finding, and evidence_source graded by the citing paper instead of by the quoted sentence.
- Notes that describe the session: which host could not be reached, which command was run, what a cache file contained. Write the fact and, for a negative finding, the query and its result.
- Negative statements that a checker cannot re-run (for example about a ClinGen dosage record, when no ClinGen dosage table is in the repository). If you cannot run the check yourself, leave the statement out.
- Features that the main cohort's own table counts in 10% or more of patients, missing from the entry. Walk that table row by row.
- A treatment recorded from general management advice with no source for this disease, and a preclinical treatment not labelled as preclinical.
- A GeneReviews overview chapter cited but not tagged: `just check-genereviews` reports CITED_UNTAGGED. Tag it, and write the note to match what the tool reports.
- An entry name changed late while the file kept the old name. Settle the name before you create the file, so that the file name, the history directory and the report file all match it.

What the repository's reviewer asked to change on the first pull requests of this run (avoid these too):
- A comparison that misstates one side. Where you contrast patients with an animal model, or this disease with another, check each side against its own source. One entry said patients, unlike the knockout mouse, have no balance problem, when the mouse paper reports no vestibular dysfunction either.
- A study's own cohort written as a count of cases in the literature. "We identified 12 variants in 16 families" is the authors' cohort; a cases-in-literature record needs a sentence that counts published cases.
- A genotype pattern that no cited case shows (compound heterozygous, de novo, mosaic). State only the zygosity the cited cases report.
- An evidence item that is true of the disease but is not about the row it sits on, such as a genetic-testing row whose only quote is about newborn screening.
- An experiment described with the wrong preparation, method or species: "in vivo" for a recording from an isolated preparation, or one experiment's method attached to another experiment's finding.
- A figure from an older paper where a later paper you also cite revises it (a normal repeat range, a case count), and a later paper's finding that qualifies the claim left out (one founder, where a later study found several origins). When two cited papers differ, give both and say which is later.
- A phenotype bound to a general term where the cited patients all have a specific type and HPO has that term (hearing impairment where the sources say sensorineural).
- A quote that is only a noun phrase, or that stops in the middle of a sentence before the words that carry the finding.
- One node covering two sites or two mechanisms, and `causal_link_type: DIRECT` on a step whose mechanism the source calls unknown.

By 02:00 UTC on 2026-12-24 the reviewer had asked for changes on 20 of the 21 pull requests it had reviewed from this run, with four to five required findings each. The kinds not yet in the lists above, most frequent first (avoid these too):
- A plain statement about patients, findings or mechanism that misreports or reverses its source (8 of 20 pull requests). For every sentence of every description and explanation, re-read the cited passage and check four things: who was studied, which way the effect goes, how many, and how strongly the authors put it.
- Content other than phenotypes that the cached sources give and the entry lacks: surveillance or management advice, course and cause of death, genotype-phenotype correlation, functional data on the variants, features that separate the disease from a differential diagnosis.
- A caveat or confounder that the cited source itself states, left out of the claim it weakens.
- A variant list that is incomplete, counts one variant twice under two transcripts, or labels a variant wrongly.
- A variant classification or gene-disease validity grade stated more strongly than its source, or attributed to a body that did not assign it.
- A feature reported by a cited case report or abstract outside the main cohort, left out without a reason.
- A cell type or diagnostic procedure bound to a broader term than an available one.
- A history record that claims completeness ("nothing in the main cohort is missing") or states a fact that the entry or the sources contradict. Say what you compared and what you left out, and make no blanket claim.

A second set of 24 reviews (23 asked for changes, about four required findings each) added these kinds (avoid these too):
- A GO function or process term, a cell-type term or a treatment term that is wrong, that points the wrong way (the modifier or the direction of the effect disagrees with the source), or that is broader than an existing exact term (7 pull requests). Check these bindings the way you check phenotype terms: look the term up, read its definition, and compare the term and its modifier with the source sentence.
- A primary paper on the disease, its patients or a model of its gene that PubMed returns and `just fetch-reference` can cache, left out or called unobtainable (4 pull requests). Search PubMed for every primary paper on the disease and on models of the gene, and fetch each with `just fetch-reference PMID:<id>`. If the cached record is abstract-only, the paper is in PubMed Central and a claim needs its full text, use `just fetch-reference PMID:<id> --force` as CLAUDE.md describes. Never call a paper unobtainable because a web page refused you: give the cached record's `content_type`. For each primary paper you do not use, give the reason in the history record.
- A causal edge that the sources support as well as the edges already in the entry, missing (2 pull requests).
- A history record that disagrees with the branch: the preflight result, whether a citations sidecar was produced, how the edges are typed, which features have a quotable source. Take each such statement from the command output or the file in the step you write it.

A pre-edit hook may validate disorder YAML when you write it. If it blocks a write, fix the content; do not work around it.

## 7. Validate

After each substantial edit:
just validate kb/disorders/<Name>.yaml
just count-verified-snippets kb/disorders/<Name>.yaml
just validate-terms kb/disorders/<Name>.yaml

When the entry is complete (the list under "Run whole-repo gates" in CLAUDE.md is authoritative if it differs from this one):
just check-folded-hyphens && just check-folded-yaml && just check-snippet-length
just check-title-snippets && just check-snippet-grading kb/disorders/<Name>.yaml
just check-table-sign-cells kb/disorders/<Name>.yaml
just check-reference-titles && just check-retired-support-prose
just check-environmental-evidence
just check-duplicate-keys kb/disorders/<Name>.yaml
just check-block-scalar-comments kb/disorders/<Name>.yaml
just check-enum-values kb/disorders/<Name>.yaml
just check-delivery-system kb/disorders/<Name>.yaml
just check-treatment-effects kb/disorders/<Name>.yaml
just check-entity-refs kb/disorders/<Name>.yaml
just check-logical-rules kb/disorders/<Name>.yaml
just check-causal-targets kb/disorders/<Name>.yaml
just check-causal-edge-evidence kb/disorders/<Name>.yaml
just check-name-collisions
just check-shared-disease-terms
just check-gene-activity-grounding     (takes no file argument)
just check-coarse-phenotypes kb/disorders/<Name>.yaml
just check-qualifier-terms kb/disorders/<Name>.yaml
just check-gene-namespaces
just check-model-mappings && just check-model-alleles
just check-gene-validity
just list-disconnected-phenotypes kb/disorders/<Name>.yaml
just list-unexplaining-mechanisms kb/disorders/<Name>.yaml --format list
just list-frequency-only-edges kb/disorders/<Name>.yaml --format list
just list-unevidenced-phenotypes kb/disorders/<Name>.yaml
just animal-evidence-without-model kb/disorders/<Name>.yaml --format list   (an animal paper you cite as evidence may belong in animal_models with a link to the node it informs)
just check-genereviews kb/disorders/<Name>.yaml
just list-background-citations kb/disorders/<Name>.yaml
just check-unsuccessful-research
just normalize-cache && just check-cache-order && just check-term-cache-integrity
just validate-disorders kb/disorders/<Name>.yaml   (the authoritative gate; slow; run once at the end)

The `list-` and `animal-evidence-without-model` commands are reports, not gates: they exit 0 whatever they find, and each finding is a question to answer from the sources. Fix what your entry caused. Never edit a tests/*_baseline.txt file to admit a finding. If a whole-repo gate fails on something that is not yours (it would fail on untouched main too), leave it and say so in your report, naming the files it flags. Never claim a check passed that did not finish.

Then add one history record and validate it:
just new-history --kind disorder --slug <Name> --event CREATE --outcome changed --summary "Create: <Name>" --agent-tool claude-code --sections <comma-separated sections you wrote> --issue <ISSUE>
Leave `--details` off the command: it then writes the line "TODO: replace with curation/review notes." into the record's `details` field. Open the printed file and replace that line with your details text, using your file-editing tool and keeping the indentation of the block. Then:
just validate-history <printed path>

The details must record: the deep-research recipe (the command and provider, without its --model value) and report file name, the preflight-dr result, and what the report added or got wrong (or, if both runs failed, that they failed and why); where the entry name is established; the ClinGen, Orphanet and GeneReviews lookups and their results; the reviewer's content-completeness result for each of its eight dimensions (phenotypes, subtypes, pathophysiology, treatments, genetics and variants, biomarkers and diagnostics, references, overall), judged against the report and the primary literature; what you left out and why; how the entry was validated; and the limits a checker should know: thin sources, terms left unbound, mechanisms that are only proposed, anything you could not verify. The session that checks your entry reads this record as your account of the work. Provenance only, no model name.

If the permission system refuses a command, do not retry it by another route (for example by writing the file by hand). Say so in your report.

## 8. Commit and push

- Before staging, delete every references_cache/ file the final entry does not cite, including caches the research run's reference validation fetched for the report. Re-derive the cited list from the YAML right before you do it, and re-run `just count-verified-snippets` afterwards.
- Stage only these, by explicit path: kb/disorders/<Name>.yaml and history/disorders/<Name>/...; the deep-research report, its .citations.md sidecar and its _artifacts folder if one was produced; the references_cache/*.md files the entry cites; the cache/**/*.csv changes validation produced; the stub deletion (git rm <STUB>).
- Never git add -A or git add .. Never stage terms_cache/, tmp/, pages/, app/ or dashboard/, and nothing in research/ other than this entry's report files.
- Check git status --short and git diff --cached --stat before committing: nothing unrelated, and no modified tracked references_cache/ file other than a deliberate --force upgrade you report.
- Commit message: a short subject (Curate <disease name> (<MONDO>)), a one-paragraph body, then the attribution lines your harness specifies.
- Final conflict check, then push:
  just preflight-claim-conflict <MONDO> --self-issue <ISSUE> --self-branch <BRANCH>
  git push -u origin <BRANCH>
  If the conflict check names a competing claim or PR, do not push; report it. Retry the push up to four times on network errors only.
- After pushing, re-run `just count-verified-snippets kb/disorders/<Name>.yaml` on the committed tree.

## 9. Report back

When you finish, or if you stop early for any reason, send exactly one message to the orchestrating session with the send_message tool (session_id: <ORCHESTRATOR>). If you have no send_message tool, end with the same report as your final message instead. Plain text, under 150 words:
1. Outcome: Disease entry created / resolved as subtype / grouping / out of scope / blocked, with the entry file path and name.
2. Commit SHA, branch, and whether the push succeeded.
3. Deep research: whether a report was committed, and the preflight-dr result.
4. Counts: pathophysiology nodes, phenotypes, evidence items, snippets verified out of total.
5. Any gate that failed or did not run, with the reason.
6. Anything that needs a decision from a person, one line each.

The full account belongs in the history record, not in this message. Do not paste the YAML. Do not report success for anything you did not verify.
