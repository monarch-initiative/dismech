---
provider: claude_code
run_kind: manual_literature_sweep
cached: false
date: '2026-12-23'
disease_name: PASS syndrome
mondo_id: MONDO:0958256
category: Complex
causal_genes: none identified
synonyms: pyoderma gangrenosum-acne-hidradenitis suppurativa-ankylosing spondylitis syndrome; PG-acne-HS-SpA syndrome
records_hits: 24
records_screened: 22
records_found: 3
records_cited: 3
---

# PASS syndrome: manual literature sweep

A manual sweep for a new knowledge base entry, run through PubMed E-utilities
and this repository's own files. No automated research provider was used.

## Why this disease

PMID:43218546 came out of the daily high-impact journal sweep and had been
deferred once for want of PMC full text. It opened as green open access on 23
December 2026. The syndrome had no entry here, which puts it in the top tier of
the ranking, and its four neighbours all do: `Hidradenitis_Suppurativa`,
`Pyoderma_Gangrenosum`, `PAPA_Syndrome` and `SAPHO_Syndrome`. It was a hole in a
populated neighbourhood.

## Searches

1. **Journal window.** The eleven target journals by entry date, 21 to 23
   December 2026: 18 records, 8 new to the ledger, all 8 titles read and logged.
2. **Deferred re-check.** Seven deferred candidates re-checked for PMC
   availability. This one and PMID:43218505 had opened; five had not.
3. **Repository survey.** `ls kb/disorders/ | grep -i -E
   "hidradenitis|pyoderma|PAPA|SAPHO|PASS"` and `grep -rl "PASS syndrome"
   kb/` — four neighbouring entries exist and **none of them mentions PASS
   syndrome at all**, so there was nothing here to contradict or extend, and no
   curation stub.
4. **Structure survey.** The four neighbours were read for category, parents and
   sections. `SAPHO_Syndrome` is the closest analogue, being `category: Complex`
   with `parents: [Autoinflammatory Syndrome]` and no causal gene, and this
   entry follows it.
5. **Ontology lookups.** MONDO:0958256 was confirmed to carry "PASS syndrome" as
   a synonym before being bound. The HP terms were taken from the repository's
   caches or checked against OLS.

**An earlier version of this file argued that no further search for primary
cases was needed**, because the cited paper is a PRISMA-S systematic review that
screened 1050 titles across three databases. That argument was wrong, and the
review of the first pull request proved it. A systematic review pools what its
included studies report; its summary does not carry every measurement in them.
Searching the primary literature found two papers that change the entry:

6. **`Leuenberger M[au] AND pyoderma`** — 1 hit, title read. PMID:26919742,
   *PASS Syndrome: An IL-1-Driven Autoinflammatory Disease* (Dermatology 2016).
   A PASS patient with raised serum IL-1beta during exacerbation, sterile
   neutrophilic skin infiltrates, a rapid response to anakinra, and **no PSTPIP1
   mutation on sequencing**. Only the abstract is cached; it carries all four
   facts.
7. **`pyoderma gangrenosum acne suppurative hidradenitis ankylosing spondylitis
   interleukin`** — 5 hits, all titles read, which returned the same paper.
8. **Repository grep for a cached PASS reference.** `DOI:10.3389/fimmu.2023.1341680`,
   La Bella et al., *The pyrin inflammasome*, Frontiers in Immunology 2024, was
   already in `references_cache/` and names PASS eight times. It reports a
   variant of unknown significance in NLRP3 in a 20-year-old man with severe
   axillary and perineal hidradenitis, bilateral sacroiliitis and pyoderma
   gangrenosum, a PASS patient who responded to secukinumab and is probably the
   same one the systematic review counts, and overexpressed IL-1beta, IL-17 and
   TNF-alpha across the pyoderma gangrenosum spectrum, a statement that is about
   pyoderma gangrenosum and PASH rather than PASS.

## What was found and cited

- **PMID:43218546** (Orphanet J Rare Dis 2026, PMC13891324, full text). The
  principal source, cited alongside PMID:26919742 and
  DOI:10.3389/fimmu.2023.1341680. Twelve patients in seven reports; source for
  the case definition, the demographics, every frequency, the treatment record
  and the open
  classification question.

## What the source does not support, and the entry does not claim

- **No causal gene.** The review states that mutations have been identified in
  PAPA, PAPASH and PASH and that none specific to PASS has been found. The entry
  carries no causal gene record.
- **The mechanism has one measurement behind it, not none.** An earlier version
  of this file said no cytokine had been measured in any PASS patient. That was
  wrong: the 2016 case report gives raised serum IL-1beta during a flare,
  sterile neutrophilic infiltrates on histology, and a rapid response to
  anakinra in the same patient. The molecular node is `PROVISIONAL` on the
  strength of that one patient, and the entry says what a single uncontrolled
  measurement can and cannot carry. TNF-alpha and IL-17 are named on the node
  from therapeutic response alone, which the node states.
- **Denominators.** CRP, ESR and the white count each have a denominator of five
  reported patients, not twelve, and HLA-B27 a denominator of six. The review's
  abstract gives these as 100%, 80%, 60% and 33.3%. Each phenotype row and the
  entry's notes say which denominator it uses, and those percentages are not
  recorded as rates for the syndrome.
- **Table 1 settles the denominators, and the first version of this entry did
  not use it.** The table is in the cached text and gives location described in
  10 of 12, Hurley stage in 10 of 12, blood results in 5 of 12 and HLA-B27 in 6
  of 12. So the abstract's 33.3% for upper-extremity pyoderma gangrenosum is
  three of ten and was never inconsistent, and Hurley stage III at 80% is eight
  of ten rather than of the series. The table does carry one slip of its own:
  male sex is printed as "8/12 (75%)", and eight of twelve is 67%. It also
  supplies the sacroiliac counts, 8 of 12 across three rows, and peripheral
  joint involvement in 4, neither of which appeared in the first version.
- **The label mismatch.** MONDO's label names ankylosing spondylitis; the
  sources say spondyloarthritis, which is broader, and the review could tell
  radiographic from non-radiographic disease in only three patients. The binding
  is still right and the notes record the mismatch.

## Leads not taken

- **The remaining primary case reports.** Two primary sources are now cited
  directly, PMID:26919742 and the 2024 pyrin-inflammasome review, but neither is
  confirmed to be among the systematic review's seven included studies: that
  list is only in its Additional file 1, which the cached text carries by
  reference and which could not be fetched. The rest are named in the review's
  prose (Bruzzese 2012, Kirmizer, Saternus and others). Fetching each would give per-patient
  detail that Table 1 summarises. After the first review, this is a real gap
  rather than a deliberate omission, and the next pass on this entry should work
  through them.
- **Cross-references from the four neighbouring entries.** None mentions PASS.
  Adding a differential line to `Hidradenitis_Suppurativa`,
  `Pyoderma_Gangrenosum`, `PAPA_Syndrome` and `SAPHO_Syndrome` would pull four
  more entries into CI scope and belongs in its own change.
- **PAPASH and PASH** have no entries here either, and the review names both.
  They are separate curation leads.
- **Orphanet's own record** is the source of the prevalence figure the review
  quotes. The entry attributes it to Orphanet through the review rather than
  citing Orphanet directly.

## Honest limits

- Three sources now, one of them a review of twelve patients, one a single
  case report and one a review of a different subject that mentions PASS in
  passing. Quotes are graded against what each paper itself did: the review's
  pooled counts are `PRIMARY_RESULT`, its comparisons with the wider literature
  are `REVIEW_SYNTHESIS`, what it recounts of the definition and prevalence is
  `BACKGROUND`, and the 2016 case's own findings are `PRIMARY_RESULT`.
- The first version of this entry rested on the review alone and asserted two
  absences from it, a measured cytokine and any tested gene, that the primary
  literature contradicts. Both are corrected above. The lesson is the one this
  project keeps relearning: do not assert an absence without searching for it,
  and a systematic review is not a substitute for that search.
- Twelve patients, and three of them may not have the syndrome at all. The
  review leaves open whether its three undifferentiated-spondyloarthritis
  patients should be classified as PASS, and the entry holds that as a knowledge
  gap. Which figures would move is not uniform: those taken from all twelve
  would change, while the laboratory, HLA-B27, lesion-location and Hurley
  figures have their own smaller denominators.
- The review's search closed in March 2026 and this entry was written in
  December 2026. Any case reported in between is missing from both.
- The two reviews define the syndrome differently. The systematic review
  requires all four features; the 2024 pyrin-inflammasome review says "with or
  without hidradenitis suppurativa". This entry follows the systematic review and
  makes hidradenitis obligate, and the notes record the disagreement.
- Line breaks in a cached PDF do not stop a quote. The validator collapses
  whitespace, so a sentence that wraps can be quoted whole; what does break a
  quote is a bracketed reference marker such as "[ 36 ]", which the validator
  strips. Bridge those with " ... ". The first version of this entry gave the
  line-break excuse for two quotes cut short, and it was wrong.
