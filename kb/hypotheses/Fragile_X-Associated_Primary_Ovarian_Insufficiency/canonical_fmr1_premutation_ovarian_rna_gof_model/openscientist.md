---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T03:56:23.150220'
end_time: '2026-12-05T05:13:51.603996'
duration_seconds: 4648.45
template_file: templates/hypothesis_deep_research.md
template_variables:
  disease_name: Fragile X-Associated Primary Ovarian Insufficiency
  category: Mendelian
  hypothesis_group_id: canonical_fmr1_premutation_ovarian_rna_gof_model
  hypothesis_label: "Canonical FMR1 Premutation RNA Gain-of-Function (\xB1 RAN-Translation)\
    \ Model of Ovarian Toxicity"
  hypothesis_status: CANONICAL
  hypothesis_yaml: "hypothesis_group_id: canonical_fmr1_premutation_ovarian_rna_gof_model\n\
    hypothesis_label: Canonical FMR1 Premutation RNA Gain-of-Function (\xB1 RAN-Translation)\
    \ Model of Ovarian\n  Toxicity\nstatus: CANONICAL\ndescription: 'FXPOI is attributed\
    \ to the same premutation gain-of-function paradigm established for FXTAS,\n \
    \ applied to the ovary. The 55-200 CGG premutation allele largely escapes the\
    \ hypermethylation that silences\n  the full mutation, is transcribed at elevated\
    \ levels, and the expanded CGG-repeat FMR1 mRNA is itself\n  toxic - forming nuclear\
    \ RNA foci that sequester CGG-repeat-binding proteins away from their normal functions.\n\
    \  A parallel, non-exclusive arm is repeat-associated non-AUG (RAN) translation\
    \ of the expanded repeat\n  into an aggregation-prone polyglycine protein, FMRpolyG.\
    \ In the ovary these converge on granulosa cell\n  dysfunction and death and on\
    \ accelerated depletion of the follicle pool, producing hypergonadotropic\n  hypogonadism\
    \ before age 40. Note the directional contrast with FXS, where >200 repeats silence\
    \ FMR1\n  and disease arises from loss of FMRP: FXPOI is not an FMRP-deficiency\
    \ phenotype.'\nevidence:\n- reference: PMID:17618523\n  reference_title: 'Fragile\
    \ X-associated tremor/ataxia syndrome: clinical features, genetics, and testing\n\
    \    guidelines.'\n  supports: SUPPORT\n  directness: INDIRECT\n  evidence_source:\
    \ HUMAN_CLINICAL\n  snippet: The pathogenic mechanism is related to overexpression\
    \ and toxicity of the FMR1 mRNA per se.\n  explanation: Establishes the FMR1 mRNA\
    \ toxic gain-of-function paradigm for premutation disease. Graded\n    INDIRECT\
    \ because this statement is made for FXTAS; its extension to the ovarian phenotype\
    \ is an inference\n    from the shared premutation genotype rather than a direct\
    \ ovarian observation in this paper.\n- reference: PMID:25954027\n  reference_title:\
    \ RAN translation at CGG repeats induces ubiquitin proteasome system impairment\
    \ in models\n    of fragile X-associated tremor ataxia syndrome.\n  supports:\
    \ SUPPORT\n  evidence_source: IN_VITRO\n  snippet: the repeat also elicits production\
    \ of a toxic polyglycine protein, FMRpolyG, via repeat-associated\n    non-AUG\
    \ (RAN)-initiated translation\n  explanation: Supplies the RAN-translation/FMRpolyG\
    \ arm of the premutation gain-of-function model. The\n    experiments are Drosophila\
    \ and transfected-cell models of FXTAS, not ovarian tissue."
  artifact_dir: kb/hypotheses/Fragile_X-Associated_Primary_Ovarian_Insufficiency/canonical_fmr1_premutation_ovarian_rna_gof_model/openscientist_artifacts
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
provider_job_id: ead1dbfe-5ec9-4363-8081-22e9f7d8fad0
provider_job_url: https://www.openscientist.io/job/ead1dbfe-5ec9-4363-8081-22e9f7d8fad0
run_metadata:
  job_id: ead1dbfe-5ec9-4363-8081-22e9f7d8fad0
citation_count: 36
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 67
artifact_sources:
  openscientist_artifacts_zip: 67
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
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_README.md
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_README.md
  media_type: text/markdown
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist README
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_environment_package_versions.json
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_environment_package_versions.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist package versions
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig1_evidence_base_audit.png
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig1_evidence_base_audit.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig1 evidence base audit
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig2_repeat_length_constraint_model.png
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig2_repeat_length_constraint_model.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig2 repeat length constraint model
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig3_penetrance_amh_curvilinearity.png
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig3_penetrance_amh_curvilinearity.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig3 penetrance amh curvilinearity
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig4_full_mutation_natural_experiment.png
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig4_full_mutation_natural_experiment.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig4 full mutation natural experiment
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig5_claim_status.png
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig5_claim_status.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig5 claim status
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_db_query_log.json
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_db_query_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist db query log
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_eutils_search_log.json
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_eutils_search_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist eutils search log
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_ols4_ontology_log.json
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_ols4_ontology_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ols4 ontology log
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_pubmed_search_log.md
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_pubmed_search_log.md
  media_type: text/markdown
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pubmed search log
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_amh_granulosa_recompute.json
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_amh_granulosa_recompute.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist amh granulosa recompute
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_claim_status.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_claim_status.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist claim status
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_clinicaltrials_cond_FXPOI.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_clinicaltrials_cond_FXPOI.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinicaltrials cond FXPOI
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_clinicaltrials_term_FMR1_premutation.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_clinicaltrials_term_FMR1_premutation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinicaltrials term FMR1 premutation
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_clinicaltrials_term_FXPOI.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_clinicaltrials_term_FXPOI.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinicaltrials term FXPOI
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_curvilinearity_replications.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_curvilinearity_replications.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist curvilinearity replications
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_direct_ovarian_evidence_by_arm.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_direct_ovarian_evidence_by_arm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist direct ovarian evidence by arm
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_endocrine_separation.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_endocrine_separation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist endocrine separation
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_evidence_matrix.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist evidence matrix
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_full_mutation_natural_experiment.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_full_mutation_natural_experiment.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist full mutation natural experiment
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_gencc_FMR1_submissions.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_gencc_FMR1_submissions.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc FMR1 submissions
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_gencc_POI_titled_entries.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_gencc_POI_titled_entries.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc POI titled entries
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_geo_dataset_availability.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_geo_dataset_availability.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo dataset availability
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_geo_hits_detail.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_geo_hits_detail.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo hits detail
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_penetrance_cohorts.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_penetrance_cohorts.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist penetrance cohorts
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_pubmed_evidence_audit.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_pubmed_evidence_audit.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pubmed evidence audit
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_repeat_length_model.json
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_repeat_length_model.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist repeat length model
- filename: kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_required_u_decline.csv
  path: openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_required_u_decline.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist required u decline
- filename: provenance.json
  path: openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_artifacts_inventory.csv
  path: openscientist_artifacts/provenance_artifacts_inventory.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist inventory
- filename: provenance_artifacts_small_payload.json
  path: openscientist_artifacts/provenance_artifacts_small_payload.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist small payload
- filename: provenance_artifacts_amh_granulosa_recompute.json
  path: openscientist_artifacts/provenance_artifacts_amh_granulosa_recompute.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist amh granulosa recompute
- filename: provenance_artifacts_claim_status.csv
  path: openscientist_artifacts/provenance_artifacts_claim_status.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist claim status
- filename: provenance_artifacts_clinicaltrials_cond_FXPOI.csv
  path: openscientist_artifacts/provenance_artifacts_clinicaltrials_cond_FXPOI.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinicaltrials cond FXPOI
- filename: provenance_artifacts_clinicaltrials_cond_POI_all.csv
  path: openscientist_artifacts/provenance_artifacts_clinicaltrials_cond_POI_all.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinicaltrials cond POI all
- filename: provenance_artifacts_clinicaltrials_term_FMR1_premutation.csv
  path: openscientist_artifacts/provenance_artifacts_clinicaltrials_term_FMR1_premutation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinicaltrials term FMR1 premutation
- filename: provenance_artifacts_clinicaltrials_term_FXPOI.csv
  path: openscientist_artifacts/provenance_artifacts_clinicaltrials_term_FXPOI.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinicaltrials term FXPOI
- filename: provenance_artifacts_curvilinearity_replications.csv
  path: openscientist_artifacts/provenance_artifacts_curvilinearity_replications.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist curvilinearity replications
- filename: provenance_artifacts_db_query_log.json
  path: openscientist_artifacts/provenance_artifacts_db_query_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist db query log
- filename: provenance_artifacts_direct_ovarian_evidence_by_arm.csv
  path: openscientist_artifacts/provenance_artifacts_direct_ovarian_evidence_by_arm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist direct ovarian evidence by arm
- filename: provenance_artifacts_endocrine_separation.csv
  path: openscientist_artifacts/provenance_artifacts_endocrine_separation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist endocrine separation
- filename: provenance_artifacts_environment.json
  path: openscientist_artifacts/provenance_artifacts_environment.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist environment
- filename: provenance_artifacts_eutils_search_log.json
  path: openscientist_artifacts/provenance_artifacts_eutils_search_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist eutils search log
- filename: provenance_artifacts_evidence_matrix.csv
  path: openscientist_artifacts/provenance_artifacts_evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist evidence matrix
- filename: provenance_artifacts_full_mutation_natural_experiment.csv
  path: openscientist_artifacts/provenance_artifacts_full_mutation_natural_experiment.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist full mutation natural experiment
- filename: provenance_artifacts_gencc_FMR1_submissions.csv
  path: openscientist_artifacts/provenance_artifacts_gencc_FMR1_submissions.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc FMR1 submissions
- filename: provenance_artifacts_gencc_POI_titled_entries.csv
  path: openscientist_artifacts/provenance_artifacts_gencc_POI_titled_entries.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc POI titled entries
- filename: provenance_artifacts_geo_dataset_availability.csv
  path: openscientist_artifacts/provenance_artifacts_geo_dataset_availability.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo dataset availability
- filename: provenance_artifacts_geo_hits_detail.csv
  path: openscientist_artifacts/provenance_artifacts_geo_hits_detail.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo hits detail
- filename: provenance_artifacts_ols4_ontology_log.json
  path: openscientist_artifacts/provenance_artifacts_ols4_ontology_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ols4 ontology log
- filename: provenance_artifacts_penetrance_cohorts.csv
  path: openscientist_artifacts/provenance_artifacts_penetrance_cohorts.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist penetrance cohorts
- filename: provenance_artifacts_pubmed_evidence_audit.csv
  path: openscientist_artifacts/provenance_artifacts_pubmed_evidence_audit.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pubmed evidence audit
- filename: provenance_artifacts_repeat_length_model.json
  path: openscientist_artifacts/provenance_artifacts_repeat_length_model.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist repeat length model
- filename: provenance_artifacts_required_u_decline.csv
  path: openscientist_artifacts/provenance_artifacts_required_u_decline.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist required u decline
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
---

## Question

# Mechanistic Hypothesis Search

You are evaluating a specific disease mechanism hypothesis for the Disorder
Mechanisms Knowledge Base. This is not a general disease overview. Use the
hypothesis YAML below as the seed claim, then search for evidence that supports,
refutes, qualifies, or competes with this hypothesis.

## Target Disease
- **Disease Name:** Fragile X-Associated Primary Ovarian Insufficiency
- **Category:** Mendelian

## Target Hypothesis
- **Hypothesis ID:** canonical_fmr1_premutation_ovarian_rna_gof_model
- **Hypothesis Label:** Canonical FMR1 Premutation RNA Gain-of-Function (± RAN-Translation) Model of Ovarian Toxicity
- **Status in KB:** CANONICAL

## Seed Hypothesis YAML

```yaml
hypothesis_group_id: canonical_fmr1_premutation_ovarian_rna_gof_model
hypothesis_label: Canonical FMR1 Premutation RNA Gain-of-Function (± RAN-Translation) Model of Ovarian
  Toxicity
status: CANONICAL
description: 'FXPOI is attributed to the same premutation gain-of-function paradigm established for FXTAS,
  applied to the ovary. The 55-200 CGG premutation allele largely escapes the hypermethylation that silences
  the full mutation, is transcribed at elevated levels, and the expanded CGG-repeat FMR1 mRNA is itself
  toxic - forming nuclear RNA foci that sequester CGG-repeat-binding proteins away from their normal functions.
  A parallel, non-exclusive arm is repeat-associated non-AUG (RAN) translation of the expanded repeat
  into an aggregation-prone polyglycine protein, FMRpolyG. In the ovary these converge on granulosa cell
  dysfunction and death and on accelerated depletion of the follicle pool, producing hypergonadotropic
  hypogonadism before age 40. Note the directional contrast with FXS, where >200 repeats silence FMR1
  and disease arises from loss of FMRP: FXPOI is not an FMRP-deficiency phenotype.'
evidence:
- reference: PMID:17618523
  reference_title: 'Fragile X-associated tremor/ataxia syndrome: clinical features, genetics, and testing
    guidelines.'
  supports: SUPPORT
  directness: INDIRECT
  evidence_source: HUMAN_CLINICAL
  snippet: The pathogenic mechanism is related to overexpression and toxicity of the FMR1 mRNA per se.
  explanation: Establishes the FMR1 mRNA toxic gain-of-function paradigm for premutation disease. Graded
    INDIRECT because this statement is made for FXTAS; its extension to the ovarian phenotype is an inference
    from the shared premutation genotype rather than a direct ovarian observation in this paper.
- reference: PMID:25954027
  reference_title: RAN translation at CGG repeats induces ubiquitin proteasome system impairment in models
    of fragile X-associated tremor ataxia syndrome.
  supports: SUPPORT
  evidence_source: IN_VITRO
  snippet: the repeat also elicits production of a toxic polyglycine protein, FMRpolyG, via repeat-associated
    non-AUG (RAN)-initiated translation
  explanation: Supplies the RAN-translation/FMRpolyG arm of the premutation gain-of-function model. The
    experiments are Drosophila and transfected-cell models of FXTAS, not ovarian tissue.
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
result beneath `kb/hypotheses/Fragile_X-Associated_Primary_Ovarian_Insufficiency/canonical_fmr1_premutation_ovarian_rna_gof_model/openscientist_artifacts`. Do not create an empty bundle when no data
source was accessed and no analysis ran. Give each artifact a stable relative
path and connect computed claims to their input, method, and output artifacts.
Do not bundle large recoverable raw
downloads, a provider data lake, controlled/patient-level data, credentials, or
signed URLs; record their stable external identifiers, versions, and checksums
instead. State explicitly when an expected artifact is external, local-only,
missing, or was not produced.


## Output

# Canonical FMR1 premutation RNA gain-of-function model of ovarian toxicity: hypothesis search report

**Disease:** Fragile X-Associated Primary Ovarian Insufficiency (FXPOI), Mendelian
**Hypothesis ID:** `canonical_fmr1_premutation_ovarian_rna_gof_model`
**Status in KB:** CANONICAL
**Verdict of this search:** <i class="fa-scale-balanced"></i> **partially supported**
**Search date for all database queries:** 2026-12-05
**Artifact bundle:** `kb/hypotheses/Fragile_X-Associated_Primary_Ovarian_Insufficiency/canonical_fmr1_premutation_ovarian_rna_gof_model/openscientist_artifacts` (33 files, SHA-256 verified)

---

## Summary

The canonical model holds at its centre and fails at two specific joints. Its central directional claim, that the expanded and expressed FMR1 transcript carries the ovarian deficit while loss of FMRP does not, survives the hardest available human test. In 86 preimplantation genetic testing cycles matched on age, BMI, basal FSH, antral follicle count and cycle length, premutation carriers had anti-Mullerian hormone of 1.9 ng/mL against 4.0 ng/mL in full-mutation women who make no FMRP at all (p = 0.0167), and needed 2740 IU of FSH against 1944 IU (p = 0.0069) ([PMID: 32483686](https://pubmed.ncbi.nlm.nih.gov/32483686/)). Women with the most complete FMRP deficiency possible have better ovarian reserve than premutation carriers. That is the direction RNA gain of function predicts and the opposite of what an FMRP-dosage model predicts. The sequestration step is also observed in the correct human cell type: Sam68 is sequestered in granulosa cells of carriers, most likely by the expanded CGG transcript, with FSHR dysregulation downstream ([PMID: 36112470](https://pubmed.ncbi.nlm.nih.gov/36112470/)), and expanded-CGG RNA alone kills granulosa cells in vitro without any FMRpolyG ([PMID: 36250920](https://pubmed.ncbi.nlm.nih.gov/36250920/)).

The model's largest failure is quantitative. Risk of FXPOI is not monotone in repeat number. Five independent reports covering 2131 carriers place the risk maximum at 70-100 CGG, with risk flat or falling above 100 ([PMID: 15608041](https://pubmed.ncbi.nlm.nih.gov/15608041/), [PMID: 16251893](https://pubmed.ncbi.nlm.nih.gov/16251893/), [PMID: 17588953](https://pubmed.ncbi.nlm.nih.gov/17588953/), [PMID: 25346430](https://pubmed.ncbi.nlm.nih.gov/25346430/), [PMID: 30123240](https://pubmed.ncbi.nlm.nih.gov/30123240/)). FMR1 mRNA rises monotonically with repeat number, so a model in which toxicity increases with transcript dose predicts peak risk at 150-200 repeats. A structural-consistency model built in this run converts the mismatch into a measurable requirement: a second, repeat-length-dependent factor must fall by 8 to 21 percent per 10 repeats near the peak for the canonical chain to reproduce the observed curve. The seed hypothesis names no such factor. A second joint is empty rather than wrong: the seed goes from protein sequestration straight to granulosa cell dysfunction and death without naming the killing mechanism. Mitochondrial failure is the best-supported candidate, correlated with FXPOI diagnosis in 42 female carriers ([PMID: 33195422](https://pubmed.ncbi.nlm.nih.gov/33195422/)) and scaling with CGG length in carrier fibroblasts ([PMID: 27089882](https://pubmed.ncbi.nlm.nih.gov/27089882/)), but it has never been measured in ovary, granulosa cells or oocytes.

Two subsidiary clauses of the seed need amendment. The RAN-translation arm in the ovary rests on one human FXPOI ovary against two controls ([PMID: 26537920](https://pubmed.ncbi.nlm.nih.gov/26537920/)), and a mouse allele that makes expanded transcript but no RAN product still produces follicle atresia ([PMID: 26965313](https://pubmed.ncbi.nlm.nih.gov/26965313/)), so FMRpolyG is a parallel and non-necessary contributor in the ovary. The flat assertion "FXPOI is not an FMRP-deficiency phenotype" is overstated: FMRP is expressed mainly in human ovarian granulosa cells ([PMID: 28826600](https://pubmed.ncbi.nlm.nih.gov/28826600/)) and is important for folliculogenesis in rodent oocytes ([PMID: 25147583](https://pubmed.ncbi.nlm.nih.gov/25147583/)), and FMRP declines across the upper premutation range. The clause should be restricted to the 55-100 repeat stratum rather than applied across 55-200.

---

## Executive judgment

<i class="fa-scale-balanced"></i> **Partially supported.** The hypothesis is correct about the toxic species (expanded, expressed FMR1 transcript), correct about the target cell (granulosa), correct about the ovarian endpoint (accelerated depletion of a normally established follicle pool), and underspecified about everything between sequestration and cell death. It is quantitatively incomplete at the top of the premutation range.

Reasoning in order of evidential weight:

1. The full-mutation comparison is the decisive human genetic discriminator and it goes the model's way ([PMID: 32483686](https://pubmed.ncbi.nlm.nih.gov/32483686/)).
2. The RNA arm has three independent ovarian demonstrations: human granulosa sequestration ([PMID: 36112470](https://pubmed.ncbi.nlm.nih.gov/36112470/)), in vitro granulosa death without FMRpolyG ([PMID: 36250920](https://pubmed.ncbi.nlm.nih.gov/36250920/)), and sufficiency of premutation RNA for mouse POI ([PMID: 22914733](https://pubmed.ncbi.nlm.nih.gov/22914733/)).
3. The transcriptional premise is measured in the right tissue: FMR1 mRNA in granulosa cells rises with repeat length in carriers ([PMID: 29981579](https://pubmed.ncbi.nlm.nih.gov/29981579/)).
4. Against this, the dose-response shape is wrong above 100 repeats across five cohorts, and no term in the seed can produce the observed peak.
5. The RAN arm in the ovary is n = 1 in humans and dispensable in mouse.

Most important caveats. Every human ovarian measurement in this evidence base comes from women reaching IVF or oocyte retrieval, which selects for preserved ovarian function and truncates the premutation group harder than controls; effect sizes are therefore conservative floors. Group sizes are small (5 to 17 per arm in the granulosa studies, 12 to 18 per arm in the full-mutation comparison). No public ovarian, granulosa or oocyte omics dataset for FMR1 premutation exists, and no interventional trial has ever tested the model in the ovarian phenotype.

{{figure:plot_1.png|caption=Quantitative audit of the FXPOI mechanistic evidence base. PubMed record counts separate ovarian from neural context for each arm of the hypothesis (FMRpolyG and RAN translation: 17 ovarian vs 138 neural; CGG RNA foci or sequestration: 4 vs 38), and NCBI GEO returns no ovarian, granulosa or oocyte dataset for FMR1 premutation. Counts from direct esearch.fcgi queries on 2026-12-05.}}

---

## Key findings

### 1. <i class="fa-chart-column"></i> Repeat-size risk is non-monotonic, with the peak at 70-100 CGG

Four cohorts reported the shape independently and a fifth confirmed it with a formal quadratic term. Sullivan 2005 (n = 507) wrote that risk "appears to plateau, or perhaps decrease, among women with very high repeats (> or =100 repeats)" ([PMID: 15608041](https://pubmed.ncbi.nlm.nih.gov/15608041/)). Ennis 2006 reported "a nonlinear association between menopause age and premutation size suggesting that premutations in the mid-size range are at greatest risk for POF, while larger premutations are at lower risk" ([PMID: 16251893](https://pubmed.ncbi.nlm.nih.gov/16251893/)). Tejada 2008 (n = 948) localised the peak: "The mid-range repeat size group (80-100 repeats), not the highest group, had an increased risk for: altered cycle traits (shortened cycle length, irregular cycles and skipped cycles), subfertility and dizygotic twinning" ([PMID: 17588953](https://pubmed.ncbi.nlm.nih.gov/17588953/)). Mailick 2014 found "a significant curvilinear association between CGG repeat length and age at menopause, with women who had mid-range repeats having the earliest menopause" ([PMID: 25346430](https://pubmed.ncbi.nlm.nih.gov/25346430/)). Allen 2018 confirmed it statistically: "both premutation repeat size and the quadratic form of repeat size (i.e., squared term) were significant in a survival analysis model predicting AAA (p < 0.0001 for both variables)" ([PMID: 30123240](https://pubmed.ncbi.nlm.nih.gov/30123240/)).

FMR1 mRNA rises with repeat number: even 55-100 repeat alleles show a mean 2.1-fold elevation (p = 3.9e-3) ([PMID: 11449488](https://pubmed.ncbi.nlm.nih.gov/11449488/)), and CGG repeat number correlates highly significantly with FMR1 mRNA in both sexes ([PMID: 21818263](https://pubmed.ncbi.nlm.nih.gov/21818263/)). A model with toxicity monotone in transcript dose therefore predicts a risk maximum at the top of the premutation range. The data say otherwise. This is the single strongest quantitative qualification of the seed hypothesis.

### 2. <i class="fa-lightbulb"></i> The paradox converts into a numeric prediction: a modifier must fall 8-21 percent per 10 repeats

To make the mismatch testable rather than rhetorical, risk was modelled as R(n) = mRNA(n)^alpha times u(n), where u(n) is the fraction of alleles competent to generate the toxic species and alpha is the toxicity exponent. Setting the log-derivative to zero at the observed peak gives dlog(u)/dn = -alpha times mRNA'(n)/mRNA(n). With mRNA anchored on the published 2.1-fold elevation, the required decline in u is 10.1 percent per 10 repeats at a peak of 80 CGG for alpha = 1 and 19.2 percent for alpha = 2; at a peak of 100 CGG the figures are 8.4 and 16.1 percent.

Simulated scenarios bound the shape. Pure mRNA dose (u = 1) places the maximum at 200 repeats and predicts R(180)/R(peak) = 0.91, inconsistent with the data. A logistic u(n) with midpoint 130 and width 35 places the peak at 101 CGG with R(180)/R(peak) = 0.47. Midpoints at or below 95 push the peak below 71 CGG. Only midpoints in roughly the 110-140 range with width 25-40 reproduce a peak inside the observed window while leaving appreciable residual risk at 150-200.

The leading candidate identity for u(n) is rising promoter methylation and allele mosaicism at the top of the premutation range: "CGG repeat numbers correlated with percent methylation and mRNA levels and, especially in the upper PM range, with greater number of clinical involvements" ([PMID: 24591415](https://pubmed.ncbi.nlm.nih.gov/24591415/)). That measurement was made in blood and has never been made in ovarian tissue. Two other candidate identities are declining RAN-translation efficiency through very long repeats, and preferential inactivation of larger premutation alleles in the surviving granulosa population.

A corollary the seed YAML does not state: if the identity of u(n) is methylation, then at the top of the premutation range the mechanism shifts toward partial FMRP deficiency, which makes the model continuous with fragile X syndrome instead of discontinuous at 200 repeats.

{{figure:plot_2.png|caption=Structural-consistency model. FMR1 mRNA modelled as linear in repeat number against the observed risk peak at 70-100 CGG, with the decline in a second repeat-length-dependent factor required at the peak: 8.4 to 21.3 percent per 10 repeats depending on the toxicity exponent and peak location. Only logistic midpoints near 110-140 repeats reproduce the observed curve.}}

### 3. <i class="fa-circle-check"></i> Expanded-CGG RNA alone is sufficient for ovarian pathology, and FMRpolyG is not required

Three model systems converge. Ectopic expression of CGG-repeat RNA in granulosa cells produced intranuclear RNA aggregates that "were able to cause significant granulosa cell death independent of FMRpolyG expression" ([PMID: 36250920](https://pubmed.ncbi.nlm.nih.gov/36250920/)). A transgenic mouse carrying the human premutation allele showed that "FMR1 premutation RNA can cause a reduction in the number of growing follicles in ovaries and is sufficient to impair female fertility", with altered FSH, LH and 17-beta-estradiol and reduced ovarian Akt and mTOR phosphorylation ([PMID: 22914733](https://pubmed.ncbi.nlm.nih.gov/22914733/)). The CGG130 knock-in localises the defect: "the gross development of the ovary and the establishment of the primordial follicle pool is normal in these mice. However, these animals show a faster loss of follicles of all follicle classes, suggesting that the problem is intrinsic to the ovary" ([PMID: 22470123](https://pubmed.ncbi.nlm.nih.gov/22470123/)).

The dissociation experiment is explicit. An allele that "produces the mutant Fragile X mental retardation 1 (Fmr1) transcript and reduced levels of wild-type (WT) Fmr1 protein (FMRP), but does not produce a Repeat Associated Non-ATG Translation (RAN)-translation product" still gives ovarian pathology, which the authors read as support for "the idea that Fmr1 mRNA with large numbers of CGG-repeats is intrinsically deleterious in the ovary" ([PMID: 26965313](https://pubmed.ncbi.nlm.nih.gov/26965313/)). The same model shows decreased mitochondrial content and structurally abnormal mitochondria in granulosa cells and oocytes.

### 4. <i class="fa-microscope"></i> A complete sequestration-to-endocrine chain exists in human granulosa cells, with one internal conflict

The transcriptional premise is measured in the right tissue: "FMR1-mRNA-expression in leucocytes and granulosa cells (GCs) increases with CGG-repeat-length in PM-carriers" (n = 229 women undergoing controlled ovarian hyperstimulation) ([PMID: 29981579](https://pubmed.ncbi.nlm.nih.gov/29981579/)). The sequestration step follows: "Sam68 is sequestered in GCs, most likely by interaction with the expanded CGG repeat transcript", with reduced free Sam68 proposed to dysregulate FSHR precursor transcript maturation and lower FSHR protein, giving a mechanism for diminished ovarian response to exogenous FSH ([PMID: 36112470](https://pubmed.ncbi.nlm.nih.gov/36112470/)). Sam68 sequestration is also the mechanism reported in FXTAS brain, so the ovarian and neural arms share a specific molecular node and not only a shared genotype. RAN translation is present in the same cell type: "FMRpolyG and ubiquitin immunostained mural granulosa cells from six FMR1 premutation carriers demonstrated FMRpolyG aggregates", with 0 of 5 controls positive ([PMID: 32101156](https://pubmed.ncbi.nlm.nih.gov/32101156/)).

The conflict sits at FSHR. Boustanai infers decreased FSHR protein, while direct measurement found FSH receptor mRNA raised in carrier granulosa cells (5.6 +/- 2.8 vs 2.7 +/- 2.8, p = 0.02) ([PMID: 34238973](https://pubmed.ncbi.nlm.nih.gov/34238973/)). These are compatible if the block is at transcript maturation or translation with compensatory transcription, but no study has measured FSHR mRNA, mature FSHR transcript and FSHR protein in the same carrier granulosa cells.

### 5. <i class="fa-circle-check"></i> The full-mutation natural experiment supports the gain-of-function direction

Full-mutation women silence FMR1, make no FMRP and make no expanded transcript. Premutation carriers make both. Comparing them separates the two mechanisms. Ranisavljevic 2020 ran exactly this comparison in 18 premutation and 12 full-mutation women across 86 PGT cycles: "Premutation and full mutation patients were comparable in terms of age, body mass index (BMI), basal FSH, antral follicular count, and cycle length. However, premutation carriers had significantly lower AMH (1.9 versus 4.0 ng/mL, p = 0.0167)" and "Premutated patients required higher doses of FSH (2740 versus 1944 IU, p = 0.0069) but had similar numbers of metaphase II oocytes (7.1 versus 6.6, p = 0.871)" ([PMID: 32483686](https://pubmed.ncbi.nlm.nih.gov/32483686/)).

Two comparable studies cannot test the direction. Tsafrir 2010 pooled 22 premutation and 5 full-mutation carriers into one FMR1 group against non-FMR1 PGD controls (6788 vs 4360 IU gonadotrophin, 9.8 vs 14 oocytes, 13 percent vs 1 percent cancellation), so allele classes are not separated ([PMID: 20713414](https://pubmed.ncbi.nlm.nih.gov/20713414/)). Sonigo 2021 assembled 16 premutation and 22 full-mutation women across 95 cycles but admitted only women aged 38 or under with AMH above 1 ng/mL and AFC above 10, a design that cannot address ovarian reserve differences ([PMID: 34568938](https://pubmed.ncbi.nlm.nih.gov/34568938/)).

Combined with the five-cohort curvilinear peak, the picture is a toxicity curve that rises with repeat length and then collapses when methylation silences transcription above 200 repeats. That is what a transcript-dependent mechanism predicts and what an FMRP-dose mechanism cannot produce.

{{figure:plot_4.png|caption=The full-mutation natural experiment. Premutation carriers show 52 percent lower AMH and need 41 percent more FSH than FMRP-null full-mutation women matched on age, BMI, basal FSH and antral follicle count, with equal metaphase II oocyte yield (PMID 32483686), alongside EBI OLS4 ontology term resolution for curation leads, retried at 45 s after an initial ReadTimeout.}}

### 6. <i class="fa-circle-xmark"></i> The leading competing ovarian model is contradicted at its central step

Rose and Brown 2020 propose an ovary-specific alternative to extrapolation from FXTAS: "This acceleration of primordial follicle activation occurs, in part, because of diminished AMH production. AMH production is diminished because of accelerated atresia of early antral follicles" ([PMID: 32377997](https://pubmed.ncbi.nlm.nih.gov/32377997/)). The chain requires less AMH output per surviving antral follicle. Direct measurement shows the opposite per cell: "At baseline, MGCs of carriers demonstrated significantly higher mRNA expression levels of AMH (3.5 +/- 2.2, n = 12 and 0.97 +/- 0.5, n = 17, respectively; p = 0.0003)" ([PMID: 34238973](https://pubmed.ncbi.nlm.nih.gov/34238973/)). Serum AMH in carriers with POI is 0.08 ng/mL against 1.1 ng/mL in carriers without POI ([PMID: 38702011](https://pubmed.ncbi.nlm.nih.gov/38702011/)).

Recomputation from the published summary statistics gives Welch t = 3.91, df = 11.8, p = 0.0021, Hedges g = 1.69, a large effect. <i class="fa-triangle-exclamation"></i> The recomputed p does not reproduce the published p = 0.0003, so the original authors used a different test or transformation. The discrepancy is flagged in the manifest and is not reconciled.

The reading that fits both numbers is that AMH reports follicle number and is not a causal intermediate. That removes the low-AMH step from the Rose and Brown chain and re-types the model as a downstream elaboration of the canonical hypothesis, since it still relies on premutation-driven granulosa dysfunction and supplies no alternative upstream trigger. Two caveats: the granulosa samples come from stimulated IVF cycles, and no study measured granulosa AMH mRNA and serum AMH in the same women, so the dissociation is inferred across cohorts.

{{figure:plot_3.png|caption=Cross-cohort synthesis. FXPOI penetrance (35.2 percent in 88 carriers, 34.2 percent in 263) against an 18 percent diagnosis rate, the endocrine separation between carriers with and without POI (FSH 84 vs 7.7 IU/L, AMH 0.08 vs 1.1 ng/mL), and the running tally of five independent replications of the non-monotonic repeat-size curve across 2131 carriers.}}

### 7. <i class="fa-heart-pulse"></i> Penetrance is about a third of carriers, and half of affected women are undiagnosed

Two independent carrier cohorts agree. Mailick 2014 (n = 88 post-menopausal carrier mothers): "Mean age at menopause was 43.1 years, and 35.2% of premutation carriers reported cessation of menses prior to age 40 (premature ovarian failure), but only 18% of carriers had been medically diagnosed by a physician as having Fragile X-associated Primary Ovarian Insufficiency" ([PMID: 25346430](https://pubmed.ncbi.nlm.nih.gov/25346430/)). The Hacettepe registry found 90 of 263 postpubertal premutation females with premature ovarian failure, 34.2 percent ([PMID: 29275276](https://pubmed.ncbi.nlm.nih.gov/29275276/)). Against a general-population POI prevalence near 1 percent, this is roughly 34-fold enrichment with about half of affected carriers undiagnosed, so clinic-ascertained series are enriched for severe or early presentations.

The phenotype is a shift of the whole distribution, not a threshold event in a minority: "the mean age at menopause among PM carriers is reduced compared with noncarriers, even after removing women who reported POF. This suggests that the majority of women with the PM, not just a subset, experience ovarian insufficiency earlier than noncarriers" ([PMID: 25147555](https://pubmed.ncbi.nlm.nih.gov/25147555/)). The same study showed that total burden of five common age-at-menopause SNPs was significantly associated with age at menopause in 72 carriers after adjusting for the premutation allele. The main cis candidate was tested and rejected: adding AGG interruption number to a survival model already containing repeat size and its quadratic term showed no association with age at amenorrhea ([PMID: 30123240](https://pubmed.ncbi.nlm.nih.gov/30123240/)).

The consequence for the mechanism is that the model must explain a graded increase in the rate of follicle loss across almost all carriers, which matches the mouse phenotype of a normal primordial pool depleting faster. It also means penetrance and onset age cannot be used as readouts of RNA toxicity without adjusting for polygenic menopause-timing burden, which no mechanistic study has done.

### 8. <i class="fa-circle-question"></i> Mitochondrial failure is the best candidate for the missing effector step

The seed jumps from sequestration to cell death without naming a killing mechanism. Bioenergetic failure fits the gap. In 42 female premutation carriers aged 24-70 against sex-matched noncarriers, "a generalized bioenergetics impairment was correlated with diagnoses of the PM, FXTAS and its severity, FXPOI and anxiety" ([PMID: 33195422](https://pubmed.ncbi.nlm.nih.gov/33195422/)). The defect scales with repeat length: in carrier fibroblasts the OXPHOS deficit "strongly correlated with the extent of the CGG expansion, with more severe deficits observed in cell lines carrying higher CGG number" ([PMID: 27089882](https://pubmed.ncbi.nlm.nih.gov/27089882/)). Fibroblasts from 31 carriers against 25 controls showed increased mitochondrial ROS, impaired Complex I activity, lower MIA40, increased mtDNA deletions and increased oxidative-nitrative damage, with recovery on superoxide or hydroxyl radical scavengers ([PMID: 27385396](https://pubmed.ncbi.nlm.nih.gov/27385396/)). Respiratory capacity is compromised in fibroblasts but not in blood ([PMID: 27771901](https://pubmed.ncbi.nlm.nih.gov/27771901/)).

Granulosa cells are among the most bioenergetically demanding cells in the body during antral growth, which makes them a plausible site for a generalized OXPHOS deficit to become lethal. <i class="fa-triangle-exclamation"></i> Every one of those measurements is in fibroblasts, lymphocytes, plasma or brain. None is in ovary, granulosa cells or oocytes, so the ovarian link is inferred. The FXPOI association in [PMID: 33195422](https://pubmed.ncbi.nlm.nih.gov/33195422/) is one cell in a correlation matrix across many phenotypes with no stated multiplicity correction and no effect size reported for that specific pair. The scavenger rescue is the only existing pharmacological handle anywhere in this model.

### 9. <i class="fa-circle-xmark"></i> The extension below 55 repeats failed replication, which bounds the hypothesis

Gleicher 2009 reported that "Every decrease by five CGG repeats in group A increased the likelihood of diminished ovarian reserve by 40%, while every increase by five CGG repeats in group C increased risk by 50% (both P < 0.002)" in 316 infertility patients ([PMID: 19778484](https://pubmed.ncbi.nlm.nih.gov/19778484/)), and built this into a model of FMR1 as a regulator of ovarian recruitment with a normal range of 26-34 CGG ([PMID: 20955631](https://pubmed.ncbi.nlm.nih.gov/20955631/)). A larger age-controlled study of 602 women with normal-range alleles found that "No significant correlation or association was found between any allele length or genotype, with any of the reproductive parameters or with incidence of DOR at any age (p > 0.05)" ([PMID: 27189053](https://pubmed.ncbi.nlm.nih.gov/27189053/)).

This bounds rather than challenges the seed. A continuous ovarian effect below 55 repeats, where no expanded transcript and no RNA foci exist, would have favoured an FMRP-dosage mechanism. The negative result is weakly consistent with the RNA framing and makes a subtype restriction: FXPOI claims do not apply to normal or intermediate alleles.

### 10. <i class="fa-database"></i> Three verified source-level absences

All three queries ran live on 2026-12-05 with responses saved to the bundle.

GenCC full submission export (29,441,289 bytes, 31,856 rows) carries 16 FMR1 submissions. Four concern premature ovarian failure 1 (MONDO:0010706): Ambry Genetics Strong, Labcorp/Invitae Strong, G2P Definitive, Orphanet Supportive. ClinGen submits FMR1 for fragile X syndrome (Definitive) and no FMR1-POF1 record appears. The Orphanet FMR1-POF1 record carries mode of inheritance "Autosomal recessive" for an X-linked gene, a probable curation error.

ClinicalTrials.gov API v2: `query.cond="fragile X primary ovarian insufficiency"` returns 1 study, NCT01187524, observational, status TERMINATED. `query.term="FXPOI"` returns 0. `query.term="FMR1 premutation"` returns 9, of which the only interventional study is NCT05233579, a sulforaphane trial in FXTAS. PubMed with a publication-type filter for trials in FXPOI returns 0.

NCBI GEO DataSets: `FMR1 AND premutation AND (ovary OR ovarian OR granulosa)` returns 3 records, all human blood or plasma (GSE181018 plasma miRNA n = 17; GSE48902 blood expression n = 24; GSE48873 blood expression n = 15). No ovarian, granulosa or oocyte dataset exists. The literature audit quantifies the same asymmetry: 17 ovarian against 138 neural records for the RAN arm, 4 against 38 for RNA foci and sequestration.

---

## Evidence matrix

| Citation | Evidence type | Stance | Mechanistic claim tested | Key finding | Subtype or context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [32483686](https://pubmed.ncbi.nlm.nih.gov/32483686/) | Human clinical | Supports | Expanded transcript, not FMRP loss, carries the deficit | AMH 1.9 vs 4.0 ng/mL (p=0.0167); FSH dose 2740 vs 1944 IU (p=0.0069); MII 7.1 vs 6.6 (p=0.871) | PM vs FM, PGT cycles | High for direction. n=30 women, single centre, both arms PGT-selected, AMH is a surrogate |
| [36112470](https://pubmed.ncbi.nlm.nih.gov/36112470/) | Human clinical plus in vitro | Supports | CGG transcript sequesters a protein in granulosa cells | Sam68 sequestered in GCs; FSHR dysregulation proposed | PM carrier granulosa | High for sequestration, moderate for the FSHR limb (protein level inferred) |
| [36250920](https://pubmed.ncbi.nlm.nih.gov/36250920/) | In vitro | Supports, qualifies RAN arm | RNA arm alone kills granulosa cells | Intranuclear RNA aggregates cause GC death independent of FMRpolyG | Granulosa cell model | High. Ectopic expression, not endogenous allele |
| [22914733](https://pubmed.ncbi.nlm.nih.gov/22914733/) | Model organism | Supports | Premutation RNA is sufficient for POI | Fewer growing follicles, impaired fertility, reduced ovarian Akt and mTOR phosphorylation | Transgenic mouse | High for sufficiency. Transgene dose may exceed human |
| [22470123](https://pubmed.ncbi.nlm.nih.gov/22470123/) | Model organism | Supports | Defect is ovary-intrinsic and post-establishment | Normal primordial pool, faster loss of all follicle classes | CGG130 knock-in | High |
| [26965313](https://pubmed.ncbi.nlm.nih.gov/26965313/) | Model organism | Qualifies | Is FMRpolyG necessary in the ovary? | Ovarian pathology without any RAN product; abnormal granulosa and oocyte mitochondria | Knock-in mouse | High. RAN arm shown dispensable in mouse |
| [26537920](https://pubmed.ncbi.nlm.nih.gov/26537920/) | Human plus model organism | Supports RAN arm weakly | FMRpolyG inclusions in ovary | Intranuclear FMRpolyG and ubiquitin inclusions in one FXPOI ovary; also pituitary inclusions | 1 FXPOI ovary, 2 controls | Low. n=1 human, no quantification against follicle loss |
| [32101156](https://pubmed.ncbi.nlm.nih.gov/32101156/) | Human clinical | Supports RAN arm | FMRpolyG in the correct cell type | Aggregates in mural GCs of 6/6 carriers, 0/5 controls | PM carrier granulosa | Moderate. Small n, no link to follicle outcome |
| [29981579](https://pubmed.ncbi.nlm.nih.gov/29981579/) | Human clinical | Supports | Elevated, repeat-dependent transcript in ovarian tissue | FMR1 mRNA in GCs increases with CGG length | n=229 COH patients | High for the premise |
| [34238973](https://pubmed.ncbi.nlm.nih.gov/34238973/) | Human clinical | Qualifies, refutes competing model | AMH and FSHR output per granulosa cell | AMH mRNA 3.5 vs 0.97 (published p=0.0003, recomputed p=0.0021); FSHR mRNA 5.6 vs 2.7 (p=0.02) | PM carrier mural GCs | Moderate. n=12 vs 17, stimulated cycles, published p not reproduced |
| [15608041](https://pubmed.ncbi.nlm.nih.gov/15608041/) | Human clinical | Qualifies | Dose-response shape | Risk plateaus or decreases at >=100 repeats | n=507 | High |
| [16251893](https://pubmed.ncbi.nlm.nih.gov/16251893/) | Human clinical | Qualifies | Dose-response shape | Nonlinear; mid-size premutations at greatest risk | n=70 | Moderate, small n |
| [17588953](https://pubmed.ncbi.nlm.nih.gov/17588953/) | Human clinical | Qualifies | Dose-response shape | 80-100 repeat group at highest risk across cycle traits, subfertility, DZ twinning | n=948 | High |
| [25346430](https://pubmed.ncbi.nlm.nih.gov/25346430/) | Human clinical | Qualifies, contextualises | Dose-response shape and penetrance | Curvilinear CGG and menopause association; 35.2% POF, 18% diagnosed | n=88 carrier mothers | Moderate. Self-reported menses, ascertained through transmission |
| [30123240](https://pubmed.ncbi.nlm.nih.gov/30123240/) | Human clinical | Qualifies | Quadratic term and AGG modifier | Repeat size and its square both p<0.0001; AGG pattern not associated | n=1068 | High |
| [11449488](https://pubmed.ncbi.nlm.nih.gov/11449488/) | Human clinical | Supports premise, qualifies | mRNA and FMRP across the premutation | 2.1-fold mRNA elevation at 55-100 repeats (p=3.9e-3); FMRP declines with repeat size | Blood | High |
| [21818263](https://pubmed.ncbi.nlm.nih.gov/21818263/) | Human clinical | Supports premise | mRNA vs repeat length | Highly significant correlation in both sexes | Blood | Moderate. Snippet failed automated validation, re-check before curation |
| [24591415](https://pubmed.ncbi.nlm.nih.gov/24591415/) | Human clinical | Supports candidate modifier | Methylation at upper premutation range | Repeat number correlates with percent methylation and mRNA | Blood, 17 PM males | Moderate. Blood only, male, snippet failed automated validation |
| [25147555](https://pubmed.ncbi.nlm.nih.gov/25147555/) | Human clinical | Qualifies | Is FXPOI a threshold event? | Mean menopause age reduced in all carriers after removing POF cases; polygenic SNP burden associated | ~1300 women | High |
| [32377997](https://pubmed.ncbi.nlm.nih.gov/32377997/) | Review-level model | Competing, re-typed as downstream | Accelerated primordial activation via low AMH | Central step requires diminished AMH production | Review and theory | Review-level support. Central step contradicted by PMID 34238973 |
| [27189053](https://pubmed.ncbi.nlm.nih.gov/27189053/) | Human clinical | Bounds scope | FMR1 effect below 55 repeats | No association of any allele length or genotype with any reproductive parameter (p>0.05) | n=602 normal-range | High. Failed replication of PMID 19778484 |
| [19778484](https://pubmed.ncbi.nlm.nih.gov/19778484/) | Human clinical | Competing, failed replication | Normal-range FMR1 dose effect | 40-50% change in DOR risk per 5 repeats (P<0.002) | n=316 infertility clinic | Low after replication failure |
| [20101683](https://pubmed.ncbi.nlm.nih.gov/20101683/) | Human clinical | Refutes an FMRP-dose modifier | Does XCI skewing determine POF in carriers? | Median XCI 68% with POF vs 67% without; skewing 18.9% vs 17.2% | n=101, blood | High for blood. Ovarian XCI untested |
| [28826600](https://pubmed.ncbi.nlm.nih.gov/28826600/) | Human in vitro | Qualifies seed clause | Is FMRP present in ovary? | FMRP expressed mainly in human ovarian GCs; AKT and mTOR interaction | Human GCs | Moderate |
| [25147583](https://pubmed.ncbi.nlm.nih.gov/25147583/) | Review of model systems | Qualifies seed clause | FMRP function in the ovary | FMRP highly expressed in oocytes, important for folliculogenesis | Rodent models | Review-level support |
| [33195422](https://pubmed.ncbi.nlm.nih.gov/33195422/) | Human clinical | Supports candidate effector | Bioenergetic failure and FXPOI | Generalized bioenergetics impairment correlated with FXPOI diagnosis | 42 female carriers | Moderate. Correlation matrix, no multiplicity correction stated |
| [27089882](https://pubmed.ncbi.nlm.nih.gov/27089882/) | In vitro | Supports candidate effector | Does the defect scale with repeat length? | OXPHOS deficit strongly correlated with CGG expansion | Carrier fibroblasts | Moderate. Not ovarian tissue |
| [27385396](https://pubmed.ncbi.nlm.nih.gov/27385396/) | In vitro | Supports candidate effector | Is the defect reversible? | ROS up, Complex I down, MIA40 down, mtDNA deletions up; rescued by radical scavengers | 31 carrier vs 25 control fibroblasts | Moderate. Only pharmacological handle in the model |
| [27771901](https://pubmed.ncbi.nlm.nih.gov/27771901/) | In vitro | Qualifies candidate effector | Tissue specificity of the bioenergetic defect | Respiratory capacity compromised in fibroblasts, no difference in blood | FXTAS carriers | Moderate. Explains why blood assays may miss it |
| [29275276](https://pubmed.ncbi.nlm.nih.gov/29275276/) | Human clinical | Contextualises | Penetrance | 90/263 postpubertal carriers with POF (34.2%) | Turkish registry | Moderate. Registry ascertainment |
| [38702011](https://pubmed.ncbi.nlm.nih.gov/38702011/) | Human clinical | Contextualises | Endocrine separation | POI in 33/63 (52.4%) at median age 30, FSH 84 IU/L, AMH 0.08 ng/mL | 63 carriers, median 83 CGG | Moderate. Specialist referral centre |
| [34568938](https://pubmed.ncbi.nlm.nih.gov/34568938/) | Human clinical | Cannot test | PM vs FM ovarian reserve | Eligibility required AMH>1 and AFC>10, so reserve differences are designed out | 16 PM vs 22 FM, 95 cycles | Informative only about design |
| [20713414](https://pubmed.ncbi.nlm.nih.gov/20713414/) | Human clinical | Supports weakly | Ovarian dysfunction in FMR1 carriers | 6788 vs 4360 IU, 9.8 vs 14 oocytes, 13% vs 1% cancellation | 27 FMR1 carriers vs controls | Moderate. PM and FM pooled, cannot test direction |

---

## Mechanistic model and interpretation

The chain below shows where the literature is strong, where links are inferred, and where steps are missing. Dashed edges are uncertain or unmeasured in ovarian tissue.

```dot
digraph fxpoi {
  rankdir=TB;
  "55-200 CGG\npremutation allele" -> "Escapes full\nhypermethylation";
  "Escapes full\nhypermethylation" -> "Elevated FMR1 mRNA\nin granulosa cells\nPMID 29981579";
  "Elevated FMR1 mRNA\nin granulosa cells\nPMID 29981579" -> "Nuclear CGG\nRNA foci";
  "Nuclear CGG\nRNA foci" -> "Sam68 sequestration\nin granulosa cells\nPMID 36112470";
  "Nuclear CGG\nRNA foci" -> "RAN translation\nFMRpolyG\nPMID 26537920, n=1" [style=dashed];
  "Sam68 sequestration\nin granulosa cells\nPMID 36112470" -> "FSHR transcript\nmaturation defect" [style=dashed];
  "Sam68 sequestration\nin granulosa cells\nPMID 36112470" -> "MISSING STEP\nwhat kills the cell" [style=dashed];
  "RAN translation\nFMRpolyG\nPMID 26537920, n=1" -> "MISSING STEP\nwhat kills the cell" [style=dashed];
  "MISSING STEP\nwhat kills the cell" -> "Mitochondrial failure\nOXPHOS, ROS, mtDNA\nPMID 33195422, 27089882" [style=dashed];
  "Mitochondrial failure\nOXPHOS, ROS, mtDNA\nPMID 33195422, 27089882" -> "Granulosa cell death\nPMID 36250920";
  "Granulosa cell death\nPMID 36250920" -> "Accelerated loss of\nall follicle classes\nPMID 22470123";
  "FSHR transcript\nmaturation defect" -> "Diminished ovarian\nresponse to FSH\nPMID 32483686";
  "Accelerated loss of\nall follicle classes\nPMID 22470123" -> "Follicle pool\ndepletion";
  "Follicle pool\ndepletion" -> "Low serum AMH\n0.08 ng/mL\nPMID 38702011";
  "Follicle pool\ndepletion" -> "Hypergonadotropic\nhypogonadism\nFSH 84 IU/L";
  "Hypergonadotropic\nhypogonadism\nFSH 84 IU/L" -> "FXPOI before age 40\n34-35% of carriers";
  "Unnamed modifier u(n)\nfalls 8-21% per 10 rpt" -> "Nuclear CGG\nRNA foci" [style=dashed];
  "Rising promoter\nmethylation above\n100 CGG" -> "Unnamed modifier u(n)\nfalls 8-21% per 10 rpt" [style=dashed];
  "Polygenic menopause\ntiming SNPs\nPMID 25147555" -> "FXPOI before age 40\n34-35% of carriers" [style=dashed];
}
```

**Strong links.** Premutation to elevated granulosa FMR1 mRNA. Expanded RNA to granulosa cell death. Granulosa death to accelerated depletion of all follicle classes. Depletion to hypergonadotropic hypogonadism.

**Inferred links.** Sam68 sequestration to FSHR protein loss, where the mRNA measurement goes the other way. FMRpolyG to ovarian pathology, one human case and dispensable in mouse. Mitochondrial failure to granulosa death in carriers, never measured in ovary.

**Missing steps.** The effector between sequestration and cell death. The identity of the modifier u(n) that produces the 70-100 CGG peak. Whether the pituitary inclusions reported in the same study as the ovarian ones contribute anything to the endocrine phenotype.

### Claim-level verdict

| Claim in the seed hypothesis | Verdict |
|---|---|
| Premutation allele escapes hypermethylation and is transcribed at elevated levels | <i class="fa-circle-check"></i> Established, measured in granulosa cells |
| Expanded-CGG FMR1 mRNA is toxic in the ovary | <i class="fa-circle-check"></i> Established in granulosa cells and two mouse models |
| Nuclear RNA foci form and sequester CGG-binding proteins in the ovary | <i class="fa-circle-check"></i> Established for Sam68; other partners not identified in ovary |
| RAN translation into FMRpolyG occurs in the ovary | <i class="fa-scale-balanced"></i> Emerging: present in 6/6 carrier granulosa samples, dispensable in mouse |
| RAN translation contributes causally to FXPOI | <i class="fa-circle-question"></i> Speculative in ovary, n=1 human, no perturbation test |
| Convergence on granulosa cell dysfunction and death | <i class="fa-circle-check"></i> Established as an outcome, effector step unnamed |
| Accelerated follicle pool depletion from a normal starting pool | <i class="fa-circle-check"></i> Established in mouse, consistent with human endocrine data |
| Hypergonadotropic hypogonadism before age 40 | <i class="fa-circle-check"></i> Established, 34-35 percent penetrance |
| Toxicity increases with repeat length across 55-200 | <i class="fa-circle-xmark"></i> Contradicted above 100 CGG by 5 cohorts, 2131 carriers |
| "FXPOI is not an FMRP-deficiency phenotype" | <i class="fa-scale-balanced"></i> Correct in direction, overstated as written; restrict to 55-100 CGG |

{{figure:plot_5.png|caption=Claim-level verdicts for the canonical model, scored 0 to 5 on direct ovarian evidence and assigned to established, emerging, speculative in ovary or contradicted, alongside the 22-row machine-readable evidence matrix assembled for curation.}}

---

## Evidence base

The report rests on 87 records reviewed across 5 iterations, of which 32 carry specific claims in the evidence matrix above. The primary-literature core is nine human ovarian studies ([PMID: 32483686](https://pubmed.ncbi.nlm.nih.gov/32483686/), [PMID: 36112470](https://pubmed.ncbi.nlm.nih.gov/36112470/), [PMID: 34238973](https://pubmed.ncbi.nlm.nih.gov/34238973/), [PMID: 32101156](https://pubmed.ncbi.nlm.nih.gov/32101156/), [PMID: 29981579](https://pubmed.ncbi.nlm.nih.gov/29981579/), [PMID: 38702011](https://pubmed.ncbi.nlm.nih.gov/38702011/), [PMID: 34568938](https://pubmed.ncbi.nlm.nih.gov/34568938/), [PMID: 20713414](https://pubmed.ncbi.nlm.nih.gov/20713414/), [PMID: 26537920](https://pubmed.ncbi.nlm.nih.gov/26537920/)), four model-organism studies ([PMID: 22914733](https://pubmed.ncbi.nlm.nih.gov/22914733/), [PMID: 22470123](https://pubmed.ncbi.nlm.nih.gov/22470123/), [PMID: 26965313](https://pubmed.ncbi.nlm.nih.gov/26965313/), [PMID: 36250920](https://pubmed.ncbi.nlm.nih.gov/36250920/)), six epidemiological cohorts ([PMID: 15608041](https://pubmed.ncbi.nlm.nih.gov/15608041/), [PMID: 16251893](https://pubmed.ncbi.nlm.nih.gov/16251893/), [PMID: 17588953](https://pubmed.ncbi.nlm.nih.gov/17588953/), [PMID: 25346430](https://pubmed.ncbi.nlm.nih.gov/25346430/), [PMID: 30123240](https://pubmed.ncbi.nlm.nih.gov/30123240/), [PMID: 29275276](https://pubmed.ncbi.nlm.nih.gov/29275276/)) and four bioenergetic studies ([PMID: 33195422](https://pubmed.ncbi.nlm.nih.gov/33195422/), [PMID: 27089882](https://pubmed.ncbi.nlm.nih.gov/27089882/), [PMID: 27385396](https://pubmed.ncbi.nlm.nih.gov/27385396/), [PMID: 27771901](https://pubmed.ncbi.nlm.nih.gov/27771901/)).

Two items are review-level and labelled as such. [PMID: 32377997](https://pubmed.ncbi.nlm.nih.gov/32377997/) is a theoretical synthesis supplying the main competing ovarian model, used here for its explicit causal statement rather than for data. [PMID: 25147583](https://pubmed.ncbi.nlm.nih.gov/25147583/) synthesises rodent model-system evidence for FMRP function in the ovary, used to qualify the seed's exclusionary clause.

The seed's own two references remain correctly graded. [PMID: 17618523](https://pubmed.ncbi.nlm.nih.gov/17618523/) establishes the mRNA toxicity paradigm for FXTAS and is INDIRECT for the ovary; the ovarian demonstrations found in this search ([PMID: 36112470](https://pubmed.ncbi.nlm.nih.gov/36112470/), [PMID: 36250920](https://pubmed.ncbi.nlm.nih.gov/36250920/), [PMID: 22914733](https://pubmed.ncbi.nlm.nih.gov/22914733/)) now supply the DIRECT evidence that the seed lacked. [PMID: 25954027](https://pubmed.ncbi.nlm.nih.gov/25954027/) supplies the RAN arm from Drosophila and transfected-cell FXTAS models, and the ovarian counterpart remains n = 1.

What the evidence base does not contain: any ovarian omics dataset, any interventional trial, any measurement of mitochondrial function in ovarian tissue from carriers, any FSHR protein measurement in the same cells where its mRNA was raised, and any cohort reporting penetrance stratified by repeat size with a polygenic covariate.

---

## Limitations and knowledge gaps

| ID | Gap | Scope | Why it matters | What was checked | What would resolve it |
|---|---|---|---|---|---|
| G1 | The effector between protein sequestration and granulosa cell death is unnamed | Core causal chain | Without it the model cannot predict which cells die or be targeted pharmacologically | PubMed searches on oxidative stress and mitochondria succeeded on retry (8 results); all bioenergetic data is in fibroblasts, lymphocytes, plasma or brain | Respirometry, mtDNA deletion load and ROS in mural granulosa cells discarded at oocyte retrieval from carriers vs matched noncarriers |
| G2 | The identity of u(n), the modifier falling 8-21 percent per 10 repeats | Dose-response above 100 CGG | Without it the canonical model predicts the wrong risk maximum | Methylation vs repeat number measured in blood in 17 PM males ([PMID: 24591415](https://pubmed.ncbi.nlm.nih.gov/24591415/)); never in ovary | Allele-specific methylation and active-X allele assay in granulosa cells across 60-180 CGG |
| G3 | FSHR mRNA is up while FSHR protein is inferred down | Granulosa effector limb | Two papers point in opposite directions at the same node | Both measurements located ([PMID: 36112470](https://pubmed.ncbi.nlm.nih.gov/36112470/), [PMID: 34238973](https://pubmed.ncbi.nlm.nih.gov/34238973/)), never made in the same cells | FSHR precursor transcript, mature transcript and surface protein in the same carrier granulosa samples |
| G4 | The RAN arm in ovary is n = 1 human | RAN-translation arm | Determines whether FMRpolyG is a node or an epiphenomenon in the ovary | 17 ovarian vs 138 neural PubMed records; mouse shows it is dispensable ([PMID: 26965313](https://pubmed.ncbi.nlm.nih.gov/26965313/)) | FMRpolyG immunohistochemistry in a series of FXPOI ovaries with inclusion burden regressed on follicle count |
| G5 | Pituitary inclusions are unaddressed by the hypothesis | Anatomical scope | A central contribution would change the causal graph | Reported in the same study as the ovarian inclusions ([PMID: 26537920](https://pubmed.ncbi.nlm.nih.gov/26537920/)), single subject; argued against as a primary cause by FSH of 84 IU/L | FSH glycosylation and pulsatility studies in carriers; gonadotroph histology in a case series |
| G6 | No ovarian omics dataset exists | Data absence | Blocks any computational test of the model's transcriptional predictions | NCBI GEO, db=gds, 2026-12-05, `FMR1 AND premutation AND (ovary OR ovarian OR granulosa)`, 3 hits all blood or plasma | Deposit granulosa RNA-seq from carriers undergoing retrieval |
| G7 | No interventional trial in FXPOI | Treatment absence | No mechanism of action has been tested in the ovarian phenotype | ClinicalTrials.gov API v2 (`query.term="FXPOI"` = 0; `query.cond="fragile X primary ovarian insufficiency"` = 1 terminated observational) and PubMed trial-type filter = 0, both 2026-12-05 | A scavenger or antioxidant trial with AMH and AFC endpoints, stratified by repeat size |
| G8 | No ClinGen gene-disease validity record for FMR1-POF1; Orphanet records autosomal recessive inheritance for an X-linked gene | Curation absence and probable error | Affects downstream consumers of GenCC | GenCC submissions export, 2026-12-05, 16 FMR1 rows inspected | ClinGen curation of FMR1-POF1; correction request to Orphanet |
| G9 | The DNA damage response alternative in the premutation ovary was never searched | Alternative mechanism | Cannot be ruled in or out | Query U4 returned zero records because of query length, which proves nothing. Labelled **unverified**, not an absence | Shortened PubMed query, then primary assays for gamma-H2AX and 53BP1 foci in carrier granulosa cells |
| G10 | Published p = 0.0003 for granulosa AMH does not reproduce | Statistical provenance | The effect is large either way (Hedges g = 1.69) but the test used is unknown | Welch recomputation from published means, SDs and group sizes | Author correspondence or access to the individual-level values |
| G11 | X-inactivation was measured in blood, not ovary | FMRP-dose arm | A clean blood negative does not exclude tissue-specific skewing | n = 101, median XCI 68 vs 67 percent ([PMID: 20101683](https://pubmed.ncbi.nlm.nih.gov/20101683/)) | HUMARA or allele-specific expression in granulosa cells from carriers with and without POI |
| G12 | Penetrance and curvilinearity are established in different samples | Epidemiology | Repeat-size-stratified penetrance has never been reported | Both cohort sets located and tabulated | A single cohort reporting penetrance by repeat-size stratum with polygenic menopause score as a covariate |

Three limitations apply across the whole report. Every human ovarian measurement comes from IVF or PGT populations, which select for preserved ovarian function. Penetrance estimates rest on self-reported cessation of menses. <i class="fa-triangle-exclamation"></i> The snippets attributed to [PMID: 24591415](https://pubmed.ncbi.nlm.nih.gov/24591415/) and [PMID: 21818263](https://pubmed.ncbi.nlm.nih.gov/21818263/) failed automated validation against the stored abstracts and must be re-checked against the source text before any curator enters them.

---

## Alternative models

| Model | Relation to the seed | Status |
|---|---|---|
| Accelerated primordial follicle activation via diminished AMH ([PMID: 32377997](https://pubmed.ncbi.nlm.nih.gov/32377997/)) | Downstream consequence, re-typed from competitor | Central step contradicted: granulosa AMH mRNA is 3.6-fold raised in carriers ([PMID: 34238973](https://pubmed.ncbi.nlm.nih.gov/34238973/)). The slowed-granulosa-mitosis and antral-atresia components remain compatible |
| Partial FMRP deficiency at the top of the premutation range | Parallel mechanism within 100-200 CGG | FMRP declines across the premutation ([PMID: 11449488](https://pubmed.ncbi.nlm.nih.gov/11449488/)) and is expressed in human granulosa cells ([PMID: 28826600](https://pubmed.ncbi.nlm.nih.gov/28826600/)). Bounded by the full-mutation result ([PMID: 32483686](https://pubmed.ncbi.nlm.nih.gov/32483686/)) |
| Mitochondrial and oxidative failure | Downstream effector that fills the missing step | Emerging. Correlated with FXPOI in 42 carriers, scales with CGG, never measured in ovary |
| Polygenic menopause-timing modifiers | Parallel, acts on onset age | Confirmed: five menopause SNPs associated with age at menopause in 72 carriers after adjusting for the premutation ([PMID: 25147555](https://pubmed.ncbi.nlm.nih.gov/25147555/)) |
| AGG interruptions as a cis modifier | Alternative upstream modifier | <i class="fa-circle-xmark"></i> Tested and rejected ([PMID: 30123240](https://pubmed.ncbi.nlm.nih.gov/30123240/)) |
| X-inactivation skewing | Upstream modifier of FMRP and transcript dose | <i class="fa-circle-xmark"></i> Clean negative in blood, 68 vs 67 percent, n = 101 ([PMID: 20101683](https://pubmed.ncbi.nlm.nih.gov/20101683/)). Ovarian XCI untested |
| Central (pituitary) premutation toxicity | Parallel anatomical mechanism | Open. Inclusions reported in one FXTAS pituitary ([PMID: 26537920](https://pubmed.ncbi.nlm.nih.gov/26537920/)). Argued against as a primary cause by FSH of 84 IU/L in FXPOI ([PMID: 38702011](https://pubmed.ncbi.nlm.nih.gov/38702011/)) |
| FMR1 normal-range dose model ([PMID: 20955631](https://pubmed.ncbi.nlm.nih.gov/20955631/)) | Alternative, outside the seed's repeat range | <i class="fa-circle-xmark"></i> Failed replication in n = 602 ([PMID: 27189053](https://pubmed.ncbi.nlm.nih.gov/27189053/)) |
| DNA damage response in the premutation oocyte | Unknown relation | <i class="fa-circle-question"></i> Never successfully searched. Labelled unverified, not absent |

---

## Data and tool use

### Sources

| Source | Accession or URI | Version or snapshot | Retrieval date | Status | Query, filters, comparison | Resolved and relevant |
|---|---|---|---|---|---|---|
| GenCC submissions export | `https://search.thegencc.org/download/action/submissions-export-csv` | Live snapshot, 29,441,289 bytes, 31,856 rows | 2026-12-05 | Accessed | Filter `gene_symbol == "FMR1"` (16 rows) and disease titles containing "ovarian" | Yes. FMR1-POF1 records present |
| ClinicalTrials.gov | API v2 `/api/v2/studies` | Live | 2026-12-05 | Accessed, negative | `query.cond="fragile X primary ovarian insufficiency"` (1); `query.term="FXPOI"` (0); `query.term="FMR1 premutation"` (9); a general POI result set (produced, excluded) | Yes. No interventional FXPOI trial |
| NCBI GEO DataSets | E-utilities `esearch` and `esummary`, `db=gds` | Live | 2026-12-05 | Accessed, negative for ovarian tissue | `FMR1 AND premutation AND (ovary OR ovarian OR granulosa)` returns 3, all blood or plasma | Yes. GSE181018, GSE48902, GSE48873 resolved; none ovarian |
| PubMed via E-utilities | `esearch.fcgi`, `db=pubmed` | Live | 2026-12-05 | Accessed | 8 count-only queries with explicit field tags, ovarian vs neural context per hypothesis arm | Yes |
| PubMed via `search_pubmed` | NCBI E-utilities backend | Live | 2026-12-05 | Accessed. 21 queries succeeded, 6 unresolved | Full log in `logs/pubmed_search_log.md`, including the 6 zero-return queries labelled unresolved for query-length reasons | Yes |
| EBI OLS4 | `https://www.ebi.ac.uk/ols4/api` | Live | 2026-12-05 | Failed, then accessed on retry | 6 ontology terms for curation leads. First attempt ReadTimeout at 30 s, retry at 45 s resolved all 6 | Yes |
| Published summary statistics | PMIDs 34238973, 32483686, 11449488, 38702011, 25346430, 29275276 | As published | 2026-12-05 | Accessed via abstracts | Means, SDs and group sizes extracted for recomputation | Yes |

### Analyses

| ID | Input | Method | Output | Outcome |
|---|---|---|---|---|
| A1 | GenCC CSV, ClinicalTrials.gov v2, NCBI E-utilities | `code/01_source_availability_queries.py`. pandas filtering, HTTP GET with recorded status codes and counts | `tables/gencc_FMR1_submissions.csv`, `tables/gencc_POI_titled_entries.csv`, `tables/clinicaltrials_*.csv`, `tables/geo_dataset_availability.csv`, `tables/geo_hits_detail.csv`, `tables/pubmed_evidence_audit.csv`, `figures/fig1_evidence_base_audit.png` | <i class="fa-circle-check"></i> Succeeded |
| A2 | Published mRNA anchors ([PMID: 11449488](https://pubmed.ncbi.nlm.nih.gov/11449488/)), 5-cohort peak location | `code/02_repeat_length_constraint_model.py`. R(n) = mRNA(n)^alpha times u(n), solve dlogR/dn = 0 at the peak, logistic u(n) scenarios A to D. Deterministic, no random seed | `tables/repeat_length_model.json`, `tables/required_u_decline.csv`, `figures/fig2_repeat_length_constraint_model.png` | <i class="fa-circle-check"></i> Succeeded. A constraint model, not a fit to individual-level data |
| A3 | Published summary statistics from PMIDs 34238973, 32483686, 38702011, 25346430, 29275276 | `code/03_cohort_synthesis_and_natural_experiment.py`. Welch t-test recomputation, Hedges g with the (1 - 3/(4(n1+n2)-9)) correction, ratio arithmetic | `tables/amh_granulosa_recompute.json`, `tables/endocrine_separation.csv`, `tables/penetrance_cohorts.csv`, `tables/curvilinearity_replications.csv`, `tables/full_mutation_natural_experiment.csv`, `figures/fig3_*.png`, `figures/fig4_*.png` | <i class="fa-scale-balanced"></i> Partial. Recomputed p = 0.0021 does not match published p = 0.0003; discrepancy flagged in the manifest, not reconciled |
| A4 | EBI OLS4 | HTTP GET per term, retry at 45 s after an initial ReadTimeout | `logs/ols4_ontology_log.json` | <i class="fa-circle-check"></i> Succeeded on retry. Both attempts recorded |
| A5 | A public granulosa transcriptome of premutation carriers | Differential expression against noncarriers | None | <i class="fa-circle-xmark"></i> **Skipped, never run.** No such public dataset exists (GEO query in A1 returned blood and plasma only). This analysis is not described anywhere in this report as performed |
| A6 | 32 PMIDs with stance assignments | `code/03`. Evidence matrix assembly and claim scoring on a 0 to 5 scale | `tables/evidence_matrix.csv`, `tables/claim_status.csv`, `figures/fig5_claim_status.png` | <i class="fa-circle-check"></i> Succeeded |

### Environment and replay

Package versions are recorded in `environment/package_versions.json`. The exact Python interpreter version is **missing**: the executor blocks `sys` and `platform` imports. The same blocklist covers `hashlib`, `io` and `urllib`, so SHA-256 checksums were computed host-side by `code/04_make_manifest.py`, and the GenCC download was checksummed in-executor with a pure-Python FNV-1a 64-bit hash over the first 2 MB. These constraints are recorded in `MANIFEST.yaml` under `environment.blocked_imports_in_executor`.

Replay verification: `python3 code/04_make_manifest.py && sha256sum -c CHECKSUMS.sha256` returns 33 OK.

### Declared fallback

<i class="fa-triangle-exclamation"></i> The intended ovarian transcriptome reanalysis (A5) could not run because no public FMR1 premutation ovarian, granulosa or oocyte dataset exists. The fallback used was recomputation from published summary statistics (A3) plus a structural-consistency model (A2). The resulting limitation: no claim in this report rests on primary ovarian omics data, and the AMH, FSHR and mitochondrial claims are limited to what the original authors reported plus arithmetic on their published numbers.

### Artifacts external, local-only or not produced

- The 29 MB GenCC raw download is external, recorded by URL and FNV-1a64 checksum in `MANIFEST.yaml`, deliberately not bundled.
- `clinicaltrials_cond_POI_all.csv` was produced and is local-only, excluded as a general POI result set with no FMR1 content.
- No patient-level or controlled-access data was accessed at any point, and no credentials or signed URLs are recorded.
- `final_report.md` is external to the bundle and is not checksummed there.
- Record counts for the first 14 `search_pubmed` calls were not retained in a machine-readable log at the time and are marked "not retained" rather than back-filled from memory.

---

## Proposed follow-up experiments and actions

**T1. <i class="fa-vial"></i> Granulosa bioenergetics in carriers.** Mural granulosa cells are discarded at every oocyte retrieval. Collect them from 20 premutation carriers stratified at 55-85 and 86-150 CGG against 20 matched noncarriers, and measure oxygen consumption rate, Complex I activity, mtDNA deletion load and mitochondrial ROS. The canonical model with a mitochondrial effector predicts a deficit scaling with repeat length within the lower stratum. A flat result removes the only pharmacological handle in the model. This is the cheapest decisive experiment available and it closes G1.

**T2. <i class="fa-dna"></i> Allele-specific methylation and expression in granulosa cells across 60-180 CGG.** Measure, per allele, the fraction carrying an unmethylated premutation allele on the active X. The structural model predicts that fraction falls by 8 to 21 percent per 10 repeats above about 90 CGG. A flat fraction refutes the methylation identity for u(n) and forces the explanation onto RAN efficiency or XCI selection. Closes G2.

**T3. <i class="fa-microscope"></i> FSHR at three levels in the same cells.** Precursor transcript, mature transcript and surface protein in carrier granulosa cells, with Sam68 knockdown and rescue. Resolves the direct conflict between the inferred protein decrease and the measured mRNA increase. Closes G3.

**T4. <i class="fa-flask"></i> Repeat the full-mutation natural experiment without PGT selection.** Recruit premutation and full-mutation women from population or registry sources rather than IVF clinics, matched on age, and measure AMH, AFC and FSH. The PGT-based estimate of a 52 percent AMH deficit is a conservative floor; an unselected cohort gives the true effect size and tests whether selection created it.

**T5. <i class="fa-microscope"></i> FMRpolyG burden against follicle count in a series of FXPOI ovaries.** Replaces the n = 1 human observation. If inclusion burden does not regress on follicle loss, the RAN arm should be demoted from a node to an association in the causal graph. Closes G4.

**T6. <i class="fa-chart-column"></i> Repeat-size-stratified penetrance in one cohort with a polygenic covariate.** Report FXPOI penetrance by repeat-size stratum with the five-SNP menopause score as a covariate. Penetrance and curvilinearity currently come from different samples, so the peak has never been expressed as a penetrance curve. Closes G12.

**T7. <i class="fa-pills"></i> A radical-scavenger pilot with ovarian endpoints.** The scavenger rescue in carrier fibroblasts ([PMID: 27385396](https://pubmed.ncbi.nlm.nih.gov/27385396/)) is the only reported reversal anywhere in this model. A pilot with AMH and AFC endpoints, stratified at 70-100 CGG where penetrance is highest, is the first interventional test the ovarian phenotype has ever had. It depends on T1 returning a positive ovarian bioenergetic deficit. Closes G7.

**T8. <i class="fa-magnifying-glass"></i> Close gap G9.** Run short PubMed queries on the DNA damage response in the premutation ovary. The current zero result is a tool artefact of query length and establishes nothing.

**T9. <i class="fa-database"></i> Deposit and curate.** Deposit granulosa RNA-seq from carriers so that any future computational test of this model is possible (G6), submit an FMR1-POF1 gene-disease validity curation to ClinGen, and report the Orphanet autosomal-recessive inheritance entry for an X-linked gene as a probable error (G8).

---

## Curation leads

All items below are **leads requiring curator verification**, not confirmed KB entries.

### Candidate evidence references

Add as SUPPORT, DIRECT, HUMAN_CLINICAL: [PMID: 32483686](https://pubmed.ncbi.nlm.nih.gov/32483686/), snippet "Premutation and full mutation patients were comparable in terms of age, body mass index (BMI), basal FSH, antral follicular count, and cycle length. However, premutation carriers had significantly lower AMH (1.9 versus 4.0 ng/mL, p = 0.0167)."

Add as SUPPORT, DIRECT, HUMAN_CLINICAL and IN_VITRO: [PMID: 36112470](https://pubmed.ncbi.nlm.nih.gov/36112470/), snippet "We show that Sam68 is sequestered in GCs, most likely by interaction with the expanded CGG repeat transcript."

Add as SUPPORT, DIRECT, IN_VITRO, and as a qualifier on the RAN arm: [PMID: 36250920](https://pubmed.ncbi.nlm.nih.gov/36250920/), snippet "these aggregates were able to cause significant granulosa cell death independent of FMRpolyG expression."

Add as QUALIFY, MODEL_ORGANISM: [PMID: 26965313](https://pubmed.ncbi.nlm.nih.gov/26965313/), snippet "does not produce a Repeat Associated Non-ATG Translation (RAN)-translation product, our data lend support to the idea that Fmr1 mRNA with large numbers of CGG-repeats is intrinsically deleterious in the ovary."

Add as QUALIFY, HUMAN_CLINICAL for the dose-response shape: [PMID: 30123240](https://pubmed.ncbi.nlm.nih.gov/30123240/), snippet "As expected, both premutation repeat size and the quadratic form of repeat size (i.e., squared term) were significant in a survival analysis model predicting AAA (p < 0.0001 for both variables)."

Add as COMPETING, REVIEW: [PMID: 32377997](https://pubmed.ncbi.nlm.nih.gov/32377997/), snippet "This acceleration of primordial follicle activation occurs, in part, because of diminished AMH production. AMH production is diminished because of accelerated atresia of early antral follicles."

Add as REFUTE for that competing model's central step: [PMID: 34238973](https://pubmed.ncbi.nlm.nih.gov/34238973/), snippet "At baseline, MGCs of carriers demonstrated significantly higher mRNA expression levels of AMH (3.5 ± 2.2, n = 12 and 0.97 ± 0.5, n = 17, respectively; p = 0.0003)."

<i class="fa-triangle-exclamation"></i> Snippets attributed to [PMID: 24591415](https://pubmed.ncbi.nlm.nih.gov/24591415/) and [PMID: 21818263](https://pubmed.ncbi.nlm.nih.gov/21818263/) failed automated validation against the stored abstracts. **Do not enter either without re-checking the source text.**

### Candidate pathophysiology nodes and edges

New nodes: `granulosa_cell_mitochondrial_dysfunction` (status: emerging, no ovarian measurement); `repeat_length_dependent_allele_silencing` (status: predicted, quantitative constraint attached); `pituitary_FMRpolyG_inclusions` (status: single subject).

New edges: `Sam68_sequestration -> FSHR_transcript_maturation_defect` (status: inferred, conflicting mRNA evidence); `expanded_CGG_RNA -> granulosa_cell_death` (status: established, in vitro); `follicle_pool_depletion -> low_serum_AMH` (re-typed, AMH is a biomarker of follicle number and not a causal intermediate); `polygenic_menopause_SNPs -> age_at_FXPOI_onset` (status: supported modifier).

Edge to demote: `FMRpolyG -> granulosa_cell_death`, from a required step to a parallel, non-necessary contributor.

### Candidate ontology terms

Resolved via EBI OLS4 on 2026-12-05 (responses in `logs/ols4_ontology_log.json`): granulosa cell, mural granulosa cell, oocyte, ovarian follicle atresia, oxidative phosphorylation, mRNA processing. Disease term: MONDO:0010706 (premature ovarian failure 1).

### Candidate subtype restrictions and status changes

Restrict the clause "FXPOI is not an FMRP-deficiency phenotype" to the 55-100 CGG stratum. Restrict all FXPOI mechanistic claims to 55-200 CGG, explicitly excluding normal and intermediate alleles on the basis of the n = 602 failed replication ([PMID: 27189053](https://pubmed.ncbi.nlm.nih.gov/27189053/)). Consider changing the hypothesis status from CANONICAL to CANONICAL_WITH_AMENDMENTS, or retaining CANONICAL with two attached `knowledge_gaps` entries for the dose-response shape and the missing effector step.

### Candidate knowledge_gaps entries

`gap_repeat_length_risk_peak`: the canonical chain predicts a monotone risk curve; five cohorts covering 2131 carriers place the maximum at 70-100 CGG. A modifier falling 8-21 percent per 10 repeats is required and is unnamed.

`gap_granulosa_death_effector`: no named mechanism links protein sequestration to granulosa cell death. Mitochondrial failure is the leading candidate and has never been measured in ovarian tissue.

`gap_fshr_direction_conflict`: FSHR mRNA is raised in carrier granulosa cells while FSHR protein is inferred to be reduced. The two have never been measured in the same cells.

`gap_ran_arm_ovarian_n1`: the only human ovarian evidence for FMRpolyG is one FXPOI ovary against two controls, and the arm is dispensable in mouse.

`gap_pituitary_alternative`: FMRpolyG inclusions were reported in a pituitary in the same study, and the hypothesis does not address a central contribution.

`gap_no_ovarian_omics`: NCBI GEO, db=gds, 2026-12-05, query `FMR1 AND premutation AND (ovary OR ovarian OR granulosa)`, 3 hits, all blood or plasma. No ovarian, granulosa or oocyte dataset.

`gap_no_interventional_trial`: ClinicalTrials.gov API v2, 2026-12-05, `query.term="FXPOI"` returns 0 and `query.cond="fragile X primary ovarian insufficiency"` returns 1 terminated observational study. PubMed with a trial publication-type filter returns 0.

`gap_clingen_fmr1_pof1_absent`: GenCC submissions export, 2026-12-05, 16 FMR1 rows; no ClinGen FMR1-POF1 gene-disease validity record. The Orphanet FMR1-POF1 record carries mode of inheritance "Autosomal recessive" for an X-linked gene, a probable curation error worth reporting upstream.

`gap_dna_damage_response_unsearched`: the DNA damage response alternative in the premutation ovary was not successfully searched (log entry U4, zero records returned for query-length reasons). Labelled **unverified**, not an absence.

`gap_amh_p_value_discrepancy`: the published p = 0.0003 for granulosa AMH does not reproduce under a Welch t-test on the published summary statistics (recomputed p = 0.0021, Hedges g = 1.69). The test used by the original authors is unknown.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist README](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_README.md)
- [OpenScientist package versions](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_environment_package_versions.json)
![OpenScientist fig1 evidence base audit](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig1_evidence_base_audit.png)
![OpenScientist fig2 repeat length constraint model](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig2_repeat_length_constraint_model.png)
![OpenScientist fig3 penetrance amh curvilinearity](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig3_penetrance_amh_curvilinearity.png)
![OpenScientist fig4 full mutation natural experiment](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig4_full_mutation_natural_experiment.png)
![OpenScientist fig5 claim status](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_figures_fig5_claim_status.png)
- [OpenScientist db query log](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_db_query_log.json)
- [OpenScientist eutils search log](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_eutils_search_log.json)
- [OpenScientist ols4 ontology log](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_ols4_ontology_log.json)
- [OpenScientist pubmed search log](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_logs_pubmed_search_log.md)
- [OpenScientist amh granulosa recompute](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_amh_granulosa_recompute.json)
- [OpenScientist claim status](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_claim_status.csv)
- [OpenScientist clinicaltrials cond FXPOI](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_clinicaltrials_cond_FXPOI.csv)
- [OpenScientist clinicaltrials term FMR1 premutation](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_clinicaltrials_term_FMR1_premutation.csv)
- [OpenScientist clinicaltrials term FXPOI](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_clinicaltrials_term_FXPOI.csv)
- [OpenScientist curvilinearity replications](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_curvilinearity_replications.csv)
- [OpenScientist direct ovarian evidence by arm](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_direct_ovarian_evidence_by_arm.csv)
- [OpenScientist endocrine separation](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_endocrine_separation.csv)
- [OpenScientist evidence matrix](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_evidence_matrix.csv)
- [OpenScientist full mutation natural experiment](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_full_mutation_natural_experiment.csv)
- [OpenScientist gencc FMR1 submissions](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_gencc_FMR1_submissions.csv)
- [OpenScientist gencc POI titled entries](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_gencc_POI_titled_entries.csv)
- [OpenScientist geo dataset availability](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_geo_dataset_availability.csv)
- [OpenScientist geo hits detail](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_geo_hits_detail.csv)
- [OpenScientist penetrance cohorts](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_penetrance_cohorts.csv)
- [OpenScientist pubmed evidence audit](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_pubmed_evidence_audit.csv)
- [OpenScientist repeat length model](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_repeat_length_model.json)
- [OpenScientist required u decline](openscientist_artifacts/kb_hypotheses_Fragile_X-Associated_Primary_Ovarian_Insufficiency_canonical_fmr1_premutation_ovarian_rna_gof_model_openscientist_artifacts_tables_required_u_decline.csv)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist inventory](openscientist_artifacts/provenance_artifacts_inventory.csv)
- [OpenScientist small payload](openscientist_artifacts/provenance_artifacts_small_payload.json)
- [OpenScientist amh granulosa recompute](openscientist_artifacts/provenance_artifacts_amh_granulosa_recompute.json)
- [OpenScientist claim status](openscientist_artifacts/provenance_artifacts_claim_status.csv)
- [OpenScientist clinicaltrials cond FXPOI](openscientist_artifacts/provenance_artifacts_clinicaltrials_cond_FXPOI.csv)
- [OpenScientist clinicaltrials cond POI all](openscientist_artifacts/provenance_artifacts_clinicaltrials_cond_POI_all.csv)
- [OpenScientist clinicaltrials term FMR1 premutation](openscientist_artifacts/provenance_artifacts_clinicaltrials_term_FMR1_premutation.csv)
- [OpenScientist clinicaltrials term FXPOI](openscientist_artifacts/provenance_artifacts_clinicaltrials_term_FXPOI.csv)
- [OpenScientist curvilinearity replications](openscientist_artifacts/provenance_artifacts_curvilinearity_replications.csv)
- [OpenScientist db query log](openscientist_artifacts/provenance_artifacts_db_query_log.json)
- [OpenScientist direct ovarian evidence by arm](openscientist_artifacts/provenance_artifacts_direct_ovarian_evidence_by_arm.csv)
- [OpenScientist endocrine separation](openscientist_artifacts/provenance_artifacts_endocrine_separation.csv)
- [OpenScientist environment](openscientist_artifacts/provenance_artifacts_environment.json)
- [OpenScientist eutils search log](openscientist_artifacts/provenance_artifacts_eutils_search_log.json)
- [OpenScientist evidence matrix](openscientist_artifacts/provenance_artifacts_evidence_matrix.csv)
- [OpenScientist full mutation natural experiment](openscientist_artifacts/provenance_artifacts_full_mutation_natural_experiment.csv)
- [OpenScientist gencc FMR1 submissions](openscientist_artifacts/provenance_artifacts_gencc_FMR1_submissions.csv)
- [OpenScientist gencc POI titled entries](openscientist_artifacts/provenance_artifacts_gencc_POI_titled_entries.csv)
- [OpenScientist geo dataset availability](openscientist_artifacts/provenance_artifacts_geo_dataset_availability.csv)
- [OpenScientist geo hits detail](openscientist_artifacts/provenance_artifacts_geo_hits_detail.csv)
- [OpenScientist ols4 ontology log](openscientist_artifacts/provenance_artifacts_ols4_ontology_log.json)
- [OpenScientist penetrance cohorts](openscientist_artifacts/provenance_artifacts_penetrance_cohorts.csv)
- [OpenScientist pubmed evidence audit](openscientist_artifacts/provenance_artifacts_pubmed_evidence_audit.csv)
- [OpenScientist repeat length model](openscientist_artifacts/provenance_artifacts_repeat_length_model.json)
- [OpenScientist required u decline](openscientist_artifacts/provenance_artifacts_required_u_decline.csv)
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

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.