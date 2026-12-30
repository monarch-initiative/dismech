---
provider: claude_code
cached: false
run_kind: manual_literature_sweep
disease: Neurodegeneration With Brain Iron Accumulation 4
mondo: MONDO:0013674
gene: C19orf12
synonyms:
- MPAN
- mitochondrial membrane protein-associated neurodegeneration
- NBIA4
- spastic paraplegia 43
- C19orf12-spectrum disease
searched_on: '2026-12-22'
databases:
- PubMed
records_hits: 236
records_retrieved: 33
records_found: 33
records_cited: 4
citation_count: 4
---

# MPAN / NBIA type 4: literature sweep

This is a manual PubMed sweep, not a deep-research provider run. It was written to
support the new `Neurodegeneration_With_Brain_Iron_Accumulation_4` entry, which
separates MPAN from the grouping `Neurodegeneration_With_Brain_Iron_Accumulation`
entry, where MPAN had been a `has_subtypes` stub with no `curated_in` target.

## Searches

| # | Query | Records |
|---|---|---|
| 1 | `C19orf12[tiab] AND (MPAN[tiab] OR neurodegeneration[tiab])` | 106 |
| 2 | `"mitochondrial membrane protein-associated neurodegeneration"[tiab]` | 93 |
| 3 | `C19orf12[tiab] AND (mislocalization[tiab] OR localization[tiab] OR function[tiab])` | 30 |
| 4 | `SPG43[tiab] OR "spastic paraplegia 43"[tiab]` | 7 |

The four queries matched 236 records in total. PubMed was asked for the top-ranked
twelve of each (seven for the fourth, which had only seven), giving 43 rows and 33
distinct records after overlaps, and those 33 are what the screening below covers. The
remainder of the 236, mostly the long tail of queries 1 and 2, was not screened. PMC
availability was checked before any record was considered for citation.

## What the sweep found

Two things the index paper could not know.

First, **C19orf12's function is no longer unknown.** The Danish cohort's background
says the protein's function "is not fully understood", which was fair when written, and
two 2026 papers have since given it one. A Cell Discovery study identifies C19orf12 as
an ER-anchored regulator of mitochondrial trafficking that forms a complex with Miro1
and Kinesin-1, with loss causing perinuclear mitochondrial clustering, impaired
anterograde transport in neurons and progressive locomotor dysfunction in mice. An
Autophagy study shows C19orf12 controls turnover of the mitophagy receptor BNIP3 by
liquid-liquid phase separation, with a rodent model reproducing iron accumulation,
axonal spheroids and neuroinflammation. The entry's mechanism rests on these rather
than on the older "function unknown" statement.

Second, **the index paper's own genotype hypothesis is in tension with the paper it
cites for it.** The Danish authors propose that p.Ala63Pro spares membrane localization,
unlike glycine-affecting and truncating variants, and that this explains its milder
phenotype. Their reference for the SPG43 phenotype is Landouré 2013, and that paper
reports the opposite on this point: heterologous expression of the SPG43 and NBIA
variants "resulted in similar alterations in the subcellular distribution of C19orf12".
The 2026 transport study, which the sweep also cites, goes further: it re-expressed the
patient allele itself in knockout cells and found that "the HSP pathogenic mutants G58R
and A63P, which were diffusely distributed in the cytosol, failed to rescue the
phenotype". So two experiments thirteen years apart, one on heterologous expression and
one on the patient allele in knockout cells, both contradict the premise the hypothesis
turns on. The 2013 paper also offers two accounts that do not depend on the protein at
all, different genetic or environmental modifiers elsewhere in the genome, or chance.
The hypothesis, both pieces of counter-evidence and the alternatives are all recorded,
the counter-evidence graded REFUTE against the node's own claim, and the question is
attached as a knowledge gap.

## Cited

- **PMID:43010030** - Sorensen et al. *Mitochondrial membrane protein-associated
  neurodegeneration (MPAN) in Denmark - prevalence, clinical features and molecular
  background.* Orphanet J Rare Dis 2026. PMC full text. The nationwide cohort: four
  patients from three families, one sibling pair and two unrelated probands, a
  national prevalence of
  1/1,500,000, the p.Ala63Pro versus p.Thr11Met contrast, the mis-localization
  hypothesis, the iron-as-epiphenomenon argument and the proposal to treat
  C19orf12 disease as a spectrum rather than as an NBIA.
- **PMID:43009488** - *ER-mitochondria contacts orchestrate mitochondrial transport
  via C19orf12.* Cell Discov 2026. PMC full text. What the protein does: an
  ER-anchored scaffold linking ER-mitochondria contact sites to Kinesin-1 loading
  through Miro1 and Kif5b, with a mouse recapitulating HSP features on its loss. Also
  the only variant-level functional work: p.Ala63Pro re-expressed in knockout cells is
  diffusely cytosolic and fails to rescue mitochondrial distribution.
- **PMID:41937575** - *Phase separation of C19orf12 regulates BNIP3 protein quality
  control and maintains neuronal...* Autophagy 2026. Abstract only. The second
  mechanism: BNIP3 turnover by phase separation, and a rodent model reproducing iron
  accumulation, axonal spheroids and neuroinflammation.
- **PMID:23857908** - Landouré et al. *Hereditary spastic paraplegia type 43 (SPG43)
  is caused by mutation in C19orf12.* Hum Mutat 2013. PMC full text. The origin of
  SPG43 and of the p.Ala63Pro allele, the absence of brain iron in the Malian
  sisters, the shared haplotype, and the subcellular-distribution experiment that
  cuts against the index paper's hypothesis.

## Found, not cited

| PMID | Year | Why not cited |
|---|---|---|
| 41992069 | 2026 | Neuropathologic characterisation of MPAN, which would have been the best source on what the iron deposits are. No PMC text. |
| 42692926 | 2026 | Juvenile MPAN with early parkinsonism. No PMC text. |
| 42973197 | 2026 | A Russian-language review of NBIA type 4. No PMC text. |
| 36863113 | 2023 | A novel frameshift in an MPAN pedigree impairing mitochondrial function. No PMC text, and the mechanism is covered by the two 2026 papers. |
| 43040389 | 2026 | PKAN clinical, radiological and genetic features. A different NBIA subtype with its own entry. |
| 20039086 | 2010 | The original SPG43 locus mapping, before the gene was found. Superseded by PMID:23857908. |
| 38301322 | 2024 | Childhood-onset HSP review. No PMC text and not C19orf12-specific. |
| 41559371, 38565923 | - | NUDT19 in renal lipid metabolism and an adipogenesis proteomic map. Returned by the function query and off topic. |

## Leads not taken

- **Table 1's per-patient grading.** The table grades findings per patient as +, ++
  or -, with no denominators to aggregate. With four patients no frequency band is
  defensible, so the entry carries the clinical features without bands and says why.
- **The supplementary videos and PET images.** Clinical illustration, nothing
  citable as text.
- **The founder-variant literature.** The Polish c.204_214del and Turkish c.32C>T
  founder alleles are described in references the index paper cites; the entry
  carries what the index paper itself states about them rather than re-deriving it.

## What the entry does with this

Creates the MPAN entry that the grouping NBIA entry pointed at and never had, with
`curated_in` added to that parent's MPAN subtype. Records the Danish prevalence with
its qualification, that every identified patient had consanguineous Middle Eastern
parents, so it is not an estimate for the ethnic Danish population. Clinical features
carry no frequency bands, because four patients support none. Mechanism runs from loss
of C19orf12 through impaired mitochondrial trafficking and failed BNIP3-dependent
mitophagy to neurodegeneration, with brain iron accumulation drawn as a consequence
rather than a cause, following the index paper's own argument that it may be an
epiphenomenon of tissue degeneration and that C19orf12 has not been shown to act in
iron homeostasis. The variant-dependent mis-localization hypothesis is recorded as a
provisional node carrying both the index paper's reasoning and the 2013 result that
contradicts it.
