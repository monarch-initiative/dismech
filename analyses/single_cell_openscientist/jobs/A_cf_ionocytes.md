# Cystic fibrosis airway: ionocyte share of CFTR expression and the ASL volume question

## Background (claims from the dismech knowledge base entry for cystic fibrosis)

1. Pulmonary ionocytes (CL:0017000) are roughly 1% of airway epithelial cells
   yet carry most CFTR transcripts (Montoro 2018, PMID:30069044; Plasschaert
   2018, PMID:30069046).
2. Airway surface liquid (ASL): human primary bronchial epithelial work
   (PMID 2024-25, "Pulmonary ionocytes regulate ASL pH") assigns the pH arm
   to ionocytes (bicarbonate via CFTR-linked Cl-/HCO3- exchange) and the volume
   arm (cAMP-stimulated Na+/Cl- secretion) to club cells (CL:0000158). Transgenic
   ferret work (FOXI1-KO, ionocyte-specific CFTR deletion) instead attributes
   ASL volume absorption and secretion to ionocytes. dismech records this as a
   cross-species conflict.

## Questions

Q1. Using CELLxGENE Census (Homo sapiens, latest stable release), what share of
airway epithelial cells are pulmonary ionocytes, and what share of CFTR
counts (UMIs) do ionocytes carry, per dataset and per donor? Do donors with
disease == "cystic fibrosis" differ from "normal" donors in ionocyte share or
in ionocyte share of CFTR?

Q2. Across ionocytes, club cells, other secretory cells (goblet, secretory
cell), basal cells and multiciliated cells, what are the expression levels
(per-donor pseudobulk CP10k and fraction of cells expressing) of: CFTR,
SLC26A4 (pendrin), SLC12A2 (NKCC1, basolateral Cl- loader required for Cl-
secretion), ANO1 (TMEM16A), ATP12A (non-gastric H+/K+ ATPase), BSND (barttin),
FOXI1, CLCNKB, SLC26A9, SCNN1A/SCNN1B/SCNN1G (ENaC, absorption), ATP1A1 and
KCNQ1/KCNN4 (basolateral K+ recycling needed for sustained secretion), CA2
and SLC4A2. Is the gene complement needed for transepithelial Cl- secretion
(apical CFTR/ANO1 + basolateral NKCC1 + K+ channels) co-expressed in club
cells, in ionocytes, or both? Is the absorptive complement (ENaC, ATP12A)
present in ionocytes? Repeat Q2 in Mus musculus Census data from trachea /
airway if ionocytes are annotated there. Ferret single-cell data are not in
Census; say so, and say whether any public ferret airway scRNA-seq could be
reached from your environment.

State plainly what expression data can and cannot settle about which cell
carries ASL volume secretion (expression is not transport; per-cell share of
CFTR mRNA is not share of channel activity; culture vs in vivo).

## Execution constraints (important)

Your code sandbox has about 2 CPU, 8 GiB RAM and roughly a 10-minute limit
per code execution. Design for that:

- Use `cellxgene_census` / `tiledbsoma`. Query obs first with tight
  `value_filter`s (e.g. `tissue_general == 'lung'` or tissues covering
  trachea/bronchus/airway, `is_primary_data == True`) and only the columns you
  need (soma_joinid, dataset_id, donor_id, disease, assay, tissue,
  cell_type, cell_type_ontology_term_id, raw_sum). Save obs to parquet and
  reuse it between executions (checkpoint).
- Define "airway epithelial cells" explicitly by a list of CL terms and report
  the list. Restrict counting to 10x/UMI assays and say which.
- For expression, read X only for the gene panel (`var_value_filter`
  feature_name in [...]) and only for the epithelial soma_joinids,
  in chunks of at most ~200k cells per call; accumulate per-donor x
  cell-type sums and nonzero counts; never load a whole atlas.
- Subsample (fixed seed) if a single dataset is too large, and say so.
- Any disease-vs-normal comparison must be at the donor level (pseudobulk
  or per-donor proportions), not cell level; report donor n per group and
  note dataset/donor confounding (CF and normal donors often come from
  different studies).

## Deliverables

- Tables (CSV artifacts): per dataset x donor ionocyte counts, epithelial
  counts, CFTR counts total and in ionocytes; per cell type x gene pseudobulk
  summary; CF vs normal donor-level comparison with test used and p-values.
- Figures (PNG): ionocyte share of cells vs share of CFTR UMIs per donor;
  gene x cell-type dot plot (human, and mouse if available).
- In the report, list the Census version and the exact dataset_ids (with
  dataset titles and collection names) that contributed, with cell and donor
  counts. Clearly separate what was computed from what is literature.
- Then propose and, if feasible within limits, test one or two further
  hypotheses of your own about CF airway cell biology from these data.
