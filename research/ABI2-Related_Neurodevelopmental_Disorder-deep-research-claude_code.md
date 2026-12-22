---
provider: claude_code
cached: false
run_kind: manual_literature_sweep
disease: ABI2-Related Neurodevelopmental Disorder
gene: ABI2
synonyms:
- ABI2-related neurodevelopmental syndrome
- ABI2 p.Tyr491Cys syndrome
- Abl-interactor 2 related neurodevelopmental disorder
searched_on: '2026-12-22'
databases:
- PubMed
records_found: 31
records_cited: 3
citation_count: 3
---

# ABI2-related neurodevelopmental disorder: literature sweep

This is a manual PubMed sweep, not a deep-research provider run. It was written to
support the new `ABI2-Related_Neurodevelopmental_Disorder` entry and records what the
literature holds, what was cited, and what was deliberately left out.

ABI2-related disease has no MONDO term and no disease-level OMIM entry, because the
gene-disease association was established only in 2026. The gene carries MIM 606442.
`disease_term` is therefore omitted from the entry, as it is in the twelve other
gene-named Mendelian entries in this knowledge base that outran ontology coverage.

## Searches

| # | Query | Records |
|---|---|---|
| 1 | `Abi2 mice neuronal migration dendritic spine` | 1 |
| 2 | `Abi2[tiab] AND (WAVE[tiab] OR Abl[tiab])` | 37 |
| 3 | `ABI2[tiab] AND neurodevelopmental[tiab]` | 3 |
| 4 | `"Abl interactor"[tiab] AND (brain[tiab] OR neuron*[tiab])` | 13 |
| 5 | `"WAVE regulatory complex"[tiab] AND (neurodevelopmental[tiab] OR intellectual disability[tiab])` | 21 |

Thirty-one distinct records were retrieved after removing overlaps; fifteen were
assessed by title and abstract. PMC availability was checked before any was considered
for citation, because an evidence snippet has to be verifiable against cached text.

## What the sweep found

The clinical literature on ABI2 is one paper. Searching ABI2 against
`neurodevelopmental` returns three records, and two of them are the same study: the
2026 report in Am J Hum Genet and its own 2025 medRxiv preprint. Before that study
there were two de novo missense variants reported in individuals with autism, with no
clinical information attached, which is why the authors say the gene-disease
association could not previously be established.

The experimental literature is older and sits almost entirely on one 2004 mouse paper.
Everything else the searches returned concerns the WAVE regulatory complex as
cell biology, or the other genes in it, rather than ABI2.

The gap this leaves is deliberate in the entry: no functional work has been done on
any of the three reported human variants, so the mechanism is recorded as provisional
and the question is attached to the pathophysiology as a knowledge gap.

## Cited

- **PMID:42971208** - Argilli et al. *Recurrent de novo ABI2 p.Tyr491Cys variants
  define a neurodevelopmental syndrome with corpus callosum hypoplasia and white
  matter abnormalities.* Am J Hum Genet 2026. PMC full text, green OA. The founding
  study and the source of every clinical count in the entry: nine unrelated
  individuals, three variants, the recurrent p.Tyr491Cys in seven of them, the
  neuroimaging pattern, and the split between recurrent and non-recurrent carriers.
- **PMID:15572692** - Grove et al. *ABI2-deficient mice exhibit defective cell
  migration, aberrant dendritic spine morphogenesis, and deficits in learning and
  memory.* Mol Cell Biol 2004. Abstract only, which is no bar to citing it. The only
  animal-model evidence: homozygous deletion of murine abi2 gives cell migration
  defects in neocortex and hippocampus, abnormal dendritic spine morphology and
  density, and memory deficits, with Abi downregulation impairing adherens junction
  formation and reducing Wave.
- **PMID:35139179** - Banka et al. *Activating RAC1 variants in the switch II region
  cause a developmental syndrome and alter neuronal morphology.* Brain 2022. PMC full
  text. Cited for the pathway the entry places this disorder in: de novo missense
  RAC1 variants cause a variable neurodevelopmental disorder, the variants
  over-activate the WAVE regulatory complex and Arp2/3 pathway, and knocking down the
  WRC component Cyfip rescues the neuronal morphology defects in Drosophila. That
  rescue is the strongest published evidence that WRC output, not RAC1 itself, is
  what the neuronal phenotype depends on.

## Found, not cited

| PMID | Year | Why not cited |
|---|---|---|
| 40475134 | 2025 | The medRxiv preprint of PMID:42971208, with the same first and senior author and eight of the same nine individuals. Citing both would count one cohort twice. |
| 39660913 | 2025 | Structural basis of the CYFIP2 and NCKAP1 autism-linked variants in the WRC. Abstract only, and the pathway context it carries is already held by the index paper and the RAC1 study. |
| 41531171 | 2026 | A familial NCKAP1 splice-site variant. No PMC text, and a different gene in the same complex. |
| 38981622 | 2024 | CYFIP2 and membraneless organelles. No PMC text; a different gene. |
| 37704042 | 2024 | CYFIP1 missense variants and intellectual disability. No PMC text; a different gene. |
| 39005466 | 2024 | A bioRxiv preprint on human accelerated regions and neural progenitor divisions. Not a clinical report and not ABI2-specific. |
| 40668190 | 2025 | WAVE complex geometry at membrane curvature. Cell biology with no disease content. |
| 23740246 | 2013 | Abi1 in smooth muscle contraction. A different paralog in a different tissue. |
| 25659148 | 2015 | Synaptosomal proteins binding alpha-synuclein. ABI2 appears only as one hit in a proteomic list. |
| 37902550, 39851568, 36131294 | - | GTP signalling in cancer, thyroid hormone in neurodegeneration, and GM2A in brain tissue. Returned by the pathway queries and off topic. |

## Leads not taken

- **The individual-level clinical table.** Figure 1D carries presence, absence and
  missing data per individual. The figure legend is in the cached text but the cell
  values are not, so every count in the entry comes from the prose, which states
  denominators for most features and not for others. Where the paper says only
  "common", the entry says so rather than inventing a band.
- **GeneMatcher and the authors' data-use agreement.** Detailed individual-level data
  is available on request. Nothing citable without it.
- **Functional assays on the human variants.** None exist. The paper's own closing
  sentence calls for them.

## What the entry does with this

Records an autosomal dominant disorder caused by de novo missense variants, with the
recurrent SH3-domain substitution p.Tyr491Cys separated from the two non-recurrent
variants throughout, because the paper's central observation is that the recurrent
variant carries the consistent neuroimaging phenotype and the other two do not.
Phenotype frequencies are banded only where the prose gives a denominator, and each
explanation names it. The pathophysiology runs from SH3-domain disruption to
WAVE-regulatory-complex signalling to actin dynamics to commissural development, every
node provisional, with the mouse model as the only experimental support and the
absence of human functional data recorded as an open question.
