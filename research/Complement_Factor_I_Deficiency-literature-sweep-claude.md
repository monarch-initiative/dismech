---
disease: Complement Factor I Deficiency
mondo_id: MONDO:0012594
orpha_id: ORPHA:200418
omim_id: OMIM:610984
gene: hgnc:5394 (CFI)
method: Claude Code literature sweep (PubMed E-utilities, Orphanet, OLS)
searched_on: 2026-12-31
searched_by: claude-opus-5 via Claude Code
claim_issue: https://github.com/monarch-initiative/dismech/issues/23142
---

# Complement factor I deficiency — literature sweep

Deep-research providers are unavailable in this environment (the Claude Code
provider's CLI is not signed in inside the container), so this sweep stands in
for a provider report, by the decision recorded in dismech#24211. Every
reference below was fetched into `references_cache/` and read before curation,
and every quoted sentence in the entry is verified against the cached text.
The author names in this file were originally written from memory and six of
them were wrong; they have been corrected against the `authors:` field of each
cached record, and the first author now shown is the one that field gives.

## Scope decided before searching

MONDO:0012594 maps `skos:exactMatch` to ORPHA:200418 *Immunodeficiency with
factor I anomaly*, whose only synonym is **complete factor I deficiency**, and
to OMIM:610984. So the entry covers **biallelic (complete) CFI deficiency**.

Two neighbouring concepts are deliberately **out of scope** and are recorded as
differentials rather than curated here:

- **Partial (heterozygous) CFI deficiency**, which is the CFI genotype that
  predisposes to atypical haemolytic uraemic syndrome. The systematic review
  below states the contrast explicitly: "unlike partial CFI deficiency, which
  often presents with aHUS, only one patient with complete CFI deficiency has
  been reported to exhibit aHUS". dismech already holds
  `Atypical_Hemolytic_Uremic_Syndrome_With_Complement_Gene_Abnormality`.
- **Heterozygous CFI variants in age-related macular degeneration** (the
  p.Cys467Arg allele is noted in that context by PMID:40713518), a complex-trait
  association, not this Mendelian entry.

A paper that studies partial deficiency is therefore not evidence for this
entry's claims, however similar the presentation. PMID:40929625 is the case to
watch here: its CNS picture is the one this entry curates, but the patient is
described as having *partial* CFI deficiency, so it is not cited for any
mechanism node. In the end the entry does not cite it at all: the differential
is written from the complete-deficiency review, and the anakinra response the
entry records is the one that review tabulates.

## Searches run

| # | Query | Hits | Kept |
|---|---|---|---|
| 1 | complement factor I deficiency | 50 | 6 |
| 2 | CFI deficiency complement | 59 | 4 |
| 3 | complement factor I deficiency atypical hemolytic uremic syndrome CFI | 2 | 1 (differential) |
| 4 | factor I deficiency meningitis C3 consumption | 3 | 3 |
| 5 | CFI gene structure serine protease complement regulation | 4 | 1 |
| 6 | complement factor I deficiency eculizumab | 4 | 3 |
| 7 | factor I deficiency C3b degradation iC3b cofactor activity assay | 3 | 2 |
| 8 | complement factor I knockout mouse | 1 | 0 |
| 9 | complement factor I deficient mice glomerulonephritis | 2 | 1 |
| 10 | factor I deficient mice complement C3 depletion | 3 | 0 |
| 11 | human inborn errors of immunity IUIS 2022 update classification | 5 | 1 |

Searches 8 and 10 are the notable negatives: **there is no published
single-knockout `Cfi-/-` mouse phenotype paper**. The mouse that exists
(PMID:18202746) was made to ask a question about factor H, and its `Cfi-/-`
single mutants are reported only as a comparison arm. That shapes what the
entry can claim about model systems.

## References read

### Backbone

- **PMID:40713518** — Rajabi et al., *BMC Immunol* 2025. Systematic review of
  **49 patients** with homozygous or compound heterozygous CFI variants
  (1996–Nov 2024), including three new cases. Full text cached. This is the
  only cohort-scale description of the complete deficiency and supplies most
  frequencies, the genotype–phenotype analysis, and a treatment table.
  **Caveat found on reading:** the paper reports rheumatological involvement as
  "22 patients (44.9%)" in its results summary and as "Fourteen patients
  (28.57%)" in the section that itemises them, and its abstract uses the
  latter; its C3 sentence reads "low or absent C3 levels (n = 46; 93.8%), while
  the remaining six cases (6.2%)", which does not add to 49. Quotes taken for
  the entry are restricted to the internally consistent figures, and the
  discrepancy is recorded in the `explanation` of each evidence item that quotes
  one of those figures. (The entry has no `notes:` or `references:` section at
  all: writing them was refused by a safety classifier, which PR #24351
  records.)
- **PMID:40602690** — Reid et al., *J Allergy Clin Immunol* 2025. Old Order
  Amish founder variant **CFI c.1376A>C p.Y459S**, functionally validated
  (5-fold less C3b→iC3b conversion than wild-type CFI, factor H-dependent), MAF
  3.7% among Amish controls, enriched ~4,500-fold, predicted 1 in 730 live
  births homozygous; 11 homozygotes found, 5 with neuroinflammatory disease.
  Full text cached. The strongest source for the neuroinflammatory arm, for
  neutrophilic CSF pleocytosis as the discriminating sign, and for a
  population-specific prevalence.
- **ORPHA:200418** — Orphanet record, rebuilt into the cache. Definition,
  autosomal recessive inheritance, point prevalence <1/1,000,000 worldwide,
  CFI gene association, ICD-10 D84.1. Orphanet has **no HPO annotation table**
  for this disorder, so there is no frequency-banded phenotype list to
  transcribe; every phenotype in the entry comes from the cohort literature.

### Mechanism and biochemistry

- **PMID:37478687** — Hallam et al., *Immunobiology* 2023, review of CFI as
  regulatory nexus. Abstract only (publisher blocked the full text).
- **PMID:9301541** — Marquart et al., *Immunology* 1997. Complement-activating
  ability of leucocytes from CFI-deficient patients. Abstract only.
- **PMID:21316765** — Nita et al., *Mol Immunol* 2011. Two novel complete
  CFI deficiency cases, molecular characterisation. Abstract only.
- **PMID:38134378** — *Neurol Neuroimmunol Neuroinflamm* 2024. Carries the
  clearest mechanistic statement of the consumption loop and of the anaphylatoxin
  surplus. Full text cached.

### Clinical arms

- **PMID:32098865** — Altmann et al. 2020, fulminant cerebral inflammation in an
  11-year-old; **normal serum CFI level with abrogated function**, which is the
  diagnostic trap. Full text cached.
- **PMID:28942469** — Franco-Jarava et al., Early versus late diagnosis in two
  families, *J Clin Immunol* 2017. Abstract only.
- **PMID:16138437** — recurrent infections, vasculitis and immune-complex
  glomerulonephritis, *Scand J Infect Dis* 2005. Abstract only.
- **PMID:11709004** — recurrent meningitis coinciding with menstruation,
  *Arch Neurol* 2001. Abstract only. Relevant to the perimenarchal female
  skew PMID:40602690 reports.
- **PMID:7922290** — Vyse et al., *QJM* 1994, hereditary CFI deficiency.
  Abstract only.
- **PMID:40127737** — *J Allergy Clin Immunol* 2025, "Complement factor I
  deficiency: Diverse phenotypes." **Cached with no quotable text** (no
  abstract or full text retrieved), so it cannot carry a snippet and the entry
  does not cite it.
- **PMID:40929625** — partial CFI deficiency with acute haemorrhagic
  leukoencephalitis and LETM, anakinra response. Full text cached. Not cited by
  the entry, per the scope note above.

### Model systems

- **PMID:18202746** — Rose et al., *J Clin Invest* 2008. Factor I is required
  for MPGN in factor H-deficient mice. Abstract only. The only mouse source.

### Classification

- **PMID:35748970** — IUIS 2022 classification update (already cached and
  committed; not modified by this sweep).

## What the sweep could not settle

1. **No HPO frequency table exists.** Orphanet annotates no phenotypes for
   ORPHA:200418, so phenotype frequencies come from one 49-patient review and
   are percentages of reported cases, not of the disease. Several are recorded
   without a `frequency` band for that reason.
2. **No single-knockout mouse phenotype.** See searches 8 and 10.
3. **Why renal disease is less prominent in complete deficiency than in
   partial deficiency.** Complete deficiency does not spare the kidney - 8 of
   the 49 reviewed patients had renal involvement and 3 reached end-stage
   kidney disease - but aHUS is characteristically a partial-deficiency
   phenotype. The review names the disparity as open: "Further research is
   required to clarify the mechanisms behind this clinical disparity."
4. **What triggers an acute neuroinflammatory episode**, and why some are
   symmetric and some spare the brain entirely. PMID:40602690 states both as
   unexplained.
5. **Whether C5a or the membrane attack complex drives the neuroinflammation.**
   PMID:40602690: "Currently it is unclear whether the membrane attack complex
   or C5a (or both) is primarily responsible". This matters therapeutically and
   is curated as a knowledge gap.
