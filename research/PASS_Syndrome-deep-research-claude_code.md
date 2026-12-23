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
records_hits: 18
records_screened: 15
records_found: 1
records_cited: 1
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

No further PubMed search for primary cases was run, and that is deliberate. The
cited paper is itself a PRISMA-S systematic review completed in March 2026 that
screened 1050 titles, 52 abstracts and 14 full texts across PubMed, Scopus and
Web of Science, and found nothing more on screening the reference lists of the
articles it included. A fresh search by one curator would not improve on that,
and the nine months since its search date are recorded as a limit below rather
than papered over with a thin query.

## What was found and cited

- **PMID:43218546** (Orphanet J Rare Dis 2026, PMC13891324, full text). The only
  source. Twelve patients in seven reports; source for the case definition, the
  demographics, every frequency, the treatment record and the open
  classification question.

## What the source does not support, and the entry does not claim

- **No causal gene.** The review states that mutations have been identified in
  PAPA, PAPASH and PASH and that none specific to PASS has been found. The entry
  carries no causal gene record.
- **No mechanism measurement.** No cytokine assay, biopsy cytokine profile or
  functional study is reported in any of the twelve patients. The molecular node
  is `HYPOTHETICAL` and rests entirely on which drugs worked.
- **Denominators.** CRP, ESR and the white count each have a denominator of five
  reported patients, not twelve, and HLA-B27 a denominator of six. The review's
  abstract gives these as 100%, 80%, 60% and 33.3%. Each phenotype row and the
  entry's notes say which denominator it uses, and those percentages are not
  recorded as rates for the syndrome.
- **An internal inconsistency.** The abstract gives upper-extremity pyoderma
  gangrenosum as 33.3%, while the results report three cases, which is 25% of
  twelve. The case counts are used and the percentage is not.
- **The label mismatch.** MONDO's label names ankylosing spondylitis; the
  sources say spondyloarthritis, which is broader, and the review could tell
  radiographic from non-radiographic disease in only three patients. The binding
  is still right and the notes record the mismatch.

## Leads not taken

- **The seven primary case reports** behind the review (Bruzzese 2012, Kirmizer,
  Saternus and four others) are named in the review's prose but not listed in
  the cached text, which carries its Additional file 1 by reference only.
  Fetching them individually would give per-patient detail the review's Table 1
  summarises, and is a follow-up rather than a gap in this entry.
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

- One source, and it is a review. Every quote is graded against what the review
  itself did: its pooled counts are `PRIMARY_RESULT`, its comparisons with the
  wider literature are `REVIEW_SYNTHESIS`, and what it recounts of the
  syndrome's definition and prevalence is `BACKGROUND`.
- Twelve patients, and three of them may not have the syndrome at all. The
  review leaves open whether its three undifferentiated-spondyloarthritis
  patients should be classified as PASS, and the entry holds that as a knowledge
  gap because every percentage in it depends on the answer.
- The review's search closed in March 2026 and this entry was written in
  December 2026. Any case reported in between is missing from both.
