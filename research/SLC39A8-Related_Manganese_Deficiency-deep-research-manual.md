---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-31T18:30:00Z'
end_time: '2026-12-31T19:25:00Z'
duration_seconds: 3300.0
citation_count: 8
notes: >
  Manual literature review compiled by hand from PubMed, Consensus and the
  reference cache, for a new dismech entry on SLC39A8-related manganese
  deficiency. No automated deep-research provider was used. The 2026 cohort
  paper and the three earliest clinical reports are cached as abstracts only;
  the three mechanism papers and the mouse paper are cached as full text.
  Every cited PMID was checked against its cached record, and every quote used
  in the entry was taken from the cache rather than retyped.
---

## Question

Is there enough published evidence for a dismech entry on SLC39A8-related
manganese deficiency, and what does the literature support about its genetics,
mechanism, phenotype, biomarkers and treatment?

## Output

# SLC39A8-related manganese deficiency: manual literature review

## Why the entry was written now

PMID:43101988 (Genet Med, 2026) assembles 31 individuals, the largest cohort to
date, and widens the phenotype from the severe multisystem disorder first
described to a spectrum that reaches isolated ataxia. The knowledge base had no
entry for the condition, and `stubs/SLC39A8-CDG.yaml` lists it as an open
curation target with MONDO:0014746 and hgnc:20862 already resolved. The paper
came out of the 60-day journal sweep of 2026-12-31 as the highest-ranked
candidate in tier (a), disorders with no knowledge-base entry.

## Disease framing

Three things set the framing of the entry.

1. The condition has two names in the literature. It was described in 2015 as a
   congenital disorder of glycosylation, type IIn, and the MONDO class is still
   SLC39A8-CDG. The 2026 cohort titles it SLC39A8-related manganese deficiency,
   which the entry follows, keeping SLC39A8-CDG as the first synonym and as the
   bound disease term.
2. Two 2015 reports describe it independently and from different angles.
   PMID:26637978 (Boycott) describes eight individuals as an intellectual
   disability and cerebellar atrophy syndrome with low blood manganese and zinc
   and renal wasting of both. PMID:26637979 (Park) describes it as a
   glycosylation disorder and names beta-1,4-galactosyltransferase as the
   enzyme whose loss of cofactor explains the glycosylation defect.
3. PMID:27995398 (Riley) adds the Leigh-like presentation, which is what makes
   the condition a mitochondrial disease as well as a glycosylation one.

## Mechanism, and what is measured where

The chain the entry records runs: biallelic variants, to retention of ZIP8 in
the endoplasmic reticulum, to failed cellular manganese uptake, to systemic
manganese deficiency, and from there along two arms.

- The glycosylation arm. Manganese is the cofactor of
  beta-1,4-galactosyltransferase, so its shortage gives hypogalactosylated
  N-glycans and a type II transferrin pattern where transferrin is abnormal.
- The mitochondrial arm. Manganese is the cofactor of MnSOD, so its shortage
  reduces superoxide scavenging, and the cells show oxidative stress with lower
  ATP production, membrane potential and respiration.

What is measured in patients: blood manganese, transferrin isoforms, the serum
N-glycome, brain MRI, and in one patient respiratory chain enzymology.

What is measured in cells: PMID:29453449 expressed four patient genotypes in HeLa
cells, three from the glycosylation presentation and one from the Leigh-like
presentation. All four failed to reach the cell surface, were held in the
endoplasmic reticulum, abolished radiolabelled manganese uptake, lowered
mitochondrial manganese, and reduced MnSOD activity by about a fifth to about
two thirds. Knockdown reproduced the same pattern. This is the strongest
evidence in the entry, and it is in vitro.

What is measured in the mouse: PMID:39435657 deleted Slc39a8 in neurons. Brain
manganese fell about a quarter, worst in the cerebellum, with zinc and iron
unchanged; the cerebellum was malformed, Purkinje cells were fewer, granule-cell
precursors proliferated less and more cells died, and Purkinje dendrites were
shorter and less spiny. The mice had motor dysfunction.

## What the sources do not settle

- Whether patients with the glycosylation presentation have mitochondrial
  dysfunction. The cell work predicts they do; PMID:29453449 says plainly that
  this is unknown, and respiratory chain measurements exist for one patient
  only, who had the Leigh-like picture.
- What decides severity. PMID:43101988 establishes no genotype-phenotype
  correlation, and PMID:32852845 reports that transferrin glycosylation varies
  even between patients homozygous for the same allele.
- Why transferrin can be normal. PMID:32852845 calls the reason unclear and
  offers the liver origin of transferrin and the differing manganese affinity of
  individual glycosyltransferases; it argues against differential splice-isoform
  expression.
- Whether treating before symptoms begin prevents damage. One individual in the
  2026 cohort was treated presymptomatically and improved most strikingly. One
  individual is an observation, not evidence of prevention.

## Treatment

Sixteen of the 31 individuals were treated with manganese: most reached
biochemical normalisation and many improved clinically. PMID:28749473 gives the
only detailed protocol in the cache, 15 and 20 mg of manganese sulfate per
kilogram per day in two patients, with every measured enzyme dysfunction
resolving and improvement in motor abilities and hearing, and it states that
blood manganese and glycosylation must be monitored because manganese in excess
is neurotoxic. Oral galactose was the earlier treatment and normalised
glycosylation in the first report, but it addresses the glycosylation arm alone.

## Diagnostic point worth carrying

PMID:32852845 reports two patients with low or undetectable blood manganese and
a Leigh-like MRI whose transferrin studies were normal by both high-performance
liquid chromatography and isoelectric focusing, so neither met the diagnostic
criteria for a congenital disorder of glycosylation; mass-spectrometry glycomics
found the disease pattern in both. The authors state that transferrin analysis
cannot be used to rule the diagnosis out.

## Sources

All eight are in `references_cache/`.

| PMID | What it contributes | Cached as |
| --- | --- | --- |
| 43101988 | Cohort of 31, phenotypic spectrum, two recurrent alleles, treatment outcomes | abstract only |
| 26637979 | First glycosylation description, names beta-1,4-galactosyltransferase, galactose treatment | abstract only |
| 26637978 | Founding cohort of eight, clinical features, low blood and raised urine manganese and zinc | abstract only |
| 27995398 | Leigh-like presentation, respiratory chain findings, proposes MnSOD | abstract only |
| 28749473 | Manganese therapy in two patients, dose, monitoring | abstract only |
| 29453449 | Functional work on four patient genotypes in cells | full text |
| 32852845 | N-glycome, normal transferrin in two patients, carrier changes | full text |
| 39435657 | Neuron-specific knockout mouse, cerebellar development | full text |

## Searches run

- PubMed, the eleven-journal sweep for 2026-11-01 to 2026-12-31 by entry date,
  which returned the 2026 cohort paper.
- Consensus, one search on SLC39A8 deficiency, manganese transport and
  treatment, which returned every paper used here and several reviews that were
  not used.
- PubMed title searches for each supporting paper, to get its PMID from the
  source rather than from memory.
- The reference cache and the knowledge base, for existing SLC39A8 content:
  the gene appears only in ingest tables, so nothing was duplicated.

## Not curated

The per-patient table, variant-by-variant biochemistry, treatment protocols
beyond the 2018 pair, and the ancestry breakdown of the 2026 cohort are all in
the body of PMID:43101988, which is abstract-only here. Table 1 of
PMID:32852845 does give per-patient data for the 14 patients published up to
2020, and the counts in the entry's phenotype rows come from it. Frequencies and prevalence are not
recorded. The common SLC39A8 p.Ala391T allele, which is associated with several
common diseases, is outside the scope of this Mendelian entry.

## Added after review (2026-12-31)

This search missed the GeneReviews chapter for the disease, PMID:37023243
"SLC39A8-CDG" (NBK590152), which `just check-genereviews` reports as an exact
title match. A review of the PR found it. The chapter is abstract-only in the
cache and still supplies four things no primary paper here carries plainly:

- **Phenotypes.** Spasticity, feeding difficulties with poor weight gain,
  cortical blindness, and hearing impairment named specifically as
  sensorineural.
- **Diagnosis.** The diagnostic route, with decreased whole blood manganese,
  elevated xanthine on urinary purines and pyrimidines, and evidence of altered
  glycosylation as the suggestive laboratory findings.
- **Management.** Manganese titrated to an adequate dose before galactose is
  added, the surveillance schedule, and the agents and circumstances to avoid.
- **Genetic counselling.** The 25, 50 and 25 per cent sibling risks, and
  testing of at-risk sibs of any age so that supplementation can start early.

The lesson for the next entry: run `just check-genereviews` during the search,
not after the PR is open. A chapter exists for a surprising share of these
disorders, and an exact title match is free to find.
