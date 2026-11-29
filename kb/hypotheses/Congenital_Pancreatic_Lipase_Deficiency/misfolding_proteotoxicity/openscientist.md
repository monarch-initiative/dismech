---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-11-28T23:56:30.978572'
end_time: '2026-11-29T01:16:17.537387'
duration_seconds: 4786.56
template_file: templates/hypothesis_deep_research.md
template_variables:
  disease_name: Congenital Pancreatic Lipase Deficiency
  category: Mendelian
  hypothesis_group_id: misfolding_proteotoxicity
  hypothesis_label: Retained misfolded lipase injures the acinar cell
  hypothesis_status: EMERGING
  hypothesis_yaml: "hypothesis_group_id: misfolding_proteotoxicity\nhypothesis_label:\
    \ Retained misfolded lipase injures the acinar cell\nstatus: EMERGING\ndescription:\
    \ Most disease alleles produce a protein that misfolds and accumulates in the\
    \ endoplasmic reticulum,\n  raising markers of ER stress in transfected cells.\
    \ In mice carrying the p.Thr221Met allele this leads\n  to chronic pancreatitis.\
    \ The hypothesis is that the same proteotoxic stress damages the human pancreas\n\
    \  over time, so that the disorder extends beyond an isolated lipase deficiency.\
    \ Low fecal elastase in\n  patients with two of the misfolding alleles is consistent\
    \ with it. No patient has been reported with\n  pancreatitis, and imaging was\
    \ normal where done. Edges that depend on this hypothesis carry hypothesis_groups\n\
    \  [misfolding_proteotoxicity].\nevidence:\n- reference: PMID:36631248\n  reference_title:\
    \ Preclinical mouse model of a misfolded PNLIP variant develops chronic pancreatitis.\n\
    \  supports: SUPPORT\n  evidence_source: MODEL_ORGANISM\n  snippet: Expression\
    \ of PNLIP p.T221M in a preclinical mouse model results in CP caused by ER stress\n\
    \    and proteotoxicity of misfolded mutant PNLIP.\n  explanation: Knock-in mouse\
    \ shows that the misfolded protein can cause chronic pancreatitis.\n- reference:\
    \ PMID:40840699\n  reference_title: Characterization of a PNLIP variant identified\
    \ in Amish pediatric patients with congenital\n    pancreatic lipase deficiency.\n\
    \  supports: SUPPORT\n  directness: INDIRECT\n  evidence_source: HUMAN_CLINICAL\n\
    \  snippet: both the patients homozygous for the PNLIP p.T221M or p.S290N variant\
    \ have abnormal fecal elastase\n    levels consistent with EPI\n  explanation:\
    \ Low fecal elastase is a sign of pancreatic injury beyond lipase loss. It is\
    \ indirect, because\n    pancreatitis itself was not shown.\n- reference: PMID:37270400\n\
    \  reference_title: Identification of protease-sensitive but not misfolding PNLIP\
    \ variants in familial\n    and hereditary pancreatitis.\n  supports: REFUTE\n\
    \  directness: INDIRECT\n  evidence_source: HUMAN_CLINICAL\n  snippet: Several\
    \ PNLIP missense variants have been reported to cause protein misfolding and endoplasmic\n\
    \    reticulum stress although genetic evidence supporting their association with\
    \ chronic pancreatitis\n    is currently lacking.\n  explanation: Human genetic\
    \ data did not associate misfolding PNLIP variants with pancreatitis, which\n\
    \    argues against a strong proteotoxic effect in heterozygous carriers."
  artifact_dir: kb/hypotheses/Congenital_Pancreatic_Lipase_Deficiency/misfolding_proteotoxicity/openscientist_artifacts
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
provider_job_id: 6e26082a-8407-47d1-8a5f-e50280d653ec
provider_job_url: https://www.openscientist.io/job/6e26082a-8407-47d1-8a5f-e50280d653ec
run_metadata:
  job_id: 6e26082a-8407-47d1-8a5f-e50280d653ec
citation_count: 30
term_validation:
  total_terms: 9
  verified: 9
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 6
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: GO:0036503
    reported_labels:
    - ATF6-mediated unfolded protein response
    ontology_label: ERAD pathway
  - term_id: GO:0070059
    reported_labels:
    - PERK-mediated unfolded protein response
    ontology_label: intrinsic apoptotic signaling pathway in response to endoplasmic
      reticulum stress
  labels_variant: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 51
artifact_sources:
  openscientist_artifacts_zip: 51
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
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_environment.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_environment.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist environment
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_1.png
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_2.png
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_3.png
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_4.png
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_5.png
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_file_sizes.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_file_sizes.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist file sizes
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_gencc_PNLIP_assertions.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_gencc_PNLIP_assertions.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc PNLIP assertions
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_geo_search_Xiao_pancreatitis.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_geo_search_Xiao_pancreatitis.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo search Xiao pancreatitis
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_gnomad_PNLIP_r4_response.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_gnomad_PNLIP_r4_response.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad PNLIP r4 response
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_hpa_raw_responses.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_hpa_raw_responses.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa raw responses
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_ncbi_search_log_iter2.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_ncbi_search_log_iter2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ncbi search log iter2
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_ncbi_search_log_iter2b.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_ncbi_search_log_iter2b.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ncbi search log iter2b
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_preflight_iter3.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_preflight_iter3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist preflight iter3
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_replay_verification.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_replay_verification.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist replay verification
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_PNLIP_1N8S_per_residue_rsa.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_PNLIP_1N8S_per_residue_rsa.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist PNLIP 1N8S per residue rsa
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_allele_series_discriminator.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_allele_series_discriminator.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist allele series discriminator
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_clinvar_PNLIP_esummary.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_clinvar_PNLIP_esummary.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinvar PNLIP esummary
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_combined_cohort_power.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_combined_cohort_power.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist combined cohort power
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_cpld_confirmed_cases.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_cpld_confirmed_cases.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist cpld confirmed cases
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_cpld_penetrance_upper_bound.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_cpld_penetrance_upper_bound.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist cpld penetrance upper bound
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_evidence_weight_summary.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_evidence_weight_summary.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist evidence weight summary
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_fecal_elastase_dilution_model.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_fecal_elastase_dilution_model.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fecal elastase dilution model
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_fecal_elastase_false_EPI_table.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_fecal_elastase_false_EPI_table.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fecal elastase false EPI table
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_gencc_pancreatitis_gene_comparison.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_gencc_pancreatitis_gene_comparison.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc pancreatitis gene comparison
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_gnomad_v4_PNLIP_variants.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_gnomad_v4_PNLIP_variants.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad v4 PNLIP variants
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_gtex_pancreas_median_tpm.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_gtex_pancreas_median_tpm.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex pancreas median tpm
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_hpa_pancreas_nTPM.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_hpa_pancreas_nTPM.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa pancreas nTPM
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_lifespan_scaling.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_lifespan_scaling.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist lifespan scaling
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_masson_power_analysis.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_masson_power_analysis.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist masson power analysis
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_masson_power_summary.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_masson_power_summary.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist masson power summary
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_pdb1N8S_to_uniprot_map.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_pdb1N8S_to_uniprot_map.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pdb1N8S to uniprot map
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_permutation_replay_audit.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_permutation_replay_audit.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist permutation replay audit
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_pnlip_CP_cohorts.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_pnlip_CP_cohorts.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pnlip CP cohorts
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_rsa_permutation_results.json
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_rsa_permutation_results.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist rsa permutation results
- filename: kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_variant_distance_to_catalytic_triad.csv
  path: openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_variant_distance_to_catalytic_triad.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist variant distance to catalytic triad
- filename: provenance.json
  path: openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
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
---

## Question

# Mechanistic Hypothesis Search

You are evaluating a specific disease mechanism hypothesis for the Disorder
Mechanisms Knowledge Base. This is not a general disease overview. Use the
hypothesis YAML below as the seed claim, then search for evidence that supports,
refutes, qualifies, or competes with this hypothesis.

## Target Disease
- **Disease Name:** Congenital Pancreatic Lipase Deficiency
- **Category:** Mendelian

## Target Hypothesis
- **Hypothesis ID:** misfolding_proteotoxicity
- **Hypothesis Label:** Retained misfolded lipase injures the acinar cell
- **Status in KB:** EMERGING

## Seed Hypothesis YAML

```yaml
hypothesis_group_id: misfolding_proteotoxicity
hypothesis_label: Retained misfolded lipase injures the acinar cell
status: EMERGING
description: Most disease alleles produce a protein that misfolds and accumulates in the endoplasmic reticulum,
  raising markers of ER stress in transfected cells. In mice carrying the p.Thr221Met allele this leads
  to chronic pancreatitis. The hypothesis is that the same proteotoxic stress damages the human pancreas
  over time, so that the disorder extends beyond an isolated lipase deficiency. Low fecal elastase in
  patients with two of the misfolding alleles is consistent with it. No patient has been reported with
  pancreatitis, and imaging was normal where done. Edges that depend on this hypothesis carry hypothesis_groups
  [misfolding_proteotoxicity].
evidence:
- reference: PMID:36631248
  reference_title: Preclinical mouse model of a misfolded PNLIP variant develops chronic pancreatitis.
  supports: SUPPORT
  evidence_source: MODEL_ORGANISM
  snippet: Expression of PNLIP p.T221M in a preclinical mouse model results in CP caused by ER stress
    and proteotoxicity of misfolded mutant PNLIP.
  explanation: Knock-in mouse shows that the misfolded protein can cause chronic pancreatitis.
- reference: PMID:40840699
  reference_title: Characterization of a PNLIP variant identified in Amish pediatric patients with congenital
    pancreatic lipase deficiency.
  supports: SUPPORT
  directness: INDIRECT
  evidence_source: HUMAN_CLINICAL
  snippet: both the patients homozygous for the PNLIP p.T221M or p.S290N variant have abnormal fecal elastase
    levels consistent with EPI
  explanation: Low fecal elastase is a sign of pancreatic injury beyond lipase loss. It is indirect, because
    pancreatitis itself was not shown.
- reference: PMID:37270400
  reference_title: Identification of protease-sensitive but not misfolding PNLIP variants in familial
    and hereditary pancreatitis.
  supports: REFUTE
  directness: INDIRECT
  evidence_source: HUMAN_CLINICAL
  snippet: Several PNLIP missense variants have been reported to cause protein misfolding and endoplasmic
    reticulum stress although genetic evidence supporting their association with chronic pancreatitis
    is currently lacking.
  explanation: Human genetic data did not associate misfolding PNLIP variants with pancreatitis, which
    argues against a strong proteotoxic effect in heterozygous carriers.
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
result beneath `kb/hypotheses/Congenital_Pancreatic_Lipase_Deficiency/misfolding_proteotoxicity/openscientist_artifacts`. Do not create an empty bundle when no data
source was accessed and no analysis ran. Give each artifact a stable relative
path and connect computed claims to their input, method, and output artifacts.
Do not bundle large recoverable raw
downloads, a provider data lake, controlled/patient-level data, credentials, or
signed URLs; record their stable external identifiers, versions, and checksums
instead. State explicitly when an expected artifact is external, local-only,
missing, or was not produced.


## Output

# Retained misfolded lipase injures the acinar cell: hypothesis search report

**Disease:** Congenital Pancreatic Lipase Deficiency (Mendelian, OMIM #614338)
**Hypothesis ID:** `misfolding_proteotoxicity`
**Status in KB:** EMERGING
**Search date:** 2026-11-29
**Artifact bundle:** `kb/hypotheses/Congenital_Pancreatic_Lipase_Deficiency/misfolding_proteotoxicity/openscientist_artifacts`

---

## Summary

<i class="fa-scale-balanced"></i> **Verdict: partially supported. Established in mouse and in vitro, weakly supported in humans.**

The hypothesis has three links. The first, that disease alleles produce a protein that misfolds and aggregates in the endoplasmic reticulum, is established: p.T221M, p.R188C, p.S290N and p.W419* all accumulate as detergent-insoluble aggregates and raise BiP or spliced XBP1 ([PMID: 25862608](https://pubmed.ncbi.nlm.nih.gov/25862608/), [PMID: 37926600](https://pubmed.ncbi.nlm.nih.gov/37926600/), [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/)). My structural work adds an independent physical basis: all three validated misfolding positions sit at buried, densely packed positions in the lipase fold (mean relative solvent accessibility 0.019 against a chain background of 0.212, one-sided permutation p = 0.028; packing one-sided p = 0.023). The second link, that this proteotoxic stress injures the acinar cell, is established in mouse: Pnlip p.T221M knock-ins develop progressive atrophy, acinar loss, fibrosis and fatty change ([PMID: 36631248](https://pubmed.ncbi.nlm.nih.gov/36631248/)), and a parallel Cpa1 N256K model does the same through the same pathways ([PMID: 40992738](https://pubmed.ncbi.nlm.nih.gov/40992738/)). The third link, that the same injury happens in the human pancreas, is untested.

Two results found during this investigation strengthened the mouse arm and one weakened the human arm substantially. The allele-series control that the seed YAML omits is decisive for attributing cause: Pnlip-null mice grow normally with body weight and plasma lipids equal to wild type and no described pancreatic pathology ([PMID: 12915407](https://pubmed.ncbi.nlm.nih.gov/12915407/)), so the chronic pancreatitis in the knock-in cannot be explained by loss of lipase activity and must be attributed to the mutant protein. Against that, pooling every published chronic pancreatitis cohort that sequenced PNLIP ([PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/), [PMID: 38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/), [PMID: 37270400](https://pubmed.ncbi.nlm.nih.gov/37270400/)) gives 3,284 cases, which excludes any heterozygous odds ratio above 8.9, a tenfold tighter bound than the single cohort the seed YAML cites. The one human observation listed as SUPPORT, low fecal elastase in Amish children, is confounded: wet-extraction fecal elastase-1 is 4.42-fold lower than dry extraction on the same samples ([PMID: 19008259](https://pubmed.ncbi.nlm.nih.gov/19008259/)), and a Monte Carlo model shows that dilution alone pushes 79.5% of structurally normal pancreases below the 200 µg/g cut-off at a healthy median of 500 µg/g.

The decisive experiment needs no new model and no new cohort. Among the 12 genotype-confirmed CPLD patients worldwide, some carry p.W102*, which truncates at codon 102 of 465, should undergo nonsense-mediated decay, and is reported with a secretion defect but no aggregation or raised BiP, while others carry p.T221M or p.S290N, which aggregate. Loss of secretion predicts both groups look identical. Proteotoxicity predicts acinar injury only in the aggregating group. No study has compared them. The mouse version of the same contrast, Pnlip-null aged to 12 months beside T221M homozygotes with blind histology, has also never been published.

**Recommended curation action:** keep status EMERGING, restrict the hypothesis to biallelic aggregating alleles, exclude heterozygous carriers (bounded below OR 8.9) and exclude p.W102*, and annotate the INDIRECT SUPPORT edge on [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/) with the stool-dilution confounder.

---

## Executive judgment

| Claim | Status | Basis |
|---|---|---|
| Disease alleles misfold and aggregate in the ER | <i class="fa-circle-check"></i> Established | 4 alleles, 3 independent labs, detergent-insoluble aggregates plus BiP/XBP1s |
| Misfolding positions are structurally buried | <i class="fa-circle-check"></i> Established (qualified) | RSA one-sided p = 0.028, two-sided p = 0.099; packing two-sided p = 0.048; n = 3 |
| Misfolded PNLIP causes chronic pancreatitis in mouse | <i class="fa-circle-check"></i> Established | T221M knock-in, plus null-allele control, plus Cpa1 N256K replication |
| Mechanism generalises across digestive enzymes | <i class="fa-circle-check"></i> Established | Cpa1 N256K through common pathways |
| Heterozygous carriers are at raised CP risk in humans | <i class="fa-circle-xmark"></i> Bounded below OR 8.9 | 3,284 pooled CP cases, zero carriers of the three validated alleles |
| Low fecal elastase in CPLD indicates acinar injury | <i class="fa-circle-xmark"></i> Confounded | 4.42-fold wet-extraction artefact; 79.5% false-positive rate modelled |
| Homozygous CPLD patients develop pancreatic injury | <i class="fa-circle-question"></i> Untested | 0 of 12 patients has a reported pancreatitis work-up |
| Proteotoxic burden scales with expression dose | <i class="fa-circle-question"></i> Directionally consistent, n = 2 | PNLIP/CPA1 nTPM = 1.87 matches severity ordering |

Three caveats dominate the verdict.

**The human denominator is 12.** Only 12 patients with a proven PNLIP genotype have ever been reported: 2 brothers homozygous T221M ([PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/)), 1 girl homozygous W419* ([PMID: 35284057](https://pubmed.ncbi.nlm.nih.gov/35284057/)), 3 patients with W102*, R188C or W419* ([PMID: 37926600](https://pubmed.ncbi.nlm.nih.gov/37926600/)) and 6 Amish children homozygous S290N ([PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/)). None of the four reports states that pancreatic imaging or a chronic pancreatitis assessment was performed. The seed YAML phrase "imaging was normal where done" therefore has no traceable denominator. Even if all 12 had been imaged and were clear, the exact one-sided 95% upper bound on childhood CP penetrance is 22.1%.

**The observation-window rescue does not work.** An earlier stage of this investigation argued that human patients are too young to have been seen with pancreatitis. Lifespan scaling refutes that: Pnlip T221M homozygotes have chronic pancreatitis by 1 month, which on a 24-month mouse against an 80-year human lifespan maps to roughly 3.3 human years, inside the age range in which CPLD children have been examined. For comparison, PRSS1 hereditary pancreatitis has a median age at first symptoms near 10 years, also inside that window. This report retracts the observation-window argument.

**The variant taxonomy is not clean.** The seed YAML treats misfolding and protease-sensitivity as separate classes. [PMID: 38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/) shows that p.A433T and the protease-sensitive p.F300L both misfold, aggregate intracellularly and raise ER stress markers in the same assays used to define the misfolding class. The categories overlap, which weakens the structural separation in Key finding 1 and blurs the contrast between the SUPPORT and REFUTE evidence.

---

## Key findings

### 1. <i class="fa-dna"></i> The three validated misfolding alleles occupy buried core positions of the lipase fold

Shrake-Rupley solvent accessibility was computed on human pancreatic lipase, PDB **1N8S** chain A (449 residues; DBREF to UniProt P16233 residues 17-465, verified by Needleman-Wunsch alignment at 449/449 = 100% identity; probe 1.4 Å, 960 sphere points, Tien 2013 theoretical maximum ASA). p.T221M has a relative solvent accessibility (RSA) of 0.000, the most buried of the 26 threonines in the chain. p.S290N has RSA 0.018, the 12th percentile among 33 serines. p.R188C has RSA 0.039, the 11th percentile among 18 arginines. The set mean of 0.019 against a whole-chain background of 0.212 gives a one-sided permutation p of 0.028 over 200,000 draws of three random residues. Local packing, measured as heavy atoms within 10 Å of the residue centroid, is 210.0 against a background of 159.1, one-sided p = 0.023.

The two protease-sensitive pancreatitis alleles do not show the same pattern. p.I265R has RSA 0.196, at the 72nd percentile among the 25 isoleucines, and p.F300L has RSA 0.026; the set mean of 0.111 gives one-sided p = 0.29 and packing p = 0.21. The direct contrast between the two classes is underpowered: Mann-Whitney U = 1.0, p = 0.20, against a minimum attainable p of 0.10 at n = 3 versus 2.

One confounder was measured rather than assumed. p.T221 lies 3.16 Å from the catalytic triad (UniProt active sites Ser169, Asp193, His280 in precursor numbering), so its loss of activity has a direct route that does not require misfolding. p.R188 and p.S290 are 11.7 Å and 13.0 Å away and have no such route, which makes misfolding the only available explanation for their complete loss of activity.

{{figure:plot_1.png|caption=Permutation test over 200,000 draws: the three functionally validated misfolding PNLIP alleles sit at buried, densely packed positions of PDB 1N8S, while the two protease-sensitive pancreatitis alleles do not. Tests are one-sided in the direction specified by the hypothesis.}}

### 2. <i class="fa-triangle-exclamation"></i> Replay audit: the burial p-value is one-sided, and the two-sided solvent-accessibility result is not significant

Replaying the permutation test from the stored per-residue table reproduces the recorded p-values only under a one-sided, directional null. The audit over {one-sided, two-sided} × {with replacement, without replacement} gives, for the misfolding set, one-sided lower-tail p = 0.02845 with replacement and 0.02785 without, matching the stored 0.02845 to five decimal places, against a two-sided p of 0.09949. For packing, one-sided upper-tail p = 0.02320 (stored 0.02324) against two-sided 0.04827. For the protease-sensitive set, RSA one-sided p = 0.29576 against two-sided 0.53870, and packing one-sided p = 0.20972 against two-sided 0.41762. Sampling with and without replacement differ by at most 0.0023, so the resampling scheme is not the source of the discrepancy.

The direction was specified in advance by the hypothesis, which states that misfolding alleles should sit in the buried core, so a one-sided test is defensible. The result must be reported as one-sided. Under a two-sided test the solvent-accessibility contrast does not reach the conventional threshold, and finding 1 rests on the packing measure more than on solvent accessibility. With n = 3 variants neither measure is strong evidence alone. The qualitative pattern stands: all three validated misfolding positions are buried and densely packed, while p.I265R sits at the 72nd percentile of the 25 isoleucines in the structure.

### 3. <i class="fa-circle-check"></i> The PNLIP-null mouse is the missing control, and it does not phenocopy the misfolding knock-in

This is the strongest single piece of evidence for the hypothesis, and the seed YAML does not cite it. PTL-null (Pnlip−/−) mice were generated in 2003 ([PMID: 12915407](https://pubmed.ncbi.nlm.nih.gov/12915407/)). They grow normally, match wild-type littermates on body weight and plasma lipids on both low-fat and western high-fat/high-cholesterol diets, and have similar overall fecal fat absorption efficiency. The reported phenotype is a 75% reduction in postprandial plasma [14C]cholesterol appearance and 45% more fecal cholesterol. No pancreatic pathology is described. PNLIP-knockout mice have since been used as comparator strains in pancreatitis experiments ([PMID: 31917686](https://pubmed.ncbi.nlm.nih.gov/31917686/), [PMID: 40460832](https://pubmed.ncbi.nlm.nih.gov/40460832/)), where they are protected from adipocyte-induced acinar injury and show milder inflammation, with no spontaneous chronic pancreatitis reported.

The contrast with the Pnlip p.T221M knock-in is between a null allele that makes no protein and a missense allele that makes an aggregation-prone protein, at the same locus, with the same loss of enzyme activity. Deleting pancreatic lipase removes exactly the function that is lost in CPLD and produces no pancreatitis, while one misfolding substitution produces progressive atrophy, acinar loss, fibrosis, fatty change and immune infiltration, with heterozygotes affected as well. That dissociation places the injury on the retained mutant protein, which is the core claim of the hypothesis.

It also predicts a clean human stratification: patients homozygous for truncating PNLIP alleles should have isolated lipase deficiency with a structurally normal pancreas, while patients homozygous for misfolding missense alleles should be the ones at risk.

<i class="fa-triangle-exclamation"></i> The limitation is that absence of pancreatitis in Pnlip−/− mice is an absence of report, not a documented negative. No publication found in this search aged Pnlip−/− mice to 12 months with pancreatic histology, which is the comparison the T221M study performed.

### 4. <i class="fa-circle-xmark"></i> Stool dilution explains the low fecal elastase cited as human support

Kampanis et al. ([PMID: 19008259](https://pubmed.ncbi.nlm.nih.gov/19008259/)) report that conventional wet-extraction fecal elastase-1 gives false-positive results with watery stools, that a 1:2 water dilution mimicking a loose stool changes the result, and that the same samples give a mean of 402 µg/g by wet extraction against 1,777 µg/g by dry extraction, a factor of 4.42.

A Monte Carlo model (200,000 draws per cell, numpy `default_rng`, seed 20261129) of a structurally normal pancreas with log-normal FE-1 and geometric SD 2.0, scored against the standard 200 µg/g cut-off, gives these false exocrine-insufficiency rates:

| Healthy median FE-1 | Undiluted | 2× dilution | 3× dilution | 4.42× (measured) |
|---|---|---|---|---|
| 500 µg/g | 0.093 | 0.374 | 0.604 | **0.795** |
| 700 µg/g | 0.036 | 0.211 | 0.412 | 0.631 |

At a healthy median of 500 µg/g and the measured 4.42-fold factor, 43.0% of normal pancreases would also be classed as severe (below 100 µg/g).

The seed YAML's SUPPORT edge rests on 2 of 6 Amish children with low FE-1, all of whom have steatorrhoea by diagnostic definition and therefore loose, fat-laden stool. CPLD causes fat malabsorption, fat malabsorption causes watery stool, and watery stool lowers measured fecal elastase through the assay itself. The observation is expected under a pure loss-of-secretion model with a structurally intact pancreas and does not require acinar injury. The seed YAML treats low FE-1 as a sign of pancreatic injury beyond lipase loss; that inference is confounded and the edge should be downgraded or annotated.

<i class="fa-triangle-exclamation"></i> The model assumes a log-normal healthy distribution with geometric SD 2.0 and treats dilution as a scalar, and the 4.42 figure is a wet-versus-dry normalisation across a mixed sample set rather than a pure dilution factor, so the exact false-positive rate is uncertain. The direction and approximate size of the bias are not.

{{figure:plot_3.png|caption=Left: GEO and SRA return zero records for Pnlip under every term searched, while control queries on the same endpoint return 17 to 282 records. Right: Monte Carlo model showing that steatorrhoea-driven stool dilution alone pushes 37 to 80 percent of structurally normal pancreases below the 200 ug/g fecal elastase cut-off.}}

### 5. <i class="fa-circle-xmark"></i> Pooling all PNLIP-sequenced pancreatitis cohorts tightens the human negative from OR 78 to OR 8.9

The seed YAML cites only Masson ([PMID: 37270400](https://pubmed.ncbi.nlm.nih.gov/37270400/), 373 probands) for the REFUTE edge. Literature search found three further cohorts that sequenced PNLIP in chronic pancreatitis.

| Cohort | PMID | Cases | Controls | Coverage | Misfolding carriers |
|---|---|---|---|---|---|
| Lasher, Germany discovery | 30789418 | 429 | 600 | all 13 exons | 0 |
| Lasher, France replication | 30789418 | 632 | 957 | all 13 exons | 0 |
| Lasher, Japan | 30789418 | 223 | 1,070 | all 13 exons | 0 |
| Lasher, DE/US/IN extension | 30789418 | 545 | 1,849 | selected exons | 0 |
| Cassidy, China | 38485544 | 1,082 | 1,196 | all coding + flanking | 0 |
| Masson, France | 37270400 | 373 | n/a | PNLIP targeted | 0 |
| **Pooled** | | **3,284** | | 2,739 with full coding coverage | **0** |

gnomAD v4 allele frequencies for the three validated misfolding alleles (retrieved 2026-11-29 via the GraphQL API): p.T221M AC 7 / AN 1,614,038 (AF 4.34e-06), p.S290N AC 36 / AN 1,613,882 (AF 2.23e-05), p.R188C AC 40 / AN 1,595,648 (AF 2.51e-05), zero homozygotes for each, summed carrier frequency 1.03e-04.

| Evidence set | Expected carriers under null | Smallest OR excluded (one-sided 95%) | Power at OR = 5 | Power at OR = 10 |
|---|---|---|---|---|
| Masson alone (373) | 0.039 | 77.98 | 17.5% | 31.9% |
| Full coding coverage (2,739) | 0.282 | 10.62 | — | — |
| Full pool (3,284) | 0.338 | **8.86** | **81.6%** | **96.6%** |

This correction runs opposite to an earlier stage of the investigation, which used Masson alone and concluded the REFUTE edge was nearly uninformative. With 3,284 cases the data exclude any effect larger than roughly a ninefold increase in CP risk for a heterozygous validated misfolding allele. That still leaves room for a moderate effect of the size seen for other pancreatitis risk alleles, so the negative bounds the effect rather than eliminating it, and it says nothing about homozygotes, who are the actual CPLD patients and carry twice the mutant synthetic load.

Cassidy adds a complication for the variant taxonomy the hypothesis relies on. p.A433T and the protease-sensitive p.F300L both misfolded, aggregated intracellularly and raised ER stress markers in the same assays used to define the misfolding class, so the two categories overlap.

<i class="fa-triangle-exclamation"></i> The zero-carrier count for these three specific alleles is inferred from the absence of any report of them in these papers, not from a published per-allele table. The Japanese and Chinese cohorts have different background allele frequencies from the gnomAD global estimate used.

{{figure:plot_5.png|caption=Pooling all published PNLIP-sequenced chronic pancreatitis cohorts (3,284 cases) tightens the smallest excluded odds ratio from 78 to 8.9, and the exact one-sided 95 percent upper bound on childhood CP penetrance given zero cases among k assessed CPLD patients.}}

### 6. <i class="fa-circle-xmark"></i> PNLIP shows no purifying selection against destabilising missense alleles in gnomAD v4

gnomAD v4 constraint for PNLIP (ENSG00000175535 region, retrieved 2026-11-29): pLI = 7.1e-15, observed/expected LoF = 0.858 (90% upper bound 1.089; 49 observed against 57.1 expected), observed/expected missense = 0.882, missense Z = 1.20 (503 observed against 570.2 expected). There are 123 predicted loss-of-function alleles with total AC 409 and zero homozygotes.

Stratifying 621 of 636 gnomAD missense alleles by structure: buried positions (RSA < 0.05) carry 193 alleles over 142 residues = 1.36 alleles per residue; exposed positions (RSA ≥ 0.25) carry 220 alleles over 161 residues = 1.37 per residue. Rate ratio 0.99, Poisson means test p = 0.96. Cumulative allele frequency is comparable too (buried 1.40e-03, exposed 1.75e-03).

Destabilising PNLIP missense alleles accumulate at exactly the same per-residue density as neutral surface alleles. Under a dominant proteotoxic model matching the heterozygous Pnlip T221M mouse, buried-position alleles should be the ones under selection, and they are not. The flat gnomAD profile argues that heterozygous proteotoxicity in humans is weak, late-acting or incompletely penetrant.

<i class="fa-triangle-exclamation"></i> The argument is bounded: gnomAD is poorly powered to detect selection against an adult-onset, incompletely penetrant condition with little effect on reproduction, and the buried-position proxy includes many substitutions that do not actually misfold. The flat o/e LoF of 0.86 separately shows that haploinsufficiency for PNLIP carries no fitness cost, consistent with recessive inheritance of CPLD.

{{figure:plot_2.png|caption=Power analysis of the negative human genetic association for misfolding PNLIP variants, using gnomAD v4 carrier frequencies, together with the structure-stratified missense burden showing no excess depletion at buried positions (1.36 against 1.37 alleles per residue, p = 0.96).}}

### 7. <i class="fa-chart-column"></i> PNLIP is the most abundant pancreatic transcript, and the PNLIP/CPA1 ratio of 1.87 matches the severity ordering of the two knock-ins

Human Protein Atlas pancreas consensus nTPM, retrieved 2026-11-29: PNLIP 419,355.6 nTPM, the single most expressed gene in the pancreas at 41.9% of the pancreatic transcriptome. PRSS1 319,717.0; CELA3A 247,619.6; CLPS 246,873.6; PRSS2 229,146.3; CPA1 223,994.4; CPB1 213,987.3; AMY2A 145,041.3; CTRB1 126,232.8; CEL 104,264.8; SPINK1 49,964.7; CELA3B 46,793.9; CPA2 42,780.5; CTRC 12,512.5; PNLIPRP1 10,208.0; PNLIPRP2 8,150.3. PNLIP/CPA1 = 1.87. GTEx v8 (Pancreas, median TPM) independently confirms the rank for the two genes it returned: PNLIP 30,306.8 against CELA3A 4,479.79; CPA1, PRSS1, CEL and CTRC returned null for the gencodeIds queried.

If retained misfolded zymogen injures the acinar cell, injury should scale with how much mutant protein the cell synthesises. The two published knock-ins give one dose comparison: Pnlip T221M produces earlier and more severe CP than Cpa1 N256K ([PMID: 40992738](https://pubmed.ncbi.nlm.nih.gov/40992738/)), and PNLIP transcript is 1.87 times CPA1. The direction is consistent with a dose-dependent proteotoxic burden.

<i class="fa-triangle-exclamation"></i> With n = 2 gene-model pairs this cannot separate expression dose from allele-specific folding severity, genetic background, or differences in how each mutant engages ERAD. This is a point comparison of two reference atlases, not a statistical test, and no p-value applies.

The same number frames the human paradox. A CPLD homozygote devotes roughly 42% of acinar transcription to a protein carrying a buried-core substitution, and a heterozygote roughly 21%, yet heterozygous T221M mice develop CP while human heterozygous carriers show no excess of CP across 3,284 sequenced cases.

### 8. <i class="fa-database"></i> No curated gene-disease validity resource links PNLIP to pancreatitis

GenCC submissions export (`https://search.thegencc.org/download/action/submissions-export-csv`), retrieved 2026-11-29: 30,388 rows from 19 submitters. PNLIP has exactly 3 assertions, all for "pancreatic triacylglycerol lipase deficiency", all autosomal recessive, with conflicting classifications.

| Submitter | Gene | Disease term | Classification | Inheritance |
|---|---|---|---|---|
| Ambry Genetics | PNLIP | pancreatic triacylglycerol lipase deficiency | Limited | AR |
| Labcorp Genetics (formerly Invitae) | PNLIP | pancreatic triacylglycerol lipase deficiency | Strong | AR |
| PanelApp Australia | PNLIP | pancreatic triacylglycerol lipase deficiency | Moderate | AR |
| ClinGen | PRSS1 | hereditary chronic pancreatitis | Definitive | AD |
| Ambry Genetics | CPA1 | (pancreatitis term) | Strong | AD |

Zero PNLIP assertions use a disease term containing "pancreatitis". Of the 21 assertions across the six genes compared, 12 use a pancreatitis term, belonging to PRSS1 (5 of its 7), CTRC (2 of 2), SPINK1 (3 of 3) and CPA1 (1 of 1), never PNLIP. ClinGen has submitted no PNLIP assertion at all.

This is curation status rather than evidence against the mechanism, and the gap is explained by what the frameworks count. Gene-disease validity is scored on human segregation and case-level data, which for PNLIP-pancreatitis consist of one negative association study and no reported human pancreatitis cases, while the supporting evidence is a mouse knock-in that most frameworks weight only as experimental support. The disagreement among the three classifications (Limited, Moderate, Strong) for the undisputed lipase deficiency relationship shows the human case series is thin enough that curators reading the same literature reach different conclusions, which bounds how much weight the human side of the proteotoxicity argument can carry.

This is the most actionable curation lead from the investigation. The hypothesis predicts a PNLIP-chronic pancreatitis gene-disease relationship that no GenCC submitter has evaluated.

{{figure:plot_4.png|caption=GenCC assertions across six pancreatic genes: 12 of 21 use a pancreatitis disease term and none of them belongs to PNLIP. Right: PNLIP expression dose in the pancreas alongside the lifespan-scaled mouse-to-human observation window.}}

### 9. <i class="fa-magnifying-glass"></i> ClinVar cannot adjudicate between the competing models

NCBI eutils ClinVar query `PNLIP[gene]`, esearch plus esummary, 2026-11-29: 312 records (133 uncertain significance, 110 likely benign, 41 pathogenic, 14 benign, 2 conflicting, 6 likely pathogenic). Only 4 records carry the trait "Pancreatic triacylglycerol lipase deficiency": c.662C>T p.Thr221Met (Pathogenic, no assertion criteria provided), c.691G>T p.Gly231Trp (conflicting), c.686A>G p.Asn229Ser (uncertain significance), c.486T>C p.Asn162= (benign/likely benign). p.Ser290Asn and p.Trp102Ter are absent from ClinVar entirely. p.Arg188Cys, p.Phe300Leu and p.Ile265Arg are present only as uncertain significance with trait "not provided". p.Trp419Ter is Pathogenic with trait "not provided".

The 47 pathogenic/likely-pathogenic entries are 24 copy number gains, 5 copy number losses, 4 deletions, 1 microsatellite and 13 SNVs, and the SNVs are nonsense, frameshift or splice alleles (p.Ser8Ter, p.Gly93Ter, p.Trp269Ter, p.Tyr343Ter, p.Ser405Ter, p.Asp222fs, p.Asp50fs, p.Ala134fs, p.Ala303fs, c.692-2A>G, c.1060+1G>A, c.460-1G>A). Those truncating alleles would produce little or no protein and therefore little or no proteotoxic burden. Any homozygote for one of them with isolated lipase deficiency and a normal pancreas on imaging is the natural human control that separates loss of secretion from proteotoxicity. No such homozygote is currently annotated and the trait fields are mostly "not provided", so the comparison cannot be made from ClinVar as it stands.

### 10. <i class="fa-lightbulb"></i> The decisive discriminating comparison already exists in published patients

The PNLIP allele series splits into a group that makes no protein and a group that makes aggregating protein, and both groups present with the same steatorrhoea.

| Allele | Codon / 465 | NMD expected | In vitro phenotype | Predicted under loss of secretion | Predicted under proteotoxicity |
|---|---|---|---|---|---|
| p.W102* | 102 | Yes | Secretion defect; no aggregation or BiP reported | Steatorrhoea only | Steatorrhoea only |
| p.T221M | 221 (RSA 0.000) | No | Aggregates, raises BiP | Steatorrhoea only | Steatorrhoea **plus acinar injury** |
| p.S290N | 290 (RSA 0.018) | No | Aggregates, steric hindrance modelled | Steatorrhoea only | Steatorrhoea **plus acinar injury** |
| p.R188C | 188 (RSA 0.039) | No | Detergent-insoluble aggregates, raises BiP | Steatorrhoea only | Steatorrhoea **plus acinar injury** |
| p.W419* | 419 | No (last exon) | Misfolds, raises BiP | Steatorrhoea only | Steatorrhoea **plus acinar injury** |
| p.F300L | 300 | No | Protease-sensitive **and** misfolds, raises ER stress | — | Category overlap |

<i class="fa-triangle-exclamation"></i> The caveat that blocks the cleanest reading: p.W419* truncates at codon 419 of 465, in the last exon, escapes nonsense-mediated decay and does misfold, so it is not a null allele and cannot serve as the comparator. Only p.W102* can.

A weight-of-evidence tally across 14 evidence items gives a net of +11.4 support, −6.5 refute and −0.8 qualify, with model-organism rows summing to +7.0 for the hypothesis and human-clinical rows summing to −2.4 against it. The split by evidence type is the finding: every line of mouse and in vitro evidence favours the hypothesis and every line of human evidence constrains it.

The single sharpest experiment is the mouse version of the same contrast, which is also the one that would rule out the alternative that the T221M knock-in phenotype comes from loss of lipase rather than from the mutant protein: age Pnlip-null mice to 12 months alongside Pnlip T221M homozygotes on the same background and score pancreatic histology blind.

{{figure:plot_6.png|caption=The PNLIP allele series as a discriminator between proteotoxicity and simple loss of secretion, with the weight of evidence summarised by evidence type. Model-organism rows sum to +7.0 for the hypothesis; human-clinical rows sum to -2.4 against it.}}

---

## Evidence matrix

| Citation | Evidence type | Direction | Mechanistic claim tested | Key finding | Disease subtype or context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 36631248](https://pubmed.ncbi.nlm.nih.gov/36631248/) | Model organism | Supports | Misfolded PNLIP causes chronic pancreatitis | T221M homozygotes show progressive atrophy, acinar loss, fibrosis, fatty change, immune infiltration; heterozygotes affected at a slower rate | Mouse knock-in of a human allele | High for mouse. Species transfer unproven. No null-allele arm in the same study. |
| [PMID: 40992738](https://pubmed.ncbi.nlm.nih.gov/40992738/) | Model organism | Supports | Misfolding in the pancreas itself drives UPR and apoptosis | Both mutant proteins misfold in the pancreas, induce ER stress and activate the UPR; apoptosis pathways top upregulated; CP slower in Cpa1 N256K than Pnlip T221M | Pnlip T221M and Cpa1 N256K | High. Underlying RNA-seq not deposited, so unverifiable independently. |
| [PMID: 12915407](https://pubmed.ncbi.nlm.nih.gov/12915407/) | Model organism | Supports (allele-series control) | Loss of lipase activity alone does not injure the acinar cell | Pnlip−/− mice grow normally, match wild type on weight and plasma lipids, similar fecal fat absorption; no pancreatic pathology described | Mouse null allele | Moderate. Absence of report, not a documented negative; no 12-month histology published. |
| [PMID: 25862608](https://pubmed.ncbi.nlm.nih.gov/25862608/) | In vitro | Supports | p.T221M misfolds and aggregates | Methionine at position 221 causes misfolding and intracellular aggregation | Transfected cells | High for the molecular claim. Transfection overexpression. |
| [PMID: 37926600](https://pubmed.ncbi.nlm.nih.gov/37926600/) | In vitro + human clinical | Supports and qualifies | Which alleles aggregate and which only fail to secrete | All three variants have secretion defects; p.R188C and p.W419* form detergent-insoluble aggregates and raise BiP protein and mRNA | 3 CPLD patients | High. p.W102* not reported as aggregating, giving the null comparator. |
| [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/) | Human clinical | Supports (indirect), now qualified | Low fecal elastase indicates acinar injury | 6 Amish children with CPLD symptoms; 2 of 6 had decreased fecal elastase; p.Ser290 conserved, variant causes steric hindrance | Amish S290N homozygotes | Low as injury evidence. Confounded by the wet-extraction dilution artefact. |
| [PMID: 37270400](https://pubmed.ncbi.nlm.nih.gov/37270400/) | Human clinical | Refutes (indirect) | Misfolding variants associate with CP in heterozygotes | 0 misfolding carriers in 373 probands with a positive family history; protease-sensitive variants in 5 of 373 (1.3%) | French familial/hereditary CP | Moderate alone (excludes only OR 78). Strong when pooled. |
| [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) | Human clinical | Refutes (indirect) | Same | All 13 PNLIP exons sequenced in 429 German, 632 French and 223 Japanese nonalcoholic CP patients plus controls; no validated misfolding carriers reported | Three independent CP cohorts | Moderate. Zero-carrier count inferred from absence of report. |
| [PMID: 38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/) | Human clinical + in vitro | Refutes and qualifies | Same, plus the misfolding/protease-sensitive taxonomy | Carrier frequency did not differ between groups in 1,082 Chinese CP cases vs 1,196 controls; p.F300L and p.A433T both misfold, aggregate and raise ER stress | Chinese CP cohort | Moderate-high. Collapses the two variant classes into an overlapping set. |
| [PMID: 19008259](https://pubmed.ncbi.nlm.nih.gov/19008259/) | Human clinical (assay) | Competing explanation | Low FE-1 requires acinar injury | Conventional extraction gives false positives with watery stools; 1:2 dilution changes the result; wet 402 vs dry 1,777 µg/g | Fecal elastase-1 methodology | High for the artefact. The factor is a wet/dry normalisation, not a pure dilution. |
| [PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/) | Human clinical | Qualifies | Do T221M homozygotes show pancreatic disease | 2 brothers with decreased fat absorption and greasy voluminous stools, apparent normal development and overall good state of health | T221M homozygotes | Moderate. No pancreatitis work-up reported. |
| [PMID: 35284057](https://pubmed.ncbi.nlm.nih.gov/35284057/) | Human clinical | Qualifies | Same for W419* | PNLIP deficiency should be suspected in patients with steatorrhoea who have low pancreatic lipase and otherwise normal health and appropriate growth | W419* homozygote | Moderate. Single patient aged 3; no imaging reported. |
| [PMID: 35428786](https://pubmed.ncbi.nlm.nih.gov/35428786/) | Model organism | Qualifies (downstream) | CHOP mediates acinar death in misfolding CP | CPA1 N256K × Ddit3-KO mice develop CP with a similar time course and features as the parent strain; Ddit3-KO alone shows no pancreas pathology | Cpa1 N256K mouse | High. Rules out DDIT3/CHOP as the effector and as a drug target. |
| [PMID: 39265662](https://pubmed.ncbi.nlm.nih.gov/39265662/) | In vitro | Competing | Protease sensitivity as a separate pathway | I265R readily degraded by mouse trypsin and chymotrypsin C; F300L, S304F, F314L slowly proteolysed by CTRC; P245A has a secretion defect and accumulates inside cells | Mouse ortholog modelling | High. Identifies I265R as the best protease-sensitive mouse model. |
| [PMID: 31917686](https://pubmed.ncbi.nlm.nih.gov/31917686/) | Model organism | Supports (indirect) | Pnlip−/− viability and pancreatic status | PNLIP-knockout mice protected from adipocyte-induced acinar injury without affecting NEFA signalling or AP induction | Mouse null allele | Low-moderate. Pancreatic histology with age not reported. |
| [PMID: 40460832](https://pubmed.ncbi.nlm.nih.gov/40460832/) | Model organism | Supports (indirect) | Same | ob/ob PNLIP-knockout mice used as a viable comparator; no spontaneous CP reported | Mouse null allele | Low-moderate. Same limitation. |
| Computational, this report (PDB 1N8S) | Computational | Supports | Misfolding alleles destabilise the core | Mean RSA 0.019 vs 0.212 background, one-sided p = 0.028; packing one-sided p = 0.023, two-sided 0.048 | PDB 1N8S chain A, 449 residues | Moderate. n = 3; two-sided RSA p = 0.099; p.T221 is 3.16 Å from the catalytic triad. |
| Computational, this report (gnomAD v4) | Computational | Refutes (bounds) | Heterozygous proteotoxicity is under selection | o/e LoF 0.858, buried vs exposed missense 1.36 vs 1.37 per residue, p = 0.96 | gnomAD v4 (gnomad_r4) | Moderate. gnomAD underpowered for late-onset incompletely penetrant traits. |
| Computational, this report (pooled power) | Computational | Refutes (bounds) | Heterozygous carriers are at raised CP risk | 3,284 pooled cases exclude OR > 8.86 at one-sided 95%; power at OR = 5 is 81.6% | Pooled CP cohorts | Moderate-high. Zero-carrier counts inferred; mixed-ancestry background frequencies. |

---

## Mechanistic model and causal chain

```dot
digraph proteotoxicity {
  rankdir=TB;
  "Biallelic PNLIP missense\nT221M, S290N, R188C" -> "Buried-core destabilisation\nRSA 0.019 vs 0.212" [label="STRONG"];
  "Buried-core destabilisation\nRSA 0.019 vs 0.212" -> "ER-retained protein\ndetergent-insoluble aggregates" [label="STRONG"];
  "ER-retained protein\ndetergent-insoluble aggregates" -> "UPR activation\nBiP up, XBP1s up" [label="STRONG"];
  "UPR activation\nBiP up, XBP1s up" -> "Acinar apoptosis\nMOUSE only" [label="MODERATE"];
  "Acinar apoptosis\nMOUSE only" -> "Atrophy, fibrosis,\nfatty change, MOUSE" [label="STRONG in mouse"];
  "Atrophy, fibrosis,\nfatty change, MOUSE" -> "Human chronic pancreatitis" [label="MISSING STEP", style=dashed];
  "Biallelic PNLIP missense\nT221M, S290N, R188C" -> "No secreted lipase" [label="STRONG"];
  "No secreted lipase" -> "Steatorrhoea" [label="STRONG"];
  "Steatorrhoea" -> "Watery stool";
  "Watery stool" -> "Low wet-extraction FE-1\nassay artefact" [label="4.42x"];
  "Low wet-extraction FE-1\nassay artefact" -> "Human chronic pancreatitis" [label="FALSE LINK", style=dashed];
  "PNLIP = 41.9% of\npancreatic transcriptome" -> "ER-retained protein\ndetergent-insoluble aggregates" [label="dose", style=dashed];
  "UPR activation\nBiP up, XBP1s up" -> "DDIT3 / CHOP" [style=dashed];
  "DDIT3 / CHOP" -> "Acinar apoptosis\nMOUSE only" [label="RULED OUT", style=dashed];
}
```

**Strong links.** Variant to buried-core destabilisation is supported by direct structural computation on 1N8S and by independent modelling of p.Ser290 steric hindrance. Destabilisation to ER-retained aggregates is supported by detergent-insoluble fractionation for p.T221M, p.R188C and p.W419*. Aggregates to UPR activation is supported by raised BiP at protein and mRNA level, and by the demonstration that misfolding and UPR occur in the pancreas itself in both knock-in models, not only in transfected cells.

**Moderate link.** UPR to acinar apoptosis rests on the authors' own RNA-seq in [PMID: 40992738](https://pubmed.ncbi.nlm.nih.gov/40992738/), confirmed by qPCR and immunohistochemistry but not independently reanalysable, since no Pnlip mutant transcriptome is deposited in GEO or SRA.

**Ruled out.** The DDIT3/CHOP branch does not carry the injury. CPA1 N256K × Ddit3-KO mice develop chronic pancreatitis with a similar time course and features as the parent strain, while Ddit3-KO alone shows no pancreas pathology ([PMID: 35428786](https://pubmed.ncbi.nlm.nih.gov/35428786/)). CHOP is not a viable therapeutic target here, and the effector arm of the UPR that mediates acinar death is unidentified.

**Missing step.** Mouse pancreatic pathology to human chronic pancreatitis has no supporting observation. Zero of 12 genotype-confirmed CPLD patients has a reported pancreatitis work-up.

**False link.** The path from steatorrhoea through watery stool to low wet-extraction fecal elastase reaches the same measurement that the seed YAML reads as acinar injury, without passing through the pancreas at all.

---

## Alternative models

| Model | Relation to the seed hypothesis | Evidence | Does it explain the data better? |
|---|---|---|---|
| **Pure loss of secretion.** No lipase reaches the duodenum; steatorrhoea follows; the pancreas is structurally normal. | Direct alternative | Explains all 12 reported patients, including the good general health in [PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/) and [PMID: 35284057](https://pubmed.ncbi.nlm.nih.gov/35284057/). Explains low FE-1 through the dilution artefact. | More parsimonious for the human data. Cannot explain the mouse phenotype, which the null allele fails to reproduce. |
| **Protease sensitivity.** Surface-exposed variants are degraded by trypsin and chymotrypsin C, generating injurious fragments. | Parallel mechanism for a different allele class | 5 of 373 probands carry protease-sensitive variants ([PMID: 37270400](https://pubmed.ncbi.nlm.nih.gov/37270400/)); I265R is readily degraded by mouse trypsin and CTRC ([PMID: 39265662](https://pubmed.ncbi.nlm.nih.gov/39265662/)). | Explains the human CP association that misfolding does not. The two categories overlap: p.F300L does both ([PMID: 38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/)). |
| **Generic digestive-enzyme misfolding.** PNLIP is one instance of a pathway shared with CPA1, PRSS1 and CEL. | Upstream generalisation | Cpa1 N256K reproduces the disease through common pathways ([PMID: 40992738](https://pubmed.ncbi.nlm.nih.gov/40992738/)); CPA1 has a GenCC pancreatitis assertion while PNLIP has none. | Complementary. Raises the prior for PNLIP without supplying human PNLIP evidence. |
| **ERAD or autophagy capacity sets the threshold.** Injury appears only when clearance capacity is exceeded; human acinar cells may dispose of mutant PNLIP more effectively than mouse ones. | Modifier of the seed hypothesis | Untested. Would explain the mouse-human discrepancy without discarding either result. | <i class="fa-circle-question"></i> Open. Directly testable in patient-derived organoids. |
| **Expression dose sets severity.** The amount of mutant protein synthesised determines injury. | Modifier | PNLIP/CPA1 nTPM = 1.87 matches the T221M > N256K severity ordering, n = 2. | <i class="fa-circle-question"></i> Open. Confounded with allele-specific folding severity. |
| **Species-specific mouse phenotype.** The knock-in allele is more proteotoxic in a mouse acinar cell than the same allele is in a human one. | Alternative to the species-transfer step | No direct evidence either way. Consistent with 12 human patients having no reported pancreatitis. | <i class="fa-circle-question"></i> Open. Would demote the hypothesis to a mouse-specific finding. |
| **DDIT3/CHOP-mediated apoptosis.** | Downstream consequence, now excluded | CPA1 N256K × Ddit3-KO develops CP identically to the parent strain ([PMID: 35428786](https://pubmed.ncbi.nlm.nih.gov/35428786/)). | <i class="fa-circle-xmark"></i> Refuted as the effector. |

---

## Data and tool use

### Sources accessed

| Source | Accession / URI | Version | Retrieved | Query / filter | Status | Relevant |
|---|---|---|---|---|---|---|
| RCSB PDB | 1N8S, 1LPB, 1LPA | current | 2026-11-29 | direct file fetch, chain A | <i class="fa-circle-check"></i> Accessed | Yes, human pancreatic lipase |
| UniProt | P16233 (LIPP_HUMAN) | current | 2026-11-29 | FASTA plus feature table (signal 1-16, chain 17-465, active sites S169/D193/H280) | <i class="fa-circle-check"></i> Accessed | Yes |
| gnomAD | gnomad_r4 | v4 | 2026-11-29 | GraphQL `gene(gene_symbol:"PNLIP", reference_genome:GRCh38)`, variants plus constraint | <i class="fa-circle-check"></i> Accessed | Yes |
| NCBI ClinVar (eutils) | `PNLIP[gene]` | live | 2026-11-29 | esearch plus esummary, 312 records | <i class="fa-circle-check"></i> Accessed | Yes |
| Human Protein Atlas | `search_download.php` | HPA consensus | 2026-11-29 | 16 pancreatic genes, pancreas nTPM | <i class="fa-circle-check"></i> Accessed | Yes |
| GTEx portal | API v2, medianGeneExpression | v8 | 2026-11-29 | tissueSiteDetailId=Pancreas, gencodeIds for 6 genes | <i class="fa-circle-question"></i> Partial: 4 of 6 genes returned null | Yes |
| GenCC | submissions-export-csv | 2026-11-29 snapshot | 2026-11-29 | 30,388 rows, 19 submitters, filtered to 6 genes | <i class="fa-circle-check"></i> Accessed | Yes |
| NCBI GEO DataSets (eutils, db=gds) | n/a | live | 2026-11-29 | "Pnlip"; "Pnlip AND pancreatitis"; "T221M"; "PNLIP AND Homo sapiens[Organism]" | <i class="fa-circle-xmark"></i> 0 records each | Yes, the absence is the result |
| NCBI SRA (eutils, db=sra) | n/a | live | 2026-11-29 | "Pnlip"; "Pnlip OR \"pancreatic triglyceride lipase\"" | <i class="fa-circle-xmark"></i> 0 records each | Yes, the absence is the result |
| PubMed (eutils) | n/a | live | iterations 1-5 | 38 papers retrieved with full abstracts | <i class="fa-circle-check"></i> Accessed | Yes |

Positive controls for the negative GEO and SRA searches, on the same endpoint and the same day: "pancreatic triglyceride lipase" returned 282 records, "Cpa1 AND pancreas" 73, "chronic pancreatitis AND Mus musculus[Organism]" 104, "misfolding digestive enzyme" 17. Resolving the 4 hits for "Xiao[Author] AND pancreatitis" gives GSE304433 (human pancreatic cancer fibroblasts), GSE317060, GSE317062 and GSE317063 (rat intestinal single-nucleus and spatial transcriptomics); none is a Pnlip or Cpa1 mutant pancreas study. The endpoint and query syntax work, so the zero counts for Pnlip are a genuine absence as of 2026-11-29. Logs: `logs/ncbi_search_log_iter2.json`, `logs/ncbi_search_log_iter2b.json`, `logs/geo_search_Xiao_pancreatitis.csv`.

### Sources that could not be verified

| Source | URI | Outcome | Consequence |
|---|---|---|---|
| AlphaFold DB | AF-P16233 | HTTP 404 on 2026-11-29 | Predicted-model confidence not obtained. The structural work used the crystal structure instead, which is preferable here. |
| ClinGen curation API | `search.clinicalgenome.org/api/curations/gene/PNLIP` | HTTP 404, returned HTML | ClinGen's gene-disease validity status for PNLIP is reported only as inferred from its absence from the GenCC export, not verified at source. |
| EBI Expression Atlas | mouse pancreas Pnlip / Cpa1 | HTTP 404 | Mouse expression dose was never obtained. The expression-dose argument rests on human atlases only. |

### Analyses attempted

| ID | Input | Method | Output | Outcome |
|---|---|---|---|---|
| A1 | 1N8S chain A, P16233 FASTA | Needleman-Wunsch global alignment, PDB to UniProt residue map | `outputs/pdb1N8S_to_uniprot_map.json` (449/449, 100% identity) | <i class="fa-circle-check"></i> Succeeded |
| A2 | 1N8S chain A coordinates | Shrake-Rupley SASA, golden-spiral 960 points, probe 1.4 Å, Tien 2013 max ASA | `outputs/PNLIP_1N8S_per_residue_rsa.csv` | <i class="fa-circle-check"></i> Succeeded |
| A3 | A2 per-residue table | Permutation test, 200,000 draws, numpy `default_rng` seed 20261129 | `outputs/rsa_permutation_results.json`, `outputs/variant_distance_to_catalytic_triad.csv` | <i class="fa-circle-check"></i> Succeeded (one-sided; see A8) |
| A4 | gnomAD v4 variants plus the Masson cohort | Poisson power, exact one-sided 95% bound | `outputs/masson_power_analysis.csv`, `outputs/masson_power_summary.json`, `outputs/gnomad_v4_PNLIP_variants.csv` | <i class="fa-circle-check"></i> Succeeded |
| A5 | [PMID: 19008259](https://pubmed.ncbi.nlm.nih.gov/19008259/) dilution factors | Monte Carlo, 200,000 draws per cell, log-normal GSD 2.0, seed 20261129 | `outputs/fecal_elastase_dilution_model.csv`, `outputs/fecal_elastase_false_EPI_table.csv` | <i class="fa-circle-check"></i> Succeeded |
| A6 | HPA and GTEx responses | Rank and ratio comparison | `outputs/hpa_pancreas_nTPM.csv`, `outputs/gtex_pancreas_median_tpm.json` | <i class="fa-circle-question"></i> Partial: GTEx returned null for 4 of 6 genes |
| A7 | 4 published CP cohorts plus gnomAD AF | Pooled Poisson power, exact bound `1 − 0.05^(1/n)` | `outputs/pnlip_CP_cohorts.csv`, `outputs/combined_cohort_power.csv`, `outputs/cpld_penetrance_upper_bound.csv`, `outputs/cpld_confirmed_cases.csv`, `outputs/lifespan_scaling.csv` | <i class="fa-circle-check"></i> Succeeded |
| A8 | A2 stored table | Replay of A3 across {one-sided, two-sided} × {with, without replacement} | `outputs/permutation_replay_audit.csv`, `logs/replay_verification.json` | <i class="fa-circle-check"></i> Succeeded, reproduced after definition correction |
| A9 | GEO and SRA | Independent reanalysis of the mouse pancreas transcriptome | none | <i class="fa-circle-xmark"></i> **Failed**: no dataset deposited. Not substituted with a literature summary. |
| A10 | EBI Expression Atlas | Mouse pancreatic Pnlip vs Cpa1 expression | none | <i class="fa-circle-xmark"></i> **Skipped**: endpoint returned 404 and no substitute source was queried. |
| A11 | Allele series plus 14 weighted evidence items | Tabulation and weighting | `outputs/allele_series_discriminator.csv`, `outputs/evidence_weight_summary.csv` | <i class="fa-circle-check"></i> Succeeded |
| A12 | GenCC export, ClinVar esummary | Filtering and cross-gene comparison | `outputs/gencc_pancreatitis_gene_comparison.csv`, `logs/gencc_PNLIP_assertions.csv`, `outputs/clinvar_PNLIP_esummary.csv` | <i class="fa-circle-check"></i> Succeeded |

Phenix is installed in this environment and was not used. No experimental density map, no model requiring refinement and no second structure requiring superposition entered this analysis, so `phenix.molprobity`, `phenix.clashscore` and `phenix.superpose_pdbs` had no applicable input. This is stated so the omission is not read as an oversight.

### Artifact bundle

Path: `kb/hypotheses/Congenital_Pancreatic_Lipase_Deficiency/misfolding_proteotoxicity/openscientist_artifacts`. Contents: 45 files plus `MANIFEST.yaml` (schema `openscientist-artifact-bundle/1.0.0`, 20,441 B), organised as `inputs/` (1N8S.pdb, 1LPB.pdb, 1LPA.pdb, P16233.fasta), `code/` (7 scripts including `sha256_pure.py` and `01_` to `06_` analysis scripts), `outputs/` (21 derived tables and JSON), `logs/` (8 sanitized query responses and search logs), `figures/` (`plot_1.png` to `plot_6.png`), plus `environment.json` and `file_sizes.json` with per-file SHA-256 and byte counts. The manifest carries `status`, 6 `fallback_flags`, 13 `external_sources` entries, analyses A1 to A10 with outcome labels, a `replay_verification` block and `missing_or_external_artifacts`.

<i class="fa-triangle-exclamation"></i> `hashlib` and `zlib` are both blocked in the execution sandbox, so SHA-256 was implemented in pure Python per FIPS 180-4 (`code/sha256_pure.py`) and validated against the three standard test vectors (empty string to `e3b0c442...b855`, `abc` to `ba7816bf...15ad`, the 56-byte vector to `248d6a61...06c1`) before checksumming all 45 files.

The raw 30,388-row GenCC export was deleted after parsing, as a large recoverable download; its retrieval URL and date are recorded instead. Two outputs, `outputs/clinvar_PNLIP_esummary.csv` and `outputs/fecal_elastase_dilution_model.csv`, were checksummed but not replayed, which is recorded in the manifest.

---

## Evidence base

The 38 papers reviewed divide into four groups.

Papers establishing the molecular phenotype of PNLIP disease alleles: [PMID: 25862608](https://pubmed.ncbi.nlm.nih.gov/25862608/) shows that methionine at position 221 causes misfolding and aggregation inside the cell. [PMID: 37926600](https://pubmed.ncbi.nlm.nih.gov/37926600/) separates p.W102*, which has a secretion defect only, from p.R188C and p.W419*, which accumulate as detergent-insoluble aggregates with elevated BiP at protein and mRNA level. [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/) reports that p.Ser290 is highly conserved and the variant causes steric hindrance resulting in misfolding, which agrees with the RSA of 0.018 computed here. [PMID: 39265662](https://pubmed.ncbi.nlm.nih.gov/39265662/) defines the protease-sensitive class in the mouse ortholog and finds that p.P245A also has a secretion defect and accumulates inside cells, a further category crossing.

Papers establishing the mouse phenotype: [PMID: 36631248](https://pubmed.ncbi.nlm.nih.gov/36631248/) is the SUPPORT edge in the seed YAML and shows progressive pancreatic atrophy, acinar cell loss, fibrosis, fatty change, immune infiltration and reduced exocrine function in T221M homozygotes, with heterozygotes developing CP at a slower rate. [PMID: 40992738](https://pubmed.ncbi.nlm.nih.gov/40992738/) replicates the mechanism in Cpa1 N256K, confirms misfolding and UPR activation in the pancreas itself, and gives the severity ordering T221M > N256K. [PMID: 35428786](https://pubmed.ncbi.nlm.nih.gov/35428786/) excludes DDIT3/CHOP as the mediator. The three papers using Pnlip-null mice, [PMID: 12915407](https://pubmed.ncbi.nlm.nih.gov/12915407/), [PMID: 31917686](https://pubmed.ncbi.nlm.nih.gov/31917686/) and [PMID: 40460832](https://pubmed.ncbi.nlm.nih.gov/40460832/), together supply the allele-series control that the seed YAML omits and that carries the strongest support in this report.

Papers constraining the human genetics: [PMID: 37270400](https://pubmed.ncbi.nlm.nih.gov/37270400/) (373 probands, the REFUTE edge, with protease-sensitive variants in 5 of 373), [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) (1,829 CP patients across Germany, France and Japan with all 13 exons sequenced) and [PMID: 38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/) (1,082 Chinese CP cases against 1,196 controls, carrier frequency not differing between groups, plus the taxonomy complication). These three are the whole human genetic evidence base for the hypothesis, and pooling them is what moved the bound from OR 78 to OR 8.9.

Papers describing the human patients: [PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/) (2 T221M brothers with apparent normal development and an overall good state of health), [PMID: 35284057](https://pubmed.ncbi.nlm.nih.gov/35284057/) (1 W419* girl, otherwise normal health and appropriate growth), [PMID: 37926600](https://pubmed.ncbi.nlm.nih.gov/37926600/) (3 patients) and [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/) (6 Amish children, 2 of whom were tested for fecal elastase), plus the pre-genomic case reports [PMID: 6714581](https://pubmed.ncbi.nlm.nih.gov/6714581/), [PMID: 6153713](https://pubmed.ncbi.nlm.nih.gov/6153713/), [PMID: 4627134](https://pubmed.ncbi.nlm.nih.gov/4627134/), [PMID: 5557311](https://pubmed.ncbi.nlm.nih.gov/5557311/), [PMID: 14169458](https://pubmed.ncbi.nlm.nih.gov/14169458/), [PMID: 437399](https://pubmed.ncbi.nlm.nih.gov/437399/) and [PMID: 3761614](https://pubmed.ncbi.nlm.nih.gov/3761614/), which have no genotype and so cannot be assigned to an allele class. [PMID: 19008259](https://pubmed.ncbi.nlm.nih.gov/19008259/) supplies the assay artefact that reinterprets the only human support evidence.

Papers retrieved that proved not relevant to this hypothesis, recorded so the search is auditable: the PLRP1 and PLRP2 knockout studies ([PMID: 21115337](https://pubmed.ncbi.nlm.nih.gov/21115337/), [PMID: 37468762](https://pubmed.ncbi.nlm.nih.gov/37468762/), [PMID: 32428799](https://pubmed.ncbi.nlm.nih.gov/32428799/), [PMID: 31199585](https://pubmed.ncbi.nlm.nih.gov/31199585/), [PMID: 19451396](https://pubmed.ncbi.nlm.nih.gov/19451396/)) concern paralogues with different tissue distributions; the MANF knockout papers ([PMID: 40766657](https://pubmed.ncbi.nlm.nih.gov/40766657/), [PMID: 41548806](https://pubmed.ncbi.nlm.nih.gov/41548806/)) and the GCN2 asparaginase paper ([PMID: 26968207](https://pubmed.ncbi.nlm.nih.gov/26968207/)) show that ER stress sensitises the pancreas to injury in general, which raises the prior for the mechanism without bearing on PNLIP; the remainder are lipase-pharmacology and gut-hormone studies retrieved by keyword.

---

## Limitations and knowledge gaps

### G1. No human CPLD patient has had a pancreatitis work-up <i class="fa-circle-question"></i>

**Scope:** the species-transfer step, which is the only step that makes the hypothesis clinically relevant.
**Why it matters:** this single datum determines whether the KB status should rise or fall.
**What was checked:** all four genotype-confirmed case reports ([PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/), [PMID: 35284057](https://pubmed.ncbi.nlm.nih.gov/35284057/), [PMID: 37926600](https://pubmed.ncbi.nlm.nih.gov/37926600/), [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/)), 12 patients in total. None states that imaging or a CP assessment was performed. The seed YAML phrase "imaging was normal where done" is an unverified denominator.
**Resolution:** cross-sectional MRI/MRCP plus secretin testing in the existing Amish S290N cohort and the T221M siblings. Exact one-sided 95% upper bounds on childhood CP penetrance given zero cases among k assessed patients: k = 3 gives 63.2%, k = 6 gives 39.3%, k = 12 gives 22.1%, k = 20 gives 13.9%, k = 50 gives 5.8%.

### G2. No aged Pnlip-null histology <i class="fa-circle-question"></i>

**Scope:** the allele-series control that carries the strongest support in this report.
**Why it matters:** the gain-of-function argument rests on an absence of report, not a documented negative.
**What was checked:** [PMID: 12915407](https://pubmed.ncbi.nlm.nih.gov/12915407/), [PMID: 31917686](https://pubmed.ncbi.nlm.nih.gov/31917686/) and [PMID: 40460832](https://pubmed.ncbi.nlm.nih.gov/40460832/) all use Pnlip−/− mice and none reports pancreatic histology at 12 months.
**Resolution:** age Pnlip−/− mice to 12 months beside Pnlip T221M homozygotes on the same background and score pancreatic histology blind.

### G3. The mouse transcriptome is not deposited <i class="fa-circle-xmark"></i>

**Scope:** the UPR-to-apoptosis link.
**Why it matters:** this is the mechanistic bridge from ER stress to acinar cell loss and it rests entirely on the authors' own analysis.
**What was checked:** NCBI eutils, db=gds and db=sra, 2026-11-29, six query terms, all returning 0 records, with four positive controls on the same endpoint returning 17 to 282 records.
**Resolution:** the authors deposit the series, or a curator locates an accession in the full text, which was not accessible in this run.

### G4. The effector of acinar death is unidentified <i class="fa-circle-question"></i>

**Scope:** the UPR-to-apoptosis link at mechanism level.
**Why it matters:** it is the obvious drug target and the obvious biomarker, and the first candidate is excluded.
**What was checked:** [PMID: 35428786](https://pubmed.ncbi.nlm.nih.gov/35428786/) shows CPA1 N256K × Ddit3-KO mice develop CP with a similar time course as the parent strain, so DDIT3/CHOP is not the mediator and not a viable target.
**Resolution:** genetic epistasis against the other UPR arms (Atf6, Ern1/Xbp1, Eif2ak3/PERK) in the same crossing design.

### G5. The misfolding and protease-sensitive classes overlap <i class="fa-scale-balanced"></i>

**Scope:** the variant taxonomy the hypothesis relies on.
**Why it matters:** if the classes are not exclusive, the contrast between the SUPPORT and REFUTE evidence in the seed YAML is not a clean contrast, and the structural separation in Key finding 1 loses force.
**What was checked:** [PMID: 38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/) reports that p.F300L and p.A433T both misfold, aggregate and raise ER stress, and p.F300L was classed as protease-sensitive. [PMID: 39265662](https://pubmed.ncbi.nlm.nih.gov/39265662/) reports that p.P245A has a secretion defect and accumulates intracellularly, another crossing.
**Resolution:** a single laboratory assays all PNLIP disease alleles side by side for secretion, detergent-insoluble aggregation, BiP induction and protease susceptibility, and publishes a per-allele matrix.

### G6. No curated gene-disease edge for PNLIP and pancreatitis <i class="fa-database"></i>

**Scope:** source-level absence.
**Why it matters:** the hypothesis predicts a relationship that no curation body has evaluated.
**What was checked:** GenCC submissions export, 2026-11-29, 30,388 rows, 19 submitters: 3 PNLIP assertions, all for lipase deficiency, none using a pancreatitis term, while 12 of 21 assertions across six compared genes do. ClinGen has submitted nothing for PNLIP, and the ClinGen API returned 404, so that part is inferred from the GenCC export rather than verified at source.
**Resolution:** a dedicated ClinGen expert panel curation of PNLIP and chronic pancreatitis would convert an untested prediction into a scored one.

### G7. ClinVar cannot adjudicate between the models <i class="fa-magnifying-glass"></i>

**Scope:** source-level absence.
**What was checked:** 312 PNLIP records, 2026-11-29; only 4 carry the CPLD trait; p.S290N and p.W102* are absent entirely; the pathogenic set is dominated by truncating and copy-number alleles with trait "not provided".
**Resolution:** submitters add disease terms and zygosity to existing PNLIP records, which would surface any truncating-allele homozygote with a normal pancreas, the natural human control.

### G8. Mouse pancreatic expression dose was never obtained <i class="fa-triangle-exclamation"></i>

**Scope:** the dose argument in Key finding 7.
**What was checked:** EBI Expression Atlas returned 404 on 2026-11-29. Analysis A10 is labelled **skipped**, not partial, because no substitute source (Bgee, Tabula Muris) was queried.
**Resolution:** query Bgee or Tabula Muris Senis for mouse pancreatic Pnlip and Cpa1 and recompute the ratio in the species where the severity ordering was observed.

### G9. Whether human acinar cells clear mutant PNLIP better than mouse ones <i class="fa-circle-question"></i>

**Scope:** the species-transfer step at mechanism level.
**Why it matters:** this is the one explanation that reconciles the mouse phenotype with the human negative without discarding either.
**What was checked:** nothing. No study compares ERAD or autophagic flux for mutant PNLIP between species.
**Resolution:** patient-derived or iPSC-derived acinar organoids carrying T221M or S290N, with ERAD and autophagy flux measured against mouse knock-in acinar cells.

### Statistical and methodological limitations of this report

The structural analysis uses n = 3 misfolding and n = 2 protease-sensitive alleles; neither permutation result is strong evidence alone, and the two-sided RSA p-value is 0.099. The pooled power calculation infers zero-carrier counts from the absence of a report rather than from published per-allele tables, and applies a gnomAD global allele frequency to Japanese and Chinese cohorts with different backgrounds. The fecal elastase model assumes a log-normal healthy distribution with geometric SD 2.0 and treats dilution as a scalar. The expression-dose argument compares two human reference atlases at n = 2 gene-model pairs. One citation snippet for [PMID: 36631248](https://pubmed.ncbi.nlm.nih.gov/36631248/) failed validation against the stored abstract: the wording used was "Heterozygous mice developed mild CP", while the abstract says "Heterozygotes also developed CP although at a slower rate". The claim is the same; the quotation was not verbatim, and it is corrected here.

---

## Discriminating tests

### T1. <i class="fa-microscope"></i> Imaging the existing allele series (highest value, lowest cost)

**Stratification:** p.W102* carriers (true null, NMD expected) against p.T221M and p.S290N homozygotes (aggregating).
**Sample type:** MRI/MRCP, secretin-enhanced where tolerated.
**Biomarkers:** pancreatic volume, Cambridge classification, T1 signal intensity ratio, fecal elastase measured on **dried** stool to remove the dilution artefact, serum trypsinogen.
**Expected result:** under proteotoxicity, acinar injury appears in the aggregating group only. Under loss of secretion, the groups are indistinguishable.
**Why it is efficient:** the patients already exist. The Amish S290N cohort of 6 is the largest single genotype group reported.

### T2. <i class="fa-flask"></i> Aged null-versus-knock-in mouse histology

**Model:** Pnlip−/− and Pnlip T221M homozygotes on the same background, aged to 12 months.
**Readout:** blind scoring of atrophy, acinar loss, fibrosis, fatty change and immune infiltration.
**Expected result:** under proteotoxicity, pathology in T221M only. If both show pathology, the T221M phenotype is attributable to lipase loss and the hypothesis fails at its strongest point.
**Why it matters:** it converts G2 from an absence of report into a documented result.

### T3. <i class="fa-dna"></i> Knock-in of a true null allele

**Model:** Pnlip p.W102* knock-in, which should undergo NMD, beside Pnlip T221M, avoiding the p.W419* confound (last exon, escapes NMD, misfolds).
**Expected result:** W102* phenocopies Pnlip−/−; T221M does not.

### T4. <i class="fa-vial"></i> Per-allele biochemical matrix in one laboratory

**Alleles:** T221M, S290N, R188C, W102*, W419*, F300L, A433T, I265R, P245A, S304F, F314L.
**Assays:** secretion, detergent-insoluble fraction, BiP protein and mRNA, XBP1 splicing, trypsin and CTRC susceptibility.
**Expected result:** resolves G5 and gives the KB a defensible variant taxonomy in place of two overlapping labels.

### T5. <i class="fa-flask"></i> UPR-arm epistasis

**Design:** Pnlip T221M crossed to Atf6−/−, Xbp1 acinar-conditional and Eif2ak3−/−, following the CHOP design that already returned a clean negative.
**Expected result:** identifies the arm that carries acinar death, which is the missing effector in G4 and the only plausible drug target in this pathway.

### T6. <i class="fa-microscope"></i> Cross-species clearance comparison

**Material:** patient-derived or iPSC-derived human acinar organoids carrying T221M or S290N, against mouse knock-in acinar cells.
**Readout:** ERAD flux, autophagic flux, aggregate half-life, BiP induction per unit mutant protein.
**Expected result:** if human cells clear the mutant faster per unit load, the mouse overstates the injury and the hypothesis should be scoped to mouse.

---

## Curation leads

All items below are leads requiring curator verification.

### Candidate evidence references with exact snippets to verify

| Reference | Proposed direction | Verbatim snippet |
|---|---|---|
| PMID:12915407 | SUPPORT, MODEL_ORGANISM (allele-series control) | "The PTL-/- mice grew normally and displayed similar body weight as their PTL+/+ littermates." and "comparison of fecal fat content revealed similar overall fat absorption efficiency between PTL+/+ and PTL-/- mice" |
| PMID:40992738 | SUPPORT, MODEL_ORGANISM | "Both mutant proteins misfolded in the pancreas, inducing endoplasmic reticulum stress and activating the unfolded protein response." and "CP progression was slower and less severe in Cpa1 N256K mice compared with Pnlip T221M mice" |
| PMID:37926600 | SUPPORT (molecular) and QUALIFY (allele split) | "All three variants had secretion defects. Notably, the p.R188C and p.W419∗ variants induced misfolding of PNLIP and accumulated as detergent-insoluble aggregates resulting in elevated BiP at both protein and mRNA levels indicating increased ER stress." |
| PMID:25862608 | SUPPORT, IN_VITRO | "Our results demonstrate that the presence of methionine at position 221 in the PNLIP protein sequence causes misfolding and aggregation of the p.T221M mutant inside the cell." |
| PMID:30789418 | REFUTE, INDIRECT, HUMAN_CLINICAL | "We analyzed all 13 PNLIP exons in 429 nonalcoholic patients with CP and 600 control subjects from Germany, in 632 patients and 957 controls from France, and in 223 patients and 1,070 controls from Japan by DNA sequencing." |
| PMID:38485544 | REFUTE and QUALIFY | "The variant carrier frequency did not differ between the groups." and "both variants exhibited an increased tendency to misfold, leading to intracellular retention as insoluble aggregates, reduced secretion, and elevated ER stress" |
| PMID:19008259 | CONFOUNDER on the existing SUPPORT edge | "Conventional extraction methods for FE-1 analysis can give false-positive results with watery stools." and "A 1:2 dilution in water, mimicking a loose stool, was found to affect FE-1 results obtained using the conventional wet extraction procedure." |
| PMID:35428786 | REFUTE of the CHOP sub-edge | "CPA1 N256K x Ddit3-KO mice developed chronic pancreatitis with a similar time course and features as the CPA1 N256K parent strain. In contrast, Ddit3-KO mice showed no pancreas pathology." |
| PMID:39265662 | COMPETING, IN_VITRO | "variants F300L, S304F, and F314L were secreted at high levels, while P245A had a secretion defect and accumulated inside the cells" |
| PMID:24262094 | QUALIFY, HUMAN_CLINICAL | "a rare monoenzymatic form of exocrine pancreatic failure characterized by decreased absorption of dietary fat and greasy voluminous stools, but apparent normal development and an overall good state of health" |
| PMID:35284057 | QUALIFY, HUMAN_CLINICAL | "PNLIP deficiency should be suspected in patients with steatorrhea who have low pancreatic lipase and an otherwise normal health and appropriate growth." |
| PMID:36631248 | existing SUPPORT edge, snippet correction | "Heterozygotes also developed CP although at a slower rate." (replaces the non-verbatim paraphrase "Heterozygous mice developed mild CP") |

### Candidate pathophysiology nodes and edges

- Node `misfolded PNLIP aggregate (ER-retained, detergent-insoluble)`, with an incoming edge from `biallelic buried-core PNLIP missense` and an outgoing edge to `unfolded protein response`.
- Edge `unfolded protein response → acinar apoptosis`, MODEL_ORGANISM only, flagged as not independently reanalysable (G3).
- Edge `DDIT3/CHOP → acinar apoptosis`, status **CONTRADICTED** on [PMID: 35428786](https://pubmed.ncbi.nlm.nih.gov/35428786/).
- Confounder path `loss of secreted lipase → steatorrhoea → watery stool → low wet-extraction FE-1`, so that the existing SUPPORT edge on [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/) is not read as acinar injury.
- Node `Pnlip-null allele` with an explicit negative edge to `chronic pancreatitis`, annotated as absence of report rather than documented negative.

### Candidate ontology terms

| Term | ID | Use |
|---|---|---|
| pancreatic acinar cell | CL:0002064 | the injured cell type |
| response to endoplasmic reticulum stress | GO:0034976 | the mechanism node |
| IRE1-mediated unfolded protein response | GO:0036498 | candidate effector arm (T5) |
| ATF6-mediated unfolded protein response | GO:0036503 | candidate effector arm (T5) |
| PERK-mediated unfolded protein response | GO:0070059 | candidate effector arm (T5) |
| pancreatitis | MONDO:0005003 | the clinical outcome node |
| Exocrine pancreatic insufficiency | HP:0001738 | the established phenotype |
| Steatorrhea | HP:0002570 | the established phenotype |
| Pancreatic fibrosis | HP:0100732 | the predicted phenotype in the aggregating subtype |

### Candidate subtype restrictions and status changes

- Keep `status: EMERGING`. The evidence does not support promotion, and it does not support demotion to SPECULATIVE given the knock-in plus the null-allele control.
- Add a subtype restriction: the hypothesis applies to **biallelic aggregating alleles** (p.T221M, p.S290N, p.R188C, p.W419*).
- Add an explicit exclusion for **heterozygous carriers**, bounded below OR 8.86 by 3,284 pooled CP cases.
- Add an explicit exclusion for **p.W102\***, which has a secretion defect without reported aggregation and is the natural human control.
- Annotate the [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/) SUPPORT edge with the wet-extraction confounder and downgrade its weight.
- Strengthen the [PMID: 37270400](https://pubmed.ncbi.nlm.nih.gov/37270400/) REFUTE edge by adding [PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) and [PMID: 38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/) as co-citations, and record the pooled bound (OR 8.86) in place of the single-cohort bound (OR 78).
- Add [PMID: 12915407](https://pubmed.ncbi.nlm.nih.gov/12915407/) as a new SUPPORT edge. It is the strongest evidence in the file and the seed YAML does not cite it.

### Candidate `knowledge_gaps` entries

1. No human CPLD patient has a reported pancreatitis work-up (0 of 12 genotype-confirmed patients, search date 2026-11-29).
2. No aged Pnlip-null pancreatic histology has been published (3 papers using the strain checked).
3. No Pnlip mutant transcriptome is deposited in GEO or SRA (eutils db=gds and db=sra, 6 queries, 0 records, 4 positive controls returning 17 to 282, 2026-11-29).
4. The effector of acinar death downstream of the UPR is unidentified; DDIT3/CHOP is excluded.
5. The misfolding and protease-sensitive variant classes overlap, so the taxonomy the hypothesis relies on is not established.
6. No GenCC submitter and no ClinGen expert panel has evaluated a PNLIP and chronic pancreatitis relationship (GenCC export 2026-11-29, 30,388 rows, 19 submitters).
7. ClinVar carries disease terms for only 4 of 312 PNLIP records, so truncating-allele homozygotes cannot be identified from it.
8. Mouse pancreatic Pnlip and Cpa1 expression was not obtained (EBI Expression Atlas 404, no substitute queried); the expression-dose argument rests on human atlases only.

### Candidate discussion prompts

- The seed YAML phrase "imaging was normal where done" has no traceable denominator in any of the four genotype-confirmed case reports. Should the KB record it as an unverified claim?
- The mouse evidence and the human evidence point in opposite directions and both are sound. Should the KB carry a species-scope annotation on hypotheses whose only positive evidence is a model organism?

---

## Proposed follow-up actions

<i class="fa-arrow-right"></i> **Resolvable from existing material.** Query Bgee or Tabula Muris Senis for mouse pancreatic Pnlip and Cpa1 to close analysis A10, currently labelled skipped. Replay `outputs/clinvar_PNLIP_esummary.csv` and `outputs/fecal_elastase_dilution_model.csv` so every output in the bundle has a replay record. Re-verify the ClinGen gene-disease validity status for PNLIP through a working endpoint, since the current statement is inferred from the GenCC export rather than read at source.

<i class="fa-arrow-right"></i> **For curators.** Apply the subtype restriction and the two explicit exclusions listed above, add [PMID: 12915407](https://pubmed.ncbi.nlm.nih.gov/12915407/) as a SUPPORT edge, annotate the fecal elastase edge with the dilution confounder, and record the pooled-cohort bound on the REFUTE edge. Raise the PNLIP and chronic pancreatitis relationship with a ClinGen expert panel.

<i class="fa-arrow-right"></i> **For clinicians with access to the patients.** T1 is the single highest-value study in this report. Six Amish S290N homozygotes and two T221M brothers, imaged once, with fecal elastase measured on dried stool, would move the hypothesis out of EMERGING in either direction. If a p.W102* homozygote can be included, the comparison becomes a direct test of proteotoxicity against loss of secretion in humans.

<i class="fa-arrow-right"></i> **For the mouse laboratories.** T2 costs one aging cohort and would convert the strongest support in this report from an absence of report into a documented result. T5 reuses the crossing design that already returned a clean negative for CHOP and would identify the effector arm.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist environment](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_environment.json)
![OpenScientist plot 1](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_1.png)
![OpenScientist plot 2](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_2.png)
![OpenScientist plot 3](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_3.png)
![OpenScientist plot 4](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_4.png)
![OpenScientist plot 5](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_figures_plot_5.png)
- [OpenScientist file sizes](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_file_sizes.json)
- [OpenScientist gencc PNLIP assertions](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_gencc_PNLIP_assertions.csv)
- [OpenScientist geo search Xiao pancreatitis](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_geo_search_Xiao_pancreatitis.csv)
- [OpenScientist gnomad PNLIP r4 response](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_gnomad_PNLIP_r4_response.json)
- [OpenScientist hpa raw responses](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_hpa_raw_responses.json)
- [OpenScientist ncbi search log iter2](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_ncbi_search_log_iter2.json)
- [OpenScientist ncbi search log iter2b](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_ncbi_search_log_iter2b.json)
- [OpenScientist preflight iter3](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_preflight_iter3.json)
- [OpenScientist replay verification](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_logs_replay_verification.json)
- [OpenScientist PNLIP 1N8S per residue rsa](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_PNLIP_1N8S_per_residue_rsa.csv)
- [OpenScientist allele series discriminator](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_allele_series_discriminator.csv)
- [OpenScientist clinvar PNLIP esummary](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_clinvar_PNLIP_esummary.csv)
- [OpenScientist combined cohort power](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_combined_cohort_power.csv)
- [OpenScientist cpld confirmed cases](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_cpld_confirmed_cases.csv)
- [OpenScientist cpld penetrance upper bound](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_cpld_penetrance_upper_bound.csv)
- [OpenScientist evidence weight summary](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_evidence_weight_summary.csv)
- [OpenScientist fecal elastase dilution model](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_fecal_elastase_dilution_model.csv)
- [OpenScientist fecal elastase false EPI table](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_fecal_elastase_false_EPI_table.csv)
- [OpenScientist gencc pancreatitis gene comparison](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_gencc_pancreatitis_gene_comparison.csv)
- [OpenScientist gnomad v4 PNLIP variants](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_gnomad_v4_PNLIP_variants.csv)
- [OpenScientist gtex pancreas median tpm](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_gtex_pancreas_median_tpm.json)
- [OpenScientist hpa pancreas nTPM](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_hpa_pancreas_nTPM.csv)
- [OpenScientist lifespan scaling](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_lifespan_scaling.csv)
- [OpenScientist masson power analysis](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_masson_power_analysis.csv)
- [OpenScientist masson power summary](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_masson_power_summary.json)
- [OpenScientist pdb1N8S to uniprot map](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_pdb1N8S_to_uniprot_map.json)
- [OpenScientist permutation replay audit](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_permutation_replay_audit.csv)
- [OpenScientist pnlip CP cohorts](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_pnlip_CP_cohorts.csv)
- [OpenScientist rsa permutation results](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_rsa_permutation_results.json)
- [OpenScientist variant distance to catalytic triad](openscientist_artifacts/kb_hypotheses_Congenital_Pancreatic_Lipase_Deficiency_misfolding_proteotoxicity_openscientist_artifacts_outputs_variant_distance_to_catalytic_triad.csv)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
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

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 9 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0036503` (1 mention) - the report calls it "ATF6-mediated unfolded protein response"; GO calls it **ERAD pathway**
- `GO:0070059` (1 mention) - the report calls it "PERK-mediated unfolded protein response"; GO calls it **intrinsic apoptotic signaling pathway in response to endoplasmic reticulum stress**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0005003` (1 mention) - the report calls it "pancreatitis"; MONDO calls it **chronic pancreatitis**