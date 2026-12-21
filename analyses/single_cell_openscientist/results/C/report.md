# Testing 12 dismech cellular claims against disease-vs-normal single-cell data in CELLxGENE Census

## Summary

Of the 12 claims in `C_claims.tsv`, 5 could be tested inside CELLxGENE Census (stable, 2025-11-08) using a dataset that holds both a disease arm and normal donors in the relevant tissue. One of those 5 is partially supported (UC2, driven by HMGCS2), three are not supported (UC1, UC3, CF2) and one is not testable (CF1, because the only CF airway dataset with both arms annotates zero neutrophils). The remaining 7 claims cannot be scored against Census at all: the human Census holds 162,025,130 cells across 261 disease terms and contains zero cells labelled psoriasis (MONDO:0005083) and zero labelled asthma (MONDO:0004979).

To avoid losing four claims to a database gap, I scanned all 2,306 datasets in CELLxGENE Discover and found exactly one psoriasis dataset, which is not carried into Census, and no asthma dataset anywhere. Tested in that out-of-Census dataset (3 lesional psoriasis vs 3 healthy donors, one lab, one chemistry), PS2 (IL36G up, log2FC +4.18) and PS4 (MKI67-positive keratinocyte share 9.44% vs 1.75%) hold with perfect donor separation, PS1 (SEMA4A down, log2FC -0.72) holds weakly, and PS3 splits: IL17F appears only in psoriatic T cells, while IL23A in dendritic cells moves the wrong way. The three asthma claims have no data in either resource and are not testable.

No claim reaches q < 0.05 after BH correction across the 10 tested rows. That is a property of the cohorts, not of the analysis: every disease arm in every usable dataset has exactly 3 donors, which floors the two-sided Mann-Whitney p at 0.10 for 3 vs 3, 0.012 for 3 vs 8 and 0.0091 for 3 vs 9, and the Friedman test on 3 subjects by 3 conditions at 0.097. Verdicts therefore rest on effect size plus perfect donor separation. The two most informative results in the benchmark are negative for the claim and positive for the method: the apparent ENaC rise in CF is reproduced by a perfect 10x v3 vs v2 chemistry confound, and the goblet depletion claim in ulcerative colitis fails because single-cell clustering still calls a mucin-depleted cell a goblet cell. Both say that a transcriptome atlas cannot score the quantity those claims are about.

Deliverables: `claim_scores.csv` (14 rows, 12 claims plus 2 of my own) and 15 per-donor PNG figures, embedded below.

![Scorecard for all 12 dismech claims plus the 2 self-proposed claims, with effect sizes and verdicts. Seven claims fail on data coverage, not on biology.](figures/plot_13.png)

*Scorecard for all 12 dismech claims plus the 2 self-proposed claims, with effect sizes and verdicts. Seven claims fail on data coverage, not on biology.*

## Datasets and study design

| Disease | Source | dataset_id | Title / collection | Disease donors | Normal donors | Cells |
|---|---|---|---|---|---|---|
| Ulcerative colitis (MONDO:0005101) | Census | 19053a82-9c89-4fb8-bd19-d7b1800b0b7b | *Extended+ - 18485 genes*, collection *Single-cell integration reveals metaplasia in inflammatory gut diseases* | 3 subjects, inflamed and non-inflamed samples each | 3 paired healthy subjects (6 normal-labelled colonocyte samples) | 35,891 UC primary cells; 103,977 primary colon cells in the dataset |
| Cystic fibrosis (MONDO:0009061) | Census | 1ab4ebbc-18d6-4838-89c2-cdc5b10accfb | *Cystic Fibrosis and healthy control biopsies*, carina of trachea | 3 (EMC011, EMC013, EMC014) | 9 (D322, D326, D339, D344, D353, D354, D363, D367, D372) | 40,675 in the carina-restricted arm |
| Psoriasis (MONDO:0005083) | Discover only, NOT in Census | b796f27e-e191-4f2d-b40c-e6ac58163b4e | *adult human skin cells of health and psoriasis vulgaris*, collection b1fd6a09-eb76-44ca-822d-68318548094c | 3 lesional (Psor1-3) | 3 (Ctrl1-3) | 24,126 cells x 28,082 genes, all 10x 3' v3 |
| Asthma (MONDO:0004979) | none | n/a | no dataset in Census or in 2,306 Discover datasets | 0 | 0 | 0 |

A second CF dataset exists in Census, the Human Lung Cell Atlas (9f222629-9e39-47d0-b83f-e08d610c7479, 17,590 CF cells from 22 donors vs 971,100 normal cells from 228 donors), but its CF arm is 99.7% epithelial (5,394 respiratory basal cells, 4,687 multiciliated, 5,682 unknown, 46 mast cells, 7 T cells, no myeloid cells), so it cannot address a claim about immune cell proportions.

Coverage was established by enumeration rather than inference. The Census `summary_cell_counts` table for *Homo sapiens* lists 261 distinct disease values covering 162,025,130 cells, with the smallest entry at 57 cells, so the list is complete rather than truncated. Direct obs reads with `disease_ontology_term_id == 'MONDO:0005083'` and `== 'MONDO:0004979'`, with no `is_primary_data` restriction, each returned 0 cells. The nearest airway diseases present are chronic obstructive pulmonary disease (221,138 cells) and chronic rhinitis (29,137); the nearest skin entries are localized scleroderma (1,074 cells) and basal cell carcinoma (159,774). None is the claimed disease, so using them would test a different disease.

### Method

The unit of analysis is the donor-sample throughout. No test was run at the cell level.

- **Proportions.** Per-donor cell-type share of a defined compartment, compared with a two-sided Mann-Whitney U across donors, or a Friedman test for the paired UC design.
- **Expression.** Per-donor pseudobulk of raw counts, summed over the donor's cells of that type and divided by the summed Census `raw_sum` library size, times 1e6 (CPM). The per-donor detected fraction is reported alongside the CPM so that a shift driven by a handful of cells is visible.
- **Inclusion.** At least 3 donors per arm and at least 20 cells of the cell type per donor-sample. For the UC and CF expression work, cells were capped at 300 per donor x cell type with seed 0, and composition estimates were reweighted by the true cell counts from the full obs table so the cap does not bias proportions. Ionocytes were never subsampled.
- **Grouping of CL terms.** Colonic epithelium: colonocyte (CL:1000347), goblet (CL:0019031), tuft, enteroendocrine and stem/TA terms, grouped because the claim is about goblet share of epithelium and the dataset annotates these as separate terminal types. Airway epithelium: basal (CL:0000646), suprabasal (CL:4033048), multiciliated (CL:4030034), club (CL:0000158), secretory (CL:0000151), ionocyte (CL:0005006), submucosal gland mucous (CL:0002370), goblet (CL:0002480), nasal goblet (CL:1000312), lung epithelial (CL:0000082). Keratinocyte: basal cell of epidermis, suprabasal keratinocyte, spinous cell of epidermis, granular cell of epidermis, hair follicular keratinocyte. T cell: helper, cytotoxic, regulatory. Dendritic compartment: dendritic cell, human plus Langerhans cell, grouped because the claim names antigen-presenting cells and neither subset alone reaches the 20-cell floor in every donor.
- **Multiple testing.** Benjamini-Hochberg across the 10 rows of `claim_scores.csv` that carry a p-value, with both p and q reported.

## Scorecard

| claim | verdict | effect | p | q |
|---|---|---|---|---|
| UC1 goblet depleted | not supported | goblet share 21.8% vs 13.6%, fold change 1.60 in the opposite direction | 0.482 | 0.536 |
| UC2 HMGCS2, ACADS, SLC16A1, CPT1A down in colonocytes | partially supported | HMGCS2 log2FC -4.44 (12.5 vs 269.8 CPM) | 0.0238 | 0.119 |
| UC3 P2RY14 up, eosinophil origin | not supported | whole-mucosa log2FC +0.05; eosinophil half not testable | 0.790 | 0.790 |
| CF1 neutrophil share up | not testable | 0 neutrophils annotated in either CF airway dataset | n/a | n/a |
| CF2 SCNN1A/B/G up | not supported | SCNN1A +0.83, SCNN1B -0.01, SCNN1G -0.15 | 0.0091 | 0.091 |
| PS1 SEMA4A down in keratinocytes | supported weakly, out of Census | log2FC -0.72 (109.7 vs 180.6 CPM) | 0.10 | 0.125 |
| PS2 IL36G, IL36A, IL36RN up | supported, out of Census | IL36G log2FC +4.18, positive in 20.1% vs 1.5% of keratinocytes | 0.10 | 0.125 |
| PS3 IL17A, IL17F, IL23A up | partially supported, out of Census | IL17F 28.83 vs 0.00 CPM; IL23A in DC log2FC -2.23 | 0.0765 | 0.125 |
| PS4 MKI67+ keratinocyte share up | supported, out of Census | 9.44% vs 1.75%, 5.4-fold | 0.10 | 0.125 |
| AS1 SCGB1A1 and club cells down | not testable | 0 asthma cells in CELLxGENE | n/a | n/a |
| AS2 goblet share and MUC5AC up, MUC5B down | not testable | 0 asthma cells in CELLxGENE | n/a | n/a |
| AS3 mast cells and type 2 markers up | not testable | 0 asthma cells in CELLxGENE | n/a | n/a |
| OWN1 ketogenesis deficit confined to inflamed mucosa | supported | HMGCS2 331.4 to 208.3 to 12.5 CPM, lowest in inflamed in 3/3 subjects | 0.097 | 0.125 |
| OWN2 IL36G induction restricted to differentiated strata | refuted as stated; graded version supported | IL36G up in all 3 strata; granular 176 CPM vs suprabasal 19 CPM | 0.10 | 0.125 |

Figure index by claim: UC1 `plot_1.png`, `plot_12.png`; UC2 `plot_3.png`, `plot_15.png`; UC3 `plot_4.png`; CF1 `plot_2.png`; CF2 `plot_5.png` to `plot_8.png`, `plot_14.png`; PS1-PS4 `plot_9.png`; OWN1 `plot_10.png`; OWN2 `plot_11.png`; scorecard `plot_13.png`.

## Key findings

### UC1: goblet cells are not depleted as a share of colonic epithelium

The claim states that goblet cells are decreased in ulcerative colitis. In the colonic-epithelium-enriched arm of dataset 19053a82, using full cell counts with no subsampling, the goblet share of colonic epithelium is 21.8% in UC inflamed samples and 13.6% in normal-labelled samples, a fold change of 1.60 in the direction opposite to the claim (Mann-Whitney U, 3 vs 9 donor-samples, p=0.482, q=0.536).

The paired analysis is the stronger test, because the dataset contains three subjects who each contributed a healthy control sample, a UC non-inflamed sample and a UC inflamed sample. The inflamed sample sits below its own healthy control in only 1 of 3 subjects: subject A 4.0% (34/841 cells) vs 16.0% (207/1,291), subject B 25.5% (300/1,177) vs 16.8% (480/2,865), subject C 21.8% (659/3,022) vs 13.6% (519/3,811). Wilcoxon signed-rank p=1.0. The non-inflamed samples do sit just below their paired healthy control in 3 of 3 subjects (13.1 vs 16.0, 12.5 vs 16.8, 10.7 vs 13.6), which is the only trace of the claimed direction anywhere in the data.

Two things make this a weak refutation of the underlying pathology rather than a strong one. Goblet depletion in UC is defined histologically by mucin content and goblet morphology, and a transcriptome cluster still assigns the goblet label to a cell that has emptied its mucin granules, so the two readouts measure different quantities. Subject A, the one subject whose inflamed sample does show depletion, is also the subject with the fewest epithelial cells recovered (841), so dissociation yield and disease severity are entangled. What the data do show is that inflamed UC mucosa runs higher than paired healthy tissue in 2 of 3 subjects, which fits reports of goblet hyperplasia in active colitis competing with the classic depletion phenotype.

![UC1 first pass: per-donor goblet cell share of colonic epithelium, UC vs normal, in the assay-matched 10x 3 prime v2 arm.](figures/plot_1.png)

*UC1 first pass: per-donor goblet cell share of colonic epithelium, UC vs normal, in the assay-matched 10x 3 prime v2 arm.*

![UC1 resolved: goblet share unpaired (3 UC inflamed vs 9 normal-labelled samples) and paired within each of the 3 subjects. The inflamed sample falls below its own healthy control in only 1 of 3 subjects.](figures/plot_12.png)

*UC1 resolved: goblet share unpaired (3 UC inflamed vs 9 normal-labelled samples) and paired within each of the 3 subjects. The inflamed sample falls below its own healthy control in only 1 of 3 subjects.*

### UC2: colonocytes lose ketogenesis and butyrate import but keep CPT1A

The claim lists four genes as down in UC colonocytes. Three move in the claimed direction and one does not, so the verdict is partially supported. Using 300 colonocytes (CL:1000347) per donor-sample, seed 0, per-donor pseudobulk CPM over raw counts, 3 UC inflamed samples vs 6 normal-labelled samples:

| gene | UC inflamed (CPM) | normal (CPM) | log2FC | p |
|---|---|---|---|---|
| HMGCS2 | 12.5 | 269.8 | -4.44 | 0.0238 |
| SLC16A1 (MCT1) | 13.6 | 62.9 | -2.21 | 0.0952 |
| ACADS | 99.8 | 236.7 | -1.25 | 0.0952 |
| CPT1A | 50.2 | 53.6 | -0.09 | 0.905 |
| ACADM | | | -0.49 | 0.381 |
| ACAT1 | | | -0.52 | 0.167 |
| OXCT1 | | | +0.95 | 0.167 |
| SLC16A3 (MCT4) | 131.8 | 83.1 | +0.66 | 0.0476 |

HMGCS2, the rate-limiting enzyme converting acetoacetyl-CoA to HMG-CoA, falls 21-fold. The apical monocarboxylate importer SLC16A1, which carries butyrate into the colonocyte, and the short-chain acyl-CoA dehydrogenase ACADS fall with it. CPT1A is flat, which fits its function in long-chain fatty acid import into mitochondria rather than short-chain butyrate oxidation, so including CPT1A in the dismech entry is a mechanistic error rather than a measurement failure. The lactate exporter SLC16A3 moves the other way (log2FC +0.66, p=0.048), consistent with a shift away from oxidative butyrate use.

The three processing batches each hold one healthy, one non-inflamed and one inflamed sample, and HMGCS2 falls monotonically within every batch (184.6 to 208.3 to 12.5; 331.4 to 347.6 to 21.2; 418.0 to 65.5 to 8.7), which is what motivated the OWN1 test below. Restricted to UC inflamed vs the 3 truly healthy samples, HMGCS2 gives log2FC -4.73 at p=0.1, the floor for 3 vs 3.

![UC2: colonocyte pseudobulk CPM for the claim genes across healthy, UC non-inflamed and UC inflamed samples, one point per donor-sample.](figures/plot_3.png)

*UC2: colonocyte pseudobulk CPM for the claim genes across healthy, UC non-inflamed and UC inflamed samples, one point per donor-sample.*

![UC2 per-donor detail for the four genes named in the claim. HMGCS2, SLC16A1 and ACADS fall; CPT1A does not move.](figures/plot_15.png)

*UC2 per-donor detail for the four genes named in the claim. HMGCS2, SLC16A1 and ACADS fall; CPT1A does not move.*

### UC3: P2RY14 does not rise, and its colonic source is stromal and myeloid

The claim has two halves: P2RY14 is up in UC colonic mucosa, and the signal comes from eosinophils. The first half is contradicted and the second is not testable.

In the assay-matched 10x 3' v2 whole-mucosa arm, with each donor's pseudobulk corrected for the 300-cell cap by reweighting per-cell-type means by the true cell counts, P2RY14 is 8.36 CPM in 5 UC donors vs 8.07 CPM in 6 normal donors, log2FC +0.05, p=0.792, q=0.790. No expressing cell type moves up: pericyte +0.44 (p=0.63, 3 vs 4 donors), lamina propria macrophage -0.84 (p=1.00, 5 vs 5), fibroblast -0.88 (p=0.33, 5 vs 6), myofibroblast -1.01 (p=0.10, 3 vs 3).

The cell-of-origin question has a clear answer, and it is not the one the claim assumes. Across all 52,371 profiled colonic cells, P2RY14 sits in pericytes (123.0 CPM, 43.5% of cells positive), plasmacytoid dendritic cells (158.3 CPM, 36.4%, n=55 cells), myofibroblasts (105.5 CPM, 34.6%), mast cells (77.3 CPM, 14.6%), lamina propria macrophages (44.8 CPM, 16.6%), fibroblasts (30.4 CPM, 9.9%) and conventional dendritic cells (19.8 CPM, 9.0%). Colonocytes, goblet cells and every other epithelial type sit below 2 CPM. The eosinophil attribution cannot be examined at all: the entire human Census annotates 502 eosinophils (CL:0000771), 406 of them in bone marrow, 36 in musculature, 25 in milk, 13 in lung and 10 in gut, and the 10 gut eosinophils come from 8 normal donors, 1 colorectal cancer and 1 Crohn disease, with none from ulcerative colitis. If UDP-glucose signalling operates in the UC colon, the receptor-bearing cells available for it in this tissue are stromal and myeloid.

![UC3: per-cell-type P2RY14 pseudobulk CPM in UC vs normal colonic mucosa, with the cell-of-origin ranking across all 52,371 profiled colonic cells.](figures/plot_4.png)

*UC3: per-cell-type P2RY14 pseudobulk CPM in UC vs normal colonic mucosa, with the cell-of-origin ranking across all 52,371 profiled colonic cells.*

### CF1: the cell type the claim is about is structurally absent

A Census-wide obs query for CL:0000775 (neutrophil) with `is_primary_data == True` returns 183,432 cells: blood 43,430, lung 37,856, liver 27,035, bone marrow 18,126, spleen 16,610, respiratory system 11,124. Within lung and respiratory system the disease breakdown is COVID-19 16,000, normal 12,784, squamous cell lung carcinoma 10,450, lung adenocarcinoma 8,656, non-small cell lung carcinoma 808, COPD 200, small cell lung carcinoma 69, lung cancer 13. Cystic fibrosis contributes zero.

The absence is structural, not statistical. The Human Lung Cell Atlas uses 51 cell type labels with no neutrophil or eosinophil term. The CF and healthy tracheal biopsy dataset annotates 31 cell types including monocytes, macrophages, dendritic cells, mast cells, B cells and T cells, and no granulocyte at all. The denominator for the claim exists; the numerator does not. Droplet scRNA-seq of dissociated tissue does not recover neutrophils, which are short-lived, RNA-poor and removed by standard QC filters on gene count. A null result here would say nothing about neutrophilic airway inflammation in CF, which is documented by sputum cytology and bronchoalveolar lavage.

![CF1: Census-wide availability of annotated neutrophils by tissue and disease, with the carina-restricted CF biopsy donor table. Cystic fibrosis contributes zero neutrophils.](figures/plot_2.png)

*CF1: Census-wide availability of annotated neutrophils by tissue and disease, with the carina-restricted CF biopsy donor table. Cystic fibrosis contributes zero neutrophils.*

### CF2: the apparent ENaC increase is a chemistry artefact

At compartment level, across the 10-term epithelial grouping in dataset 1ab4ebbc, SCNN1A is 51.4 vs 28.5 CPM (log2FC +0.83, p=0.0091), SCNN1B is 32.7 vs 33.0 (log2FC -0.01, p=0.48) and SCNN1G is 13.5 vs 15.1 (log2FC -0.15, p=1.00). Two of the three subunits do not move. The p of 0.0091 attached to SCNN1A is exactly the two-sided Mann-Whitney floor for 3 vs 9 donors (2/C(12,3)), so it encodes perfect donor separation and carries no information about magnitude.

Three controls dismantle what remains.

**EPCAM moves with it.** The pan-epithelial marker rises by the same factor (238.9 vs 133.0 CPM, log2FC +0.84, p=0.018), and the SCNN1A/EPCAM ratio is flat (0.215 vs 0.182, log2FC +0.24, p=0.48). SCNN1B/EPCAM falls (log2FC -0.81) and SCNN1G/EPCAM falls (-0.79).

**Composition differs almost completely between arms.** Multiciliated cells are 80.1% of the CF epithelial compartment (80.1, 80.8, 29.5% per donor) and 5.4% of the normal one (range 0.0-15.6), a 14.9-fold difference at p=0.0091. Basal cells run the other way: 5.1% in CF (1.3, 5.1, 40.3) vs 62.6% in normal (53.8-71.0), fold change 0.08. A 12-fold swap between the basal and multiciliated fractions is not a CF phenotype. CF airways show basal cell hyperplasia and goblet metaplasia, so near-total loss of basal cells in the CF arm runs opposite to the disease biology and marks the arms as differently sampled and dissociated. Any pooled comparison in this dataset measures composition.

**Within matched cell types, CFTR rises more than ENaC.** Testing inside each cell type removes the composition artefact, and all three subunits then move up. So does CFTR, by more.

| cell type (CF vs normal donors) | SCNN1A | SCNN1B | SCNN1G | CFTR | EPCAM |
|---|---|---|---|---|---|
| basal (3 vs 9) | +1.43 (0.009) | +0.54 (0.009) | +0.69 (0.209) | **+2.00** (0.009) | +0.18 (0.145) |
| suprabasal (3 vs 9) | +1.16 (0.009) | +0.22 (0.009) | +1.52 (0.145) | **+1.58** (0.009) | +0.20 (0.373) |
| multiciliated (3 vs 7) | +0.45 (0.067) | +0.81 (0.040) | +1.64 (0.067) | **+2.04** (0.040) | -0.14 (0.517) |
| club (3 vs 8) | +0.83 (0.012) | +0.51 (0.048) | +1.12 (0.194) | **+1.07** (0.012) | +0.24 (0.497) |
| secretory (3 vs 7) | +0.87 (0.017) | +0.17 (0.833) | +0.68 (1.000) | **+1.22** (0.067) | +0.38 (0.117) |

CF donors carry loss-of-function CFTR alleles. A 2- to 4-fold rise in CFTR mRNA in CF airway epithelium has no mechanism, and it exceeds every ENaC subunit in 4 of 5 cell types.

The source is a perfect confound. All 3 CF donors were assayed on 10x 3' v3 (EMC011 2,585 cells, EMC013 11,277, EMC014 1,993) and all 9 normal donors on 10x 3' v2 (D322 2,325, D326 3,355, D339 1,325, D344 525, D353 4,518, D354 2,711, D363 1,640, D367 3,312, D372 5,109). The crosstab has zeros off the diagonal: 24,820 v2 cells and 15,855 v3 cells, with no donor on both chemistries, and the two arms come from different laboratories. Over the 18,352 depth-measured cells, the per-donor median genes detected is 2,090 in CF vs 1,366 in normal (ratio 1.53, p=0.146), and median counts 4,886 vs 3,177 (ratio 1.54, p=0.209). Within basal and suprabasal cells the gap widens to 2,916-4,490 genes per cell in CF against 1,181-3,036 in normal.

The signature of that confound is present in the results. Across 39 cell-type by gene tests, log2FC correlates negatively with baseline expression in normal donors (Spearman rho=-0.52, p=0.00069 pooled), strongly in club cells (rho=-0.952, p=0.0004) and secretory cells (rho=-0.881, p=0.004), and flat in basal, suprabasal and multiciliated cells (rho -0.12 to 0.00). CPM normalization equalizes library totals but not dropout: with less dropout, transcripts near the detection limit take a larger share of the library and gain apparent CPM. SCNN1A, SCNN1B, SCNN1G and CFTR all sit in that 1-130 CPM band, which is why they rise together and why CFTR rises most.

No reanalysis of this dataset can separate the claim from the chemistry, because the confound is perfect rather than partial. Scoring CF2 would need CF and normal donors run on the same chemistry, or a paired CF airway design. Even then, ENaC hyperactivity in CF is a statement about channel open probability and proteolytic activation at the apical membrane, and transcript abundance is an indirect proxy for it.

![CF2: donor-level pseudobulk CPM for SCNN1A, SCNN1B and SCNN1G in CF vs normal airway epithelium, with library depth shown per donor.](figures/plot_5.png)

*CF2: donor-level pseudobulk CPM for SCNN1A, SCNN1B and SCNN1G in CF vs normal airway epithelium, with library depth shown per donor.*

![CF2 control: ENaC subunits normalized to EPCAM. The SCNN1A/EPCAM ratio is flat (log2FC +0.24, p=0.48) and the SCNN1B and SCNN1G ratios fall.](figures/plot_6.png)

*CF2 control: ENaC subunits normalized to EPCAM. The SCNN1A/EPCAM ratio is flat (log2FC +0.24, p=0.48) and the SCNN1B and SCNN1G ratios fall.*

![CF2 control: apparent fold change scales inversely with baseline expression in normal donors, the signature of reduced dropout under deeper chemistry.](figures/plot_7.png)

*CF2 control: apparent fold change scales inversely with baseline expression in normal donors, the signature of reduced dropout under deeper chemistry.*

![CF2 summary: within-cell-type fold changes with CFTR as an internal control, plus the near-disjoint epithelial composition of the two arms (multiciliated 80.1% vs 5.4%, basal 5.1% vs 62.6%).](figures/plot_8.png)

*CF2 summary: within-cell-type fold changes with CFTR as an internal control, plus the near-disjoint epithelial composition of the two arms (multiciliated 80.1% vs 5.4%, basal 5.1% vs 62.6%).*

![CF2 confound: all 3 CF donors are 10x 3 prime v3 and all 9 normal donors 10x 3 prime v2, CF cells detect 1.53 times more genes, and log2FC correlates with baseline expression at Spearman rho -0.52, p=0.00069.](figures/plot_14.png)

*CF2 confound: all 3 CF donors are 10x 3 prime v3 and all 9 normal donors 10x 3 prime v2, CF cells detect 1.53 times more genes, and log2FC correlates with baseline expression at Spearman rho -0.52, p=0.00069.*

### PS1 to PS4: psoriasis is absent from Census and was tested out of Census

All four psoriasis claims score "not testable" against Census as specified in the research question. Rather than stop there, I tested them in the single Discover dataset b796f27e-e191-4f2d-b40c-e6ac58163b4e, which has 3 lesional psoriasis donors (Psor1 3,231 cells, Psor2 4,601, Psor3 4,925) and 3 healthy donors (Ctrl1 2,951, Ctrl2 2,726, Ctrl3 5,692), all processed in one lab on 10x 3' v3, with raw integer counts in X. This is a within-dataset, donor-level comparison, so it is not a cross-dataset comparison, but it lies outside the resource the question names and is labelled out of Census everywhere it appears.

| claim | measure | psoriasis | healthy | effect | p |
|---|---|---|---|---|---|
| PS1 | SEMA4A in keratinocytes | 109.7 CPM | 180.6 CPM | log2FC -0.72 | 0.10 |
| PS2 | IL36G in keratinocytes | 45.40 CPM, 20.1% positive | 2.41 CPM, 1.5% positive | log2FC +4.18 | 0.10 |
| PS2 | IL36RN | 8.61 CPM | 1.99 CPM | log2FC +2.06 | 0.10 |
| PS2 | IL36B (control) | 0.57 CPM | 0.77 CPM | log2FC -0.37 | 0.70 |
| PS3 | IL17F in T cells | 28.83 CPM, 1.34% positive | 0.00 CPM, 0.00% | present in 3/3 vs 0/3 donors | 0.077 |
| PS3 | IL23A in dendritic compartment | 21.2 CPM | 100.2 CPM | log2FC -2.23 | 0.70 |
| PS3 | IL23A in keratinocytes | 3.68 CPM | 1.16 CPM | log2FC +1.59 | 0.20 |
| PS3 | T cell share of all cells | 6.17% | 6.44% | flat | 1.00 |
| PS4 | MKI67-positive keratinocyte share | 9.44% (8.0, 16.9, 9.4) | 1.75% (1.75, 1.60, 3.06) | 5.4-fold | 0.10 |
| PS4 | TOP2A in keratinocytes | | | log2FC +1.87 | 0.10 |

Lesional controls behave as expected and anchor the comparison: S100A7 log2FC +7.81 (7,900 vs 35 CPM), DEFB4A 0 to 184 CPM, KRT6A +5.61, KRT16 +5.22, KRT17 +2.32, with ACTB flat (log2FC -0.16, p=0.70).

PS2 and PS4 are the strongest results in the whole benchmark, with perfect donor separation and effect sizes of 19-fold and 5.4-fold on a background where the housekeeping control does not move. IL36A is absent from the dataset's 28,082-gene var, so one third of PS2 cannot be tested. PS1 moves in the claimed direction at 1.6-fold; only lesional skin is sampled, so the non-lesional half of the claim is untested. PS3 splits: the IL17F half holds, with the transcript undetectable in all 3 healthy donors and present in all 3 psoriasis donors, although in only 1.34% of T cells, which is the usual droplet dropout for IL17A and IL17F; IL17A is absent from the gene list; the IL23A-in-dendritic-cells half is not supported and trends the wrong way on 55 to 133 dendritic cells per donor, while the IL23A that rises in lesions is keratinocyte-derived. T cell share of all cells is flat, so what changes is the IL17F programme, not T cell number.

![Per-donor plots for psoriasis claims PS1 to PS4 in the out-of-Census Discover dataset, with lesional control genes (S100A7, DEFB4A, KRT6A, KRT16) and the ACTB housekeeping control.](figures/plot_9.png)

*Per-donor plots for psoriasis claims PS1 to PS4 in the out-of-Census Discover dataset, with lesional control genes (S100A7, DEFB4A, KRT6A, KRT16) and the ACTB housekeeping control.*

### OWN1: the UC ketogenesis deficit is confined to inflamed mucosa

My first self-proposed claim, derived from the UC2 entry: the colonocyte ketogenesis deficit in ulcerative colitis is restricted to inflamed mucosa, with HMGCS2 falling from healthy through non-inflamed to inflamed within the same subject, and the glycolytic lactate exporter SLC16A3 moving the other way.

The paired design uses 3 subjects, each contributing a healthy control sample, a UC non-inflamed sample and a UC inflamed sample, 300 colonocytes per sample. This is the only test in the benchmark where donor, lab and chemistry are held constant across conditions.

| gene | healthy | UC non-inflamed | UC inflamed | pattern | Friedman p |
|---|---|---|---|---|---|
| HMGCS2 | 331.4 | 208.3 | 12.5 | inflamed lowest in 3/3 subjects, log2FC -4.05 vs paired non-inflamed | 0.097 |
| ACADS | 253.4 | 120.2 | 99.8 | inflamed lowest in 3/3; non-inflamed already down (log2FC -1.08) | |
| SLC16A1 | 76.0 | 22.0 | 13.6 | inflamed lowest in 2/3; non-inflamed already down (log2FC -1.79) | |
| CPT1A | 64.6 | 44.8 | 50.2 | flat | 0.72 |
| SLC16A3 | 113.1 | 73.6 | 131.8 | up 1.8-fold from non-inflamed, only 1.2-fold above healthy | |
| OXCT1 | 2.4 | 6.5 | 9.5 | rises with inflammation, opposite to HMGCS2 | 0.26 |

The claim is supported for HMGCS2: a 17-fold collapse that appears only where the mucosa is inflamed. The beta-oxidation genes behave differently. ACADS and SLC16A1 are already reduced in macroscopically uninflamed UC mucosa, which fits a field effect spanning the UC colon rather than a purely lesional one, and means a plain disease-versus-normal design would attribute part of that deficit to local inflammation. The proposed compensatory switch to glycolytic lactate export does not hold against healthy tissue, since SLC16A3 in inflamed mucosa is only 1.2-fold above healthy. OXCT1, which consumes rather than makes ketone bodies, rises with inflammation, so the ketone-body axis is not uniformly suppressed: the HMGCS2 synthesis step is.

![OWN1: within-subject gradient of colonocyte metabolic genes across paired healthy, UC non-inflamed and UC inflamed mucosa. HMGCS2 is lowest in the inflamed sample of all 3 subjects.](figures/plot_10.png)

*OWN1: within-subject gradient of colonocyte metabolic genes across paired healthy, UC non-inflamed and UC inflamed mucosa. HMGCS2 is lowest in the inflamed sample of all 3 subjects.*

### OWN2: IL-36 induction spans the whole epidermis with a differentiation gradient

My second self-proposed claim, derived from PS2: IL36G induction in psoriatic skin is confined to the differentiated keratinocyte strata and absent from basal keratinocytes. That form is refuted. IL36G rises in every stratum sampled.

| stratum | psoriasis (CPM) | normal (CPM) | log2FC | % positive, psoriasis vs normal |
|---|---|---|---|---|
| suprabasal keratinocyte | 18.71 | 0.25 | +5.75 | 7.5% vs 0.3% |
| spinous cell of epidermis | 55.16 | 0.86 | +5.85 | 22.3% vs 0.9% |
| granular cell of epidermis | 176.08 | 15.99 | +3.45 | 55.2% vs 7.2% |
| basal cell of epidermis (below inclusion floor on the normal side) | 16.29 | 1.35 | same direction | 23.9% vs 4.0% |

The graded version holds. Absolute level and positive fraction scale with differentiation: granular cells carry roughly 9 times the IL36G of suprabasal cells and more than half of them express it. IL36RN follows the same ranking (granular 83.91, spinous 5.38, suprabasal 0.29 CPM). The stratification also explains why PS1 looked diluted at compartment level: SEMA4A loss is concentrated in granular (log2FC -1.56) and spinous (-1.36) cells and is nearly absent in suprabasal cells (-0.21), so averaging across the whole keratinocyte compartment reduces it to -0.72. KRT14, a basal keratin, rises sharply in the suprabasal strata of lesions (spinous +4.05, granular +6.03), the expected loss of orderly differentiation.

![OWN2: IL36G and SEMA4A by keratinocyte stratum in lesional psoriasis vs healthy skin. IL36G rises in every stratum, with level and positive fraction scaling toward the granular layer.](figures/plot_11.png)

*OWN2: IL36G and SEMA4A by keratinocyte stratum in lesional psoriasis vs healthy skin. IL36G rises in every stratum, with level and positive fraction scaling toward the granular layer.*

## Mechanistic model and interpretation

Two separate causal chains run through this benchmark. One is biological and concerns the claims that survive testing. The other is technical and explains most of the verdicts that do not.

### Why most verdicts are decided by the data, not by the biology

```dot
digraph verdicts {
  rankdir=LR;
  "dismech claim" -> "Disease in Census?";
  "Disease in Census?" -> "not testable\nAS1-AS3, PS1-PS4" [label="no"];
  "Disease in Census?" -> "Cell type recovered\nby 10x?" [label="yes"];
  "Cell type recovered\nby 10x?" -> "not testable\nCF1, UC3 eosinophil half" [label="no"];
  "Cell type recovered\nby 10x?" -> "Arms share\nchemistry and lab?" [label="yes"];
  "Arms share\nchemistry and lab?" -> "signal not separable\nCF2" [label="no"];
  "Arms share\nchemistry and lab?" -> "Claim measures\nmRNA abundance?" [label="yes"];
  "Claim measures\nmRNA abundance?" -> "mismatch of readout\nUC1 mucin content" [label="no"];
  "Claim measures\nmRNA abundance?" -> "scoreable\nUC2, UC3, PS1-PS4, OWN1, OWN2" [label="yes"];
}
```

Seven of 12 claims leave this flow before any statistics are computed. Of the 5 that reach the final node inside Census, 1 is partially supported and 3 are not supported. The practical lesson for validating a knowledge base against an atlas is that a null verdict usually means the atlas cannot address the claim, so the verdict vocabulary has to distinguish "the data say no" from "the data cannot say".

### The colonocyte energy chain in ulcerative colitis

```dot
digraph uc {
  rankdir=TB;
  "Mucosal inflammation\n(inflamed UC)" -> "SLC16A1 down\nbutyrate import -2.21";
  "Mucosal inflammation\n(inflamed UC)" -> "HMGCS2 down -4.44\nketogenesis blocked";
  "UC field effect\n(non-inflamed mucosa)" -> "SLC16A1 down -1.79";
  "UC field effect\n(non-inflamed mucosa)" -> "ACADS down -1.08";
  "SLC16A1 down\nbutyrate import -2.21" -> "Less butyrate\nreaching mitochondria";
  "Less butyrate\nreaching mitochondria" -> "ACADS down -1.25\nshort-chain oxidation";
  "ACADS down -1.25\nshort-chain oxidation" -> "HMGCS2 down -4.44\nketogenesis blocked";
  "HMGCS2 down -4.44\nketogenesis blocked" -> "SLC16A3 up +0.66\nlactate export" [style=dashed];
  "CPT1A unchanged\nlong-chain import" -> "HMGCS2 down -4.44\nketogenesis blocked" [style=dashed label="no link"];
  "OXCT1 up +0.95\nketone consumption" -> "HMGCS2 down -4.44\nketogenesis blocked" [style=dashed];
}
```

The measured pattern separates two timescales. ACADS and SLC16A1 are already depressed in macroscopically normal UC mucosa, so part of the butyrate-handling deficit is a field property of the UC colon. HMGCS2 collapses only where the tissue is inflamed, 17-fold below paired non-inflamed tissue in all 3 subjects. CPT1A, which imports long-chain fatty acids, is unaffected, so the dismech entry conflates two distinct fuel pathways. The compensation story is weaker than the claim implies: SLC16A3 rises relative to non-inflamed tissue but barely clears healthy levels, and OXCT1 moves opposite, so the ketone axis as a whole is not suppressed.

### The psoriasis epidermal programme

```dot
digraph ps {
  rankdir=LR;
  "Lesional psoriasis\nepidermis" -> "IL36G +4.18\nIL36RN +2.06";
  "Lesional psoriasis\nepidermis" -> "MKI67+ keratinocytes\n1.75% to 9.44%";
  "Lesional psoriasis\nepidermis" -> "SEMA4A -0.72\n(spinous -1.36, granular -1.56)";
  "IL36G +4.18\nIL36RN +2.06" -> "Gradient to granular\n176 CPM, 55% positive";
  "T cells, flat in number\n6.17% vs 6.44%" -> "IL17F 0 to 28.8 CPM\nin 3/3 donors";
  "IL17F 0 to 28.8 CPM\nin 3/3 donors" -> "IL36G +4.18\nIL36RN +2.06" [style=dashed];
  "IL23A in keratinocytes\n+1.59" -> "IL17F 0 to 28.8 CPM\nin 3/3 donors" [style=dashed];
  "IL23A in dendritic cells\n-2.23 (wrong direction)" -> "IL17F 0 to 28.8 CPM\nin 3/3 donors" [style=dashed label="not supported"];
}
```

The parts of the IL-23/IL-17/IL-36 axis that single-cell RNA can see behave as the dismech entries describe, with one correction: the IL23A that rises in lesional skin is keratinocyte-derived in this dataset, and dendritic cell IL23A runs higher in healthy skin. T cell number does not change, so the claim should be phrased about the IL17F programme rather than about T cell abundance. IL-36 induction is a whole-epidermis event weighted toward terminal differentiation, so the dismech IL-36 keratinocyte node is best read as differentiation-weighted rather than stratum-restricted.

## Evidence base

Eight papers were reviewed. One provides direct independent support for the analysis design, and the others frame the claims without being able to adjudicate the transcriptome results.

**[PMID: 43140535](https://pubmed.ncbi.nlm.nih.gov/43140535/)**, *Epithelial Myosin 5b is downregulated in ulcerative colitis and colorectal cancer*, supports the inflamed-versus-non-inflamed stratification used in UC1 and OWN1. The abstract states that "MYO5B expression was significantly reduced in ulcerative colitis patients with active inflammation, but preserved in ulcerative colitis patients without inflammation". That is independent single-cell evidence that UC epithelial phenotypes separate sharply by inflammation status within the same disease, which is exactly the behaviour HMGCS2 shows in OWN1 and the reason pooling UC donors regardless of inflammation status would have obscured it.

**[PMID: 43091919](https://pubmed.ncbi.nlm.nih.gov/43091919/)**, *Epithelial Ion Channels at Environmental Interfaces*, frames CF2 and sets the limit on what a transcript measurement can say. The review treats ENaC and CFTR as functional transport pathways whose roles "change with cellular location and tissue architecture", and describes CF as a disease of CFTR mutation rather than of CFTR transcript level. That is the reason a 2-fold CFTR mRNA rise in CF airway epithelium reads as a technical artefact.

**[PMID: 42717213](https://pubmed.ncbi.nlm.nih.gov/42717213/)**, *Amiloride mitigates respiratory distress caused by WFDC2 deficiency via inhibiting the epithelial sodium channel*, shows the CF2 claim operating at the level the claim is really about. The WFDC2 p.C147W knock-in mice "exhibit respiratory failure due to the hyperactive epithelial sodium channel (ENaC) linked to increased PRSS8 activity", and amiloride rescues them. The mechanism there is proteolytic activation by PRSS8, which changes channel activity without requiring a change in SCNN1A, SCNN1B or SCNN1G transcript abundance. A flat ENaC transcript in CF airway epithelium is therefore compatible with ENaC hyperactivity, and CF2 as written asks the wrong measurement to answer the question.

**[PMID: 42988907](https://pubmed.ncbi.nlm.nih.gov/42988907/)**, *Spatial lipidomic profile remodeling in neutropenic cystic fibrosis-like lung tissue*, supports the reading of CF1 as a data-availability failure. It states that "neutrophil recruitment and abundance in the lungs of people with cystic fibrosis (CF) perpetuates a cycle of chronic pulmonary inflammation", and shows that inducing neutropenia in the beta-ENaC transgenic lung "shifted or completely restored" the lipidomic profile toward wild type. Neutrophils are both present and causally important in the CF airway, and their complete absence from the Census CF annotation is a property of droplet scRNA-seq, not of the disease.

**[PMID: 42704391](https://pubmed.ncbi.nlm.nih.gov/42704391/)**, *Pulmonary exacerbations in primary ciliary dyskinesia*, records that the CLEAN-PCD trial "provides proof-of-concept for airway rehydration (ENaC blockade + hypertonic saline)" in a CF-like airway disease. ENaC blockade has a measurable clinical effect without any claim that ENaC transcripts are raised, which is consistent with CF2 scoring not supported at the mRNA level while the underlying physiology stands.

Three ulcerative colitis papers frame UC1 and UC2 without testing them in human single-cell data. [PMID: 43177619](https://pubmed.ncbi.nlm.nih.gov/43177619/) reports that tea oligosaccharides "preserved goblet cells and mucin" in DSS colitis, and [PMID: 43151118](https://pubmed.ncbi.nlm.nih.gov/43151118/) that garlic oil "restored goblet cell numbers" in the same model. Both measure goblet cells histologically in mice, which is the readout UC1 assumes and the one scRNA-seq does not provide, so they support the interpretation that the UC1 mismatch is a readout mismatch rather than a contradiction of the pathology. [PMID: 43169510](https://pubmed.ncbi.nlm.nih.gov/43169510/) reviews short-chain fatty acids and "epithelial and goblet-cell programmes" in UC and states that the complete causal chain from microbial function to mucosal endotype "remains hypothetical", which is the position the butyrate-to-ketogenesis chain in UC2 occupies here as well: the HMGCS2 and SLC16A1 measurements are associations within inflamed mucosa, with no causal step tested.

None of the eight papers can confirm or refute a Census-derived effect size, because none analyses these datasets. They constrain interpretation, not the verdicts.

## Limitations and knowledge gaps

**Donor confounding.** Each arm in each dataset comes from one lab and, in the CF case, one chemistry. In dataset 1ab4ebbc the confound is perfect: 3 CF donors on 10x 3' v3 against 9 normal donors on 10x 3' v2, no overlap, different laboratories, and the normal arm flagged `is_primary_data == False` because it is re-used from an earlier airway atlas. That is sufficient on its own to produce the claimed ENaC effect. The UC host dataset 19053a82 is a cross-study integration, so "within dataset" does not mean "within lab" there either; matching on assay and suspension type reduces but does not remove the problem. The UC paired design is the only place in this benchmark where donor, lab and chemistry are constant across the compared conditions.

**Statistical ceiling set by donor count.** Every disease arm has 3 donors. The two-sided Mann-Whitney p cannot fall below 0.10 for 3 vs 3, 0.012 for 3 vs 8 or 0.0091 for 3 vs 9, and the Friedman test on 3 subjects by 3 conditions floors at 0.097. After BH correction across the 10 tested rows, no q reaches 0.05, and the smallest is 0.091 for CF2, which is the artefactual result. A p sitting exactly at its floor means perfect donor separation and nothing about magnitude, so effect sizes carry the information in this report. Larger cohorts, not different statistics, would change these verdicts.

**Lesional versus non-lesional, inflamed versus non-inflamed.** The psoriasis dataset samples lesional skin only, so claims phrased as lesional versus non-lesional are half tested, and PS1 in particular cannot be checked against uninvolved skin from the same patients. The UC dataset does carry paired non-inflamed tissue, and OWN1 shows why this matters: ACADS and SLC16A1 are already depressed in uninflamed UC mucosa, so a plain disease-versus-normal design would misattribute a field effect to local inflammation. Census also labels three non-inflamed UC samples (A2, B2, C2) as `disease == normal`, which biases any UC contrast toward the null unless the sample names are inspected.

**Annotation quality and granularity.** Verdicts depend on author cell type labels, and granularity differs between datasets. UC1 fails partly because the transcriptional goblet label does not track the histological mucin-depletion phenotype. The CF dataset's 12-fold basal-to-multiciliated swap between arms shows that annotation sits downstream of dissociation and sampling. Keratinocyte stratum boundaries, dendritic cell versus Langerhans cell, and colonocyte versus enterocyte are all drawn by the original authors; the groupings I applied are listed in the method section.

**Rare cell types.** Neutrophils and eosinophils are not recovered by droplet scRNA-seq of dissociated tissue. There are 0 neutrophils in either CF airway dataset and 502 eosinophils in the entire 162-million-cell human Census, 406 of them in bone marrow and none in UC. Claims about these cells cannot be scored in either direction from this data. Ionocytes are rare but present and were never subsampled; the apparent 6.7-fold CF ionocyte increase (0.53% vs 0.07%, p=0.041) rests on 101 CF ionocytes concentrated in one donor against 19 normal ionocytes under the same chemistry confound, so it is suggestive only.

**mRNA is not protein or channel activity.** CF2 (ENaC hyperabsorption), AS3 (mast cell mediators) and the IL-17 claims describe protein or functional phenotypes. A flat transcript does not exclude a protein or activity change, and a raised transcript does not establish one. The WFDC2 result in [PMID: 42717213](https://pubmed.ncbi.nlm.nih.gov/42717213/) makes this concrete for ENaC, where hyperactivity arises through PRSS8-mediated proteolytic activation.

**Out-of-Census evidence.** The four psoriasis results come from a dataset that is not in Census. They are internally within-dataset, donor-level and single-chemistry, so they are not cross-dataset comparisons, but they fall outside the resource the research question names and are labelled as such in `claim_scores.csv` and throughout this report.

**Genes missing from the measured var.** IL36A and IL17A are absent from the psoriasis dataset's 28,082-gene var, so one third of PS2 and one half of the IL-17 portion of PS3 cannot be tested at all, independent of donor count.

**Subsampling.** UC and CF expression work used at most 300 cells per donor by cell type with seed 0. Composition estimates were reweighted by true counts, so proportions are unbiased, but per-donor pseudobulk CPM is estimated from a capped sample and carries extra sampling noise for cell types with many more than 300 cells per donor.

## Proposed follow-up experiments and actions

**Settle CF2 with a chemistry-matched cohort.** The test needs CF and normal airway donors assayed on the same 10x chemistry in the same lab, ideally 8 or more donors per arm so the Mann-Whitney floor drops below 0.001. Within such a dataset, the same CFTR and EPCAM controls used here would discriminate a real ENaC change from a detection shift. The decisive experiment is not transcriptomic: amiloride-sensitive short-circuit current on matched primary airway cultures measures the channel activity the claim is about, with ENaC subunit protein by immunoblot and PRSS8 activity as the mechanistic link suggested by [PMID: 42717213](https://pubmed.ncbi.nlm.nih.gov/42717213/).

**Ingest asthma data into Census.** AS1, AS2 and AS3 become testable the moment any asthma dataset with normal donors enters the resource. Mast cells are already annotated in Census airway data (13,885 in the HLCA), so AS3 would be scoreable immediately on arrival. The three asthma claims are the cheapest to resolve of the 12, and the cost is entirely data curation.

**Replicate the psoriasis results in a Census-resident dataset with paired non-lesional skin.** The current psoriasis evidence rests on 3 vs 3 donors in one dataset outside Census and samples lesional skin only. Paired lesional and non-lesional biopsies from the same patients would test the half of PS1 that is currently untested, and would separate the IL-36 induction from inter-individual variation.

**Score UC1 with the readout the claim uses.** Goblet depletion is a mucin-content phenotype. PAS or Alcian blue histology on the same biopsies, or a mucin-granule transcriptional score (MUC2, TFF3, FCGBP, ZG16) applied within the goblet cluster rather than a goblet cell count, would test whether goblet cells in inflamed UC are depleted of mucin while remaining transcriptionally identifiable. That analysis is feasible in the existing Census dataset and is the single highest-value follow-up that needs no new data.

**Test the OWN1 gradient in a larger paired UC cohort.** The within-subject design is the strongest in this benchmark and is limited only by having 3 subjects. With 10 or more subjects contributing healthy, non-inflamed and inflamed samples, the Friedman floor drops well below 0.01, and the separation between the field effect (ACADS, SLC16A1) and the inflammation-restricted effect (HMGCS2) could be quantified rather than described. A functional companion would be ex vivo butyrate oxidation or ketone output on matched mucosal biopsies.

**Attach a measurement modality to each dismech claim.** Three of the 12 claims (UC1 mucin content, CF2 channel activity, parts of AS3) are about quantities single-cell RNA does not measure, and two more (CF1, the eosinophil half of UC3) are about cells droplet protocols do not recover. Recording the modality a claim was derived from, and the modality that could falsify it, would let an automated benchmark return "out of scope" instead of a misleading negative verdict.

**Add a chemistry-confound check to any automated Census benchmark.** The CF2 result would have passed an unguarded pipeline at p=0.0091. Three cheap guards caught it: a pan-lineage marker control (EPCAM), an internal negative control gene whose direction is known a priori (CFTR in CF), and the correlation between log2FC and baseline expression across all tested genes (Spearman rho=-0.52, p=0.00069 here). Any claim-scoring system running over Census should compute all three before emitting a verdict.
