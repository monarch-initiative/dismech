---
title: Dosage Series and Clonal Progression
status: PLANNED
description: >-
  How dismech represents a graded amount of a lesion producing a graded
  outcome: germline allelic series from common to rare variants, and clonal
  hematopoiesis progressing to myeloid neoplasia. What the knowledge base
  captures today, what it cannot express, and the design questions that
  would close the gap.
tags:
- DOSAGE
- ALLELIC_SERIES
- CLONAL_HEMATOPOIESIS
- MYELOID_NEOPLASIA
- SCHEMA_GAP
diseases:
- Clonal_Hematopoiesis
- Myelodysplastic_Syndrome
- Chronic_Myelomonocytic_Leukemia
- NPM1_Mutant_AML
- FLT3_Mutant_AML
- IDH_Mutant_AML
- Core_Binding_Factor_AML
- Acute_Myeloid_Leukemia_with_CEBPA_Somatic_Mutations
- VEXAS_Syndrome
- 22q11.2_Deletion_Syndrome
- 22q11.2_Duplication_Syndrome
- Neuroblastoma
- Feingold_Syndrome
groupings:
- MYCN_Dosage_Disorders
- Somatic_Mosaic_Disorders
modules:
- stem_cell_exhaustion
- genomic_instability_aging
---

# Dosage Series and Clonal Progression

## The question

Many diseases sit on a series in which the **amount** of a lesion sets the
outcome:

- **Germline dosage.** One gene can contribute a common variant of small
  effect, a moderate allele, and a Mendelian loss or gain of one copy, with
  severity rising along the series. Copy-number syndromes add the opposite
  direction: deletion and duplication of the same interval.
- **Clonal burden.** In clonal hematopoiesis the "dose" is how much of the
  blood comes from a mutant clone (variant allele fraction) and how many
  driver hits it has accumulated. Risk rises along CHIP → clonal cytopenia of
  undetermined significance (CCUS) → myelodysplastic syndrome → acute myeloid
  leukemia.

Both are the same modelling problem. Each needs (1) a way to record a graded
quantity, whether allele strength, copy number or clone size, and (2) a
structured link from one point of the series to the next. dismech can describe
each point well, but it cannot yet represent the series itself.

## What dismech captures today

| Need | Where it lives now | Limit |
|---|---|---|
| The kind of lesion | `GeneticContext.allele_type`: `COPY_NUMBER_LOSS`, `COPY_NUMBER_GAIN`, `DELETION`, `LOSS_OF_HETEROZYGOSITY` | Says what kind of change, not how much |
| The functional effect | `GeneticContext.functional_impact_category`: `LOSS_OF_FUNCTION`, `PARTIAL_LOSS_OF_FUNCTION`, `DOMINANT_NEGATIVE`, `HYPERMORPHIC`, `NEOMORPHIC`, `GAIN_OF_FUNCTION` | Categorical, with no ordering across alleles of one gene |
| The kind of mechanism node | The `dosage` class in `kb/node_classes/pathograph_node_classes.txt` (under genomic effects), with worked examples such as the 22q11.2 deletion, JAG1 and TBX5 haploinsufficiency, and the 15q11-q13 duplication | Classifies a node; carries no quantity |
| Evidence for dosage sensitivity | ClinGen dosage sensitivity records, cited as `CGDS:` | Cited by 12 KB files at the time of writing |
| One gene across opposite doses | `MYCN_Dosage_Disorders` grouping: somatic amplification (`Neuroblastoma`), germline haploinsufficiency (`Feingold_Syndrome`), a protein-stabilising variant | The only grouping organised on dosage; a reader-facing union, not a series |
| The common end | Polygenic inheritance (`HP:0010982`), `relationship_type: SUSCEPTIBILITY`, GWAS Catalog rows (`GCST:`) with effect sizes | Recorded in separate entries from the Mendelian end |

### Clonal hematopoiesis to myeloid neoplasia

- `Clonal_Hematopoiesis` carries CHIP and ARCH subtypes, a somatic mosaic
  origin, the main driver genes (DNMT3A, TET2, ASXL1, SRSF2, SF3B1, IDH2,
  NRAS, JAK2, TP53, PPM1D), and a progression phase quoting a 0.5% to 1% per
  year rate of progression to hematological neoplasia that rises with clone
  size (PMID:25931582).
- The same entry lists `Myelodysplastic_Syndrome` as a differential diagnosis
  and describes CCUS as the intermediate state, in prose.
- `Myelodysplastic_Syndrome` has a `Clonal Hematopoietic Stem Cell
  Transformation` pathophysiology node and mentions clonal hematopoiesis.
- The molecularly defined AML entries (`NPM1_Mutant_AML`, `FLT3_Mutant_AML`,
  `IDH_Mutant_AML`, `Core_Binding_Factor_AML`,
  `Acute_Myeloid_Leukemia_with_CEBPA_Somatic_Mutations`) do not mention
  clonal hematopoiesis.
- `Clonal_Hematopoiesis` is a member of `Somatic_Mosaic_Disorders`; the
  `stem_cell_exhaustion` and `genomic_instability_aging` modules also
  reference it.

## Gaps

1. **No quantity slot for dose.** Nothing records allele strength, copy number
   or clone size as a value that drives risk or severity. In
   `Clonal_Hematopoiesis`, clone size appears only as the 2% variant allele
   fraction threshold in the CHIP definition and in prose.
2. **No ordering within an allelic series.** Alleles of one gene can each carry
   a `functional_impact_category`, but nothing says one allele is stronger
   than another or that severity tracks the ordering.
3. **No link between the common and rare ends.** A GWAS association and a
   Mendelian entry for the same gene are not connected as points on one
   series.
4. **No structured precursor relation.** CHIP → CCUS → MDS → AML is
   expressed only through prose, `differential_diagnoses` and one
   pathophysiology node. A precursor state is curated as its own entry, so
   the `progression:` phases of a single entry cannot carry the chain either.
5. **Missing entries and links.** CCUS has no entry. The molecular AML entries
   do not point back to clonal hematopoiesis, although they share driver
   genes with it: `IDH_Mutant_AML` covers IDH2, and records co-occurrence
   with DNMT3A mutations, both of which `Clonal_Hematopoiesis` lists as CH
   drivers.

## Related design record

The decision register (`docs/explanation/design-decisions.md`, §12 Gaps)
defers a neighbouring axis: analyte **amount** versus catalytic **activity**,
with an optional "quantity kind" slot as the candidate if it is ever needed.
That axis is about what is measured, not about graded dose across a series,
so it does not settle the questions below, but a dosage design should be
compatible with it.

## Open questions

- Should graded dose be a value on the variant (`GeneticContext`), on the
  mechanism node, or on a new series object that orders existing records?
- Should a precursor-to-disease relation be a slot on the entry, a grouping
  with ordered members, or an edge exported to the knowledge graph?
- How should clone size be recorded: as a reference range with interpretation
  bands on a biomarker (the existing `reference_ranges` pattern), or as a
  dedicated risk-modifier slot?
- Does a common-to-rare series need its own entry type, or is it a view over
  existing `genetic:` rows keyed on the gene?

Any schema change here goes through the `extend-schema` skill and the decision
register before curation starts.

## Candidate work that needs no schema change

- [ ] Curate an entry for CCUS (or record it as a `SUBTYPE` of
      `Clonal_Hematopoiesis` with the reasoning in a stub's `notes`).
- [ ] Add clonal hematopoiesis precursor content, with evidence, to the
      molecular AML entries whose driver genes it shares.
- [ ] Add `CGDS:` dosage-sensitivity citations to haploinsufficiency entries
      already classed under the `dosage` node class.
- [ ] Identify two or three genes with a documented common-to-rare series
      (GWAS signal and Mendelian disease in dismech) as test cases for the
      design questions above.
