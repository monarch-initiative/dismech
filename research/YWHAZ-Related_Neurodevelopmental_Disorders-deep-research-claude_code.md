---
provider: claude_code
cached: false
run_kind: manual_literature_sweep
disease: YWHAZ-Related Neurodevelopmental Disorders
mondo: null
gene: YWHAZ
synonyms:
- 14-3-3zeta deficiency
- YWHAZ-related cardiofaciocutaneous syndrome
- YWHAZ-related developmental and epileptic encephalopathy
searched_on: '2026-12-22'
databases:
- PubMed
records_hits: 849
records_screened: 87
records_found: 3
records_cited: 3
citation_count: 3
---

# YWHAZ-related neurodevelopmental disorders: literature sweep

A manual PubMed sweep, not a deep-research provider run. It was written to support
the new `YWHAZ-Related_Neurodevelopmental_Disorders` entry and records what the
literature holds, what was cited and what was left out on purpose.

## Searches

| # | Query | Hits | Screened |
|---|---|---|---|
| 1 | `YWHAZ[tiab]` | 688 | count only |
| 2 | `YWHAZ[tiab] AND (neurodevelopmental[tiab] OR intellectual disability[tiab] OR epilepsy[tiab] OR developmental delay[tiab])` | 8 | all |
| 3 | `YWHAZ[tiab] AND (BRAF[tiab] OR RAF1[tiab])` | 7 | count only |
| 4 | `"14-3-3"[tiab] AND (cardiofaciocutaneous[tiab] OR RASopathy[tiab] OR Noonan[tiab])` | 14 | count only |
| 5 | `"14-3-3zeta"[tiab] AND (brain[tiab] OR neuron[tiab] OR cortex[tiab])` | 84 | first 40 |
| 6 | `YWHAZ[tiab] AND (autism[tiab] OR schizophrenia[tiab] OR "sleep"[tiab])` | 17 | all |
| 7 | `YWHAZ AND (variant OR mutation) AND (patient OR proband OR cohort)` | 31 | all |

The frontmatter counts read: `records_hits` 849 is the sum of the hits column,
overlaps included; `records_screened` 87 is the distinct titles actually read;
`records_found` 3 is the on-topic records, clinical or model; `records_cited` 3 is
what the entry cites.

Eighty-seven distinct records were screened by title across queries 2, 5, 6 and 7.
Queries 1, 3 and 4 were run for counts, to size the field and to check that nothing
sat between this gene and the RASopathies that the clinical queries had missed.

The gene symbol was searched **alone** first, before being paired with anything, so
that a clinical report naming it only in a gene list could still surface. That is how
the 2023 family was found; it names neither MAPK nor any RASopathy term, and every
paired query excluded it on its second term.

## The shape of this literature

Most of the 688 records are not about disease. `YWHAZ` is one of the standard
reference genes for RT-qPCR normalisation, so the symbol appears in expression and
methods papers across every tissue and species. Two of the eight hits in query 2 are
exactly that: reference-gene selection in rat models of temporal lobe epilepsy. The
clinical literature on the gene is three papers wide.

## Cited

- **PMID:42914981** - *Functional stratification of YWHAZ variants explains distinct
  neurodevelopmental disorders.* Am J Hum Genet 2026;113(12):2398-2419. PMC full
  text. Seventeen subjects: two index cases plus fourteen with missense or in-frame
  variants and one with a frameshift. Five carry the recurrent c.689C>G, p.Ser230Trp
  and have typical cardiofaciocutaneous syndrome; the other twelve have a variable
  developmental and epileptic encephalopathy with sleep disorders and no congenital
  heart disease at all. Source of every phenotype count, the variant table, the
  gnomAD and constraint figures, the binding and abundance assays, the molecular
  dynamics, and the proposal that p.Ser230Trp drives MAPK signalling up by
  perturbing the inhibitory 14-3-3-BRAF/RAF1 complex asymmetrically.
- **PMID:36001342** - *YWHAZ variation causes intellectual disability and global
  developmental delay with brain malformation.* Hum Mol Genet 2023. PMC full text.
  A three-generation family with seven members affected by intellectual disability or
  global developmental delay, in whom p.Lys49Asn (c.147A>T) segregated with the
  phenotype and was absent from the unaffected members. The entry cites it because
  the 2026 cohort is entirely de novo, and without this paper the entry would imply
  that disease at this gene always is. Its variant is one of the two the 2026 table
  footnotes as previously reported, and no subject in that cohort carries it.
- **PMID:35501409** - *Deficiency of the ywhaz gene, involved in neurodevelopmental
  disorders, alters brain activity and behaviour in zebrafish.* Mol Psychiatry 2022.
  Abstract only, which is enough for what the entry takes from it. A CRISPR/Cas9 null
  with altered neuronal activity and connectivity in the larval hindbrain, and adults
  with less hindbrain monoamine that freeze when they meet novel stimuli, reversibly
  with drugs acting on monoamine transmission. The only whole-organism model, carried
  as `animal_models` with its fidelity set low and its limits written out: it is a
  null in another species, and the 2026 paper's point is that the disease alleles are
  not uniform loss of function.

## Found, not cited

| PMID | Year | Why not cited |
|---|---|---|
| reference 34 of PMID:42914981 | - | That paper cites a prior series of five de novo YWHAZ individuals, one with cardiofaciocutaneous syndrome. It could not be located. The reference list is not in the cached PMC text, and none of the seven queries above returned a record matching that description. Recorded here as a known gap rather than guessed at. |
| 38791067, 30629669 | 2024, 2019 | Reference-gene selection for RT-qPCR in rat epilepsy models. The gene is the normaliser, not the subject. |
| 41296471 | 2025 | A multi-omics causal-inference study naming the gene among candidates for sleep disturbance in neurocognitive decline. Computational, population-level, and about a different phenotype in a different age group from the cohort's sleep apnoea. |
| 27754318, 26654363, 23999528 | - | Association and expression studies putting the gene near autism and schizophrenia risk. None reports a Mendelian disorder, and the 2026 cohort supersedes them for what this entry claims. |
| 38559166 | 2024 | CSF proteomics in Alzheimer's disease. The protein, not the gene, and a different disease. |
| 42944629, 42745950 | 2026 | Tumour papers: a PLAG1-rearranged fibromyxoid tumour and a lung adenocarcinoma prognostic model. Somatic oncology, outside this entry. |

## Leads not taken

- **Table S1 and the Supplemental Note.** The per-subject clinical detail of the
  2026 cohort lives there, and neither is in the cached PMC text. So the entry makes
  no per-patient claim beyond the counts quoted from the main text, and the
  phenotypes carry no frequency bands.
- **ClinVar and DECIPHER.** The 2026 table already carries ACMG classifications,
  CADD, REVEL and AlphaMissense for all fifteen variants, which is what a structured
  `variants` block would need. Going to ClinVar directly would re-list the same
  alleles with nothing citable behind them.
- **The wider 14-3-3 family.** Query 5 is full of work on the protein in neurons and
  cortex, almost none of it tied to a human disorder at this paralogue. The entry
  takes the protein's function from the cohort paper's own description.

## What the entry does with this

Records two clinically distinct presentations of one gene without splitting them
into two entries, because the paper's own argument is that the split follows from the
variants' functional stratification. The shared molecular defect is written as
**disturbed**, not lost, partner binding, with `modifier: DYSREGULATED`, because the
paper shows most variants losing interface contacts while two gain a more stable
hydrogen-bonding network. Only the recurrent p.Ser230Trp is wired to the MAPK branch,
since the others left flow through the complex unchanged under the conditions tested.

No phenotype carries a frequency band. The counts in the paper are group-specific
with a different denominator per feature, and congenital heart disease is universal
in one group and absent from the other, so any band the entry could express would be
read against the wrong denominator. Each phenotype's notes say so.

Increased nuchal translucency is recorded with its caveat: the subject is a
terminated fetus who carried a co-occurring de novo 843-kb chromosome 16
duplication, so the finding cannot be attributed to this gene alone.

What is not known is recorded as a knowledge gap: twelve of the seventeen subjects
have a phenotype that the MAPK route does not explain, and no second route has been
demonstrated.
