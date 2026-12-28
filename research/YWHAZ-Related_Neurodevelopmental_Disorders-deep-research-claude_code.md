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
records_found: 4
records_cited: 4
citation_count: 4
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
| 3 | `YWHAZ[tiab] AND (BRAF[tiab] OR RAF1[tiab])` | 7 | count only, which was the mistake |
| 4 | `"14-3-3"[tiab] AND (cardiofaciocutaneous[tiab] OR RASopathy[tiab] OR Noonan[tiab])` | 14 | count only, which was the mistake |
| 5 | `"14-3-3zeta"[tiab] AND (brain[tiab] OR neuron[tiab] OR cortex[tiab])` | 84 | first 40 |
| 6 | `YWHAZ[tiab] AND (autism[tiab] OR schizophrenia[tiab] OR "sleep"[tiab])` | 17 | all |
| 7 | `YWHAZ AND (variant OR mutation) AND (patient OR proband OR cohort)` | 31 | all |

The frontmatter counts read: `records_hits` 849 is the sum of the hits column,
overlaps included; `records_screened` 87 is the distinct titles actually read;
`records_found` 4 is the on-topic records, clinical or model; `records_cited` 4 is
what the entry cites.

Eighty-seven distinct records were screened by title across queries 2, 5, 6 and 7.
Queries 1, 3 and 4 were run for counts, to size the field and to check that nothing
sat between this gene and the RASopathies that the clinical queries had missed.

The gene symbol was searched **alone** first, before being paired with anything, so
that a clinical report naming it only in a gene list could still surface. That is how
the 2023 family was found; it names neither MAPK nor any RASopathy term, and every
paired query excluded it on its second term.

That was not enough, and the reason is worse than it first looked. The 2019 series
was found only on review, by `Popov IK[au] AND (14-3-3 OR YWHAZ OR cardiofaciocutaneous)`.
An earlier version of this file blamed the query terms, saying the paper's abstract
lacks them. That was wrong: its title and abstract carry YWHAZ, BRAF, 14-3-3 and
cardiofaciocutaneous, so **queries 3 and 4 should have returned it**. Both were run
for counts alone and their titles were never read, which is how a paper sitting in 21
hits went unseen. Screening those hits would have closed the gap without the author
search. The lesson is not about query design: run no query whose titles you will not
read, and where a paper cites a prior series, search its authors.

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
  that disease at this gene always is. The 2026 paper names its variant among those
  previously reported, and no subject in that cohort carries it. It also carries
  p.Lys49Asn knock-in and knockdown flies, with cognitive defects and a smaller
  mushroom-body gamma lobe, and the brain MRI findings in four imaged family
  members.
- **PMID:35501409** - *Deficiency of the ywhaz gene, involved in neurodevelopmental
  disorders, alters brain activity and behaviour in zebrafish.* Mol Psychiatry 2022.
  Abstract only, which is enough for what the entry takes from it. A CRISPR/Cas9 null
  with altered neuronal activity and connectivity in the larval hindbrain, and adults
  with less hindbrain monoamine that freeze when they meet novel stimuli, reversibly
  with drugs acting on monoamine transmission. Carried as `animal_models` with its
  fidelity set low and its limits written out: it is a null in another species, and
  most of the disease alleles are missense or in-frame changes. It is not the only
  whole-organism work on the gene: the knock-in fly models an actual patient allele,
  and the 2026 cohort tested its variants in Xenopus embryos.

- **PMID:31024343** - *A YWHAZ Variant Associated With Cardiofaciocutaneous
  Syndrome Activates the RAF-ERK Pathway.* Front Physiol 2019. PMC full text.
  The earlier series: five probands, among them the first p.Ser230Trp case and
  the p.Gly53Arg individual, with a Xenopus study showing that S230W induces
  severe embryonic defects, binds more Raf and escapes casein kinase 1a
  phosphorylation. This is the paper the 2026 cohort cites for its five prior
  individuals and for several of the variants in its table.

  **An earlier version of this file said it could not be located**, and a later
  one blamed the query terms. Both were wrong. See the *Searches* section: its
  title and abstract carry YWHAZ, BRAF, 14-3-3 and cardiofaciocutaneous, so
  queries 3 and 4 should have returned it, and they were run for counts alone.
  `Popov IK[au] AND (14-3-3 OR YWHAZ OR cardiofaciocutaneous)` found it on
  review, as the second of two hits.

## Found, not cited

| PMID | Year | Why not cited |
|---|---|---|
| 42944629 | 2026 | PLAG1-rearranged fibromyxoid tumour; somatic oncology |
| 38791067, 30629669 | 2024, 2019 | Reference-gene selection for RT-qPCR in rat epilepsy models. The gene is the normaliser, not the subject. |
| 41296471 | 2025 | A multi-omics causal-inference study naming the gene among candidates for sleep disturbance in neurocognitive decline. Computational, population-level, and about a different phenotype in a different age group from the cohort's sleep apnoea. |
| 27754318, 26654363, 23999528 | - | Association and expression studies putting the gene near autism and schizophrenia risk. None reports a Mendelian disorder, and the 2026 cohort supersedes them for what this entry claims. |
| 38559166 | 2024 | CSF proteomics in Alzheimer's disease. The protein, not the gene, and a different disease. |
| 42944629, 42745950 | 2026 | Tumour papers: a PLAG1-rearranged fibromyxoid tumour and a lung adenocarcinoma prognostic model. Somatic oncology, outside this entry. |

## Leads not taken

- **Table S1 and the Supplemental Note.** The per-subject clinical detail of the
  2026 cohort lives there, and neither is in the cached PMC text. So the entry makes
  no per-patient claim beyond the counts quoted from the main text. The two
  phenotypes the paper counts directly within one group, seizures and hypotonia,
  carry bands against that subtype; the rest carry none.
- **ClinVar and DECIPHER.** The 2026 table already carries ACMG classifications,
  CADD, REVEL and AlphaMissense for all fifteen variants, which is what a structured
  `variants` block would need. Going to ClinVar directly would re-list the same
  alleles with nothing citable behind them.
- **The wider 14-3-3 family.** Query 5 is full of work on the protein in neurons and
  cortex, almost none of it tied to a human disorder at this paralogue. The entry
  takes the protein's function from the cohort paper's own description.

## Corrected after review

The first version of this entry and this file got five things wrong, all of them
found by the reviewer and all confirmed against the cached text:

- **The loss-of-function mechanism was left out.** The cohort paper groups six
  substitutions as loss of function, says impaired interaction with client proteins
  is the primary defect, and reads the clinical correlation as haploinsufficiency.
  The entry had one undirected node and a knowledge gap that treated the
  encephalopathy as having no proposed cause. It now has a second node for the
  loss-of-function class, with the encephalopathy phenotypes hanging from it, and the
  gap narrowed to which client proteins matter.
- **The two groups were not declared as subtypes**, so the group-specific counts had
  nowhere to live. They are now, and seizures (9/10) and hypotonia (7/10) carry bands
  against the encephalopathy subtype. Behaviour anomalies at 8 of 8 and sleep
  disorders at 5 of 10 count broader classes than the bound terms, so those rows
  carry the subtype and no band.
- **Phenotypes from the 2023 family were missing**: the simplified gyral pattern in
  all four members imaged, and hyperactivity in three of seven. Both are now recorded.
  Short stature was tied to the MAPK branch alone, which the same family contradicts,
  as does the cohort's own note of reduced growth in a loss-of-function carrier.
- **The zebrafish was called the only whole-organism model.** It is not. See above.
- **The variant counts were wrong.** The entry said two of the table's variants were
  previously reported; six carry the table's own footnotes (p.Glu14*, p.Lys49Asn,
  p.Gly53Arg, p.Ser145Leu, p.Ser230Trp, p.Ser230Tyrfs*44), and the markers are in the
  cached file, fused to the variant names. It said the table held one frameshift; one frameshift is what
  the cohort contributed, while the table also carries a second frameshift and a
  nonsense variant from the earlier literature. And it called the other twelve
  variants private, when Arg127 is a second mutational hot spot with four subjects
  between its two alleles.

## What the entry does with this

Records two clinically distinct presentations of one gene without splitting them
into two entries, because the paper's own argument is that the split follows from the
variants' functional stratification. The shared molecular defect is written as
**disturbed**, not lost, partner binding, with `modifier: DYSREGULATED`, because the
paper shows most variants losing interface contacts while two gain a more stable
hydrogen-bonding network. Only the recurrent p.Ser230Trp is wired to the MAPK branch,
since the others left flow through the complex unchanged under the conditions tested.

The two presentations are declared as subtypes, which is what lets a count made
within one group be banded against that group: seizures at 9 of 10 and hypotonia at
7 of 10 carry bands against the encephalopathy subtype. Where the source's count
covers a broader class than the bound term, as with behaviour anomalies at 8 of 8 and
sleep disorders at 5 of 10, the row carries its subtype and no band, and its
description gives the count and says what was counted. Congenital heart disease shows
why the distinction matters: listed as a feature of one group, without a count, and
stated to be absent from the other.

Increased nuchal translucency is recorded with its caveat: the subject is a
terminated fetus who carried a co-occurring de novo 843-kb chromosome 16
duplication, so the finding cannot be attributed to this gene alone.

What is not known is recorded as a knowledge gap. The paper does propose a second
route, loss of client binding and haploinsufficiency, and the entry carries it as its
own node. What it does not establish is which clients matter, and the route does not
reach every subject outside the recurrent variant: seven of the twelve carry
loss-of-function variants, one a hypomorph that binds RAF normally, two changes that
increase or alter client binding, and two variants of uncertain significance that
behaved much like wild type. Five subjects therefore sit on no route at all.
