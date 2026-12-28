---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T03:56:23.033205'
end_time: '2026-12-05T05:46:19.458150'
duration_seconds: 6596.42
template_file: templates/hypothesis_deep_research.md
template_variables:
  disease_name: Spermatogenic Failure 18
  category: Mendelian
  hypothesis_group_id: flagellum_specific_dynein_requirement
  hypothesis_label: DNAH1 is required by the sperm flagellum but largely dispensable
    in motile cilia, which is why SPGF18 is not primary ciliary dyskinesia
  hypothesis_status: EMERGING
  hypothesis_yaml: "hypothesis_group_id: flagellum_specific_dynein_requirement\nhypothesis_label:\
    \ DNAH1 is required by the sperm flagellum but largely dispensable in motile cilia,\
    \ which\n  is why SPGF18 is not primary ciliary dyskinesia\nstatus: EMERGING\n\
    description: |-\n  DNAH1 encodes an axonemal dynein heavy chain and is expressed\
    \ in ciliated cells beyond the testis, so biallelic loss would be expected to\
    \ produce primary ciliary dyskinesia - chronic sinopulmonary disease, otitis media,\
    \ possible situs inversus. It does not. In the original 20-subject cohort, infertility\
    \ was the only PCD feature observed. The proposed explanation is that DNAH1's\
    \ contribution to the motile cilium is redundant, covered by other inner-arm dynein\
    \ heavy chains, while the sperm flagellum has no such redundancy.\n  The evidence\
    \ is an absence of reported respiratory disease rather than a systematic ciliary\
    \ assessment, and the cohorts are small, so this is recorded as EMERGING. Distinguishing\
    \ genuine tissue-specific redundancy from mild or unascertained ciliary disease\
    \ would require nasal nitric oxide measurement or ciliary beat analysis in genotyped\
    \ men, which no published study reports.\n  There is also direct counter-evidence.\
    \ Two sisters with clinically diagnosed PCD carry a homozygous DNAH1 missense\
    \ variant segregating completely with the phenotype, and OMIM recognises a separate\
    \ DNAH1 ciliary dyskinesia entity (CILD37) on that basis. That does not overturn\
    \ the tissue-specific-redundancy reading - the alleles differ and the SPGF18 cohorts\
    \ genuinely lack ciliary disease - but it does mean the redundancy cannot be a\
    \ property of losing DNAH1 as such, and that a DNAH1 finding cannot be used to\
    \ rule ciliary disease out.\nevidence:\n- reference: PMID:24360805\n  reference_title:\
    \ Mutations in DNAH1, which encodes an inner arm heavy chain dynein, lead to male\
    \ infertility\n    from multiple morphological abnormalities of the sperm flagella.\n\
    \  supports: SUPPORT\n  evidence_source: HUMAN_CLINICAL\n  snippet: Although DNAH1\
    \ is also expressed in other ciliated cells, infertility was the only symptom\n\
    \    of primary ciliary dyskinesia observed in affected subjects, suggesting that\
    \ DNAH1 function in cilium\n    is not as critical as in sperm flagellum.\n  explanation:\
    \ The authors' own statement of both the observation and the proposed tissue-specific-redundancy\n\
    \    explanation.\n- reference: PMID:25927852\n  reference_title: Variation in\
    \ DNAH1 may contribute to primary ciliary dyskinesia.\n  supports: REFUTE\n  evidence_source:\
    \ HUMAN_CLINICAL\n  snippet: A novel homozygous missense aberration (p.Lys1154Gln)\
    \ was identified in both sisters in the\n    DNAH1 gene that segregated completely\
    \ with the disease phenotype.\n  explanation: Direct counter-evidence. A homozygous\
    \ DNAH1 variant segregating with clinically diagnosed\n    PCD means ciliary dysfunction\
    \ from DNAH1 variation is possible, so redundancy cannot be a property\n    of\
    \ DNAH1 loss as such.\n- reference: PMID:25927852\n  reference_title: Variation\
    \ in DNAH1 may contribute to primary ciliary dyskinesia.\n  supports: REFUTE\n\
    \  evidence_source: HUMAN_CLINICAL\n  snippet: Molecular variation in DNAH1 may\
    \ play a role in PCD and its potential contribution should be\n    considered\
    \ in patients where all known genes are excluded.\n  explanation: The authors'\
    \ own conclusion that DNAH1 should be considered in PCD, which is incompatible\n\
    \    with treating a DNAH1 finding as excluding ciliary disease."
  artifact_dir: kb/hypotheses/Spermatogenic_Failure_18/flagellum_specific_dynein_requirement/openscientist_artifacts
provider_config:
  timeout: 3600
  max_retries: 3
  parameters:
    allowed_domains: []
    save_artifacts: true
    artifact_max_bytes: 5242880
    artifact_keep_runtime: false
    artifact_extra_extensions: []
    artifact_include_globs: []
    artifact_exclude_globs: []
    max_iterations: 5
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 7200
provider_instance_url: https://www.openscientist.io
provider_job_id: 7bd1c1e3-4c26-462d-a8e0-9312901ab33e
provider_job_url: https://www.openscientist.io/job/7bd1c1e3-4c26-462d-a8e0-9312901ab33e
run_metadata:
  job_id: 7bd1c1e3-4c26-462d-a8e0-9312901ab33e
citation_count: 29
term_validation:
  total_terms: 11
  verified: 8
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 8
  labels_matching: 5
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0012869
    reported_labels:
    - abnormal sperm motility
    ontology_label: Acephalic spermatozoa
  labels_variant: 2
  unresolvable_prefixes:
  - MGI
  service_unreachable: 1
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 106
artifact_sources:
  openscientist_artifacts_zip: 106
artifacts:
- filename: final_report.html
  path: openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_IAD_pool_share_airway_vs_testis.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_IAD_pool_share_airway_vs_testis.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist IAD pool share airway vs testis
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_airway_ciliated_attributable_IAD.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_airway_ciliated_attributable_IAD.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist airway ciliated attributable IAD
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_Dnah1_phenotypes.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_Dnah1_phenotypes.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist alliance mgi Dnah1 phenotypes
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_Dnah1_phenotypes_parsed.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_Dnah1_phenotypes_parsed.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist alliance mgi Dnah1 phenotypes parsed
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_phenotypes_3genes.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_phenotypes_3genes.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist alliance mgi phenotypes 3genes
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_phenotypes_panel.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_phenotypes_panel.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist alliance mgi phenotypes panel
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_clingen_hits.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_clingen_hits.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clingen hits
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_clingen_spgf_vs_pcd_paired.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_clingen_spgf_vs_pcd_paired.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clingen spgf vs pcd paired
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_db_access_log.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_db_access_log.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist db access log
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_db_probe_log_iter3.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_db_probe_log_iter3.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist db probe log iter3
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_CCDC40.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_CCDC40.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc CCDC40
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_CFAP43.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_CFAP43.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc CFAP43
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_DNAH1.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_DNAH1.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc DNAH1
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_DNAH5.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_DNAH5.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc DNAH5
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_constraint_summary.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_constraint_summary.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 constraint summary
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_CCDC40.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_CCDC40.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF CCDC40
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_CFAP43.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_CFAP43.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF CFAP43
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH1.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH1.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF DNAH1
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH11.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH11.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF DNAH11
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH17.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH17.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF DNAH17
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH5.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH5.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF DNAH5
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH8.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH8.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF DNAH8
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_foxj1_coexpression.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_foxj1_coexpression.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex foxj1 coexpression
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_lung_persample_tpm.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_lung_persample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex lung persample tpm
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_testis_specificity.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_testis_specificity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex testis specificity
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_v8_median_tpm_dynein.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_v8_median_tpm_dynein.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 median tpm dynein
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_v8_median_tpm_panel.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_v8_median_tpm_panel.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 median tpm panel
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_withintissue_Fallopian_Tube_coexpr.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_withintissue_Fallopian_Tube_coexpr.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex withintissue Fallopian Tube coexpr
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_withintissue_Lung_coexpr.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_withintissue_Lung_coexpr.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex withintissue Lung coexpr
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_DNAH1_full.json
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_DNAH1_full.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa DNAH1 full
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_IAD_respiratory_ciliated_nCPM.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_IAD_respiratory_ciliated_nCPM.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa IAD respiratory ciliated nCPM
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_celltype_enrichment_classified.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_celltype_enrichment_classified.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa celltype enrichment classified
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_single_cell_raw.json
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_single_cell_raw.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa single cell raw
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_single_cell_specificity.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_single_cell_specificity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa single cell specificity
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_tissue_celltype_enrichment.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_tissue_celltype_enrichment.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa tissue celltype enrichment
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_tissue_celltype_enrichment_raw.json
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_tissue_celltype_enrichment_raw.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa tissue celltype enrichment raw
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_impc_Ccdc40.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_impc_Ccdc40.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist impc Ccdc40
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_impc_Dnah1.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_impc_Dnah1.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist impc Dnah1
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_impc_Dnah5.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_impc_Dnah5.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist impc Dnah5
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_environment.json
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_environment.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist environment
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_1.png
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_2.png
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_3.png
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_4.png
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_5.png
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_6.png
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_7.png
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_logs_negative_and_failed_searches.csv
  path: openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_logs_negative_and_failed_searches.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist negative and failed searches
- filename: provenance.json
  path: openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_artifacts_IAD_pool_share_airway_vs_testis.csv
  path: openscientist_artifacts/provenance_artifacts_IAD_pool_share_airway_vs_testis.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist IAD pool share airway vs testis
- filename: provenance_artifacts_clingen.csv
  path: openscientist_artifacts/provenance_artifacts_clingen.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clingen
- filename: provenance_artifacts_clingen_clean.csv
  path: openscientist_artifacts/provenance_artifacts_clingen_clean.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clingen clean
- filename: provenance_artifacts_airway_ciliated_attributable_IAD.csv
  path: openscientist_artifacts/provenance_artifacts_airway_ciliated_attributable_IAD.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist airway ciliated attributable IAD
- filename: provenance_artifacts_alliance_mgi_Dnah1_phenotypes.csv
  path: openscientist_artifacts/provenance_artifacts_alliance_mgi_Dnah1_phenotypes.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist alliance mgi Dnah1 phenotypes
- filename: provenance_artifacts_alliance_mgi_Dnah1_phenotypes_parsed.csv
  path: openscientist_artifacts/provenance_artifacts_alliance_mgi_Dnah1_phenotypes_parsed.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist alliance mgi Dnah1 phenotypes parsed
- filename: provenance_artifacts_alliance_mgi_phenotypes_3genes.csv
  path: openscientist_artifacts/provenance_artifacts_alliance_mgi_phenotypes_3genes.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist alliance mgi phenotypes 3genes
- filename: provenance_artifacts_alliance_mgi_phenotypes_panel.csv
  path: openscientist_artifacts/provenance_artifacts_alliance_mgi_phenotypes_panel.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist alliance mgi phenotypes panel
- filename: provenance_artifacts_clingen_hits.csv
  path: openscientist_artifacts/provenance_artifacts_clingen_hits.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clingen hits
- filename: provenance_artifacts_clingen_spgf_vs_pcd_paired.csv
  path: openscientist_artifacts/provenance_artifacts_clingen_spgf_vs_pcd_paired.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clingen spgf vs pcd paired
- filename: provenance_artifacts_db_access_log.csv
  path: openscientist_artifacts/provenance_artifacts_db_access_log.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist db access log
- filename: provenance_artifacts_db_probe_log_iter3.csv
  path: openscientist_artifacts/provenance_artifacts_db_probe_log_iter3.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist db probe log iter3
- filename: provenance_artifacts_gencc_CCDC40.csv
  path: openscientist_artifacts/provenance_artifacts_gencc_CCDC40.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc CCDC40
- filename: provenance_artifacts_gencc_CFAP43.csv
  path: openscientist_artifacts/provenance_artifacts_gencc_CFAP43.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc CFAP43
- filename: provenance_artifacts_gencc_DNAH1.csv
  path: openscientist_artifacts/provenance_artifacts_gencc_DNAH1.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc DNAH1
- filename: provenance_artifacts_gencc_DNAH5.csv
  path: openscientist_artifacts/provenance_artifacts_gencc_DNAH5.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc DNAH5
- filename: provenance_artifacts_gnomad_r4_constraint_summary.csv
  path: openscientist_artifacts/provenance_artifacts_gnomad_r4_constraint_summary.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 constraint summary
- filename: provenance_artifacts_gnomad_r4_pLoF_CCDC40.csv
  path: openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_CCDC40.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF CCDC40
- filename: provenance_artifacts_gnomad_r4_pLoF_CFAP43.csv
  path: openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_CFAP43.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF CFAP43
- filename: provenance_artifacts_gnomad_r4_pLoF_DNAH1.csv
  path: openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_DNAH1.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF DNAH1
- filename: provenance_artifacts_gnomad_r4_pLoF_DNAH11.csv
  path: openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_DNAH11.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF DNAH11
- filename: provenance_artifacts_gnomad_r4_pLoF_DNAH17.csv
  path: openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_DNAH17.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF DNAH17
- filename: provenance_artifacts_gnomad_r4_pLoF_DNAH5.csv
  path: openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_DNAH5.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF DNAH5
- filename: provenance_artifacts_gnomad_r4_pLoF_DNAH8.csv
  path: openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_DNAH8.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad r4 pLoF DNAH8
- filename: provenance_artifacts_gtex_foxj1_coexpression.csv
  path: openscientist_artifacts/provenance_artifacts_gtex_foxj1_coexpression.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex foxj1 coexpression
- filename: provenance_artifacts_gtex_lung_persample_tpm.csv
  path: openscientist_artifacts/provenance_artifacts_gtex_lung_persample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex lung persample tpm
- filename: provenance_artifacts_gtex_testis_specificity.csv
  path: openscientist_artifacts/provenance_artifacts_gtex_testis_specificity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex testis specificity
- filename: provenance_artifacts_gtex_v8_median_tpm_dynein.csv
  path: openscientist_artifacts/provenance_artifacts_gtex_v8_median_tpm_dynein.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 median tpm dynein
- filename: provenance_artifacts_gtex_v8_median_tpm_panel.csv
  path: openscientist_artifacts/provenance_artifacts_gtex_v8_median_tpm_panel.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 median tpm panel
- filename: provenance_artifacts_gtex_withintissue_Fallopian_Tube_coexpr.csv
  path: openscientist_artifacts/provenance_artifacts_gtex_withintissue_Fallopian_Tube_coexpr.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex withintissue Fallopian Tube coexpr
- filename: provenance_artifacts_gtex_withintissue_Lung_coexpr.csv
  path: openscientist_artifacts/provenance_artifacts_gtex_withintissue_Lung_coexpr.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex withintissue Lung coexpr
- filename: provenance_artifacts_hpa_DNAH1_full.json
  path: openscientist_artifacts/provenance_artifacts_hpa_DNAH1_full.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa DNAH1 full
- filename: provenance_artifacts_hpa_IAD_respiratory_ciliated_nCPM.csv
  path: openscientist_artifacts/provenance_artifacts_hpa_IAD_respiratory_ciliated_nCPM.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa IAD respiratory ciliated nCPM
- filename: provenance_artifacts_hpa_celltype_enrichment_classified.csv
  path: openscientist_artifacts/provenance_artifacts_hpa_celltype_enrichment_classified.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa celltype enrichment classified
- filename: provenance_artifacts_hpa_single_cell_raw.json
  path: openscientist_artifacts/provenance_artifacts_hpa_single_cell_raw.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa single cell raw
- filename: provenance_artifacts_hpa_single_cell_specificity.csv
  path: openscientist_artifacts/provenance_artifacts_hpa_single_cell_specificity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa single cell specificity
- filename: provenance_artifacts_hpa_tissue_celltype_enrichment.csv
  path: openscientist_artifacts/provenance_artifacts_hpa_tissue_celltype_enrichment.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa tissue celltype enrichment
- filename: provenance_artifacts_hpa_tissue_celltype_enrichment_raw.json
  path: openscientist_artifacts/provenance_artifacts_hpa_tissue_celltype_enrichment_raw.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa tissue celltype enrichment raw
- filename: provenance_artifacts_impc_Ccdc40.csv
  path: openscientist_artifacts/provenance_artifacts_impc_Ccdc40.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist impc Ccdc40
- filename: provenance_artifacts_impc_Dnah1.csv
  path: openscientist_artifacts/provenance_artifacts_impc_Dnah1.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist impc Dnah1
- filename: provenance_artifacts_impc_Dnah5.csv
  path: openscientist_artifacts/provenance_artifacts_impc_Dnah5.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist impc Dnah5
- filename: provenance_plot_1.json
  path: openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Mechanistic Hypothesis Search

You are evaluating a specific disease mechanism hypothesis for the Disorder
Mechanisms Knowledge Base. This is not a general disease overview. Use the
hypothesis YAML below as the seed claim, then search for evidence that supports,
refutes, qualifies, or competes with this hypothesis.

## Target Disease
- **Disease Name:** Spermatogenic Failure 18
- **Category:** Mendelian

## Target Hypothesis
- **Hypothesis ID:** flagellum_specific_dynein_requirement
- **Hypothesis Label:** DNAH1 is required by the sperm flagellum but largely dispensable in motile cilia, which is why SPGF18 is not primary ciliary dyskinesia
- **Status in KB:** EMERGING

## Seed Hypothesis YAML

```yaml
hypothesis_group_id: flagellum_specific_dynein_requirement
hypothesis_label: DNAH1 is required by the sperm flagellum but largely dispensable in motile cilia, which
  is why SPGF18 is not primary ciliary dyskinesia
status: EMERGING
description: |-
  DNAH1 encodes an axonemal dynein heavy chain and is expressed in ciliated cells beyond the testis, so biallelic loss would be expected to produce primary ciliary dyskinesia - chronic sinopulmonary disease, otitis media, possible situs inversus. It does not. In the original 20-subject cohort, infertility was the only PCD feature observed. The proposed explanation is that DNAH1's contribution to the motile cilium is redundant, covered by other inner-arm dynein heavy chains, while the sperm flagellum has no such redundancy.
  The evidence is an absence of reported respiratory disease rather than a systematic ciliary assessment, and the cohorts are small, so this is recorded as EMERGING. Distinguishing genuine tissue-specific redundancy from mild or unascertained ciliary disease would require nasal nitric oxide measurement or ciliary beat analysis in genotyped men, which no published study reports.
  There is also direct counter-evidence. Two sisters with clinically diagnosed PCD carry a homozygous DNAH1 missense variant segregating completely with the phenotype, and OMIM recognises a separate DNAH1 ciliary dyskinesia entity (CILD37) on that basis. That does not overturn the tissue-specific-redundancy reading - the alleles differ and the SPGF18 cohorts genuinely lack ciliary disease - but it does mean the redundancy cannot be a property of losing DNAH1 as such, and that a DNAH1 finding cannot be used to rule ciliary disease out.
evidence:
- reference: PMID:24360805
  reference_title: Mutations in DNAH1, which encodes an inner arm heavy chain dynein, lead to male infertility
    from multiple morphological abnormalities of the sperm flagella.
  supports: SUPPORT
  evidence_source: HUMAN_CLINICAL
  snippet: Although DNAH1 is also expressed in other ciliated cells, infertility was the only symptom
    of primary ciliary dyskinesia observed in affected subjects, suggesting that DNAH1 function in cilium
    is not as critical as in sperm flagellum.
  explanation: The authors' own statement of both the observation and the proposed tissue-specific-redundancy
    explanation.
- reference: PMID:25927852
  reference_title: Variation in DNAH1 may contribute to primary ciliary dyskinesia.
  supports: REFUTE
  evidence_source: HUMAN_CLINICAL
  snippet: A novel homozygous missense aberration (p.Lys1154Gln) was identified in both sisters in the
    DNAH1 gene that segregated completely with the disease phenotype.
  explanation: Direct counter-evidence. A homozygous DNAH1 variant segregating with clinically diagnosed
    PCD means ciliary dysfunction from DNAH1 variation is possible, so redundancy cannot be a property
    of DNAH1 loss as such.
- reference: PMID:25927852
  reference_title: Variation in DNAH1 may contribute to primary ciliary dyskinesia.
  supports: REFUTE
  evidence_source: HUMAN_CLINICAL
  snippet: Molecular variation in DNAH1 may play a role in PCD and its potential contribution should be
    considered in patients where all known genes are excluded.
  explanation: The authors' own conclusion that DNAH1 should be considered in PCD, which is incompatible
    with treating a DNAH1 finding as excluding ciliary disease.
```

## Research Objective

Build a focused hypothesis-search report that answers:

1. What is the strongest direct evidence for this hypothesis?
2. What evidence argues against it, fails to reproduce it, or limits its scope?
3. Which claims are established, emerging, speculative, or contradicted?
4. Which patient subtypes, stages, tissues, cell types, molecular pathways, or
   biomarkers does the hypothesis best explain?
5. Which alternative or competing mechanistic hypotheses explain the same disease
   features better or more parsimoniously?
6. What are the explicit knowledge gaps: missing causal steps, unconfirmed edges,
   contradictory evidence, unknown source-to-target links, or source/data absences?
7. What experiments, cohorts, assays, datasets, or trials would most directly
   distinguish this hypothesis from alternatives?

Use primary literature whenever possible. Prefer PMID citations and include DOI
citations when no PMID is available. Treat reviews as orientation unless they
contain directly relevant synthesized evidence that should be clearly labeled as
review-level support.

When dataset or scientific-tool access is available, use it for questions that
can be tested computationally rather than limiting the run to literature search.
Preflight the required data lake, databases, packages, credentials, and tools
before claiming that an analysis can run. Never silently fall back from a failed
dataset/tool analysis to literature synthesis or model knowledge: report the
failure, the fallback, and the resulting limitation explicitly. A proposed
analysis must never be described as performed.

## Required Output

### Executive Judgment

Give a concise verdict on the hypothesis as of the current literature:
supported, partially supported, unresolved, weakly supported, or refuted. Explain
the reasoning and the most important caveats.

### Evidence Matrix

Create a table with one row per important evidence item:

- Citation (PMID preferred)
- Evidence type (human clinical, model organism, in vitro, computational, review)
- Supports / refutes / qualifies / competing
- Mechanistic claim tested
- Key finding
- Disease subtype or context
- Confidence and limitations

### Data and Tool Use

Inventory every dataset, database, API, supplementary file, or local input
material to the report. For each, state:

- stable accession or URI, repository/source, version or snapshot, and retrieval
  date where known;
- whether it was only cited/proposed, actually accessed, searched with no usable
  result, or could not be verified;
- the exact query, filters, cohort, sample subset, organism, tissue, assay, and
  comparison used where applicable;
- whether the accession resolved and whether its subject matter is genuinely
  relevant to this disease and hypothesis.

For accessed sources and negative searches, save a sanitized query response,
input manifest, or search log in the provider artifact bundle; prose alone does
not establish access or a negative result.

Inventory each attempted analysis separately. Trace input -> method -> output,
including software/model versions, material parameters, code or workflow,
environment, random seeds where relevant, output files, and limitations. Label
the execution outcome as succeeded, partial, failed, skipped, or reported-only.
Do not count a prose assertion without inspectable execution evidence as a
successful analysis.

### Mechanistic Causal Chain

Describe the causal chain implied by the hypothesis from upstream trigger to
clinical manifestation. Identify where the literature is strong, where the links
are inferred, and where there are missing causal steps.

### Knowledge Gaps

Identify explicit known unknowns surfaced by the search. Treat absence of
evidence as a curation-relevant finding only when the search actually checked for
it. Include:

- Unknown or weakly supported causal steps in the hypothesis
- Unconfirmed causal graph edges that need direct perturbation or longitudinal
  evidence
- Conflicting evidence, failed replications, or incompatible subtype-specific
  findings
- Unknown mechanism of action for relevant treatments, biomarkers, or
  interventions tied to this hypothesis
- Source-level or dataset-level absences, such as no relevant GenCC, ClinGen,
  trial, omics, or cohort evidence found as of the search date

For each gap, state the scope, why it matters, what was checked, and what
evidence or experiment would resolve it. A negative database search must include
the database/version, query, filters, and search date; otherwise label it
unverified rather than claiming absence.

### Alternative Models

List competing or complementary hypotheses. For each, explain whether it is an
alternative to the seed hypothesis, a downstream consequence, an upstream cause,
or a parallel mechanism.

### Discriminating Tests

Recommend concrete studies or assays that would most efficiently test this
hypothesis against alternatives. Include patient stratification, biomarkers,
sample type, model system, perturbation, and expected result where applicable.

### Curation Leads

Provide candidate updates for the KB, but label these as leads requiring curator
verification. Include:

- candidate evidence references and exact abstract snippets to verify
- candidate pathophysiology nodes or edges
- candidate ontology terms for cell types and biological processes
- candidate subtype restrictions or status changes
- candidate `knowledge_gaps` or discussion prompts for unresolved causal claims,
  conflicting evidence, or explicit source/data absences

If the provider supports artifacts, produce a provider artifact bundle containing
canonical `MANIFEST.yaml` (schema version, status/fallback flags, checksummed
inputs/outputs, and replay verification), code/query/configuration, an
environment or package-version record,
sanitized execution logs, and small derived tables/figures needed to inspect the
result beneath `kb/hypotheses/Spermatogenic_Failure_18/flagellum_specific_dynein_requirement/openscientist_artifacts`. Do not create an empty bundle when no data
source was accessed and no analysis ran. Give each artifact a stable relative
path and connect computed claims to their input, method, and output artifacts.
Do not bundle large recoverable raw
downloads, a provider data lake, controlled/patient-level data, credentials, or
signed URLs; record their stable external identifiers, versions, and checksums
instead. State explicitly when an expected artifact is external, local-only,
missing, or was not produced.


## Output

# Flagellum-specific dynein requirement in SPGF18: hypothesis search report

**Hypothesis ID:** `flagellum_specific_dynein_requirement`
**Hypothesis label:** DNAH1 is required by the sperm flagellum but largely dispensable in motile cilia, which is why SPGF18 is not primary ciliary dyskinesia
**Target disease:** Spermatogenic Failure 18 (MONDO:0054615), Mendelian
**Gene:** DNAH1 (HGNC:2940, ENSG00000114841, OMIM 603332, MGI:107714)
**Status in KB at entry:** EMERGING
**Report date:** 2026-12-05
**Iterations completed:** 5 | **Findings recorded:** 12 | **Papers reviewed:** 43 | **Analyses executed:** 10
**Artifact bundle:** `kb/hypotheses/Spermatogenic_Failure_18/flagellum_specific_dynein_requirement/openscientist_artifacts` (51 files, `sha256sum -c` passing)

---

## Summary

The hypothesis is **partially supported**, and it needs two corrections to its wording before it can be promoted. The phenomenon it describes is real and now rests on evidence independent of the original 20-subject cohort that generated it. All 12 curated mouse `Dnah1` phenotype annotations in the Alliance of Genome Resources are sperm and flagellum terms, including absent sperm flagellum, immotile sperm and male infertility, with zero ciliary, respiratory, hydrocephalus or laterality terms (source PMID:32619401). ClinGen, curating the same human gene against the full published literature, reaches **Definitive** for spermatogenic failure 18 under SOP8 and **Limited** for primary ciliary dyskinesia under SOP11. The asymmetry therefore survives formal, blinded evidence grading and is not an artifact of one small cohort's reporting habits.

The first correction is that the hypothesis must be a **dose claim rather than an absence claim**. DNAH1 is genuinely built into the airway cilium. Its transcript tracks FOXJ1, the master motile-ciliogenesis transcription factor, across 578 GTEx v8 lung donors at Spearman rho = 0.586 (p = 1e-53), against a DNAI1 positive control at 0.897 and housekeeping negative controls near zero, and DNAH1 protein is detectable in human respiratory ciliary axonemes by immunofluorescence ([PMID: 39056782](https://pubmed.ncbi.nlm.nih.gov/39056782/)). What separates the two compartments is quantity. In Human Protein Atlas single-cell data, DNAH1 supplies 104.1 nCPM to respiratory ciliated cells, which is below all five inner-arm dynein heavy chain paralogs by 2.3-fold to 26.4-fold and amounts to **1.9% of the six-gene inner-arm pool**. In bulk testis DNAH1 holds the largest single share of that same pool at 34.9%, and it is enriched in early and late spermatids. Removing DNAH1 withdraws a minor fraction of ciliary inner-arm capacity and a dominant fraction of flagellar capacity.

The second correction is that the asymmetry is **class-level, not DNAH1-specific**. Of 3,741 ClinGen gene-disease assertions, six genes carry both a spermatogenic-failure and a ciliary-dyskinesia curation, and in 6 of 6 the spermatogenic-failure classification is strictly stronger (Wilcoxon signed-rank one-sided W = 21.0, p = 0.0156; mean ordinal strength 3.83 versus 1.50). That pattern implicates ascertainment bias in infertility cohorts, where sperm phenotyping is systematic and respiratory phenotyping is not, alongside genuine biology. Two literature findings supply the mechanism the seed YAML asserted without grounding: DNAH5 loss abolishes outer dynein arms in respiratory cilia while sperm tails from the same patient show normal outer-arm heavy chain distribution ([PMID: 15750039](https://pubmed.ncbi.nlm.nih.gov/15750039/)), and cryo-ET of the 96 nm repeat shows sperm doublets are the most specialized mammalian axoneme while epithelial cilia differ only slightly across oviduct, brain and airway ([PMID: 39743588](https://pubmed.ncbi.nlm.nih.gov/39743588/)). The sperm and cilium dynein split runs in both directions and reflects two separately assembled axonemes.

Two things limit the verdict. The counter-evidence base is broader than the seed YAML states: DNAH1 appears in at least five independent PCD cohorts across four countries, including 4 of 51 genotyped patients in a 75-patient Chinese pediatric cohort where it was the fourth most mutated gene ([PMID: 33577779](https://pubmed.ncbi.nlm.nih.gov/33577779/)). All of that counter-evidence is uniformly weak, consisting of whole-exome gene-list entries with no genotype-specific ciliary functional confirmation, and the one study that applied transmission electron microscopy to DNAH1 variant carriers found normal ciliary ultrastructure ([PMID: 37998386](https://pubmed.ncbi.nlm.nih.gov/37998386/)). The weakest causal step in the chain is untouched by any analysis performed here: whether a paralog present at 26-fold higher transcript level can occupy DNAH1's position in the sperm or ciliary 96 nm repeat. Transcript share does not establish positional substitutability, and nothing in this run claims otherwise.

---

## Executive judgment

<i class="fa-solid fa-scale-balanced"></i> **Verdict: partially supported, with restatement required.**

| Component of the seed claim | Verdict | Basis |
|---|---|---|
| DNAH1 is required by the sperm flagellum | <i class="fa-solid fa-circle-check"></i> Established | ClinGen Definitive (SOP8); 12/12 mouse phenotype terms are flagellar; multiple independent human MMAF cohorts |
| SPGF18 cohorts lack diagnosable PCD | <i class="fa-solid fa-circle-check"></i> Established, with ascertainment caveat | [PMID: 24360805](https://pubmed.ncbi.nlm.nih.gov/24360805/); ClinGen Limited for PCD; IMPC `Dnah1` knockouts viable with no respiratory or laterality call |
| DNAH1 is absent from, or not built into, motile cilia | <i class="fa-solid fa-circle-xmark"></i> Contradicted | FOXJ1 rho = 0.586 across 578 lung donors; HPA enrichment in respiratory ciliated cells; axonemal DNAH1 protein detected ([PMID: 39056782](https://pubmed.ncbi.nlm.nih.gov/39056782/)) |
| DNAH1's ciliary contribution is redundant, covered by paralogs | <i class="fa-solid fa-circle-check"></i> Supported at transcript level, untested at protein and structural level | 1.9% of the six-gene inner-arm pool; four paralogs co-expressed at rho 0.88 to 0.90 with FOXJ1 |
| The asymmetry is a property of DNAH1 | <i class="fa-solid fa-circle-xmark"></i> Contradicted | 6/6 paired axonemal genes show the same direction (p = 0.0156) |
| A DNAH1 finding excludes ciliary disease | <i class="fa-solid fa-circle-xmark"></i> Contradicted | [PMID: 25927852](https://pubmed.ncbi.nlm.nih.gov/25927852/) homozygous p.Lys1154Gln segregating with clinical PCD; five further PCD cohorts list DNAH1 |

**Recommended restatement for the KB:** *DNAH1 supplies a dominant share of the inner-arm dynein heavy chain complement of the sperm flagellum and a minor share of that of the motile cilium, so biallelic truncating loss destroys the flagellar axoneme while leaving ciliary function within or near the normal range. This is one instance of a class-level pattern shared by inner-arm dynein and MMAF-associated genes, and part of the observed asymmetry is ascertainment.*

**Recommended status change:** EMERGING → SUPPORTED-WITH-RESTATEMENT, restricted to **biallelic truncating alleles**. The refuting PCD family carries a missense (p.Lys1154Gln), so the allele classes are not interchangeable and the restriction is load-bearing.

**Most important caveats.** The seed YAML's own stated gap is still open after 13 targeted PubMed queries: no study reports nasal nitric oxide in DNAH1-genotyped men. One 2026 study now supplies a ciliary beat measurement in biallelic DNAH1 carriers (n = 2), which the YAML said did not exist. The positional-substitutability step remains untested by any assay. The six-gene ClinGen paired comparison is small, and curation strength partly tracks publication volume rather than biology.

---

## Key findings

### <i class="fa-solid fa-dna"></i> F1. DNAH1 is part of the airway ciliated-cell transcriptional program but is its most weakly cilia-coupled inner-arm dynein

Using per-donor TPM from GTEx v8 lung (n = 578 donors), DNAH1 expression covaries with FOXJ1 at Spearman rho = 0.586 (p = 1e-53). The assay is calibrated: the positive control DNAI1 gives rho = 0.897 (p = 9.9e-207), while ACTB gives 0.020 (p = 0.64), SFTPC 0.010 (p = 0.80), PTPRC -0.135 and TBP 0.102. DNAH1 is the lowest of six inner-arm dynein heavy chains tested, with DNAH2 at 0.896, DNAH12 0.891, DNAH6 0.890, DNAH7 0.875 and DNALI1 0.788. Measured against DNAI1 instead of FOXJ1, DNAH1 gives 0.714 against 0.912 to 0.968 for DNAH2, DNAH6, DNAH7 and DNAH12.

A second pattern in the same data explains why. Median lung TPM is 10.58 for DNAH1 against 0.56 to 0.90 for its four paralogs, so DNAH1 is 12-fold to 19-fold more abundant in bulk lung while explaining far less variance in ciliated-cell content. DNAH1 is also present at 4.69 TPM in whole blood, 4.73 in liver and 7.60 in brain cortex, compared with under 0.05 for the sperm-specific DNAH8. Most DNAH1 lung mRNA comes from non-ciliated cells. Across 54 GTEx tissues with testis excluded, DNAH1's correlation with FOXJ1 is rho = -0.042 (p = 0.76), against a mean of 0.541 for the six other inner-arm heavy chains and 0.529 for 13 canonical PCD genes (PCD genes against housekeeping genes, Mann-Whitney U = 39, p = 0.0018). A fallopian tube replication (n = 9 donors, underpowered) reproduced the rank ordering with DNAH1 at 0.933 against 0.95 to 1.00 for the paralogs.

{{figure:plot_1.png|caption=Within-lung per-donor covariation of DNAH1 and its inner-arm dynein paralogs with ciliated-cell markers across 578 GTEx v8 donors. DNAH1 tracks FOXJ1 at rho = 0.586, well above the housekeeping negative controls and well below both the DNAI1 positive control (0.897) and all four paralogs (0.875 to 0.896).}}

This refines the seed hypothesis rather than confirming it as written. The statement "DNAH1 function in cilium is not as critical as in sperm flagellum" cannot be explained by DNAH1 being absent from motile cilia, because the transcript covaries with ciliated-cell content and the protein is detectable in respiratory ciliary axonemes. Immunofluorescence in 51 CCDC39/CCDC40 patients found that "the IDA heavy chains DNAH1, DNAH6, and DNAH7 are conspicuously absent within the respiratory ciliary axonemes" in those patients, which requires DNAH1 to be a normal constituent in controls ([PMID: 39056782](https://pubmed.ncbi.nlm.nih.gov/39056782/)). What the data do support is the redundancy clause: four paralogous heavy chains are co-expressed in the same cells with near-perfect coupling to the ciliary program, so an axoneme missing DNAH1 retains a full alternative complement.

### <i class="fa-solid fa-chart-column"></i> F2. Expert curation reproduces the asymmetry and generalizes it to six genes

ClinGen's gene-disease validity table (3,741 assertions over 3,088 genes, retrieved 2026-12-05) grades **DNAH1 - spermatogenic failure 18** (MONDO:0054615, autosomal recessive, SOP8) as **DEFINITIVE** and **DNAH1 - primary ciliary dyskinesia** (MONDO:0016575, autosomal recessive, SOP11) as **LIMITED**. The GenCC submissions export (31,856 submissions, same retrieval date) returns 8 DNAH1 submissions: ClinGen Definitive and Limited as above, Invitae-Labcorp Strong for SPGF18 and Strong for CILD37, PanelApp Australia Strong for SPGF18 and Moderate for PCD7, Orphanet Supportive for both. Comparators behave as expected: DNAH5 has 6 submissions, all Definitive or Strong for PCD3 and none for spermatogenic failure; CCDC40 has 7, all Definitive or Strong for PCD15.

The generalization test was the more informative half. Of 3,741 assertions, 15 are spermatogenic failure and 63 are ciliary dyskinesia, and six genes carry both. In all six the spermatogenic-failure classification is strictly stronger.

| Gene | Spermatogenic failure | Ciliary dyskinesia |
|---|---|---|
| CFAP43 | Definitive | Limited |
| DNAH1 | Definitive | Limited |
| DNAH8 | Strong | Disputed |
| DNAH6 | Strong | Disputed |
| DNAH10 | Moderate | Limited |
| AK7 | Limited | Disputed |

Mean ordinal strength on a 0-5 scale is 3.83 against 1.50; Wilcoxon signed-rank one-sided W = 21.0, p = 0.0156; zero genes show the reverse.

{{figure:plot_2.png|caption=ClinGen paired comparison asking whether the DNAH1 SPGF-definitive versus PCD-limited asymmetry is a general property of axonemal genes. All six genes carrying both curations are graded stronger for spermatogenic failure (Wilcoxon one-sided p = 0.0156).}}

This is the strongest independent support the hypothesis has, because it comes from expert review of the full primary literature rather than from any single cohort. ClinGen saw the same DNAH1-PCD evidence the seed YAML cites and judged it Limited. The generalization changes the hypothesis's scope: the better-supported statement is that loss of an individual inner-arm dynein heavy chain or inner-arm assembly factor destroys the sperm flagellum while failing to produce diagnosable ciliary disease, and DNAH1 is one instance of that rule. The honest counterweight is that MMAF genes are discovered in infertility cohorts where respiratory phenotyping is not routine, so some of the 6-of-6 pattern is ascertainment.

### <i class="fa-solid fa-chart-column"></i> F3. DNAH1 supplies 1.9% of the inner-arm dynein heavy chain pool in respiratory ciliated cells, the lowest of any paralog

Two analyses addressed dose, and the second corrected the first. Bulk GTEx lung deconvolution regressed each inner-arm heavy chain's TPM on FOXJ1 TPM, treating FOXJ1 as a linear index of ciliated-cell fraction. The non-ciliary intercept for DNAH1 was 9.59 TPM against 0.21 to 0.30 for DNAH2, DNAH3, DNAH6, DNAH7, DNAH10 and DNAH12. Only 48.7% of DNAH1's bulk lung signal was attributable to ciliated cells, against 93.4% to 101.1% for all six paralogs, and model fit was lowest for DNAH1 (r² = 0.557 against 0.671 to 0.898). That analysis put DNAH1 at 18.4% of the airway inner-arm pool against 34.9% in bulk testis, a 1.9-fold shift.

Single-cell data superseded the bulk estimate. Human Protein Atlas per-gene JSON for 16 resolving genes gives, in respiratory ciliated cells: DNAH1 104.1 nCPM, DNAH10 234.3, DNAH2 262.9, DNAH3 927.4, DNAH6 1172.2, DNAH12 2749.9. DNAH1 is below every paralog by 2.3-fold to 26.4-fold and holds **1.9%** of the summed six-gene pool. Ependymal cells give the same ordering (DNAH1 109.3, 2.6% of pool). For scale in the same cell type, DNAH5 is at 2011.0, DNAH11 1752.3, CFAP43 1210.1, DNALI1 461.3 and FOXJ1 284.5. The bulk figure was inflated by DNAH1's large non-ciliary baseline. Once that compartment is removed by single-cell measurement, DNAH1 is a minor component of the ciliary inner-arm complement.

{{figure:plot_3.png|caption=DNAH1 contributes the lowest inner-arm dynein heavy chain dose of any paralog in human respiratory ciliated cells (Human Protein Atlas single-cell nCPM), shown alongside the IMPC knockout phenotype contrast between Dnah1 and Dnah5.}}

The mechanistic reading is that in the airway ciliated cell DNAH1 is one of six comparable inner-arm heavy chains and the smallest contributor, so removing it leaves roughly 98% of the inner-arm heavy chain transcript pool intact. In bulk testis the same gene becomes the dominant member at 34.9%, outweighing the next largest by 2.3-fold, so removing it withdraws a third of the pool with no equivalently abundant substitute. A tissue-restricted phenotype follows from relative dose without invoking any tissue-restricted expression.

### <i class="fa-solid fa-dna"></i> F4. DNAH1 is the only gene of 16 whose cell-type enrichment is confined to respiratory ciliated cells plus spermatids

The HPA field "RNA tissue cell type enrichment" gives DNAH1 exactly three terms: *Lung - Respiratory ciliated cells*, *Testis - Early spermatids*, *Testis - Late spermatids*. No other cell type appears. Four of 16 genes are enriched in both respiratory ciliated cells and late spermatids (DNAH1, DNAH6, DNALI1, FOXJ1), and DNAH1 is the only one with zero additional enriched cell types: DNAH6 also lists hepatocytes, DNALI1 adds breast, salivary and prostate, FOXJ1 adds pituitary, skin and thyroid. Among the inner-arm heavy chains, DNAH2, DNAH10 and DNAH12 are early-spermatid-only. DNAH8 is enriched in early spermatids and spleen endothelium with no ciliated-cell term, CFAP43 in spermatocytes and minor salivary gland with no ciliated-cell term, and DNAH3 and DNAH11 carry no spermatid term.

{{figure:plot_4.png|caption=Human Protein Atlas cell-type enrichment classified across 16 axonemal genes, with Alliance/MGI Dnah1 phenotype annotations parsed in the same analysis. DNAH1 alone has an enrichment profile restricted to respiratory ciliated cells plus early and late spermatids.}}

This finding corrects an earlier one of mine. In the single-cell dose analysis I recorded that HPA gives DNAH1 "no germ-cell enhancement". That statement came from the field "RNA single cell type specific nCPM", which reports a cross-tissue specificity call and listed only ependymal and respiratory ciliated cells. The tissue-resolved enrichment field shows DNAH1 is enriched in early and late spermatids. The 1.9% pool-share number stands, because it came from a different field and a different comparison, but the "no germ-cell enhancement" claim was wrong and is retracted here. The corrected picture fits the hypothesis better: DNAH1 is a dedicated motile-axoneme gene expressed in both compartments that matter, which is the premise the redundancy reading requires, and late-spermatid enrichment places it at the stage when the flagellar axoneme is assembled.

### <i class="fa-solid fa-circle-check"></i> F5. All 12 curated mouse Dnah1 phenotype annotations are sperm and flagellum terms, with no ciliary annotation

The Alliance of Genome Resources REST API (`/api/gene/MGI:107714/phenotypes`, retrieved 2026-12-05) returns 12 annotations for mouse `Dnah1`, every one in the sperm and fertility domain: abnormal outer dense fiber morphology, abnormal sperm axoneme morphology, abnormal sperm fibrous sheath morphology, abnormal sperm flagellum morphology, abnormal spermatogenesis, absent sperm flagellum, coiled sperm flagellum, disorganized sperm mitochondrial sheath, immotile sperm, kinked sperm flagellum, male infertility, short sperm flagellum. A regex screen for cilia, ciliary, respiratory, lung, trachea, sinus, otitis, hydrocephalus, situs, laterality, heterotaxy and mucus returns zero hits. Every annotation traces to a single source, PMID:32619401.

{{figure:plot_5.png|caption=Alliance/MGI curated phenotype annotations for Dnah1, Dnah5 and Ccdc40 classified into sperm and respiratory domains. The Dnah5 and Ccdc40 columns are placeholders: the Alliance search endpoint did not resolve their MGI identifiers, so only the Dnah1 column carries retrieved data.}}

{{figure:plot_6.png|caption=Curated mouse phenotype annotations for Dnah1 against PCD comparator genes, classified into sperm and ciliary domains with their supporting PMIDs. All 12 Dnah1 terms are flagellar and all derive from PMID:32619401.}}

This is the most direct evidence generated in the run, and it comes from targeted-allele mouse genetics rather than expression correlation. Loss of `Dnah1` in mouse reproduces the human MMAF phenotype term for term, including absent, short, coiled and kinked flagella and immotile sperm, in a system where allele and genetic background are controlled and the null is complete. The same dissociation the SPGF18 cohorts show appears without any human ascertainment pressure, which bounds how much of the effect ascertainment bias can explain.

Three limits apply. All 12 terms come from one publication, so this is a single study and not an independent replication, and three PubMed query attempts failed to retrieve that paper's abstract, so the annotations are verified but the paper's own text is not quoted anywhere in this report. MGI annotation is positive-report driven, so an absent ciliary term means no author reported one, which is weaker than a measured normal result. My attempt to retrieve matched comparator genes failed: the Alliance search endpoint returned no MGI identifier for Dnah5, Dnah11, Ccdc40, Dnah8, Cfap43 or Dnah6, so the comparator rows in `alliance_mgi_phenotypes_panel.csv` are placeholders and must not be read as phenotype counts. The cross-gene contrast rests on IMPC, not Alliance.

### <i class="fa-solid fa-circle-check"></i> F6. IMPC Dnah1 knockouts are viable with no respiratory, laterality or lethality call, while Dnah5 knockouts are preweaning lethal

The IMPC solr genotype-phenotype endpoint (retrieved 2026-12-05) returns 12 significant calls for `Dnah1`, every one in the homeostasis and metabolism domain (abnormal or decreased circulating alkaline phosphatase, calcium, total protein, serum albumin) or the integument domain (abnormal coat appearance, abnormal skin coloration). No call appears in the respiratory, craniofacial, otitis, situs or laterality, hydrocephalus or reproductive domains. `Dnah5` returns 9 significant calls including preweaning lethality with complete penetrance in homozygous males, the expected consequence of severe mouse PCD with hydrocephalus. `Ccdc40` returns 3 calls including male infertility.

The contrast runs in the direction the hypothesis predicts. Its force is limited by pipeline sensitivity: the IMPC adult pipeline does not assay mucociliary clearance, ciliary beat frequency or sperm morphology as standard, and `Dnah11`, `Dnah8`, `Dnah6` and `Cfap43` each returned zero significant calls on the same query despite known ciliary and spermatogenic phenotypes. Absence of a respiratory call is weak evidence of absence, and the absence of a `Dnah1` fertility call is uninformative for the same reason. The `Dnah1` clinical-chemistry and coat calls are of a kind frequently seen as background in IMPC lines and were not followed up.

### <i class="fa-solid fa-circle-xmark"></i> F7. gnomAD constraint and homozygote counts do not discriminate DNAH1 from validated PCD genes

This test was designed to be informative and was not. The reasoning was that if DNAH1 loss causes no ciliary disease, biallelic DNAH1 pLoF individuals should accumulate in a population database not ascertained for PCD, while a true PCD gene should show none. From gnomAD v4.1 (GRCh38, dataset `gnomad_r4`, retrieved 2026-12-05): DNAH1 has pLI approximately 0 (2.7e-70), LOEUF 0.740, observed/expected LoF 0.675 (327 observed against 484.3 expected), 1,014 distinct pLoF variants, total pLoF allele count 6,693, and **3 unflagged pLoF homozygotes**, two of them from one recurrent stop_gained (3-52361686-G-T, allele count 108). DNAH5, a ClinGen Definitive PCD gene, has LOEUF 0.782 and **1** unflagged pLoF homozygote. The difference between 3 and 1 in roughly 807,000 individuals carries no discriminating power. CFAP43 gives LOEUF 0.809 and 1 homozygote; DNAH17 gives 0.843 and 3.

What the data do establish is narrower: DNAH1 is not loss-of-function constrained, so heterozygous truncation has no detectable fitness cost, and biallelic DNAH1 pLoF is compatible with surviving to adult recruitment into a population cohort. Neither observation separates the flagellum-specific reading from the alternative that DNAH1-related ciliary disease is real but mild. A methodological lead surfaced here: the gnomAD homozygote field is unusable without filtering on LoF curation flags. DNAH11 reports 181,835 homozygotes from one common stop_gained (7-21543345-G-T, allele count 745,869), and CCDC40 reports 126,642 of which all but 1 carry `lc_lof` or `lof_flag`. Both were excluded on inspection.

### <i class="fa-solid fa-scale-balanced"></i> F8. DNAH1 recurs in PCD cohorts, but always as a gene-list entry without ciliary functional confirmation

PubMed searches on "DNAH1 primary ciliary dyskinesia" (19 records, retrieved 2026-12-05) identify at least five independent PCD cohorts reporting DNAH1 variants beyond the index CILD37 sisters. In a 75-patient Chinese pediatric PCD cohort with 51 genotyped, DNAH1 was the fourth most frequently mutated gene at 4/51 (7.8%), after DNAH11 (15/51), DNAH5 (9/51) and CCDC39 (5/51), and three of six patients whose first presentation was post-infectious bronchiolitis obliterans carried DNAH1 mutations ([PMID: 33577779](https://pubmed.ncbi.nlm.nih.gov/33577779/)). A Turkish pediatric cohort of 14 exomes found DNAH1 in 1/14 ([PMID: 34349594](https://pubmed.ncbi.nlm.nih.gov/34349594/)). A neonatal PCD cohort in a high-consanguinity population listed DNAH1 among four identified genes ([PMID: 38679661](https://pubmed.ncbi.nlm.nih.gov/38679661/)). A Chinese WES study classified a stop-gain DNAH1 variant as pathogenic by ACMG criteria, though as a **heterozygous** variant in a recessive condition ([PMID: 35869935](https://pubmed.ncbi.nlm.nih.gov/35869935/)), which is not interpretable as biallelic causation. A German nasal-epithelial-culture study enrolled 2 PCD candidates with biallelic DNAH1 variants ([PMID: 42929845](https://pubmed.ncbi.nlm.nih.gov/42929845/)).

Against this, the only study to apply transmission electron microscopy directly to DNAH1 variant carriers reported "normal ciliary ultrastructure in eight patients with VUS in CCDC39, DNAH1, DNAH7, DNAH8/HYDIN, DNAH11, and DNAI1" ([PMID: 37998386](https://pubmed.ncbi.nlm.nih.gov/37998386/)). None of the five cohort reports supplies nasal nitric oxide, high-speed video microscopy or a hallmark TEM defect attributable to DNAH1, and the variants are heterogeneous. The most parsimonious reading is that DNAH1 is a large gene (over 4,000 residues) that accumulates rare variants in any exome and recurs in PCD gene lists partly through gene size and incomplete panels. That is testable: a length-corrected rare-variant burden test of DNAH1 in PCD cases against gnomAD has not been published.

### <i class="fa-solid fa-microscope"></i> F9. The first ciliary functional assay in biallelic DNAH1 carriers shows a healthy-control-like response

[PMID: 42929845](https://pubmed.ncbi.nlm.nih.gov/42929845/) (2026) cultured patient-derived nasal epithelial cells from 36 individuals (8 healthy controls, 26 PCD, 2 PCD candidates with biallelic DNAH1 variants) using conditionally reprogrammed cell technology at air-liquid interface. Mucociliary transport velocity was reduced in PCD against healthy controls (p < 0.0001), confirming the platform detects a genuine deficit. The beta-receptor agonist clenbuterol "significantly increased CBF in HC and DNAH1, but not in CCDC40 or DNAH11 cultures". Biallelic DNAH1 cilia retain the capacity to raise beat frequency under beta-adrenergic stimulation, a response lost in two established PCD genotypes, which implies a structurally competent dynein machinery. The CCDC40 comparison is informative in its own right, since CCDC40 loss strips DNAH1, DNAH6 and DNAH7 from the axoneme ([PMID: 39056782](https://pubmed.ncbi.nlm.nih.gov/39056782/)): removing all three inner-arm heavy chains abolishes the response, while removing DNAH1 alone does not.

This is the closest existing instance of the discriminating experiment the seed hypothesis calls for, and it contradicts the YAML's statement that no published study reports ciliary beat analysis in genotyped carriers. Two qualifications prevent it from settling the question: the subjects were enrolled as PCD candidates, meaning clinical suspicion was high enough to refer them, and with n = 2, no reported baseline CBF and no nasal nitric oxide, the study cannot exclude a mild deficit falling short of a PCD diagnosis.

### <i class="fa-solid fa-lightbulb"></i> F10. The sperm and cilium dynein split is bidirectional and structurally grounded

Two papers supply the mechanism the seed YAML asserted without evidence. Immunofluorescence in PCD patients found that "in contrast to respiratory cilia, sperm tails from a patient with DNAH5 mutations had normal ODA heavy chain distribution, suggesting different modes of ODA generation in these cell types", while in the same patients "DNAH5 was completely or only distally absent from the respiratory ciliary axoneme" ([PMID: 15750039](https://pubmed.ncbi.nlm.nih.gov/15750039/)). This is the mirror image of the DNAH1 claim: a dynein heavy chain whose loss destroys one axoneme type while the other assembles its dynein complement normally, in the same patient. Because the direction is reversed, it is not an ad hoc rescue of the DNAH1 case.

Cryo-EM, cryo-ET and proteomics of the 96 nm repeat from sperm flagella and from epithelial cilia of oviduct, brain ventricle and respiratory tract found that "sperm DMTs are the most specialized, with epithelial cilia having only minor differences across tissues", building a sperm doublet model of 181 proteins including 34 newly identified and a sperm-specific axoneme-tethered TRiC chaperone ([PMID: 39743588](https://pubmed.ncbi.nlm.nih.gov/39743588/)). A gene can therefore be load-bearing in the sperm 96 nm repeat and replaceable or minor in the epithelial one. Neither paper resolves DNAH1 itself, and four targeted searches for DNAH1 axonemal localization returned no papers.

{{figure:plot_7.png|caption=Evidence balance for the flagellum-specific dynein requirement hypothesis, setting the supporting items (mouse 12/12 flagellar phenotypes, ClinGen Definitive against Limited, HPA enrichment profile, 1.9% ciliary pool share, the reciprocal DNAH5 case) against the qualifying and refuting items (class-level asymmetry across six genes, FOXJ1 rho = 0.586 showing ciliary presence, PMID:25927852, and untested positional substitutability).}}

---

## Evidence matrix

| Citation | Type | Stance | Mechanistic claim tested | Key finding | Subtype or context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 24360805](https://pubmed.ncbi.nlm.nih.gov/24360805/) | Human clinical | Supports | DNAH1 loss causes MMAF without PCD features | 5/18 unrelated subjects (28%) homozygous for DNAH1; "infertility was the only symptom of primary ciliary dyskinesia observed in affected subjects"; general axonemal disorganization with loss of inner dynein arms | Index SPGF18 cohort | Moderate. Absence of reported respiratory disease, not a systematic ciliary assessment. n = 20 |
| [PMID: 25927852](https://pubmed.ncbi.nlm.nih.gov/25927852/) | Human clinical | Refutes | DNAH1 variation cannot cause ciliary disease | Homozygous missense p.Lys1154Gln in two sisters with clinically diagnosed PCD, segregating completely | CILD37 | Moderate for the allele, low for the gene-level generalization. Missense, not truncating. ClinGen graded the full PCD evidence base Limited |
| Alliance/MGI, source PMID:32619401 | Model organism | Supports | Dnah1 null dissociates flagellar from ciliary requirement | 12/12 curated phenotype annotations are sperm and flagellum terms; 0 ciliary, respiratory, hydrocephalus or laterality terms | Mouse targeted allele | High for the annotation content, moderate for the biology. Single source publication; abstract not retrievable through three query attempts; positive-report-driven curation |
| ClinGen gene-validity, 2026-12-05 | Review-level expert curation | Supports | The asymmetry survives formal evidence grading | DNAH1 Definitive for SPGF18 (SOP8), Limited for PCD (SOP11) | Both diseases | High. Curation strength partly tracks publication volume |
| ClinGen paired analysis (this run) | Computational | Qualifies | The asymmetry is DNAH1-specific | 6/6 paired axonemal genes stronger for SPGF; Wilcoxon W = 21.0, p = 0.0156 | Class-level | Moderate. n = 6 pairs; ascertainment bias is a live alternative explanation |
| [PMID: 39056782](https://pubmed.ncbi.nlm.nih.gov/39056782/) | Human clinical, immunofluorescence | Qualifies | DNAH1 is absent from motile cilia | DNAH1, DNAH6 and DNAH7 "conspicuously absent" from respiratory ciliary axonemes in 51 CCDC39/CCDC40 patients, so DNAH1 is a normal axonemal constituent in controls | PCD, 96 nm ruler genes | High for the presence claim. Protein-level evidence |
| GTEx v8 lung, n = 578 (this run) | Computational | Qualifies | DNAH1 is not in the ciliary program | DNAH1 rho = 0.586 with FOXJ1 (p = 1e-53), lowest of six inner-arm heavy chains; controls calibrated | Human lung bulk RNA | High for the correlation, moderate for interpretation. FOXJ1 is a proxy for ciliated-cell fraction |
| HPA single cell (this run) | Computational | Supports | DNAH1's ciliary dose is minor | 104.1 nCPM in respiratory ciliated cells, 1.9% of the six-gene inner-arm pool, 2.3-fold to 26.4-fold below every paralog | Human respiratory ciliated cells | Moderate to high. Transcript, not protein stoichiometry |
| HPA tissue cell-type enrichment (this run) | Computational | Supports | DNAH1 is a dedicated motile-axoneme gene | Enrichment confined to respiratory ciliated cells plus early and late spermatids; only gene of 16 with no additional cell type | Both compartments | Moderate. Corrects an earlier erroneous claim of mine about germ-cell enhancement |
| IMPC, 2026-12-05 (this run) | Model organism | Supports | Dnah1 null produces ciliary disease in mouse | 12 significant calls, all clinical chemistry or coat; no respiratory, laterality, hydrocephalus or lethality call. Dnah5 null is preweaning lethal | Mouse high-throughput pipeline | Low to moderate. Pipeline does not assay mucociliary clearance or CBF; 4 comparator genes returned zero calls |
| gnomAD v4.1 (this run) | Computational | Neither | Biallelic DNAH1 pLoF accumulates in unascertained populations | DNAH1 LOEUF 0.740 with 3 unflagged pLoF homozygotes; DNAH5 LOEUF 0.782 with 1. No discriminating power | Population genetics | Negative result. Recessive PCD is too rare for this test to separate the genes |
| [PMID: 33577779](https://pubmed.ncbi.nlm.nih.gov/33577779/) | Human clinical | Refutes | DNAH1 does not recur in PCD cohorts | DNAH1 fourth most mutated gene, 4/51 genotyped; 3/6 post-infectious bronchiolitis obliterans patients carried DNAH1 mutations | Chinese pediatric PCD, n = 75 | Low to moderate. WES gene-list entry; no genotype-specific ciliary functional data |
| [PMID: 34349594](https://pubmed.ncbi.nlm.nih.gov/34349594/) | Human clinical | Refutes | As above | DNAH1 in 1/14 (7%) exomes | Turkish pediatric PCD | Low. Gene-list entry |
| [PMID: 38679661](https://pubmed.ncbi.nlm.nih.gov/38679661/) | Human clinical | Refutes | As above | DNAH1 among four genes identified | Neonatal PCD, high-consanguinity population, n = 8 | Low. Gene-list entry |
| [PMID: 35869935](https://pubmed.ncbi.nlm.nih.gov/35869935/) | Human clinical | Refutes, weakly | As above | Stop-gain DNAH1 variant classified pathogenic by ACMG | Chinese PCD WES | Very low. Reported as heterozygous in a recessive condition |
| [PMID: 37998386](https://pubmed.ncbi.nlm.nih.gov/37998386/) | Human clinical, TEM | Supports | DNAH1 variant carriers have ciliary ultrastructural defects | "Normal ciliary ultrastructure in eight patients with VUS in CCDC39, DNAH1, DNAH7, DNAH8/HYDIN, DNAH11, and DNAI1" | Adult bronchiectasis, inconclusive genotype | Moderate. VUS carriers, not confirmed biallelic; TEM misses DNAH11-type defects by design |
| [PMID: 42929845](https://pubmed.ncbi.nlm.nih.gov/42929845/) | Human in vitro | Supports | DNAH1 cilia are functionally impaired | Clenbuterol increased CBF in healthy controls and in biallelic DNAH1 cultures, not in CCDC40 or DNAH11; MCTV reduced in PCD against HC (p < 0.0001) | Nasal epithelial ALI cultures | Moderate. n = 2 DNAH1 individuals, enrolled as PCD candidates; no baseline CBF or nNO reported |
| [PMID: 15750039](https://pubmed.ncbi.nlm.nih.gov/15750039/) | Human clinical, immunofluorescence | Supports, mechanism | Sperm and respiratory axonemes assemble dyneins by the same route | Sperm tails from a DNAH5-mutant patient had normal ODA heavy chain distribution while respiratory axonemes lacked DNAH5 completely or distally | PCD, ODA defects, blinded cohort n = 16 | High. Reciprocal direction, so it is independent of the DNAH1 case |
| [PMID: 39743588](https://pubmed.ncbi.nlm.nih.gov/39743588/) | Structural, cryo-ET and proteomics | Supports, mechanism | Sperm and epithelial axonemes are compositionally equivalent | "Sperm DMTs are the most specialized, with epithelial cilia having only minor differences across tissues"; 181-protein sperm doublet model | Mammalian motile axonemes | High for the general claim. Does not resolve DNAH1's position |
| [PMID: 37400274](https://pubmed.ncbi.nlm.nih.gov/37400274/) | Structural, X-ray | Competing or parallel | DNAH1 is interchangeable with other inner-arm dyneins | Crystal structure of the human inner-arm dynein-d (DNAH1) stalk at 2.7 Å shows coiled-coil and MTBD orientation differing from other dyneins, supporting isoform-specific microtubule interaction | Human DNAH1 protein | Moderate. Structural isoform specificity argues against free substitution without testing it in an axoneme |
| [PMID: 34867808](https://pubmed.ncbi.nlm.nih.gov/34867808/) | Model organism | Qualifies | The mouse Dnah1 phenotype is uniform across alleles | `Dnah1Δiso1/Δiso1` mice showed MMAF but "no significant defects were observed in the ultrastructure of mutant mice spermatozoa", attributed to a surviving DNAH1 isoform2 | Mouse, isoform-specific allele | Moderate. Complicates rather than replicates the null phenotype; shows allele and isoform dependence |

---

## Data and tool use

All retrievals occurred on **2026-12-05**. The executor environment is recorded at `openscientist_artifacts/environment.json`: Python 3.12.16, pandas 3.0.0, numpy 2.3.5, scipy 1.16.3, matplotlib 3.10.8, statsmodels 0.14.6, scikit-learn 1.8.0, requests 2.34.2. No random seeds were used, since no analysis in this run is stochastic. Checksums were computed host-side with GNU coreutils `sha256sum` because `hashlib` is blocked in the executor.

### Sources

| Source | Stable identifier | Version | Access status | Query, filters, cohort | Resolved and relevant |
|---|---|---|---|---|---|
| <i class="fa-solid fa-database"></i> GTEx | dbGaP phs000424, `gtexportal.org/api/v2` | v8, GENCODE v26, GRCh38 | Accessed | `/expression/geneExpression` per-sample TPM, Lung (578 donors) and Fallopian Tube (9 donors); `/expression/medianGeneExpression` across 54 tissues; genes DNAH1-3, DNAH6-8, DNAH10, DNAH12, DNALI1, DNAI1, DNAI2, DNAH5, DNAH9, DNAH11, FOXJ1, ACTB, PTPRC, SFTPC, TBP | Yes |
| <i class="fa-solid fa-database"></i> Human Protein Atlas | `proteinatlas.org/{ENSG}.json` | Current release at retrieval | Accessed | Per-gene JSON, 136 fields, 18 genes requested and 16 resolving (CCDC39 and AKAP4 ENSG lookups failed). Fields used: "RNA single cell type specific nCPM" and "RNA tissue cell type enrichment" | Yes |
| <i class="fa-solid fa-database"></i> gnomAD | `gnomad.broadinstitute.org/api` | v4.1, `gnomad_r4`, GRCh38 | Accessed | GraphQL at `openscientist_artifacts/code/gnomad_query.graphql`; `gnomad_constraint` fields pLI, oe_lof, oe_lof_upper, obs_lof, exp_lof; variant-level pLoF filtered on `lc_lof` and `lof_flag` | Yes |
| <i class="fa-solid fa-database"></i> ClinGen | `search.clinicalgenome.org/kb/gene-validity/download` | Snapshot 2026-12-05 | Accessed | Full table, 3,741 assertions over 3,088 genes. Filtered to spermatogenic failure (15) and ciliary dyskinesia (63); 6 genes in both | Yes |
| <i class="fa-solid fa-database"></i> GenCC | GenCC submissions export | Snapshot 2026-12-05 | Accessed | 31,856 submissions; filtered to DNAH1 (8), DNAH5 (6), CCDC40 (7) | Yes |
| <i class="fa-solid fa-database"></i> IMPC | IMPC solr `genotype-phenotype` | Current at retrieval | Accessed | Per-gene query for Dnah1, Dnah5, Ccdc40, Dnah11, Dnah8, Dnah6, Cfap43; significant calls only; MP terms, top-level MP term, zygosity, sex | Yes |
| <i class="fa-solid fa-database"></i> Alliance of Genome Resources | `alliancegenome.org/api/gene/MGI:107714/phenotypes` | Current at retrieval | Accessed for DNAH1, failed for comparators | `limit=300`; fields `phenotypeStatement`, `pubmedPublications[].referencedCurie` | Yes for Dnah1 |
| <i class="fa-solid fa-book-open"></i> PubMed | `pubmed.ncbi.nlm.nih.gov` | Live | Accessed | 43 records retrieved across the run; 13 queries returned 0 records and are logged verbatim | Yes |
| <i class="fa-solid fa-triangle-exclamation"></i> EBI Expression Atlas | `ebi.ac.uk/gxa` | n/a | **Failed, HTTP 403** | Intended single-cell cross-check of HPA nCPM values | Not accessed |
| <i class="fa-solid fa-triangle-exclamation"></i> Alliance disease endpoint | `/api/gene/HGNC:2940/disease` | n/a | **Failed, HTTP 404** | Intended disease-association cross-check | Not accessed |

### Analyses

| ID | Input | Method | Output artifact | Outcome |
|---|---|---|---|---|
| A1 | GTEx v8 lung per-donor TPM, 578 donors | Spearman rank correlation against FOXJ1 and DNAI1, with housekeeping and cell-type negative controls | `derived_tables/gtex_lung_persample_tpm.csv`, `figures/plot_1.png` | <i class="fa-solid fa-circle-check"></i> Succeeded |
| A2 | GTEx v8 median TPM, 54 tissues | Cross-tissue Spearman against FOXJ1; Mann-Whitney of PCD genes against housekeeping genes | derived table in bundle | <i class="fa-solid fa-circle-check"></i> Succeeded |
| A3 | ClinGen full table | Filter to the two disease classes, pair on gene, ordinal recode 0-5, Wilcoxon signed-rank one-sided | `derived_tables/clingen_spgf_vs_pcd_paired.csv`, `clingen_hits.csv`, `figures/plot_2.png` | <i class="fa-solid fa-circle-check"></i> Succeeded |
| A4 | GTEx v8 lung per-donor TPM | OLS of each inner-arm heavy chain TPM on FOXJ1 TPM; intercept as non-ciliary baseline; slope × (p90 − p10 FOXJ1) as ciliated-attributable TPM | `derived_tables/airway_ciliated_attributable_IAD.csv`, `IAD_pool_share_airway_vs_testis.csv` | <i class="fa-solid fa-scale-balanced"></i> Succeeded, superseded by A6 |
| A5 | gnomAD v4.1 GraphQL | Constraint retrieval plus pLoF homozygote counting with LoF-flag filtering | `derived_tables/gnomad_r4_constraint_summary.csv`, `gnomad_r4_pLoF_DNAH1.csv`, `code/gnomad_query.graphql` | <i class="fa-solid fa-circle-xmark"></i> Succeeded, negative result |
| A6 | HPA per-gene JSON, 16 genes | Regex extraction of nCPM from dict-strings (the `ast` module is blocked in the executor); pool-share computation in respiratory ciliated and ependymal cells | `derived_tables/hpa_single_cell_specificity.csv`, `hpa_single_cell_raw.json`, `hpa_IAD_respiratory_ciliated_nCPM.csv`, `figures/plot_3.png` | <i class="fa-solid fa-circle-check"></i> Succeeded |
| A7 | IMPC solr | Per-gene significant genotype-phenotype calls, domain classification | `derived_tables/impc_Dnah1.csv`, `impc_Dnah5.csv`, `impc_Ccdc40.csv`, `db_probe_log_iter3.csv` | <i class="fa-solid fa-circle-check"></i> Succeeded |
| A8 | HPA "RNA tissue cell type enrichment", 16 genes | Regex classification into spermatid, ciliated and other categories | `derived_tables/hpa_tissue_celltype_enrichment.csv`, `hpa_celltype_enrichment_classified.csv`, `hpa_DNAH1_full.json`, `figures/plot_4.png` | <i class="fa-solid fa-circle-check"></i> Succeeded, and corrected the A6 interpretation |
| A9 | Alliance API, MGI:107714 and comparator symbols | `phenotypeStatement` extraction, regex domain screen | `derived_tables/alliance_mgi_Dnah1_phenotypes_parsed.csv`, `figures/plot_5.png`, `plot_6.png` | <i class="fa-solid fa-scale-balanced"></i> Partial. Succeeded for Dnah1, failed for all six comparators (MGI IDs unresolved); comparator rows are placeholders |
| A10 | All derived tables | Evidence-balance synthesis figure and bundle assembly with sha256 verification | `figures/plot_7.png`, `MANIFEST.yaml`, `checksums.sha256` | <i class="fa-solid fa-circle-check"></i> Succeeded |

### Artifacts explicitly not produced or excluded

- **External, recorded by checksum, not bundled:** the GenCC submissions export (`_gencc.csv`, 29,441,289 bytes, sha256 `55087f929350262799b028599dbb99eccc2ca443198986554bc94486199ccd1b`) and the ClinGen gene-validity download (`_clingen.csv`, 1,142,450 bytes, sha256 `42337f230fa0d27b40dae06632aca2e9ac334e173a09445c1fac367e197893eb`). Both are recoverable from their public URIs.
- **Not produced:** any assignment of DNAH1's position in the sperm 96 nm repeat; any nasal nitric oxide or ciliary beat measurement in DNAH1-genotyped men; the abstract text of PMID:32619401, which three PubMed queries failed to retrieve.
- **Failed, logged:** 16 negative and failed searches at `openscientist_artifacts/logs/negative_and_failed_searches.csv`, comprising 13 PubMed queries returning 0 records with their exact strings, the EBI Expression Atlas HTTP 403, the Alliance `/disease` HTTP 404, and the Alliance comparator-ID resolution failure.

No step in this run substituted literature synthesis for a failed computational analysis. Each failure above is reported in place, and the claims that depended on it are marked unresolved rather than filled in from model knowledge.

---

## Mechanistic model and causal chain

The chain below is the hypothesis as the evidence now supports it. Solid arrows are links with direct evidence; dashed arrows are inferred steps with no direct measurement in this run or in the literature located.

```dot
digraph mechanism {
  rankdir=TB;
  "Biallelic truncating\nDNAH1 variant" -> "No functional DNAH1\nheavy chain";

  "No functional DNAH1\nheavy chain" -> "Sperm 96 nm repeat\nloses its dominant\ninner-arm heavy chain";
  "No functional DNAH1\nheavy chain" -> "Ciliary 96 nm repeat\nloses 1.9% of the\ninner-arm pool";

  "Sperm 96 nm repeat\nloses its dominant\ninner-arm heavy chain" -> "No paralog available\nat sufficient dose" [style=dashed];
  "No paralog available\nat sufficient dose" -> "Whole-axoneme\ndisorganization,\ncentral pair loss";
  "Whole-axoneme\ndisorganization,\ncentral pair loss" -> "MMAF: absent, short,\ncoiled, kinked flagella";
  "MMAF: absent, short,\ncoiled, kinked flagella" -> "Immotile sperm" -> "SPGF18\nmale infertility";

  "Ciliary 96 nm repeat\nloses 1.9% of the\ninner-arm pool" -> "DNAH2/3/6/12 occupy\nor compensate the\nvacant position" [style=dashed];
  "DNAH2/3/6/12 occupy\nor compensate the\nvacant position" -> "Ciliary beat and\nclearance near normal";
  "Ciliary beat and\nclearance near normal" -> "No diagnosable PCD";

  "Sperm doublets are the\nmost specialized\nmammalian axoneme\n(PMID 39743588)" -> "Sperm 96 nm repeat\nloses its dominant\ninner-arm heavy chain";
  "Infertility-cohort\nascertainment:\nno nNO, no CBF" -> "No diagnosable PCD" [style=dashed];
}
```

**Where the literature is strong.** The upstream genotype-to-flagellar-phenotype arm is well evidenced in both species. [PMID: 24360805](https://pubmed.ncbi.nlm.nih.gov/24360805/) documents "a general axonemal disorganization including mislocalization of the microtubule doublets and loss of the inner dynein arms", and independent cohorts reproduce it. [PMID: 37302001](https://pubmed.ncbi.nlm.nih.gov/37302001/) found absence of inner dynein arms but not outer dynein arms, with loss of the central pair and mislocalized doublets and outer dense fibers, across 18 variants in 11 families. [PMID: 33989052](https://pubmed.ncbi.nlm.nih.gov/33989052/) reported absent inner dynein arm and radial spoke with displaced dense fiber and microtubule doublets, alongside dramatically reduced DNALI1 expression. Mouse `Dnah1` null reproduces the same terms.

**Where the links are inferred.** Two dashed arrows carry the weight of the hypothesis and neither has direct evidence. The first is that no paralog can substitute at DNAH1's position in the sperm axoneme. The second is that DNAH2, DNAH3, DNAH6 or DNAH12 can substitute or compensate in the cilium. Transcript abundance is consistent with both, and the X-ray structure of the DNAH1 stalk gives a reason for caution: the coiled-coil and microtubule-binding domain orientation differs from other dyneins, and the authors propose a "spike shoe model" with an altered stepping angle, which argues for isoform-specific microtubule interaction ([PMID: 37400274](https://pubmed.ncbi.nlm.nih.gov/37400274/)). Inner-arm dyneins occupy fixed positions in the 96 nm repeat, so abundance does not establish substitutability.

**Where a step is missing entirely.** Nothing in the located literature measures what fraction of normal ciliary function remains after biallelic DNAH1 truncation in vivo. The n = 2 clenbuterol result is a pharmacological reserve measurement, not a baseline function measurement.

**Competing path.** The dashed ascertainment arrow is a route to "no diagnosable PCD" that requires no redundancy at all. It is partly excluded by the mouse data, where no human referral pattern applies, and partly supported by the 6-of-6 ClinGen pattern.

### Dose summary across the two compartments

| Compartment | DNAH1 share of the inner-arm heavy chain pool | Largest member | Source |
|---|---|---|---|
| Respiratory ciliated cells (single cell) | 1.9% (104.1 nCPM) | DNAH12 (2749.9 nCPM) | HPA per-gene JSON |
| Ependymal cells (single cell) | 2.6% (109.3 nCPM) | DNAH12 | HPA per-gene JSON |
| Airway ciliated cells (bulk deconvolution) | 18.4% | DNAH12 (19.8%) | GTEx v8 lung OLS on FOXJ1, superseded |
| Bulk testis | 34.9% (27.39 TPM) | DNAH1, 2.3-fold above DNAH3 | GTEx v8 median TPM |

---

## Evidence base

The literature behind this report splits into five groups.

**The seed evidence and its cohort.** [PMID: 24360805](https://pubmed.ncbi.nlm.nih.gov/24360805/) established both the gene-disease relationship and the hypothesis. Five of 18 unrelated subjects (28%) carried a homozygous DNAH1 variant, the flagellar ultrastructure showed general axonemal disorganization with loss of inner dynein arms, and the authors reported that infertility was the only PCD symptom observed. The later MMAF literature replicates the genotype-phenotype link without adding respiratory phenotyping: [PMID: 27798045](https://pubmed.ncbi.nlm.nih.gov/27798045/) found DNAH1 mutations in 2 of 6 WES families with a recurrent Iranian allele c.8626-1G>A, [PMID: 37302001](https://pubmed.ncbi.nlm.nih.gov/37302001/) reported 18 variants in 11 Han Chinese families with 12 novel, [PMID: 36510862](https://pubmed.ncbi.nlm.nih.gov/36510862/) added three compound-heterozygous families, and [PMID: 41615819](https://pubmed.ncbi.nlm.nih.gov/41615819/) and [PMID: 39841794](https://pubmed.ncbi.nlm.nih.gov/39841794/) continue the series. Review-level orientation on where DNAH1 sits among MMAF genes comes from [PMID: 43099271](https://pubmed.ncbi.nlm.nih.gov/43099271/), which places DNAH1 with CFAP43, CFAP44, FSIP2 and AK7 among the genes with relatively strong support, and [PMID: 42838247](https://pubmed.ncbi.nlm.nih.gov/42838247/), which names DNAH1, DNAH8 and DNAH17 as the DNAH genes most frequently described in male infertility.

**The counter-evidence.** [PMID: 25927852](https://pubmed.ncbi.nlm.nih.gov/25927852/) is the seed YAML's refuting item. Four further cohorts list DNAH1 in PCD ([PMID: 33577779](https://pubmed.ncbi.nlm.nih.gov/33577779/), [PMID: 34349594](https://pubmed.ncbi.nlm.nih.gov/34349594/), [PMID: 38679661](https://pubmed.ncbi.nlm.nih.gov/38679661/), [PMID: 35869935](https://pubmed.ncbi.nlm.nih.gov/35869935/)), and [PMID: 34277212](https://pubmed.ncbi.nlm.nih.gov/34277212/) discusses the proposed DNAH1-bronchiolitis obliterans link, stating that "the link between rare PCD genetic variants and BO remains undetermined". The counter-evidence is broad in gene-list terms and thin in functional terms.

**The evidence that DNAH1 is a genuine ciliary constituent.** [PMID: 39056782](https://pubmed.ncbi.nlm.nih.gov/39056782/) is the single most important paper for correcting the hypothesis's wording, because it demonstrates axonemal DNAH1 in human respiratory cilia by immunofluorescence and shows that CCDC39/CCDC40 loss removes it. The same paper confirms that inner dynein arms as a compartment are required in human respiratory cilia, so any DNAH1 dispensability there has to be paralog-specific.

**The mechanism.** [PMID: 15750039](https://pubmed.ncbi.nlm.nih.gov/15750039/) and [PMID: 39743588](https://pubmed.ncbi.nlm.nih.gov/39743588/) together establish that the sperm flagellum and the epithelial cilium build their dynein arms by partly separate routes and differ most in sperm. [PMID: 37400274](https://pubmed.ncbi.nlm.nih.gov/37400274/) supplies the structural caution against assuming free paralog substitution.

**The functional and mouse evidence.** [PMID: 42929845](https://pubmed.ncbi.nlm.nih.gov/42929845/) and [PMID: 37998386](https://pubmed.ncbi.nlm.nih.gov/37998386/) are the two studies that looked directly at cilia from DNAH1 variant carriers, and both found them indistinguishable from controls on their respective measures. On the mouse side, the Alliance annotations from PMID:32619401 give 12 flagellar terms and no ciliary term, while [PMID: 34867808](https://pubmed.ncbi.nlm.nih.gov/34867808/) reports a second mouse model where `Dnah1Δiso1/Δiso1` mutants showed MMAF with normal sperm ultrastructure, attributed to a surviving DNAH1 isoform2. That second model complicates the picture: it shows the mouse phenotype depends on which isoform the allele removes, and it is a reminder that human and mouse DNAH1 phenotypes are not identical.

**Network context.** Several papers show DNAH1 as a readout of other genes' function rather than as a cause: DNAH1 protein is reduced in `Ccdc146` mutant mouse sperm ([PMID: 39245651](https://pubmed.ncbi.nlm.nih.gov/39245651/)), reduced in DNAH10-mutant human sperm ([PMID: 34657236](https://pubmed.ncbi.nlm.nih.gov/34657236/)), reduced in DNAH9-mutant sperm ([PMID: 39523437](https://pubmed.ncbi.nlm.nih.gov/39523437/)), compromised in `Dnah2`-null mouse sperm ([PMID: 33968937](https://pubmed.ncbi.nlm.nih.gov/33968937/)), and unaffected in DNAH11-mutant sperm where only outer-arm proteins fall ([PMID: 39256880](https://pubmed.ncbi.nlm.nih.gov/39256880/)). That last contrast is informative: DNAH1 and DNAH6 are inner-arm markers that stay put when the outer arm collapses, which is consistent with the two arms being separately assembled modules. A CCDC103 case report describes a man with complete sperm immotility, absent inner and outer dynein arms and absent flagellar DNAH1 and DNAH5 staining, who is a professional basketball player with no respiratory phenotype, while his respiratory cilia retained partly present dynein arms ([PMID: 36777727](https://pubmed.ncbi.nlm.nih.gov/36777727/)). That is a second human instance of the same sperm-severe, cilium-spared dissociation in a different gene.

---

## Limitations and knowledge gaps

### Limitations of this investigation

<i class="fa-solid fa-triangle-exclamation"></i> **Transcript is not protein.** Every dose figure in this report, including the 1.9% ciliary pool share and the 34.9% testis share, comes from RNA. No proteomic measurement of axonemal dynein stoichiometry was accessed. The EBI Expression Atlas cross-check returned HTTP 403.

<i class="fa-solid fa-triangle-exclamation"></i> **Abundance is not positional substitutability.** Inner-arm dyneins occupy fixed positions in the 96 nm repeat. The X-ray structure of the DNAH1 stalk reports isoform-specific microtubule-binding domain orientation ([PMID: 37400274](https://pubmed.ncbi.nlm.nih.gov/37400274/)), which is a reason to doubt free substitution. This report does not claim substitution has been demonstrated.

<i class="fa-solid fa-triangle-exclamation"></i> **FOXJ1 is a proxy.** The GTEx deconvolution treats FOXJ1 TPM as a linear index of ciliated-cell fraction. That assumption is not independently validated here, and the bulk analysis it produced (18.4%) was superseded by the single-cell measurement (1.9%). Bulk testis is dominated by germ cells of all stages, so the 34.9% figure is not spermatid-specific.

<i class="fa-solid fa-triangle-exclamation"></i> **One self-correction stands in the record.** In finding #7 I wrote that HPA assigns DNAH1 "no germ-cell enhancement", drawn from the wrong field. Finding #11 corrects it: DNAH1 is enriched in early and late spermatids. Both findings remain in the artifact bundle with the correction flagged (`self_correction_issued: true` in `MANIFEST.yaml`) rather than being quietly removed.

<i class="fa-solid fa-triangle-exclamation"></i> **The mouse comparator panel is incomplete.** The Alliance search endpoint failed to resolve MGI identifiers for all six comparator genes, so `alliance_mgi_phenotypes_panel.csv` contains placeholder rows for Dnah5, Dnah11, Ccdc40, Dnah8, Cfap43 and Dnah6. Those rows must not be read as phenotype counts. The cross-gene mouse contrast rests on IMPC alone, whose sensitivity is bounded by four comparator genes returning zero significant calls.

<i class="fa-solid fa-triangle-exclamation"></i> **One unquoted source carries the strongest finding.** All 12 mouse `Dnah1` phenotype annotations derive from PMID:32619401, whose abstract three PubMed queries failed to retrieve. The annotation content is verified through the Alliance API; the paper's own text is not quoted anywhere here, and no snippet is proposed for it.

<i class="fa-solid fa-triangle-exclamation"></i> **Small paired comparison.** The class-level generalization rests on 6 gene pairs. The Wilcoxon result (p = 0.0156) is the minimum achievable p-value for n = 6 with a perfect split, so the test detects direction but not magnitude.

### Explicit knowledge gaps

| ID | Gap | Scope | Why it matters | What was checked | What would resolve it |
|---|---|---|---|---|---|
| G1 | <i class="fa-solid fa-circle-question"></i> No nasal nitric oxide in DNAH1-genotyped men | Human, SPGF18 | nNO is the standard PCD screening biomarker, and its absence is the seed YAML's own stated gap | PubMed, 13 queries returning 0 records, all logged with exact strings at `logs/negative_and_failed_searches.csv`, searched 2026-12-05. One partial resolution found: ciliary beat frequency in n = 2 ([PMID: 42929845](https://pubmed.ncbi.nlm.nih.gov/42929845/)) | nNO in 20 to 30 biallelic DNAH1 men against matched PCD and fertile controls |
| G2 | <i class="fa-solid fa-circle-question"></i> DNAH1's position in the 96 nm repeat is unassigned | Structural, both axonemes | This is the single weakest causal step. Without it, "redundancy" is an abundance argument and not a structural one | 4 targeted PubMed searches for DNAH1 axonemal localization returned 0 papers, searched 2026-12-05. [PMID: 39743588](https://pubmed.ncbi.nlm.nih.gov/39743588/) builds a 181-protein sperm doublet model but does not report DNAH1's position. No cryo-ET map was accessed or reanalysed in this run | Reanalysis of the published sperm and respiratory DMT maps with DNAH1-specific assignment, or cryo-ET of DNAH1-null sperm and airway axonemes |
| G3 | <i class="fa-solid fa-circle-question"></i> Protein-level stoichiometry is unmeasured | Both compartments | The 1.9% figure is transcript share. Translation efficiency and protein half-life could move it in either direction | No proteomic dataset was accessed. EBI Expression Atlas returned HTTP 403, logged | Quantitative mass spectrometry of purified human respiratory axonemes and sperm flagella, with heavy-labelled peptides for each inner-arm heavy chain |
| G4 | <i class="fa-solid fa-triangle-exclamation"></i> The mouse result rests on one publication | Model organism | All 12 Alliance annotations derive from PMID:32619401, and I could not retrieve its abstract | 3 PubMed query attempts, all returning no usable record, logged. [PMID: 34867808](https://pubmed.ncbi.nlm.nih.gov/34867808/) reports a second `Dnah1` mouse model with MMAF but normal sperm ultrastructure, attributed to a surviving isoform2, which complicates rather than replicates | An independent `Dnah1` null line phenotyped for tracheal ciliary beat, mucociliary clearance and hydrocephalus |
| G5 | <i class="fa-solid fa-scale-balanced"></i> p.Lys1154Gln is functionally uncharacterized | Human, CILD37 | The whole refuting case rests on one missense allele. If it is a dominant-negative or assembly-poisoning allele, it is compatible with truncating loss being tolerated | No functional study of this variant was located | Expression of the variant in a ciliated-cell model with axonemal DNAH1 immunofluorescence, CBF and inner-arm TEM |
| G6 | <i class="fa-solid fa-scale-balanced"></i> Ascertainment bias is unquantified | Both disease classes | 6/6 paired ClinGen genes show the same direction, so some of the asymmetry is how patients are recruited | ClinGen full table analysed (A3). No cohort-level respiratory phenotyping audit exists | Prospective respiratory phenotyping of an unselected MMAF cohort, and prospective sperm phenotyping of an unselected PCD cohort |
| G7 | <i class="fa-solid fa-triangle-exclamation"></i> Length-corrected DNAH1 burden in PCD is untested | Human, PCD | DNAH1 is over 4,000 residues and accumulates rare variants in any exome, which would explain its recurrence in PCD gene lists without causation | 5 cohorts located reporting DNAH1 in PCD; none applies a burden test | Case-control rare-variant burden of DNAH1 in a large genotyped PCD cohort against gnomAD v4.1, corrected for coding length and ancestry |
| G8 | <i class="fa-solid fa-triangle-exclamation"></i> Source absences | Data | Two intended cross-checks could not run, and a third was incomplete | EBI Expression Atlas HTTP 403 and Alliance `/api/gene/HGNC:2940/disease` HTTP 404, both on 2026-12-05, both logged. The Alliance `/api/search` endpoint returned no MGI curie for Dnah5, Dnah11, Ccdc40, Dnah8, Cfap43 or Dnah6, so the mouse comparator panel is incomplete | Direct MGI accession lookup instead of symbol search; an alternative single-cell reference such as the Human Lung Cell Atlas |

---

## Alternative models

| Model | Relation to the seed hypothesis | Statement | Status |
|---|---|---|---|
| M1. Dose and redundancy within a shared architecture | **Restatement of the seed hypothesis** | DNAH1 is present in both axonemes but supplies 1.9% of the ciliary inner-arm pool against the largest single share in testis, so loss crosses a functional threshold only in sperm | <i class="fa-solid fa-circle-check"></i> Best supported. The version this report recommends |
| M2. Ascertainment bias | **Alternative** | DNAH1-related ciliary disease is real but mild and systematically unmeasured, because infertility cohorts do not perform nNO or CBF | <i class="fa-solid fa-scale-balanced"></i> Live. Supported by the 6-of-6 ClinGen pattern and the open G1 gap; bounded by the mouse data, where no referral pattern applies |
| M3. Compartment-specific assembly routes | **Upstream cause of M1** | Sperm and epithelial axonemes assemble dynein arms by partly separate routes, so a gene can be load-bearing in one and minor in the other regardless of dose | <i class="fa-solid fa-circle-check"></i> Supported by the reciprocal DNAH5 case ([PMID: 15750039](https://pubmed.ncbi.nlm.nih.gov/15750039/)) and sperm doublet specialization ([PMID: 39743588](https://pubmed.ncbi.nlm.nih.gov/39743588/)) |
| M4. Class-level inner-arm tolerance | **Generalization of the seed hypothesis** | Loss of any single inner-arm heavy chain or inner-arm assembly factor destroys the flagellum and spares the cilium, and DNAH1 is one instance | <i class="fa-solid fa-circle-check"></i> Supported by 6/6 paired ClinGen genes, p = 0.0156. Predicts the same pattern for newly reported inner-arm genes |
| M5. Allele-class dependence | **Parallel mechanism** | Truncating DNAH1 alleles are tolerated in cilia while specific missense alleles such as p.Lys1154Gln act through a mechanism truncation does not reach, such as incorporation of a non-functional heavy chain | <i class="fa-solid fa-circle-question"></i> Untested. The basis of the recommended subtype restriction. G5 would resolve it |
| M6. Gene-size artifact | **Alternative to the refuting evidence** | DNAH1's recurrence in PCD exomes reflects its coding length rather than causation | <i class="fa-solid fa-circle-question"></i> Untested, testable. G7. Supported indirectly by the normal TEM in DNAH1 VUS carriers ([PMID: 37998386](https://pubmed.ncbi.nlm.nih.gov/37998386/)) and by the heterozygous stop-gain classified as pathogenic in [PMID: 35869935](https://pubmed.ncbi.nlm.nih.gov/35869935/) |
| M7. Secondary axonemal collapse | **Downstream consequence** | DNAH1 loss acts through whole-axoneme destabilization in sperm, where the structure is longer and under greater mechanical load, rather than through a missing motor alone | <i class="fa-solid fa-circle-question"></i> Consistent with the observed central-pair loss and outer dense fiber displacement, which exceed what an inner-arm gap alone predicts. Not separately tested |
| M8. Isoform rescue | **Parallel mechanism** | A shorter DNAH1 isoform supports ultrastructure when the long isoform is removed, so phenotype severity depends on which isoform an allele destroys | <i class="fa-solid fa-circle-question"></i> Reported in mouse ([PMID: 34867808](https://pubmed.ncbi.nlm.nih.gov/34867808/)). Not tested in human cilia, where it would be an alternative explanation for ciliary tolerance |

---

## Discriminating tests and proposed follow-up

### Experiments that would decide the hypothesis

<i class="fa-solid fa-heart-pulse"></i> **T1. Nasal nitric oxide and high-speed video microscopy in genotyped SPGF18 men.** Recruit 20 to 30 men with confirmed biallelic truncating DNAH1 variants from MMAF cohorts, against matched fertile controls and biallelic DNAH5 PCD patients. Measure nNO by chemiluminescence at standard flow, ciliary beat frequency and beat pattern by high-speed video on nasal brushings, and saccharin or radioaerosol clearance. M1 predicts nNO within the normal range and CBF at or near control. M2 predicts intermediate nNO with a subtle beat-pattern abnormality. This closes G1, which the seed YAML itself names as the deciding measurement.

<i class="fa-solid fa-microscope"></i> **T2. Cryo-ET of DNAH1-null sperm and airway axonemes with position assignment.** Apply the approach of [PMID: 39743588](https://pubmed.ncbi.nlm.nih.gov/39743588/) to axonemes from `Dnah1`-null mice and, where material allows, from human biallelic carriers. Ask which inner-arm position in the 96 nm repeat is vacant in sperm, and whether the corresponding ciliary position is vacant or filled by another heavy chain. M1 and M4 predict a filled ciliary position and a vacant sperm position. A vacant position in both, with preserved ciliary function, would instead support M3 or M7. This closes G2, the weakest step in the chain.

<i class="fa-solid fa-vial"></i> **T3. Quantitative proteomics of purified axonemes.** Run targeted mass spectrometry with heavy-labelled peptides for DNAH1, DNAH2, DNAH3, DNAH6, DNAH7, DNAH10, DNAH12 and DNALI1 on human respiratory axonemes and sperm flagella from controls, then on DNAH1-null material. This converts the 1.9% transcript share into protein stoichiometry and tests whether paralog protein rises after DNAH1 loss. A compensatory rise would be direct evidence for the redundancy clause. This closes G3.

<i class="fa-solid fa-dna"></i> **T4. Length-corrected rare-variant burden of DNAH1 in PCD.** Using a large genotyped PCD cohort against gnomAD v4.1 ancestry-matched controls, test whether biallelic rare DNAH1 damaging-variant burden exceeds expectation after correcting for coding length. M6 predicts no excess. A clear excess would move DNAH1-PCD from Limited toward Moderate and would force the subtype restriction to be reconsidered. This closes G7.

<i class="fa-solid fa-flask"></i> **T5. Functional characterisation of p.Lys1154Gln.** Introduce the variant into a human ciliated-cell model (air-liquid interface culture or an iPSC-derived multiciliated model) alongside a truncating allele. Compare axonemal DNAH1 immunofluorescence, inner-arm TEM, CBF and clenbuterol response between the two allele classes. M5 predicts the missense allele produces a ciliary deficit the truncating allele does not. This closes G5 and decides whether the subtype restriction to truncating alleles is correct.

<i class="fa-solid fa-chart-column"></i> **T6. Reciprocal phenotyping of unselected cohorts.** Perform sperm morphology and motility analysis on all adult male PCD patients in an established registry, and nNO plus CBF on all men in an unselected MMAF registry. This measures the size of the ascertainment effect directly rather than inferring it from curation strength, and it tests M2 against M1 at the cohort level. This closes G6.

### Immediate computational follow-up

<i class="fa-solid fa-arrow-right"></i> Retrieve PMID:32619401 through a route other than the PubMed search tool (direct E-utilities fetch by PMID, or the publisher DOI) so the strongest supporting reference can carry a verified snippet.

<i class="fa-solid fa-arrow-right"></i> Resolve the six comparator MGI identifiers by direct accession lookup rather than symbol search, and complete the mouse phenotype panel. This converts the Dnah1 12-of-12 result from a single-gene observation into a quantified cross-gene contrast.

<i class="fa-solid fa-arrow-right"></i> Reanalyse the deposited cryo-ET maps from [PMID: 39743588](https://pubmed.ncbi.nlm.nih.gov/39743588/) for a DNAH1 position assignment in the sperm and respiratory 96 nm repeats. This is the highest-value computational step remaining and attacks G2 directly.

<i class="fa-solid fa-arrow-right"></i> Substitute an accessible single-cell reference (Human Lung Cell Atlas or Tabula Sapiens) for the EBI Expression Atlas 403, and reproduce the 1.9% pool share in an independent dataset.

---

## Curation leads

<i class="fa-solid fa-triangle-exclamation"></i> **All items below are leads requiring curator verification. Snippets are reproduced from retrieved abstracts and should be re-checked against the source before entry.**

### Candidate evidence references and snippets

| PMID | Proposed stance | Snippet to verify |
|---|---|---|
| 39056782 | QUALIFY | "We identified a cohort of 51 individuals with disease-causing variants in CCDC39 and CCDC40 via next-generation sequencing techniques and demonstrated that the IDA heavy chains DNAH1, DNAH6, and DNAH7 are conspicuously absent within the respiratory ciliary axonemes by immunofluorescence analyses." |
| 15750039 | SUPPORT (mechanism) | "In contrast to respiratory cilia, sperm tails from a patient with DNAH5 mutations had normal ODA heavy chain distribution, suggesting different modes of ODA generation in these cell types" |
| 39743588 | SUPPORT (mechanism) | "We find that sperm DMTs are the most specialized, with epithelial cilia having only minor differences across tissues" |
| 42929845 | SUPPORT | "Clenbuterol significantly increased CBF in HC and DNAH1, but not in CCDC40 or DNAH11 cultures." |
| 37998386 | SUPPORT | "We found normal ciliary ultrastructure in eight patients with VUS in CCDC39, DNAH1, DNAH7, DNAH8/HYDIN, DNAH11, and DNAI1." |
| 33577779 | REFUTE | "Genes with the highest incidence of mutations were DNAH11 (15/51), followed by DNAH5 (9/51), CCDC39 (5/51), DNAH1 (4/51), and CCNO (3/51)." and "However, three of six PIBO patients carried DNAH1 mutations." |
| 34349594 | REFUTE | "Genetic analysis revealed pathogenic mutations in DNAH5 (n=4, 29%), DNAH11 (n=2, 14%), RSPH4A (n=2, 14%), CCDC40 (n=2, 14%), DNAH9 (n=1, 7%), HYDIN (n=1, 7%), DNAH1 (n=1, 7%), and ARMC4 (n=1, 7%)." |
| 38679661 | REFUTE | "Genetic mutations identified were in the DNAAF5, DNAL1, DNAAF3, and DNAH1 genes." |
| 37400274 | QUALIFY | "differences in the relative orientation of the coiled-coil and MTBD in comparison with other dyneins, as well as the diverse orientations of the MTBD flap region among various isoforms, lead us to propose a 'spike shoe model' with an altered stepping angle for the interaction between IAD-d and microtubules" |
| 34867808 | QUALIFY | "Though Dnah1△iso1/△iso1 mutant mice represented MMAF phenotype, no significant defects were observed in the ultrastructure of mutant mice spermatozoa." |
| 24360805 | SUPPORT (already in KB) | "A general axonemal disorganization including mislocalization of the microtubule doublets and loss of the inner dynein arms was observed." Proposed as a second snippet for the existing reference, documenting severity in the flagellum |
| 32619401 | SUPPORT (via MGI) | <i class="fa-solid fa-triangle-exclamation"></i> **No snippet proposed.** Three PubMed retrievals failed. The 12 phenotype annotations are verified through Alliance/MGI, but the paper's own abstract text was not obtained. A curator must retrieve this abstract before the reference is entered with a snippet |

### Candidate pathophysiology nodes and edges

- Node: *inner-arm dynein heavy chain dose in the motile axoneme*, a quantitative, compartment-specific property.
- Edge: biallelic truncating DNAH1 → loss of the dominant sperm inner-arm heavy chain → whole-axoneme disorganization → MMAF → SPGF18. Confidence: high.
- Edge: biallelic truncating DNAH1 → loss of 1.9% of the ciliary inner-arm pool → ciliary function preserved → no diagnosable PCD. Confidence: moderate, with the paralog-substitution sub-edge marked **unconfirmed**.
- Edge (unconfirmed, needs direct perturbation): DNAH2, DNAH3, DNAH6 or DNAH12 occupies or compensates the position vacated by DNAH1 in the respiratory axoneme.
- Edge (parallel): infertility-cohort ascertainment → absence of nNO and CBF measurement → under-detection of mild ciliary disease. Confidence: moderate, supported by the 6-of-6 ClinGen pattern.
- Edge (upstream, well supported): CCDC39 or CCDC40 loss → axonemal absence of DNAH1, DNAH6 and DNAH7 → PCD. This places DNAH1 downstream of the 96 nm ruler and gives the contrast that single-gene inner-arm loss does not reproduce.

### Candidate ontology terms

CL:0002145 (ciliated columnar cell of tracheobronchial tree), CL:0000019 (sperm), CL:0000065 (ependymal cell), GO:0036156 (inner dynein arm assembly), GO:0003341 (cilium movement), GO:0030317 (flagellated sperm motility), MONDO:0054615 (spermatogenic failure 18), MONDO:0016575 (primary ciliary dyskinesia), HP:0012869 (abnormal sperm motility). A spermatid cell-type term is needed for the HPA early and late spermatid enrichment; curators should select and confirm the correct CL identifier rather than taking one from this report.

### Candidate subtype restriction and status change

- **Status:** EMERGING → SUPPORTED-WITH-RESTATEMENT.
- **Restatement:** replace the absence framing ("largely dispensable", read as not required) with a dose framing ("supplies 1.9% of the ciliary inner-arm dynein heavy chain pool against the largest single share in testis").
- **Subtype restriction:** apply the hypothesis to **biallelic truncating DNAH1 alleles** only. The refuting CILD37 family carries a missense (p.Lys1154Gln), and allele classes should not be pooled until G5 is resolved.
- **Scope note:** record the hypothesis as an instance of a class-level pattern across inner-arm dynein and MMAF genes (CFAP43, DNAH1, DNAH8, DNAH6, DNAH10, AK7), not as a DNAH1-specific property.

### Candidate `knowledge_gaps` entries

`nno_and_cbf_in_genotyped_men` (G1), `dnah1_position_in_96nm_repeat` (G2), `axonemal_protein_stoichiometry` (G3), `single_source_mouse_phenotype` (G4), `p_Lys1154Gln_functional_characterisation` (G5), `ascertainment_bias_quantification` (G6), `length_corrected_dnah1_burden_in_pcd` (G7), `source_absences_ebi_403_alliance_404` (G8).

### Discussion prompts for curators

The seed YAML states that ciliary beat analysis in genotyped men does not exist. [PMID: 42929845](https://pubmed.ncbi.nlm.nih.gov/42929845/) now reports one in n = 2 biallelic DNAH1 individuals, so that sentence needs updating and the gap needs narrowing rather than deleting. The YAML's evidence list contains one supporting and two refuting items; this search located at least four further PCD cohort reports on the refuting side and five independent lines on the supporting side, so the current list understates both. A third prompt: the YAML says "the redundancy cannot be a property of losing DNAH1 as such". The data support a sharper version of that statement, which is that the redundancy is a property of the ciliary compartment's inner-arm composition, and it is shared with five other axonemal genes.

---

## Artifact bundle

Path: `kb/hypotheses/Spermatogenic_Failure_18/flagellum_specific_dynein_requirement/openscientist_artifacts`

| Component | Contents |
|---|---|
| `MANIFEST.yaml` | Schema `openscientist-artifact-bundle/1.0`. Status flags: `any_analysis_executed: true`, `fallback_to_literature_only: false`, `large_raw_downloads_bundled: false`, `self_correction_issued: true`, `replay_verification: PASS`. Inventories analyses A1 to A10 with input, method, output, result, limitation and outcome label, plus a `not_produced` block |
| `environment.json` | Python 3.12.16 and package versions; `random_seeds: none`; `blocked_imports_encountered: [sys, io, ast, hashlib, shutil, platform, urllib]`; checksum tool recorded |
| `checksums.sha256` | 51 files, `sha256sum -c` verification passing |
| `derived_tables/` | 39 CSV and JSON files covering GTEx, HPA, gnomAD, ClinGen, GenCC, IMPC and Alliance outputs |
| `figures/` | 7 PNG figures, all embedded above |
| `code/` | `gnomad_query.graphql` |
| `logs/` | `negative_and_failed_searches.csv` (16 rows, exact query strings, all dated 2026-12-05) and `external_raw_downloads.sha256` |

Excluded by policy and recorded by external identifier and checksum: the GenCC submissions export (29,441,289 bytes) and the ClinGen gene-validity download (1,142,450 bytes). No controlled or patient-level data, credentials or signed URLs are present in the bundle.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist IAD pool share airway vs testis](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_IAD_pool_share_airway_vs_testis.csv)
- [OpenScientist airway ciliated attributable IAD](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_airway_ciliated_attributable_IAD.csv)
- [OpenScientist alliance mgi Dnah1 phenotypes](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_Dnah1_phenotypes.csv)
- [OpenScientist alliance mgi Dnah1 phenotypes parsed](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_Dnah1_phenotypes_parsed.csv)
- [OpenScientist alliance mgi phenotypes 3genes](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_phenotypes_3genes.csv)
- [OpenScientist alliance mgi phenotypes panel](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_alliance_mgi_phenotypes_panel.csv)
- [OpenScientist clingen hits](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_clingen_hits.csv)
- [OpenScientist clingen spgf vs pcd paired](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_clingen_spgf_vs_pcd_paired.csv)
- [OpenScientist db access log](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_db_access_log.csv)
- [OpenScientist db probe log iter3](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_db_probe_log_iter3.csv)
- [OpenScientist gencc CCDC40](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_CCDC40.csv)
- [OpenScientist gencc CFAP43](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_CFAP43.csv)
- [OpenScientist gencc DNAH1](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_DNAH1.csv)
- [OpenScientist gencc DNAH5](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gencc_DNAH5.csv)
- [OpenScientist gnomad r4 constraint summary](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_constraint_summary.csv)
- [OpenScientist gnomad r4 pLoF CCDC40](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_CCDC40.csv)
- [OpenScientist gnomad r4 pLoF CFAP43](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_CFAP43.csv)
- [OpenScientist gnomad r4 pLoF DNAH1](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH1.csv)
- [OpenScientist gnomad r4 pLoF DNAH11](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH11.csv)
- [OpenScientist gnomad r4 pLoF DNAH17](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH17.csv)
- [OpenScientist gnomad r4 pLoF DNAH5](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH5.csv)
- [OpenScientist gnomad r4 pLoF DNAH8](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gnomad_r4_pLoF_DNAH8.csv)
- [OpenScientist gtex foxj1 coexpression](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_foxj1_coexpression.csv)
- [OpenScientist gtex lung persample tpm](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_lung_persample_tpm.csv)
- [OpenScientist gtex testis specificity](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_testis_specificity.csv)
- [OpenScientist gtex v8 median tpm dynein](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_v8_median_tpm_dynein.csv)
- [OpenScientist gtex v8 median tpm panel](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_v8_median_tpm_panel.csv)
- [OpenScientist gtex withintissue Fallopian Tube coexpr](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_withintissue_Fallopian_Tube_coexpr.csv)
- [OpenScientist gtex withintissue Lung coexpr](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_gtex_withintissue_Lung_coexpr.csv)
- [OpenScientist hpa DNAH1 full](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_DNAH1_full.json)
- [OpenScientist hpa IAD respiratory ciliated nCPM](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_IAD_respiratory_ciliated_nCPM.csv)
- [OpenScientist hpa celltype enrichment classified](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_celltype_enrichment_classified.csv)
- [OpenScientist hpa single cell raw](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_single_cell_raw.json)
- [OpenScientist hpa single cell specificity](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_single_cell_specificity.csv)
- [OpenScientist hpa tissue celltype enrichment](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_tissue_celltype_enrichment.csv)
- [OpenScientist hpa tissue celltype enrichment raw](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_hpa_tissue_celltype_enrichment_raw.json)
- [OpenScientist impc Ccdc40](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_impc_Ccdc40.csv)
- [OpenScientist impc Dnah1](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_impc_Dnah1.csv)
- [OpenScientist impc Dnah5](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_derived_tables_impc_Dnah5.csv)
- [OpenScientist environment](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_environment.json)
![OpenScientist plot 1](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_1.png)
![OpenScientist plot 2](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_2.png)
![OpenScientist plot 3](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_3.png)
![OpenScientist plot 4](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_4.png)
![OpenScientist plot 5](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_5.png)
![OpenScientist plot 6](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_6.png)
![OpenScientist plot 7](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_figures_plot_7.png)
- [OpenScientist negative and failed searches](openscientist_artifacts/kb_hypotheses_Spermatogenic_Failure_18_flagellum_specific_dynein_requirement_openscientist_artifacts_logs_negative_and_failed_searches.csv)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist IAD pool share airway vs testis](openscientist_artifacts/provenance_artifacts_IAD_pool_share_airway_vs_testis.csv)
- [OpenScientist clingen](openscientist_artifacts/provenance_artifacts_clingen.csv)
- [OpenScientist clingen clean](openscientist_artifacts/provenance_artifacts_clingen_clean.csv)
- [OpenScientist airway ciliated attributable IAD](openscientist_artifacts/provenance_artifacts_airway_ciliated_attributable_IAD.csv)
- [OpenScientist alliance mgi Dnah1 phenotypes](openscientist_artifacts/provenance_artifacts_alliance_mgi_Dnah1_phenotypes.csv)
- [OpenScientist alliance mgi Dnah1 phenotypes parsed](openscientist_artifacts/provenance_artifacts_alliance_mgi_Dnah1_phenotypes_parsed.csv)
- [OpenScientist alliance mgi phenotypes 3genes](openscientist_artifacts/provenance_artifacts_alliance_mgi_phenotypes_3genes.csv)
- [OpenScientist alliance mgi phenotypes panel](openscientist_artifacts/provenance_artifacts_alliance_mgi_phenotypes_panel.csv)
- [OpenScientist clingen hits](openscientist_artifacts/provenance_artifacts_clingen_hits.csv)
- [OpenScientist clingen spgf vs pcd paired](openscientist_artifacts/provenance_artifacts_clingen_spgf_vs_pcd_paired.csv)
- [OpenScientist db access log](openscientist_artifacts/provenance_artifacts_db_access_log.csv)
- [OpenScientist db probe log iter3](openscientist_artifacts/provenance_artifacts_db_probe_log_iter3.csv)
- [OpenScientist gencc CCDC40](openscientist_artifacts/provenance_artifacts_gencc_CCDC40.csv)
- [OpenScientist gencc CFAP43](openscientist_artifacts/provenance_artifacts_gencc_CFAP43.csv)
- [OpenScientist gencc DNAH1](openscientist_artifacts/provenance_artifacts_gencc_DNAH1.csv)
- [OpenScientist gencc DNAH5](openscientist_artifacts/provenance_artifacts_gencc_DNAH5.csv)
- [OpenScientist gnomad r4 constraint summary](openscientist_artifacts/provenance_artifacts_gnomad_r4_constraint_summary.csv)
- [OpenScientist gnomad r4 pLoF CCDC40](openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_CCDC40.csv)
- [OpenScientist gnomad r4 pLoF CFAP43](openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_CFAP43.csv)
- [OpenScientist gnomad r4 pLoF DNAH1](openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_DNAH1.csv)
- [OpenScientist gnomad r4 pLoF DNAH11](openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_DNAH11.csv)
- [OpenScientist gnomad r4 pLoF DNAH17](openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_DNAH17.csv)
- [OpenScientist gnomad r4 pLoF DNAH5](openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_DNAH5.csv)
- [OpenScientist gnomad r4 pLoF DNAH8](openscientist_artifacts/provenance_artifacts_gnomad_r4_pLoF_DNAH8.csv)
- [OpenScientist gtex foxj1 coexpression](openscientist_artifacts/provenance_artifacts_gtex_foxj1_coexpression.csv)
- [OpenScientist gtex lung persample tpm](openscientist_artifacts/provenance_artifacts_gtex_lung_persample_tpm.csv)
- [OpenScientist gtex testis specificity](openscientist_artifacts/provenance_artifacts_gtex_testis_specificity.csv)
- [OpenScientist gtex v8 median tpm dynein](openscientist_artifacts/provenance_artifacts_gtex_v8_median_tpm_dynein.csv)
- [OpenScientist gtex v8 median tpm panel](openscientist_artifacts/provenance_artifacts_gtex_v8_median_tpm_panel.csv)
- [OpenScientist gtex withintissue Fallopian Tube coexpr](openscientist_artifacts/provenance_artifacts_gtex_withintissue_Fallopian_Tube_coexpr.csv)
- [OpenScientist gtex withintissue Lung coexpr](openscientist_artifacts/provenance_artifacts_gtex_withintissue_Lung_coexpr.csv)
- [OpenScientist hpa DNAH1 full](openscientist_artifacts/provenance_artifacts_hpa_DNAH1_full.json)
- [OpenScientist hpa IAD respiratory ciliated nCPM](openscientist_artifacts/provenance_artifacts_hpa_IAD_respiratory_ciliated_nCPM.csv)
- [OpenScientist hpa celltype enrichment classified](openscientist_artifacts/provenance_artifacts_hpa_celltype_enrichment_classified.csv)
- [OpenScientist hpa single cell raw](openscientist_artifacts/provenance_artifacts_hpa_single_cell_raw.json)
- [OpenScientist hpa single cell specificity](openscientist_artifacts/provenance_artifacts_hpa_single_cell_specificity.csv)
- [OpenScientist hpa tissue celltype enrichment](openscientist_artifacts/provenance_artifacts_hpa_tissue_celltype_enrichment.csv)
- [OpenScientist hpa tissue celltype enrichment raw](openscientist_artifacts/provenance_artifacts_hpa_tissue_celltype_enrichment_raw.json)
- [OpenScientist impc Ccdc40](openscientist_artifacts/provenance_artifacts_impc_Ccdc40.csv)
- [OpenScientist impc Dnah1](openscientist_artifacts/provenance_artifacts_impc_Dnah1.csv)
- [OpenScientist impc Dnah5](openscientist_artifacts/provenance_artifacts_impc_Dnah5.csv)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](openscientist_artifacts/provenance_plot_7.png)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 11 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 8 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0012869` (1 mention) - the report calls it "abnormal sperm motility"; HP calls it **Acephalic spermatozoa**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0002145` (1 mention) - the report calls it "ciliated columnar cell of tracheobronchial tree"; CL calls it **multiciliated columnar cell of tracheobronchial tree**, and lists "ciliated columnar cell of tracheobronchial tree" among its other names
- `GO:0036156` (1 mention) - the report calls it "inner dynein arm assembly"; GO calls it **inner dynein arm**

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `CL:0000019` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `GO:0003341` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MGI`.