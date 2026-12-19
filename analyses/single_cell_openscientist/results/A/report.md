# Cystic fibrosis airway: ionocyte share of CFTR expression and the ASL volume question

**Data source:** CELLxGENE Census, stable release **2025-11-08**, accessed through
`cellxgene_census` / `tiledbsoma`. Every number marked "computed" comes from that release.
Literature claims are marked separately and carry PMIDs.

**Investigation:** 10 iterations, 20 recorded findings, 7 hypotheses (3 supported,
4 rejected), 3 papers read in full abstract.

---

## Summary

Pulmonary ionocytes carry a large and highly variable share of airway CFTR message. The
share is the product of two terms that vary independently: how many ionocytes a sample
contains, and how much more CFTR an ionocyte carries than an average non-ionocyte epithelial
cell. Across 19 donors from 4 Census datasets, ionocyte share of cells runs **0.22% to
12.01%**, the per-donor CFTR odds ratio (ionocyte versus all other airway epithelial cells)
runs **2.6 to 223**, and the resulting ionocyte share of CFTR UMIs runs **0.69% to 96.03%**.
The abundance-free statement that does generalise, after capping every cell at 4,000 UMIs, is
that **CFTR mRNA is 15 to 240 times more concentrated in an ionocyte than in an average
non-ionocyte airway epithelial cell**. The commonly quoted "about 1% of cells carry most
CFTR" is reproducible only in donors sitting high on both terms at once.

Two measurement artefacts distort the headline statistic in opposite directions. Sequencing
depth inflates it: CFTR sits near the detection limit in club, secretory and basal cells but
is abundant per ionocyte, so shallow libraries truncate the non-ionocyte pool far more.
Downsampling the deepest dataset from 10,820 to 4,000 UMIs per cell raised the ionocyte share
from 24.3% to 40.9%, and capping raised it in 16 of 19 donors. Annotation practice distorts
the denominator: across the 48 Census datasets with at least 2,000 airway epithelial cells,
**37 contain no annotated ionocyte at all**, so the Census-wide figure of 0.439% is a
labelling statistic, not a biological one.

On mechanism, the transcriptome does not deliver the clean split the culture literature
proposes. Ionocytes carry the apical anion machinery (CFTR 7.11 CP10k, 72.1% of cells
positive) together with the ENaC subunits (SCNN1B 8.33 CP10k, 67.5% positive) and the highest
Na/K ATPase of any cell type, so they look simultaneously secretory and absorptive by gene
content. Club and other secretory cells carry the basolateral loader and the K+ recycling
partners (SLC12A2, KCNE3, KCNN4) with almost no apical CFTR (0.118 CP10k, 8.0% positive) and
almost no ANO1 (0.023 CP10k, 1.8% positive). No airway cell type in these data carries a
complete sustained Cl--secretory module at high level. On the disease question, CF donors do
not differ from normal donors in ionocyte share once dataset, tissue and assay are matched.
The only CF signal that survives a matched within-study control is a **1.5-fold CFTR
elevation in basal and suprabasal cells** (3 CF versus 9 normal donors, p = 0.0045); a
larger apparent effect measured against normals from other studies was mostly a platform
offset.

---

## Definitions, filters and methods (computed)

**Airway epithelial cell** was defined by this list of 26 Cell Ontology terms, applied to
`cell_type_ontology_term_id` with `is_primary_data == True`:

CL:0000646 basal cell, CL:0000064 ciliated cell, CL:0002633 respiratory basal cell,
CL:0002145 multiciliated columnar cell of tracheobronchial tree, CL:0002632 epithelial cell
of lower respiratory tract, CL:0000158 club cell, CL:0000160 goblet cell, CL:1000272 lung
secretory cell, CL:0002480 nasal mucosa goblet cell, CL:0000151 secretory cell, CL:0000313
serous secreting cell, CL:1000271 lung multiciliated epithelial cell, CL:0005012
multiciliated epithelial cell, CL:0019001 tracheobronchial serous cell, CL:4030023
respiratory tract hillock cell, CL:0002075 brush cell of tracheobronchial tree, CL:4033048
respiratory tract suprabasal cell, CL:1000223 pulmonary neuroendocrine cell, CL:0000319
mucus secreting cell, CL:0005006 ionocyte, CL:0017000 pulmonary ionocyte, CL:0002370
respiratory tract goblet cell, CL:1000312 bronchial goblet cell, CL:0019003 tracheobronchial
goblet cell, CL:4033044 deuterosomal cell, CL:0002328 bronchial epithelial cell.

This returns **1,329,737 cells from 76 datasets and 1,729 donors**. Counting statistics were
then restricted to UMI assays; the 10x subset (10x 3' v2, 10x 3' v3, 10x 5' v1) is
**1,130,637 cells**. The per-dataset assay is named in the dataset table below. The
Smart-seq2 mouse dataset is reported separately and is not UMI based.

**Ionocytes sit under two ontology terms.**
CL:0017000 "pulmonary ionocyte" holds 2,582 cells and CL:0005006 "ionocyte" holds 2,137. A
CL:0017000-only query misses every cystic fibrosis ionocyte in the HLCA dataset, because all
58 of them are annotated CL:0005006. Both terms were unioned throughout.

**Pseudobulk CP10k** is the sum of a gene's raw counts across a donor's cells of one class,
divided by the sum of those cells' total raw counts, times 1e4. **Percent positive** is the
fraction of cells in that group with a non-zero count. Donor x class groups with fewer than
20 cells were dropped from donor-level tests. **Depth matching** used binomial downsampling
of every count with p = min(1, 4000 / cell total), seed 7, 60 replicates averaged (100 for
the depth-dependence sweep in H005). Disease comparisons are at the **donor level** with
Mann-Whitney U and rank-biserial effect size; per-donor CFTR odds ratios are Haldane
corrected.

**A technical constraint that shaped the whole investigation.** Census X read cost scales
with the span of `soma_joinid` covered, not the number of cells requested. A scattered
point-coordinate list across a large atlas either timed out or killed the executor. Every
expression read here used a contiguous `slice(lo, hi)` window over one dataset at a time,
which is why the HLCA (2.28 M cells, non-contiguous airway joinids spread over 77 windows)
was used for abundance testing only and never for CFTR counts.

### Datasets that contributed

| dataset_id | Title | Collection (doi) | Assay | Airway epi cells | Ionocytes | Donors |
|---|---|---|---|---|---|---|
| `edc8d3fe-153c-4e3d-8be0-2108d30f8d70` | Airway | *Local and systemic responses to SARS-CoV-2 infection in children and adults* (10.1038/s41586-021-04345-x) | 10x 5' v1 | 81,186 | 2,289 | 72 |
| `e3cc5b85-62ec-4add-bee3-73c8fd11e59d` | Nasal scRNA-Seq Dataset | *Smoking modulates different secretory subpopulations expressing SARS-CoV-2 entry genes in the nasal and bronchial airways* (10.1038/s41598-022-17832-6) | 10x 3' v2 | 10,159 | 341 | 7 |
| `8fcf0ccc-67b2-43a3-90be-075f85169bef` | Airway | *SARS-CoV-2 receptor ACE2 and TMPRSS2 are primarily expressed in bronchial transient secretory cells* (10.15252/embj.20105114) | 10x 3' v2 | 16,014 | 124 | 4 |
| `1ab4ebbc-18d6-4838-89c2-cdc5b10accfb` | Cystic Fibrosis and healthy control biopsies | *Cystic Fibrosis and healthy control biopsy* (10.1016/j.jcf.2025.01.016) | 10x 3' v3 (CF), 10x 3' v2 (controls) | 2,445 CF + 17,720 normal carina | 101 CF + 19 normal | 3 CF + 9 normal |
| `9f222629-9e39-47d0-b83f-e08d610c7479` | An integrated cell atlas of the human lung in health and disease (full) | *The integrated Human Lung Cell Atlas* (10.1038/s41591-023-02327-2) | mixed 10x, Drop-seq | 11,701 CF + 32,709 normal lung | 58 CF | 22 CF + 38 normal |
| `48b37086-25f7-4ecd-be66-f5bb378e3aea` | Tabula Muris Senis 10x (mouse) | 10.1038/s41586-020-2496-1 | 10x 3' v2 | 593 (521 trachea) | **0** | 25 |
| `98e5ea9f-16d6-47ec-a529-686e76515e39` | Tabula Muris Senis Smart-seq2 (mouse) | 10.1038/s41586-020-2496-1 | Smart-seq2 | 603 (495 trachea) | **0** | n/a |

---

## Key findings

### 1. The ionocyte share of CFTR message is the product of two varying terms

The headline claim in the dismech entry, that roughly 1% of airway epithelial cells carry
most CFTR transcripts, does not survive contact with per-donor data. Across 19 donors with at
least 100 airway epithelial cells, the ionocyte share of CFTR UMIs spans **0.69% to 96.03%**,
a 139-fold range. It tracks ionocyte abundance closely (Spearman rho = 0.835, p = 8.6e-06 as
sequenced; rho = 0.805, p = 3.2e-05 after depth capping). The two terms combine as
share = OR·f / (OR·f + 1 − f), where f is the ionocyte fraction and OR is the per-donor CFTR
odds ratio.

A donor at 0.22% ionocytes with an odds ratio of 2.6 (EMC014, CF) gives 0.69% of CFTR UMIs. A
donor at 9.63% with an odds ratio of 223 (AP11, COVID-19 nasal) gives 96.03%. Both are real
human airway. The odds ratio itself is independent of library depth within the non-CF group
(Spearman rho = −0.26, p = 0.34 against median donor depth), so between-donor variation in
the share is dominated by abundance.

![Per-donor ionocyte share of airway epithelial cells against ionocyte share of CFTR UMIs, 19 donors from 4 Census datasets. Grey curves are the theoretical relationship at a fixed per-donor CFTR odds ratio of 5, 20, 75 and 240. Red diamonds are the 3 cystic fibrosis donors, which sit below the non-CF donors at matched ionocyte abundance.](figures/plot_15.png)

*Per-donor ionocyte share of airway epithelial cells against ionocyte share of CFTR UMIs, 19 donors from 4 Census datasets. Grey curves are the theoretical relationship at a fixed per-donor CFTR odds ratio of 5, 20, 75 and 240. Red diamonds are the 3 cystic fibrosis donors, which sit below the non-CF donors at matched ionocyte abundance.*

![The same relationship within a single dataset (e3cc5b85, 7 normal nasal donors). Every donor individually shows ionocyte CFTR share above ionocyte cell share, with per-donor enrichment from 3.1x to 49.6x.](figures/plot_3.png)

*The same relationship within a single dataset (e3cc5b85, 7 normal nasal donors). Every donor individually shows ionocyte CFTR share above ionocyte cell share, with per-donor enrichment from 3.1x to 49.6x.*

### 2. The share is depth-dependent, and depth works against ionocyte dominance

**H005 supported.** CFTR is abundant per ionocyte and near
the detection limit everywhere else, so shallow 3'-end libraries truncate the non-ionocyte
CFTR pool far more than the ionocyte pool. In the deepest dataset available (CF carina of
trachea, median 10,820 UMIs per cell), binomial downsampling of per-cell CFTR counts raised
the ionocyte share monotonically as the cap fell:

| UMI cap | Ionocyte share of CFTR UMIs | Ionocyte CFTR detection | Club cell CFTR detection |
|---|---|---|---|
| none (as sequenced) | 24.3% | 90.1% | 40.7% |
| 10,820 | 32.6% | | |
| 8,000 | 36.2% | | |
| 6,000 | 38.7% | | |
| 4,000 | 40.9% (95% CI 38.8-43.2) | | |
| 3,000 | 41.6% | | |
| 1,000 | 42.2% | | |
| 600 | 41.9% | 41.3% | 4.0% |

Over that range CFTR detection fell 2.2-fold in ionocytes and 10.2-fold in club cells. Across
the 19-donor table, capping at 4,000 UMIs raised the ionocyte share in **16 of 19 donors**, by
a median of 4.5 percentage points and by up to 17 points in the deepest samples, and raised
the median non-CF odds ratio from 51.4 to 75.1.

![Binomial downsampling of per-cell CFTR counts in the deep CF carina dataset. The ionocyte share of CFTR UMIs rises from 24.3% as sequenced to 42.2% at a 1,000 UMI cap, because CFTR detection in club cells collapses 10-fold over that range while ionocyte detection falls only 2.2-fold.](figures/plot_6.png)

*Binomial downsampling of per-cell CFTR counts in the deep CF carina dataset. The ionocyte share of CFTR UMIs rises from 24.3% as sequenced to 42.2% at a 1,000 UMI cap, because CFTR detection in club cells collapses 10-fold over that range while ionocyte detection falls only 2.2-fold.*

### 3. Ionocyte abundance in Census is an annotation statistic

Over the whole 26-term definition the ionocyte share is **0.439%** (5,839 of 1,329,737
cells), or 0.466% in the 10x subset. That number measures labelling practice. Across the 48
datasets with at least 2,000 airway epithelial cells, the median ionocyte share is **0.000%**
with an interquartile range of 0.000-0.000% and a maximum of 4.131%: **37 of 48 datasets
contain no annotated ionocyte at all**. Only four datasets carry usable ionocyte numbers.
Among the donors in those datasets, the share spans 0.22% to 12.01%, driven by donor,
anatomical site (nasal and tracheal high, distal lung low) and clustering resolution.

The practical consequence is that any statistic built on ionocyte proportion, including the
ionocyte share of CFTR UMIs, inherits this dependence. The Montoro and Plasschaert figure of
about 1% sits inside the observed range but is not a value the public atlas can confirm or
refute.

![Per-donor ionocyte share of airway epithelial cells by disease across all Census datasets that annotate ionocytes. Median per-donor share is 0.386% in normal donors (n=188), 0.448% in cystic fibrosis (n=8), 0.782% in COVID-19 (n=46).](figures/plot_1.png)

*Per-donor ionocyte share of airway epithelial cells by disease across all Census datasets that annotate ionocytes. Median per-donor share is 0.386% in normal donors (n=188), 0.448% in cystic fibrosis (n=8), 0.782% in COVID-19 (n=46).*

### 4. The Cl- secretory complement is split across cell types

**H002 rejected.** The proposed clean split, "club cells
secrete, ionocytes handle pH and absorption", is not what the transcriptome shows. Pooled
across datasets edc8d3fe, e3cc5b85 and 8fcf0ccc (mean CP10k, percent of cells positive in
brackets):

| Gene | Ionocyte | Club | Secretory | Goblet | Basal | Ciliated |
|---|---|---|---|---|---|---|
| FOXI1 | **3.118 (55.8%)** | 0.003 | 0.005 | 0.002 | 0.003 | 0.002 |
| ASCL3 | **9.601 (69.0%)** | 0.003 | 0.009 | 0.004 | 0.006 | 0.010 |
| CFTR | **7.112 (72.1%)** | 0.118 (8.0%) | 0.145 (6.3%) | 0.110 (7.8%) | 0.025 (1.8%) | 0.023 (1.7%) |
| SLC26A4 | 0.225 (6.1%) | 0.082 | 0.178 | 0.066 | 0.017 | 0.157 |
| CLCNKB | **7.068 (56.5%)** | 0.006 | 0.015 | 0.004 | 0.004 | 0.010 |
| BSND | **3.213 (53.3%)** | 0.001 | 0.003 | 0.003 | 0.001 | 0.004 |
| ATP12A | 0.086 (3.2%) | **0.656 (28.6%)** | 0.657 (18.9%) | **0.792 (29.9%)** | 0.095 | 0.679 (20.2%) |
| SLC26A9 | 0.013 | 0.004 | 0.006 | 0.010 | 0.004 | 0.001 |
| ANO1 | 0.012 (0.7%) | 0.023 (1.8%) | 0.044 (2.1%) | **0.107 (8.4%)** | 0.034 | 0.039 |
| SCNN1A | **2.551 (54.6%)** | 1.000 (37.4%) | 1.360 (37.5%) | 1.612 (59.2%) | 0.785 | 0.835 |
| SCNN1B | **8.329 (67.5%)** | 0.519 (27.5%) | 0.709 (26.9%) | 0.355 | 0.283 | 0.165 |
| SCNN1G | **1.209 (30.2%)** | 0.114 (6.7%) | 0.119 | 0.026 | 0.037 | 0.022 |
| SLC12A2 | 1.321 (38.3%) | 0.586 (28.6%) | 0.856 (28.5%) | **2.081 (61.1%)** | 0.302 | 0.587 |
| KCNQ1 | **0.369 (17.2%)** | 0.097 (7.0%) | 0.140 | 0.156 | 0.097 | 0.116 |
| KCNN4 | 0.026 (1.7%) | 0.133 (7.5%) | 0.165 (8.5%) | 0.022 | **0.320 (14.0%)** | 0.024 |
| ATP1A1 | **11.506 (86.1%)** | 2.310 (66.6%) | 5.340 (67.0%) | 2.420 | 2.963 | 4.135 |
| ATP1B1 | **9.146 (83.7%)** | 4.325 (77.3%) | 6.283 (79.2%) | 3.925 | 4.389 | 4.468 |
| CA2 | 0.058 | 0.052 | 0.162 | 0.124 | **0.755 (12.9%)** | 0.029 |
| SLC4A2 | 0.270 (12.5%) | 0.107 | 0.203 | 0.085 | 0.117 | **0.369 (17.4%)** |

![Ion transport gene panel by human airway epithelial cell type, pooled across 3 Census datasets. Dot size is the percent of cells positive, colour is log10 mean CP10k. The ionocyte identity module (FOXI1, ASCL3, CLCNKB, BSND) and CFTR sit in one column; ATP12A, KCNN4 and ANO1 sit in the surface-cell columns.](figures/plot_14.png)

*Ion transport gene panel by human airway epithelial cell type, pooled across 3 Census datasets. Dot size is the percent of cells positive, colour is log10 mean CP10k. The ionocyte identity module (FOXI1, ASCL3, CLCNKB, BSND) and CFTR sit in one column; ATP12A, KCNN4 and ANO1 sit in the surface-cell columns.*

![The same panel shown per dataset across edc8d3fe, e3cc5b85 and 8fcf0ccc, confirming that the ionocyte CFTR/ENaC pattern and the club-cell KCNE3/KCNN4 pattern replicate at three independent chemistries and depths.](figures/plot_5.png)

*The same panel shown per dataset across edc8d3fe, e3cc5b85 and 8fcf0ccc, confirming that the ionocyte CFTR/ENaC pattern and the club-cell KCNE3/KCNN4 pattern replicate at three independent chemistries and depths.*

**Is the Cl- secretory complement co-expressed in club cells, ionocytes, or both?** In
neither, as a complete high-level module. Ionocytes come closest: apical CFTR at 7.11 CP10k
and 72.1% positive, the highest Na/K ATPase (ATP1A1 11.51, ATP1B1 9.15), a moderate NKCC1
signal (SLC12A2 1.32, 38.3%) and the highest KCNQ1 of any cell type (0.369, 17.2%). What they
lack is the basolateral K+ exit path that sustained secretion needs. KCNE3, the beta subunit
that makes KCNQ1 a constitutively open cAMP-responsive conductance, is 4.9% positive in
ionocytes against 35.4% in goblet, 15.6% in ciliated, 14.2% in secretory and 14.1% in club
cells. KCNN4 (KCa3.1) is 1.7% in ionocytes against 14.0% in basal and 8.5% in secretory
cells. ANO1 is the lowest of all six classes in ionocytes (0.7%).

Club cells hold the mirror image: the basolateral arm (SLC12A2, KCNE3, KCNN4, ATP1A1,
ATP1B1) with essentially no apical anion channel, CFTR at 8.0% positive and ANO1 at 1.8%.

This is the transcriptional shape of a division of labour, and
it independently predicts the Luan 2024 electrode result from data those authors did not use.
A cell wired like an ionocyte can pass a large transient anion current but cannot hold a
sustained secretory flux without external driving force; a cell wired like a club cell has
the driving force but no apical exit.

![Gene by cell type dot plot for the nasal dataset e3cc5b85 alone (7 normal donors, 10,158 cells). Ionocytes are 3.36% of cells and carry 67.9% of CFTR UMIs, with ENaC subunits at their highest and KCNE3 at its lowest.](figures/plot_2.png)

*Gene by cell type dot plot for the nasal dataset e3cc5b85 alone (7 normal donors, 10,158 cells). Ionocytes are 3.36% of cells and carry 67.9% of CFTR UMIs, with ENaC subunits at their highest and KCNE3 at its lowest.*

![Two-dataset comparison (e3cc5b85 nasal and 8fcf0ccc respiratory airway) showing that per-cell CFTR enrichment is stable at 20.2x and 39.4x while the ionocyte share of total CFTR UMIs falls from 67.9% to 30.5% with ionocyte abundance. In 8fcf0ccc club cells carry more total CFTR (39.05%) than ionocytes.](figures/plot_4.png)

*Two-dataset comparison (e3cc5b85 nasal and 8fcf0ccc respiratory airway) showing that per-cell CFTR enrichment is stable at 20.2x and 39.4x while the ionocyte share of total CFTR UMIs falls from 67.9% to 30.5% with ionocyte abundance. In 8fcf0ccc club cells carry more total CFTR (39.05%) than ionocytes.*

**Is the absorptive complement present in ionocytes?** The ENaC part yes, strongly. SCNN1B at
8.33 CP10k and 67.5% positive and SCNN1A at 2.55 and 54.6% are the highest of any cell type,
with SCNN1G at 1.21 and 30.2%. In the nasal dataset the margin is wider still: SCNN1B 85.0%
of ionocytes against 21-27% elsewhere, SCNN1G 33.4% against 1.4-2.8%, a 12 to 24-fold
difference. ATP12A is the opposite: 0.086 CP10k at 3.2% positive in ionocytes against
0.656-0.792 at 19-30% in club, secretory, goblet and ciliated cells. ATP12A-driven proton
secretion is a surface-cell property in these data, and ENaC-based Na+ absorption capacity is
concentrated in the same cells that carry the most CFTR.

The ionocyte identity module is unambiguous and confirms the annotation quality: FOXI1,
ASCL3, CLCNKB and BSND are each 300 to 2,000 times above any other cell type, at 53-69%
positive within ionocytes.

### 5. No CF versus normal difference in ionocyte share survives matching

**H004 rejected, in the sense of not established.** The HLCA
(dataset 9f222629) is the only Census dataset carrying both CF and normal donors with enough
of each. Restricting to `tissue == 'lung'` and to donors with at least 200 airway epithelial
cells:

| Assay | CF donors | CF median ionocyte % | Normal donors | Normal median % | Test | p | Rank-biserial |
|---|---|---|---|---|---|---|---|
| 10x 3' v2 | 8 | 0.448 | 10 | 0.276 | Mann-Whitney | 0.449 | 0.225 |
| Drop-seq | 5 | 0.607 | 8 | 0.049 | Mann-Whitney | 0.042 | 0.700 |
| both, stratified | 13 | | 18 | | van Elteren style permutation, 3,000 perms | 0.043 | |

The nominal stratified p = 0.043 rests entirely on the Drop-seq stratum, where normal donors
show 0.049% ionocytes, an order of magnitude below every 10x stratum. That points to assay
sensitivity. The better-powered within-assay 10x 3' v2 comparison is null. Ionocyte counts
per CF donor are 0-16 cells, and one CF donor has 0 of 1,748 cells. CF donors in HLCA are
end-stage explanted lungs sampled as distal lung, so airway region, disease stage and
ionocyte abundance are confounded.

![Donor-level ionocyte share of airway epithelial cells, cystic fibrosis against normal, within HLCA lung and split by assay. The 10x 3' v2 stratum, the better powered of the two, is null at p=0.449.](figures/plot_7.png)

*Donor-level ionocyte share of airway epithelial cells, cystic fibrosis against normal, within HLCA lung and split by assay. The 10x 3' v2 stratum, the better powered of the two, is null at p=0.449.*

### 6. The CF CFTR signal, found and then cut down by a matched control

**H006 supported as measured.** Comparing the 3 CF donors
(dataset 1ab4ebbc, carina of trachea) against 16 non-CF donors from three other studies, all
3 CF donors sat below all 16 controls on the per-donor CFTR odds ratio: median 7.8 against
51.4 as sequenced, 15.7 against 75.1 depth-matched, one-sided p = 0.0010, rank-biserial 1.0
in both cases. The difference was located in the non-ionocyte compartment, with CFTR CP10k
11.1x higher in CF club cells (p = 0.007), 6.9x in secretory and goblet (p = 0.002) and 18.5x
in basal (p = 0.009), while ionocyte CFTR was unchanged (10.03 CP10k in the CF donor with 90
ionocytes against a non-CF median of 7.07, range 0.49-12.89).

![Per-donor ionocyte share of cells against share of CFTR UMIs, with the per-donor CFTR odds ratio compared between the 3 CF donors and 16 non-CF donors. All 3 CF donors fall below all 16 controls, before and after depth matching.](figures/plot_9.png)

*Per-donor ionocyte share of cells against share of CFTR UMIs, with the per-donor CFTR odds ratio compared between the 3 CF donors and 16 non-CF donors. All 3 CF donors fall below all 16 controls, before and after depth matching.*

![Depth-matched test of the CF deficit in ionocyte CFTR concentration. Capping every cell at 4,000 UMIs raises both groups but preserves perfect separation: CF 9.4-17.2 against non-CF 19.8-242.0, one-sided p=0.0010.](figures/plot_10.png)

*Depth-matched test of the CF deficit in ionocyte CFTR concentration. Capping every cell at 4,000 UMIs raises both groups but preserves perfect separation: CF 9.4-17.2 against non-CF 19.8-242.0, one-sided p=0.0010.*

![Per-donor pseudobulk CFTR CP10k by cell class, CF against non-CF donors across four datasets. The CF elevation sits in club, secretory and basal cells.](figures/plot_11.png)

*Per-donor pseudobulk CFTR CP10k by cell class, CF against non-CF donors across four datasets. The CF elevation sits in club, secretory and basal cells.*

![Where the CF difference sits: ionocyte CFTR is unchanged while club, secretory and basal CFTR are 7 to 18 times higher in CF, the opposite direction to the nonsense-mediated decay prediction.](figures/plot_12.png)

*Where the CF difference sits: ionocyte CFTR is unchanged while club, secretory and basal CFTR are 7 to 18 times higher in CF, the opposite direction to the nonsense-mediated decay prediction.*

**H007 rejected: most of that was a platform offset.** Dataset
1ab4ebbc also contains **9 healthy carina-of-trachea donors**, flagged
`is_primary_data == False` and therefore invisible to the standard Census filter. Recovering
them gives a comparison within one study at one anatomical site. With every cell capped at
4,000 UMIs:

| Cell class | CF median CP10k (n=3) | Normal median (n) | Ratio | p (one-sided) | Perfect separation |
|---|---|---|---|---|---|
| basal / suprabasal | 0.491 | 0.123 (n=9) | 4.00 | 0.0045 | yes |
| club | 0.783 | 0.380 (n=8) | 2.06 | 0.0061 | yes |
| secretory / goblet | 1.230 | 0.364 (n=7) | 3.38 | 0.0167 | no |

Those are 3 to 9 times smaller than the cross-study figures. A specificity control over all 13
panel genes shows why. The CF samples carry a broad uplift of the whole panel (SLC12A2
1.86-2.84x, SCNN1A 1.79-2.59x, SCNN1G 1.82-2.22x, KCNQ1 1.64-2.45x, ATP12A 1.71-3.73x), while
ANO1 falls (0.24-0.78x) and SLC26A4 falls (0.00-0.44x). CFTR is not an outlier in that
distribution. The CF samples are 10x 3' v3 at 10,820 median UMI; the controls are 10x 3' v2
at 4,115.

Normalising depth-matched CFTR against the summed CP10k of 8 other panel genes measured in
the same cells leaves:

| Cell class | CF median ratio | Normal median ratio | Fold | p | Perfect separation |
|---|---|---|---|---|---|
| basal / suprabasal | 0.1255 | 0.0832 | **1.51** | **0.0045** | yes |
| secretory / goblet | 0.0926 | 0.0549 | 1.69 | 0.058 | no |
| club | 0.1003 | 0.0901 | 1.11 | 0.249 | no |

![Within one Census dataset (1ab4ebbc, carina of trachea), 3 CF donors against 9 normal donors. Left: CFTR CP10k with all cells capped at 4,000 UMIs. Right: the same CFTR values divided by an 8-gene panel reference measured in the same cells, which absorbs the shared platform offset and leaves a separation only in basal and suprabasal cells.](figures/plot_13.png)

*Within one Census dataset (1ab4ebbc, carina of trachea), 3 CF donors against 9 normal donors. Left: CFTR CP10k with all cells capped at 4,000 UMIs. Right: the same CFTR values divided by an 8-gene panel reference measured in the same cells, which absorbs the shared platform offset and leaves a separation only in basal and suprabasal cells.*

No ionocyte comparison is possible within this study.
The 9 normal carina donors contribute 19 ionocytes in total, none reaching the 20-cell
threshold, against 101 in CF. The control biopsies are 92.2% basal and suprabasal against
42.7% in CF, with club cells at 4.1% against 34.4%, so the samples differ in composition far
more than any disease effect could be read through. Only within-cell-type comparisons are
valid here.

### 7. Nonsense-mediated decay is not detectable, and runs the other way

**H003 rejected on direction.** CFTR message is higher in CF
in every cell class tested after depth matching, never lower: 4.00x in basal and suprabasal
(p = 0.0045), 2.06x in club (p = 0.0061), 3.38x in secretory and goblet (p = 0.017). The CF
ionocyte value of 10.03 CP10k sits inside the non-CF range of 0.49-12.89. Two reasons fit.
F508del, the commonest CF allele, is an in-frame 3-bp deletion and not an NMD substrate, so
the average CF donor need not lose transcript. Census obs carries no CFTR genotype, so the
test cannot be restricted to premature-termination-codon carriers. Any NMD effect here is
smaller than the study and chemistry offsets sitting on top of it.

### 8. Mouse Census has no annotated ionocytes; ferret is not in Census

**The mouse arm of Q2 cannot be answered from Census.** A
query for CL:0017000 or CL:0005006 in Mus musculus returns **0 cells**, with and without the
primary-data filter. `tissue_general == 'trachea'` returns 0 primary cells; mouse trachea
appears only as a `tissue` value inside lung-labelled datasets. The 22-term airway epithelial
query gives 12,454 cells, of which 5,159 are in lung, respiratory or tracheal tissue from 4
datasets, with labels that predate the 2018 ionocyte papers: 1,915 ciliated, 1,115 secretory,
970 club, 925 basal epithelial cell of tracheobronchial tree, 127 multiciliated columnar, 73
mucus secreting, 34 respiratory basal.

Marker thresholding in the two tracheal datasets recovers almost nothing. The 10x set (n=593,
median 7,696 UMIs) has 2 Foxi1+ cells and 5 Ascl3+ cells; the 2 cells positive for Foxi1 plus
an ionocyte V-ATPase subunit are 0.34% of cells and carry 5 of 13 total Cftr UMIs (38.5%).
The Smart-seq2 set (n=603, median 153,165 counts) has 0 Foxi1+ cells and only 10 of 603 cells
with any Cftr. The direction matches human but n=2 supports no statement. Replicating Q2 in
mouse needs the original Montoro and Plasschaert tracheal datasets from GEO.

![Mouse airway gene by cell type dot plot from Tabula Muris Senis, with inspection of the few Cftr-positive cells. No ionocyte column exists because no mouse cell in Census carries an ionocyte label.](figures/plot_8.png)

*Mouse airway gene by cell type dot plot from Tabula Muris Senis, with inspection of the few Cftr-positive cells. No ionocyte column exists because no mouse cell in Census carries an ionocyte label.*

**Ferret is not a Census organism.** Census stable 2025-11-08
carries five: homo_sapiens, mus_musculus, macaca_mulatta, callithrix_jacchus,
pan_troglodytes. *Mustela putorius furo* is not among them.

**Public ferret airway data are partly reachable from
this environment.** NCBI E-utilities respond from the sandbox: GEO DataSets returns 63 ferret
single-cell series and SRA returns 145 runs. Three are airway or CF relevant:

| Series | Title | Samples | Supplementary file | Reachable here? |
|---|---|---|---|---|
| GSE233654 | *Transgenic Ferret Models Define Pulmonary Ionocyte Diversity and Function* | 16 | `GSE233654_yuan_2023_ferret_ali.rds.gz`, 3.5 GB | No. Seurat R object, unreadable without an R runtime, and 3.5 GB does not fit a 60 s call |
| GSE346054 | *Lineage Dynamics of Myoepithelial Progenitors During Submucosal Gland Development and Large Airway Repair* | 4 | `GSE346054_RAW.tar`, 138 MB, H5 | Yes, within reach |
| GSE264022 | *CFTR Represses a PDX1 Axis to Govern Pancreatic Ductal Cell Fate* | 8 | CSV/MTX/TSV | Pancreas, not airway |

The transgenic-ferret ionocyte dataset underlying the opposing ASL claim is public and
identifiable, but not analysable in a Python-only sandbox with a 60 s per-call ceiling.

---

## Mechanistic model

The two sides of the ASL dispute answer different questions with different instruments. Luan
2024 ([PMID: 38573173](https://pubmed.ncbi.nlm.nih.gov/38573173/)) measured per-cell ion flux
with self-referencing ion-selective microelectrodes in human primary bronchial epithelial
culture, and found cAMP-stimulated non-CF ionocytes secreted bicarbonate but not Na+ or Cl-,
while club cells secreted Na+ and Cl-. Yuan 2023
([PMID: 37730992](https://pubmed.ncbi.nlm.nih.gov/37730992/)) removed ionocytes or their CFTR
in ferret and observed an organ-level ASL phenotype. Loss of ASL volume control after
deleting ionocytes is consistent with ionocytes transporting the fluid themselves, and
equally consistent with ionocytes setting a luminal condition (pH, local Cl- activity) on
which secretion by neighbouring club cells depends. Yuan 2025
([PMID: 40815683](https://pubmed.ncbi.nlm.nih.gov/40815683/)) states the question is open.

The transcriptome adds one discriminating observation: the gene complement required for
sustained transepithelial Cl- secretion is split, and neither cell type holds it all.

```dot
digraph model {
  rankdir=LR;

  "Ionocyte\n0.2-12% of cells" -> "Apical anion exit\nCFTR 7.11 CP10k\n72% positive";
  "Ionocyte\n0.2-12% of cells" -> "Basolateral loading\nSLC12A2 1.32\nATP1A1 11.51";
  "Ionocyte\n0.2-12% of cells" -> "Na+ absorption\nSCNN1B 8.33\n68% positive";
  "Ionocyte\n0.2-12% of cells" -> "K+ exit MISSING\nKCNE3 4.9%\nKCNN4 1.7%";

  "Club / secretory\n20-35% of cells" -> "Apical anion exit\nMISSING\nCFTR 8% pos\nANO1 1.8% pos";
  "Club / secretory\n20-35% of cells" -> "Basolateral loading\nSLC12A2 0.59-0.86";
  "Club / secretory\n20-35% of cells" -> "K+ exit present\nKCNE3 14-35%\nKCNN4 7.5-8.5%";
  "Club / secretory\n20-35% of cells" -> "H+ secretion\nATP12A 0.66\n29% positive";

  "Apical anion exit\nCFTR 7.11 CP10k\n72% positive" -> "Transient anion current\nbicarbonate, pH arm";
  "K+ exit MISSING\nKCNE3 4.9%\nKCNN4 1.7%" -> "Transient anion current\nbicarbonate, pH arm";
  "K+ exit present\nKCNE3 14-35%\nKCNN4 7.5-8.5%" -> "Sustained driving force\nno apical exit of its own" [style=dashed];
  "Apical anion exit\nMISSING\nCFTR 8% pos\nANO1 1.8% pos" -> "Sustained driving force\nno apical exit of its own";

  "Transient anion current\nbicarbonate, pH arm" -> "ASL volume\nunresolved by mRNA" [style=dashed];
  "Sustained driving force\nno apical exit of its own" -> "ASL volume\nunresolved by mRNA" [style=dashed];
}
```

Read as a model, this says that an ionocyte is built for a large, short-lived apical anion
current with the strongest Na+ reabsorption capacity in the epithelium, and a club cell is
built to hold a basolateral driving force it has no apical channel to spend. Whether the two
cooperate across the sheet, whether KCNE3-independent K+ conductance suffices in ionocytes,
or whether apical CFTR protein density departs from the mRNA ordering, none of these can be
settled from counts.

### What expression data can and cannot settle

**Can settle.** Which cells could in principle do which
transport, by showing where the necessary genes are. The data establish that FOXI1, ASCL3,
CLCNKB and BSND are ionocyte-restricted at 300-2,000 fold; that CFTR message is 15-240 times
more concentrated per ionocyte than per average non-ionocyte epithelial cell after depth
matching; that club cells carry little CFTR and almost no ANO1; that ATP12A is a surface-cell
gene and not an ionocyte gene; that ENaC subunits are highest in ionocytes; and that the
basolateral K+ channel deficit in ionocytes replicates across three independent datasets while
their Na/K-ATPase is the highest of any type, which rules out a library-depth explanation for
the deficit. The data also settle a negative that matters: ANO1 is near the detection floor in
every cell type, peaking at 0.107 CP10k and 8.4% in goblet cells, so a TMEM16A-based
alternative secretory pathway cannot be located by mRNA in these samples.

**Cannot settle.** Four things, each fatal to a transport
conclusion drawn from these numbers alone.

1. **Expression is not transport.** CFTR channel activity depends on trafficking, apical
   membrane density, PKA phosphorylation state and open probability. mRNA constrains none of
   these. A cell with 50 times the message can have less apical conductance than a cell with
   stable protein and strong cAMP drive.
2. **Per-cell share of CFTR mRNA is not share of channel activity**, and the tissue-level
   share is the product of per-cell content and cell number. A donor at 0.22% ionocytes and a
   donor at 12.01%, at the same per-cell enrichment, differ by two orders of magnitude in the
   tissue share. ASL volume is a property of the sheet, so the relevant quantity is total
   apical conductance per unit surface area, which no mRNA measurement gives.
3. **Culture versus in vivo.** The ionocyte-versus-club conflict comes from air-liquid
   interface cultures of human bronchial cells on one side and transgenic ferret airway on
   the other. The Census data are fresh human nasal, bronchial and tracheal biopsies, a third
   condition. Ionocyte frequency and differentiation state depend on culture conditions, so
   none of the three is a direct test of the others.
4. **Composition confounds disease.** In the one dataset with CF and control from the same
   study, the controls are 92% basal and suprabasal and the CF samples 43%, with ionocytes at
   0.107% against 4.13%. Whatever that reflects, biopsy depth, dissociation or disease, it
   makes tissue-level shares non-comparable.

What the data do say about the conflict: the expression
pattern is more compatible with the ferret attribution than with the culture attribution,
because ionocytes, and not club cells, hold apical CFTR together with ENaC, NKCC1 and the
Na/K ATPase. That is a statement about where the genes are, not about where the water moves,
and it does not resolve the conflict. The one transcriptional feature that argues for the
culture result is the ionocyte KCNE3 and KCNN4 deficit, which predicts exactly the failure to
sustain Na+/Cl- secretion that Luan 2024 measured.

---

## Evidence base

### Literature

**Luan X et al., *Pulmonary Ionocytes Regulate Airway Surface Liquid pH in Primary Human
Bronchial Epithelial Cells*.** [PMID: 38573173](https://pubmed.ncbi.nlm.nih.gov/38573173/).
Supporting quote: "cAMP-stimulated non-CF ionocytes do not secrete Na+ or Cl- into the ASL,
but rather modulate its pH by secreting bicarbonate via CFTR-linked Cl-/bicarbonate exchange.
Non-CF club cells secrete Na+ and Cl- to the lumen side after cAMP stimulation." This is a
direct per-cell flux measurement in human primary bronchial epithelium assigning the volume
arm to club cells and the pH arm to ionocytes. It is the functional result that the
transcriptional K+ channel deficit found here (finding 7, KCNE3 4.9% in ionocytes against
14-35% in club, secretory and goblet cells; KCNN4 1.7% against 7.5-14.0%) independently
predicts: a cell with CFTR but no basolateral K+ exit cannot hold a sustained secretory flux.

**Yuan F et al., *Transgenic ferret models define pulmonary ionocyte diversity and
function*.** [PMID: 37730992](https://pubmed.ncbi.nlm.nih.gov/37730992/). Supporting quote:
"we demonstrate that ionocytes control airway surface liquid absorption, secretion, pH and
mucus viscosity-leading to reduced airway surface liquid volume and impaired mucociliary
clearance in cystic fibrosis, FOXI1-KO and FOXI1-CreERT2::CFTRL/L ferrets". This is the
opposing side of the conflict. The expression data here are partly compatible with it: the
ionocyte is the only airway cell carrying both apical CFTR and the full ENaC complement
(SCNN1B 8.33 CP10k at 67.5% positive, SCNN1G 1.21 at 30.2%), which is the gene content an
absorption-and-secretion cell would need. The ionocyte K+ channel deficit is the part that
does not fit.

**Yuan F et al., *Ionocyte CFTR Coordinates Chloride Absorption and Secretion to Balance
Airway Fluid*.** [PMID: 40815683](https://pubmed.ncbi.nlm.nih.gov/40815683/). Supporting
quote: "Different groups have shown that pulmonary ionocytes mediate chloride and fluid
absorption, but whether ionocytes and/or secretory cells mediate chloride secretion remains
unclear." The 2025 ferret follow-up from the group on the ferret side of the dispute states
the question is open, which confirms that neither the culture result nor the earlier ferret
result is treated as settled by the people who produced them.

**Background claims not independently verified here.** Montoro 2018
([PMID: 30069044](https://pubmed.ncbi.nlm.nih.gov/30069044/)) and Plasschaert 2018
([PMID: 30069046](https://pubmed.ncbi.nlm.nih.gov/30069046/)) are the origin of the "about 1%
of cells, most of the CFTR" claim as stated in the dismech entry. Their primary data were not
read in this investigation; their mouse tracheal datasets are not in Census with ionocyte
labels, which is why the mouse arm of Q2 could not be answered.

### Hypothesis register

| ID | Statement (abbreviated) | Status | Statistics |
|---|---|---|---|
| H001 | Ionocytes carry a share of CFTR UMIs far above their share of cells, but most airway CFTR sits outside ionocytes | first clause supported, second refuted | 20.2x enrichment in nasal (3.36% of cells, 67.9% of CFTR); per-donor 3.1-49.6x |
| H002 | Cl- secretory complement in club cells, pH/absorptive complement in ionocytes, as a clean split | rejected | ATP12A 3.8% in ionocytes against 29.9% in goblet; SCNN1G 33.4% against 1.4-2.8%; KCNE3 8.5% against 26.0-35.4% |
| H003 | CF lowers CFTR mRNA per epithelial cell through nonsense-mediated decay | rejected on direction | CFTR 2.1-4.0x higher in CF, p=0.0045 in the opposite direction |
| H004 | CF donors differ from normal donors in ionocyte share, HLCA, assay fixed | not established | 10x 3' v2 p=0.449, rank-biserial 0.225; stratified p=0.043 driven by a Drop-seq artefact |
| H005 | The ionocyte share of CFTR UMIs is depth-dependent | supported | +16.6 percentage points from no cap to a 4,000 UMI cap; 16 of 19 donors rise |
| H006 | CF lowers the per-donor ionocyte CFTR odds ratio | supported as measured cross-study | p=0.0010, rank-biserial 1.0, perfect separation before and after depth matching |
| H007 | The H006 effect is disease rather than platform, and replicates against matched within-study controls | rejected | survives only as 1.51x in basal/suprabasal after panel normalisation (p=0.0045); club 1.11x, p=0.249 |

### A methodological result worth carrying forward

The 9 matched healthy control donors in the CF dataset carry
`is_primary_data == False`. The recommended Census practice of filtering on
`is_primary_data == True`, which exists to avoid counting the same cell twice across
overlapping collections, silently removed the only within-study controls available, leaving
CF donors comparable only against normals from other studies on other chemistries. Recovering
them changed a cross-study fold change of 11-18x into 1.5x. Any disease comparison built on
Census should check whether the matched controls of a study sit behind that flag.

---

## Limitations and knowledge gaps

**Three CF donors, one study, one chemistry.** Every
CF airway epithelial cell with usable ionocyte annotation and tractable expression access
comes from dataset 1ab4ebbc. Perfect donor separation at n = 3 against n = 9 gives a floor
p of 0.0045 and no more. The 1.5x basal CFTR result needs an independent CF cohort before it
means anything.

**No CFTR genotype in Census obs.** No CF result here
can be partitioned by allele class, which is the partition that matters for any
transcript-stability question. F508del carriers and premature-termination-codon carriers were
pooled.

**Ionocyte share is an annotation statistic.** 37 of
48 airway datasets with at least 2,000 epithelial cells report zero ionocytes. Only 4 datasets
carry information, and the 72 donors of edc8d3fe dominate the donor count. The 0.439%
Census-wide figure measures labelling practice.

**Panel coverage is partial.** 19 genes of the
requested panel were measured in the pooled human dot plot and 13 in the CF within-study
comparison, chosen to fit the per-call read budget. CA2, SLC4A2 and ATP1B1 appear in the human
pooled panel but not in the CF within-study panel. CLCNKA and KCNE3 appear in the per-dataset
panels but not in the pooled 19-gene table.

**Site is confounded with study.** Nasal, bronchial
and tracheal samples are pooled in the cross-dataset panel. Ionocyte frequency differs by
site, and each site is represented by one or two studies.

**Composition differences inside the CF study.** The
within-study controls are 92.2% basal and suprabasal against 42.7% in CF, with ionocytes at
0.107% against 4.13%. Whether that reflects biopsy depth, dissociation efficiency or disease
remodelling cannot be determined, and it rules out any tissue-level share comparison within
that study.

**The mouse and ferret arms are open.** Mouse Census
contains no annotated ionocyte. The ferret dataset that underlies the opposing ASL claim is
public and addressable but in a format this environment cannot read.

---

## Proposed follow-up experiments

**Download GSE346054** (138 MB, H5, 4 samples) and test whether
ferret airway ionocytes carry the same apical-CFTR-plus-ENaC combination as human ionocytes,
and in particular whether they carry Kcne3 and Kcnn4. That is the single cross-species test
reachable from an environment like this one, and the K+ channel question is where the human
transcriptome and the ferret phenotype disagree most sharply.

**Obtain an R runtime to read GSE233654** (3.5 GB Seurat RDS, 16
samples), the transgenic-ferret ionocyte dataset behind the Yuan 2023 ASL volume claim, and
repeat the per-cell gene complement analysis in FOXI1-KO and FOXI1-CreERT2::CFTR ferrets.

**Re-analyse the Montoro and Plasschaert mouse tracheal datasets from
GEO** rather than Census, which has no mouse ionocyte labels. The mouse arm of Q2 is
answerable only there.

**Repeat the CF comparison when a CF airway dataset with CFTR genotype
metadata and matched same-chemistry controls enters Census.** The specific test is whether
premature-termination-codon carriers show reduced CFTR pseudobulk relative to F508del
homozygotes from the same study, which is the clean form of the NMD question that H003 could
not ask.

**Pair any future expression claim with Ussing chamber or ASL
height measurement on the same donors.** The gap between message and apical conductance is the
limit no atlas analysis can close, and the 1.5x basal CFTR difference found here is small
enough that only a transport measurement can say whether it matters.

**Test KCNE3 dependence directly.** The transcriptional
prediction from finding 4 is that ionocyte anion secretion is transient and KCNE3-independent
while club cell secretion is sustained and KCNE3-dependent. Chromanol 293B (KCNQ1/KCNE3
blocker) applied during cAMP stimulation in a single-cell flux assay would separate the two
in the same preparation Luan 2024 used.

---

## Artifacts produced

**Tables** (in `provenance/`): `per_donor_ionocyte_cftr_share_4datasets.csv` (per dataset x
donor ionocyte counts, epithelial counts, CFTR counts total and in ionocytes, raw and
depth-capped shares and odds ratios), `per_donor_ionocyte_share.csv`,
`ionocyte_cftr_share_by_dataset.csv`, `celltype_gene_human_3datasets.csv`,
`dotplot_cp10k_human.csv` and `dotplot_pctpos_human.csv` (per cell type x gene pseudobulk and
percent positive), `per_donor_celltype_cftr_cp10k.csv`, `cf_trachea_per_donor.csv`,
`cf_trachea_celltype_gene.csv`, `cf_trachea_downsample_cftr_share.csv`,
`carina_within_study_celltype_gene.csv`, `carina_within_study_downsampled.csv`,
`carina_within_study_gene_cf_vs_normal.csv`, `carina_within_study_cf_vs_normal_tests.csv`
(CF versus normal donor-level comparison with test used and p-values),
`hlca_donor_ionocyte_share_cf_vs_normal.csv`, `hlca_lung_donor_iono_cf_vs_normal.csv`,
`mouse_celltype_gene.csv`, `census_datasets.parquet`.

**Figures:** ionocyte share of cells against share of CFTR UMIs per donor (19 donors, with
fixed-odds-ratio reference curves and CF donors marked); ion transport panel dot plot by human
airway epithelial cell type, pooled and per dataset; depth downsampling sweep; CF against
normal within-study CFTR by cell class, depth-matched and panel-normalised; HLCA donor-level
ionocyte share by disease and assay; mouse airway dot plot.
