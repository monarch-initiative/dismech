# Coverage audit: dismech cell types and diseases in CELLxGENE Census

**Census release audited:** 2025-11-08 (`census_version="stable"`, schema 2.4.0, `cellxgene-census` 1.18.0).
**Scope:** Homo sapiens, `is_primary_data == True`, `census_data` experiment (dissociated single cell). The `census_spatial_sequencing` experiment is reported separately and excluded from every comparison count.
**Measured base:** 96,591,226 cells, 872 cell-type terms, 187 distinct MONDO/PATO disease components, 565 datasets, 14,424 (dataset, donor) pairs, 70 `tissue_general` values.

## Summary

CELLxGENE Census covers the dismech cell-type vocabulary well and the dismech disease vocabulary barely. Of 684 dismech Cell Ontology terms, 435 (63.6%) exist in Census as exact annotations, and all 249 absent terms resolve to a Census-annotated CL ancestor at a median distance of 1 edge. Of 4,565 distinct dismech MONDO disease ids, 88 (1.9%) appear in Census at all, accounting for 98 of 4,584 dismech entries (2.1%). That asymmetry is the central result of the audit. dismech's cell types are the common types every atlas annotates; dismech's diseases are rare monogenic disorders that no single-cell atlas has sampled.

Coverage degrades further when the question changes from "is it present" to "can I run a comparison". Requiring at least 3 disease donors and 3 normal donors inside the same dataset, 53 of the 88 matched diseases qualify. Adding the requirement that both arms share a sequencing assay keeps 51. Converting the surviving designs into statistical power, only 5 diseases can detect a Cohen's d of 1.0 at a genome-wide Bonferroni threshold of 2.5e-6: Alzheimer disease (minimum detectable d = 0.44), schizophrenia (0.62), Lewy body dementia (0.65), systemic lupus erythematosus (0.72) and COVID-19 (0.89). Parkinson disease sits just outside at 1.05. Twenty diseases reach d <= 1.0 at a nominal alpha of 0.05, which is enough for targeted hypotheses on a short gene list. The remaining 33 are pilot scale, with median detectable effects above d = 2.

On the cell-type axis, 171 of 684 dismech terms (25.0%) take part in at least one testable (disease, cell type, dataset) triple. Weighted by how often dismech cites each term, those 171 absorb 6,172 of 11,378 citations (54.2%), so usable coverage is twice what the term count suggests. The residual gap is organised by tissue: hepatocyte (257 dismech entries, 122,143 cells, 77,599 of them from diseased donors, never 3 donors per arm in one dataset), chondrocyte (207), skeletal muscle fibre (187, zero disease cells), osteoblast (185), neural progenitor cell and Purkinje cell (135 and 130, both zero disease cells), motor neuron (110, 1,191 cells). Cochlear outer and inner hair cells (113 entries combined) have no Census annotation and no annotated ancestor carrying cells. Liver, cartilage, bone, skeletal muscle, retina, inner ear and spinal cord are present in Census as healthy atlases with no matched diseased donors.

Five artifacts carry the full audit: `cell_type_coverage.csv` (684 rows, 29 columns), `disease_coverage.csv` (89 rows, 32 columns), `cell_type_gaps.csv` (513 rows), `disease_proxy_resolution.csv` (4,477 rows), `testable_triples.csv` (1,463 rows), plus the ranked markdown table in `coverage_summary.md`.

## Key findings

### F001. Census covers 64% of dismech cell types and 1.9% of dismech diseases

A full pass over human obs in Census 2025-11-08 with `is_primary_data == True` returned 96,591,226 cells, of which 62,464,283 carry PATO:0000461 (normal) and 34,126,943 come from donors with a disease annotation. Against that base, 435 of 684 dismech CL terms appear as exact `cell_type_ontology_term_id` values, covering 89.3% of the 11,565 dismech cell-type citations, and 214 of them have at least 1,000 cells from non-normal donors. Of 4,565 distinct dismech MONDO ids, 88 appear as a component of a Census disease field and 80 as an exact whole-field value.

The citation-weighted figure (89.3%) is much higher than the term-weighted figure (63.6%) because dismech citations concentrate on neuron (741 entries), fibroblast (472), macrophage (387) and other broadly annotated types. The same concentration does not exist on the disease axis, where dismech entries are spread thinly over thousands of distinct disorders.

![Census coverage of the dismech vocabulary. Cell-type presence and disease-state cell counts on the left, donor balance and the disease analysability funnel on the right. 435 of 684 cell types are annotated exactly; 88 of 4,565 diseases appear at all.](figures/plot_1.png)

*Census coverage of the dismech vocabulary. Cell-type presence and disease-state cell counts on the left, donor balance and the disease analysability funnel on the right. 435 of 684 cell types are annotated exactly; 88 of 4,565 diseases appear at all.*

### F002. 53 matched diseases support a within-dataset, donor-level comparison with at least 3 donors per arm

Donors were counted as (dataset_id, donor_id) pairs, and a dataset qualified for a disease if it held at least 3 donors annotated with that disease and at least 3 donors annotated PATO:0000461. 53 of the 88 matched diseases (60%) qualify in at least one dataset.

| Disease | MONDO | Qualifying datasets | Disease donors | Normal donors | Disease cells |
|---|---|---|---|---|---|
| COVID-19 | MONDO:0100096 | 16 | 684 | 473 | 3,988,578 |
| Alzheimer disease | MONDO:0004975 | 9 | 600 | 344 | 2,711,926 |
| schizophrenia | MONDO:0005090 | 2 | 177 | 407 | - |
| systemic lupus erythematosus | MONDO:0007915 | 1 | 162 | 99 | - |
| Parkinson disease | MONDO:0005180 | 3 | 121 | 311 | 1,820,513 |
| Lewy body dementia | MONDO:0007488 | 2 | 112 | 287 | - |
| chronic kidney disease | MONDO:0005300 | 2 | 76 | 51 | - |
| Crohn disease | MONDO:0005011 | 8 | 71 | 270 | - |
| colon adenocarcinoma | MONDO:0002271 | 1 | 62 | 36 | - |
| colorectal cancer | MONDO:0005575 | 5 | 56 | 198 | - |

Cell count is a poor guide to analysability. 35 matched diseases have cells but no normal donors in the same datasets, so no within-dataset comparison exists at all: neuroblastoma MONDO:0005072 (372,619 cells, 22 donors, 1 dataset, 0 normal donors), clear cell renal carcinoma MONDO:0005005 (187,792 cells) and triple-negative breast carcinoma (161,048 cells) are the largest. Each of those would need controls borrowed from another dataset, which replaces a biological contrast with a batch contrast.

### F003. Every absent dismech cell type resolves through the CL hierarchy

The CL `is_a` graph was parsed from `cl-basic.obo` (3,899 terms, 5,262 edges), which contains 869 of the 872 Census human CL terms and all 684 dismech terms. For each of the 249 dismech terms absent from Census, the nearest Census-annotated ancestor was found. All 249 resolve, at a median distance of 1 edge. 37 of them also have at least one Census-annotated descendant. No absent dismech term is obsolete or an alt_id in current CL.

| dismech term | CL id | Nearest Census ancestor | Distance |
|---|---|---|---|
| growth plate cartilage chondrocyte | CL:1000217 | chondrocyte | 1 |
| epithelioid macrophage | CL:0002150 | macrophage | 1 |
| hippocampal neuron | CL:0002608 | cerebral cortex neuron | 1 (3 descendants, 56,541 cells) |
| sperm | CL:0000019 | cell | 2 |
| cochlear outer hair cell | CL:0000601 | neuronal receptor cell | 4 |

Distance-1 cases are resolution mismatches: dismech cites a finer type than Census annotates, and the parent is a usable proxy. Distance-3 or greater cases (auditory hair cells, sperm, ameloblast) are gaps in single-cell coverage, not gaps in annotation granularity.

### F004. The audit reconciles with Census `summary_cell_counts` only after splitting spatial data out

The obs pass over `census_data/homo_sapiens` gave 96,591,226 primary cells, while `census_info/summary_cell_counts` reports `unique_cell_count` = 99,633,637 for the "all" category. The gap of 3,042,411 is exactly the `census_spatial_sequencing/homo_sapiens` experiment (1,634,667 Slide-seqV2 spots and 1,407,744 Visium Spatial Gene Expression V1 spots, all flagged primary). 96,591,226 + 3,042,411 = 99,633,637, an exact match, which confirms the obs pass is complete.

`summary_cell_counts` therefore pools dissociated cells with spatial spots, and its per-term counts overstate single-cell coverage: endothelial cell CL:0000115 is 1,247,619 there against 834,933 dissociated cells (-33%), kidney proximal convoluted tubule epithelial cell CL:1000838 is 144,185 against 20,704 (-86%), and "unknown" is 3,184,801 against 2,297,946. One dismech disease, renal cell carcinoma MONDO:0005086, exists in Census only as spatial data (238,027 spots, 9 datasets), and three dismech cell types (CL:0000648, CL:0010005, CL:1000477) are spatial only. Counting any of those as single-cell coverage would be wrong, so `summary_cell_counts` was used only as a total-count check.

### F005. Assay matching removes 2 of 53 diseases; Alzheimer disease and COVID-19 carry strong assay imbalance

For the 72 datasets that qualify under the 3v3 rule, `assay`, `suspension_type` and `sex` were read at donor level (5,658 donor x assay rows, 25,369,550 cells). Across 106 qualifying (disease, dataset) pairs, 1 is fully assay-confounded (disjoint assay sets between arms), 88 have Cramer's V below 0.3 between arm and assay, and 8 have V >= 0.5. Requiring at least 3 donors per arm on a shared assay, 101 of 106 pairs survive and 51 of 53 diseases keep a clean design. Melanoma MONDO:0005105 (V = 1.00) and uveal melanoma MONDO:0006486 (V = 0.94) are lost.

The largest designs carry the worst imbalance. COVID-19 reaches V = 0.544 across 14 datasets (614 disease and 321 normal donors on shared assays) and Alzheimer disease V = 0.501 across 9 datasets (590 vs 332). 15 of 106 pairs have a female-fraction gap above 0.3 between arms: amyotrophic lateral sclerosis (0.56), Lewy body dementia (0.45), Alzheimer disease (0.41), acute kidney failure (0.41). Fully clean designs (V = 0, sex gap <= 0.2) include schizophrenia (177 vs 407 donors), systemic lupus erythematosus (162 vs 99), Parkinson disease (121 vs 311) and chronic kidney disease (76 vs 51). Donor count alone overstates how clean a Census comparison is, so assay and sex belong in the model as covariates for the imbalanced designs.

![Confound screening and testability. Left: assay Cramer's V against sex gap per qualifying (disease, dataset) pair. Centre: which dismech cell types are testable in which disease. Right: the analysability funnel from matched diseases to assay-matched 3v3 designs.](figures/plot_2.png)

*Confound screening and testability. Left: assay Cramer's V against sex gap per qualifying (disease, dataset) pair. Centre: which dismech cell types are testable in which disease. Right: the analysability funnel from matched diseases to assay-matched 3v3 designs.*

### F006. 1,025 testable disease x cell-type pairs exist, 739 of them on a dismech-cited cell type

A testable triple is a (disease, cell type, dataset) where at least 3 disease donors and at least 3 normal donors each contribute at least 10 cells of that type inside the same dataset. There are 1,463 such triples, collapsing to 1,025 distinct (disease, cell type) pairs across 53 diseases and 274 cell types. 739 of the 1,025 use a cell type that dismech cites.

| Disease | dismech-cited cell types available |
|---|---|
| COVID-19 | 82 |
| Crohn disease | 53 |
| colorectal cancer | 40 |
| chronic obstructive pulmonary disease | 36 |
| ulcerative colitis | 30 |
| colon adenocarcinoma | 30 |
| periodontitis | 22 |
| Alzheimer disease | 21 |
| common variable immunodeficiency | 20 |
| chronic kidney disease | 18 |

The practical unit of work is the disease x cell type pair. Alzheimer disease has 590 usable donors but only 21 dismech-cited cell types available at 10 or more cells per donor, because brain atlases annotate a narrow set of types. COVID-19 spans 82 because its datasets cover blood, lung, nose and gut.

### F007. The disease gap is a rare-disease gap

MONDO (`mondo-base.obo`, 36,104 terms, 46,458 `is_a` edges) flags 3,946 of 4,565 dismech ids (86.4%) as members of a rare subset. Match rate against the 186 MONDO terms annotated in Census human single-cell data: 52 of 3,946 rare (1.32%) versus 36 of 619 non-rare (5.82%). Fisher exact OR = 0.216, p = 1.35e-10.

The 1.9% figure is a composition effect. dismech is built around monogenic and rare disorders; single-cell atlases are built around common complex and oncological conditions where donor recruitment is tractable. The limiting factor is patient availability per disorder, so Census growth will not close this gap quickly.

### F008. MONDO back-off rescues 3% of dismech entries; 73% have no Census disease relative at all

For the 4,477 unmatched dismech MONDO ids, the nearest Census-annotated MONDO ancestor was computed over the `is_a` graph.

| Distance to nearest Census-annotated MONDO ancestor | dismech ids | share |
|---|---|---|
| 0 (exact match) | 88 | 1.9% |
| 1 | 134 | 2.9% |
| 2 | 334 | 7.3% |
| 3 | 368 | 8.1% |
| 4 | 208 | 4.6% |
| 5-7 | 101 | 2.2% |
| none | 3,332 | 73.0% |

By dismech entry (n = 4,584): 98 entries (2.1%) have an exact match, 137 (3.0%) a distance-1 proxy, 1,016 (22.2%) a distance 2-7 proxy, and 3,333 (72.7%) no Census relative. Only 26 of the 134 distance-1 proxies point to an ancestor that itself supports an assay-matched 3v3 design. Those are the usable ones: parkinsonian-pyramidal syndrome MONDO:0009830 and mitochondrial Parkinson disease MONDO:0010796 back off to Parkinson disease (1,955,857 cells); central nervous system lupus MONDO:0043985 and neonatal lupus erythematosus MONDO:0018360 to systemic lupus erythematosus (777,258 cells); diabetic kidney disease MONDO:0005016 to chronic kidney disease (266,542 cells); Naxos disease MONDO:0011017 to arrhythmogenic right ventricular cardiomyopathy (104,496 cells).

The commonest ancestors reached are generic grouping terms that share almost no mechanism with the specific disorder: hematologic disorder MONDO:0005570 (224 dismech diseases back off to it), inflammatory disease MONDO:0021166 (173), epilepsy MONDO:0005027 (120), digestive system disorder MONDO:0004335 (118). Ontological back-off works for cell types and fails for diseases. The honest coverage number is 2.1% exact plus 3.0% at a usable distance-1 proxy.

![The disease gap by rarity and ontology distance. Rare-subset dismech terms match Census at 1.32% versus 5.82% for non-rare terms (Fisher OR 0.216, p = 1.35e-10), and 72.7% of dismech entries have no Census disease relative at any MONDO distance.](figures/plot_3.png)

*The disease gap by rarity and ontology distance. Rare-subset dismech terms match Census at 1.32% versus 5.82% for non-rare terms (Fisher OR 0.216, p = 1.35e-10), and 72.7% of dismech entries have no Census disease relative at any MONDO distance.*

### F009. Only 5 of 53 feasible diseases are powered to detect d = 1.0 genome-wide

For each of the 1,463 testable triples, the minimum detectable Cohen's d at 80% power was solved from the noncentral t distribution using the donor counts per arm. Across all triples the median detectable d is 1.29 at alpha = 0.05 and 2.99 at alpha = 2.5e-6 (Bonferroni over 20,000 genes); quartiles are 0.94/1.65 nominal and 2.02/4.38 genome-wide.

Taking each disease's best triple, 20 of 53 reach d <= 1.0 at alpha = 0.05, and 5 do so genome-wide.

| Rank | Disease | MONDO | Donors disease/normal | d at 0.05 | d at 2.5e-6 | max assay V | max sex gap |
|---|---|---|---|---|---|---|---|
| 1 | Alzheimer disease | MONDO:0004975 | 600 / 344 | 0.22 | 0.44 | 0.50 | 0.41 |
| 2 | schizophrenia | MONDO:0005090 | 177 / 407 | 0.31 | 0.62 | 0.00 | 0.04 |
| 3 | Lewy body dementia | MONDO:0007488 | 112 / 287 | 0.32 | 0.65 | 0.00 | 0.45 |
| 4 | systemic lupus erythematosus | MONDO:0007915 | 162 / 99 | 0.36 | 0.72 | 0.00 | 0.07 |
| 5 | COVID-19 | MONDO:0100096 | 684 / 473 | 0.44 | 0.89 | 0.85 | 0.33 |
| 6 | Parkinson disease | MONDO:0005180 | 121 / 311 | 0.52 | 1.05 | 0.00 | 0.18 |
| 7 | colon adenocarcinoma | MONDO:0002271 | 62 / 36 | 0.60 | 1.25 | 0.22 | 0.03 |
| 8 | cystic fibrosis | MONDO:0009061 | 22 / 228 | 0.65 | 1.33 | 0.42 | 0.29 |
| 9 | chronic obstructive pulmonary disease | MONDO:0005002 | 32 / 247 | 0.71 | 1.45 | 0.33 | 0.29 |
| 10 | myelodysplastic syndrome | MONDO:0018881 | 45 / 138 | 0.69 | 1.46 | 0.00 | 0.16 |
| 11 | frontotemporal dementia | MONDO:0017276 | 33 / 273 | 0.75 | 1.50 | 0.00 | 0.27 |
| 12 | type 1 diabetes mellitus | MONDO:0005147 | 21 / 165 | 0.74 | 1.51 | 0.33 | 0.23 |
| 13 | diabetes mellitus | MONDO:0005015 | 41 / 26 | 0.72 | 1.53 | 0.00 | 0.11 |
| 14 | chronic kidney disease | MONDO:0005300 | 76 / 51 | 0.74 | 1.59 | 0.00 | 0.11 |
| 15 | type 2 diabetes mellitus | MONDO:0005148 | 28 / 163 | 0.88 | 1.80 | 0.13 | 0.12 |
| 16 | Crohn disease | MONDO:0005011 | 71 / 270 | 0.86 | 1.81 | 0.24 | 0.27 |
| 17 | plasma cell myeloma | MONDO:0009693 | 55 / 11 | 0.94 | 2.01 | 0.00 | 0.09 |
| 18 | acute kidney failure | MONDO:0002492 | 30 / 51 | 0.93 | 2.09 | 0.00 | 0.41 |
| 19 | melanoma | MONDO:0005105 | 32 / 21 | 0.94 | 2.13 | 1.00 | 0.31 |
| 20 | colorectal cancer | MONDO:0005575 | 56 / 198 | 1.02 | 2.19 | 0.30 | 0.21 |

The full 53-row ranking is in `coverage_summary.md`. The weakest feasible designs are benign prostatic hyperplasia (6 vs 3 donors, d = 11.61), atrial fibrillation (7 vs 5, d = 6.57), opiate dependence (6 vs 6, d = 6.48), arrhythmogenic right ventricular cardiomyopathy (8 vs 6, d = 5.29) and listeriosis (4 vs 12, d = 5.15). A 3-donors-per-arm threshold marks what is technically possible, not what is informative.

![Minimum detectable Cohen's d at 80% power, per disease (best triple) and across all 1,463 testable triples, at nominal alpha 0.05 and at a genome-wide Bonferroni threshold of 2.5e-6. Five diseases clear d = 1.0 genome-wide.](figures/plot_4.png)

*Minimum detectable Cohen's d at 80% power, per disease (best triple) and across all 1,463 testable triples, at nominal alpha 0.05 and at a genome-wide Bonferroni threshold of 2.5e-6. Five diseases clear d = 1.0 genome-wide.*

### F010 and F012. 171 cell types are testable, and they absorb 54% of dismech citations

Joining the 1,463 testable triples back to the dismech cell-type list, 171 of 684 terms (25.0%) appear in at least one triple. Coverage degrades at every step: 684 cited terms, 435 annotated in Census, 214 with at least 1,000 disease-state cells, 171 usable in a donor-level comparison. The binding constraint at the last step is that the same type must be captured in enough donors on both arms of one dataset, which fails for types that are rare per donor even when abundant in total.

Weighting each term by its dismech citation count changes the picture.

| Tier | CL terms | share of 684 | dismech citations | share of 11,378 |
|---|---|---|---|---|
| A testable donor-level (>= 3 donors per arm, >= 10 cells per donor) | 171 | 25.0% | 6,172 | 54.2% |
| B in Census, >= 1,000 disease cells, no 3v3 design | 55 | 8.0% | 1,254 | 11.0% |
| C in Census, < 1,000 disease cells | 209 | 30.6% | 2,733 | 24.0% |
| D absent as exact label, Census descendants annotated | 37 | 5.4% | 205 | 1.8% |
| E absent as exact label, only a Census ancestor | 212 | 31.0% | 1,014 | 8.9% |

No dismech term is unresolvable against the CL hierarchy, so there is no sixth tier. The largest single gaps by citation count, all with no testable comparison, are hepatocyte CL:0000182 (257 entries, 122,143 cells, 77,599 from diseased donors), chondrocyte CL:0000138 (207, 32,083 cells), skeletal muscle fibre CL:0008002 (187, 22,993 cells, 0 disease cells), osteoblast CL:0000062 (185, 6,270 cells), neural progenitor cell CL:0011020 (135, 219,529 cells, 0 disease cells), Purkinje cell CL:0000121 (130, 381,978 cells, 0 disease cells), motor neuron CL:0000100 (110, 1,191 cells). Cochlear outer and inner hair cells CL:0000601 and CL:0000589 (57 and 56 entries) have no Census annotation and resolve only to "neuronal receptor cell", which itself carries no cells.

![Left: Census support for the 684 dismech cell types, by term count and by dismech citation count. Right: the 18 most-cited dismech cell types with no testable disease-vs-normal comparison, annotated with their total Census cell count.](figures/plot_5.png)

*Left: Census support for the 684 dismech cell types, by term count and by dismech citation count. Right: the 18 most-cited dismech cell types with no testable disease-vs-normal comparison, annotated with their total Census cell count.*

### F011. The aggregation reproduces on live Census queries, and donor_id is unique only within a dataset

Four rows were re-queried against the live Census with independent value filters, and all matched the checkpointed aggregate exactly on cells, datasets and donors: systemic lupus erythematosus MONDO:0007915, 777,258 cells / 1 dataset / 162 donors; dilated cardiomyopathy MONDO:0005021, 482,581 / 1 / 52; pulmonary ionocyte CL:0017000, 2,623 / 8 / 105; cardiac muscle cell CL:0000746, 496,299 / 11 / 259.

The ionocyte row reconciles the probe job's figure of 104 donors. There are 104 distinct `donor_id` strings but 105 (dataset_id, donor_id) pairs, because the string "3" occurs in 2 datasets. Across the whole human Census, 10,751 distinct `donor_id` strings span 14,424 (dataset_id, donor_id) pairs, and 1,025 strings occur in more than one dataset. The extreme cases are Allen Brain donors such as H19.30.001 and H18.30.002, each appearing in 92 datasets. Cross-dataset donor totals are therefore upper bounds: COVID-19 766 pairs against 683 distinct strings, Crohn disease 71 against 37, Parkinson disease 163 against 127. Both counts are reported in `disease_coverage.csv`. Every 3v3 criterion in this audit is computed within a single dataset, so the feasibility and power rankings are unaffected.

One further parsing caveat: `disease_ontology_term_id` can hold several MONDO ids joined by ` || ` (82 such combinations exist). A dismech id counts as matched if it is any component of the field; the `exact_field_cells` column gives the count from single-term rows only.

## Interpretation: where the coverage is lost

The audit is a funnel with two independent arms that meet at the (disease, cell type, dataset) triple. On the disease arm, the loss is almost entirely at the first step, because dismech is a rare-disease knowledge base. On the cell-type arm, the loss is spread across annotation granularity, disease-state sampling and per-donor abundance.

```dot
digraph audit {
  rankdir=TB;
  "dismech diseases\n4,565 MONDO ids" -> "In Census\n88 (1.9%)" [label="rare-subset\npenalty OR 0.216"];
  "In Census\n88 (1.9%)" -> "Normal donors in\nsame datasets\n53";
  "Normal donors in\nsame datasets\n53" -> "Assay-matched\n51";
  "Assay-matched\n51" -> "Powered for d<=1.0\ngenome-wide\n5";
  "dismech diseases\n4,565 MONDO ids" -> "Distance-1 MONDO\nproxy 134" [style=dashed,label="back-off"];
  "Distance-1 MONDO\nproxy 134" -> "Proxy with 3v3\ndesign 26" [style=dashed];

  "dismech cell types\n684 CL terms" -> "Annotated in Census\n435 (63.6%)";
  "Annotated in Census\n435 (63.6%)" -> ">=1,000 disease cells\n214";
  ">=1,000 disease cells\n214" -> "Testable at donor level\n171 (54.2% of citations)";
  "dismech cell types\n684 CL terms" -> "Absent, CL ancestor\nresolves 249" [style=dashed];

  "Powered for d<=1.0\ngenome-wide\n5" -> "1,463 testable triples\n1,025 disease x cell type pairs";
  "Testable at donor level\n171 (54.2% of citations)" -> "1,463 testable triples\n1,025 disease x cell type pairs";
}
```

Three things follow from the structure of that funnel.

The two axes fail for different reasons, so they need different remedies. Cell-type misses are resolution mismatches that an ontology lookup fixes: all 249 absent terms have a Census ancestor, median distance 1, and a parent such as "macrophage" is a legitimate stand-in for "epithelioid macrophage". Disease misses are absences of data: 73.0% of unmatched dismech ids have no Census-annotated MONDO ancestor at any distance, and the ancestors that do exist are grouping terms such as "hematologic disorder" that carry no mechanistic content. Back-off is a working strategy on one axis and a misleading one on the other.

Abundance does not predict analysability. Purkinje cells have 381,978 Census cells and zero from diseased donors. Neuroblastoma has 372,619 cells and zero normal donors in its dataset. Hepatocytes have 77,599 disease-state cells spread across donors and datasets in a way that never reaches 3 donors per arm. A coverage report built on cell counts alone would rank all three as well covered.

Power, not feasibility, sets the usable shortlist. The 3v3 criterion admits 53 diseases, but the median testable triple detects only d = 2.99 genome-wide. Treating the output as five well-powered diseases, about twenty usable for targeted hypotheses at alpha 0.05, and the rest as pilot scale is the accurate reading.

| Question | Outcome |
|---|---|
| Does Census cover the dismech cell-type vocabulary? | Partially. 63.6% of terms exact; 25.0% of terms and 54.2% of citations testable. |
| Does Census cover the dismech disease vocabulary? | No. 1.9% of MONDO ids, 2.1% of entries. |
| Can matched diseases be compared to normal within a dataset? | Yes for 53 of 88 (60%) at 3 donors per arm. |
| Is arm confounded with assay or sex? | Mostly no (V = 0 in 31 of 53), but V > 0.5 for COVID-19, melanoma, uveal melanoma, hypersensitivity pneumonitis, periodontitis and Alzheimer disease. |
| Are the feasible comparisons powered? | No. 5 of 53 reach d <= 1.0 genome-wide; median triple detects d = 2.99. |
| Do absent dismech terms resolve through the ontology? | Yes for all 249 cell types; for diseases only 134 of 4,477 at distance 1. |

## Evidence base

The audit is a direct measurement against CELLxGENE Census 2025-11-08, so its primary evidence is the data itself rather than the literature. One paper was reviewed, and it supports the mechanism behind the cell-type end of the funnel.

[PMID: 40027755](https://pubmed.ncbi.nlm.nih.gov/40027755/), *A single-cell transcriptomic atlas of developing inhibitory neurons reveals expanding and contracting modes of diversification*, states that "The rarity of individual inhibitory neuron types often leads to their underrepresentation in single-cell RNA sequencing (scRNAseq) datasets, limiting insights into their developmental trajectories", and the authors respond by building a computational pipeline to enrich and integrate rare cell types across multiple datasets, assembling over 51,000 SST+ neurons into the Dev-SST-Atlas. This matches finding F010 directly. The step that eliminates the most dismech cell types in this audit is not absence from Census but insufficient cells per donor on both arms of a single dataset, which is the same per-donor rarity problem. It also indicates the remedy the paper took: pooling across datasets to reach workable numbers, at the cost of introducing the batch structure that the within-dataset 3v3 criterion was designed to avoid. The paper works in mouse cortex and does not address disease coverage, so it bears on the cell-type arm of the funnel only.

No literature was found or used for the disease-coverage result. The rare-disease composition effect (F007) is measured here from MONDO subset flags and Census annotations directly: 1.32% match rate for rare-subset terms against 5.82% for non-rare, Fisher OR = 0.216, p = 1.35e-10.

## Limitations and knowledge gaps

**Power is optimistic.** The minimum detectable effects are solved from donor counts alone under a two-sample t-test on pseudobulk expression. They ignore gene-level dispersion, unequal cell counts within donors, and the gain available from a mixed model or from an empirical-Bayes method such as limma-voom or DESeq2 on pseudobulk. Real detectable effects will be larger than the numbers reported, so the five-disease shortlist is an upper bound on what is well powered.

**Donor identity is approximate across datasets.** Donors are counted as (dataset_id, donor_id) pairs. That is the right unit for a within-dataset design, but it assumes one biological sample per pair, and the 1,025 `donor_id` strings shared across datasets mean cross-dataset totals can double count individuals.

**Disease matching is exact on MONDO id.** A dismech disorder whose Census counterpart is annotated at a parent or child term counts as unmatched. `disease_proxy_resolution.csv` lists the nearest ancestors for all 4,477 unmatched ids, but no proxy was scored for feasibility or power beyond the 26 distance-1 cases noted in F008.

**Cell-type counts use the exact CL term as annotated by each dataset.** Annotation granularity varies between contributing datasets, so a term with few cells may simply be labelled more coarsely elsewhere. The ancestor and descendant columns bound that effect; they do not correct it.

**Confound screening covers assay and sex only.** Age, self-reported ethnicity, tissue subregion, sequencing depth, post-mortem interval and tissue dissociation protocol were not screened, and any of them can differ between arms inside a single dataset.

**No expression data were read.** This is a coverage and feasibility audit. Whether a comparison that looks powered actually yields interpretable differential expression is untested here.

## Proposed follow-up actions

**Run pseudobulk differential expression for the five genome-wide-powered diseases.** Alzheimer disease, schizophrenia, Lewy body dementia, systemic lupus erythematosus and COVID-19, using the rows of `testable_triples.csv` to pick cell types per disease, one model per (disease, cell type), donor as the unit, and assay plus sex as covariates for Alzheimer disease (V = 0.50, sex gap 0.41) and COVID-19 (V = 0.85, sex gap 0.33). Read X in batches of 20k-50k cells per call, accumulating per-donor x cell-type sums to parquet, which the platform facts show is the only workable pattern inside the 60 s limit.

**Calibrate the power model empirically.** Take the Alzheimer disease design (442 vs 259 donors in its best dataset) and subsample donors to 3, 5, 10, 20, 50 and 100 per arm with a fixed seed, recording how many genes stay significant. That converts the t-test approximation into an observed detection curve and recalibrates the minimum detectable d reported for the other 52 diseases.

**Test whether external normal cohorts rescue the 35 matched diseases with no normal arm.** For neuroblastoma, clear cell renal carcinoma and triple-negative breast carcinoma, assemble a control set matched on assay, suspension type and `tissue_general`, then quantify how much of the resulting signal is batch by comparing normal-vs-normal contrasts across the same dataset boundary.

**Score the 26 usable distance-1 MONDO proxies.** Those are the only ontological back-offs with a 3v3 design behind them. Report power and confounds for each, so that disorders such as diabetic kidney disease and Naxos disease can be analysed through their parent terms with the approximation stated explicitly.

**Treat the citation-weighted cell-type gaps as a data-acquisition request.** Hepatocyte, chondrocyte, skeletal muscle fibre, osteoblast, motor neuron and cochlear hair cells together carry over 1,100 dismech entries and no testable comparison. The limiting resource is diseased-donor single-cell data in liver, cartilage, bone, skeletal muscle, spinal cord and inner ear, not annotation of existing datasets.

**Re-run the audit on each Census release.** The pipeline is checkpointed to parquet and the full obs pass fits the sandbox, so tracking how the five numbers (435 exact cell types, 88 matched diseases, 53 feasible, 51 assay-matched, 5 powered) move per release gives a direct measure of whether Census growth is reaching dismech's vocabulary.

## Artifacts

| File | Rows | Contents |
|---|---|---|
| `cell_type_coverage.csv` | 684 | Per dismech CL term: citation count, Census presence, total/normal/disease cells, number of diseases with >= 100 cells, datasets, donors, `tissue_general` count, nearest annotated CL ancestor with distance and cells, annotated descendants with pooled cells, spatial spots, testable diseases and triples, best detectable d, `coverage_tier`, Census version. |
| `disease_coverage.csv` | 89 | Per matched MONDO id: dismech and Census labels, entries, cells, single-term-only cells, donors as pairs and as distinct strings, datasets, `tissue_general` list, datasets containing normal donors, normal donor and cell counts, 3v3 feasibility, best dataset, donors per arm, assay Cramer's V, sex gap, testable triples, detectable d at 0.05 and 2.5e-6, rare-subset flag, spatial spots, Census version. |
| `cell_type_gaps.csv` | 513 | dismech cell types with no testable comparison, ranked by citation count, with tier and Census cell counts. |
| `disease_proxy_resolution.csv` | 4,477 | Unmatched dismech diseases with nearest Census-annotated MONDO ancestor and its distance. |
| `testable_triples.csv` | 1,463 | (disease, cell type, dataset) triples with >= 3 donors per arm and >= 10 cells per donor, with donor counts and detectable d. |
| `coverage_summary.md` | - | Ranked 53-disease feasibility table, cell-type tier table, caveats, Census version. |
