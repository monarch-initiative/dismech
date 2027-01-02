---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-30T18:24:00Z'
end_time: '2026-12-30T18:39:00Z'
duration_seconds: 900.0
citation_count: 5
notes: >
  Manual literature review compiled by hand from PubMed, Consensus and the
  reference cache, for a new dismech entry on GSPT2-related neurodevelopmental
  disorder. No automated deep-research provider was used. Both 2026 cohort
  papers are cached as abstracts only; the three older papers are cached as
  full text. Every cited PMID was checked against its cached record.
---

## Question

Is there enough published evidence for a dismech entry on a GSPT2-related
neurodevelopmental disorder, and what does the literature support about its
genetics, inheritance, mechanism and phenotype?

## Output

# GSPT2-related neurodevelopmental disorder: manual literature review

## How the literature was found

| Query or source | Hits | Use |
|---|---|---|
| 60-day entry-date sweep of 11 journals (`edat`, ISO abbreviations) | 371, of which 117 not in the ledger | Found PMID:43111884 in Brain, the paper that started this review |
| `GSPT2[tiab]` | 32 | Found the four earlier disease papers among mostly cancer and degrader work |
| `GSPT2[tiab] AND (neurodevelopmental[tiab] OR intellectual[tiab] OR variant*[tiab])` | 6 | The disease literature in full |
| One Consensus search, "GSPT2 variants X-linked neurodevelopmental disorder intellectual disability" | 10 | Confirmed the same five papers and surfaced no sixth; also returned GPT2 papers, a different gene |

The Consensus search was run before any of the entry was written, as the
channel's own lessons require for a new entry. It changed nothing about which
papers to use, which is itself the useful result: the PubMed sweep had already
found all five.

## Is this a new entry or an addition?

A new entry. `GSPT2` appears nowhere in any kb YAML; the only hits in the
repository are expression tables under `kb/hypotheses/`. None of the five
papers is cited in kb/. There is no Xp11.22 deletion syndrome entry either, so
the deletion literature has no existing home.

The closest existing entry is `Jaberi-Elahi_Syndrome`, which concerns the
paralogue GSPT1/eRF3a; it is a different gene and a different disease and does
not cover this.

## Disease framing

Three things have been called GSPT2-related disease and they should not be
lumped:

1. **Hemizygous protein-altering variants in GSPT2**, in 13 males across two
   2026 cohorts (PMID:41420488, PMID:43111884). This is what the new entry
   curates.
2. **A whole-gene tandem duplication of GSPT2** in one XLID family (family
   463 of PMID:20655035), which is where the gene's candidacy came from in
   2010. It is a copy-number gain, the opposite dosage direction from the loss
   of function the 2026 cohorts propose, and the authors say that whether it
   alters expression at the relevant developmental stages remains to be
   determined. The entry records it on the gene record rather than on the
   loss-of-function variant node for that reason.
3. **Xp11.22 deletions of about 430 kb** that remove CENPVL1, CENPVL2, GSPT2
   and MAGED1 together (PMID:28414775, PMID:31555424). These patients share
   intellectual disability and developmental delay but are also reported with
   hypotonia, joint hypermobility and relative macrocephaly, and the deleted
   interval contains a second gene with a neurocognitive mouse phenotype. The
   2017 authors say so themselves: loss of GSPT2 "and/or" MAGED1 may
   contribute. The entry records this as a differential diagnosis and a
   knowledge gap rather than as the same disease.

GSPT2 was proposed as a candidate X-linked intellectual disability gene as
early as 2010 from copy number work (PMID:20655035), sixteen years before
either cohort.

## Genetics and inheritance

The first cohort reports 6 individuals from 6 unrelated families with
hemizygous variants and intellectual disability, delayed speech and language
development, autism spectrum disorder, epilepsy or abnormal fetal
neurodevelopment (PMID:41420488). Its abstract does not name the alleles. The
second reports 7 further unrelated males with p.Q40_R41delinsHC, p.S45R,
p.Y416C and p.Q460L (PMID:43111884).

Neither cohort's abstract states how the variants were inherited. The deletion
families are informative instead: every deletion came from an unaffected
mother and the one tested mother showed no skewed X-inactivation
(PMID:28414775), which is the X-linked recessive pattern. The entry therefore
binds the less specific HP:0001417 X-linked inheritance and says why in the
inheritance description.

There is **no ClinGen gene-disease validity record for GSPT2** in
`cache/clingen/gene_validity.csv`. The schema reserves `CAUSATIVE` for a
ClinGen Definitive or Strong classification, and the first cohort's own
conclusion calls the association putative while the second calls its work
additional support, so the genetic record carries `relationship_type: UNKNOWN`
with the reasoning in its notes.

## Mechanism: two proposals, not one

The two cohorts share one readout and then diverge, and the entry keeps both
routes rather than choosing.

- **Shared:** slower proliferation of cultured cells, in different
  preparations. The second cohort reports it in cells carrying the variants and
  attributes it mainly to p.Y416C; the first reports it in GSPT2-deficient H4
  neuroglioma cells, which bears on loss of the gene rather than on a
  particular allele.
- **Not shared:** reduced GSPT2 protein. Only the second cohort measures it,
  in variant-carrying cells and in the brain of its knock-in mouse. The first
  cohort's abstract reports structural modelling of its variants and
  experiments in deficient and knockout cells, including proteomic profiling of
  those cells' gene findings, but no GSPT2 protein level for its variants, so
  the step from the variants to a lower protein level rests on the second
  cohort alone.
- **First cohort's route** (PMID:41420488): downregulated cell-cycle genes,
  then GABAergic and calcium-signalling genes, with CACNA1B confirmed by
  RT-PCR and proteomics. Its supporting argument for a neurological phenotype
  from a general translation factor is that GSPT2 is enriched in brain and
  cerebellum.
- **Second cohort's route** (PMID:43111884): GSPT2 binds HNRNPM, HNRNPH3,
  HNRNPHLL, PPP2CA, RBM22 and KHDRBS1; the variants disrupt those interactions
  and are "associated with" aberrant RNA splicing. The authors' own wording is
  associative, so the entry marks that step
  `INDIRECT_UNKNOWN_INTERMEDIATES`.

Neither abstract reports a test of the other's route or cites its mechanism,
and neither full text was read here. All of both routes is cell-line work.

## The animal model

A `Gspt2` p.Y420C knock-in, the residue orthologous to human p.Y416C, shows
cognitive deficits in memory-related behavioural tests, reduced dendritic
complexity in hippocampal neurons and decreased GSPT2 protein in the brain
(PMID:43111884). This is the only in vivo evidence in the papers reviewed here and it is
consistent with either proposed route.

The cached abstract gives no zygosity, sex, age, cohort size or test name, and
does not say whether seizures or social behaviour were examined, so the entry's
model links are graded accordingly: `RECAPITULATES` for the brain protein level
and for dendritic complexity, `PARTIALLY_RECAPITULATES` for intellectual
disability, with the limits stated.

No `genes` binding is recorded on the model. CLAUDE.md requires MGI ids be
looked up at the source and alliancegenome.org and rest.genenames.org are both
unreachable from this environment.

## Phenotypes

Intellectual disability appears in both cohorts and in the deletion patients,
and it is the nearest thing to a shared feature. All seven of the second cohort
are reported with it, while the first cohort's abstract lists it among features
joined by "or", so it is not known to be present in every one of its six.
Impaired or delayed speech is reported by both cohorts; developmental delay is
named by the second, the first naming delayed speech and language development
instead. Autism spectrum disorder, epilepsy
and abnormal fetal neurodevelopment come only from the first cohort, and appear
there in a list of alternatives rather than as features of all six individuals.

No frequency bands are recorded. Both cohort papers are cached as abstracts,
so the per-patient tables that would support frequencies have not been read.

## What could not be done here

- **Full text of either cohort paper.** Brain and Genetics in Medicine are both
  subscription here; `just fetch-reference` returns `abstract_only` for both,
  and the unpaywall and OpenAlex providers are blocked. The per-patient
  genotype and phenotype tables, the variant inheritance, the mouse methods and
  the splicing targets all sit behind that.
- **The HGNC cache row for hgnc:4622.** The HGNC build is fetched by CI rather
  than committed, and the host serving it is blocked here. The id and label were
  confirmed against OLS, which returned `hgnc:4622` labelled GSPT2 with the
  definition "G1 to S phase transition 2", corroborated by the EFO and PR
  cross-references to the same HGNC id.
- **MGI and ZFIN bindings**, as above.
- **ClinicalTrials.gov.** No treatment is reported for this disorder, so no
  trial search was run.
