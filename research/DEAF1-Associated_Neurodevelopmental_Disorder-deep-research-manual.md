---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-26T18:30:00Z'
end_time: '2026-12-26T19:45:00Z'
duration_seconds: 4500.0
citation_count: 6
notes: >
  Manual literature review from PubMed and PMC, carried out because the
  just research-disorder providers are not used for this work. Every cited
  record was retrieved through the PubMed E-utilities and confirmed to exist
  before use, and every quoted passage was checked against the cached
  reference text. No automated research provider was involved.
---

## Question

Provide a mechanistically focused, disease-level review of DEAF1-associated
neurodevelopmental disorders suitable for dismech curation: disease framing and
lumping or splitting, genetics and inheritance, molecular mechanism, supported
phenotypes with their denominators, diagnosis, and treatment-relevant evidence.

## Method

Searches were run against PubMed with the E-utilities on 2026-12-26:

- `DEAF1[tiab] AND (SAND[tiab] OR "intellectual disability"[tiab] OR neurodevelopmental[tiab])`
- `DEAF1[Title] AND (biallelic[tiab] OR recessive[tiab] OR "de novo"[tiab])` — 12 records
- `"DEAF1"[tiab] AND (transcription[tiab] OR "dominant-negative"[tiab] OR functional[tiab])` — 12 records
- `DEAF1[tiab] AND GeneReviews[Book]` — 0 records

Twenty-two distinct records were returned. Records concerning DEAF1 in cancer,
muscle ageing, autophagy and Drosophila immune signalling were set aside as
outside the neurodevelopmental scope. Six records were retained as the evidence
base and cached with `just fetch-reference`. Ontology terms were checked against
the repository's local caches; hgnc:14677 was checked by hand against the EBI
OLS HGNC ontology and cross-checked against NCBI Gene 10522, because DEAF1 has
no row in cache/hgnc and the gene-term resolver is unreachable from the curation
environment.

## Output

# DEAF1-Associated Neurodevelopmental Disorders (DAND): Mechanistic Summary

## Disease framing and lumping/splitting

DEAF1 disease is best curated as **one gene-centred spectrum with two
inheritance-defined subtypes**, not as two separate diseases. MONDO already
models it this way: MONDO:0800443 (DEAF1-associated neurodevelopmental disorder)
is the parent of MONDO:0014357 (intellectual disability, autosomal dominant 24,
OMIM:615828, also called Vulto-van Silfhout-de Vries syndrome) and MONDO:0014952
(neurodevelopmental disorder with hypotonia and impaired expressive language and
with or without seizures, OMIM:617171).

The clinical literature supports the umbrella framing. The term DAND was coined
to cover both inheritance patterns (PMID:28940898) and has been used that way
since (PMID:35981081). The 2026 synthesis of 67 individuals analyses the de novo
and biallelic groups side by side and reports that they "share a common
neurodevelopmental core (ID/DD with motor and speech impairment)" while their
co-occurrence patterns diverge (PMID:43086922).

The argument for splitting rests on two real differences: variant distribution
(de novo variants cluster in and around the SAND domain, biallelic variants are
spread more widely) and microcephaly, which one 23-patient comparison found
"exclusively ... in patients with recessive variants (p < 0.0001)"
(PMID:30923367). Both are recorded here as subtype-level facts on the genetic
records rather than as grounds for two entries.

## Genetics and inheritance

- Dominant form: heterozygous, typically de novo, missense variants; 52 of the
  67 individuals in the 2026 synthesis (PMID:43086922).
- Recessive form: biallelic variants with healthy heterozygous carriers; 15 of
  67. The original recessive report is a consanguineous Omani family with a
  homozygous splice-acceptor change (PMID:26048982).
- Inherited dominant transmission from an affected parent has only recently been
  reported and was not used as evidence here.

## Molecular mechanism

DEAF1 is a transcription factor that both activates and represses target genes.
Its SAND domain "is required for DNA binding (via a KDWK motif that binds
consensus TTCG sequences in gene regulatory regions" (PMID:28940898).

The mechanism is inheritance-dependent, and the evidence for that is functional
rather than inferred:

1. SAND-domain missense variants reduce both transcriptional repression at the
   DEAF1 promoter and DNA binding in luciferase reporter and EMSA assays
   (PMID:28940898), reproducing the original finding that SAND variants show
   "impaired transcriptional regulation of the DEAF1 promoter" (PMID:24726472).
2. DEAF1 is not dosage-sensitive, so dominant disease is attributed to
   dominant-negative activity rather than haploinsufficiency. De novo variants
   over-expressed in cells reproduce the expression changes of CRISPR-mediated
   DEAF1 deletion, while a heritable recessive variant does not, and wild-type
   DEAF1 rescues where the de novo variants do not (PMID:35981081).
3. The physical form of that interference has been observed directly for a
   nuclear localization signal deletion: co-expressed with wild-type DEAF1,
   "a fraction of the WT DEAF1 localized to the cytoplasm" (PMID:28940898).
4. Biallelic disease is attributed to partial loss of function. The founder
   splice-acceptor allele "reduced the normal full-length mRNA copy number in
   the patients to 5% of the wild-type level" (PMID:26048982).

One caution belongs in the entry: a recurrent homozygous SAND variant,
p.Arg226Trp, localized normally and showed "no significant alterations in DEAF1
transcriptional activity" in these assays (PMID:28940898), so the recessive
mechanism is not uniformly explained by measured transcriptional loss.

Downstream, conditional deletion of Deaf1 in the mouse central nervous system
alters expression of genes for neuronal function and dendritic spine
maintenance, with reduced hippocampal dendritic spines (PMID:35981081), and
brain-specific knockout mice show memory deficits and increased anxiety-like
behaviour (PMID:24726472).

## Phenotypes and their denominators

Published series are small and differ in ascertainment, so each frequency in the
entry carries its denominator.

- Intellectual disability or developmental delay: 5/5 (PMID:43086922), 6/6
  (PMID:28940898), 4/4 (PMID:24726472).
- Expressive language impairment: the most prominent domain; 5/5
  (PMID:43086922).
- Motor delay or hypotonia: 5/5 (PMID:43086922); motor delay 5/6 and hypotonia
  4/6 (PMID:28940898).
- Epilepsy: 5/5 (PMID:43086922) and 5/6 (PMID:28940898), but the 2026 authors
  state that because their centre was a specialist paediatric neurology and
  epilepsy service, "the 5/5 epilepsy rate should be interpreted with caution
  and not as a population-level estimate for DAND", and their synthesis finds a
  recurrent eight-individual phenotype combination without epilepsy. Epilepsy is
  therefore curated as frequent, not obligate.
- Autistic features: 2/5 (PMID:43086922), 5/6 (PMID:28940898).
- Microcephaly: restricted to biallelic disease (PMID:30923367); 0/5 in the de
  novo cohort (PMID:43086922).
- Raised pain threshold: listed among the recurring features with no significant
  difference between inheritance groups (PMID:30923367), but not recorded in one
  cohort (PMID:28940898).

## Diagnosis and treatment

Diagnosis is by trio exome sequencing with Sanger confirmation in proband and
both parents, which is what assigns the inheritance subtype (PMID:43086922).

No disease-modifying treatment exists. Antiseizure medication is symptomatic.
All five individuals with epilepsy in the 2026 cohort reached seizure freedom on
standard medications, with seizure-free durations of 4 months to 2 years; the
authors limit that finding to "at least a subset of de novo DEAF1 cases" and
call for longer follow-up before judging relapse risk (PMID:43086922).

## Open question carried into the entry

Four of the five variants in the 2026 cohort have no functional characterization;
the authors say predictions for p.Ala29Pro and p.Ile228Met "should therefore be
considered hypothesis-generating and require direct experimental validation"
(PMID:43086922). This is recorded as a knowledge gap rather than as mechanism.
