# Single-cell tests of dismech claims with OpenScientist and CELLxGENE Census

These analyses test cell-level claims in dismech disorder entries against
human single-cell RNA-seq in [CELLxGENE Census](https://chanzuckerberg.github.io/cellxgene-census/)
(release 2025-11-08). The analysis itself ran on the
[OpenScientist](https://www.openscientist.io) platform: each question below was
submitted as an OpenScientist job, which wrote and ran the code in its own
sandbox. This directory holds the prompts, the code the platform executed, its
tables, figures and reports, and the small client used to submit and fetch
jobs. Nothing here was rerun outside OpenScientist.

## Layout

| Path | Contents |
|---|---|
| `jobs/*.md` | The prompts submitted, one per job. `_platform_preamble.md` is the measured sandbox description prepended to the second round of prompts. `job_ids.txt` maps each prompt to its OpenScientist job id. |
| `inputs/` | Files uploaded to jobs: the dismech CL and MONDO term lists (from `extract_dismech_inputs.py`) and the claim list for job C. |
| `results/<job>/report.md` | The OpenScientist report, converted to plain Markdown by `render_report.py`. |
| `results/<job>/code/` | Every `execute_code` call the job made, in order, extracted from its transcripts by `extract_code.py`. Paths inside point at the platform's job directory. |
| `results/<job>/tables/`, `figures/` | CSV and PNG artifacts written by the job. |
| `os_client.py` | Submit, poll and fetch OpenScientist jobs through its REST API. Reads `OPENSCIENTIST_API_KEY` from the environment. |

Large intermediate files (per-window count matrices, parquet checkpoints, pip
caches) were left out.

## Platform limits

The brief for this work assumed about 2 CPUs, 8 GiB and 10 minutes per code
call. The probe job (`results/probe/`) measured something much tighter:
a **60 s** wall clock per call, a **2 GiB** memory cap and a **0.5 CPU**
quota. `cellxgene_census` was not installed and a plain `pip install` failed
on a 1 GiB `/tmp`; a `--no-deps --target` install with `somacore==1.0.29`
pinned works in about 8 s. Census obs queries fit comfortably. Expression reads
had to be done as contiguous `soma_joinid` windows within one dataset at a
time, because scattered point reads across a large atlas timed out. Jobs queue
per user; each took 1.5 to 2 hours of wall time for 6 to 10 iterations.

## Results

### A. Cystic fibrosis airway: ionocytes, CFTR and the airway surface liquid volume question

Report: [`results/A/report.md`](results/A/report.md). Entry: `kb/disorders/Cystic_Fibrosis.yaml`.

- **Ionocyte share of CFTR.** Across 19 donors in 4 datasets, ionocytes are
  0.22% to 12.0% of airway epithelial cells and carry 0.7% to 96% of
  epithelial CFTR counts. The share follows ionocyte abundance (Spearman
  rho 0.84). What holds in every donor is per-cell enrichment: after capping
  each cell at 4,000 counts, CFTR mRNA is 15 to 240 times more concentrated
  in an ionocyte than in the average other epithelial cell. "About 1% of cells
  carry most of the CFTR" is true only in donors that are high on both
  abundance and enrichment.
- **Annotation.** 37 of 48 Census datasets with at least 2,000 airway
  epithelial cells annotate no ionocytes, and ionocytes are split between
  `CL:0017000` pulmonary ionocyte and `CL:0005006` ionocyte. The
  Census-wide ionocyte share (0.44%) measures labelling practice, not
  biology.
- **Cystic fibrosis versus normal.** Ionocyte share does not differ within a
  matched assay (Human Lung Cell Atlas, 10x 3' v2, 8 versus 10 donors,
  p = 0.45). In the one study with cystic fibrosis and control airway biopsies,
  the controls are hidden behind `is_primary_data == False`. Once they are
  recovered and the comparison is matched on depth and normalized to a gene
  panel, the only remaining difference is about 1.5-fold higher CFTR mRNA in
  basal and suprabasal cells (3 versus 9 donors, p = 0.0045). There is no
  sign of lower CFTR mRNA in cystic fibrosis.
- **Volume arm.** Neither cell type expresses a complete set of genes for
  sustained chloride secretion. Ionocytes express CFTR, ENaC and the most
  Na+/K+-ATPase, but little KCNE3 or KCNN4. Club cells express NKCC1, KCNE3
  and KCNN4, but little CFTR (8% of cells) and almost no ANO1. The ionocyte
  K+ channel deficit fits the human-culture assignment of volume secretion to
  club cells. The ionocyte's apical CFTR alongside ENaC fits the ferret
  assignment. Expression data cannot say where channel activity or water
  movement happens.
- **Other species.** Mouse Census has no annotated ionocytes, and ferret is
  not a Census organism. The ferret dataset behind the opposing claim
  (GEO GSE233654) is a 3.5 GB Seurat object that the platform could not read.

### B. Coverage audit: dismech cell types and diseases in Census

Report: [`results/B/report.md`](results/B/report.md). Tables: `results/B/tables/`.

- **Cell types.** 435 of 684 dismech CL terms (64%) are exact Census
  annotations, covering 89% of dismech cell-type citations. Every absent term
  has an annotated CL ancestor, at a median distance of one edge.
- **Diseases.** 88 of 4,565 dismech MONDO ids (1.9%), covering 98 entries,
  appear in Census. Matching is far worse for MONDO rare-subset terms (1.3%)
  than for others (5.8%).
- **Comparisons possible.** 53 diseases have a dataset with at least 3
  disease and 3 normal donors, and 51 of those keep that design within a
  single assay. 1,463 (disease, cell type, dataset) triples meet the
  3-donors-per-arm, 10-cells-per-donor rule (`testable_triples.csv`).
- **Statistical power.** Only Alzheimer disease, schizophrenia, Lewy body
  dementia, systemic lupus erythematosus and COVID-19 are powered for a
  genome-wide effect of d = 1. Roughly 20 diseases are usable for targeted
  gene lists.
- **Largest gaps.** The most-cited cell types with no disease-versus-normal
  data are hepatocyte, chondrocyte, skeletal muscle fibre, osteoblast, neural
  progenitor, Purkinje cell, motor neuron and cochlear hair cells.

### C. Testing cellular claims (ulcerative colitis, psoriasis, asthma, cystic fibrosis)

Report: [`results/C/report.md`](results/C/report.md). Claims: `inputs/C_claims.tsv`.

PENDING

## Caveats that apply throughout

- Disease versus normal comparisons use the donor as the unit (per-donor
  proportions or pseudobulk), never cells. Donor numbers are small, and
  disease and control donors often come from different studies, assays and
  sampling sites, which can produce differences as large as any disease
  effect (job A's cross-study CFTR effect shrank from 11 to 18-fold to
  1.5-fold against matched controls).
- Author cell-type annotations vary in granularity and completeness between
  datasets.
- mRNA is not protein, channel activity or transport.
- Census `donor_id` strings are unique only within a dataset.

## How these results were used in dismech

Findings that held up were recorded in `kb/disorders/Cystic_Fibrosis.yaml`.
They appear as `findings` on CELLxGENE dataset records, with collection ids
checked against the CELLxGENE Discover curation API, and as the
`asl_volume_cell_of_origin` knowledge-gap discussion. The analyses here are not
cited as publications.
