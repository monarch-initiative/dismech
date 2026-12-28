---
provider: claude_code
cached: false
run_kind: manual_literature_sweep
disease: Neurodevelopmental Disorder With Behavioral Abnormalities, Absent Speech, and Hypotonia
mondo: MONDO:0032878
omim: '618718'
gene: NTNG2
synonyms:
- NEDBASH
- NTNG2-related neurodevelopmental disorder
searched_on: '2026-12-28'
databases:
- PubMed
records_found: 54
records_cited: 8
citation_count: 8
---

# NTNG2 neurodevelopmental disorder (NEDBASH): literature sweep

This is a manual PubMed sweep, not a deep-research provider run. It was written to
support the new `Neurodevelopmental_Disorder_With_Behavioral_Abnormalities_Absent_Speech_And_Hypotonia`
entry and records what the literature holds, what was cited, and what was left out.

## Searches

| # | Query | Records |
|---|---|---|
| 1 | `NTNG2` | 54 |

The gene symbol is specific enough that one query returns the whole human disease
literature together with the mouse netrin-G2 literature and a long tail of
expression and bioinformatics papers. Every record title was read; candidates were
fetched with `just fetch-reference`. `just check-genereviews` reports no GeneReviews
chapter for this disorder.

## What the sweep found

Four human reports describe the disease:

- **PMID:31372774** (Abu-Libdeh et al., Neurogenetics 2019, abstract only): a homozygous
  founder frameshift, c.376dup, in eight individuals from four families with global
  developmental delay, hypotonia, secondary microcephaly and autistic features.
- **PMID:31668703** (Dias et al., Am J Hum Genet 2019, full text): seven homozygous
  missense variants in 16 individuals from seven families. Table 1 gives per-feature
  counts, which the entry uses for its frequency bands. Missense variants reduce
  netrin-G2 at the cell surface in transfected HeLa cells, and Ntng2 knockdown in N2a
  cells reduces neurite outgrowth.
- **PMID:31692205** (Heimer et al., Hum Mutat 2020, abstract only): the same c.376dup
  frameshift in three MECP2-negative individuals from two families with a Rett-like
  phenotype and areflexia; Ntng2 knockdown impairs neuronal morphology and cortical
  migration. Because the allele is the same founder frameshift, these individuals may
  overlap with the Abu-Libdeh families; the entry does not add the counts together.
- **PMID:39151821** (Chen et al., J Genet Genomics 2024, abstract only): compound
  heterozygous c.547delC and c.605G>A (p.Trp202Ter) with developmental delay,
  intellectual disability, hypotonia and facial dysmorphism. The abstract does not
  state the number of patients. A knock-in mouse carrying both alleles has hypotonia,
  learning and memory deficits, reduced CaMKII levels and GluA1 Ser831
  phosphorylation, and impaired LTP; a CaMKII agonist improved cognition.

The mechanism beyond the cell-surface defect comes from mouse netrin-G2 work: in
knockout mice NGL-2 spreads along the dendrite instead of staying in its segment
(PMID:17785411), and netrin-G mutant synapses show altered plasticity
(PMID:25411505). Knockout behavior is reported inconsistently: absent acoustic
startle with otherwise normal performance (PMID:17973922), a microtremor
(PMID:33450333), and, as cited by Dias et al., broad learning, memory, visual and
motor deficits in an extensive battery.

## Cited

PMIDs 31372774, 31668703, 31692205, 39151821 (human reports); 17785411, 25411505,
17973922, 33450333 (mouse netrin-G2 studies). See the citations sidecar.

## Found, not cited

| PMID | Year | Why not cited |
|---|---|---|
| 26746425 | 2016 | Netrin-G presynaptic family and postsynaptic properties in mouse behavior. Fetched, then its cache file removed as uncited: the entry's plasticity claims are carried by PMID:25411505 and PMID:39151821. It may be the primary study behind the knockout behavioral battery that PMID:31668703 cites; a follow-up could cite it directly. |
| 27421841 | 2016 | KDM5C variants downregulate netrin-G2 in Neuro2a cells. A different disease (KDM5C intellectual disability). |
| 17507910, 15705354, 20079890 | 2005-2010 | NTNG2 expression or association in schizophrenia and bipolar disorder. Separate susceptibility literature, not this recessive disorder. |
| 20382146 | 2010 | Netrin-G2 expression in temporal lobe epilepsy tissue. Not about this disorder. |
| 22041449, 21946559, 22048335 | 2011 | Netrin-G2/NGL-2 crystal structures. Background for the binding interface; the entry quotes a binding affinity from PMID:17973922 instead. |
| Remaining records | - | Cancer prognosis, microRNA, transcriptomic and unrelated-tissue studies that mention NTNG2 in passing. |

The reasons in this table are from the PubMed titles and summaries read during the
sweep; apart from 26746425, these records were not fetched into `references_cache/`.

## What the entry does with this

Records an autosomal recessive NTNG2 loss-of-function disorder. Phenotype frequency
bands come from the missense cohort's Table 1 and are left unset where that table
lumps features, unless the text states the frequency separately (as it does for
global developmental delay). The causal chain from the human cell-surface defect to receptor
mislocalization, altered plasticity and neurite outgrowth rests on mouse and cell
work. Two edges are typed direct: variants to loss of cell-surface netrin-G2 (shown
for the missense variants in transfected cells) and loss of netrin-G2 to NGL-2
dispersion (shown in knockout mice). The others, to altered plasticity, neurite
outgrowth, intellectual disability, developmental delay, hypotonia and, by analogy
with the NGL-2 knockout, autistic behavior, are typed indirect, and each says where
its evidence comes from.
