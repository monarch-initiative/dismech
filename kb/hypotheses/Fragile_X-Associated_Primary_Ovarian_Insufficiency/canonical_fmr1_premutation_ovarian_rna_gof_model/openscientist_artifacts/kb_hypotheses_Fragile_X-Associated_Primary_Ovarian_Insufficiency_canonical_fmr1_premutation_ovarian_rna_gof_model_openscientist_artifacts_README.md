# Artifact bundle: canonical FMR1 premutation ovarian RNA gain-of-function model

Generated 2026-12-05 by an OpenScientist 5-iteration autonomous run.
The report this bundle supports is `final_report.md` at the job root. That file
is **external to this bundle** and is not checksummed here.

## Verify

```
python3 code/04_make_manifest.py   # regenerates CHECKSUMS.sha256
sha256sum -c CHECKSUMS.sha256      # expect 31 OK
```

## Layout

| Path | Contents |
|---|---|
| `MANIFEST.yaml` | Schema version, status and fallback flags, external input inventory, per-analysis trace, replay verification, checksummed artifact list |
| `CHECKSUMS.sha256` | SHA-256 for every file except itself and `MANIFEST.yaml` |
| `code/01_source_availability_queries.py` | GenCC, ClinicalTrials.gov v2 and NCBI E-utilities queries |
| `code/02_repeat_length_constraint_model.py` | Structural consistency model for the 70-100 CGG risk peak |
| `code/03_cohort_synthesis_and_natural_experiment.py` | Summary-statistic arithmetic, Welch recomputation, OLS4 term resolution |
| `code/04_make_manifest.py` | Checksum generator |
| `environment/package_versions.json` | Package versions. Python interpreter version is missing; the executor blocks `sys` and `platform` |
| `logs/db_query_log.json` | GenCC and ClinicalTrials.gov query parameters, HTTP codes, result counts |
| `logs/eutils_search_log.json` | PubMed and GEO esearch terms with counts, 2026-12-05 |
| `logs/ols4_ontology_log.json` | EBI OLS4 responses. First attempt failed with ReadTimeout; retry succeeded |
| `logs/pubmed_search_log.md` | Every `search_pubmed` call including six that returned nothing for query-length reasons and therefore prove no absence |
| `tables/` | 18 derived tables feeding specific report claims |
| `figures/` | 5 figures |

## Claim to artifact map

| Report claim | Input | Method | Output |
|---|---|---|---|
| No ovarian omics dataset exists | NCBI GEO DataSets, db=gds | esearch plus esummary | `tables/geo_dataset_availability.csv`, `tables/geo_hits_detail.csv`, `figures/fig1_evidence_base_audit.png` |
| No interventional FXPOI trial exists | ClinicalTrials.gov API v2 | 4 recorded queries | `tables/clinicaltrials_*.csv`, `logs/db_query_log.json` |
| Orphanet records an autosomal recessive MOI for an X-linked gene | GenCC submissions export | gene symbol filter | `tables/gencc_FMR1_submissions.csv` |
| Ovarian RAN evidence is 17 records vs 138 neural | PubMed, db=pubmed | 8 count-only queries | `tables/pubmed_evidence_audit.csv` |
| A modifier must fall 8-21% per 10 repeats | Published mRNA anchors plus 5-cohort peak location | Structural model, d log R / dn = 0 | `tables/required_u_decline.csv`, `tables/repeat_length_model.json`, `figures/fig2_*.png` |
| Granulosa AMH is raised per cell while serum AMH is low | PMIDs 34238973, 38702011 | Welch recomputation, Hedges g | `tables/amh_granulosa_recompute.json`, `tables/endocrine_separation.csv`, `figures/fig3_*.png` |
| FMRP-null women have better ovarian reserve | PMID 32483686 | Ratio arithmetic on published means | `tables/full_mutation_natural_experiment.csv`, `figures/fig4_*.png` |
| Claim-by-claim verdict | 22 PMIDs | Stance assignment | `tables/evidence_matrix.csv`, `tables/claim_status.csv`, `figures/fig5_claim_status.png` |

## What is not here

- The 29 MB GenCC raw download: external, recorded by URL and FNV-1a64 checksum in `MANIFEST.yaml`.
- `clinicaltrials_cond_POI_all.csv`: produced, local-only, deliberately excluded as a general POI result set with no FMR1 content.
- Any patient-level or controlled-access data: none was accessed at any point.
- A granulosa transcriptome reanalysis: **skipped, never run**, because no such public dataset exists.
