# DYM-Related Smith-McCort Dysplasia 1 Deep Research Fallback

## Scope

No provider-generated deep research artifact existed for DYM-related Smith-McCort
dysplasia 1 (SMC1, MONDO:0011814, OMIM:607326, gene DYM/dymeclin). This fallback
audit documents the literature sweep used to curate the entry de novo during
curation of the OMIMPS:607326 Smith-McCort dysplasia series. It was assembled
from a PubMed search over `smith-mccort[tiab]` and `dymeclin[tiab] OR (DYM[tiab]
AND dyggve[tiab])` (~60 records retrieved, read by abstract), with references
cached and quoted through the normal `just fetch-reference` workflow. SMC1 and
its allelic relative Dyggve-Melchior-Clausen dysplasia (DMC) are both caused by
biallelic DYM variants, so much of the gene/cell-biology literature is reported
under the DMC label and is used here as allelic evidence for the shared
mechanism.

## Evidence Scope Used For Curation

- PMID:12161821 — original SMC linkage to chromosome 18q12 and the defining
  radiographic phenotype (platyspondyly, epiphyseal/metaphyseal abnormalities,
  lacy iliac crest; short limbs, short trunk, barrel chest).
- PMID:12491225 / PMID:12554689 — identification of the DYM/dymeclin gene in
  SMC and DMC patients; DMC is the DYM-null phenotype.
- PMID:16470731 — the genotype–phenotype split: DMC alleles are predominantly
  loss-of-function, SMC alleles predominantly missense with presumed residual
  DYM activity; also documents SMC genetic heterogeneity (an SMC family with no
  DYM mutation), later explained by RAB33B (SMC2).
- PMID:18996921 — dymeclin is a peripheral Golgi membrane protein; DMC mutations
  cause its mislocalization and degradation → loss of function.
- PMID:18852472 — Dym-deficient mouse: endochondral bone-formation defect (in
  vivo) plus multiple vesicle-traffic defects (cultured cells).
- PMID:21280149 — DMC patient fibroblasts: Golgi disorganization, defective
  collagen targeting, essential role of dymeclin in secretory pathways for
  endochondral bone formation.
- PMID:25652408 — Dym-mutant mice/patient fibroblasts: delayed ER-to-Golgi
  trafficking (rescued by dymeclin re-expression); the brain phenotype
  (microcephaly, hypomyelination) is the DMC arm, absent in SMC.
- PMID:9295067 — SMC iliac-crest growth-plate biopsy: abnormal endochondral
  ossification, loss of chondrocyte columnarization, dilated rough-ER cisternae.
- PMID:16206059 / PMID:12499951 — SMC clinical/radiographic series (lacy iliac
  crest, double-humped vertebrae, odontoid hypoplasia with atlanto-axial
  instability, hip dysplasia, genu valgum/varum) and orthopaedic management.
- PMID:35477554 — large India DMC/SMC cohort; confirms biallelic DYM in SMC1,
  the ID-vs-normal-intellect discriminator, and gait abnormality frequency.
- PMID:15464420 — review of DMC/SMC cell biology (enlarged ER, intracytoplasmic
  vesicles; lysosomal pathway normal, i.e. not a classical storage disorder).

## Curation Conclusions

The supported model is biallelic DYM dysfunction causing loss (DMC) or reduction
(SMC, residual-activity missense alleles) of dymeclin, a peripheral Golgi
membrane protein. The resulting Golgi disorganization and delayed ER-to-Golgi
trafficking impair chondrocyte secretion of collagen and other matrix proteins,
disrupting growth-plate endochondral ossification and producing the
spondylo-epi-metaphyseal dysplasia with its pathognomonic lacy iliac crests and
double-humped vertebrae. SMC1 is distinguished from allelic DMC by normal
cognition and the absence of microcephaly, which tracks the residual-activity
missense genotype. The cellular/animal mechanistic data derive from DYM-null
(DMC) systems rather than from SMC hypomorphic alleles; SMC-specific cellular
data are lacking and the mechanism is inferred from the allelic relationship.
The entry is bound to the specific HPO class HP:0002651 (Spondyloepimetaphyseal
dysplasia) rather than a coarse skeletal-dysplasia term.

## Term Validation

All ontology bindings used in the entry were verified against their source
ontologies (OLS / local caches) at curation time and pass `just validate-terms`:
HP (phenotypes), GO (Golgi/ER/trafficking/ossification processes and locations),
CL:0000138 (chondrocyte), hgnc:21317 (DYM), MONDO:0011814 (disease term),
NCIT (diagnosis/treatment actions). No unresolved CURIE was carried into the
entry. The mouse Dym gene (MGI:1918480) is named in the Dym-deficient-mouse
animal-model genotype as free text rather than as a structured `genes` binding,
because the MGI label could not be resolved online in this environment.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 7 |
| Off topic | 0 |

All extracted references resolved successfully.
