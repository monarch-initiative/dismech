---
provider: claude_code
cached: false
run_kind: manual_literature_sweep
disease: Neurodevelopmental disorder with poor or absent speech, dysmorphic facies, and behavioral abnormalities
mondo_id: MONDO:0976285
gene: NAV3
synonyms:
- NEDSFB
- Umair-Alfadhel neurodevelopmental disorder
searched_on: '2026-12-23'
databases:
- PubMed
records_hits: 165
records_screened: 101
records_found: 101
records_cited: 5
citation_count: 5
---

# NAV3-related recessive neurodevelopmental disorder: literature sweep

This is a manual PubMed sweep, not a deep-research provider run. It was written to
support the new entry for MONDO:0976285 (OMIM 621182), the autosomal recessive
disorder caused by biallelic NAV3 variants, and records what the literature holds,
what was cited and what was left out.

## Searches

| # | Query | Records |
|---|---|---|
| 1 | `NAV3[tiab]` | 100 |
| 2 | `"neuron navigator 3"[tiab]` | 23 |
| 3 | `NAV3[tiab] AND (intellectual OR neurodevelopmental OR autism OR microcephaly)` | 7 |
| 4 | `NAV3[tiab] AND (microtubule OR axon OR neurite)` | 17 |
| 5 | `(nav3[tiab] OR "neuron navigator") AND zebrafish` | 3 |
| 6 | `NAV3[tiab] AND (mouse OR mice OR knockout)` | 15 |

The gene symbol was searched alone first (query 1), so that no clinical report was
lost to a second search term. The six queries returned 165 hits, 101 distinct
records. All 101 titles were screened. Most concern NAV3 as a tumour suppressor or
copy-number target in cancer, microRNA targets, or genome-wide association hits,
and have no bearing on the Mendelian disorder.

## What the sweep found

The clinical literature on recessive NAV3 disease is four papers, all from 2024 to
2026, describing nine families and fourteen biallelic individuals with
individual-level data:

- the 2024 founding cohort in Communications Biology, which also reported de novo
  and dominantly inherited heterozygous variants;
- a single Saudi proband in Molecular Genetics and Genomic Medicine (2024);
- three consanguineous families from Pakistan and India in Human Genetics (2025);
- one Pakistani sibling pair in Current Medicinal Chemistry (2026).

No GeneReviews chapter exists (`just check-genereviews` finds none), and no ClinGen
validity curation for NAV3 is in the repository's ClinGen export.

The functional evidence is in the founding paper only: overexpression of variant
NAV3 in HEK293T and COS7 cells, and morpholino knockdown in zebrafish with rescue by
wild-type but not variant human mRNA. Queries 5 and 6 found no mammalian Nav3 model.
Two other zebrafish papers exist. A 2022 CRISPR knockout of nav3 reports a heart
development defect; its full text, read for this sweep, describes no brain findings.
An earlier paper concerns nav3a in liver budding.

A 2022 sequencing study of 42,607 autism cases identified NAV3 as a moderate-risk
autism gene, driven mostly by inherited heterozygous loss-of-function variants. This
bears on how the heterozygous cases in the founding cohort should be read, and is
cited in the entry's knowledge-gap discussion.

## Cited

- **PMID:38977784.** Ghaffar et al. *Variants of NAV3, a neuronal morphogenesis
  protein, cause intellectual disability, developmental delay, and microcephaly.*
  Commun Biol 2024. PMC full text. The founding cohort: eleven individuals from seven
  families, six of them biallelic. It is the source of the cell-line
  microtubule-stabilization assay and the zebrafish morphant.
- **PMID:39708122.** Kakar et al. *Further evidence of biallelic NAV3 variants
  associated with recessive neurodevelopmental disorder with dysmorphism,
  developmental delay, intellectual disability, and behavioral abnormalities.* Hum
  Genet 2025. PMC full text. Three families with five individuals in detail. In
  family 2 only one of three affected brothers is NAV3-homozygous, and all three are
  homozygous for an HSPG2 variant of uncertain significance.
- **PMID:39038237.** Umair et al. *Mutated neuron navigator 3 as a candidate gene for
  a rare neurodevelopmental disorder.* Mol Genet Genomic Med 2024. PMC full text. One
  Saudi proband with a homozygous frameshift and reduced NAV3 mRNA. Its summary table
  disagrees with its text on the eye and skeletal findings.
- **PMID:40734429.** *NAV3 missense variant in a homozygous state: strengthening links
  to neurodevelopmental disorder.* Curr Med Chem 2026. PMC full text. Two siblings
  homozygous for p.Ser1144Pro. Several clinical sentences repeat the Saudi report
  word for word, and its comparison table misplaces values between individuals. The
  entry uses its measured values and treats the copied descriptions with caution.
- **PMID:35982159.** Zhou et al. *Integrating de novo and inherited variants in 42,607
  autism cases identifies mutations in new moderate-risk genes.* Nat Genet 2022. PMC
  full text. Heterozygous NAV3 loss of function as a moderate autism risk. Cited in
  the knowledge gap only.

## Found, not cited

| PMID | Year | Why not cited |
|---|---|---|
| 35039994 | 2022 | Zebrafish nav3 CRISPR knockout: heart development defect; no brain findings are reported. The entry's model limitations mention it through the founding paper's own comparison. |
| 21471154 | 2011 | nav3a morphants and liver organogenesis in zebrafish; the founding paper reused this morpholino. No neural phenotype. |
| 12079279 | 2002 | Original description of the human neuron navigator gene family. Background only. |
| 39097525 | 2025 | NAV3 and invasive phenotypes in glioblastoma cells. Cancer cell biology. |
| 23097141 | 2013 | NAV3 alterations in nervous system tumours. Cancer. |
| 20202123, 26212654 | 2010, 2015 | miR-29 targeting NAV3 in Alzheimer disease brain and a mouse model. Not about NAV3 loss in development. |
| 37841863, 40830334, 37064375 | 2023-2025 | Alzheimer disease association studies at the NAV3 locus. |
| 37454787 | 2024 | Activity-dependent transcription in NGN2 neurons; NAV3 appears in a gene list. |
| 24699272, 25566775 | 2014, 2015 | Expression studies in which NAV3 is one of many changed genes. |
| remaining ~80 | - | Cancer, copy-number, miRNA and GWAS papers in which NAV3 appears as a target or locus. |

## What the entry does with this

The entry is scoped to biallelic disease, matching OMIM 621182, and counts phenotypes
over the fourteen individuals with individual-level data. The heterozygous cases from
the founding cohort, and the heterozygous affected brothers in family 2 of the 2025
report, are kept out of the counts, and the question of heterozygous disease is
recorded as a knowledge gap with the autism study beside it.

The mechanism is recorded as provisional. It runs from biallelic loss of function, to
lost microtubule stabilization (cell-line evidence), to impaired neuronal
morphogenesis (zebrafish evidence). No study has examined patient neurons or a
mammalian model.
