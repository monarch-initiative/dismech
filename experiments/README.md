# experiments/

Curation-methodology experiments: measurements *about* the knowledge base rather
than content *of* it.

Nothing here is part of the KB. Files in this tree are deliberately outside
`kb/disorders/`, `kb/modules/`, and `kb/groupings/` so that no validator,
`just` recipe, or test in `tests/test_data.py` picks them up — several are
snapshots of Disease entries that would otherwise collide on the unique-`name`
check.

This is also not `research/`, which per `CLAUDE.md` holds deep-research provider
outputs consumed as curation inputs. An experiment here may *cite* a report in
`research/`, but its own artifacts live in this tree.

## Layout

Each experiment *type* gets a subdirectory holding its shared tooling and an index
`README.md`. Within that, each individual run gets its own subdirectory containing
its inputs and a `FINDINGS.md` stating what was measured, how, and what the limits
of the measurement are. Scripts that compute metrics are committed alongside, so
numbers can be regenerated rather than trusted.

| Experiment | Question | Runs |
|---|---|---|
| [`interannotator/`](interannotator/) | How much of a dismech entry is determined by the evidence, and how much by the curator? Each run curates one disease twice, independently, and measures where the versions agree. | 1 |
| [`entry_growth/`](entry_growth/) | How does one entry grow as it is curated? Each run measures a single entry at every commit that touched it, up to a pinned commit, and separates commits about that entry from sweeps across the knowledge base. | 1 |
| [`human_gi_bpm/`](human_gi_bpm/) | Does Between-Pathway-Model mining (GIDEON-style compensatory-pathway search) transfer from yeast to the Billmann 2026 human HAP1 genetic interaction map, and do the module pairs land on dismech-curated disease genes? | 1 |
| [`biomni_lead_exploration/`](biomni_lead_exploration/) | Starting from a Biomni Target Atlas lead, which drugs act on a disease's recorded or proposed mechanisms and have never been tried in it? Open Targets and ClinicalTrials.gov give the candidate table; OpenScientist assesses selected candidates. | 3 |
| [`blinded_hypothesis_recovery/`](blinded_hypothesis_recovery/) | Can a deep-research provider independently reach a mechanistic hypothesis proposed elsewhere, without being told it? Each run hides a reference hypothesis from the prompt and scores what comes back against a rubric fixed in advance. | 1 |
| [`module_review/`](module_review/) | Is each mechanism module in `kb/modules/` logically correct, biologically useful and coherent alongside its siblings? Each run reads every module in thematic batches against a fixed rubric and records findings a script can tally. | 1 |
| [`evidence_claim_adjudication/`](evidence_claim_adjudication/) | When the evidence–claim checker flags an assertion, how often is there a defect a curator would repair, and what does it miss? Each run judges every pair of one entry, apart from a declared exclusion, blind at a pinned commit, freezes the verdicts, and only then joins them to the Jev classifier's labels. | 1 |
