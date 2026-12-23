---
title: Disease Variants at Protein Trait Sites
status: IN_PROGRESS
description: >-
  Joining dismech causal genes and their mechanism calls with ProteinTraitsMech
  residue-level trait sites, ClinVar missense variants, AlphaFold burial and
  mutant PDB structures, to explain where pathogenic variants fall and to check
  curation in both knowledge bases.
tags: [MECHANISM, VARIANTS, PROTEIN_STRUCTURE, CROSS_KB, PROTEINTRAITSMECH]
diseases:
  - Hemophilia_A
  - Hemophilia_B
  - Thrombophilia
  - Dravet_syndrome
  - Familial_Hemiplegic_Migraine
  - Dermatofibrosarcoma_Protuberans
  - Noonan_Syndrome
  - SNCA-Related_Parkinson_Disease
  - Familial_Hypercholesterolemia
  - Autosomal_Dominant_Hypercholesterolemia_3
  - Metaphyseal_Chondrodysplasia_Jansen_Type
  - Neuropathy_Hereditary_Motor_And_Sensory_Type_VIc_With_Optic_Atrophy
  - 3-methylglutaconic_Aciduria_Type_VIIA
  - Complex_Cortical_Dysplasia_With_Other_Brain_Malformations_2
  - Cardiac_Valvular_Defect_Developmental
  - Subcutaneous_Panniculitis-like_T-cell_Lymphoma
  - Intellectual_Developmental_Disorder_Autosomal_Dominant_72
---

# Disease Variants at Protein Trait Sites

## Overview

[ProteinTraitsMech](https://github.com/CultureBotAI/proteintraitsmech) (PTM)
is a knowledge base of protein trait classes: active sites, metal and binding
sites, disulfides, membrane spans, domains and families, with residue
coordinates on the proteins that carry them. dismech records which genes cause
which diseases and, through `functional_impact_category`, whether the disease
mechanism is loss of function, gain of function or dominant negative.

Put together, the two answer a question neither answers alone: does the place a
pathogenic variant falls in a protein agree with the mechanism dismech records
for that gene? A pilot run on 2 December 2026 says it does, and finds specific
gaps in both knowledge bases along the way.

- **Results page:** [Variants at Trait Sites](https://claude.ai/artifact/7PsT1VeHuHhy1MMMM6UeNz)
  (public).
- **Scripts, summary tables and full write-up:**
  `research/dismech-variant-trait-pilot/` in `CultureBotAI/proteintraitsmech`,
  branch `claude/modest-wright-fpfs7e`.

Related project: [STRUCTURAL_BIOLOGY](STRUCTURAL_BIOLOGY.md) covers diseases where
structure determination drove mechanistic understanding; this project is the
corpus-wide, variant-level counterpart.

## Pilot results

Inputs: 1,025 dismech causal genes carrying a mechanism call; 24,186
pathogenic/likely pathogenic and 35,141 benign/likely benign ClinVar missense
variants on UniProt canonical coordinates (EBI Proteins API); UniProt site
features routed into PTM trait categories by PTM's own mapping; PTM's qualified
trait occurrences; AlphaFold DB v6 models; RCSB mutant entities aligned to
UniProt; UniProt mutagenesis records.

### Pathogenic variants concentrate on annotated sites

Mantel–Haenszel odds ratios of pathogenic vs benign, stratified by gene:

| Residue category | Odds ratio [95% CI] |
| --- | --- |
| Disulfide cysteine | 182 [78–423] |
| Active site | 67 [2.3–1,948] (29 vs 1 variant) |
| Metal site | 17 [7.7–38] |
| Zinc finger / DNA-binding region | 15 [12–19] |
| Binding site | 10.5 [7.6–14.4] |
| Transmembrane | 3.3 [2.9–3.7] |
| Disordered region | 0.24 [0.22–0.26] |

Only 9.1% of pathogenic variants sit on an active, metal, binding or disulfide
residue.

### Burial follows dismech's mechanism calls

49% of pathogenic variants are buried in the AlphaFold model, against 23% of
benign ones. On genes whose every dismech disease carries the same mechanism
call, the gene-weighted buried fraction is 51% for loss of function (187 genes)
and 22% for gain of function (9 genes), p = 0.004. Gain-of-function pathogenic
variants are no more buried than benign variants in the same genes, and lean
toward binding sites (15.5% vs 2.9%, p = 0.08). Dominant negative (13 genes) is
not distinguishable from loss of function. The GOF and DN sets are small.

### PDB structures validate site annotations, not variants

Under 1% of pathogenic variants have the exact substitution deposited in the PDB,
mostly in heavily studied genes (TP53, SOD1, KRAS, PIK3CA, HBB). But 22% of
annotated active-site residues carry an engineered PDB mutation, against 0.7% of
other residues (odds ratio 40). UniProt mutagenesis agrees: 78% of single-residue
mutations at active sites abolish activity, against 33% at unannotated residues.
RCSB's `engineered mutation` label also covers deliberately introduced disease
mutants (SNCA A53T, E46K, H50Q, G51D), so it does not separate artificial from
pathogenic substitutions.

### dismech's own variants

The 1,182 variant names on these genes: 634 parse to a substitution that matches
UniProt, 34 mismatch the reference residue (transcript or legacy numbering), and
514 do not parse. Of the 634, 396 are in ClinVar, 29 sit on a site residue and 21
have an exact PDB mutant (SNCA A30P/E46K/H50Q/G51D/A53T in
SNCA-Related_Parkinson_Disease, PCSK9 D374Y in Familial_Hypercholesterolemia and
Autosomal_Dominant_Hypercholesterolemia_3, PTH1R H223R in
Metaphyseal_Chondrodysplasia_Jansen_Type).

## Findings that need curation in dismech

### Mechanism calls are per disease

`functional_impact_category` sits on a pathophysiology node, so a gene can carry a
call in one entry and none in another. F9 is gain of function from
Thrombophilia, while Hemophilia_B records no call. The same pattern holds for F8
(Hemophilia_A), SCN1A (gain of function from Familial_Hemiplegic_Migraine, no call
in Dravet_syndrome) and COL1A1 (gain of function from the fusion oncogene in
Dermatofibrosarcoma_Protuberans). Of 1,174 genes with any call, 440 lack one in at
least one of their dismech diseases, 71 carry different classes in different
diseases and 32 are `UNKNOWN` only.

### No structured protein position on `Variant`

43% of variant names on these genes could not be parsed, because the protein
change is free text inside `name`. A slot holding the HGVS `p.` change and the
UniProt accession it is numbered on would make variant-to-site links computable.
This is a schema change and goes through the `extend-schema` skill.

### Variants ClinVar calls benign

Four dismech variants recorded as pathogenic or likely pathogenic are benign or
likely benign in ClinVar. ClinVar calls can be outdated or submitter-specific, so
these are review leads:

| Entry | Gene | Variant |
| --- | --- | --- |
| Complex_Cortical_Dysplasia_With_Other_Brain_Malformations_2 | KIF5C | A268S |
| Cardiac_Valvular_Defect_Developmental | PLD1 | I668F |
| Subcutaneous_Panniculitis-like_T-cell_Lymphoma | HAVCR2 | T101I |
| Intellectual_Developmental_Disorder_Autosomal_Dominant_72 | SRRM2 | Q1554L |

Eleven more dismech variants are ClinVar benign and carry no dismech
classification; the full list is in `results/dismech_variant_map.json` in the
pilot folder.

## Findings for ProteinTraitsMech

- The trait occurrences PTM has qualified on human disease proteins are domain,
  family and motif matches. The site traits carrying the disease signal (active,
  metal, binding, disulfide) are not grounded on these proteins yet.
- `scripts/fetch_residue_frame.py::entry_intervals` returns a disulfide bond, and
  a cross-link, as one span from the first bonded residue to the second. UniProt
  encodes the two bonded residues. Whether this reaches grounding as a
  `STRUCT_DISULFIDE` localization was not checked.

## Workstreams

### dismech curation

- [ ] Backfill `functional_impact_category` for genes that carry a call in some
      of their diseases but not others, starting with Hemophilia_A, Hemophilia_B
      and Dravet_syndrome.
- [ ] Review the four ClinVar-benign variants above against current ClinVar
      submissions and the cited literature.
- [ ] Repair the 34 variant names whose residue does not match UniProt, or record
      the transcript they are numbered on.

### dismech schema

- [ ] Propose a structured protein-change slot on `Variant` (HGVS `p.` plus
      UniProt accession), with a migration plan for the parseable names.
- [ ] Decide whether a variant may link to a PTM trait identifier, and in which
      slot.

### ProteinTraitsMech

- [ ] Ground active, metal, binding and disulfide traits on the human proteins of
      dismech causal genes through PTM's qualification workflow.
- [ ] Use engineered PDB mutants at catalytic residues as corroboration for
      `STRUCT_ACTIVE_SITE` records.
- [ ] Check the disulfide interval handling in `fetch_residue_frame.py`.
- [ ] Add dismech to PTM's sibling-Mech protein scan, which needs an
      HGNC-to-UniProt crosswalk because dismech names genes as `hgnc:`.

### Analysis

- [ ] Rerun the mechanism comparison once mechanism calls are backfilled, to
      enlarge the gain-of-function and dominant-negative sets.
- [ ] Add interface annotations (quaternary structure) to test whether dominant
      negative variants concentrate at oligomer interfaces.
- [ ] Replace the Cβ-count burial proxy with relative solvent accessibility.

## Limitations

- ClinVar benign variants are enriched for common, often disordered-region
  variants. Stratifying by gene controls for the gene, not for ascertainment.
- Site categories come from UniProt features, so uneven curation between proteins
  is part of the signal.
- External data were retrieved live on one date; rerunning gives slightly
  different counts.
