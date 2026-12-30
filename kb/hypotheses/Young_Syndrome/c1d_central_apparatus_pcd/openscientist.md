---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T03:56:22.871948'
end_time: '2026-12-05T05:31:34.280019'
duration_seconds: 5711.41
template_file: templates/hypothesis_deep_research.md
template_variables:
  disease_name: Young Syndrome
  category: Complex
  hypothesis_group_id: c1d_central_apparatus_pcd
  hypothesis_label: Unrecognized C1d central-apparatus primary ciliary dyskinesia
  hypothesis_status: EMERGING
  hypothesis_yaml: "hypothesis_group_id: c1d_central_apparatus_pcd\nhypothesis_label:\
    \ Unrecognized C1d central-apparatus primary ciliary dyskinesia\nstatus: EMERGING\n\
    description: Some patients given the Young syndrome diagnosis may have primary\
    \ ciliary dyskinesia caused\n  by defects of the C1d projection (CFAP221 and related\
    \ genes), which leaves ciliary ultrastructure, situs\n  and nasal nitric oxide\
    \ normal and so evades the tests used to exclude PCD. Supported by one CFAP221\n\
    \  patient with the triad.\nevidence:\n- reference: PMID:38960684\n  reference_title:\
    \ 'Primary Ciliary Dyskinesia Due to Compound Heterozygous Variants in CFAP221\
    \ with Obstructive\n    Azoospermia: Young''s Syndrome May Be a Phenotype of Primary\
    \ Ciliary Dyskinesia.'\n  supports: SUPPORT\n  evidence_source: HUMAN_CLINICAL\n\
    \  snippet: Distinguishing PCD from Young's syndrome in patients with the triad\
    \ of obstructive azoospermia,\n    sinusitis, and bronchiectasis is challenging.\
    \ Young's syndrome may be a phenotype of PCD.\n  explanation: The reporting authors\
    \ propose Young syndrome as a PCD phenotype after finding CFAP221 variants."
  artifact_dir: kb/hypotheses/Young_Syndrome/c1d_central_apparatus_pcd/openscientist_artifacts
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
provider_job_id: 9ebb9718-9740-435c-b654-74ef0b3e7c79
provider_job_url: https://www.openscientist.io/job/9ebb9718-9740-435c-b654-74ef0b3e7c79
run_metadata:
  job_id: 9ebb9718-9740-435c-b654-74ef0b3e7c79
citation_count: 24
term_validation:
  total_terms: 10
  verified: 9
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - ORPHA
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 61
artifact_sources:
  openscientist_artifacts_zip: 61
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
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig01_hendry_birthcohort_and_gnomad_constraint.png
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig01_hendry_birthcohort_and_gnomad_constraint.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig01 hendry birthcohort and gnomad constraint
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig02_clinvar_young_syndrome_label_by_gene.png
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig02_clinvar_young_syndrome_label_by_gene.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig02 clinvar young syndrome label by gene
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig03_gnomad_biallelic_pLoF_module_burden.png
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig03_gnomad_biallelic_pLoF_module_burden.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig03 gnomad biallelic pLoF module burden
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig04_hpa_efferent_duct_ciliated_enrichment.png
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig04_hpa_efferent_duct_ciliated_enrichment.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig04 hpa efferent duct ciliated enrichment
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig05_panelapp_rating_vs_pLoF_burden.png
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig05_panelapp_rating_vs_pLoF_burden.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig05 panelapp rating vs pLoF burden
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig06_pubmed_temporal_collapse_young_syndrome.png
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig06_pubmed_temporal_collapse_young_syndrome.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig06 pubmed temporal collapse young syndrome
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig07_causal_chain_edge_evidence_strength.png
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig07_causal_chain_edge_evidence_strength.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig07 causal chain edge evidence strength
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_replay_verification_20261205.json
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_replay_verification_20261205.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist replay verification 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_search_log_iter2_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_search_log_iter2_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist search log iter2 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_search_log_iter3_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_search_log_iter3_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist search log iter3 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_search_log_iter4_pubmed_year_bins_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_search_log_iter4_pubmed_year_bins_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist search log iter4 pubmed year bins 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_clinvar_CFAP221_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_clinvar_CFAP221_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinvar CFAP221 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_clinvar_all_YoungSyndrome_variants_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_clinvar_all_YoungSyndrome_variants_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinvar all YoungSyndrome variants 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gencc_cp_genes_pcd_validity.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gencc_cp_genes_pcd_validity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc cp genes pcd validity
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gencc_pcd_cp_gene_validity_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gencc_pcd_cp_gene_validity_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc pcd cp gene validity 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gnomad_v4_CFAP221_HC_pLoF_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gnomad_v4_CFAP221_HC_pLoF_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad v4 CFAP221 HC pLoF 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gnomad_v4_pLoF_burden_PCD_genes_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gnomad_v4_pLoF_burden_PCD_genes_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad v4 pLoF burden PCD genes 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_C1d_tissue_expression_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_C1d_tissue_expression_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa C1d tissue expression 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_ED_vs_respiratory_ratio_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_ED_vs_respiratory_ratio_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa ED vs respiratory ratio 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_consensus_tissue_nTPM_C1d_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_consensus_tissue_nTPM_C1d_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa consensus tissue nTPM C1d 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_singlecell_efferentduct_C1d_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_singlecell_efferentduct_C1d_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa singlecell efferentduct C1d 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_singlecell_specificity_C1d_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_singlecell_specificity_C1d_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa singlecell specificity C1d 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_medgen_C0340037_YoungSyndrome_20261205.json
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_medgen_C0340037_YoungSyndrome_20261205.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist medgen C0340037 YoungSyndrome 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_panelapp_C1d_gene_panels_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_panelapp_C1d_gene_panels_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist panelapp C1d gene panels 20261205
- filename: kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_pubmed_year_bins_YoungSyndrome_20261205.csv
  path: openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_pubmed_year_bins_YoungSyndrome_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pubmed year bins YoungSyndrome 20261205
- filename: provenance.json
  path: openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_clinvar_CFAP221_20261205.csv
  path: openscientist_artifacts/provenance_clinvar_CFAP221_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinvar CFAP221 20261205
- filename: provenance_clinvar_all_YoungSyndrome_variants_20261205.csv
  path: openscientist_artifacts/provenance_clinvar_all_YoungSyndrome_variants_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinvar all YoungSyndrome variants 20261205
- filename: provenance_gencc_cp_genes_pcd_validity.csv
  path: openscientist_artifacts/provenance_gencc_cp_genes_pcd_validity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc cp genes pcd validity
- filename: provenance_gencc_pcd_cp_gene_validity_20261205.csv
  path: openscientist_artifacts/provenance_gencc_pcd_cp_gene_validity_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gencc pcd cp gene validity 20261205
- filename: provenance_gnomad_v4_CFAP221_HC_pLoF_20261205.csv
  path: openscientist_artifacts/provenance_gnomad_v4_CFAP221_HC_pLoF_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad v4 CFAP221 HC pLoF 20261205
- filename: provenance_gnomad_v4_HC_pLoF_alleles_20261205.csv
  path: openscientist_artifacts/provenance_gnomad_v4_HC_pLoF_alleles_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad v4 HC pLoF alleles 20261205
- filename: provenance_gnomad_v4_pLoF_burden_PCD_genes_20261205.csv
  path: openscientist_artifacts/provenance_gnomad_v4_pLoF_burden_PCD_genes_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gnomad v4 pLoF burden PCD genes 20261205
- filename: provenance_hpa_C1d_tissue_expression_20261205.csv
  path: openscientist_artifacts/provenance_hpa_C1d_tissue_expression_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa C1d tissue expression 20261205
- filename: provenance_hpa_ED_vs_respiratory_ratio_20261205.csv
  path: openscientist_artifacts/provenance_hpa_ED_vs_respiratory_ratio_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa ED vs respiratory ratio 20261205
- filename: provenance_hpa_consensus_tissue_nTPM_C1d_20261205.csv
  path: openscientist_artifacts/provenance_hpa_consensus_tissue_nTPM_C1d_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa consensus tissue nTPM C1d 20261205
- filename: provenance_hpa_singlecell_efferentduct_C1d_20261205.csv
  path: openscientist_artifacts/provenance_hpa_singlecell_efferentduct_C1d_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa singlecell efferentduct C1d 20261205
- filename: provenance_hpa_singlecell_specificity_C1d_20261205.csv
  path: openscientist_artifacts/provenance_hpa_singlecell_specificity_C1d_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa singlecell specificity C1d 20261205
- filename: provenance_medgen_C0340037_YoungSyndrome_20261205.json
  path: openscientist_artifacts/provenance_medgen_C0340037_YoungSyndrome_20261205.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist medgen C0340037 YoungSyndrome 20261205
- filename: provenance_panelapp_C1d_gene_panels_20261205.csv
  path: openscientist_artifacts/provenance_panelapp_C1d_gene_panels_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist panelapp C1d gene panels 20261205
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
- filename: provenance_pubmed_year_bins_YoungSyndrome_20261205.csv
  path: openscientist_artifacts/provenance_pubmed_year_bins_YoungSyndrome_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pubmed year bins YoungSyndrome 20261205
- filename: provenance_replay_verification_20261205.json
  path: openscientist_artifacts/provenance_replay_verification_20261205.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist replay verification 20261205
- filename: provenance_search_log_iter2_20261205.csv
  path: openscientist_artifacts/provenance_search_log_iter2_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist search log iter2 20261205
- filename: provenance_search_log_iter3_20261205.csv
  path: openscientist_artifacts/provenance_search_log_iter3_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist search log iter3 20261205
- filename: provenance_search_log_iter4_pubmed_year_bins_20261205.csv
  path: openscientist_artifacts/provenance_search_log_iter4_pubmed_year_bins_20261205.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist search log iter4 pubmed year bins 20261205
---

## Question

# Mechanistic Hypothesis Search

You are evaluating a specific disease mechanism hypothesis for the Disorder
Mechanisms Knowledge Base. This is not a general disease overview. Use the
hypothesis YAML below as the seed claim, then search for evidence that supports,
refutes, qualifies, or competes with this hypothesis.

## Target Disease
- **Disease Name:** Young Syndrome
- **Category:** Complex

## Target Hypothesis
- **Hypothesis ID:** c1d_central_apparatus_pcd
- **Hypothesis Label:** Unrecognized C1d central-apparatus primary ciliary dyskinesia
- **Status in KB:** EMERGING

## Seed Hypothesis YAML

```yaml
hypothesis_group_id: c1d_central_apparatus_pcd
hypothesis_label: Unrecognized C1d central-apparatus primary ciliary dyskinesia
status: EMERGING
description: Some patients given the Young syndrome diagnosis may have primary ciliary dyskinesia caused
  by defects of the C1d projection (CFAP221 and related genes), which leaves ciliary ultrastructure, situs
  and nasal nitric oxide normal and so evades the tests used to exclude PCD. Supported by one CFAP221
  patient with the triad.
evidence:
- reference: PMID:38960684
  reference_title: 'Primary Ciliary Dyskinesia Due to Compound Heterozygous Variants in CFAP221 with Obstructive
    Azoospermia: Young''s Syndrome May Be a Phenotype of Primary Ciliary Dyskinesia.'
  supports: SUPPORT
  evidence_source: HUMAN_CLINICAL
  snippet: Distinguishing PCD from Young's syndrome in patients with the triad of obstructive azoospermia,
    sinusitis, and bronchiectasis is challenging. Young's syndrome may be a phenotype of PCD.
  explanation: The reporting authors propose Young syndrome as a PCD phenotype after finding CFAP221 variants.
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
result beneath `kb/hypotheses/Young_Syndrome/c1d_central_apparatus_pcd/openscientist_artifacts`. Do not create an empty bundle when no data
source was accessed and no analysis ran. Give each artifact a stable relative
path and connect computed claims to their input, method, and output artifacts.
Do not bundle large recoverable raw
downloads, a provider data lake, controlled/patient-level data, credentials, or
signed URLs; record their stable external identifiers, versions, and checksums
instead. State explicitly when an expected artifact is external, local-only,
missing, or was not produced.


## Output

# Unrecognized C1d central-apparatus primary ciliary dyskinesia as a mechanism of Young syndrome

**Hypothesis ID:** `c1d_central_apparatus_pcd` | **Disease:** Young Syndrome (Complex) | **KB status at start:** EMERGING
**Search date:** 2026-12-05 | **Iterations:** 5 | **Findings recorded:** 12 | **Papers reviewed:** 37
**Artifact bundle:** `kb/hypotheses/Young_Syndrome/c1d_central_apparatus_pcd/openscientist_artifacts` (32 files + `MANIFEST.yaml`, all checksums verified, 2 replays passed)

---

## Summary

The hypothesis makes two claims, and the evidence separates them cleanly. The first claim, that C1d central-apparatus primary ciliary dyskinesia exists and evades every non-genetic test used to exclude PCD, is **established**. [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/) characterised C1d-defective PCD across CFAP46, CFAP54, CFAP74 and CFAP221 in multiple families and found normal situs composition, normal nasal nitric oxide production rates, normal ciliary ultrastructure on transmission electron microscopy and normal ciliary beating on high-speed videomicroscopy, with the defect visible only on an in-vitro ciliary transport assay. The authors state that these individuals "elude diagnosis when using the current diagnostic algorithm". [PMID: 42906914](https://pubmed.ncbi.nlm.nih.gov/42906914/) confirms the four genes form a physical complex in vivo, which validates treating them as one module. The diagnostic-evasion premise the seed hypothesis rests on is correct and is no longer emerging.

The second claim, that this explains Young syndrome, is **weakly supported and contradicted at the scale the historical syndrome required**. Three independent quantitative lines limit it. Population genetics: summing high-confidence predicted loss-of-function allele frequencies in gnomAD v4.1 and applying Hardy-Weinberg gives the four-gene C1d module a biallelic frequency of 1.145e-04, about 1 in 8,732 births, against the roughly 1 in 498 men that Young syndrome at its historical frequency would need, a 17.5-fold shortfall that is conservative because the same method overshoots accepted PCD prevalence by 5 to 12-fold. Epidemiology: re-analysis of [PMID: 8292944](https://pubmed.ncbi.nlm.nih.gov/8292944/) gives 114/227 (50.2%) in men born on or before 1955 versus 8/47 (17.0%) after, Fisher exact p=2.08e-05, OR=4.92 (95% CI 2.20-10.99), risk difference 33.2 percentage points, and a recessive Mendelian disease cannot produce a birth-cohort effect of that size. Phenotype: Young syndrome requires normal spermatogenesis and normal sperm behind a mechanical caput epididymal block ([PMID: 6689737](https://pubmed.ncbi.nlm.nih.gov/6689737/)), whereas every human C1d report with a characterised sperm phenotype describes asthenoteratozoospermia, a sperm-intrinsic defect.

What survives is narrower and still testable. Two computed results also move the hypothesis off its seed gene. CFAP46 has a biallelic pLoF burden of 1 in 11,818, 44.7-fold above CFAP221 at 1 in 527,893, and Human Protein Atlas single-cell data place CFAP46 (269.2 nCPM), CFAP54 (450.4) and CFAP74 (61.2) in epididymal efferent duct ciliated cells while CFAP221 shows no enrichment there at all. The seed hypothesis names the one C1d gene with the lowest population burden and the weakest reproductive-tract expression. **Verdict: partially supported, with the scope restricted to post-1955 births and the lead gene moved from CFAP221 to the C1d module with CFAP46 named first.**

---

## Executive judgment

<i class="fa-scale-balanced"></i> **Partially supported, with a required change of scope and a required change of gene.**

### What is established

<i class="fa-circle-check"></i> **C1d-defective PCD passes every phenotypic filter in the ERS diagnostic algorithm.** [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/): "C1d-defective primary ciliary dyskinesia is associated with normal situs composition, normal nasal nitric oxide production rates, normal ciliary ultrastructure by transmission electron microscopy and normal ciliary beating by high-speed videomicroscopy analysis", and PICADAR does not reliably detect it. The index Young syndrome case [PMID: 38960684](https://pubmed.ncbi.nlm.nih.gov/38960684/) matches: normal electron microscopy, nasal nitric oxide 116 nL/min, no situs inversus, compound heterozygous pathogenic CFAP221. [PMID: 31636325](https://pubmed.ncbi.nlm.nih.gov/31636325/) adds three siblings with biallelic CFAP221 loss of function and normal ciliary structure.

<i class="fa-circle-check"></i> **The four C1d genes are one biochemical module.** [PMID: 42906914](https://pubmed.ncbi.nlm.nih.gov/42906914/): "CFAP46 was found to form an in vivo complex with CFAP54, CFAP74, and CFAP221." This licenses the module-level burden arithmetic.

<i class="fa-circle-check"></i> **Reference nosology has already made the merge.** NCBI MedGen concept C0340037 (UID 137934) now carries the OMIM CILD55 definition: "Some patients with primary ciliary dyskinesia also exhibit obstructive azoospermia, a condition that has been designated 'Young syndrome'". All 8 ClinVar variants anywhere carrying a Young syndrome condition label are in CFAP221, cross-referenced to OMIM 279000.

### What is contradicted

<i class="fa-circle-xmark"></i> **Scale.** The C1d module biallelic pLoF frequency of 1 in 8,732 falls 17.5-fold short of the roughly 1 in 498 men that Young syndrome at 50.2% of obstructive azoospermia would require. The calibration check makes this conservative: the same summed-HC-pLoF method applied to classic PCD genes (DNAH5, CCDC40, DNAI1, CCNO) returns 1 in 1,645, already 5 to 12-fold above the accepted PCD prevalence of 1 in 7,500 to 1 in 20,000, so every value here is an inflated upper bound.

<i class="fa-circle-xmark"></i> **The birth-cohort effect.** Allele frequencies in a stable population do not change within one generation. The 2.9-fold fall in Young syndrome incidence between men born before and after 1955 (OR=4.92, Fisher p=2.08e-05) cannot be produced by a recessive genotype. Calomel was withdrawn from UK teething powders in 1955.

<i class="fa-circle-xmark"></i> **Phenotype direction.** Young syndrome is sperm-extrinsic: "normal spermatogenesis; the azoospermia is due to obstruction of the epididymis by inspissated secretions" and "The sperm themselves appear to be normal" ([PMID: 6689737](https://pubmed.ncbi.nlm.nih.gov/6689737/)). The documented human C1d reproductive phenotype is sperm-intrinsic: [PMID: 40272718](https://pubmed.ncbi.nlm.nih.gov/40272718/) found "Abnormalities in the morphology and ultrastructure of sperm flagella" in two biallelic CFAP221 men, and [PMID: 42906914](https://pubmed.ncbi.nlm.nih.gov/42906914/) reports "Cfap46-deficient males were infertile due to significantly decreased sperm count, motility, and severe axonemal disruptions". A man with asthenoteratozoospermia has sperm in his ejaculate and would not be diagnosed with obstructive azoospermia.

<i class="fa-triangle-exclamation"></i> **The defining C1d cohort reports no reproductive phenotype.** An automated term scan of the full [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/) abstract for azoosperm, infertil, subfertil, fertil, sperm, epididym and ICSI returned **none of the seven terms**. This is an absence from the abstract, not a demonstrated absence in the cohort, because the full text was not retrieved.

### The restated hypothesis

<i class="fa-lightbulb"></i> A small number of men born after 1955 who meet the Young syndrome triad have C1d-defective primary ciliary dyskinesia, most probably from CFAP46 rather than CFAP221, which passes every phenotypic PCD test and is therefore found only by sequencing. Scoped that way, the hypothesis is consistent with everything found in this run.

### The most important caveat on the whole verdict

<i class="fa-triangle-exclamation"></i> **No patient-level data for this hypothesis exists in any accessible repository.** The job received no uploaded files. No Young syndrome cohort, no C1d patient transcriptome, and no efferent-duct or epididymal biopsy dataset was located. Analysis A10 is labelled **skipped**, not failed and not replaced by literature synthesis. Every computation here is population-genetic, expression-atlas, curation-database or bibliometric, which constrains the hypothesis from the outside rather than testing it from the inside. The analyses can show that CFAP46 should dominate C1d disease, that efferent-duct ciliated cells express C1d genes, and that the Young syndrome label has left clinical use. None of them can show that any particular patient called Young syndrome has C1d PCD.

---

## Key findings

### Finding 1. C1d PCD is invisible to every non-genetic test used to exclude PCD

The seed hypothesis needs a PCD subtype that passes the exact tests historically used to call a patient Young syndrome rather than PCD. [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/) supplies it across four genes and multiple unrelated families. High-throughput sequencing of C1d-component genes identified pathogenic variants in CFAP46, CFAP54, CFAP74 and CFAP221. The group showed normal situs composition, normal nasal nitric oxide production rates, normal ciliary ultrastructure on TEM and normal ciliary beating on HSVM, while in-vitro ciliary transport assays demonstrated insufficient ciliary clearance.

Independent concordance comes from two further reports. [PMID: 31636325](https://pubmed.ncbi.nlm.nih.gov/31636325/) describes three affected siblings with compound heterozygous CFAP221 loss-of-function variants, normal ciliary structure, and a beat frequency of 16.5 versus 17.7 Hz (p=0.16). [PMID: 40250778](https://pubmed.ncbi.nlm.nih.gov/40250778/) describes a homozygous protein-truncating CFAP221 variant with normal TEM-level structure and only subtle central-apparatus immunofluorescence changes.

<i class="fa-scale-balanced"></i> One internal conflict is worth recording. Two of the three CFAP221 reports describe an aberrant circular or asynchronous beat pattern on waveform analysis, which conflicts with the cohort statement of normal ciliary beating. High-speed videomicroscopy with waveform quantification may therefore retain some discriminating power that the cohort paper's summary does not credit.

### Finding 2. Clinical variant databases have already merged CFAP221 with Young syndrome, while GenCC has zero assertions for the disease

<i class="fa-database"></i> ClinVar E-utilities query `CFAP221[gene]` (retrieved 2026-12-05) returned 52 variation records: Pathogenic 9, Likely pathogenic 4, Pathogenic/Likely pathogenic 2, Conflicting 1, VUS 5, Likely benign 10, Benign 1, unclassified 20. The query `CFAP221[gene] AND "Young syndrome"[dis]` returned 8 records (VCV004871845, VCV004853905, VCV003911907, VCV003911906, VCV003911905, VCV001344698, VCV001344697, VCV004082365), whose VCV XML cross-references OMIM ID 279000. Submitters span four countries: OMIM, 3billion, Blueprint Genetics, Juno Genomics, Yale Center for Mendelian Genomics, Research Institute of Tuberculosis (Japan Anti-Tuberculosis Association), and Research Centre for Medical Genetics "Genome". The cited PMIDs are 31636325, 38960684, 39362668 and 40250778.

The mirror-image absence is equally informative. The GenCC submissions export (31,856 rows, 6,145 genes, 8,424 diseases, retrieved 2026-12-05) returns **0** rows matching the disease title "Young syndrome" or "Barry-Perkins-Young" and **0** rows matching disease CURIE MONDO:0010220 or ORPHA:3471. CFAP221 appears in GenCC only under primary ciliary dyskinesia (MONDO:0016575), with ClinGen Definitive, autosomal recessive, submitted 2026-05-17. The positive control confirms the query would have found a Young syndrome row had one existed.

<i class="fa-triangle-exclamation"></i> ClinVar trait labels follow OMIM phenotype series, so the 8 CFAP221 records propagate one curation decision rather than representing 8 independent clinical observations.

### Finding 3. Two quantitative bounds refute CFAP221 as the cause of historical Young syndrome

{{figure:plot_1.png|caption=Left: re-analysis of the Hendry obstructive-azoospermia series (PMID 8292944). Young syndrome fell from 114/227 (50.2%) in men born up to 1955 to 8/47 (17.0%) in men born after, Fisher exact p=2.08e-05, OR=4.92 (95% CI 2.20-10.99), risk difference 33.2 percentage points, phi=0.252. Right: gnomAD v4.1 constraint for CFAP221 shows no loss-of-function constraint (pLI=2.4e-28, o/e LoF=0.858, 90% CI 0.728-1.015, LoF z=1.28, 97 observed versus 113.1 expected), and summing 269 high-confidence pLoF alleles gives a predicted biallelic frequency of 1 in 527,893.}}

The re-analysis of [PMID: 8292944](https://pubmed.ncbi.nlm.nih.gov/8292944/) (274 men with obstructive azoospermia, Central London 1975-1993) gives Fisher exact p=2.08e-05, chi-square 17.37 (p=3.07e-05), OR=4.92 (95% CI 2.20-10.99), risk difference 33.2 percentage points (95% CI 20.6-45.8), phi=0.252, with all expected cell counts above 5. The paper states it plainly: "The incidence of Young's syndrome fell significantly from 114 (50%) of 227 men born up to 1955 to eight (17%) of 47 men born since then. The decline in incidence of Young's syndrome in those born after 1955 is similar to that observed with pink disease, suggesting that both conditions may have had a similar aetiology--mercury intoxication."

The gnomAD v4.1 analysis gives the same answer from an independent direction. CFAP221 (ENSG00000163075) is not loss-of-function constrained: pLI=2.4e-28, observed/expected LoF=0.858 (90% CI 0.728-1.015), LoF z=1.28, 97 observed versus 113.1 expected pLoF. Summing 269 high-confidence pLoF alleles gives q=1.376e-03 and a predicted biallelic frequency q²=1.89e-06, about 1 in 528,000 births, or 1 in 1.06 million for affected males. Young syndrome accounted for roughly half of all obstructive azoospermia in the same-era UK surgical series, three to four orders of magnitude more common than the CFAP221 recessive prediction.

<i class="fa-triangle-exclamation"></i> Limitations: gnomAD pLoF counting omits pathogenic missense and deep-intronic alleles and so is a lower bound in that direction; the Hendry series is a surgical referral population with ascertainment and recall bias; the post-1955 group is small (n=47).

### Finding 4. The obstructive azoospermia edge is the weakest link in the chain

Of the four human CFAP221 reports retrieved, only [PMID: 38960684](https://pubmed.ncbi.nlm.nih.gov/38960684/) (n=1) reports obstructive azoospermia. [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/) characterises situs, nasal NO, TEM, HSVM, PICADAR and ciliary transport and reports no fertility phenotype in its abstract. [PMID: 31636325](https://pubmed.ncbi.nlm.nih.gov/31636325/) reports no azoospermia in three affected siblings. [PMID: 40250778](https://pubmed.ncbi.nlm.nih.gov/40250778/) states that "the motility of proband's sperm cells was within the normal range".

The supporting model-organism evidence is about flagellar rather than epididymal failure. [PMID: 18039845](https://pubmed.ncbi.nlm.nih.gov/18039845/): "Mutant sperm lack mature flagella, while respiratory epithelial cilia are present but beat at a slower frequency than wild-type cilia." [PMID: 26224312](https://pubmed.ncbi.nlm.nih.gov/26224312/) reports Cfap54 mutant mice with male infertility from defects in spermatogenesis plus mucus accumulation. Historical human pathology places the Young syndrome block elsewhere: [PMID: 2241062](https://pubmed.ncbi.nlm.nih.gov/2241062/) found "Poor results were obtained with capital blocks (patency 12%, pregnancy 3%), in which substantial lipid accumulation was demonstrated in the ductuli efferentes; three-quarters of these patients had sinusitis, bronchitis or bronchiectasis (Young's syndrome)."

<i class="fa-circle-question"></i> The respiratory arm is well supported and the azoospermia arm rests on one patient. The normal sperm motility in [PMID: 40250778](https://pubmed.ncbi.nlm.nih.gov/40250778/) shows that biallelic CFAP221 truncation does not obligately impair human sperm function, which leaves open the reading that the azoospermia in [PMID: 38960684](https://pubmed.ncbi.nlm.nih.gov/38960684/) is coincidental.

### Finding 5. OMIM has retired Young syndrome and replaced it with CILD55

<i class="fa-database"></i> NCBI MedGen concept C0340037 "Young syndrome" (UID 137934, retrieved 2026-12-05 via E-utilities esummary) now carries the OMIM-sourced definition: "Primary ciliary dyskinesia-55 (CILD55) is an autosomal recessive disorder characterized by impairment of the function of the motile cilia of the airways, resulting in chronic respiratory tract infections (Bustamante-Marin et al., 2020). Male infertility may result from reduced motility of spermatozoa (Shen et al., 2025). Some patients with primary ciliary dyskinesia also exhibit obstructive azoospermia, a condition that has been designated 'Young syndrome' (Handelsman et al., 1984; Ito et al., 2025)." Those references resolve to PMIDs 31636325, 40272718, 6689737 and 38960684.

Per-gene ClinVar counts for `GENE[gene] AND "Young syndrome"[dis]` show total exclusivity: CFAP221 8; CFAP46 0 (of 370 total variants); CFAP54 0 (of 36); CFAP74 0 (of 393); HYDIN 0 (of 1009); SPEF2 0 (of 481); RSPH1 0 (of 430); CFTR 0 (of 6600); ADGRG2 0 (of 546); SLC9A3 0 (of 1019).

ClinicalTrials.gov API v2 (retrieved 2026-12-05) returns `query.term="Young's syndrome azoospermia"` totalCount 0 and `query.term="CFAP221"` totalCount 0, against working positive controls `query.cond="primary ciliary dyskinesia"` 82 and `query.cond="bronchiectasis"` 467. No interventional study anywhere targets Young syndrome or CFAP221, so there is no treatment-response evidence to discriminate the competing hypotheses.

The Handelsman criteria explain why the loophole exists. [PMID: 6689737](https://pubmed.ncbi.nlm.nih.gov/6689737/): "The diagnosis is based on the occurrence of chronic sinopulmonary infections, persistent azoospermia, normal spermatogenesis, and characteristic epididymal findings, as well as exclusion of cystic fibrosis and the immotile-cilia syndrome." Young syndrome was constructed as a diagnosis of exclusion against the immotile-cilia syndrome, which is exactly the gap a test-negative PCD subtype exploits.

### Finding 6. The human CFAP221 reproductive phenotype contradicts the Young syndrome phenotype

<i class="fa-circle-xmark"></i> This is the strongest internal contradiction in the hypothesis. [PMID: 40272718](https://pubmed.ncbi.nlm.nih.gov/40272718/), the reference OMIM cites for the CFAP221 male phenotype, describes two unrelated Chinese infertile men with pathogenic biallelic CFAP221 variants: "Abnormalities in the morphology and ultrastructure of sperm flagella were detected in the two patients", with CFAP221 localised "primarily in the flagella of elongating and elongated sperm in humans and mice", and ICSI rescuing fertility. [PMID: 42906914](https://pubmed.ncbi.nlm.nih.gov/42906914/) reports the same class of phenotype for a second C1d gene: "We identified homozygous loss-of-function variants in CFAP46, CFAP57, SEPTIN4, and SPEM2 segregating with infertility", with asthenoteratozoospermia. [PMID: 18039845](https://pubmed.ncbi.nlm.nih.gov/18039845/) shows Pcdp1/Cfap221 nm1054 mouse sperm lacking mature flagella.

Against this, [PMID: 6689737](https://pubmed.ncbi.nlm.nih.gov/6689737/) (29 men): "Men with this syndrome have only mildly impaired respiratory function and normal spermatogenesis; the azoospermia is due to obstruction of the epididymis by inspissated secretions", and "The sperm themselves appear to be normal in Young's syndrome."

Across five human and mouse CFAP221 reports the male reproductive phenotype is abnormal flagella (n=2 families), absent flagella (mouse), normal motility (n=1), or obstructive azoospermia (n=1). Two readings remain open: CFAP221 has a pleiotropic range in which some genotypes give flagellar disease and others give epididymal obstruction, or the azoospermia in the index case was coincidental. ICSI rescue in [PMID: 40272718](https://pubmed.ncbi.nlm.nih.gov/40272718/) implies retrievable sperm, which is also true of Young syndrome, so treatment response does not separate the two.

### Finding 7. Population genetics predicts CFAP46, not CFAP221, and caps the module 17-fold short

{{figure:plot_2.png|caption=gnomAD v4.1 biallelic predicted-loss-of-function burden by gene and by functional module, against the frequency historical Young syndrome would require. The C1d module (1 in 8,732) falls 17.5-fold short of the ~1 in 498 men implied by Young syndrome at 50.2% of obstructive azoospermia.}}

{{figure:plot_3.png|caption=Per-gene and per-module view of the same gnomAD v4.1 recessive pLoF burden. CFAP46 (1 in 11,818) is 44.7-fold more frequent than the seed gene CFAP221 (1 in 527,893). Non-ciliary obstructive-azoospermia genes ADGRG2 and SLC9A3 together reach only 1 in 9.8 million.}}

Predicted biallelic pLoF frequency per gene (gnomAD v4.1 GraphQL, GRCh38, high-confidence pLoF only, retrieved 2026-12-05): CFAP46 q=9.20e-03, 1 in 11,818; CFAP74 q=4.49e-03, 1 in 49,541; CFAP54 q=2.80e-03, 1 in 127,840; CFAP221 q=1.38e-03, 1 in 527,893. CFAP46 is 44.7-fold more frequent than CFAP221. The four-gene module sums to 1.145e-04, about 1 in 8,732 births.

Comparator modules: the classic PCD subset (DNAH5, CCDC40, DNAI1, CCNO) reaches 6.08e-04, 1 in 1,645; other central-pair and radial-spoke genes (SPEF2, RSPH1, RSPH4A, RSPH9, STK36) 5.26e-06 after excluding HYDIN; non-PCD obstructive azoospermia genes (ADGRG2, SLC9A3) 1.02e-07, 1 in 9.8 million. Taking Young syndrome at 50.2% of obstructive azoospermia and obstructive azoospermia at roughly 0.4% of men gives a required frequency of about 1 in 498 men, 17.5-fold above even the inflated C1d estimate.

Two genes were excluded with stated reasons. HYDIN returned q=0.509, an artefact of HYDIN2 pseudogene paralogy, which [PMID: 31545650](https://pubmed.ncbi.nlm.nih.gov/31545650/) describes directly: "the genetic analysis of HYDIN variants is confounded by the pseudogene HYDIN2, which is almost identical in terms of intron/exon structure". The implausible value is a useful negative control reproducing a known confounder. CCDC39 returned 0 HC pLoF, a transcript-annotation artefact of the query.

<i class="fa-lightbulb"></i> A falsifiable prediction falls out that cuts against the seed hypothesis as written. If C1d PCD underlies part of the Young syndrome label, CFAP46 and CFAP74 should each supply more cases than CFAP221. Yet all 8 Young-syndrome-labelled ClinVar variants are CFAP221 and 0 are CFAP46, CFAP54 or CFAP74. Ascertainment explains this better than genetic architecture: CFAP221 was the first C1d gene named in a Young syndrome case report and subsequent submitters inherited the label.

### Finding 8. Efferent-duct cilia supply the missing obstruction mechanism

{{figure:plot_4.png|caption=Human Protein Atlas single-cell data (retrieved 2026-12-05, 15 of 15 genes resolved). C1d genes CFAP46 (269.2 nCPM), CFAP54 (450.4) and CFAP74 (61.2) appear in the enriched-cell-type list for epididymal efferent duct ciliated cells, as do HYDIN, RSPH1, SPAG6, FOXJ1 and ADGRG2. The outer-dynein-arm gene DNAH5 is enriched in respiratory, endometrial and fallopian ciliated cells with no efferent-duct entry. CFAP221 itself returns low cell-type specificity and supplies no efferent-duct signal.}}

Two independent lines, both executed 2026-12-05, repair the edge that Finding 4 recorded as weakest.

<i class="fa-dna"></i> **Expression.** Within-gene normalisation (efferent-duct nCPM divided by respiratory-ciliated nCPM) gives FOXJ1 1.04, SPAG6 0.84, CFAP46 0.61, HYDIN 0.50, RSPH1 0.48, CFAP74 0.32, CFAP54 0.31. DNAH5 is cell-type enhanced with respiratory ciliated 2011.0, endometrial ciliated 1085.5 and fallopian ciliated 995.8, and no efferent-duct entry at all. A Fisher exact test on informative genes (central-pair/radial-spoke 6/7 versus dynein-arm 0/1 efferent-duct-enriched) gives p=0.25, OR=inf, n=11. <i class="fa-triangle-exclamation"></i> That test is underpowered and descriptive: DNAI1 and CCDC39 return "Low cell type specificity" and supply no enrichment list, leaving DNAH5 as the only informative dynein-arm negative. The presence claim is kept; the group-contrast claim is withdrawn.

<i class="fa-microscope"></i> **Mouse genetics.** [PMID: 42337144](https://pubmed.ncbi.nlm.nih.gov/42337144/): "Ift88 cKO males developed early-onset infertility with luminal dilation, sperm agglutination, and obstructive azoospermia." [PMID: 43049598](https://pubmed.ncbi.nlm.nih.gov/43049598/), a FOXJ1-Cre Ift20 conditional knockout with central-pair ultrastructural defects: "These defects were accompanied by ED luminal dilation and sperm aggregation, along with seminiferous tubule dilation, testicular atrophy, and increased germ cell degeneration. In contrast, tracheal cilia were only slightly shortened." [PMID: 30659149](https://pubmed.ncbi.nlm.nih.gov/30659149/) defines both the normal function and its failure: "efferent ductal cilia in the male do not display a uniform wave-like beat to transport sperm solely in one direction, but rather exert a centripetal force on luminal fluids through whip-like beating with continual changes in direction, generating turbulence, which maintains immotile spermatozoa in suspension within the lumen", and "loss of efferent duct motile cilia causes sperm aggregation and agglutination, luminal obstruction, and sperm granulomas".

The Ift20 mouse is the closest phenotypic analogue found: central-apparatus ultrastructural defects, pronounced efferent-duct failure with sperm aggregation and testicular atrophy, and only mild tracheal involvement. That is the Young syndrome ratio of reproductive to respiratory severity.

<i class="fa-triangle-exclamation"></i> **Caveat against the seed gene.** CFAP221 returns "Low cell type specificity" in HPA single-cell data with no enriched cell-type list, so it supplies no efferent-duct enrichment signal. Its HPA consensus tissue nTPM for epididymis/testis is 1.7/23.7 (ratio 0.072), the lowest testis-normalised epididymal value of the C1d genes apart from CFAP74. The mechanism is better stated at the level of the C1d projection than at the level of CFAP221.

### Finding 9. CFAP46 is rated RED on the NHS respiratory-ciliopathy panel despite the highest burden

{{figure:plot_5.png|caption=Genomics England PanelApp diagnostic rating against gnomAD v4.1 biallelic pLoF burden for 12 genes (queried 2026-12-05, 64 gene-panel rows). CFAP46 carries the highest C1d burden at 1 in 11,818 and is the only C1d gene rated RED, meaning not for diagnostic reporting, on panel "Respiratory ciliopathies including non-CF bronchiectasis" v5.4.}}

PanelApp API v1 queried for 12 genes on 2026-12-05 returned 64 gene-panel rows. On panel "Respiratory ciliopathies including non-CF bronchiectasis" v5.4, all entries carry mode of inheritance "BIALLELIC, autosomal or pseudoautosomal". Confidence levels: CFAP221 GREEN (3), CFAP54 GREEN, CFAP74 GREEN, HYDIN GREEN, SPEF2 GREEN, RSPH1 GREEN, DNAH5 GREEN, CCDC39 GREEN, CFTR GREEN, STK36 AMBER (2), **CFAP46 RED (1, not for diagnostic reporting)**. ADGRG2 appears on 0 panels. No panel named exactly "Primary ciliary dyskinesia" exists in PanelApp.

<i class="fa-arrow-right"></i> This is the operational consequence of the hypothesis. If some patients labelled Young syndrome have C1d PCD, the route to finding them is genetic testing, because every phenotypic test used to exclude PCD is normal in C1d disease. A gene rated RED is not reported by NHS diagnostic laboratories, so biallelic CFAP46 variants in a man with bronchiectasis, sinusitis and obstructive azoospermia would be filtered out before a clinician saw them. The gap is largest exactly where the population burden is largest. CFAP46 also carries efferent-duct evidence (HPA 269.2 nCPM, ratio 0.61) and an independent male-infertility report ([PMID: 42906914](https://pubmed.ncbi.nlm.nih.gov/42906914/)).

The CFAP221 GREEN rating cuts the other way. The gene named in the seed hypothesis is already diagnostic-grade on the NHS panel, so the claim that C1d defects "evade the tests used to exclude PCD" holds for the phenotypic tests but no longer holds for panel-based genetic testing of CFAP221 in England. The evasion argument now rests on clinicians not sending genetic testing once nasal nitric oxide and electron microscopy come back normal, and on CFAP46 being excluded from the reportable gene set.

<i class="fa-triangle-exclamation"></i> A second curation lead: Orphanet asserts autosomal dominant inheritance for CFAP221 in GenCC (dated 2021-09-14), contradicting ClinGen Definitive autosomal recessive (2026-05-17), Ambry autosomal recessive (2021-09-28) and all 11 PanelApp entries, which are uniformly biallelic.

### Finding 10. The diagnosis collapsed from the literature as its birth cohort aged out

{{figure:plot_6.png|caption=Temporal collapse of the Young syndrome diagnosis in PubMed, normalised against the azoospermia literature (30 esearch bin queries, retrieved 2026-12-05). Papers per 1000 azoospermia papers fell from 29.6 in 1985-1999 to 0.80 in 2010-2019, a 36.8-fold drop, Fisher exact p=1.29e-16, OR=30.71 (95% CI 8.56-110.25). Over the same window the azoospermia denominator grew 11.3-fold and the PCD literature grew 14.1-fold, so the decline is specific to the label.}}

Young syndrome papers per 1000 azoospermia papers, by 5-year bin: 1975-1979 5.9; 1980-1984 26.7; 1985-1989 40.0; 1990-1994 33.7; 1995-1999 22.9; 2000-2004 6.8; 2005-2009 6.8; 2010-2014 0.89; 2015-2019 0.73; 2020-2026 1.87.

Peak era 1985-1999 (41/1385, 29.6 per 1000) versus nadir 2010-2019 (2/2489, 0.80 per 1000): Fisher exact p=1.29e-16, OR=30.71 (95% CI 8.56-110.25, Woolf with Haldane-Anscombe correction), rate ratio 36.8-fold. Peak versus genomic era 2020-2026 (5/2668, 1.87 per 1000): p=9.69e-15, OR=14.95 (95% CI 6.13-36.47), 15.8-fold. The 2020-2026 partial rebound against the nadir is not significant (p=0.455, OR=2.05, 95% CI 0.46-9.17), so it cannot be cited as evidence of genetic re-engagement.

Timing matches the cohort model. Calomel was withdrawn from UK teething powders in 1955. Men born in 1955 reach the typical infertility presentation window of ages 25-45 during 1980-2000 and leave it after 2000. The observed publication share peaks in 1985-1994 and falls below one-tenth of peak by 2010-2014.

<i class="fa-lightbulb"></i> **The two hypotheses partition the cohort by era rather than compete for the same patients.** Hendry's own numbers contain this: among men born after calomel withdrawal, 8 of 47 (17.0%) still met Young syndrome criteria, and mercury cannot explain those 8. That residual rate of roughly 1 in 6 is where a genetic cause must sit, and it is the population modern reports draw from. PMIDs 38960684, 39362668 and 40272718 are all contemporary.

The collapse also reframes what "unrecognized" means. A diagnosis producing one indexed paper per five years between 2010 and 2019 has been retired as a clinical category, not missed by a failing test. Men who would have received the label are now worked up as obstructive azoospermia and go to surgical sperm retrieval with ICSI, so the triad is never assembled and no PCD panel is ordered. That is a different failure mode from the one the seed hypothesis describes, and it predicts these patients will be found by genotyping unselected obstructive-azoospermia cohorts rather than by re-testing people already labelled Young syndrome, of whom almost none now exist.

### Finding 11. The artifact bundle is built and replay-verified

The bundle at `kb/hypotheses/Young_Syndrome/c1d_central_apparatus_pcd/openscientist_artifacts` holds 1.2 MB across 32 files plus `MANIFEST.yaml` (schema_version 1.0.0). The manifest parses as valid YAML and every listed sha256 checksum and byte count verifies against the file on disk. Contents: 5 code files, 14 derived tables, 7 figures, 4 logs, 2 environment records.

<i class="fa-circle-check"></i> **Replay 1**, deterministic recompute of the Hendry re-analysis from the published marginals of [PMID: 8292944](https://pubmed.ncbi.nlm.nih.gov/8292944/), tolerance 1.5 percent relative: Fisher p 2.081e-05 versus 2.08e-05 recorded, chi-square 17.37 versus 17.37, OR 4.918 (2.201-10.99) versus 4.92 (2.20-10.99), risk difference 33.2pp versus 33.2pp, phi 0.2518 versus 0.252. PASS.

<i class="fa-circle-check"></i> **Replay 2**, live re-query of the gnomAD v4.1 GraphQL API for CFAP221, tolerance 2 percent relative: 269 HC pLoF alleles versus 269 recorded, q 1.37634e-03 versus 1.376e-03, q² 1.89432e-06 versus 1.89432e-06, 1 in 527,893 versus 1 in 527,893, o/e LoF 0.8576 versus 0.858, LoF z 1.2845 versus 1.28. PASS.

The two replays test the two failure modes that matter: Replay 1 checks that the arithmetic on published marginals is right, Replay 2 checks that a live external resource still returns what it returned when the claim was made. The gnomAD burden argument and the birth-cohort argument, the two quantitative pillars of the verdict, are independently reproducible.

### Finding 12. The defining C1d cohort reports no reproductive phenotype at all

{{figure:plot_7.png|caption=Evidence strength on each edge of the C1d-to-Young-syndrome causal chain. Edges E1 to E4, the respiratory arm and the diagnostic-evasion premise, are established. E5 and E6 make the reproductive arm mechanically available. E7, the step the hypothesis actually asserts, has no direct evidence beyond a single case. E8 is contradicted at the scale the historical syndrome required.}}

NCBI PubMed efetch retrieved full abstracts for 6 PMIDs on 2026-12-05, followed by an automated term scan of each abstract for azoosperm, infertil, subfertil, fertil, sperm, epididym and ICSI.

<i class="fa-circle-xmark"></i> [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/), the paper that defines C1d-defective PCD across all four genes, contains **none** of those seven terms. It reports normal situs composition, normal nasal nitric oxide, normal TEM, normal HSVM, unreliable PICADAR and insufficient ciliary clearance, and concludes that affected individuals "elude diagnosis when using the current diagnostic algorithm". The reproductive tract is not mentioned.

Review-level support for the efferent-duct route comes from [PMID: 36721921](https://pubmed.ncbi.nlm.nih.gov/36721921/), a narrative review screening 108 publications from 1565 covering 1964-2022: male subfertility in PCD affects "up to 83%", and "Limited evidence suggests subfertility in affected individuals is likely caused by abnormal cilia motion in the fallopian tubes, endometrium and efferent ductules, and dysmotile sperm." The review rates the quality of available evidence as low and does not report obstructive azoospermia rates. It names efferent ductules independently of the HPA expression data, which is the same anatomical site.

<i class="fa-triangle-exclamation"></i> Only abstracts were retrieved. The full text of [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/) was not accessed, so the absence of a reproductive phenotype is an absence from the abstract, not a demonstrated absence in the cohort. This is logged as an external, non-retrieved artifact in the bundle manifest.

---

## Evidence matrix

| # | Citation | Type | Stance | Mechanistic claim tested | Key finding | Subtype / context | Confidence and limitations |
|---|---|---|---|---|---|---|---|
| 1 | [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/) | Human clinical, multi-family cohort | <i class="fa-circle-check"></i> Supports (premise), qualifies (scope) | C1d defects give PCD that passes the ERS algorithm | Normal situs, nNO, TEM, HSVM; PICADAR unreliable; defect only on in-vitro transport. Extends PCD genes to CFAP46 and CFAP54 | C1d-defective PCD across 4 genes | High for respiratory and diagnostic claims. Abstract carries no reproductive term, so it neither supports nor refutes the azoospermia edge. Full text not retrieved |
| 2 | [PMID: 38960684](https://pubmed.ncbi.nlm.nih.gov/38960684/) | Human clinical, single case | <i class="fa-circle-check"></i> Supports | A man with the triad has biallelic CFAP221 PCD | 42-year-old; bronchiectasis, obstructive azoospermia, sinusitis; normal EM, nNO 116 nL/min, no situs inversus | The seed case | Low alone. n=1, no segregation data, no functional ciliary assay, no epididymal histology. This is the entire direct evidence |
| 3 | [PMID: 8292944](https://pubmed.ncbi.nlm.nih.gov/8292944/) | Human clinical, 274-man series | <i class="fa-scale-balanced"></i> Competing | Mercury, not genetics, explains historical Young syndrome | 114/227 (50.2%) born ≤1955 vs 8/47 (17.0%) after; re-analysis p=2.08e-05, OR=4.92 (2.20-10.99), RD 33.2pp, phi 0.252 | Historical UK surgical cohort | Moderate-high for the cohort effect, moderate for mercury causation. Single-centre referral series, self-reported birth year, shifting ascertainment 1975-1993 |
| 4 | [PMID: 6689737](https://pubmed.ncbi.nlm.nih.gov/6689737/) | Human clinical, 29 men | <i class="fa-circle-xmark"></i> Refutes (phenotype match) | Young syndrome is sperm-extrinsic obstruction | "normal spermatogenesis; the azoospermia is due to obstruction of the epididymis by inspissated secretions"; "The sperm themselves appear to be normal" | Defining clinical description | High. This is the operative case definition and it excludes a sperm-intrinsic mechanism |
| 5 | [PMID: 40272718](https://pubmed.ncbi.nlm.nih.gov/40272718/) | Human clinical + mouse + scRNA-seq | <i class="fa-circle-xmark"></i> Refutes (phenotype match) | CFAP221 causes the Young syndrome lesion | Two unrelated Chinese men, biallelic CFAP221, asthenoteratozoospermia with abnormal flagellar morphology and ultrastructure; ICSI rescue | CFAP221 male infertility | Moderate-high. Sperm-intrinsic, the opposite of the Handelsman lesion |
| 6 | [PMID: 42906914](https://pubmed.ncbi.nlm.nih.gov/42906914/) | Human clinical + CRISPR mouse | <i class="fa-scale-balanced"></i> Qualifies / refutes (phenotype) | CFAP46 function in male reproduction | "CFAP46 was found to form an in vivo complex with CFAP54, CFAP74, and CFAP221"; Cfap46-null males infertile with decreased sperm count, motility, axonemal disruption | CFAP46 asthenoteratozoospermia | High for the complex and mouse phenotype. Validates the module; phenotype again sperm-intrinsic |
| 7 | [PMID: 31636325](https://pubmed.ncbi.nlm.nih.gov/31636325/) | Human clinical, 3 siblings | <i class="fa-circle-check"></i> Supports (premise) | CFAP221 loss gives PCD with normal structure | Biallelic CFAP221 LoF, normal ciliary structure, CBF 16.5 vs 17.7 Hz (p=0.16), aberrant circular beat | CFAP221 PCD | Moderate. Conflicts with the cohort claim of normal beating |
| 8 | [PMID: 40250778](https://pubmed.ncbi.nlm.nih.gov/40250778/) | Human clinical | <i class="fa-scale-balanced"></i> Supports (premise), qualifies | Homozygous truncating CFAP221 PCD | Normal TEM-level structure, subtle central-apparatus IF changes; "the motility of proband's sperm cells was within the normal range" | CFAP221 PCD, mild form | Moderate. Normal sperm motility conflicts with PMID 40272718 |
| 9 | [PMID: 30659149](https://pubmed.ncbi.nlm.nih.gov/30659149/) | Model organism, mouse | <i class="fa-circle-check"></i> Supports (mechanism) | Efferent-duct cilia prevent luminal obstruction | Whip-like beating with continual direction changes generates turbulence holding immotile sperm in suspension; miR-34/449 deletion causes aggregation, obstruction, granulomas | Mouse multiciliogenesis failure | High for the mechanism. Not a C1d mutant; the lesion is total loss of multiciliogenesis |
| 10 | [PMID: 42337144](https://pubmed.ncbi.nlm.nih.gov/42337144/) | Model organism, mouse | <i class="fa-circle-check"></i> Supports (mechanism) | Ciliary disruption in efferent ductules causes obstructive azoospermia | "Ift88 cKO males developed early-onset infertility with luminal dilation, sperm agglutination, and obstructive azoospermia" | Efferent-duct conditional knockout | High for the mechanism. IFT88 disrupts primary and motile cilia, so not a specific test of beat waveform |
| 11 | [PMID: 43049598](https://pubmed.ncbi.nlm.nih.gov/43049598/) | Model organism, mouse | <i class="fa-circle-check"></i> Supports (mechanism) | A central-apparatus-affecting mutant reproduces the Young severity ratio | Shortened ED cilia, reduced CBF, central-pair defects, ED luminal dilation, sperm aggregation, testicular atrophy, "tracheal cilia were only slightly shortened" | FOXJ1-Cre Ift20 cKO | Moderate-high. Closest phenotypic analogue found. IFT20 is a transport protein, not a C1d component |
| 12 | [PMID: 36721921](https://pubmed.ncbi.nlm.nih.gov/36721921/) | Review (108 of 1565 publications, 1964-2022) | <i class="fa-book-open"></i> Supports (mechanism), review-level | PCD causes male subfertility via reproductive-tract cilia | Up to 83% affected; cause "abnormal cilia motion in the fallopian tubes, endometrium and efferent ductules, and dysmotile sperm" | PCD generally | Review-level, authors rate quality of evidence as low. Names efferent ductules independently of the expression data |
| 13 | [PMID: 2241062](https://pubmed.ncbi.nlm.nih.gov/2241062/) | Human clinical | <i class="fa-scale-balanced"></i> Qualifies | Nature of the Young syndrome epididymal lesion | Capital blocks, patency 12%, pregnancy 3%, substantial lipid accumulation in ductuli efferentes; three-quarters had sinusitis, bronchitis or bronchiectasis | Surgical series | Moderate. Localises the lesion to the efferent ductules, the same site as the HPA signal |
| 14 | [PMID: 18039845](https://pubmed.ncbi.nlm.nih.gov/18039845/) | Model organism, mouse | <i class="fa-scale-balanced"></i> Qualifies | Pcdp1/Cfap221 loss and male fertility | "Mutant sperm lack mature flagella, while respiratory epithelial cilia are present but beat at a slower frequency" | Mouse CFAP221 | Moderate. Sperm-intrinsic, not an epididymal block |
| 15 | [PMID: 26224312](https://pubmed.ncbi.nlm.nih.gov/26224312/) | Model organism, mouse | <i class="fa-scale-balanced"></i> Qualifies | Cfap54 loss and male fertility | PCD with hydrocephalus, male infertility from defects in spermatogenesis, mucus accumulation, C1d projection structural defect | Mouse CFAP54 | Moderate. Sperm-intrinsic |
| 16 | [PMID: 31545650](https://pubmed.ncbi.nlm.nih.gov/31545650/) | Human clinical / methods | <i class="fa-triangle-exclamation"></i> Qualifies (method) | HYDIN genetic analysis is confounded | "the genetic analysis of HYDIN variants is confounded by the pseudogene HYDIN2, which is almost identical in terms of intron/exon structure" | Central-pair PCD diagnostics | High. Explains and justifies the HYDIN exclusion from the burden comparison |
| 17 | [PMID: 28384194](https://pubmed.ncbi.nlm.nih.gov/28384194/) | Model organism, mouse | <i class="fa-scale-balanced"></i> Competing (obstruction only) | Non-ciliary routes to obstructive azoospermia | Slc9a3-null mice "developed obstructive azoospermia because of abnormal abundant secretions and calcification in the lumen of the reproductive tract" | CBAVD / obstructive azoospermia genetics | Moderate. Produces the obstruction but no airway disease, and gnomAD burden is 1 in 12.8 million |
| 18 | [PMID: 39212979](https://pubmed.ncbi.nlm.nih.gov/39212979/) | Human tissue, 5 donors | <i class="fa-microscope"></i> Qualifies (tissue source) | Human efferent ductule cellular composition | FoxJ1-positive multiciliated cells, estrogen receptor-positive primary ciliated cells, intraluminal macrophages phagocytosing sperm, in donors aged 32-47 | Human efferent ductule / epididymis | High for the anatomy. Supplies the tissue source for a protein-level validation study |
| 19 | Computational A01, gnomAD v4.1 | Computational | <i class="fa-circle-xmark"></i> Refutes (scale) | C1d burden can account for Young syndrome frequency | C1d module 1.145e-04 (1 in 8,732) vs ~1 in 498 required: 17.5-fold shortfall. CFAP46 1 in 11,818 vs CFAP221 1 in 527,893 | Population genetics | Moderate. Summed HC pLoF AF ignores LD, hypomorphs and pathogenic missense. 5-12x inflated on calibration, so the shortfall is conservative |
| 20 | Computational A03, Human Protein Atlas | Computational | <i class="fa-scale-balanced"></i> Supports (mechanism), refutes (gene identity) | C1d genes reach the efferent ductules | ED ciliated nCPM: CFAP46 269.2, CFAP54 450.4, CFAP74 61.2, HYDIN 544.0, RSPH1 836.0, FOXJ1 295.9. DNAH5 absent from ED. CFAP221 low cell-type specificity | Human tissue atlas | Moderate for presence. Group contrast underpowered (p=0.25, one informative negative), descriptive only. RNA is not protein and not ciliary incorporation |
| 21 | Computational A04, PubMed bibliometrics | Computational | <i class="fa-scale-balanced"></i> Competing / qualifies | The Young syndrome label tracks its birth cohort | 29.6 per 1000 azoospermia papers in 1985-1999 vs 0.80 in 2010-2019: p=1.29e-16, OR=30.71 (8.56-110.25). PCD literature grew 14.1-fold over the same window | Bibliometric | Moderate. Measures label usage, not incidence. Sparse pre-1990 indexing makes the fall conservative |
| 22 | Computational A05-A09, curation databases | Computational | <i class="fa-scale-balanced"></i> Qualifies | Where the merge has and has not been made | GenCC 0 Young syndrome assertions in 31,856 rows. ClinVar 8 CFAP221 records with the trait, 0 in 9 comparator genes. MedGen C0340037 now carries CILD55. PanelApp CFAP46 RED. ClinicalTrials.gov 0 studies | Curation state | High for what the databases say. ClinVar traits propagate OMIM decisions, so the 8 records are not 8 independent observations |

---

## Mechanistic model and interpretation

The hypothesis asks one genotype to produce three clinical features through two anatomically separate ciliary beds. The respiratory arm works. The reproductive arm has a plausible route that no C1d experiment has yet traversed.

```dot
digraph c1d_young {
  rankdir=LR;
  "Biallelic LoF\nCFAP46/54/74/221" -> "Loss of C1d\nprojection";
  "Loss of C1d\nprojection" -> "Altered beat waveform,\nnormal ultrastructure";
  "Altered beat waveform,\nnormal ultrastructure" -> "Insufficient\nmucociliary clearance";
  "Insufficient\nmucociliary clearance" -> "Sinusitis,\nbronchiectasis";
  "Altered beat waveform,\nnormal ultrastructure" -> "Normal situs, nNO,\nTEM, HSVM";
  "Normal situs, nNO,\nTEM, HSVM" -> "ERS algorithm\nfalse negative";
  "Loss of C1d\nprojection" -> "C1d protein in\nefferent-duct MCCs" [style=dashed];
  "C1d protein in\nefferent-duct MCCs" -> "Loss of turbulent\nluminal stirring" [style=dashed];
  "Loss of turbulent\nluminal stirring" -> "Sperm aggregation,\nluminal plug";
  "Sperm aggregation,\nluminal plug" -> "Caput block,\nnormal sperm" [style=dashed];
  "Caput block,\nnormal sperm" -> "Obstructive\nazoospermia";
  "Obstructive\nazoospermia" -> "Young syndrome\ntriad";
  "Sinusitis,\nbronchiectasis" -> "Young syndrome\ntriad";
  "Childhood calomel\n(mercury) exposure" -> "Epididymal damage" -> "Caput block,\nnormal sperm";
}
```

| Edge | Claim | Status | Strength | Basis |
|---|---|---|---|---|
| E1 | Biallelic variants in CFAP46/54/74/221 disrupt the C1d projection | <i class="fa-circle-check"></i> ESTABLISHED | 1.00 | PMID 39362668, 42906914 |
| E2 | C1d loss alters beat waveform while leaving ultrastructure intact | <i class="fa-circle-check"></i> ESTABLISHED | 0.90 | PMID 39362668, 31636325, 26224312 |
| E3 | Normal situs, nNO and TEM make the ERS algorithm miss it | <i class="fa-circle-check"></i> ESTABLISHED | 0.95 | PMID 39362668, 38960684 |
| E4 | Impaired airway clearance causes sinusitis and bronchiectasis | <i class="fa-circle-check"></i> ESTABLISHED | 0.95 | PMID 39362668 |
| E5 | C1d genes are expressed in efferent-duct multiciliated cells | <i class="fa-circle-question"></i> EMERGING | 0.60 | HPA A03; review-level PMID 36721921 |
| E6 | Loss of efferent-duct ciliary stirring causes luminal obstruction | <i class="fa-circle-check"></i> ESTABLISHED in mouse, non-C1d lesions | 0.80 | PMID 30659149, 42337144, 43049598 |
| E7 | C1d loss specifically causes the caput epididymal block | <i class="fa-circle-question"></i> SPECULATIVE | 0.15 | PMID 38960684 only, n=1 |
| E8 | C1d disease explains a material share of Young syndrome | <i class="fa-circle-xmark"></i> CONTRADICTED at historical scale | 0.08 | gnomAD 17.5-fold shortfall; mercury OR=4.92 |

**Where the literature is strong.** E1 through E4. Nothing in this search weakened the respiratory arm or the diagnostic-evasion premise, and [PMID: 42906914](https://pubmed.ncbi.nlm.nih.gov/42906914/) strengthened E1 by showing the four proteins form one in-vivo complex.

**Where the links are inferred.** E5 and E6. The efferent ductules are lined by FOXJ1-positive multiciliated cells whose beat keeps immotile testicular sperm in suspension by generating turbulence ([PMID: 30659149](https://pubmed.ncbi.nlm.nih.gov/30659149/)). Three mouse mutants show that losing those cilia produces exactly the Young syndrome lesion, including the words "obstructive azoospermia" ([PMID: 42337144](https://pubmed.ncbi.nlm.nih.gov/42337144/)). C1d genes are expressed in those cells. The inference chains two separate observations, that C1d genes are there and that losing cilia there causes obstruction, without any experiment removing C1d function specifically from the efferent ductules.

**The missing causal step is E7**, and it is the step the hypothesis asserts. No C1d mutant, human or mouse, has been shown to produce a caput epididymal block with normal spermatogenesis and normal sperm. The human C1d reproductive phenotype on record is asthenoteratozoospermia, where sperm are present but malformed. That is a different disease from obstructive azoospermia and would not generate the triad. The three mouse models that do produce obstruction disrupt multiciliogenesis or intraflagellar transport wholesale, not the C1d projection.

**The near-miss worth following.** The FOXJ1-Cre Ift20 conditional knockout ([PMID: 43049598](https://pubmed.ncbi.nlm.nih.gov/43049598/)) has central-apparatus ultrastructural defects, severe efferent-duct obstruction with sperm aggregation and testicular atrophy, and only mildly shortened tracheal cilia. That severity ratio, reproductive much greater than respiratory, is the Young syndrome ratio. It is the strongest existing proof of principle that a central-apparatus lesion can land harder on the efferent ductules than on the airway.

---

## Evidence base

### Papers supporting the hypothesis

[PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/), *Pathogenic variants in CFAP46, CFAP54, CFAP74 and CFAP221 cause primary ciliary dyskinesia with a defective C1d projection of the central apparatus*, is the load-bearing paper for the premise. It establishes that C1d PCD passes situs, nasal nitric oxide, TEM and high-speed videomicroscopy, and the authors conclude that these individuals "elude diagnosis when using the current diagnostic algorithm. To enable diagnosis, genetic testing should be prioritised in future diagnostic guidelines." It also contains no reproductive term in its abstract, which is why it both supports and limits the hypothesis.

[PMID: 38960684](https://pubmed.ncbi.nlm.nih.gov/38960684/), the seed case, supplies the only direct human link between a C1d genotype and the full triad: "Young's syndrome may be a phenotype of PCD." It is n=1.

[PMID: 31636325](https://pubmed.ncbi.nlm.nih.gov/31636325/) and [PMID: 40250778](https://pubmed.ncbi.nlm.nih.gov/40250778/) independently confirm that biallelic CFAP221 gives PCD with structurally normal cilia.

### Papers supplying the obstruction mechanism

[PMID: 30659149](https://pubmed.ncbi.nlm.nih.gov/30659149/) defines what efferent-duct cilia actually do and what happens when they fail. [PMID: 42337144](https://pubmed.ncbi.nlm.nih.gov/42337144/) produces obstructive azoospermia by conditional ciliary disruption in the efferent ductules. [PMID: 43049598](https://pubmed.ncbi.nlm.nih.gov/43049598/) produces the Young severity ratio with central-pair defects. [PMID: 39212979](https://pubmed.ncbi.nlm.nih.gov/39212979/) characterises the human efferent ductule epithelium from five organ-transplant donors aged 32-47, finding FoxJ1-positive multiciliated cells alongside estrogen receptor-positive primary ciliated cells and intraluminal macrophages engaged in sperm phagocytosis, which is the tissue source a validation study would use. [PMID: 36721921](https://pubmed.ncbi.nlm.nih.gov/36721921/) names efferent ductules at review level as a mechanism of PCD male subfertility. [PMID: 40348912](https://pubmed.ncbi.nlm.nih.gov/40348912/) adds a fourth conditional mutant: FOXJ1-Cre Ift140 knockouts are infertile with diminished cilia length in efferent ductules and airways, intact dynein arms and "an abnormal central apparatus".

### Papers limiting or contradicting the hypothesis

[PMID: 8292944](https://pubmed.ncbi.nlm.nih.gov/8292944/) supplies the birth-cohort effect that no recessive genotype can produce, and names the competing cause. [PMID: 6689737](https://pubmed.ncbi.nlm.nih.gov/6689737/) supplies the case definition that the C1d sperm phenotype violates. [PMID: 40272718](https://pubmed.ncbi.nlm.nih.gov/40272718/) and [PMID: 42906914](https://pubmed.ncbi.nlm.nih.gov/42906914/) supply that violating phenotype in humans, and [PMID: 18039845](https://pubmed.ncbi.nlm.nih.gov/18039845/) and [PMID: 26224312](https://pubmed.ncbi.nlm.nih.gov/26224312/) supply it in mice. [PMID: 2241062](https://pubmed.ncbi.nlm.nih.gov/2241062/) localises the human lesion to the ductuli efferentes with lipid accumulation, a pathology no C1d study has reproduced.

### Historical context on the Young syndrome entity

[PMID: 753515](https://pubmed.ncbi.nlm.nih.gov/753515/) and [PMID: 7317760](https://pubmed.ncbi.nlm.nih.gov/7317760/) are the Hendry surgical series that defined the capital-block subtype, reporting that epididymovasostomy succeeded in only 2 of 30 cases and that tubular dilatation confined to the epididymal heads always coexisted with sinusitis, bronchitis or bronchiectasis. [PMID: 6665752](https://pubmed.ncbi.nlm.nih.gov/6665752/) established the respiratory excess with controls: 19 of 32 patients had grossly abnormal sinus radiographs versus 6 of 32 controls (p<0.01), and 10 had bronchiectasis (p<0.001). [PMID: 3624059](https://pubmed.ncbi.nlm.nih.gov/3624059/) found the syndrome much less common in Chinese men (4 of 23, 17%), a geographic pattern consistent with a UK-specific environmental exposure. [PMID: 7827385](https://pubmed.ncbi.nlm.nih.gov/7827385/) and [PMID: 8583670](https://pubmed.ncbi.nlm.nih.gov/8583670/) are Japanese case reports documenting the mucociliary transport failure clinically, the second noting voluminous tracheal discharge in 3 of 4 patients under anaesthesia.

---

## Limitations and knowledge gaps

### Limitations of this investigation

<i class="fa-triangle-exclamation"></i> Abstracts were the unit of literature evidence throughout. No full text was retrieved, which specifically limits the interpretation of the term scan on [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/).

<i class="fa-triangle-exclamation"></i> No patient-level data was available for any analysis, so the hypothesis was constrained from outside rather than tested from inside.

<i class="fa-triangle-exclamation"></i> The gnomAD burden method summing high-confidence pLoF allele frequencies is an upper bound that overshoots accepted PCD prevalence by 5 to 12-fold. The 17.5-fold shortfall is therefore conservative, but the absolute numbers are unreliable.

<i class="fa-triangle-exclamation"></i> The HPA efferent-duct group contrast is underpowered (Fisher p=0.25, one informative negative) and is reported as descriptive.

<i class="fa-triangle-exclamation"></i> The bibliometric analysis measures label usage, not disease incidence.

<i class="fa-triangle-exclamation"></i> Eight of eleven analyses were not re-executed on the replay date, though their outputs are checksummed and their queries recorded verbatim.

### Explicit knowledge gaps

**G1. No C1d mutant has been tested for efferent-duct obstruction.** Scope: edges E5-E7, the entire reproductive arm. Why it matters: this is the single step that would convert the hypothesis from plausible to demonstrated. What was checked: PubMed query `"efferent ductules cilia sperm"` (2026-12-05, 15 hits, logged); three narrower queries returned 0 and are logged as over-specified, explicitly not evidence of absence. Of the 15 hits, three report efferent-duct obstruction after ciliary disruption and none involves a C1d gene. Resolution: efferent-duct histology, luminal patency and sperm-aggregation scoring in Cfap221, Cfap54 and Cfap46 mutant mice, with spermatogenesis assessed upstream.

**G2. No patient-level data exists for this hypothesis anywhere.** Scope: all edges. What was checked: the job received no files; no cohort, transcriptome or biopsy dataset was located; ClinicalTrials.gov API v2 returns 0 studies for both target queries against positive controls of 82 and 467 (2026-12-05). Resolution: see discriminating test D1.

**G3. Whether the defining C1d cohort has any fertility phenotype is unknown.** Scope: edge E7. Why it matters: [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/) is the largest C1d series in existence. If its adult male patients were azoospermic, the hypothesis would be close to confirmed; if fertile, close to refuted. What was checked: automated term scan found zero occurrences of seven reproductive terms. Labelled as absence from the abstract. Resolution: retrieve full text and supplementary tables, or contact the authors for semen-analysis data.

**G4. Conflicting high-speed videomicroscopy findings within C1d PCD.** <i class="fa-scale-balanced"></i> [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/) reports normal ciliary beating; [PMID: 31636325](https://pubmed.ncbi.nlm.nih.gov/31636325/) reports an aberrant circular beat pattern (CBF 16.5 vs 17.7 Hz, p=0.16); [PMID: 40250778](https://pubmed.ncbi.nlm.nih.gov/40250778/) reports asynchronous motion. Why it matters: it determines whether HSVM retains value as a C1d screen. Resolution: standardised re-analysis of raw HSVM video across all published C1d cases with one waveform-quantification pipeline.

**G5. Conflicting sperm-motility findings within CFAP221.** <i class="fa-scale-balanced"></i> [PMID: 40250778](https://pubmed.ncbi.nlm.nih.gov/40250778/) reports normal sperm motility in a homozygous truncating CFAP221 patient; [PMID: 40272718](https://pubmed.ncbi.nlm.nih.gov/40272718/) reports asthenoteratozoospermia in two biallelic CFAP221 men. Why it matters: if CFAP221 loss sometimes leaves sperm normal, the Young syndrome phenotype becomes reachable. Resolution: genotype-stratified semen analysis across all published and new C1d cases.

**G6. The gene named in the hypothesis is the least likely C1d gene.** What was checked: gnomAD v4.1 burden (A01) and HPA single-cell expression (A03). CFAP46 is 44.7-fold more frequent and shows efferent-duct enrichment at 269.2 nCPM; CFAP221 shows none. Resolution: gene-level burden testing in a genotyped obstructive-azoospermia cohort.

**G7. No GenCC or ClinGen gene-disease assertion exists for Young syndrome.** Verified negative: GenCC snapshot 2026-12-05, 31,856 rows, regex on disease_title plus CURIE match on MONDO:0010220 and ORPHA:3471, returns 0 while returning 3 CFAP221 PCD rows as a positive control. The disease entity has no curated genetic basis from any submitter.

**G8. OMIM and MedGen have merged Young syndrome into CILD55 without a curated evidence base.** MedGen C0340037 carries the CILD55 definition; ClinVar carries 8 CFAP221 records with the trait and 0 in nine comparator genes. A reference ontology has made the merge on the strength of one case report, and downstream tools will treat it as settled.

**G9. No treatment or biomarker mechanism is defined for this subtype.** ClinicalTrials.gov API v2 returns 0 studies (verified negative above). Nasal nitric oxide, the standard PCD biomarker, is normal in C1d disease by definition, so no biomarker separates C1d PCD from idiopathic bronchiectasis. Resolution: evaluate the in-vitro ciliary transport assay from [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/) as a deployable diagnostic.

**G10. Orphanet asserts the wrong mode of inheritance for CFAP221.** GenCC snapshot 2026-12-05: Orphanet records CFAP221 as autosomal dominant with Supportive classification (2021-09-14), against ClinGen Definitive autosomal recessive (2026-05-17), Ambry Limited autosomal recessive (2021-09-28), and all 11 PanelApp entries, which are uniformly biallelic.

---

## Alternative models

**M1. Childhood mercury (calomel) intoxication.** <i class="fa-scale-balanced"></i> Competing, and better supported for the historical cohort. [PMID: 8292944](https://pubmed.ncbi.nlm.nih.gov/8292944/): 114/227 (50.2%) born on or before 1955 versus 8/47 (17.0%) after, OR=4.92 (95% CI 2.20-10.99). The publication-count collapse tracks the same cohort aging out. **These two models partition the cohort by era rather than compete for the same patients.** Mercury explains the historical series; the post-1955 residual of roughly 1 in 6 is where a genetic cause must sit.

**M2. Young syndrome is a heterogeneous clinical label.** <i class="fa-lightbulb"></i> Competing, and the most parsimonious reading overall. The triad can be assembled from several independent routes: mercury-induced epididymal damage, post-infectious obstruction, mild CFTR-related disease, classic PCD with coincidental obstruction, and C1d PCD. The label requires only that three findings co-occur. On this model the correct question is what fraction of triad patients have each cause, addressed directly by test D1.

**M3. Diagnostic abandonment rather than diagnostic evasion.** Parallel mechanism that changes the search strategy. The hypothesis says these patients are missed because the PCD tests come back normal. The bibliometric data suggest they are missed earlier: the label has gone (one indexed paper per five years in 2010-2019), men with obstructive azoospermia proceed to surgical sperm retrieval with ICSI, the triad is never assembled, and no PCD workup is triggered. The practical consequence is that these patients will be found by genotyping unselected obstructive-azoospermia cohorts.

**M4. Other central-pair and radial-spoke PCD with normal TEM.** Parallel mechanism. RSPH1, SPEF2, HYDIN and STK36 defects also leave ultrastructure near-normal and would evade the same tests. RSPH1 shows the highest efferent-duct ciliated enrichment of any gene tested (836.0 nCPM), above all four C1d genes. The hypothesis may be too narrow in restricting itself to C1d.

**M5. ADGRG2 and SLC9A3 non-ciliary obstructive azoospermia.** Alternative for the obstruction, quantitatively negligible for the triad. ADGRG2 is the highest-expressed gene tested in epididymis (1159.4 nTPM, epididymis/testis ratio 682) and is efferent-duct enriched, so it is anatomically the better obstruction candidate. Its biallelic pLoF burden is 1 in 41.9 million and SLC9A3's is 1 in 12.8 million, and [PMID: 28384194](https://pubmed.ncbi.nlm.nih.gov/28384194/) shows Slc9a3-null mice "developed obstructive azoospermia because of abnormal abundant secretions and calcification in the lumen of the reproductive tract". Neither gene causes airway disease, so neither explains the triad.

**M6. Asthenoteratozoospermia is the true C1d reproductive phenotype.** <i class="fa-circle-xmark"></i> Alternative to E7, currently better supported. PMIDs 40272718, 42906914, 18039845 and 26224312 all describe sperm-intrinsic defects in C1d loss. If this is the whole C1d reproductive phenotype, C1d patients have malformed immotile sperm rather than obstructive azoospermia and do not produce the triad. The seed case would then be a coincidence of CFAP221 PCD with independent epididymal obstruction.

**M7. Efferent-duct ciliary dysfunction as the shared downstream node.** Downstream consequence common to several models. Whatever the upstream lesion (mercury, C1d loss, IFT disruption, multiciliogenesis failure), the final common path to the Handelsman lesion is loss of turbulent luminal stirring in the ductuli efferentes, sperm aggregation and a caput plug. This node unifies M1 and the seed hypothesis and is the most testable part of either.

---

## Proposed follow-up experiments and actions

### D1. Gene-level burden test in a genotyped obstructive-azoospermia cohort

<i class="fa-dna"></i> Highest value. Directly resolves G1, G2, G6 and M2.

Exome or genome sequencing of 500-1000 men with non-CFTR, non-ADGRG2 obstructive azoospermia, restricted to births after 1955 to remove the mercury cohort, against gnomAD non-Finnish-European controls. Stratify into three groups by respiratory phenotype: full triad; bronchiectasis or sinusitis without the other; neither. Primary outcome: biallelic rare deleterious variant burden in CFAP46, CFAP54, CFAP74 and CFAP221 against the matched background.

Expected results that discriminate: under the seed hypothesis, enrichment concentrated in the triad stratum. Under M6, no enrichment in obstructive azoospermia at all, with the signal instead in asthenoteratozoospermia cohorts. Under M2, scattered enrichment across many genes with no C1d concentration.

Power note: at a C1d module biallelic frequency of 1.145e-04, a 1000-man cohort expects 0.1 cases by chance, so even 3 to 5 observed biallelic cases would be decisive.

### D2. Efferent-duct phenotyping of existing C1d mouse lines

<i class="fa-flask"></i> Cheapest decisive experiment. Resolves G1.

Cfap221 (nm1054 or a null allele), Cfap54 and Cfap46 null mice, with Ift88 efferent-duct cKO as a positive control and wild-type littermates. Assays: efferent-duct and caput histology scored for luminal dilation, sperm aggregation and granuloma; high-speed video of efferent-duct ciliary beat scored for waveform and turbulence rather than frequency alone; testicular histology to confirm spermatogenesis is intact upstream; epididymal sperm count and motility.

Expected result discriminating the seed hypothesis from M6: under the seed hypothesis, luminal obstruction with preserved upstream spermatogenesis. Under M6, malformed sperm with a patent duct.

### D3. Reproductive phenotyping of the published C1d cohort

<i class="fa-heart-pulse"></i> Resolves G3 and G5 with no new recruitment.

Semen analysis, scrotal ultrasound and, where consented, epididymal imaging in the adult male probands of [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/) and all other published C1d cases, reported by genotype. The hypothesis predicts obstructive azoospermia with normal testicular volume and normal FSH in a measurable fraction. Finding uniformly normal fertility, or uniformly asthenoteratozoospermia, would retire edge E7.

### D4. Cell-type-resolved validation of C1d protein in human efferent ductules

<i class="fa-microscope"></i> Resolves the weakest half of G1 (edge E5).

Human efferent ductule and caput epididymis from organ-transplant donors, the source used in [PMID: 39212979](https://pubmed.ncbi.nlm.nih.gov/39212979/). Immunofluorescence for CFAP46, CFAP54, CFAP74 and CFAP221 co-stained with FOXJ1 and acetylated tubulin, plus single-cell or single-nucleus RNA-seq of the efferent ductule epithelium. The current E5 evidence is HPA RNA enrichment, which is not protein and not ciliary incorporation. The hypothesis predicts C1d protein in the axonemes of efferent-duct multiciliated cells. CFAP221 specifically is predicted by the HPA data to be absent or low, which would be an informative negative for the seed gene.

### D5. Deploy the in-vitro ciliary transport assay as a prospective diagnostic

<i class="fa-vial"></i> Resolves G9 and tests M3.

Apply the transport assay from [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/) prospectively to men with bronchiectasis plus obstructive azoospermia who have normal nasal nitric oxide and normal TEM, alongside parallel sequencing. The hypothesis predicts the assay flags the C1d cases every other test misses. This is the only assay reported to detect C1d disease and is untested as a screening tool.

### D6. CFAP46 PanelApp re-review

<i class="fa-arrow-right"></i> Zero-cost, actionable now.

CFAP46 is RED on "Respiratory ciliopathies including non-CF bronchiectasis" v5.4 while carrying the highest C1d pLoF burden (1 in 11,818), efferent-duct expression (269.2 nCPM), a named role in [PMID: 39362668](https://pubmed.ncbi.nlm.nih.gov/39362668/), and an independent infertility report ([PMID: 42906914](https://pubmed.ncbi.nlm.nih.gov/42906914/)). Submitting this evidence for re-rating would make biallelic CFAP46 findings reportable in NHS diagnostics, a prerequisite for detecting these patients in routine care.

---

## Data and tool use

Full machine-readable inventory with checksums: `openscientist_artifacts/MANIFEST.yaml` (schema 1.0.0, 32 files, all checksums verified, 0 problems).

### Sources

| Source | URI / accession | Version, retrieval date | Access status | Query / filters | Resolved? Relevant? |
|---|---|---|---|---|---|
| gnomAD | `https://gnomad.broadinstitute.org/api` | dataset `gnomad_r4` (v4.1), GRCh38, 2026-12-05 | <i class="fa-circle-check"></i> Accessed | GraphQL, 17 genes, variants filtered to `transcript_consequence.lof == "HC"`, exome and genome AC/AN pooled | Yes / yes |
| GenCC | `https://search.thegencc.org/download/action/submissions-export-csv` | snapshot 2026-12-05, 31,856 rows x 30 cols, 29,441,289 bytes, sha256 `55087f92…` | <i class="fa-circle-check"></i> Accessed, not bundled (large recoverable download) | regex on `disease_title` for `young(?:'s)? syndrome\|Barry.?Perkins\|azoospermia.*sinopulmonary\|sinopulmonary.*azoospermia`; `disease_curie` in {MONDO:0010220, ORPHA:3471} | Yes / yes |
| ClinVar | NCBI E-utilities `db=clinvar` | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | `CFAP221[gene]` (52 records); per-gene trait-name match on "Young syndrome" across 10 genes | Yes / yes |
| MedGen | `C0340037` (UID 137934) | 2026-12-05 | <i class="fa-triangle-exclamation"></i> Accessed (partial) | esummary succeeded; an elink sub-call failed | Yes / yes |
| Genomics England PanelApp | `https://panelapp.genomicsengland.co.uk/api/v1/genes/<gene>/` | API v1; "Respiratory ciliopathies including non-CF bronchiectasis" v5.4; "Non-CF bronchiectasis" v1.32; 2026-12-05 | <i class="fa-circle-check"></i> Accessed | 12 genes, paginated, 64 gene-panel rows | Yes / yes |
| Human Protein Atlas | `https://www.proteinatlas.org/api/search_download.php` | HPA web API, 2026-12-05 | <i class="fa-circle-check"></i> Accessed | `columns=g,rnascs,rnascsm,rnascd` per gene; second call with explicit `t_RNA_<tissue>` codes. 15 genes requested, 15 resolved | Yes / yes |
| HPA per-gene JSON | `https://www.proteinatlas.org/<ENSG>.json` | 2026-12-05 | <i class="fa-circle-xmark"></i> FAILED | Returned 136 keys, zero `Tissue RNA - ` keys. Endpoint schema does not carry the requested fields | Resolved but unusable |
| ClinicalTrials.gov | `https://clinicaltrials.gov/api/v2/studies` | API v2, 2026-12-05 | <i class="fa-circle-check"></i> Searched, verified negative | `query.term="Young's syndrome azoospermia"` 0; `query.term="CFAP221"` 0; controls `query.cond="primary ciliary dyskinesia"` 82, `query.cond="bronchiectasis"` 467 | Yes / yes |
| PubMed esearch | NCBI E-utilities `db=pubmed` | 2026-12-05, `datetype=pdat`, `retmax=0`, no API key | <i class="fa-circle-check"></i> Accessed | 3 tiab-restricted queries x 10 date bins = 30 counts, all logged verbatim | Yes / yes |
| PubMed efetch | NCBI E-utilities `db=pubmed` | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | 6 PMIDs, full abstracts; local file 184,972 bytes, sha256 `4c181932…` | Yes / yes |
| PubMed literature search (MCP) | — | 2026-12-05 | <i class="fa-scale-balanced"></i> Mixed, logged | 4 queries: 3 returned 0 and are logged as over-specified and explicitly not evidence of absence; `"efferent ductules cilia sperm"` returned 15 | Yes / yes |
| Patient-level omics / cohort data | — | — | <i class="fa-circle-xmark"></i> None existed to query | See A10 | n/a |

### Analyses

| ID | Title | Input to method to output | Outcome | Limitations |
|---|---|---|---|---|
| A01 | gnomAD biallelic pLoF burden | gnomAD v4.1 GraphQL, 17 genes; sum HC pLoF AF, Hardy-Weinberg q²; `tables/gnomad_v4_pLoF_burden_PCD_genes_20261205.csv`, `figures/fig03…` | <i class="fa-circle-check"></i> Succeeded, replayed PASS | Ignores LD, hypomorphs, pathogenic missense, population structure. 5-12x inflated against accepted PCD prevalence. HYDIN excluded (q=0.509, HYDIN2 paralogy); CCDC39 excluded (0 HC pLoF, transcript-annotation artefact) |
| A02 | Hendry birth-cohort re-analysis | Published marginals of PMID 8292944 (no patient-level data); Fisher, chi-square, Woolf OR CI, Wald RD CI, phi; `figures/fig01…` | <i class="fa-circle-check"></i> Succeeded, replayed PASS | Re-analysis of published counts from one surgical referral series. Shows a cohort effect, not mercury causation |
| A03 | HPA efferent-duct expression | HPA `search_download.php`, 15 genes; parse enriched-cell-type nCPM, within-gene normalisation, Fisher; `tables/hpa_singlecell_efferentduct…`, `figures/fig04…` | <i class="fa-triangle-exclamation"></i> Partial | Retrieval 15/15, but the intended group contrast gives p=0.25, OR=inf with one informative negative. Presence claim kept, contrast claim withdrawn. First attempt via per-gene JSON failed (declared). Blank means below HPA threshold, not zero. RNA is not protein |
| A04 | PubMed temporal collapse | 30 esearch counts; era-pooled Fisher with Haldane-Anscombe Woolf CI; `tables/pubmed_year_bins…`, `logs/search_log_iter4…`, `figures/fig06…` | <i class="fa-circle-check"></i> Succeeded | Bibliometric: measures label usage, not incidence. Triad-context restriction excludes maturity-onset diabetes of the young but also drops genuine papers omitting all five context terms. Sparse pre-1990 indexing makes the fall conservative |
| A05 | GenCC validity scan | GenCC snapshot; regex plus CURIE match; `tables/gencc_pcd_cp_gene_validity…` | <i class="fa-circle-check"></i> Succeeded | Single snapshot. Zero is a verified absence: the positive control (3 CFAP221 PCD rows) confirms the query would have found a Young syndrome row |
| A06 | ClinVar trait-label counts | ClinVar esearch/esummary; per-gene trait match; `tables/clinvar_CFAP221…`, `figures/fig02…` | <i class="fa-circle-check"></i> Succeeded | ClinVar traits follow OMIM phenotype series, so the 8 CFAP221 records propagate one curation decision |
| A07 | MedGen concept definition | MedGen C0340037 esummary; `tables/medgen_C0340037…` | <i class="fa-triangle-exclamation"></i> Partial | elink sub-call raised `TypeError` on an unexpected JSON shape and was abandoned after the definition had been captured |
| A08 | PanelApp ratings | PanelApp API v1, 12 genes; `tables/panelapp_C1d_gene_panels…`, `figures/fig05…` | <i class="fa-circle-check"></i> Succeeded | England NHS practice only. RED means not reportable, not that the gene is unreal |
| A09 | ClinicalTrials.gov search | API v2; `logs/search_log_iter2…` | <i class="fa-circle-check"></i> Succeeded (verified negative) | Registry coverage incomplete outside US and EU |
| A11 | Abstract term scan of 6 decisive papers | PubMed efetch; regex AbstractText extraction plus term scan; `figures/fig07…` | <i class="fa-circle-check"></i> Succeeded | Abstracts only. Full text of PMID 39362668 not retrieved, so the absence of a reproductive phenotype is absence from the abstract. A term scan is a screen, not systematic phenotype extraction |
| A10 | Patient-level omics test | — | <i class="fa-circle-xmark"></i> Skipped | No such dataset exists or was uploaded. Preflight found nothing to run against; never attempted and never described as performed |

**Environment** (`env/executor_environment.txt`): python 3, pandas 3.0.0, numpy 2.3.5, scipy 1.16.3, matplotlib 3.10.8, seaborn 0.13.2, statsmodels 0.14.6, scikit-learn 1.8.0, requests 2.34.2, networkx 3.6.1. No analysis used a random number generator, so no seeds are required; all statistics are exact (Fisher) or closed-form. SHA-256 checksums were computed with coreutils `sha256sum` in the agent shell because `hashlib` is blocked in the execution sandbox. A second record (`env/environment.txt`) captures the agent shell and is labelled "analyses did not run here".

**Declared failures, none silently replaced.** (1) HPA per-gene JSON endpoint returned 136 keys with zero `Tissue RNA - ` keys; fallback to `search_download.php` is logged in `search_log_iter3_20261205.csv`. (2) MedGen elink raised `TypeError: string indices must be integers` on an unexpected JSON shape; abandoned after the definition was captured. (3) Three PubMed queries returned zero results and are logged as over-specified, explicitly not evidence of absence.

**External, local-only or missing artifacts.** Not bundled by policy, recorded by identifier and sha256: GenCC submissions CSV (29,441,289 bytes, `55087f92…`), gnomAD allele dump (478,829 bytes, `f15a7023…`), PubMed CFAP221 XML (436,752 bytes, `46d05f00…`), PubMed ClinVar-cited XML (155,953 bytes, `8a099dae…`), ClinVar VCV XML (98,109 bytes, `667152dd…`), final abstracts XML (184,972 bytes, `4c181932…`), iteration transcripts. **Missing:** full text of PMID 39362668; raw HPA single-cell count matrices; any patient-level genotype or phenotype data. No controlled or patient-level data, credentials or signed URLs are present in the bundle.

---

## Curation leads

All leads require curator verification. Snippets are verbatim from the cited abstracts.

### Status changes

**C1. Split the hypothesis into two, with different statuses.**
`c1d_central_apparatus_pcd_diagnostic_evasion` to **ESTABLISHED**: C1d-defective PCD passes normal for situs, nNO, TEM and HSVM and so evades the ERS algorithm. Basis: PMID 39362668.
`c1d_central_apparatus_pcd_young_syndrome` remains **EMERGING**, with the subtype restriction in C2 and the contradicting evidence from G3-G5 attached.

**C2. Add a subtype restriction: births after 1955.** Justification: PMID 8292944 birth-cohort effect, OR=4.92 (95% CI 2.20-10.99), re-analysed in A02; PubMed label collapse, OR=30.71 (95% CI 8.56-110.25), A04.

**C3. Add a gene-identity correction.** The hypothesis should name the C1d module (CFAP46, CFAP54, CFAP74, CFAP221) rather than CFAP221 alone, and flag CFAP46 as the most probable contributor. Justification: gnomAD v4.1 biallelic pLoF 1 in 11,818 for CFAP46 against 1 in 527,893 for CFAP221; HPA efferent-duct ciliated nCPM 269.2 for CFAP46 against no enrichment for CFAP221; PMID 42906914 confirms the four form one in-vivo complex.

### Candidate evidence references with snippets to verify

| PMID | Stance | Verbatim snippet to verify |
|---|---|---|
| 39362668 | SUPPORT (premise) | "Careful evaluation revealed that C1d-defective primary ciliary dyskinesia is associated with normal situs composition, normal nasal nitric oxide production rates, normal ciliary ultrastructure by transmission electron microscopy and normal ciliary beating by high-speed videomicroscopy analysis." |
| 39362668 | SUPPORT (premise) | "individuals with C1d-defective primary ciliary dyskinesia elude diagnosis when using the current diagnostic algorithm" |
| 8292944 | COMPETING | "The incidence of Young's syndrome fell significantly from 114 (50%) of 227 men born up to 1955 to eight (17%) of 47 men born since then." |
| 6689737 | REFUTE (phenotype) | "normal spermatogenesis; the azoospermia is due to obstruction of the epididymis by inspissated secretions" |
| 6689737 | REFUTE (phenotype) | "The sperm themselves appear to be normal in Young's syndrome." |
| 42906914 | SUPPORT (module) | "CFAP46 was found to form an in vivo complex with CFAP54, CFAP74, and CFAP221." |
| 42906914 | REFUTE (phenotype) | "Cfap46-deficient males were infertile due to significantly decreased sperm count, motility, and severe axonemal disruptions." |
| 40272718 | REFUTE (phenotype) | "Abnormalities in the morphology and ultrastructure of sperm flagella were detected in the two patients." |
| 40250778 | QUALIFY (conflict) | "importantly, the motility of proband's sperm cells was within the normal range" |
| 30659149 | SUPPORT (mechanism) | "loss of efferent duct motile cilia causes sperm aggregation and agglutination, luminal obstruction, and sperm granulomas" |
| 42337144 | SUPPORT (mechanism) | "Ift88 cKO males developed early-onset infertility with luminal dilation, sperm agglutination, and obstructive azoospermia." |
| 43049598 | SUPPORT (mechanism) | "These defects were accompanied by ED luminal dilation and sperm aggregation, along with seminiferous tubule dilation, testicular atrophy, and increased germ cell degeneration. In contrast, tracheal cilia were only slightly shortened" |
| 36721921 | SUPPORT (review-level) | "Limited evidence suggests subfertility in affected individuals is likely caused by abnormal cilia motion in the fallopian tubes, endometrium and efferent ductules, and dysmotile sperm." |
| 2241062 | QUALIFY (lesion site) | "substantial lipid accumulation was demonstrated in the ductuli efferentes" |
| 31545650 | QUALIFY (method) | "the genetic analysis of HYDIN variants is confounded by the pseudogene HYDIN2, which is almost identical in terms of intron/exon structure" |

### Candidate pathophysiology nodes and edges

New nodes: C1d projection of the ciliary central apparatus; epididymal efferent duct ciliated cell; turbulent luminal stirring of the efferent ductules; inspissation of efferent-duct luminal secretions.

New edges with status: biallelic C1d LoF to loss of C1d projection (ESTABLISHED, PMID 39362668, 42906914); loss of C1d projection to altered beat waveform with normal ultrastructure (ESTABLISHED, PMID 39362668, 31636325); altered waveform to insufficient mucociliary clearance to bronchiectasis and sinusitis (ESTABLISHED, PMID 39362668); altered waveform to normal nNO, TEM and situs to ERS algorithm false negative (ESTABLISHED, PMID 39362668); C1d expression in efferent-duct multiciliated cells (EMERGING, computational A03, review-level PMID 36721921); loss of efferent-duct ciliary stirring to sperm aggregation to caput luminal obstruction (ESTABLISHED IN MOUSE, non-C1d lesions, PMID 30659149, 42337144, 43049598); C1d loss to caput epididymal block with normal sperm (SPECULATIVE, n=1, PMID 38960684); childhood mercury intoxication to epididymal damage to caput block (COMPETING, PMID 8292944).

### Candidate ontology terms

Cell types: `CL:0000064` ciliated cell; efferent duct multiciliated cell (HPA "Epididymal efferent duct ciliated cells", no exact CL term identified, candidate for a new term or a `CL:0005012` multi-ciliated epithelial cell child). Anatomy: `UBERON:0001301` epididymis; `UBERON:0003074` ductus efferens. Processes: `GO:0003341` cilium movement; `GO:0060285` cilium-dependent cell motility; `GO:0003351` epithelial cilium movement involved in extracellular fluid movement. Disease: `MONDO:0010220` Young syndrome, `ORPHA:3471`, OMIM 279000, MedGen `C0340037`; PCD `MONDO:0016575`, CILD55.

### Candidate knowledge_gaps entries

Add G1 through G10 as structured gaps. The four most in need of a discussion prompt: G3, because the fertility status of the defining C1d cohort is unknown and would move the verdict either way; G5, because PMID 40250778 and PMID 40272718 directly conflict within the same gene; G7 and G8 together, because MedGen and ClinVar have merged Young syndrome into CILD55 on the strength of one case report while GenCC carries zero assertions for the disease; G10, the Orphanet autosomal-dominant mode-of-inheritance record for CFAP221, which contradicts ClinGen Definitive autosomal recessive and all 11 PanelApp biallelic entries.

### Candidate source-absence records

GenCC, snapshot 2026-12-05, 31,856 rows: 0 Young syndrome gene-disease assertions, positive control present (3 CFAP221 PCD rows). Verified absence.
ClinicalTrials.gov API v2, 2026-12-05: 0 studies for `"Young's syndrome azoospermia"` and 0 for `"CFAP221"`, positive controls 82 and 467. Verified absence.
Patient-level omics or cohort data: none exists in any accessible repository as of 2026-12-05. Declared absence; analysis A10 skipped.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
![OpenScientist fig01 hendry birthcohort and gnomad constraint](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig01_hendry_birthcohort_and_gnomad_constraint.png)
![OpenScientist fig02 clinvar young syndrome label by gene](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig02_clinvar_young_syndrome_label_by_gene.png)
![OpenScientist fig03 gnomad biallelic pLoF module burden](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig03_gnomad_biallelic_pLoF_module_burden.png)
![OpenScientist fig04 hpa efferent duct ciliated enrichment](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig04_hpa_efferent_duct_ciliated_enrichment.png)
![OpenScientist fig05 panelapp rating vs pLoF burden](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig05_panelapp_rating_vs_pLoF_burden.png)
![OpenScientist fig06 pubmed temporal collapse young syndrome](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig06_pubmed_temporal_collapse_young_syndrome.png)
![OpenScientist fig07 causal chain edge evidence strength](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_figures_fig07_causal_chain_edge_evidence_strength.png)
- [OpenScientist replay verification 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_replay_verification_20261205.json)
- [OpenScientist search log iter2 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_search_log_iter2_20261205.csv)
- [OpenScientist search log iter3 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_search_log_iter3_20261205.csv)
- [OpenScientist search log iter4 pubmed year bins 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_logs_search_log_iter4_pubmed_year_bins_20261205.csv)
- [OpenScientist clinvar CFAP221 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_clinvar_CFAP221_20261205.csv)
- [OpenScientist clinvar all YoungSyndrome variants 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_clinvar_all_YoungSyndrome_variants_20261205.csv)
- [OpenScientist gencc cp genes pcd validity](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gencc_cp_genes_pcd_validity.csv)
- [OpenScientist gencc pcd cp gene validity 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gencc_pcd_cp_gene_validity_20261205.csv)
- [OpenScientist gnomad v4 CFAP221 HC pLoF 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gnomad_v4_CFAP221_HC_pLoF_20261205.csv)
- [OpenScientist gnomad v4 pLoF burden PCD genes 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_gnomad_v4_pLoF_burden_PCD_genes_20261205.csv)
- [OpenScientist hpa C1d tissue expression 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_C1d_tissue_expression_20261205.csv)
- [OpenScientist hpa ED vs respiratory ratio 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_ED_vs_respiratory_ratio_20261205.csv)
- [OpenScientist hpa consensus tissue nTPM C1d 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_consensus_tissue_nTPM_C1d_20261205.csv)
- [OpenScientist hpa singlecell efferentduct C1d 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_singlecell_efferentduct_C1d_20261205.csv)
- [OpenScientist hpa singlecell specificity C1d 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_hpa_singlecell_specificity_C1d_20261205.csv)
- [OpenScientist medgen C0340037 YoungSyndrome 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_medgen_C0340037_YoungSyndrome_20261205.json)
- [OpenScientist panelapp C1d gene panels 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_panelapp_C1d_gene_panels_20261205.csv)
- [OpenScientist pubmed year bins YoungSyndrome 20261205](openscientist_artifacts/kb_hypotheses_Young_Syndrome_c1d_central_apparatus_pcd_openscientist_artifacts_tables_pubmed_year_bins_YoungSyndrome_20261205.csv)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist clinvar CFAP221 20261205](openscientist_artifacts/provenance_clinvar_CFAP221_20261205.csv)
- [OpenScientist clinvar all YoungSyndrome variants 20261205](openscientist_artifacts/provenance_clinvar_all_YoungSyndrome_variants_20261205.csv)
- [OpenScientist gencc cp genes pcd validity](openscientist_artifacts/provenance_gencc_cp_genes_pcd_validity.csv)
- [OpenScientist gencc pcd cp gene validity 20261205](openscientist_artifacts/provenance_gencc_pcd_cp_gene_validity_20261205.csv)
- [OpenScientist gnomad v4 CFAP221 HC pLoF 20261205](openscientist_artifacts/provenance_gnomad_v4_CFAP221_HC_pLoF_20261205.csv)
- [OpenScientist gnomad v4 HC pLoF alleles 20261205](openscientist_artifacts/provenance_gnomad_v4_HC_pLoF_alleles_20261205.csv)
- [OpenScientist gnomad v4 pLoF burden PCD genes 20261205](openscientist_artifacts/provenance_gnomad_v4_pLoF_burden_PCD_genes_20261205.csv)
- [OpenScientist hpa C1d tissue expression 20261205](openscientist_artifacts/provenance_hpa_C1d_tissue_expression_20261205.csv)
- [OpenScientist hpa ED vs respiratory ratio 20261205](openscientist_artifacts/provenance_hpa_ED_vs_respiratory_ratio_20261205.csv)
- [OpenScientist hpa consensus tissue nTPM C1d 20261205](openscientist_artifacts/provenance_hpa_consensus_tissue_nTPM_C1d_20261205.csv)
- [OpenScientist hpa singlecell efferentduct C1d 20261205](openscientist_artifacts/provenance_hpa_singlecell_efferentduct_C1d_20261205.csv)
- [OpenScientist hpa singlecell specificity C1d 20261205](openscientist_artifacts/provenance_hpa_singlecell_specificity_C1d_20261205.csv)
- [OpenScientist medgen C0340037 YoungSyndrome 20261205](openscientist_artifacts/provenance_medgen_C0340037_YoungSyndrome_20261205.json)
- [OpenScientist panelapp C1d gene panels 20261205](openscientist_artifacts/provenance_panelapp_C1d_gene_panels_20261205.csv)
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
- [OpenScientist pubmed year bins YoungSyndrome 20261205](openscientist_artifacts/provenance_pubmed_year_bins_YoungSyndrome_20261205.csv)
- [OpenScientist replay verification 20261205](openscientist_artifacts/provenance_replay_verification_20261205.json)
- [OpenScientist search log iter2 20261205](openscientist_artifacts/provenance_search_log_iter2_20261205.csv)
- [OpenScientist search log iter3 20261205](openscientist_artifacts/provenance_search_log_iter3_20261205.csv)
- [OpenScientist search log iter4 pubmed year bins 20261205](openscientist_artifacts/provenance_search_log_iter4_pubmed_year_bins_20261205.csv)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 10 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.

9 of 10 terms resolved to a current term; the rest could not be looked up either way.