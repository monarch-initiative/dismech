---
provider: claude_code
cached: false
run_kind: manual_literature_sweep
disease: BORCS8-Related Neurodevelopmental Disorder
mondo: MONDO:0975837
omim: '620987'
gene: BORCS8
synonyms:
- neurodegeneration, infantile-onset, with optic atrophy and brain abnormalities
- NEDOBA
- MEF2BNB
searched_on: '2026-12-29'
databases:
- PubMed
records_found: 32
records_cited: 7
citation_count: 7
---

# BORCS8-related neurodevelopmental disorder: literature sweep

This is a manual PubMed sweep, not a deep-research provider run. The disease was
first described in 2024, and PMID:42936411 calls itself the third paper on it,
so the primary literature is small enough to read in full. The sweep records
what PubMed holds, what the `BORCS8-Related_Neurodevelopmental_Disorder` entry
cites, and what it leaves out.

## Searches

| # | Query | Records |
|---|---|---|
| 1 | `BORCS8` | 8 |
| 2 | `BORCS8 AND (neurodegenerat* OR neurodevelopment*)` | 5 |
| 3 | `MEF2BNB` (the previous gene symbol) | 4 |
| 4 | `BORC deficiency` | 7 |
| 5 | `BORCopathy` | 0 |
| 6 | `BORCS5 AND mutation` | 5 |
| 7 | `BORC lysosome positioning Pu` | 5 |
| 8 | `BORC kinesin-1 axon lysosomes` | 2 |
| 9 | `BORC autophagosomes lysosomes fusion encounter` | 1 |
| 10 | `Borcs7 axonal` | 3 |

Searches 1 and 2 overlap. Of the four MEF2BNB hits, one is a BORC
cell-biology paper, two treat MEF2BNB only as an association or expression
signal, and the fourth also appears under search 1. Searches 4 and 6 were run
to find work on other BORC subunits. Searches 7 to 10 were targeted look-ups
for the BORC cell-biology papers the mechanism nodes cite. For the records not cited, only the titles
were read, from PubMed esummary output; no abstracts were cached.

## Disease reports: all three cited

- **PMID:38128568**: De Pace et al. 2024, *Brain*, PMC full text. This is the
  defining series: five children in three families, Table 1, MRI follow-up,
  allele assembly and lysosome-dispersal assays, and a borcs8 F0 zebrafish
  knockout. Every phenotype count in the entry comes from it.
- **PMID:40993886**: a 2026 *Clin Genet* report of a sixth child. Only the
  abstract is cached. Its clinical details are cited through the summary in
  PMID:42936411.
- **PMID:42936411**: a 2026 *Cureus* report of recurrent fetal semilobar
  holoprosencephaly with a homozygous splice-site variant. The authors call
  BORCS8 a candidate gene for this presentation.

## BORC biology: four cited

- **PMID:25898167**: Pu et al. 2015. Discovery of BORC, and of Arl8
  recruitment and lysosome positioning.
- **PMID:28320970**: Farías et al. 2017. BORC, Arl8, SKIP and kinesin-1 carry
  lysosomes into the axon.
- **PMID:28825857**: Jia et al. 2017. BORC is needed for autophagosome-lysosome
  encounter and fusion.
- **PMID:30067980**: Snouwaert et al. 2018. A Borcs7 truncation in mice causes
  progressive axonal dystrophy. Only the abstract is cached.

## Found, not cited

| PMID | Why not cited |
|---|---|
| 41887224, 40791729 | The BLOC1S1 cohort, published once in AJHG and once as a medRxiv preprint. Its disease is curated as a separate entry. |
| 42103727 | An interferon-stimulated-gene atlas in which BORCS8 is one screened gene. It says nothing about the disease. |
| 38134459, 33362776 | A chicken carcass-trait GWAS and a celiac PBMC expression study. Neither concerns the disease. |
| 26859814, 25271210 | MEF2BNB as a polygenic-score or arterial-expression signal. Unrelated to the disease. |
| 28823680, 32553155 | BORC and ARL-8 in axonal transport of synaptic vesicle precursors, and how those precursors and lysosomes are moved by different mechanisms. This is relevant BORC biology, but the entry's lysosome-transport claims are already carried by PMID:28320970. |
| 41557793, 39740668 | BORC structure and assembly, and how BORC assemblies take up BLOC-1 subunits. These could add support to the assembly node, which is already supported by the patient-allele experiments in PMID:38128568. |
| 42827379, 40621786 | Two reports of BORCS5 patients: a loss-of-function variant in a neurodevelopmental disorder, and neuroaxonal dystrophy with osteopetrosis from a biallelic nonsense variant. They bear on the wider BORC-deficiency syndrome mentioned in the entry's notes, but concern a different gene. A candidate for a future BORC-deficiency grouping. |
| 43177955 | A December 2026 Research Square preprint on a biallelic BORCS7 truncation in childhood neurodegeneration. It concerns a different gene and is not yet peer reviewed. The same grouping would apply. |
| 38600167 | mRNA transport on lysosomal vesicles and axonal degeneration. Possibly relevant to the axonopathy node; not read further. |
| 40827851, 35587649, 29339408 | Hits for the BLOC-1 subunit BLOS1/BLOC1S1: platelet dense granules, Brucella infection, and the zebrafish swimbladder. These are BLOC-1 biology, not BORCS8 disease. |
| 39016685, 41360263, 31222839 | Lysosomal trafficking as synthetic lethal with NF1 loss, ER stress adaptation, and gastric cancer driver genes. Not about this disease. |
| 27851960, 28993468, 39416115 | BORC acting upstream of kinesins 1 and 3, the Ragulator-BORC link to amino-acid sensing, and lysosome positioning in mTOR activation. This is BORC biology beyond what the entry claims. |
| 30185380 | A commentary on the Borcs7 mouse paper, which is cited directly as PMID:30067980. |
