---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-31T19:40:00Z'
end_time: '2026-12-31T20:05:00Z'
duration_seconds: 1500.0
citation_count: 2
notes: >
  Manual literature review compiled by hand from PubMed, Consensus and the
  reference cache, for a new dismech entry on AK3-related progressive external
  ophthalmoplegia. No automated deep-research provider was used. The cohort
  paper is cached as an abstract only; the cell-model paper is cached as full
  text. Both PMIDs were read out of their cached records.
---

## Question

Is there enough published evidence for a dismech entry on AK3-related
progressive external ophthalmoplegia, and what does the literature support
about its genetics, mechanism and phenotype?

## Output

# AK3-related progressive external ophthalmoplegia: manual literature review

## Why the entry was written now

PMID:43142209 (Genet Med, 2026) reports biallelic AK3 variants in seven
individuals from five unrelated families with adult-onset progressive external
ophthalmoplegia, mitochondrial myopathy and multiple mitochondrial DNA
deletions, and names AK3 as a novel gene for that phenotype. The knowledge base
has five entries for progressive external ophthalmoplegia with mitochondrial
DNA deletions and none for an AK3 form; a word-boundary search of `kb/` finds
AK3 named only in `Reticular_Dysgenesis.yaml`, which is about AK2. The paper
came out of the 60-day journal sweep of 2026-12-31 in tier (a).

## What the cohort paper supports

- Seven affected individuals from five unrelated families, identified by exome
  sequencing, in individuals with progressive external ophthalmoplegia and
mitochondrial myopathy who all showed multiple mitochondrial DNA deletions. The
abstract does not say in which tissue.
- Three Italian families share one homozygous nonsense variant; a fourth
  Italian individual is homozygous for a different frameshift variant; a
  Spanish individual is compound heterozygous for an in-frame deletion and a
  missense change. The abstract names none of the alleles.
- Transcript levels are markedly reduced and protein nearly absent where the
  allele is nonsense. Missense and in-frame alleles reduce protein only in
  part, which is the one allele-level distinction available.
- Whole RNA sequencing of patient muscle and fibroblasts found nucleotide
  metabolism impaired, the purines above all, which the authors read as a
  possible role for AK3 in mitochondrial nucleotide balance and mitochondrial
  DNA maintenance.

## What the enzyme does

AK3 is the adenylate kinase of the mitochondrial matrix. PMID:35457131 states
the reaction it catalyses, GTP and AMP to GDP and ADP, and that the GDP returns
to the citric acid cycle while the ADP is a substrate for ATP synthase. That
places AK3 in the supply line for purine nucleotides inside the mitochondrion,
which is the group of genes, with TK2, RRM2B, DGUOK and TYMP, where an
imbalanced pool is the accepted route to multiple deletions.

## The only cell model

PMID:35457131 knocked AK3 out of HeLa cells with CRISPR-Cas9, before the
disease was described, to study energy metabolism in cancer cells. The knockout
cells have no detectable AK3 protein, proliferate less, show more cells in G1,
and carry less ATP and GTP, with glycolytic intermediates raised and citric acid
cycle metabolites lowered; mitochondrial DNA levels rose, which the authors read
as a compensatory response.

The entry records this as an experimental model with its limitations stated: a
glycolytic carcinoma line is not post-mitotic skeletal muscle, and a complete
knockout is not the partial loss the missense alleles give. On the genome
instability that defines the disease the model is silent rather than
contradictory: deletions were never tested in it, and the word does not appear
in the paper. What was measured is copy number, which rose, and copy number and
deletions are different measurements.

## What the sources do not settle

- What connects the disturbed purine pool to the deletions. The abstract reports
  no nucleotide pool measurement in patient muscle, no replication assay and no
  breakpoint analysis, and names its functional work only as "including whole RNA
  sequencing", so other assays may have been done and not named; the full text
  would settle it. The authors put the role as possible, and the
  reasoning rests on the other nucleotide-pool genes.
- Whether the alleles that leave some protein give a milder illness. The
  abstract separates the two allele classes by protein level and says nothing
  about severity.
- Why the extraocular muscles go first, which this paper does not address.

## Sources

| PMID | What it contributes | Cached as |
| --- | --- | --- |
| 43142209 | The cohort of seven, the genotypes by class, protein and transcript levels, the transcriptomic finding | abstract only |
| 35457131 | The enzyme's reaction and compartment, and the only knockout cell model found in this search | full text |

## Searches run

- PubMed, the eleven-journal sweep for 2026-11-01 to 2026-12-31 by entry date.
- Consensus, one search on AK3, nucleotide metabolism, mitochondrial DNA
  deletions and progressive external ophthalmoplegia, which returned the cohort
  paper, the knockout paper, an adenylate kinase review and a set of papers on
  the other causes of this phenotype.
- A PubMed title search for the knockout paper, to get its PMID from the source.
- OLS, for the AK3 gene id, since the gene is absent from both
  `kb/genes/ingest/hgnc.tsv` and `cache/hgnc/terms.csv`. The hgnc ontology
  returns hgnc:17376, labelled AK3, defined as adenylate kinase 3, a
  protein-coding gene. AK2 is hgnc:362 and AK4 is hgnc:363, so the id could not
  have been guessed from its neighbours.

## Not curated

The variants themselves, ages at onset, the per-patient clinical picture, the
muscle biopsy findings behind the myopathy label, any respiratory chain
measurements and the detail of the functional work may all be in the body of
PMID:43142209, which is abstract-only here. The abstract gives none of them,
and names its functional work only as "including whole RNA sequencing", so
what else it holds cannot be told from here. Phenotypes beyond the three
recorded, ptosis above all, are likely present and are left out rather than
assumed. No frequency or prevalence is recorded.
