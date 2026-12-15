---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-11-28T21:49:16.285925'
end_time: '2026-11-28T22:28:23.182410'
duration_seconds: 2346.9
template_file: templates/hypothesis_deep_research.md
template_variables:
  disease_name: Singleton-Merten Syndrome 2
  category: Mendelian
  hypothesis_group_id: rigi_mavs_vascular_osteogenic_signaling
  hypothesis_label: Cell-intrinsic RIG-I and MAVS signaling drives osteogenic reprogramming
    of vascular smooth muscle
  hypothesis_status: EMERGING
  hypothesis_yaml: "hypothesis_group_id: rigi_mavs_vascular_osteogenic_signaling\n\
    hypothesis_label: Cell-intrinsic RIG-I and MAVS signaling drives osteogenic reprogramming\
    \ of vascular\n  smooth muscle\nstatus: EMERGING\ndescription: Arterial and valvular\
    \ calcification is proposed to arise inside vascular smooth muscle cells,\n  where\
    \ hyperactive RIG-I signals through MAVS and methylated G3BP1 to Wnt and NFATc4-dependent\
    \ osteogenic\n  genes, without requiring circulating interferon. The alternative\
    \ is that calcification is a late consequence\n  of systemic or local type I interferon.\
    \ The hypothesis rests on one study in mouse cells and mice and\n  has not been\
    \ tested in patient tissue.\nevidence:\n- reference: PMID:29626090\n  reference_title:\
    \ A GTPase-activating protein-binding protein (G3BP1)/antiviral protein relay\
    \ conveys\n    arteriosclerotic Wnt signals in aortic smooth muscle cells.\n \
    \ supports: SUPPORT\n  evidence_source: IN_VITRO\n  snippet: Gain-of-function\
    \ SGMRT2/RIG-I mutants increased G3BP1 methylation and synergized with osteogenic\n\
    \    transcription factors (Runx2 and NFATc4).\n  explanation: The observation\
    \ on which the hypothesis is built."
  artifact_dir: kb/hypotheses/Singleton-Merten_Syndrome_2/rigi_mavs_vascular_osteogenic_signaling/openscientist_artifacts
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
provider_job_id: 7a804cf0-ccff-4f25-9c5e-e446a61c00d3
provider_job_url: https://www.openscientist.io/job/7a804cf0-ccff-4f25-9c5e-e446a61c00d3
run_metadata:
  job_id: 7a804cf0-ccff-4f25-9c5e-e446a61c00d3
citation_count: 12
term_validation:
  total_terms: 11
  verified: 10
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 56
artifact_sources:
  openscientist_artifacts_zip: 56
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
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_GSE51472_gene_level_expression.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_GSE51472_gene_level_expression.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist GSE51472 gene level expression
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_GSE51472_valve_stage_trend.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_GSE51472_valve_stage_trend.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist GSE51472 valve stage trend
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_GSE51472_valve_stage_trend_adjusted.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_GSE51472_valve_stage_trend_adjusted.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist GSE51472 valve stage trend adjusted
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_geo_candidate_valve_datasets.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_geo_candidate_valve_datasets.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo candidate valve datasets
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_artery_partial_correlations.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_artery_partial_correlations.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex artery partial correlations
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_artery_partial_correlations_with_CI.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_artery_partial_correlations_with_CI.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex artery partial correlations with CI
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_gencode_id_map.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_gencode_id_map.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex gencode id map
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_negative_control_tissues.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_negative_control_tissues.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex negative control tissues
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_specificity_artery_vs_control.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_specificity_artery_vs_control.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex specificity artery vs control
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Artery_Aorta_sample_tpm.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Artery_Aorta_sample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 Artery Aorta sample tpm
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Artery_Coronary_sample_tpm.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Artery_Coronary_sample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 Artery Coronary sample tpm
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Artery_Tibial_sample_tpm.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Artery_Tibial_sample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 Artery Tibial sample tpm
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Esophagus_Muscularis_sample_tpm.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Esophagus_Muscularis_sample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 Esophagus Muscularis sample tpm
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Liver_sample_tpm.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Liver_sample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 Liver sample tpm
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Lung_sample_tpm.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Lung_sample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 Lung sample tpm
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Muscle_Skeletal_sample_tpm.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Muscle_Skeletal_sample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 Muscle Skeletal sample tpm
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Nerve_Tibial_sample_tpm.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Nerve_Tibial_sample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 Nerve Tibial sample tpm
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Skin_Sun_Exposed_Lower_leg_sample_tpm.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Skin_Sun_Exposed_Lower_leg_sample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 Skin Sun Exposed Lower leg sample tpm
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Thyroid_sample_tpm.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Thyroid_sample_tpm.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 Thyroid sample tpm
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_median_tpm_pathway_genes.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_median_tpm_pathway_genes.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 median tpm pathway genes
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_hpa_single_cell_ncpm_matrix.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_hpa_single_cell_ncpm_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa single cell ncpm matrix
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_hpa_single_cell_ncpm_raw.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_hpa_single_cell_ncpm_raw.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa single cell ncpm raw
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_module_scores_Artery_Aorta.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_module_scores_Artery_Aorta.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist module scores Artery Aorta
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_module_scores_Artery_Coronary.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_module_scores_Artery_Coronary.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist module scores Artery Coronary
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_module_scores_Artery_Tibial.csv
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_module_scores_Artery_Tibial.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist module scores Artery Tibial
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig1_gtex_artery_partial_correlations.png
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig1_gtex_artery_partial_correlations.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig1 gtex artery partial correlations
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig2_gtex_module_scatter.png
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig2_gtex_module_scatter.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig2 gtex module scatter
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig3_gtex_specificity_artery_vs_control.png
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig3_gtex_specificity_artery_vs_control.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig3 gtex specificity artery vs control
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig4_europepmc_citation_audit.png
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig4_europepmc_citation_audit.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig4 europepmc citation audit
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig5_gse51472_valve_stage_trend.png
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig5_gse51472_valve_stage_trend.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig5 gse51472 valve stage trend
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_artifact_inventory.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_artifact_inventory.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist artifact inventory
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_environment.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_environment.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist environment
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_figure_provenance.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_figure_provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist figure provenance
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_geo_series_metadata_probe.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_geo_series_metadata_probe.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo series metadata probe
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_geo_shortlist_log.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_geo_shortlist_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo shortlist log
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gse51472_log.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gse51472_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gse51472 log
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_control_tissue_log.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_control_tissue_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex control tissue log
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_query_log.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_query_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex query log
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_sample_query_log.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_sample_query_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex sample query log
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_sample_query_log_all_arteries.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_sample_query_log_all_arteries.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex sample query log all arteries
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_hpa_query_log.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_hpa_query_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa query log
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_manifest_inputs.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_manifest_inputs.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist manifest inputs
- filename: kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_source_absence_checks.json
  path: openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_source_absence_checks.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist source absence checks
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
---

## Question

# Mechanistic Hypothesis Search

You are evaluating a specific disease mechanism hypothesis for the Disorder
Mechanisms Knowledge Base. This is not a general disease overview. Use the
hypothesis YAML below as the seed claim, then search for evidence that supports,
refutes, qualifies, or competes with this hypothesis.

## Target Disease
- **Disease Name:** Singleton-Merten Syndrome 2
- **Category:** Mendelian

## Target Hypothesis
- **Hypothesis ID:** rigi_mavs_vascular_osteogenic_signaling
- **Hypothesis Label:** Cell-intrinsic RIG-I and MAVS signaling drives osteogenic reprogramming of vascular smooth muscle
- **Status in KB:** EMERGING

## Seed Hypothesis YAML

```yaml
hypothesis_group_id: rigi_mavs_vascular_osteogenic_signaling
hypothesis_label: Cell-intrinsic RIG-I and MAVS signaling drives osteogenic reprogramming of vascular
  smooth muscle
status: EMERGING
description: Arterial and valvular calcification is proposed to arise inside vascular smooth muscle cells,
  where hyperactive RIG-I signals through MAVS and methylated G3BP1 to Wnt and NFATc4-dependent osteogenic
  genes, without requiring circulating interferon. The alternative is that calcification is a late consequence
  of systemic or local type I interferon. The hypothesis rests on one study in mouse cells and mice and
  has not been tested in patient tissue.
evidence:
- reference: PMID:29626090
  reference_title: A GTPase-activating protein-binding protein (G3BP1)/antiviral protein relay conveys
    arteriosclerotic Wnt signals in aortic smooth muscle cells.
  supports: SUPPORT
  evidence_source: IN_VITRO
  snippet: Gain-of-function SGMRT2/RIG-I mutants increased G3BP1 methylation and synergized with osteogenic
    transcription factors (Runx2 and NFATc4).
  explanation: The observation on which the hypothesis is built.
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
result beneath `kb/hypotheses/Singleton-Merten_Syndrome_2/rigi_mavs_vascular_osteogenic_signaling/openscientist_artifacts`. Do not create an empty bundle when no data
source was accessed and no analysis ran. Give each artifact a stable relative
path and connect computed claims to their input, method, and output artifacts.
Do not bundle large recoverable raw
downloads, a provider data lake, controlled/patient-level data, credentials, or
signed URLs; record their stable external identifiers, versions, and checksums
instead. State explicitly when an expected artifact is external, local-only,
missing, or was not produced.


## Output

# Hypothesis search report: `rigi_mavs_vascular_osteogenic_signaling`

**Disease:** Singleton-Merten Syndrome 2 (SMS2, Mendelian). **Gene:** RIGI, HGNC:19102 (previous symbol DDX58). **MedGen:** UID 907372.
**Hypothesis label:** cell-intrinsic RIG-I and MAVS signaling drives osteogenic reprogramming of vascular smooth muscle.
**KB status at seed:** EMERGING. **Search and analysis date:** 2026-11-28. **Iterations:** 5. **Findings recorded:** 11.
**Artifact bundle:** `kb/hypotheses/Singleton-Merten_Syndrome_2/rigi_mavs_vascular_osteogenic_signaling/openscientist_artifacts` (MANIFEST.yaml schema 1.0.0, 48 checksummed artifacts, 5.29 MB).

---

## Summary

<i class="fa-scale-balanced"></i> **Verdict: partially supported, with the interferon-independence clause specifically contradicted.**

The seed hypothesis has three separable claims. The first is that RIG-I signals through MAVS and G3BP1 to a Wnt and NFATc4-dependent osteogenic program. This claim gained its first independent experimental support during this search. The second is that the process is cell-intrinsic to vascular smooth muscle. This remains untested in any patient tissue and, with the public data that exist, is currently untestable. The third is that the process runs "without requiring circulating interferon". The one independent replication that exists reports that ruxolitinib, a JAK/STAT inhibitor, blocks the osteogenic output, which places interferon receptor signaling inside the causal chain.

The replication was found by enumerating every work citing the seed paper [PMID: 29626090](https://pubmed.ncbi.nlm.nih.gov/29626090/) through the Europe PMC citations endpoint rather than by keyword search. Of 34 citing records, 17 are reviews and no peer-reviewed primary study from an independent group re-tests the relay in aortic vascular smooth muscle. The only primary vascular follow-ups come from the originating laboratory ([PMID: 32160132](https://pubmed.ncbi.nlm.nih.gov/32160132/), [PMID: 38123514](https://pubmed.ncbi.nlm.nih.gov/38123514/)). One preprint, PPR1353290 / DOI 10.64898/2026.10.28.762541 (2026-10-29), replicates RIG-I/MDA5 to MAVS to G3BP1 to FZD5 osteogenic signaling in primary human aortic interstitial cells, with CRISPR knockout of RIG-I/MDA5 or MAVS abolishing the effect, mitochondrial double-stranded RNA from mechanical stretch as the endogenous ligand, and MAVS-deficient mice protected in a wire-injury aortic stenosis model. That same preprint reports ruxolitinib suppressing the osteogenic output in vitro and preventing stenosis in vivo.

Four computational tests were run against public human data. The one direct test in the tissue closest to the SMS2 phenotype, 15 graded human aortic valve cusps (GSE51472), found the interferon-stimulated gene module flat across normal, sclerotic and calcified valve (Spearman rho = 0.019, p = 0.947) while leukocyte and osteogenic markers rose steeply in the same samples (PTPRC Cohen d = 3.61, q = 0.0037; SPP1 d = 4.30, q = 0.0022). The competing model named in the seed YAML therefore fails its own prediction in sporadic human valve disease. A GTEx co-expression analysis across 1,335 human artery samples initially looked favourable to a G3BP1 node, and its own specificity control across seven non-vascular tissues (5,430 samples) overturned that reading. Four source-level absences were verified with logged queries: no registered SMS2 trial, no SMS2 omics dataset, no RIG-I knock-in mouse with calcification, against 198 human calcification GEO series that have never been queried against this hypothesis.

---

## Executive judgment

| Claim in the seed hypothesis | Status after this search | Basis |
|---|---|---|
| RIG-I to MAVS to G3BP1 to Wnt to osteogenic program | <i class="fa-circle-check"></i> Emerging, now independently replicated once | PPR1353290 CRISPR knockouts; [PMID: 29626090](https://pubmed.ncbi.nlm.nih.gov/29626090/) |
| MAVS is required in vivo for valvular disease | <i class="fa-circle-check"></i> Emerging, one genetic in vivo test | MAVS-null mice protected in wire-injury aortic stenosis (PPR1353290) |
| Cell-intrinsic to vascular smooth muscle | <i class="fa-circle-question"></i> Untested in patient tissue, and untestable with current public data | 0 SMS2 omics datasets; osteogenic module collapses after composition adjustment in GSE51472 |
| Proceeds without requiring interferon | <i class="fa-circle-xmark"></i> Contradicted by its own first replication | Ruxolitinib blocks osteogenic output (PPR1353290); IFNAR disruption alleviates the MDA5 model ([PMID: 36426976](https://pubmed.ncbi.nlm.nih.gov/36426976/)) |
| Competing model: calcification as a consequence of local type I interferon | <i class="fa-circle-xmark"></i> Weakened as a proximate transcriptional driver | ISG module flat across valve calcification stage, GSE51472 |

**Recommended KB status: keep EMERGING**, add a subtype restriction toward coronary and valvular territory, and add a contradiction note on the interferon-independence clause.

Three caveats bound every statement above. The single independent replication and the only in vivo genetic result are both in a preprint that has not been peer reviewed. Every computational test used sporadic disease or normal tissue with no RIGI gain-of-function genotype, because no SMS2 dataset exists. One positive result generated during this run was overturned by its own control and is retracted in finding F007 below.

---

## Key findings

### F001. The seed relay is independently replicated in valve cells, and the replication makes it JAK/STAT dependent

Europe PMC citation enumeration of [PMID: 29626090](https://pubmed.ncbi.nlm.nih.gov/29626090/) returned 34 citing records (REST `/MED/29626090/citations`, retrieved 2026-11-28). One is a primary preprint from an independent group: **PPR1353290, DOI 10.64898/2026.10.28.762541**, *Mechanical stress-induced release of mitochondrial double-stranded RNA activates RIG-I to drive osteogenic differentiation in aortic disease* (2026-10-29). RIG-I and MDA5 agonists in primary human aortic interstitial cells induced a type I interferon response together with an osteogenic program (BMP-2, BSP2) and calcification. The effects were abolished by CRISPR/Cas9 knockout of RIG-I/MDA5 or of MAVS. G3BP1 and the Wnt receptor FZD5 were induced downstream of RLR activation and were required for osteogenic gene expression and calcification. Mechanical stretch triggered a RIG-I-dependent interferon response driven by mitochondrial dsRNA. Ruxolitinib suppressed RIG-I-induced osteogenic factor expression in vitro, and in a murine wire-injury aortic stenosis model MAVS deficiency attenuated valvular changes while ruxolitinib prevented stenosis and improved survival.

Three of the four seed edges gain independent support in a second cell system. The interferon-independence clause is qualified instead of confirmed: JAK/STAT inhibition blocking the osteogenic output places interferon signaling inside the causal chain. The cell type is aortic valve interstitial, so the vascular smooth muscle claim is still carried by a single study. The mitochondrial dsRNA stretch trigger supplies an upstream ligand that the seed hypothesis leaves unspecified.

<i class="fa-triangle-exclamation"></i> Preprint, not peer reviewed. Effect sizes and sample sizes are not in the abstract record.

### F002. The vascular smooth muscle arm has no independent peer-reviewed replication in eight years

Of the 34 citing works, 17 are reviews or review-articles and 2 are preprints. No peer-reviewed primary study from an independent group re-tests the RIG-I to G3BP1 to NFATc4 osteogenic relay in aortic vascular smooth muscle. Title/abstract-restricted Europe PMC counts on 2026-11-28: RIG-I/DDX58 and vascular calcification = 5; MAVS and vascular calcification = 2; G3BP1 and osteogenic/calcification = 2; NFATc4 and osteogenic/calcification = 6. For comparison, Wnt and vascular calcification = 234. Singleton-Merten and (autopsy OR histolog\* OR biopsy OR immunohistochem\*) = 0 records; Singleton-Merten and (transcriptomics OR RNA-seq OR single-cell) = 1 record.

The field-restriction matters methodologically. Unrestricted full-text search for "RIG-I AND calcification" returns 790 records, nearly all reference-list hits; the title/abstract count is 5. Any evidence-density audit run on full text would have overstated the support base by two orders of magnitude.

{{figure:plot_1.png|caption=Europe PMC evidence-density survey across the hypothesis edges and competing mechanisms. Unrestricted full-text counts overstate the support base because reference-list mentions are counted as hits.}}

{{figure:plot_2.png|caption=Title/abstract-restricted Europe PMC counts per hypothesis edge, 2026-11-28. The specific molecular edges (G3BP1 to osteogenic, MAVS to calcification) sit at 2 records each, near the floor of detectability, against 234 for Wnt and vascular calcification.}}

### F003. The human allelic series is three missense alleles, and the competing model has the in vivo mouse that this hypothesis lacks

NCBI ClinVar via E-utilities, 2026-11-28. Query `RIGI[gene]` returned 909 records; `DDX58[gene]` returned **0**, because HGNC renamed DDX58 to RIGI (confirmed by `rest.genenames.org/search/prev_symbol/DDX58`, HGNC:19102). That zero is a symbol-change artefact and not an absence of variants, which is a trap for any automated KB cross-source lookup. Filtering to pathogenic or likely pathogenic gave 76 records, of which all but five are large chromosome 9p copy-number events. The sequence-level P/LP alleles are NM_014314.4(RIGI):c.803G>T p.Cys268Phe (SMS2, Pathogenic), c.1118A>C p.Glu373Ala (SMS2, Pathogenic), c.1529A>T p.Glu510Val (SMS2, Likely pathogenic), c.988G>A p.Glu330Lys (RIGI-related disorder, Likely pathogenic) and c.1916T>C p.Leu639Pro (condition not provided).

For the competing interferon-first model, [PMID: 36426976](https://pubmed.ncbi.nlm.nih.gov/36426976/) reports a humanized MDA5 R822Q transgenic mouse: *"hM-R822Q transgenic (Tg) mice developed SMS-like heart fibrosis, aortic valve enlargement, and aortic calcification with a systemic IFN-stimulated gene signature"*, and *"Interrupting the IFN signaling through mitochondrial antiviral signaling protein or IFN-α/β receptor alleviated hM-R822Q-induced inflammation."* No equivalent RIGI knock-in mouse with vascular calcification was retrieved.

<i class="fa-dna"></i> Three missense alleles across a handful of families means patient stratification by allele is not statistically feasible. The model asymmetry is the sharper point: the interferon-first alternative has an in vivo system reproducing aortic calcification; the cell-intrinsic relay does not. MAVS dependence does not discriminate between the two, because MAVS sits upstream of both the interferon output and the proposed G3BP1 branch. **IFNAR dependence is the discriminating observation, and it currently favours the interferon-dependent route.**

### F004. In 1,335 human artery samples, interferon tone tracks the osteogenic program and RIG-I abundance adds nothing beyond it

GTEx v8 per-sample TPM via GTEx Portal API v2, 2026-11-28: Artery_Aorta n = 432, Artery_Tibial n = 663, Artery_Coronary n = 240, 42 genes, log2(TPM+1), module scores as mean member z-score, rank-based partial Spearman, BH FDR across 36 tests.

| Comparison | Aorta | Tibial | Coronary |
|---|---|---|---|
| RLR module vs ISG module (positive control) | 0.770 | 0.727 | 0.791 (all q < 1e-50) |
| ISG vs osteogenic, raw | 0.380 [0.296, 0.458] | 0.382 [0.315, 0.445] | 0.452 [0.345, 0.547] |
| DDX58 vs osteogenic, raw | 0.127 | 0.281 | 0.282 |
| DDX58 vs osteogenic, adjusted for ISG + immune + SMC | **-0.173** [-0.263, -0.080], q = 5.5e-4 | +0.074 (ns) | +0.002 (ns) |
| ISG vs osteogenic, adjusted for DDX58 + immune + SMC | 0.213, q = 2.3e-5 | 0.067 (ns) | 0.167, q = 0.014 |
| MAVS vs osteogenic, conditional on ISG | -0.201, q = 5.8e-5 | -0.098, q = 0.017 | ns |

RIG-I and MAVS abundance carry no independent positive information about the osteogenic program once interferon tone is held constant, and in the aorta the conditional association reverses sign. <i class="fa-triangle-exclamation"></i> The caveat is specific: SMS2 is caused by an allele that changes RIG-I **activity**, not RIG-I **abundance**, and GTEx donors carry no such allele. The analysis tests pathway co-regulation architecture, and it cannot falsify a gain-of-function mechanism. The strong RLR to ISG coupling (rho about 0.75) also means DDX58 mRNA is a poor instrument for RIG-I signaling separable from interferon, which constrains the design of any future human study.

{{figure:plot_3.png|caption=Forest plot of partial correlations across three human artery beds with the ISG versus osteogenic scatter in aorta. Interferon tone retains a positive association with osteogenic gene expression after adjustment, while DDX58 conditional on interferon tone goes to zero or negative.}}

### F005 and F007. The G3BP1 node looked artery-specific, and its own specificity control refuted that reading

<i class="fa-circle-xmark"></i> **This is a retraction of an intermediate conclusion generated during this run.**

In iteration 2, G3BP1 was the one seed-hypothesis node with a consistent interferon-independent association with the osteogenic program in all three arterial beds: rho = 0.183 [0.090, 0.273] aorta (q = 2.4e-4), 0.117 [0.041, 0.192] tibial (q = 4.3e-3), 0.389 [0.275, 0.492] coronary (q = 1.9e-9), adjusting for ISG, immune and smooth muscle modules. NFATC4 and the Wnt module were significant only in coronary artery (0.277, q = 3.7e-5; 0.363, q = 2.6e-8) and null in aorta and tibial.

Iteration 3 ran the specificity control that this reading required: the same pipeline on seven non-vascular GTEx tissues (Muscle_Skeletal n = 803, Lung n = 578, Liver n = 226, Nerve_Tibial n = 619, Skin n = 701, Thyroid n = 653, Esophagus_Muscularis n = 515; 5,430 samples). The ISG to osteogenic association in controls: skeletal muscle 0.441, liver 0.445, thyroid 0.410, oesophagus 0.327, skin 0.237, nerve 0.208, lung -0.148. The three artery beds (0.380, 0.382, 0.452) sit inside that range. G3BP1 conditional on ISG, immune and SMC in controls: 0.247, 0.244, 0.251, 0.256, 0.225, 0.159, 0.367, against artery 0.183 / 0.117 / 0.389. One-sided Mann-Whitney of artery greater than control across the ten tissue-level rho values: **U = 8.0, p = 0.74**.

Both associations are generic co-regulation in bulk tissue, plausibly shared tissue state, stress response or RNA quality. Neither supports the seed hypothesis nor the interferon-first alternative. One result survives the control and is a genuine negative: RIG-I transcript abundance has no positive association with osteogenic gene expression independent of interferon tone in **any** of ten human tissues totalling 5,430 samples.

{{figure:plot_4.png|caption=Specificity control. The G3BP1, DDX58, MAVS and NFATC4 partial associations are compared between three artery beds and seven non-vascular tissues. The G3BP1 to osteogenic association is not enriched in artery (Mann-Whitney U = 8.0, p = 0.74), which overturns the artery-specific reading from iteration 2.}}

### F006. Patient tissue in SMS2 shows interferon activation inside resident non-immune cells

[PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/) reports the DDX58 c.1529A>T p.(Glu510Val) allele segregating in two SMS2 families, dominant gain-of-function activation of interferon pathways in the absence of exogenous RNA ligand, and single-cell RNA sequencing of patient lesional skin: *"Single cell RNA sequencing of patient lesional skin revealed a cellular activation of interferon-stimulated gene expression in keratinocytes and fibroblasts but not in neighbouring healthy skin."* [PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/) reports *"a DDX58 autosomal dominant gain-of-function mutation, with constitutive upregulation of type I interferon"* alongside classic SMS features including aortic calcification. [PMID: 40176112](https://pubmed.ncbi.nlm.nih.gov/40176112/) reports that *"Tofacitinib, a JAK 1/3 inhibitor, significantly improved psoriatic skin lesions in our patient without the need for additional immunosuppressive therapy"* in SMS1/AGS7, with no reduction in the interferon-stimulated gene signature or monocyte CD169, recurrence on withdrawal and improvement on rechallenge.

The only cell-resolved patient data in SMS2 come from skin. They show the gain-of-function allele acting inside resident non-haematopoietic cells, which supports the cell-intrinsic half of the hypothesis and undercuts a purely systemic-inflammation model. The readout is an interferon-stimulated gene program, so it does not support the interferon-independent half. The tofacitinib dissociation is worth curating on its own: clinical benefit without a fall in the ISG signature means the ISG score is an unreliable surrogate for the tissue process, which weakens its use as a biomarker endpoint in any future calcification trial.

### F008. Four source-level absences verified with logged queries

All queries 2026-11-28, responses in `logs/source_absence_checks.json`.

| Source and query | Result | Reading |
|---|---|---|
| ClinicalTrials.gov API v2, `query.cond=Singleton-Merten` | totalCount = 1 | The single record NCT05204771 is *Prenatal US Assessment of Superior Mesenteric Vessels for Digestive Rotation* (University Hospital Montpellier, observational, completed), unrelated to SMS. Condition-tag error. |
| `query.cond=Singleton-Merten` + `query.intr=calcification` | 0 | No interventional evidence on blocking interferon, JAK/STAT or G3BP1 in SMS2 |
| `query.cond=interferonopathy` + `query.term=calcification` | 0 | Same across the disease class |
| GEO db=gds, `"Singleton-Merten"` | 0 | No deposited omics from any SMS2 patient |
| GEO db=gds, `(DDX58 OR RIGI) AND ("vascular smooth muscle" OR aorta OR aortic)` | 0 | No RIG-I gain-of-function vascular dataset |
| PubMed, `(Ddx58[tiab] OR "RIG-I"[tiab]) AND (knock-in[tiab] OR knockin[tiab] OR transgenic[tiab]) AND (calcification[tiab] OR aorta[tiab] OR aortic[tiab])` | 0 | No RIG-I knock-in mouse with calcification, confirming the asymmetry against [PMID: 36426976](https://pubmed.ncbi.nlm.nih.gov/36426976/) |
| GEO db=gds, `("aortic valve" AND calcific*) AND "Homo sapiens"[Organism]` | **153** | Unexploited |
| GEO db=gds, `("vascular calcification" OR "arterial calcification") AND "Homo sapiens"[Organism]` | **45** | Unexploited |
| NCBI MedGen, `"Singleton-Merten syndrome 2"` | 1 concept (UID 907372) | Resolves |
| ClinGen search endpoints (HGNC:19102, gene-validity) | Returned HTML, not JSON | <i class="fa-triangle-exclamation"></i> **Unverified, not absent** |
| GenCC API endpoint | HTTP 404 | <i class="fa-triangle-exclamation"></i> **Unverified, not absent** |

### F009. Interferon output does not track calcification stage in human aortic valve cusps

<i class="fa-database"></i> GEO GSE51472 (GPL570), 15 human aortic valve cusps graded normal (5), sclerotic (5), stenotic/calcified (5). Series matrix retrieved 2026-11-28, HTTP 200, 54,675 probes x 15 samples, collapsed to 22,880 gene symbols by max probe.

| Feature | Spearman rho vs stage | p | Cohen d (calcified vs normal) | BH q |
|---|---|---|---|---|
| ISG module (10/10 genes present) | **0.019** | **0.947** | 0.21 | 0.947 |
| MX1 | -0.359 | 0.189 | -1.07 | 0.226 |
| IFI44L | -0.397 | 0.143 | -0.72 | 0.184 |
| ISG15 | 0.454 | 0.0895 | 1.26 | 0.146 |
| PTPRC (positive control) | 0.794 | 0.000412 | **3.61** | 0.0037 |
| Immune module (positive control) | 0.756 | 0.00111 | **4.95** | 0.0067 |
| SPP1 (positive control) | 0.832 | 0.000122 | **4.30** | 0.0022 |
| RUNX2 (positive control) | 0.699 | 0.00372 | 2.63 | 0.0134 |

The positive controls confirm the series had power to detect stage-graded transcriptional change. After partial correlation adjusting for immune (PTPRC, CD68, CD3E, ITGAM) and smooth muscle (MYH11, ACTA2, CNN1, TAGLN) modules, the ISG trend stayed null (rho = -0.036, p = 0.906, q = 0.982).

<i class="fa-circle-xmark"></i> In the human tissue closest to the SMS2 phenotype for which graded public data exist, interferon output is flat from normal to calcified valve while osteogenic and leukocyte programs climb steeply. That is evidence against local interferon being the proximate transcriptional driver of valve calcification, and it is consistent with the hypothesis's interferon-independence clause. Two limits apply: these are sporadic specimens with no RIGI or IFIH1 gain-of-function genotype, and end-stage explanted tissue can have lost an earlier transient interferon signal.

### F010. RIG-I axis transcripts fall with calcification stage, and the fall is cell composition

| Feature | rho raw | q raw | rho adjusted for immune + SMC | p adjusted |
|---|---|---|---|---|
| RLR module (DDX58, IFIH1, DHX58) | -0.699 | 0.0134 | -0.450 | 0.123 |
| MAVS | -0.643 | 0.0252 | -0.339 | 0.258 |
| IFIH1 | -0.567 | 0.0551 | -0.453 | 0.120 |
| LRP6 | -0.586 | 0.0489 | +0.093 | 0.764 |
| ALPL | -0.680 | 0.0158 | -0.391 | 0.186 |
| DDX58 | -0.435 | 0.146 | -0.229 | 0.451 |
| G3BP1 | -0.340 | 0.242 | -0.164 | 0.593 |
| NFATC4 | -0.435 | 0.146 | -0.108 | 0.726 |
| **Osteogenic module** | 0.283 | 0.324 | **-0.007** | **0.982** |
| SPP1 | 0.832 | 0.0022 | 0.589 | 0.034 (q = 0.409) |

Every seed-pathway trend loses significance after composition adjustment. This is an expected null, because the seed mechanism is gain-of-function signaling activity of a mutant protein, which does not require elevated RIGI mRNA. The curation-relevant consequence is twofold. A curator cannot cite sporadic valve expression data as transcriptional support for the hypothesis. And the collapse of the **osteogenic module itself** from 0.283 to -0.007 shows that n = 15 bulk samples cannot separate cell-intrinsic reprogramming from leukocyte infiltration, which is exactly the discrimination the hypothesis requires.

{{figure:plot_5.png|caption=Human aortic valve cusps, GSE51472 (n = 15). The interferon-stimulated gene module is flat across normal, sclerotic and calcified valve (Spearman rho = 0.019, p = 0.947) while the RIG-I-like receptor module falls and the osteogenic module rises. Every one of these trends loses significance after adjusting for immune and smooth muscle content.}}

---

## Mechanistic model and causal chain

```dot
digraph seed_hypothesis {
  rankdir=TB;
  "RIGI GOF allele\nC268F / E373A / E510V" -> "Constitutively active\nRIG-I";
  "Mechanical stretch" -> "Mitochondrial dsRNA\nrelease" -> "Constitutively active\nRIG-I" [style=dashed];
  "Constitutively active\nRIG-I" -> "MAVS";
  "MAVS" -> "G3BP1 arginine\nmethylation";
  "G3BP1 arginine\nmethylation" -> "LRP6\n(seed paper)" [style=dashed];
  "G3BP1 arginine\nmethylation" -> "FZD5\n(2026 preprint)" [style=dashed];
  "LRP6\n(seed paper)" -> "RUNX2 + NFATc4\nsynergy";
  "FZD5\n(2026 preprint)" -> "RUNX2 + NFATc4\nsynergy";
  "MAVS" -> "Type I IFN\nJAK/STAT" -> "RUNX2 + NFATc4\nsynergy" [color=red];
  "RUNX2 + NFATc4\nsynergy" -> "OPN / TNAP\nmineralization";
  "OPN / TNAP\nmineralization" -> "Aortic and valvular\ncalcification" [style=dashed];
  "Aortic and valvular\ncalcification" -> "SMS2 clinical\nphenotype";
}
```

The red edge is the one the seed hypothesis says should not be required. Ruxolitinib blocking the osteogenic output in PPR1353290, and IFNAR disruption alleviating the MDA5 model in [PMID: 36426976](https://pubmed.ncbi.nlm.nih.gov/36426976/), both place it inside the chain. The two dashed Wnt receptor edges are a genuine conflict: the seed paper names LRP6, the independent replication names FZD5, and these are not the same node.

| Step | Status | Evidence base |
|---|---|---|
| 1. Germline RIGI gain-of-function to constitutive RIG-I activity | <i class="fa-circle-check"></i> Established | [PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/) structural mechanism for C268F; [PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/); [PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/) |
| 2. Active RIG-I to MAVS engagement | <i class="fa-circle-check"></i> Established in vitro, now with CRISPR and mouse genetics | PPR1353290 |
| 3. MAVS to G3BP1 arginine methylation | <i class="fa-scale-balanced"></i> Single-source | [PMID: 29626090](https://pubmed.ncbi.nlm.nih.gov/29626090/) only; 2 title/abstract records in the indexed literature |
| 4. Methylated G3BP1 to Wnt coreceptor | <i class="fa-scale-balanced"></i> Emerging, receptor identity in conflict | LRP6 in seed and [PMID: 26034040](https://pubmed.ncbi.nlm.nih.gov/26034040/); FZD5 in PPR1353290 |
| 5. Wnt to RUNX2 and NFATc4 synergy | <i class="fa-scale-balanced"></i> Single-source for the synergy | [PMID: 29626090](https://pubmed.ncbi.nlm.nih.gov/29626090/) |
| 6. Osteogenic transcription to mineralization | <i class="fa-circle-check"></i> Established in vascular calcification generally | [PMID: 26034040](https://pubmed.ncbi.nlm.nih.gov/26034040/) |
| 7. Mineralization to SMS2 arterial and valvular calcification | <i class="fa-circle-question"></i> Clinically established as phenotype, mechanistically inferred; **no patient tissue examined** | 0 histology records, 0 omics datasets |
| 8. The bypass: steps 2 to 6 without interferon receptor signaling | <i class="fa-circle-xmark"></i> Contradicted by the one independent test | PPR1353290 ruxolitinib; [PMID: 36426976](https://pubmed.ncbi.nlm.nih.gov/36426976/) IFNAR |

The chain is strong at both ends and thin in the middle. Steps 3, 4 and 5 rest on one 2018 paper plus one 2026 preprint in a different cell type. Step 7 has never been examined in a patient.

---

## Evidence matrix

| # | Citation | Evidence type | Stance | Mechanistic claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|---|
| 1 | [PMID: 29626090](https://pubmed.ncbi.nlm.nih.gov/29626090/) | In vitro + mouse | Supports (seed) | SGMRT2/RIG-I gain-of-function raises G3BP1 methylation and synergizes with Runx2 and NFATc4 | Establishes the G3BP1 relay from RIG-I to Wnt and osteogenic transcription factors in aortic SMC | SMS2 mutant constructs, mouse aortic SMC | Moderate. Single laboratory, transfected constructs, no patient tissue, no independent VSMC replication in 8 years |
| 2 | PPR1353290 / DOI 10.64898/2026.10.28.762541 | In vitro (primary human) + mouse | Supports core, **qualifies** interferon clause | RIG-I/MDA5 to MAVS to G3BP1 to FZD5 drives osteogenesis; is it interferon-independent? | CRISPR KO of RIG-I/MDA5 or MAVS abolishes the program; mitochondrial dsRNA from stretch is the ligand; MAVS-null mice protected; **ruxolitinib blocks the output** | Primary human aortic valve interstitial cells; wire-injury aortic stenosis | Moderate-high for the chain, **preprint, not peer reviewed**. Valve interstitial cells, not vascular smooth muscle |
| 3 | [PMID: 36426976](https://pubmed.ncbi.nlm.nih.gov/36426976/) | Model organism | Competing | Does interferonopathy alone produce the cardiovascular phenotype? | hM-R822Q MDA5 mice develop aortic valve enlargement and aortic calcification with a systemic ISG signature; MAVS or IFNAR disruption alleviates it | SMS1/MDA5, not RIGI | High for the model itself. IFNAR dependence is the discriminating observation and it favours the interferon route |
| 4 | [PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/) | Human clinical + single-cell | Supports cell-intrinsic, refutes interferon-independent | Does the GOF allele act inside resident non-immune cells? | ISG activation in patient keratinocytes and fibroblasts, not in neighbouring healthy skin, with sparse infiltrates | SMS2, DDX58 p.Glu510Val, skin | High. Skin, not artery or valve. Readout is an interferon program |
| 5 | [PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/) | Human clinical | Competing | Is there constitutive interferon in DDX58 patients with calcification? | Autosomal dominant GOF with constitutive type I interferon upregulation and classic SMS features including aortic calcification | SMS2 | High for the observation, whole blood |
| 6 | [PMID: 40176112](https://pubmed.ncbi.nlm.nih.gov/40176112/) | Human clinical (case) | Qualifies | Is the ISG signature a usable surrogate for treatment response? | Tofacitinib cleared psoriatic lesions with no fall in the ISG signature or monocyte CD169; recurrence on withdrawal, improvement on rechallenge | SMS1/AGS7, skin | Low-moderate, n = 1. Weakens ISG score as a trial endpoint |
| 7 | [PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/) | In vitro structural | Supports step 1 | How does C268F cause gain of function? | C268F induces an ATP-like conformation and signals independently of ATP while still RNA-dependent | SMS2 variant mechanism | High for the structural mechanism |
| 8 | [PMID: 26034040](https://pubmed.ncbi.nlm.nih.gov/26034040/) | Model organism | Supports step 4-6 background | Does vascular smooth muscle LRP6 restrain calcification through arginine methylation relays? | SM22-Cre LRP6 deletion increases aortic calcification; PRMT1/PRMT4 and USF1 control OPN and TNAP | Diabetic LDLR-null mice | High for the mouse result. Same laboratory lineage as the seed paper |
| 9 | This run, AN-05 (GSE51472) | Computational, human tissue | Refutes competing interferon model | Does local interferon output rise as valves calcify? | ISG module rho = 0.019, p = 0.947 with positive controls at d = 3.61 to 4.95 in the same matrix | Sporadic calcific aortic valve disease | Moderate. n = 5 per stage, bulk, end-stage explants, no genotype |
| 10 | This run, AN-05 adjusted | Computational, human tissue | Qualifies (null) | Does RIG-I axis transcript abundance rise with calcification? | All seed-pathway trends and the osteogenic module itself lose significance after composition adjustment | Same | Moderate. Expected null for a GOF mechanism; establishes the data cannot be cited either way |
| 11 | This run, AN-01 (GTEx) | Computational, human normal tissue | Qualifies | Does RIG-I abundance carry osteogenic information beyond interferon tone? | Conditional rho = -0.173 (aorta, q = 5.5e-4), +0.074, +0.002; negative in no tissue exceeds +0.16 across ten tissues | Normal human tissue | Moderate. Abundance, not activity. Cannot falsify a GOF mechanism |
| 12 | This run, AN-02 (specificity control) | Computational | Refutes an earlier claim of this run | Is the G3BP1 to osteogenic association artery-specific? | Mann-Whitney artery vs 7 control tissues U = 8.0, p = 0.74. Iteration-2 claim retracted | Normal human tissue, 5,430 samples | Moderate. Recorded to stop a self-generated false positive entering the KB |
| 13 | This run, AN-03 (citation audit) | Computational, bibliometric | Qualifies | Has the seed observation been independently replicated? | 34 citing works enumerated; 0 peer-reviewed independent VSMC replications; 1 preprint | Whole hypothesis | High for the enumeration. Limited by Europe PMC indexing coverage |
| 14 | This run, AN-04 (absences) | Computational, database | Qualifies (gap) | Do SMS2 trials, omics or RIG-I knock-in mice exist? | 0, 0 and 0 against 198 human calcification GEO series | Whole hypothesis | High. Queries, filters, counts and date logged |
| 15 | [PMID: 28955379](https://pubmed.ncbi.nlm.nih.gov/28955379/), [PMID: 31377974](https://pubmed.ncbi.nlm.nih.gov/31377974/), [PMID: 37342449](https://pubmed.ncbi.nlm.nih.gov/37342449/) | Review / cohort orientation | Orientation only | Disease-class framing | SMS as an RLR innate immune disorder; JAK inhibitors used across type I interferonopathies; DDX58 and IFIH1 variants in pediatric rheumatic disease with elevated IFN-I scores | Type I interferonopathies | Review-level. Used for orientation, not as mechanistic support |

---

## Data and tool use

### Sources

| Source | Accession / URI | Version | Access status | Query / subset | Relevant? |
|---|---|---|---|---|---|
| NCBI GEO series | GSE51472, `ftp.ncbi.nlm.nih.gov/geo/series/GSE51nnn/GSE51472/matrix/GSE51472_series_matrix.txt.gz` | series matrix as served 2026-11-28 | <i class="fa-circle-check"></i> **Accessed**, HTTP 200, 54,675 x 15 | 15 human aortic valve cusps, `valve morphology`: normal 5, sclerotic 5, stenotic 5 | Yes. Closest human tissue to the SMS2 phenotype with graded severity. Sporadic, no RIGI genotype |
| NCBI GEO platform | GPL570, `www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL570&targ=self&form=text&view=data` | current record 2026-11-28 | <i class="fa-triangle-exclamation"></i> **Accessed after fallback**, HTTP 200, 79,501,528 bytes | probe to `Gene Symbol`, first symbol of `///` lists | Yes |
| GTEx Portal API v2 | `gtexportal.org/api/v2` | `gtex_v8`, GENCODE v26 | <i class="fa-circle-check"></i> **Accessed** | `/reference/gene` for 42 symbols; `/expression/geneExpression` per tissue. Artery_Aorta 432, Artery_Tibial 663, Artery_Coronary 240, plus 7 control tissues (5,430 samples) | Partly. Normal tissue, no calcification phenotype |
| Europe PMC REST | `/MED/29626090/citations?format=json&pageSize=1000` | live | <i class="fa-circle-check"></i> **Accessed** | all 34 citing works enumerated and read | Yes |
| Europe PMC search | `/search?query=TITLE_ABS:...` | live | <i class="fa-circle-check"></i> **Accessed** | field-restricted counts. "RIG-I" AND "calcification" = 5 in TITLE_ABS versus 790 unrestricted | Yes |
| ClinicalTrials.gov | API v2 `/api/v2/studies?countTotal=true` | v2 | <i class="fa-circle-xmark"></i> **Accessed, no usable result** | see F008 table | Yes (verified absence) |
| NCBI E-utilities | `eutils.ncbi.nlm.nih.gov/entrez/eutils` | live | <i class="fa-circle-check"></i> **Accessed** | db=gds, db=pubmed, db=clinvar, db=medgen; see F003 and F008 | Yes |
| HGNC REST | `rest.genenames.org/search/prev_symbol/DDX58` | live | <i class="fa-circle-check"></i> **Accessed** | returned current symbol RIGI, HGNC:19102 | Yes. Explains the ClinVar `DDX58[gene]` zero |
| Human Protein Atlas | `proteinatlas.org/search_download.php` | live | <i class="fa-circle-xmark"></i> **Accessed, no usable result** | columns `rnatsm`, `rnascsm`, `rnabcsm` for RIGI, MAVS, G3BP1 | Intended yes, delivered no |
| ClinGen | `search.clinicalgenome.org` | n/a | <i class="fa-triangle-exclamation"></i> **Could not verify** | endpoints returned HTML, not JSON | Labelled unverified |
| GenCC | `search.thegencc.org` | n/a | <i class="fa-triangle-exclamation"></i> **Could not verify** | API returned HTTP 404 | Labelled unverified |
| PubMed (search_pubmed) | n/a | live | <i class="fa-circle-check"></i> **Accessed** | 10 abstract sets across RIG-I, SMS, interferonopathy, vascular calcification, JAK inhibition | Yes |

### Analyses

| ID | Input | Method | Output | Outcome |
|---|---|---|---|---|
| AN-01 | 3 GTEx artery per-sample TPM tables, 42 genes | Module z-scores on log2(TPM+1); rank-based partial Spearman; Fisher z 95% CI; BH FDR over 36 tests. `code/01_gtex_artery_partial_correlation.py` | `data/gtex_artery_partial_correlations*.csv`, `data/module_scores_Artery_*.csv`, fig1, fig2 | <i class="fa-circle-check"></i> **Succeeded** |
| AN-02 | 7 non-arterial GTEx tissue tables (5,430 samples) | Same pipeline, then one-sided Mann-Whitney on tissue-level rho. `code/02_gtex_specificity_control.py` | `data/gtex_specificity_artery_vs_control.csv`, fig3 | <i class="fa-circle-check"></i> **Succeeded.** Refuted the claim it was built to test |
| AN-03 | Europe PMC citations of PMID 29626090 | Full enumeration (pageSize 1000), manual read of 34 titles and abstracts; TITLE_ABS keyword counts. `code/03_europepmc_citation_audit.py` | fig4 | <i class="fa-circle-check"></i> **Succeeded** |
| AN-04 | ClinicalTrials.gov v2, E-utilities, HGNC | Counted queries with filters and date recorded per query. `code/04_source_absence_checks.py` | `logs/source_absence_checks.json` | <i class="fa-scale-balanced"></i> **Partial.** ClinGen and GenCC sub-checks failed, recorded as unverified |
| AN-05 | GSE51472 series matrix + GPL570 record | log2(clip(intensity,1)); max probe per symbol to 22,880 genes; Spearman vs stage (0,1,2); Cohen d; rank-based partial Spearman adjusting for immune and SMC modules; BH FDR over 12 features. `code/05_gse51472_valve_stage_trend.py` | `data/GSE51472_gene_level_expression.csv`, `data/GSE51472_valve_stage_trend.csv`, `data/GSE51472_valve_stage_trend_adjusted.csv`, fig5, `logs/gse51472_log.json` | <i class="fa-triangle-exclamation"></i> **Succeeded after fallback FB-01** |
| AN-06 | HPA single-cell columns | `search_download.php` with `rnascsm` | `data/hpa_single_cell_ncpm_*` (retained only as evidence of failure) | <i class="fa-circle-xmark"></i> **Failed.** No cell-type-resolved values obtained |

### Declared failures and fallbacks

No analysis in this report fell back silently to literature or model knowledge.

- **FB-01.** Both GPL570 FTP annotation routes returned HTTP 404 with a 990-byte XML error body (`platforms/GPL570nnn/GPL570/annot/GPL570.annot.gz` and `soft/GPL570family.soft.gz`). Fallback: the `acc.cgi` platform record, HTTP 200, 79,501,528 bytes. **Limitation:** that record is the current NCBI version, not a pinned dated snapshot, so the probe to symbol map is not version-frozen.
- **FB-02.** The HPA single-cell route failed. `rnascsm` returns the literal string `None` for genes without single-cell tissue specificity, and the per-gene JSON carries no per-cell-type values. Substitute: the cell-type question was re-approached through bulk deconvolution covariates. **Limitation:** the cell-intrinsic clause remains computationally untested at single-cell resolution. This substitution is declared rather than presented as equivalent.
- **FB-03.** ClinGen and GenCC did not return machine-readable responses. No fallback. Their curation status for RIGI is labelled **unverified** throughout, never reported as an absence.
- **Executor constraints that shaped method.** `subprocess`, `sys`, `io`, `gzip`, `hashlib` and `platform` are blocked by the import allowlist, and `/tmp` is wiped between cells. Consequence: checksums in `MANIFEST.yaml` use FNV-1a 64-bit instead of SHA-256, recorded in the manifest as `checksum_algorithm` with a note, and each download plus its parse runs inside one cell.

### Artifact bundle

`MANIFEST.yaml` (schema_version 1.0.0, 16,430 bytes) plus 48 checksummed artifacts, 5.29 MB: `code/` 6 files, `data/` 25 files, `figures/` 5 files, `logs/` 12 files. The `claim_to_artifact_links` block resolves every computed claim in this report to a named input, a named method file and a named output file.

**Replay verification:** AN-05 module statistics recomputed from the bundled gene-level matrix and compared to the stored result table at tolerance 1e-06. ISG 0.019 = 0.019, RLR -0.699 = -0.699, osteogenic 0.283 = 0.283, immune 0.756 = 0.756. **Verdict: pass.** Scope limitation: replay covers AN-05 only, because AN-01 to AN-04 depend on live remote APIs and were not re-executed; their query logs are bundled instead.

**Artifacts not produced or held externally.** Single-cell or spatial expression for RIGI/MAVS/G3BP1 in human artery or valve: **not retrieved** (FB-02). Full text of PPR1353290: **external**, read as the Europe PMC abstract record only, PDF not bundled. GSE51472 raw CEL files and the 79.5 MB GPL570 record: **external and recoverable**, identifiers and HTTP response sizes recorded instead of the bytes, per the no-large-raw-downloads rule.

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> No analysis here used a SMS2 genotype, because no such dataset exists in any public repository queried. Every computational result comes from sporadic disease or normal tissue, so the tests address general mechanistic plausibility instead of truth in SMS2. GSE51472 has n = 5 per stage. GTEx is normal artery with no calcification phenotype. The single most consequential new piece of evidence is a preprint read as an abstract record.

**G1. No patient tissue has ever been examined.** Scope: the whole hypothesis. Why it matters: the hypothesis asserts a cell-intrinsic mechanism in human VSMC and every experiment uses mouse cells, transfected constructs or sporadic disease without the genotype. Checked: GEO db=gds "Singleton-Merten" = 0 (2026-11-28); Europe PMC Singleton-Merten AND histology terms = 0. Resolution: immunostaining or single-cell RNA-seq of aorta or valve from a genotyped SMS2 patient for phospho-MAVS, methylated G3BP1, RUNX2 and NFATc4 in ACTA2+ cells.

**G2. The interferon-independence clause is contradicted and must be re-scoped.** Scope: the clause that distinguishes this hypothesis from the interferonopathy model and determines whether JAK inhibitors should prevent calcification. Checked: PPR1353290 ruxolitinib result; IFNAR dependence in [PMID: 36426976](https://pubmed.ncbi.nlm.nih.gov/36426976/). Resolution: osteogenic assay in RIGI-mutant VSMC with IFNAR1 knockout against MAVS knockout.

**G3. Conflicting Wnt receptor identity, LRP6 versus FZD5.** Scope: step 4. Why it matters: the two implicate different Wnt branches and different druggable targets. Checked: both asserted, by different laboratories, in different cell types. Resolution: knock down each in the same RIGI-mutant background.

**G4. No genetic mouse model of RIGI gain-of-function with a calcification readout.** Checked: PubMed query in F008 returned 0 records, 2026-11-28. The MAVS-null protection result is a loss-of-function test in a wire-injury model, not a SMS2 genotype. Resolution: a *Rigi* E373A knock-in mouse scored for aortic and valve calcification, crossed to *Mavs*-null and *Ifnar1*-null.

**G5. The cell-intrinsic claim cannot be tested with the public data that exist.** Checked: AN-06 failed (FB-02); in GSE51472 the osteogenic module loses all significance after composition adjustment (0.283 to -0.007, p = 0.982) at n = 15. Resolution: single-cell or spatial transcriptomics of calcified human valve or artery, or a deconvolution-capable bulk cohort with n in the hundreds.

**G6. ClinGen and GenCC gene-disease validity for RIGI is unverified.** Checked: ClinGen returned HTML, GenCC returned HTTP 404, both 2026-11-28. Resolution: manual curator lookup. This is explicitly not reported as an absence.

**G7. No SMS2 interventional trial exists and the one tagged record is a tagging error.** Checked: ClinicalTrials.gov API v2 queries in F008. Why it matters: no clinical evidence constrains whether JAK inhibition modifies the calcification phenotype. Resolution: an n-of-1 or small open-label JAK-inhibitor series with serial CT calcium scoring. The ISG score is a poor endpoint here, given the tofacitinib dissociation in [PMID: 40176112](https://pubmed.ncbi.nlm.nih.gov/40176112/).

**G8. 198 human calcification omics datasets exist and none has been queried against this hypothesis.** Checked: GEO db=gds, 153 human calcific aortic valve plus 45 human vascular calcification series, 2026-11-28. All sporadic.

**G9. Bulk mRNA abundance is the wrong instrument.** DDX58 mRNA correlates with ISG tone at rho about 0.75 in human artery (F004), so transcript abundance cannot separate RIG-I signaling from interferon output. Any human study of this hypothesis needs a protein-activity or phospho-signaling readout.

---

## Alternative models

| Model | Relation to the seed hypothesis | Status after this search |
|---|---|---|
| **A1. Type I interferonopathy: calcification as a downstream consequence of interferon** | Direct alternative, named in the seed YAML | <i class="fa-circle-xmark"></i> Weakened as a proximate transcriptional driver: ISG module flat across valve calcification stage (rho = 0.019, p = 0.947) while osteogenic and leukocyte programs rise. Remains viable for the non-vascular SMS features (psoriasis, glaucoma, dental dysplasia) and cannot be dismissed, because the test used sporadic end-stage tissue without the genotype |
| **A2. Autocrine, cell-local interferon loop** | Modification of the seed hypothesis, not a competitor | <i class="fa-lightbulb"></i> Best current fit. Reconciles MAVS dependence with ruxolitinib sensitivity and with flat tissue-level ISG scores that bulk tissue would dilute. The model I would propose the KB adopt |
| **A3. Mechanical stress to mitochondrial dsRNA release** | Upstream cause, supplies the ligand the seed leaves unspecified | <i class="fa-circle-check"></i> New from PPR1353290. Predicts the mechanism operates wherever haemodynamic stress is high, with the SMS2 allele lowering the threshold |
| **A4. Inflammatory cell infiltration driving osteogenesis paracrine** | Parallel mechanism, and an active confounder | <i class="fa-triangle-exclamation"></i> Could not be excluded. PTPRC rises with d = 3.61 across calcification stage, and every seed-pathway trend in GSE51472 collapses once immune content is adjusted for |
| **A5. Classical VSMC osteogenic transdifferentiation independent of innate immunity** (phosphate, BMP2, loss of MGP and fetuin-A) | Parsimonious default | <i class="fa-scale-balanced"></i> Explains sporadic vascular calcification with no RLR component. The seed hypothesis must explain what RIG-I adds; the MAVS knockout and MAVS-null mouse results are the strongest argument that it adds something real |

---

## Proposed follow-up experiments and discriminating tests

1. <i class="fa-flask"></i> **IFNAR1 epistasis in RIGI-mutant human VSMC.** Primary human aortic SMC, CRISPR knock-in of RIGI E373A, then knockout of IFNAR1 or of MAVS. Readout: alizarin red mineralization, RUNX2, SPP1, ALPL. Expected under the seed hypothesis: MAVS KO blocks, IFNAR1 KO does not. Expected under A2: both block. This single experiment separates the seed hypothesis from the autocrine-loop model and is the highest-value test available.
2. <i class="fa-dna"></i> **A *Rigi* E373A knock-in mouse** with aortic and valve calcium quantified at 6, 12 and 24 weeks, crossed to *Mavs*-null and *Ifnar1*-null, with ruxolitinib and vehicle arms. Resolves G2 and G4 together. No such mouse exists as of 2026-11-28.
3. <i class="fa-microscope"></i> **Single-cell or spatial RNA-seq of aorta or aortic valve from a genotyped SMS2 patient or an obligate carrier**, scoring RLR, ISG and osteogenic modules within ACTA2+ cells. Resolves G1 and G5. Sample access is the binding constraint.
4. <i class="fa-flask"></i> **LRP6 versus FZD5 epistasis** in one RIGI-mutant background, knocking down each. Resolves G3.
5. <i class="fa-heart-pulse"></i> **Patient stratification biomarker study.** In SMS1 (IFIH1) and SMS2 (RIGI) carriers, measure the blood interferon signature and the CT calcium score longitudinally. Under the strict seed hypothesis, calcium progression should be uncorrelated with the interferon signature across carriers; under A1 or A2 they should track. Given the tofacitinib dissociation, include a tissue or imaging endpoint rather than relying on the ISG score alone.
6. <i class="fa-database"></i> **Re-analysis of the 198 unexploited human calcification GEO series** for coordinated RLR, G3BP1 and NFATC4 activity in deconvolved smooth muscle fractions, restricted to series large enough to support deconvolution. Cheap, and limited to sporadic disease.

---

## Curation leads

<i class="fa-triangle-exclamation"></i> All items below are leads requiring curator verification.

**Candidate evidence reference to add.** PPR1353290, DOI 10.64898/2026.10.28.762541, posted 2026-10-29. Evidence source: IN_VITRO plus IN_VIVO. Stance: SUPPORT for the receptor-to-osteogenic chain, QUALIFY for the interferon clause. Curator must verify the abstract snippets covering (a) CRISPR knockout of RIG-I/MDA5 and of MAVS abolishing the osteogenic program, (b) mitochondrial dsRNA released by mechanical stretch as the ligand, (c) FZD5 as the Wnt receptor, (d) MAVS-deficient mice protected in the wire-injury aortic stenosis model, (e) ruxolitinib blocking the osteogenic output. **Flag: preprint, not peer reviewed.** Item (e) should be entered as evidence against the hypothesis's own interferon-independence clause.

**Candidate evidence reference to add (competing).** [PMID: 36426976](https://pubmed.ncbi.nlm.nih.gov/36426976/), snippet to verify: *"Interrupting the IFN signaling through mitochondrial antiviral signaling protein or IFN-α/β receptor alleviated hM-R822Q-induced inflammation."* Stance: COMPETING. The IFNAR half of that sentence is the discriminating observation.

**Candidate evidence reference to add (cell-intrinsic).** [PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/), snippet to verify: *"Single cell RNA sequencing of patient lesional skin revealed a cellular activation of interferon-stimulated gene expression in keratinocytes and fibroblasts but not in neighbouring healthy skin."* Stance: SUPPORT for cell-intrinsic action, QUALIFY for interferon-independence.

**Candidate pathophysiology nodes.** `mitochondrial double-stranded RNA` (upstream ligand); `FZD5`; `IFNAR1 / JAK-STAT` as an obligate intermediate pending verification; `aortic valve interstitial cell` as a second effector cell type alongside vascular smooth muscle.

**Candidate edges.** `mechanical stretch -> mitochondrial dsRNA release` (new). `MAVS -> osteogenic program` (strengthen from inferred to perturbation-supported: CRISPR KO plus mouse genetics). `G3BP1 -> FZD5` (new, competes with the existing `G3BP1 -> LRP6` edge; **do not merge these**). `MAVS -> JAK/STAT -> osteogenic program` (new, contradicts the interferon-independence clause).

**Candidate ontology terms.** Cell types: vascular associated smooth muscle cell (CL:0000359), cardiac valve interstitial cell (CL:0002548), aortic smooth muscle cell (CL:0002539). Processes: RIG-I signaling pathway (GO:0039529), MDA-5 signaling pathway (GO:0039530), type I interferon-mediated signaling pathway (GO:0060337), osteoblast differentiation (GO:0001649), peptidyl-arginine methylation (GO:0018216), canonical Wnt signaling pathway (GO:0060070), cellular response to mechanical stimulus (GO:0071260).

**Candidate subtype restriction.** Restrict the label to SMS2 (RIGI, HGNC:19102) and note that the only independent replication used aortic valve interstitial cells. The current label says "vascular smooth muscle" while the supporting evidence is drifting toward valve. The GTEx coronary-specific behaviour of the NFATc4 and Wnt arms (F005) is a secondary, weaker argument for restricting to coronary and valvular territory, and should be entered with the caveat that the specificity control in F007 showed the G3BP1 association itself is generic.

**Candidate status change.** Keep EMERGING. The hypothesis gained its first independent partial replication and its first in vivo genetic support, which argues against downgrading. Its distinguishing clause was contradicted and it still has zero patient-tissue evidence, which argues against upgrading.

**Candidate gene symbol correction.** Carry RIGI (HGNC:19102) with DDX58 as a previous symbol. Querying ClinVar with `DDX58[gene]` returns 0 records, a symbol-change artefact and not an absence of variants. GTEx v8 still uses DDX58 (ENSG00000107201.9); the Human Protein Atlas uses RIGI. Any automated cross-source gene lookup in the KB will fail silently on this.

**Candidate data-quality lead for an external source.** NCT05204771 (*Prenatal US Assessment of Superior Mesenteric Vessels for Digestive Rotation*, University Hospital Montpellier) lists Singleton-Merten Syndrome among its conditions with no apparent relation to it, which makes ClinicalTrials.gov condition-tag searches for SMS return a false positive. Worth reporting upstream.

**Candidate `knowledge_gaps` entries.** G1 through G9 above, each with scope, what was checked including database, query and date, and the resolving experiment. G7 should be entered as a verified absence (ClinicalTrials.gov API v2, 2026-11-28, queries recorded). G6 should be entered as unverified (endpoint failure, not a negative result).

**Candidate discussion prompt.** "Does the hypothesis survive if interferon receptor signaling is an obligate intermediate? Re-scope the interferon-independence clause from 'without interferon' to 'without circulating interferon, through a cell-local autocrine loop', or split it into two competing child hypotheses and let the IFNAR1 epistasis experiment decide."


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist GSE51472 gene level expression](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_GSE51472_gene_level_expression.csv)
- [OpenScientist GSE51472 valve stage trend](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_GSE51472_valve_stage_trend.csv)
- [OpenScientist GSE51472 valve stage trend adjusted](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_GSE51472_valve_stage_trend_adjusted.csv)
- [OpenScientist geo candidate valve datasets](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_geo_candidate_valve_datasets.csv)
- [OpenScientist gtex artery partial correlations](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_artery_partial_correlations.csv)
- [OpenScientist gtex artery partial correlations with CI](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_artery_partial_correlations_with_CI.csv)
- [OpenScientist gtex gencode id map](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_gencode_id_map.json)
- [OpenScientist gtex negative control tissues](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_negative_control_tissues.csv)
- [OpenScientist gtex specificity artery vs control](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_specificity_artery_vs_control.csv)
- [OpenScientist gtex v8 Artery Aorta sample tpm](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Artery_Aorta_sample_tpm.csv)
- [OpenScientist gtex v8 Artery Coronary sample tpm](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Artery_Coronary_sample_tpm.csv)
- [OpenScientist gtex v8 Artery Tibial sample tpm](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Artery_Tibial_sample_tpm.csv)
- [OpenScientist gtex v8 Esophagus Muscularis sample tpm](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Esophagus_Muscularis_sample_tpm.csv)
- [OpenScientist gtex v8 Liver sample tpm](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Liver_sample_tpm.csv)
- [OpenScientist gtex v8 Lung sample tpm](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Lung_sample_tpm.csv)
- [OpenScientist gtex v8 Muscle Skeletal sample tpm](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Muscle_Skeletal_sample_tpm.csv)
- [OpenScientist gtex v8 Nerve Tibial sample tpm](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Nerve_Tibial_sample_tpm.csv)
- [OpenScientist gtex v8 Skin Sun Exposed Lower leg sample tpm](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Skin_Sun_Exposed_Lower_leg_sample_tpm.csv)
- [OpenScientist gtex v8 Thyroid sample tpm](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_Thyroid_sample_tpm.csv)
- [OpenScientist gtex v8 median tpm pathway genes](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_gtex_v8_median_tpm_pathway_genes.csv)
- [OpenScientist hpa single cell ncpm matrix](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_hpa_single_cell_ncpm_matrix.csv)
- [OpenScientist hpa single cell ncpm raw](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_hpa_single_cell_ncpm_raw.json)
- [OpenScientist module scores Artery Aorta](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_module_scores_Artery_Aorta.csv)
- [OpenScientist module scores Artery Coronary](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_module_scores_Artery_Coronary.csv)
- [OpenScientist module scores Artery Tibial](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_data_module_scores_Artery_Tibial.csv)
![OpenScientist fig1 gtex artery partial correlations](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig1_gtex_artery_partial_correlations.png)
![OpenScientist fig2 gtex module scatter](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig2_gtex_module_scatter.png)
![OpenScientist fig3 gtex specificity artery vs control](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig3_gtex_specificity_artery_vs_control.png)
![OpenScientist fig4 europepmc citation audit](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig4_europepmc_citation_audit.png)
![OpenScientist fig5 gse51472 valve stage trend](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_figures_fig5_gse51472_valve_stage_trend.png)
- [OpenScientist artifact inventory](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_artifact_inventory.json)
- [OpenScientist environment](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_environment.json)
- [OpenScientist figure provenance](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_figure_provenance.json)
- [OpenScientist geo series metadata probe](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_geo_series_metadata_probe.json)
- [OpenScientist geo shortlist log](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_geo_shortlist_log.json)
- [OpenScientist gse51472 log](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gse51472_log.json)
- [OpenScientist gtex control tissue log](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_control_tissue_log.json)
- [OpenScientist gtex query log](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_query_log.json)
- [OpenScientist gtex sample query log](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_sample_query_log.json)
- [OpenScientist gtex sample query log all arteries](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_gtex_sample_query_log_all_arteries.json)
- [OpenScientist hpa query log](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_hpa_query_log.json)
- [OpenScientist manifest inputs](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_manifest_inputs.json)
- [OpenScientist source absence checks](openscientist_artifacts/kb_hypotheses_Singleton-Merten_Syndrome_2_rigi_mavs_vascular_osteogenic_signaling_openscientist_artifacts_logs_source_absence_checks.json)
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

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 11 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

10 of 11 terms resolved to a current term; the rest could not be looked up either way.