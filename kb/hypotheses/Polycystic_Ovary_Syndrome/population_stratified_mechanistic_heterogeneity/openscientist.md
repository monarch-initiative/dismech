---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T03:56:22.946333'
end_time: '2026-12-05T05:00:14.048003'
duration_seconds: 3831.1
template_file: templates/hypothesis_deep_research.md
template_variables:
  disease_name: Polycystic Ovary Syndrome
  category: Complex
  hypothesis_group_id: population_stratified_mechanistic_heterogeneity
  hypothesis_label: Population-Stratified Mechanistic Heterogeneity
  hypothesis_status: EMERGING
  hypothesis_yaml: "hypothesis_group_id: population_stratified_mechanistic_heterogeneity\n\
    hypothesis_label: Population-Stratified Mechanistic Heterogeneity\nstatus: EMERGING\n\
    description: |\n  PCOS pathophysiology exhibits significant population-specific\
    \ molecular phenotypes. East Asian populations show a predominant enrichment of\
    \ metabolic dysregulation-associated pathways (insulin receptor signaling, GLUT4\
    \ translocation, metabolic syndrome), whereas European populations exhibit a stronger\
    \ inflammatory and immune-related signature (NF-kB signaling, innate immunity,\
    \ and interleukin/cytokine and inflammasome pathways). These population-specific\
    \ mechanistic differences may drive differential therapeutic responsiveness and\
    \ clinical phenotypes across ancestry groups.\nevidence:\n- reference: PMID:42365073\n\
    \  reference_title: Gene prioritization across ancestries uncovers distinct molecular\
    \ pathophysiology and\n    therapeutic landscape in polycystic ovary syndrome.\n\
    \  supports: SUPPORT\n  evidence_source: COMPUTATIONAL\n  snippet: our analyses\
    \ reveal a predominant enrichment of metabolic dysregulation-associated pathways\n\
    \    in East Asian PCOS, whereas European PCOS exhibits a stronger inflammatory\
    \ and immune-related signature\n  explanation: |\n    Population-aware gene prioritization\
    \ framework combining regulatory genomics, QTLs, and protein networks reveals\
    \ distinct pathway enrichment patterns: East Asian PCOS driven by metabolic dysfunction,\
    \ European PCOS by inflammation/immunity, with implications for subtype-specific\
    \ therapeutics.\n- reference: PMID:42365073\n  reference_title: Gene prioritization\
    \ across ancestries uncovers distinct molecular pathophysiology and\n    therapeutic\
    \ landscape in polycystic ovary syndrome.\n  supports: SUPPORT\n  evidence_source:\
    \ COMPUTATIONAL\n  snippet: These population-specific molecular phenotypes were\
    \ further supported by transcriptomic data\n    from PCOS patient samples\n  explanation:\
    \ |\n    Patient transcriptome data validate population-stratified pathway enrichment,\
    \ confirming mechanistic divergence between East Asian and European PCOS cohorts\
    \ rather than technical artifacts."
  artifact_dir: kb/hypotheses/Polycystic_Ovary_Syndrome/population_stratified_mechanistic_heterogeneity/openscientist_artifacts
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
provider_job_id: 062ee037-5d3f-403d-876b-33afd442d459
provider_job_url: https://www.openscientist.io/job/062ee037-5d3f-403d-876b-33afd442d459
run_metadata:
  job_id: 062ee037-5d3f-403d-876b-33afd442d459
citation_count: 43
term_validation:
  total_terms: 10
  verified: 9
  not_found: 0
  obsolete: 1
  unverifiable: 0
  confabulation_rate: 0.0
  obsolete_terms:
  - term_id: CL:0000714
    ontology_label: CL_0000714
    replaced_by: CL:0000513
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 69
artifact_sources:
  openscientist_artifacts_zip: 69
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
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_ancestry_bias_stats.json
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_ancestry_bias_stats.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ancestry bias stats
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_bmi_stratum_vs_ancestry.json
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_bmi_stratum_vs_ancestry.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist bmi stratum vs ancestry
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_eqtl_dataset_metadata.tsv
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_eqtl_dataset_metadata.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist eqtl dataset metadata
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_eqtl_tissue_bias.json
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_eqtl_tissue_bias.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist eqtl tissue bias
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_geo_inventory_stats.json
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_geo_inventory_stats.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo inventory stats
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_geo_pcos_expr_annotated.tsv
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_geo_pcos_expr_annotated.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo pcos expr annotated
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_geo_text_contrast.json
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_geo_text_contrast.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo text contrast
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_locus_classification.tsv
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_locus_classification.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist locus classification
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_locus_overlap_stats.json
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_locus_overlap_stats.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist locus overlap stats
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_metformin_response_predictors.tsv
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_metformin_response_predictors.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist metformin response predictors
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_pathway_contrast_stats.json
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_pathway_contrast_stats.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pathway contrast stats
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_pcos_ancestry.tsv
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_pcos_ancestry.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pcos ancestry
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_pcos_genes_by_ancestry.json
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_pcos_genes_by_ancestry.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pcos genes by ancestry
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_seed_prediction_scorecard.tsv
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_seed_prediction_scorecard.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist seed prediction scorecard
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig01_locus_sharing_and_power_asymmetry.png
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig01_locus_sharing_and_power_asymmetry.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig01 locus sharing and power asymmetry
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig02_composite_locus_power_pathway_contrast.png
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig02_composite_locus_power_pathway_contrast.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig02 composite locus power pathway contrast
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig03_eqtl_tissue_bias.png
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig03_eqtl_tissue_bias.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig03 eqtl tissue bias
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig04_bmi_stratum_vs_ancestry_divergence.png
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig04_bmi_stratum_vs_ancestry_divergence.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig04 bmi stratum vs ancestry divergence
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig05_geo_feasibility_country_and_tissue.png
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig05_geo_feasibility_country_and_tissue.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig05 geo feasibility country and tissue
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig06_geo_text_focus_by_country.png
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig06_geo_text_focus_by_country.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig06 geo text focus by country
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig07_geo_resource_inversion.png
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig07_geo_resource_inversion.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig07 geo resource inversion
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig08_metformin_response_predictors.png
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig08_metformin_response_predictors.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig08 metformin response predictors
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig09_seed_prediction_scorecard.png
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig09_seed_prediction_scorecard.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig09 seed prediction scorecard
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_logs_checksums_adler32.tsv
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_logs_checksums_adler32.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist checksums adler32
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_logs_environment.json
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_logs_environment.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist environment
- filename: kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_logs_pubmed_search_log.json
  path: openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_logs_pubmed_search_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pubmed search log
- filename: provenance.json
  path: openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_ancestry_bias_stats.json
  path: openscientist_artifacts/provenance_ancestry_bias_stats.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ancestry bias stats
- filename: provenance_bmi_stratum_vs_ancestry.json
  path: openscientist_artifacts/provenance_bmi_stratum_vs_ancestry.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist bmi stratum vs ancestry
- filename: provenance_checksums_adler32.tsv
  path: openscientist_artifacts/provenance_checksums_adler32.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist checksums adler32
- filename: provenance_enrichr_results_raw.tsv
  path: openscientist_artifacts/provenance_enrichr_results_raw.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist enrichr results raw
- filename: provenance_environment.json
  path: openscientist_artifacts/provenance_environment.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist environment
- filename: provenance_eqtl_dataset_metadata.tsv
  path: openscientist_artifacts/provenance_eqtl_dataset_metadata.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist eqtl dataset metadata
- filename: provenance_eqtl_tissue_bias.json
  path: openscientist_artifacts/provenance_eqtl_tissue_bias.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist eqtl tissue bias
- filename: provenance_geo_inventory_stats.json
  path: openscientist_artifacts/provenance_geo_inventory_stats.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo inventory stats
- filename: provenance_geo_meta.json
  path: openscientist_artifacts/provenance_geo_meta.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo meta
- filename: provenance_geo_pcos_expr_annotated.tsv
  path: openscientist_artifacts/provenance_geo_pcos_expr_annotated.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo pcos expr annotated
- filename: provenance_geo_pcos_series.tsv
  path: openscientist_artifacts/provenance_geo_pcos_series.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo pcos series
- filename: provenance_geo_text_contrast.json
  path: openscientist_artifacts/provenance_geo_text_contrast.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geo text contrast
- filename: provenance_locus_classification.tsv
  path: openscientist_artifacts/provenance_locus_classification.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist locus classification
- filename: provenance_locus_overlap_stats.json
  path: openscientist_artifacts/provenance_locus_overlap_stats.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist locus overlap stats
- filename: provenance_metformin_response_predictors.tsv
  path: openscientist_artifacts/provenance_metformin_response_predictors.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist metformin response predictors
- filename: provenance_pathway_contrast_stats.json
  path: openscientist_artifacts/provenance_pathway_contrast_stats.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pathway contrast stats
- filename: provenance_pcos_ancestry.tsv
  path: openscientist_artifacts/provenance_pcos_ancestry.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pcos ancestry
- filename: provenance_pcos_assoc.tsv
  path: openscientist_artifacts/provenance_pcos_assoc.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pcos assoc
- filename: provenance_pcos_core_assoc_labeled.tsv
  path: openscientist_artifacts/provenance_pcos_core_assoc_labeled.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pcos core assoc labeled
- filename: provenance_pcos_genes_by_ancestry.json
  path: openscientist_artifacts/provenance_pcos_genes_by_ancestry.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pcos genes by ancestry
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
- filename: provenance_plot_8.json
  path: openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_pubmed_search_log.json
  path: openscientist_artifacts/provenance_pubmed_search_log.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pubmed search log
- filename: provenance_seed_prediction_scorecard.tsv
  path: openscientist_artifacts/provenance_seed_prediction_scorecard.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist seed prediction scorecard
---

## Question

# Mechanistic Hypothesis Search

You are evaluating a specific disease mechanism hypothesis for the Disorder
Mechanisms Knowledge Base. This is not a general disease overview. Use the
hypothesis YAML below as the seed claim, then search for evidence that supports,
refutes, qualifies, or competes with this hypothesis.

## Target Disease
- **Disease Name:** Polycystic Ovary Syndrome
- **Category:** Complex

## Target Hypothesis
- **Hypothesis ID:** population_stratified_mechanistic_heterogeneity
- **Hypothesis Label:** Population-Stratified Mechanistic Heterogeneity
- **Status in KB:** EMERGING

## Seed Hypothesis YAML

```yaml
hypothesis_group_id: population_stratified_mechanistic_heterogeneity
hypothesis_label: Population-Stratified Mechanistic Heterogeneity
status: EMERGING
description: |
  PCOS pathophysiology exhibits significant population-specific molecular phenotypes. East Asian populations show a predominant enrichment of metabolic dysregulation-associated pathways (insulin receptor signaling, GLUT4 translocation, metabolic syndrome), whereas European populations exhibit a stronger inflammatory and immune-related signature (NF-kB signaling, innate immunity, and interleukin/cytokine and inflammasome pathways). These population-specific mechanistic differences may drive differential therapeutic responsiveness and clinical phenotypes across ancestry groups.
evidence:
- reference: PMID:42365073
  reference_title: Gene prioritization across ancestries uncovers distinct molecular pathophysiology and
    therapeutic landscape in polycystic ovary syndrome.
  supports: SUPPORT
  evidence_source: COMPUTATIONAL
  snippet: our analyses reveal a predominant enrichment of metabolic dysregulation-associated pathways
    in East Asian PCOS, whereas European PCOS exhibits a stronger inflammatory and immune-related signature
  explanation: |
    Population-aware gene prioritization framework combining regulatory genomics, QTLs, and protein networks reveals distinct pathway enrichment patterns: East Asian PCOS driven by metabolic dysfunction, European PCOS by inflammation/immunity, with implications for subtype-specific therapeutics.
- reference: PMID:42365073
  reference_title: Gene prioritization across ancestries uncovers distinct molecular pathophysiology and
    therapeutic landscape in polycystic ovary syndrome.
  supports: SUPPORT
  evidence_source: COMPUTATIONAL
  snippet: These population-specific molecular phenotypes were further supported by transcriptomic data
    from PCOS patient samples
  explanation: |
    Patient transcriptome data validate population-stratified pathway enrichment, confirming mechanistic divergence between East Asian and European PCOS cohorts rather than technical artifacts.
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
result beneath `kb/hypotheses/Polycystic_Ovary_Syndrome/population_stratified_mechanistic_heterogeneity/openscientist_artifacts`. Do not create an empty bundle when no data
source was accessed and no analysis ran. Give each artifact a stable relative
path and connect computed claims to their input, method, and output artifacts.
Do not bundle large recoverable raw
downloads, a provider data lake, controlled/patient-level data, credentials, or
signed URLs; record their stable external identifiers, versions, and checksums
instead. State explicitly when an expected artifact is external, local-only,
missing, or was not produced.


## Output

# Population-Stratified Mechanistic Heterogeneity in Polycystic Ovary Syndrome

**Hypothesis ID:** `population_stratified_mechanistic_heterogeneity`
**Disease:** Polycystic Ovary Syndrome (Complex)
**Status in KB:** EMERGING
**Report date:** 2026-12-05
**Artifact bundle:** `kb/hypotheses/Polycystic_Ovary_Syndrome/population_stratified_mechanistic_heterogeneity/openscientist_artifacts` (37 files, 37/37 checksums matching, replay verification 10/10 PASS)

---

## Executive judgment

<i class="fa-scale-balanced"></i> **Verdict: weakly supported.**

The seed hypothesis asserts that East Asian PCOS is driven by metabolic dysregulation (insulin receptor signalling, GLUT4 translocation, metabolic syndrome) while European PCOS is driven by inflammation and innate immunity (NF-kB, interleukin and cytokine signalling, inflammasome), and that this difference drives differential therapeutic responsiveness. An independent test built from GWAS Catalog v1.0.3.1, Enrichr, NCBI GEO and PubMed recovers a small real kernel inside a claim that does not hold at the scale asserted.

What survives: two loci, one per ancestry. **INSR at 19p13.2** is East Asian-private and is a direct insulin receptor signalling gene. **IRF1/CARINH at 5q31.1** is European-private and replicated across four European studies. That is 1 of 9 East Asian-private loci and 1 of 45 European-private loci.

What does not survive: the central pathway partition. Immune term over-representation in European versus East Asian gene sets gives OR 1.58 (one-sided Fisher p = 0.139); metabolic over-representation in East Asian versus European gives OR 1.47 (p = 0.211). Zero metabolic and zero immune terms survive Benjamini-Hochberg FDR correction in either ancestry. Three corollaries are contradicted outright. The clinical inflammation gradient runs with leanness, not with European ancestry, and East Asian PCOS cohorts are the leanest group ([PMID: 39845478](https://pubmed.ncbi.nlm.nih.gov/39845478/), [PMID: 33800490](https://pubmed.ncbi.nlm.nih.gov/33800490/)). The ovarian inflammasome evidence the hypothesis assigns to Europeans was measured in Chinese granulosa cells ([PMID: 37815748](https://pubmed.ncbi.nlm.nih.gov/37815748/)), with no European primary study found. The largest European PCOS meta-analysis reports LD score regression genetic correlations with obesity, fasting insulin, type 2 diabetes and lipids ([PMID: 30566500](https://pubmed.ncbi.nlm.nih.gov/30566500/)), which is the metabolic correlation structure the hypothesis assigns to East Asians.

The more parsimonious reading of the same data is a single shared gonadotropin and steroidogenic architecture sampled 9.8 times more deeply in Europeans. 8 of 17 East Asian cytoband loci are also reported in European studies, 33.8-fold above chance (hypergeometric p = 1.80e-11, Fisher OR = 74.0). Mechanistic heterogeneity organises by adiposity and by reproductive versus metabolic subtype within each population: splitting one European cohort by BMI produces gene-set divergence of Jaccard 0.057, statistically indistinguishable from the 0.055 cross-ancestry divergence computed on the same catalogue with the same pipeline.

Two caveats govern the whole assessment. **First, the seed pipeline was never rerun.** This report tests the seed's conclusion against independent data, not the seed's internal logic, so failure to reproduce constrains the robustness of the claim to gene-assignment method rather than refuting the underlying biology. **Second, two confounders are available but not excluded:** European GWAS discovery depth is 25.4-fold that of East Asian across all traits (91.35% versus 3.60% of discovery person-entries), and 64.0% of inspectable eQTL datasets are immune or blood-derived with 0 ovary, granulosa or theca datasets. Both biases act in the direction of the seed's result. This establishes that a technical route to the finding exists, not that the finding is an artifact.

Separately from the science, two curation errors are tractable. The KB entry drops the source abstract's own qualifier that the framework uncovers "both shared and population-specific functions", and it adds a therapeutic-responsiveness clause the source does not make and for which no evidence was found (0 of 7 response-predictor studies use ancestry, binomial p = 0.0078).

---

## Summary

The seed hypothesis takes a real but narrow observation and extends it to a population-level mechanistic partition the data do not support. Testing it against public PCOS genetics from a direction the seed paper did not use gives a consistent picture across nine analyses: PCOS loci are largely shared across East Asian and European ancestry, the pathway axis that survives multiple-testing correction is gonadotropin and steroidogenic, and the amount of apparent divergence attributed to ancestry is exactly matched by the divergence produced by splitting a single ancestry on BMI.

The clinical corollaries run the wrong way. If East Asian PCOS were metabolically driven and European PCOS inflammation-driven, East Asian patients should be the most metabolically burdened and European patients the most inflamed. East Asian PCOS cohorts are the leanest and least hirsute group ([PMID: 39845478](https://pubmed.ncbi.nlm.nih.gov/39845478/)), CRP elevation in PCOS is obesity-independent and largest in non-obese women ([PMID: 21168133](https://pubmed.ncbi.nlm.nih.gov/21168133/), [PMID: 33800490](https://pubmed.ncbi.nlm.nih.gov/33800490/)), and the ovarian NLRP3 inflammasome work that defines the inflammatory arm mechanistically was done in Chinese patient granulosa cells ([PMID: 37815748](https://pubmed.ncbi.nlm.nih.gov/37815748/)) with no European primary counterpart found. The largest European PCOS meta-analysis reports exactly the metabolic genetic correlation structure the hypothesis assigns to East Asians ([PMID: 30566500](https://pubmed.ncbi.nlm.nih.gov/30566500/)).

Two technical confounders provide a route to the seed's result that does not require ancestry-specific biology, and neither was excluded. European GWAS discovery is 25.4-fold deeper than East Asian across all traits, so European analyses nominate more genes and sample more pathway space, raising the chance of hitting large well-annotated gene families such as cytokine signalling. QTL reference panels are 64.0% immune or blood-derived among the datasets that could be inspected, so variant-to-gene mapping through QTLs preferentially returns immune genes in whichever population has the most QTL power, which is Europeans. These biases act in the same direction and predict the reported pattern. A separate structural gap sits underneath both: 0 of 161 inspectable eQTL datasets come from ovary, granulosa or theca, so variant-to-gene mapping for PCOS runs through surrogate tissues in every population.

---

## Evidence matrix

| Citation | Evidence type | Stance | Mechanistic claim tested | Key finding | Subtype or context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 42365073](https://pubmed.ncbi.nlm.nih.gov/42365073/) | Computational | Supports (seed) | East Asian metabolic versus European inflammatory pathway enrichment | Both seed snippets verified verbatim in the abstract; abstract also reports "both shared and population-specific functions" and makes no therapeutic claim | Trans-ancestry gene prioritization | Low. 2026 two-author computational study, no independent replication found; input accessions not disclosed in abstract |
| This report, GWAS Catalog v1.0.3.1 analysis `a01` | Computational | Qualifies, limits scope | Are PCOS loci largely population-specific? | 8 of 17 East Asian cytobands shared with European, 33.8x above chance, hypergeometric p = 1.80e-11, Fisher OR = 74.0, under a 9.8x European power advantage | Core PCOS risk traits, 128 associations, 18 studies | Moderate. Cytoband units and nearest-gene annotation are crude; the East Asian power deficit makes 47% a lower bound |
| [PMID: 22547425](https://pubmed.ncbi.nlm.nih.gov/22547425/) | Human genetic | Qualifies | Does a Han Chinese locus replicate in Europeans? | "Two strongly correlated Han Chinese PCOS risk variants on chromosome 9q33.3, rs10986105[C], and rs10818854[A], were replicated in samples of European ancestry" | DENND1A, 9q33.3 | High. Direct experimental cross-ancestry replication |
| [PMID: 26938199](https://pubmed.ncbi.nlm.nih.gov/26938199/) | Human genetic | Qualifies | Does a European locus replicate in Han Chinese? | rs11031010 associated with PCOS in Han Chinese women, P = 2.76e-03, after adjustment for age and BMI | FSHB/FSHR region | High. Reciprocal replication; modest p-value |
| [PMID: 27238626](https://pubmed.ncbi.nlm.nih.gov/27238626/) | Review | Qualifies | Depth of trans-ancestral sharing | "Sharing common susceptibility loci between Chinese and European ancestry suggests that PCOS may have persisted for more than 50,000 years" | Evolutionary framing | Review-level. Orientation only |
| This report, Enrichr analysis `a02` | Computational | Refutes (fails to reproduce) | Metabolic versus immune pathway split by ancestry | Immune EUR vs EAS OR 1.58 p = 0.139; metabolic EAS vs EUR OR 1.47 p = 0.211; 0 terms of either class survive FDR in either ancestry | 25 East Asian genes, 85 European genes | Moderate. Orthogonal method, not a strict replication of the seed's QTL and PPI framework |
| This report, Enrichr analysis `a02` | Computational | Competing | What axis does survive FDR? | East Asian: WP24 Peptide GPCRs FDR 1.2e-4 (LHCGR, FSHR, SSTR4, SSTR5); Ovarian steroidogenesis FDR 1.3e-3. European: YAP1/WWTR1 Hippo signalling FDR 8.5e-3, the only survivor | Gonadotropin and steroidogenic axis | Moderate. 21 East Asian versus 1 European FDR-significant term partly reflects set-size asymmetry |
| [PMID: 39845478](https://pubmed.ncbi.nlm.nih.gov/39845478/) | Review | Refutes | Is the metabolic phenotype heaviest in East Asians? | "East Asian populations exhibit less hirsutism and adiposity compared with other groups"; "Hispanic and African American populations have more frequent obesity and insulin resistance" | Cross-ethnic clinical phenotype | Review-level but directly on-point. Reverses the predicted ordering |
| [PMID: 33800490](https://pubmed.ncbi.nlm.nih.gov/33800490/) | Human clinical meta-analysis | Refutes | Is inflammation a European-specific PCOS feature? | CRP SMD 1.26 (95% CI 0.99 to 1.53) in 4,086 cases versus 3,120 controls across 63 studies; SMD 1.80 (95% CI 1.36 to 2.25) in non-obese women | Unrestricted ancestry | High. Large pooled sample; ancestry not explicitly stratified |
| [PMID: 21168133](https://pubmed.ncbi.nlm.nih.gov/21168133/) | Human clinical meta-analysis | Refutes | Is the inflammatory phenotype obesity-driven? | CRP 96% higher in PCOS (95% CI 71% to 122%, z = 7.32), "independent of obesity", 31 studies | Unrestricted ancestry | High. Independent meta-analysis concordant with PMID 33800490 |
| [PMID: 32574161](https://pubmed.ncbi.nlm.nih.gov/32574161/) | Human clinical and genetic | Competing | Is heterogeneity organised within ancestries? | Unsupervised clustering of 893 European PCOS cases gives reproducible "reproductive" (21-23%, higher LH) and "metabolic" subtypes with subtype-specific genetic associations; replicated in 263 further cases | European ancestry only; GCST010568/69/70 | High for the clustering; the subtype genetic associations are few (5, 1 and 1 associations) |
| [PMID: 43080928](https://pubmed.ncbi.nlm.nih.gov/43080928/) | Review | Qualifies the competing model | Stability of unsupervised subtypes | "their composition and stability vary across studies" | Subtyping methodology | Review-level. Limits confidence in the competing model itself |
| [PMID: 38408933](https://pubmed.ncbi.nlm.nih.gov/38408933/) | Human genetic | Competing, refutes | Does BMI stratification produce as much divergence as ancestry? | Within-European lean versus overweight Jaccard 0.057 versus cross-ancestry 0.055; lean loci led by rs12000707 in DENND1A (P = 1.55e-12) and rs2228260 in XBP1 (P = 3.68e-08); all 4 European immune-annotated genes fall in the lean stratum, 0 in the overweight stratum | 254,588 European women, 5,937 cases | Moderate-high. Both strata are underpowered, which is itself the point of the null model |
| [PMID: 30566500](https://pubmed.ncbi.nlm.nih.gov/30566500/) | Human genetic meta-analysis | Refutes | Is European PCOS inflammatory rather than metabolic? | "Linkage disequilibrium score regression analysis revealed genetic correlations with obesity, fasting insulin, type 2 diabetes, lipid levels and coronary artery disease"; variants associated with "hyperandrogenism, gonadotropin regulation and testosterone levels" | 10,074 European cases, 103,164 controls | High. Largest European PCOS meta-analysis; genome-wide correlation, not pathway enrichment |
| [PMID: 37815748](https://pubmed.ncbi.nlm.nih.gov/37815748/) | Human in vitro, patient tissue | Refutes (provenance inversion) | Is the inflammasome arm a European feature? | NLRP3 and caspase-1 elevated in PCOS granulosa cells versus controls; patient material from a Chinese centre | Granulosa cells, East Asian cohort | Moderate. Single cohort; no ancestry-matched comparison exists |
| [PMID: 38054794](https://pubmed.ncbi.nlm.nih.gov/38054794/) | Review | Competing | What stratifies inflammasome involvement? | Attributes NLRP3 inflammasome involvement in PCOS to overweight status | BMI axis, not ancestry axis | Review-level. Concordant with the BMI null model |
| [PMID: 18440534](https://pubmed.ncbi.nlm.nih.gov/18440534/) | Human clinical trial | Refutes therapeutic clause | What predicts metformin response? | "Insulin-resistant PCOS patients with low BMI are more likely to respond to metformin"; higher androgens favour clomiphene | n = 80, anovulatory infertile | Moderate. The response split cuts across ancestry |
| [PMID: 21530060](https://pubmed.ncbi.nlm.nih.gov/21530060/) | Human clinical | Refutes therapeutic clause | What predicts metformin response? | "Higher levels of basal LH and lower levels of HDL-C are correlated with a positive response to metformin treatment" | n = 53 | Moderate. Endocrine and lipid axes, no ancestry term |
| This report, PubMed analysis `a08` | Computational meta-research | Refutes therapeutic clause | Does any study use ancestry to predict PCOS drug response? | 0 of 7 response-predictor studies (1,320 pooled participants) use ancestry; adiposity 5/7, insulin or glucose 4/7, androgen or LH 4/7; binomial p = 0.0078. Three targeted ancestry queries returned 0 records against a positive control returning 7 | PCOS pharmacotherapy | Moderate. Documented negative with database, query, filters, date and positive control |
| This report, GEO inventory `a05` and `a06` | Computational meta-research | Qualifies (feasibility) | Can the transcriptomic validation claim be checked ancestry-matched? | 113 human PCOS transcriptomic series: 59 East Asian versus 21 European (two-sided binomial p = 2.53e-05); granulosa or cumulus 32 versus 5. Text contrast: inflammation OR 1.75 p = 0.314, metabolism OR 0.74 p = 0.804 (direction reversed) | NCBI GEO, retrieved 2026-12-05 | Moderate for the inventory, low for the text contrast, which proxies research focus and not biology |
| This report, resource-bias analysis `a03` | Computational | Competing (artifact route) | Can resource asymmetry generate the seed's pattern? | European 91.35% versus East Asian 3.60% of all GWAS discovery person-entries (25.4x); 64.0% of inspectable eQTL datasets immune or blood, 1.2% metabolic tissue, 0 ovary, granulosa or theca | GWAS Catalog v1.0.3.1; eQTL Catalogue upcoming metadata | Moderate. eQTL ancestry composition is UNVERIFIED after five 404s and one 410 |

---

## Key findings

### F1. PCOS risk loci are substantially shared between East Asian and European ancestry

<i class="fa-dna"></i> Filtering GWAS Catalog release v1.0.3.1 (`gwas-catalog-associations_ontology-annotated-full.zip`, retrieved 2026-12-05) to core PCOS risk traits gave 128 associations from 18 studies across 14 papers. Discovery-stage ancestry labels give 5 East Asian studies (total initial N = 130,007) and 13 European studies (total initial N = 1,274,653), a 9.8-fold power asymmetry. At cytoband resolution there are 17 East Asian loci, 53 European loci and 8 shared.

Against a universe of 3,809 cytobands used anywhere in the GWAS Catalog, the expected overlap by chance is 0.24 loci. The observed 8 is a 33.8-fold enrichment, hypergeometric one-sided p = 1.80e-11, Fisher exact OR = 74.0. 47% of East Asian loci are also reported in European studies. The shared set is 2p16.3 (FSHR/LHCGR), 2p21 (THADA), 9q22.32 (AOPEP/C9orf3), 9q33.3 (DENND1A), 11q22.1 (YAP1), 12q13.2 (RAB5B/SUOX), 16q12.1 (TOX3) and 17q21.1 (CASC22/IKZF3/GSDMA). Gene-level Jaccard index is 0.055, with 6 shared mapped genes.

The 47% figure is a lower bound. East Asian discovery power is roughly one tenth of European power, so many European loci are untested at adequate power in East Asians. The direction of the reported sharing is confirmed experimentally in both directions: the Han Chinese 9q33.3 DENND1A variants rs10986105 and rs10818854 replicate in European samples ([PMID: 22547425](https://pubmed.ncbi.nlm.nih.gov/22547425/)), and the European FSHB-region variant rs11031010 associates with PCOS in Han Chinese women at P = 2.76e-03 after adjustment for age and BMI ([PMID: 26938199](https://pubmed.ncbi.nlm.nih.gov/26938199/)). Any population-stratified mechanistic heterogeneity therefore operates on top of a shared backbone of gonadotropin-receptor, DENND1A and THADA biology and cannot be the primary axis of PCOS pathophysiology.

{{figure:plot_1.png|caption=East Asian and European PCOS GWAS loci overlap far more than chance: 8 shared cytobands against 0.24 expected, a 33.8-fold enrichment, hypergeometric p = 1.80e-11, despite European discovery samples outnumbering East Asian by 9.8-fold.}}

### F2. The metabolic versus immune pathway split does not reproduce with an independent gene-assignment method

<i class="fa-circle-xmark"></i> Enrichr over-representation analysis (KEGG_2021_Human, GO_Biological_Process_2023, Reactome_2022, WikiPathway_2023_Human, MSigDB_Hallmark_2020; userListIds 143129602 East Asian and 143129603 European; queried 2026-12-05) was run on the GWAS Catalog mapped-gene sets: 25 East Asian genes and 85 European genes.

At nominal p < 0.05 the East Asian set returns 248 terms (20 metabolic, 15 immune) and the European set returns 195 terms (11 metabolic, 18 immune). The two seed predictions are directionally present and statistically unsupported. Immune over-representation in European versus East Asian gives OR = 1.58, one-sided Fisher p = 0.139. Metabolic over-representation in East Asian versus European gives OR = 1.47, p = 0.211. After Benjamini-Hochberg FDR correction, 21 terms survive in the East Asian set and 1 in the European set, and **zero metabolic and zero immune terms survive in either**.

What survives in the East Asian set is a different axis. Peptide GPCRs WP24 reaches FDR 1.2e-4, carrying LHCGR, FSHR, SSTR4 and SSTR5. Ovarian steroidogenesis KEGG reaches FDR 1.3e-3, carrying LHCGR, INSR and FSHR. Gonad Development GO:0008406 reaches FDR 4.4e-3, Hormone Ligand-Binding Receptors R-HSA-375281 reaches FDR 7.5e-3 and Ovarian Infertility WP34 reaches FDR 1.6e-2. The single FDR-significant European term is YAP1/WWTR1-stimulated gene expression R-HSA-2032785 at FDR 8.5e-3, which is Hippo signalling.

This is an orthogonal test and not a strict replication. GWAS Catalog nearest-gene and mapped-gene assignment is cruder than the seed paper's regulatory-genomics, chromatin-interaction, QTL and protein-network framework, so the failure constrains the robustness of the claim to gene-assignment method. The specific sub-claim of "predominant enrichment of metabolic dysregulation-associated pathways in East Asian PCOS" is contradicted at this level of evidence, because the dominant East Asian signal is gonadotropin receptor and ovarian steroidogenic biology.

{{figure:plot_2.png|caption=Composite view: locus sharing between ancestries, the 9.8-fold discovery-power asymmetry, and the metabolic versus immune pathway contrast. Both seed-predicted directions are present at OR 1.47 and 1.58 and neither reaches significance (p = 0.211 and 0.139), with zero terms of either class surviving FDR.}}

### F3. Clinical phenotype data run opposite to the seed hypothesis

<i class="fa-heart-pulse"></i> A 2025 review of PCOS criteria, phenotypes, race and ethnicity reports that "East Asian populations exhibit less hirsutism and adiposity compared with other groups", while "Hispanic and African American populations have more frequent obesity and insulin resistance" ([PMID: 39845478](https://pubmed.ncbi.nlm.nih.gov/39845478/)). This is review-level evidence, labelled as such, and it reverses the ordering the seed hypothesis predicts.

On the inflammatory arm, pooled analysis of 63 studies found circulating CRP significantly higher in PCOS women (n = 4,086) versus controls (n = 3,120) with SMD 1.26 (95% CI 0.99 to 1.53), rising to SMD 1.80 (95% CI 1.36 to 2.25) in a sensitivity analysis restricted to 35 high-quality studies of non-obese women, with no ancestry restriction ([PMID: 33800490](https://pubmed.ncbi.nlm.nih.gov/33800490/)). An independent meta-analysis of 31 studies found CRP 96% higher in PCOS (95% CI 71% to 122%, z = 7.32) and concluded the elevation "is independent of obesity" ([PMID: 21168133](https://pubmed.ncbi.nlm.nih.gov/21168133/)).

If the seed hypothesis held, East Asian patients would carry the heavier metabolic phenotype and European patients the heavier inflammatory one. The clinical literature shows East Asians as the leanest group, and shows inflammation as a general PCOS feature present independent of obesity. One reconciliation exists and is untested: genetic metabolic liability in East Asians might be expressed at lower BMI thresholds, which would allow a metabolic mechanism to coexist with a lean phenotype.

A separate cross-national study of 1,089 PCOS women across the United States, India, Brazil, Finland and Norway was designed specifically to compare metabolic syndrome prevalence across populations, and found the age- and BMI-adjusted prevalence highest in Indian and Norwegian women ([PMID: 28400308](https://pubmed.ncbi.nlm.nih.gov/28400308/)). The metabolic burden does not sort onto the East Asian versus European axis the seed hypothesis names.

### F4. Within-ancestry phenotypic subtypes are a competing explanation

<i class="fa-scale-balanced"></i> Unsupervised hierarchical clustering on anthropometric, reproductive and metabolic traits in 893 genotyped European-ancestry PCOS cases (median age 28, IQR 25-32; median BMI 35.4, IQR 28.2-41.5) found two reproducible subtypes, a "reproductive" group at 21-23% of cases characterised by higher LH, and a "metabolic" group, each with subtype-specific genetic associations; the clusters replicated in an independent cohort of 263 cases ([PMID: 32574161](https://pubmed.ncbi.nlm.nih.gov/32574161/)). The GWAS Catalog records these as GCST010568, GCST010569 and GCST010570, carrying "Polycystic ovary syndrome (reproductive subtype)" with 5 associations, "(metabolic subtype)" with 1 and "(indeterminate subtype)" with 1, all in European samples.

A metabolic-versus-reproductive axis therefore exists within European ancestry alone, with its own replicated genetic associations. If metabolic-subtype patients are differentially represented between East Asian and European cohorts because of recruitment criteria, referral patterns or BMI distributions, an apparent ancestry-specific metabolic signature arises without any ancestry-specific mechanism. The seed paper compared populations without reporting subtype composition, so ancestry and subtype are confounded in its design. The same paper notes that "a recent meta-analysis of European ancestry PCOS cases found that the genetic architecture of PCOS defined by different diagnostic criteria was generally similar", which sets a benchmark the ancestry claim should meet. The competing model is itself not settled: a 2026 review cautions that the subtypes' "composition and stability vary across studies" ([PMID: 43080928](https://pubmed.ncbi.nlm.nih.gov/43080928/)).

### F5. BMI strata within one ancestry diverge as much as ancestries do

<i class="fa-chart-column"></i> This is the quantitative null model the seed hypothesis has to beat. Burns et al. 2024 performed a BMI-stratified PCOS GWAS entirely within European ancestry (254,588 women, 5,937 cases, 248,651 controls, 47% lean; accessions GCST90558301 and GCST90558302), motivated by the observation that "the clinical manifestations of PCOS are heterogeneous with notable differences between lean and obese women, implying a different pathophysiology manifesting in differential body mass index" ([PMID: 38408933](https://pubmed.ncbi.nlm.nih.gov/38408933/)). The lean stratum contributed 20 associations mapping to 31 genes, led by rs12000707 within DENND1A (P = 1.55e-12) and rs2228260 within XBP1 (P = 3.68e-08); the overweight and obese stratum contributed 18 associations mapping to 25 genes.

Only 3 genes and 4 of 33 cytobands are shared between the two strata. The within-ancestry lean versus overweight Jaccard index is **0.057**. The cross-ancestry East Asian versus European Jaccard index, computed on the same catalogue with the same pipeline, is **0.055**.

Splitting one ancestry by BMI produces the same magnitude of apparent gene-set divergence as splitting by ancestry. The divergence is a generic consequence of partitioning a polygenic trait into two underpowered subgroups. The BMI result also inverts the seed's logic at the gene level: all four immune-annotated genes in the European set (IRF1, CARINH, GSDMA, XBP1) fall in the lean stratum, and the overweight stratum contributes zero immune-annotated genes. Since East Asian PCOS cohorts are the leanest ([PMID: 39845478](https://pubmed.ncbi.nlm.nih.gov/39845478/)), an ancestry-blind BMI-stratification model predicts East Asians to carry the inflammatory signature, the opposite of the seed hypothesis.

{{figure:plot_4.png|caption=Within-European BMI-stratum gene-set divergence (Jaccard 0.057) matches cross-ancestry divergence (Jaccard 0.055). All four immune-annotated European genes (IRF1, CARINH, GSDMA, XBP1) sit in the lean stratum; the overweight stratum contributes none.}}

### F6. The largest European PCOS meta-analysis reports metabolic genetic correlations

<i class="fa-circle-xmark"></i> Day et al. 2018 meta-analysed 10,074 PCOS cases and 103,164 controls of European ancestry. "Linkage disequilibrium score regression analysis revealed genetic correlations with obesity, fasting insulin, type 2 diabetes, lipid levels and coronary artery disease", and "identified variants were associated with hyperandrogenism, gonadotropin regulation and testosterone levels in affected women" ([PMID: 30566500](https://pubmed.ncbi.nlm.nih.gov/30566500/)). The study identified 3 novel loci near PLGRKT, ZBTB16 and MAPRE1, replicated 11 of 16 previously reported loci that "have been identified in Chinese and European subjects", and found genetic architecture similar across diagnostic criteria at 13 loci.

European PCOS is metabolically correlated at the genome-wide level, which is the opposite of the seed's characterisation. Tracing the provenance of every immune-annotated gene in the European PCOS gene set (18 associations, 6 papers) shows the apparent European immune signature decomposes into three artifacts plus one real locus.

| Gene | Locus | Apparent evidence | What it actually is |
|---|---|---|---|
| CHEK2, MSH6 | 22q12.1 | rs17879961 p = 3e-20, rs182075939 p = 2e-16 | DNA damage response genes arising from Finnish and Estonian biobank founder variants ([PMID: 34791234](https://pubmed.ncbi.nlm.nih.gov/34791234/), [PMID: 40069456](https://pubmed.ncbi.nlm.nih.gov/40069456/)) |
| CD274 | 9p24.1 | Immune checkpoint gene | Right-hand partner of the intergenic annotation "PLGRKT - CD274"; Day 2018 reports the locus as near PLGRKT |
| GSDMA | 17q21.1 | p = 4e-6 | Sub-genome-wide, confined to the lean stratum |
| **IRF1, CARINH** | **5q31.1** | Genome-wide significant | **A genuinely immune locus replicated across 4 European studies** ([PMID: 26416764](https://pubmed.ncbi.nlm.nih.gov/26416764/), [PMID: 30566500](https://pubmed.ncbi.nlm.nih.gov/30566500/), [PMID: 40069456](https://pubmed.ncbi.nlm.nih.gov/40069456/), [PMID: 38408933](https://pubmed.ncbi.nlm.nih.gov/38408933/)) |

IRF1 at 5q31.1 is the one element of the seed hypothesis's European arm that deserves curation as an independent pathophysiology node.

### F7. Reference-resource asymmetry gives an artifact route to the seed's result

<i class="fa-triangle-exclamation"></i> The GWAS Catalog v1.0.3.1 ancestry table (`gwas-catalog-download-ancestries-v1.0.3.1.tsv`, 55.7 MB, retrieved 2026-12-05) gives discovery-stage rows across all traits totalling 21,260,202,353 person-entries: European 91.35%, East Asian 3.60%, African American or Afro-Caribbean 1.82%, Hispanic or Latin American 0.82%, South Asian 0.26%. The European-to-East-Asian ratio is 25.4-fold overall and 9.8-fold within PCOS specifically.

The eQTL Catalogue resources repository `dataset_metadata_upcoming.tsv` (161 datasets, 8 studies, retrieved 2026-12-05) shows 64.0% of datasets are immune or blood-derived (62.7% sample-size weighted), 1.2% metabolic tissue, 0.0% reproductive tissue, with **0 ovary and 0 granulosa or theca datasets**.

<i class="fa-triangle-exclamation"></i> **Documented access failure.** The released bulk eQTL Catalogue metadata table `dataset_metadata.tsv` returned HTTP 404 on 2026-12-05, as did `dataset_metadata_v7.tsv`, `_v6.tsv`, `_curated.tsv` and `_bulk.tsv`. The eQTL Catalogue v2 REST API at `https://www.ebi.ac.uk/eqtl/api/v2/datasets/` returned HTTP 410 (deprecated). **Ancestry composition of eQTL reference panels is UNVERIFIED in this run**, and the tissue percentages above come from the upcoming single-cell table only, not the released bulk catalogue. No fallback to literature or model knowledge was substituted for this measurement.

Any framework that prioritizes genes by integrating regulatory genomics, chromatin interactions and QTLs inherits two biases that act in the same direction. European GWAS input is 25 times deeper, so European analyses nominate more genes and sample more of the pathway space, raising the chance of hitting large, well-annotated gene families such as immune and cytokine signalling. QTL reference panels are heavily weighted toward immune and blood cell types, so variant-to-gene mapping through QTLs preferentially returns immune genes in whichever population has the most QTL power. Together they predict the exact pattern the seed hypothesis reports without requiring ancestry-specific biology. This does not prove the seed result is an artifact. It establishes that a technical explanation is available and was not excluded.

The complete absence of ovary, granulosa and theca QTL datasets is a separate structural gap. The causal tissue of PCOS has no QTL reference panel in this resource, so variant-to-gene mapping for PCOS runs through surrogate tissues in every population.

{{figure:plot_3.png|caption=eQTL reference resources are tissue-biased toward immune and blood cell types (64.0% of inspectable datasets), with 1.2% metabolic tissue and zero ovary, granulosa or theca datasets. Any QTL-driven gene prioritization inherits this bias.}}

### F8. The transcriptomic resource base is inverted relative to GWAS

<i class="fa-database"></i> NCBI GEO DataSets was queried via eutils esearch on 2026-12-05 with the term `("polycystic ovary syndrome"[All Fields]) AND "Homo sapiens"[Organism] AND "gse"[Filter]`, returning 123 human series, of which 113 are transcriptomic (53 RNA-seq expression, 28 expression array, 17 non-coding RNA, remainder mixed). Contact country was retrieved for all 123 series with 0 retrieval failures.

| Region | Transcriptomic series | Granulosa or cumulus series |
|---|---|---|
| East Asian (China 51, Japan 6, South Korea 3, Taiwan 2) | 59 | 32 |
| Other Western or admixed (USA 24) | 25 | not separately tabulated |
| European (Denmark 7, UK 3, Ireland 3, Estonia 2, Poland 2, Spain 2, France 1) | 21 | 5 |
| South or West Asian | 4 | not separately tabulated |
| Unknown | 4 | not separately tabulated |

The East Asian to European ratio is 2.8-fold, two-sided binomial p = 2.53e-05 against a 50:50 null. For granulosa and cumulus series specifically the imbalance is 6.4-fold. Tissue mentions across the inventory: ovary or follicle 78, granulosa 34, endometrium 13, adipose 13, cumulus 12, blood or PBMC 12, muscle 4, placenta 3, liver 2.

The seed hypothesis's second evidence item states the population-specific phenotypes "were further supported by transcriptomic data from PCOS patient samples". The public transcriptomic resource base cannot easily support that claim in an ancestry-matched way. Only 5 European granulosa or cumulus series exist in GEO against 32 East Asian, so transcriptomic validation of a European ovarian inflammatory signature rests on a very thin base, and any pooled unstratified PCOS transcriptome is majority Chinese in origin. The transcriptomic ancestry imbalance runs opposite to the GWAS imbalance, so genetic and transcriptomic evidence for the two populations are drawn from different depths and a cross-layer concordance claim is confounded by which layer each population dominates.

A text contrast of study titles, summaries and designs gives no support in either direction. East Asian series mention inflammation in 7/59 (12%) and metabolism in 21/59 (36%); European series mention inflammation in 4/21 (19%) and metabolism in 9/21 (43%). The seed prediction that inflammation is higher in European gives OR = 1.75, one-sided Fisher p = 0.314; the prediction that metabolism is higher in East Asian gives OR = 0.74, p = 0.804, with the direction reversed. <i class="fa-triangle-exclamation"></i> This is an indirect proxy for research focus and not for biology, and is reported only as failing to provide independent support. The underlying claim in PMID 42365073 is best labelled unverified at the level of its transcriptomic support, pending disclosure of which accessions that paper used.

{{figure:plot_5.png|caption=Ancestry-matched PCOS transcriptomic validation is barely feasible for a European ovarian signature: 113 human transcriptomic GEO series split 59 East Asian to 21 European, and granulosa or cumulus series split 32 to 5.}}

{{figure:plot_6.png|caption=Inflammation versus metabolism focus in PCOS transcriptomic study descriptions does not track country of origin as the seed predicts. Inflammation OR 1.75 (p = 0.314); metabolism OR 0.74 (p = 0.804), with the direction reversed.}}

{{figure:plot_7.png|caption=The GEO PCOS transcriptomic inventory inverts the GWAS ancestry imbalance (two-sided binomial p = 2.53e-05), concentrates granulosa-tissue work in East Asian cohorts, and supports neither seed prediction.}}

### F9. The inflammasome arm is demonstrated in East Asian granulosa cells

<i class="fa-vial"></i> A PubMed search on 2026-12-05 for `PCOS granulosa cell inflammation NLRP3 inflammasome ovary` returned 10 records. The primary measurement of NLRP3 and caspase-1 in human granulosa cells from PCOS patients, showing significantly higher expression than control granulosa cells, used patient material from a Chinese centre ([PMID: 37815748](https://pubmed.ncbi.nlm.nih.gov/37815748/)). The surrounding primary literature on granulosa-cell pyroptosis and inflammasome activation in PCOS is dominated by Chinese research groups: the KLF5/TXNIP-NLRP3 axis ([PMID: 41269501](https://pubmed.ncbi.nlm.nih.gov/41269501/)), nicotinamide mononucleotide suppression of NLRP3-mediated pyroptosis ([PMID: 41742258](https://pubmed.ncbi.nlm.nih.gov/41742258/)), luteolin acting through AR/STAT3/NLRP3 ([PMID: 41580826](https://pubmed.ncbi.nlm.nih.gov/41580826/)), C-phycocyanin through NRF2/NLRP3/GSDMD ([PMID: 40412127](https://pubmed.ncbi.nlm.nih.gov/40412127/)), salidroside through AKT/NF-kB/NLRP3-HAS2 ([PMID: 41948383](https://pubmed.ncbi.nlm.nih.gov/41948383/)) and FoxO1 inhibition through TLR4/NF-kB/NLRP3 ([PMID: 38189995](https://pubmed.ncbi.nlm.nih.gov/38189995/)), with review-level orientation in [PMID: 39026050](https://pubmed.ncbi.nlm.nih.gov/39026050/), [PMID: 38054794](https://pubmed.ncbi.nlm.nih.gov/38054794/) and [PMID: 41928328](https://pubmed.ncbi.nlm.nih.gov/41928328/). **No primary study in this set reports NLRP3 inflammasome activation in granulosa cells from a European PCOS cohort.**

This is a provenance inversion and not a demonstration that Europeans lack inflammasome activation, because no ancestry-matched comparison has been run. The asymmetry reflects where the granulosa-cell work is done, and matches the GEO inventory exactly (32 East Asian versus 5 European granulosa or cumulus series). One review attributes inflammasome involvement in PCOS to overweight status ([PMID: 38054794](https://pubmed.ncbi.nlm.nih.gov/38054794/)), a BMI axis rather than an ancestry axis, concordant with the F5 null model. Taken with the obesity-independent CRP elevation in F3 and the absent FDR-significant immune enrichment difference in F2, the inflammatory arm of PCOS is a shared disease feature modulated by adiposity. The seed hypothesis's assignment of the inflammatory signature to European PCOS is contradicted by the tissue-level evidence available.

### F10. The therapeutic-response clause has no evidence base

<i class="fa-pills"></i> Three ancestry-targeted PubMed queries run on 2026-12-05 each returned 0 records.

| Query | Records |
|---|---|
| `metformin response polycystic ovary syndrome ethnicity ancestry differential treatment outcome` | 0 |
| `polycystic ovary syndrome metformin treatment response ethnic differences` | 0 |
| `PCOS metformin letrozole ovulation induction randomized trial ethnicity subgroup` | 0 |
| **Positive control:** `polycystic ovary syndrome metformin clinical response predictors` | **7** |

The positive control establishes that the nulls are a property of the literature and not a tool artifact. Across those 7 studies (1,320 pooled participants) the predictors used are adiposity or BMI in 5/7, insulin or glucose measures in 4/7, androgen or LH in 4/7, lipids in 2/7, and ancestry or ethnicity in **0/7** (binomial p = 0.0078 against a 50% null).

| Study | n | Predictors used |
|---|---|---|
| [PMID: 43099234](https://pubmed.ncbi.nlm.nih.gov/43099234/) | 541 (44.4% responders) | Age 21-24, BMI 25-29.9, miscarriage history, fasting glucose > 100 mg/dL, prolactin < 30 ng/mL, AST >= 30 IU/L; model AUC 0.943 |
| [PMID: 20716558](https://pubmed.ncbi.nlm.nih.gov/20716558/) | 418 (PPCOS trial) | Baseline physical characteristics by recursive partitioning, left ovarian volume, insulin, waist-to-hip ratio, SHBG |
| [PMID: 34983571](https://pubmed.ncbi.nlm.nih.gov/34983571/) | 108 | Hyperandrogenism, menstrual imbalance, baseline testosterone |
| [PMID: 21605000](https://pubmed.ncbi.nlm.nih.gov/21605000/) | 97 | FABP4, BMI-SDS, HOMA-IR |
| [PMID: 18440534](https://pubmed.ncbi.nlm.nih.gov/18440534/) | 80 | Low BMI with insulin resistance favours metformin; higher androgens favour clomiphene |
| [PMID: 21530060](https://pubmed.ncbi.nlm.nih.gov/21530060/) | 53 | High basal LH, low HDL-C |
| [PMID: 10634377](https://pubmed.ncbi.nlm.nih.gov/10634377/) | 23 | Clamp-measured insulin sensitivity, plasma insulin, androstenedione, menstrual history |

Separately, the sole seed citation [PMID: 42365073](https://pubmed.ncbi.nlm.nih.gov/42365073/) was verified to resolve in PubMed on 2026-12-05. Its abstract confirms both seed snippets verbatim and contains no claim about differential therapeutic responsiveness by ancestry and no drug-response data. The seed hypothesis's closing sentence is an extrapolation added at the curation step. [PMID: 18440534](https://pubmed.ncbi.nlm.nih.gov/18440534/) is the sharpest counterpoint: lean insulin-resistant women respond to metformin and hyperandrogenic women respond to clomiphene, a split that cuts across ancestry rather than along it. The absence here is a documented negative with database, queries, filters, date and a positive control, so it meets the standard for claiming absence rather than non-verification.

{{figure:plot_8.png|caption=Metformin-response predictors across 7 PCOS studies (1,320 pooled participants): adiposity 5/7, insulin or glucose 4/7, androgen or LH 4/7, ancestry 0/7 (binomial p = 0.0078). Three targeted ancestry queries returned 0 records against a positive control returning 7.}}

### F11. The strongest surviving support is two single loci

<i class="fa-circle-check"></i> Stating the case for the hypothesis fairly, there is one locus on each side that fits the seed's assignment. Classification of the 128 core PCOS risk associations gives 8 shared cytobands, 9 East Asian-private and 45 European-private.

The 9 East Asian-private loci are 12q14.3 (HMGA2), 16p13.3 (SOX8, SSTR5), 17q11.2 (ASIC2), **19p13.2 (INSR)**, 20p11.21 (CYB5AP4, SSTR4), 20q13.2 (RNU7-14P, SUMO1P1), 4p12 (GABRB1), 4q35.2 (LINC01060) and 8q24.23 (LINC02055). Of these, 19p13.2 INSR is a direct insulin receptor signalling gene and is the single locus in the whole analysis that supports the seed's East Asian metabolic arm at the level of gene identity. On the European side, F6 leaves IRF1/CARINH at 5q31.1 as the only genuinely immune, multiply replicated European-private locus.

That is 1 of 9 and 1 of 45, a rate indistinguishable from what nearest-gene annotation of any two unequal gene sets would produce, and neither survives the pathway-level FDR test in F2. The shared set by contrast (LHCGR/FSHR, THADA, AOPEP, DENND1A, YAP1, RAB5B/SUOX, TOX3, IKZF3/GSDMA) is gonadotropin, steroidogenic and developmental. The full table is in `derived/locus_classification.tsv` of the artifact bundle.

<i class="fa-triangle-exclamation"></i> Two curation errors are separable from the underlying science. The KB entry drops the source abstract's own "both shared and population-specific functions" qualifier, which matters because the shared component is the larger and better replicated one (8 of 17 East Asian loci, 33.8-fold above chance). The KB entry adds a therapeutic-responsiveness claim the source does not make and no evidence supports. The seed paper itself is a 2026 computational study by two authors with no independent replication found.

### F12. Synthesis scorecard

<i class="fa-table"></i> Decomposing the seed hypothesis into ten separately testable predictions and attaching the result obtained for each.

| # | Prediction | Verdict | Evidence |
|---|---|---|---|
| 1 | PCOS loci are largely population-specific | <i class="fa-circle-xmark"></i> CONTRADICTED | 8/17 East Asian cytobands shared, 33.8x above chance, p = 1.80e-11, OR 74.0, under a 9.8x European power advantage |
| 2 | East Asian loci enrich metabolic pathways | <i class="fa-circle-xmark"></i> NOT REPRODUCED | OR 1.47, p = 0.211; 0 metabolic terms survive FDR |
| 3 | European loci enrich immune pathways | <i class="fa-circle-xmark"></i> NOT REPRODUCED | OR 1.58, p = 0.139; 0 immune terms survive FDR |
| 4 | Europeans carry the inflammatory clinical phenotype | <i class="fa-circle-xmark"></i> CONTRADICTED | CRP SMD 1.80 in non-obese versus 1.26 overall; CRP +96% obesity-independent; East Asians are the leanest group |
| 5 | Inflammasome activation is a European feature | <i class="fa-circle-xmark"></i> CONTRADICTED | NLRP3 and caspase-1 elevated in Chinese PCOS granulosa cells; no European primary study found |
| 6 | Transcriptomic data support the split | <i class="fa-circle-xmark"></i> NOT REPRODUCED | Inflammation OR 1.75 p = 0.314; metabolism OR 0.74 p = 0.804, direction reversed |
| 7 | Ancestry is the organising axis of heterogeneity | <i class="fa-scale-balanced"></i> COMPETING AXIS OF EQUAL SIZE | Within-European BMI Jaccard 0.057 equals cross-ancestry 0.055 |
| 8 | Differences drive therapeutic responsiveness | <i class="fa-circle-question"></i> NO EVIDENCE FOUND | 0/7 studies use ancestry, p = 0.0078; three targeted queries 0 records against a control returning 7 |
| 9 | An East Asian metabolic locus exists | <i class="fa-circle-check"></i> PARTIAL SUPPORT | INSR at 19p13.2, East Asian-private |
| 10 | A European immune locus exists | <i class="fa-circle-check"></i> PARTIAL SUPPORT | IRF1/CARINH at 5q31.1, European-private, 4-study replicated |

Distribution: 3 contradicted, 3 not reproduced, 1 competing axis of equal size, 1 no evidence found, 2 partial support.

<i class="fa-triangle-exclamation"></i> The decomposition into ten predictions and the verdict labels are judgement, not a validated instrument. The numeric score shown in the figure is a display device for the figure, has no statistical meaning, and should not be quoted as a measurement.

{{figure:plot_9.png|caption=Ten testable predictions of the seed hypothesis scored against all evidence gathered: 3 contradicted, 3 not reproduced, 1 with a competing axis of equal size, 1 with no evidence base, 2 with single-locus support. The decomposition and labels are judgement, not a validated instrument.}}

---

## Data and tool use

### Sources

| Source | Accession or URI | Version or snapshot | Retrieved | Access status | Query, filters, comparison | Resolved and relevant |
|---|---|---|---|---|---|---|
| GWAS Catalog associations | `gwas-catalog-associations_ontology-annotated-full.zip`, EBI FTP over HTTPS | v1.0.3.1 | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | Filtered to core PCOS risk traits, discovery-stage ancestry labels, REGION cytoband and MAPPED_GENE fields; 128 associations, 18 studies, 14 papers | Yes |
| GWAS Catalog ancestries | `gwas-catalog-download-ancestries-v1.0.3.1.tsv` (55.7 MB) | v1.0.3.1 | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | Discovery-stage rows across all traits; 21,260,202,353 person-entries by broad ancestry | Yes |
| Enrichr | `https://maayanlab.cloud/Enrichr/`, userListIds 143129602 (East Asian), 143129603 (European) | Libraries as dated in library names | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | KEGG_2021_Human, GO_Biological_Process_2023, Reactome_2022, WikiPathway_2023_Human, MSigDB_Hallmark_2020; 25 versus 85 input genes | Yes |
| NCBI GEO DataSets | eutils `esearch` and `esummary` on `db=gds`, then `acc.cgi?targ=self&form=text&view=brief` | Live | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | `("polycystic ovary syndrome"[All Fields]) AND "Homo sapiens"[Organism] AND "gse"[Filter]`; 123 series, 113 transcriptomic, 0 retrieval failures | Yes |
| eQTL Catalogue resources | `dataset_metadata_upcoming.tsv`, GitHub resources repo | Upcoming single-cell table | 2026-12-05 | <i class="fa-scale-balanced"></i> Partial | 161 datasets, 8 studies; tissue classification by cell type | Yes for tissue, no for ancestry |
| eQTL Catalogue released bulk metadata | `dataset_metadata.tsv` plus 4 suffix variants | not applicable | 2026-12-05 | <i class="fa-circle-xmark"></i> Failed, HTTP 404 five times | Attempted `_v7`, `_v6`, `_curated`, `_bulk` | Did not resolve |
| eQTL Catalogue v2 REST API | `https://www.ebi.ac.uk/eqtl/api/v2/datasets/` | v2 | 2026-12-05 | <i class="fa-circle-xmark"></i> Failed, HTTP 410 deprecated | not applicable | Did not resolve |
| GWAS Catalog summary-statistics API | legacy REST and v2 paths | not applicable | 2026-12-05 | <i class="fa-circle-xmark"></i> Failed, HTTP 410, 404 and 500 | Fallback to FTP release files, documented | Did not resolve |
| PubMed | `search_pubmed` tool | Live | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | 40 papers reviewed; queries logged in `logs/pubmed_search_log.json` | Yes |
| Seed citation | PMID 42365073 | not applicable | 2026-12-05 | <i class="fa-circle-check"></i> Verified | Query `Gene prioritization across ancestries polycystic ovary syndrome molecular pathophysiology therapeutic` returned exactly 1 record; both snippets confirmed verbatim | Yes |

### Negative searches

| Database | Query | Filters | Date | Result | Control |
|---|---|---|---|---|---|
| PubMed | `metformin response polycystic ovary syndrome ethnicity ancestry differential treatment outcome` | none | 2026-12-05 | 0 records | control below returned 7 |
| PubMed | `polycystic ovary syndrome metformin treatment response ethnic differences` | none | 2026-12-05 | 0 records | as above |
| PubMed | `PCOS metformin letrozole ovulation induction randomized trial ethnicity subgroup` | none | 2026-12-05 | 0 records | as above |
| PubMed (positive control) | `polycystic ovary syndrome metformin clinical response predictors` | none | 2026-12-05 | 7 records | establishes the nulls are not a tool artifact |
| PubMed | `PCOS granulosa cell inflammation NLRP3 inflammasome ovary` | none | 2026-12-05 | 10 records, 0 reporting a European PCOS granulosa cohort | the search returned usable results, so the European absence is a checked absence within this query |

All search logs are saved in the artifact bundle at `logs/pubmed_search_log.json`.

### Analyses

| ID | Input | Method | Output | Outcome |
|---|---|---|---|---|
| a01 | GWAS Catalog v1.0.3.1 associations | Cytoband locus overlap; hypergeometric and Fisher exact against a 3,809-cytoband universe; gene-level Jaccard | `derived/locus_overlap_stats.json`, `derived/locus_classification.tsv`, `derived/pcos_genes_by_ancestry.json`, `figures/fig01` | <i class="fa-circle-check"></i> Succeeded |
| a02 | 25 East Asian and 85 European mapped genes | Enrichr over-representation across 5 libraries; class counting; one-sided Fisher; Benjamini-Hochberg FDR | `derived/pathway_contrast_stats.json`, `figures/fig02` | <i class="fa-circle-check"></i> Succeeded |
| a03 | GWAS Catalog ancestries table; eQTL Catalogue upcoming metadata | Ancestry share computation; eQTL dataset tissue classification | `derived/ancestry_bias_stats.json`, `derived/eqtl_tissue_bias.json`, `derived/eqtl_dataset_metadata.tsv`, `figures/fig03` | <i class="fa-scale-balanced"></i> Partial. eQTL ancestry composition UNVERIFIED after 5 HTTP 404s and 1 HTTP 410 |
| a04 | GCST90558301 and GCST90558302 versus the East Asian and European PCOS gene sets | Jaccard index comparison; immune-gene stratum assignment | `derived/bmi_stratum_vs_ancestry.json`, `figures/fig04` | <i class="fa-circle-check"></i> Succeeded |
| a05 | NCBI GEO esearch and acc.cgi metadata | Series inventory by assay type, contact country and tissue mention; two-sided exact binomial | `derived/geo_inventory_stats.json`, `derived/geo_search_term.txt`, `derived/geo_pcos_expr_annotated.tsv`, `figures/fig05` | <i class="fa-circle-check"></i> Succeeded |
| a06 | GEO study titles, summaries and designs | Keyword text contrast for inflammation and metabolism; one-sided Fisher | `derived/geo_text_contrast.json`, `figures/fig06` | <i class="fa-circle-check"></i> Succeeded. Proxies research focus, not biology |
| a07 | a03 and a05 outputs | Figure composition for the resource inversion | `figures/fig07` | <i class="fa-circle-check"></i> Succeeded |
| a08 | 7 PubMed metformin-response studies; all run files | Predictor tabulation; exact binomial; adler32 checksums of all 37 bundle files | `derived/metformin_response_predictors.tsv`, `logs/checksums_adler32.tsv`, `figures/fig08` | <i class="fa-circle-check"></i> Succeeded |
| a09 | a01 to a07 outputs plus literature | Decomposition into 10 predictions; verdict assignment | `derived/seed_prediction_scorecard.tsv`, `figures/fig09` | <i class="fa-circle-check"></i> Succeeded. Labels are judgement, not a validated instrument |
| Rerun of the seed pipeline | PMID 42365073 supplementary files | not performed | none | <i class="fa-circle-xmark"></i> **SKIPPED.** Input accessions and gene lists are not disclosed in the abstract and no supplementary files were retrieved. This is the decisive test and it was not performed |
| Summary-statistics reanalysis | GWAS Catalog summary statistics | not performed | none | <i class="fa-circle-xmark"></i> **SKIPPED.** Blocked by HTTP 410 on the summary-statistics API. The fallback to release association files is documented; the limitation is that per-variant effect sizes beyond those in the release files were unavailable |

### Environment and reproducibility

The Python executor provides pandas, numpy, scipy 1.16.3, matplotlib, seaborn, statsmodels and sklearn. Package versions are recorded in `logs/environment.json`. No random seeds were material to any analysis, because all tests are deterministic exact or asymptotic statistics.

Checksums use **adler32**, implemented with numpy, because `hashlib` is blocked in the executor whitelist. The algorithm is labelled honestly in the manifest and is verifiable host-side with `zlib.adler32`. All 37 bundle files checksum-match.

`code/replay_verify.py` recomputes 10 published statistics from the stored derived tables using only python3 and scipy, and exits 0 on full match. <i class="fa-lightbulb"></i> **The replay check caught a real error on its first run.** `geo_inventory_stats.json` stored a one-sided binomial p (1.2645551e-05) under the generic key `binom_p`, while the replay recomputed the two-sided value (2.5291103e-05), exactly 2x. The fix added explicit `binom_p_one_sided_greater` and `binom_p_two_sided` keys plus a note, updated the replay script to check both, and quoted the two-sided value throughout this report. The catch is recorded in the manifest under `replay_verification.finding_from_replay` rather than silently corrected. The second run passes 10/10.

Bundle status flags: `overall: succeeded_with_documented_failures`, `fallback_used: true`, with a four-part fallback description, an `unverified_claims` register and a `not_produced` register. The bundle holds 37 files: 10 code files, 15 derived tables and JSON stat files, 3 logs and 9 figures. No raw downloads, patient-level data, credentials or signed URLs are bundled; the GWAS Catalog and GEO inputs are recorded by stable identifier and version instead.

---

## Mechanistic model and interpretation

The chain the seed hypothesis implies, with the strength of each link marked.

```dot
digraph seed_chain {
  rankdir=TB;
  "Ancestry-differentiated\nallele frequencies" -> "Population-specific\nregulatory variants";
  "Population-specific\nregulatory variants" -> "Divergent gene\nprioritization\n(QTL + PPI)";
  "Divergent gene\nprioritization\n(QTL + PPI)" -> "East Asian:\nINSR, GLUT4,\nmetabolic syndrome";
  "Divergent gene\nprioritization\n(QTL + PPI)" -> "European:\nNF-kB, IL/cytokine,\ninflammasome";
  "East Asian:\nINSR, GLUT4,\nmetabolic syndrome" -> "Divergent tissue\nphenotype" [style=dashed];
  "European:\nNF-kB, IL/cytokine,\ninflammasome" -> "Divergent tissue\nphenotype" [style=dashed];
  "Divergent tissue\nphenotype" -> "Divergent clinical\nphenotype" [style=dashed];
  "Divergent clinical\nphenotype" -> "Differential drug\nresponse by ancestry" [style=dashed];
}
```

**Link 1, allele frequency to population-specific regulatory variants.** Strong and uncontroversial. Allele frequencies differ between East Asian and European populations, and some PCOS-associated variants are population-private. INSR at 19p13.2 and IRF1/CARINH at 5q31.1 are the two concrete instances recovered here.

**Link 2, population-specific variants to divergent gene prioritization.** Inferred and confounded. The prioritization step depends on QTL and chromatin reference panels whose tissue composition is 64.0% immune or blood with 0 ovary datasets, and whose ancestry composition could not be verified (HTTP 404 five times, HTTP 410 once). The step that converts variants into genes is the step most exposed to reference bias, and it is the step the seed pipeline performs.

**Link 3, divergent gene sets to divergent pathway enrichment.** Does not reproduce with an independent gene-assignment method. OR 1.47 and 1.58, p = 0.211 and 0.139, with 0 terms of either class surviving FDR. The axis that does survive FDR is gonadotropin and steroidogenic signalling in East Asians and Hippo signalling in Europeans.

**Link 4, divergent pathways to divergent tissue phenotype.** Missing causal step, and inverted where evidence exists. The ovarian inflammasome is demonstrated in Chinese granulosa cells with no European primary study found, and the inspectable European granulosa resource base is 5 GEO series.

**Link 5, divergent tissue phenotype to divergent clinical phenotype.** Contradicted in direction. East Asians are the least adipose and least hirsute group, and CRP elevation is obesity-independent and largest in non-obese women.

**Link 6, clinical phenotype to differential drug response.** No evidence found. 0 of 7 response-predictor studies use ancestry; three targeted queries returned 0 records against a control returning 7. The cited source makes no therapeutic claim.

The model that fits the same observations with fewer assumptions puts one shared architecture upstream and two within-population modifiers in the middle.

```dot
digraph alt_model {
  rankdir=LR;
  "Shared trans-ancestral\narchitecture\n(LHCGR, FSHR, DENND1A,\nTHADA, YAP1, TOX3)" -> "Gonadotropin and\nsteroidogenic\ndysregulation";
  "Gonadotropin and\nsteroidogenic\ndysregulation" -> "Hyperandrogenism";
  "Hyperandrogenism" -> "Granulosa cell\nNLRP3 pyroptosis";
  "Adiposity" -> "Granulosa cell\nNLRP3 pyroptosis";
  "Adiposity" -> "Insulin resistance";
  "Insulin resistance" -> "Hyperandrogenism";
  "Granulosa cell\nNLRP3 pyroptosis" -> "Follicular arrest";
  "Hyperandrogenism" -> "Follicular arrest";
  "Follicular arrest" -> "PCOS phenotype";
  "Insulin resistance" -> "PCOS phenotype";
  "Shared trans-ancestral\narchitecture\n(LHCGR, FSHR, DENND1A,\nTHADA, YAP1, TOX3)" -> "Reproductive vs\nmetabolic subtype" [style=dashed];
  "Adiposity" -> "Reproductive vs\nmetabolic subtype";
  "Reproductive vs\nmetabolic subtype" -> "PCOS phenotype";
  "Discovery power\n(EUR 25.4x EAS)" -> "Apparent ancestry\npathway difference" [style=dashed];
  "eQTL tissue bias\n(64% immune, 0 ovary)" -> "Apparent ancestry\npathway difference" [style=dashed];
}
```

---

## Evidence base

The 40 papers reviewed sort into six groups by the role they play.

**Trans-ancestral sharing.** [PMID: 22547425](https://pubmed.ncbi.nlm.nih.gov/22547425/) replicates the Han Chinese 9q33.3 DENND1A variants in European samples, and [PMID: 26938199](https://pubmed.ncbi.nlm.nih.gov/26938199/) replicates a European FSHB-region variant in Han Chinese women at P = 2.76e-03. [PMID: 27238626](https://pubmed.ncbi.nlm.nih.gov/27238626/) states the sharing in evolutionary terms, at review level. [PMID: 33664499](https://pubmed.ncbi.nlm.nih.gov/33664499/) notes that the 19 known PCOS risk loci were "primarily identified in women of Han Chinese or European ancestry" and colocalizes 7 effector genes including ERBB3, IKZF4, RPS26 and SUOX, several of which sit in the shared 12q13.2 locus recovered here. These challenge the premise that PCOS loci are largely population-specific.

**European genetic architecture.** [PMID: 30566500](https://pubmed.ncbi.nlm.nih.gov/30566500/) is the largest European PCOS meta-analysis and the strongest single piece of evidence against the European-equals-inflammatory arm, because its LD score regression correlations are with obesity, fasting insulin, type 2 diabetes, lipids and coronary artery disease. [PMID: 38408933](https://pubmed.ncbi.nlm.nih.gov/38408933/) supplies the BMI-stratified null model and the lean-stratum locus identities.

**Within-ancestry heterogeneity.** [PMID: 32574161](https://pubmed.ncbi.nlm.nih.gov/32574161/) establishes reproducible reproductive and metabolic subtypes inside one European cohort with their own genetic associations, which is the most direct competing model. [PMID: 43080928](https://pubmed.ncbi.nlm.nih.gov/43080928/) limits confidence in that competing model by noting that subtype composition and stability vary across studies.

**Clinical phenotype across populations.** [PMID: 39845478](https://pubmed.ncbi.nlm.nih.gov/39845478/) places East Asians as the least adipose and least hirsute group and the heaviest metabolic burden in Hispanic and African American populations. [PMID: 28400308](https://pubmed.ncbi.nlm.nih.gov/28400308/) compares metabolic syndrome prevalence across 1,089 PCOS women in five countries and finds the age- and BMI-adjusted prevalence highest in Indian (OR 6.53, 95% CI 3.47 to 12.30) and Norwegian women (OR 2.16, 95% CI 1.17 to 3.98). [PMID: 28104402](https://pubmed.ncbi.nlm.nih.gov/28104402/) reports Hispanic women with the most severe phenotype on both hyperandrogenism and metabolic criteria among 702 US PCOS women. [PMID: 32961557](https://pubmed.ncbi.nlm.nih.gov/32961557/) finds median BMI higher in African American than White or Hispanic PCOS patients in electronic health records. [PMID: 23934697](https://pubmed.ncbi.nlm.nih.gov/23934697/), [PMID: 36702345](https://pubmed.ncbi.nlm.nih.gov/36702345/), [PMID: 36183993](https://pubmed.ncbi.nlm.nih.gov/36183993/), [PMID: 20207341](https://pubmed.ncbi.nlm.nih.gov/20207341/), [PMID: 18181080](https://pubmed.ncbi.nlm.nih.gov/18181080/) and [PMID: 12202405](https://pubmed.ncbi.nlm.nih.gov/12202405/) give review-level orientation on ethnic variation in PCOS presentation. None of these places the metabolic burden preferentially on East Asians.

**Inflammation in PCOS.** [PMID: 33800490](https://pubmed.ncbi.nlm.nih.gov/33800490/) and [PMID: 21168133](https://pubmed.ncbi.nlm.nih.gov/21168133/) both show CRP elevated in PCOS independent of obesity across pooled international cohorts. [PMID: 40385768](https://pubmed.ncbi.nlm.nih.gov/40385768/) adds IL-6 at pooled mean difference 0.72 (95% CI 0.47 to 0.98, p < 0.0001) across 689 participants from Taiwan, Russia, Spain and Turkey, which is a cross-national rather than European signal. [PMID: 30595838](https://pubmed.ncbi.nlm.nih.gov/30595838/) shows oral contraceptives raise CRP in PCOS patients, a treatment-induced modifier of the inflammatory marker that any ancestry comparison would need to control. These papers challenge the assignment of inflammation to European PCOS specifically.

**Ovarian inflammasome mechanism.** [PMID: 37815748](https://pubmed.ncbi.nlm.nih.gov/37815748/) is the primary human granulosa-cell measurement and comes from a Chinese cohort. [PMID: 41269501](https://pubmed.ncbi.nlm.nih.gov/41269501/), [PMID: 41742258](https://pubmed.ncbi.nlm.nih.gov/41742258/), [PMID: 41580826](https://pubmed.ncbi.nlm.nih.gov/41580826/), [PMID: 40412127](https://pubmed.ncbi.nlm.nih.gov/40412127/), [PMID: 41948383](https://pubmed.ncbi.nlm.nih.gov/41948383/) and [PMID: 38189995](https://pubmed.ncbi.nlm.nih.gov/38189995/) work the same axis in rodent and KGN models, all from Chinese groups. [PMID: 39026050](https://pubmed.ncbi.nlm.nih.gov/39026050/), [PMID: 38054794](https://pubmed.ncbi.nlm.nih.gov/38054794/) and [PMID: 41928328](https://pubmed.ncbi.nlm.nih.gov/41928328/) review the field, with [PMID: 38054794](https://pubmed.ncbi.nlm.nih.gov/38054794/) attributing inflammasome involvement to overweight status. This group supplies the provenance inversion in F9.

**Treatment response.** The seven studies tabulated in F10 ([PMID: 43099234](https://pubmed.ncbi.nlm.nih.gov/43099234/), [PMID: 20716558](https://pubmed.ncbi.nlm.nih.gov/20716558/), [PMID: 34983571](https://pubmed.ncbi.nlm.nih.gov/34983571/), [PMID: 21605000](https://pubmed.ncbi.nlm.nih.gov/21605000/), [PMID: 18440534](https://pubmed.ncbi.nlm.nih.gov/18440534/), [PMID: 21530060](https://pubmed.ncbi.nlm.nih.gov/21530060/), [PMID: 10634377](https://pubmed.ncbi.nlm.nih.gov/10634377/)) use adiposity, insulin sensitivity and androgen or LH status, and none uses ancestry. They refute the therapeutic clause by supplying what the field actually stratifies on.

---

## Limitations and knowledge gaps

### Limitations

1. <i class="fa-triangle-exclamation"></i> **The seed pipeline was never rerun.** Everything here tests the seed's conclusion against independent data, not its internal logic. Failure to reproduce constrains the robustness of the claim to gene-assignment method rather than refuting the underlying biology.
2. GWAS Catalog nearest-gene and mapped-gene annotation is substantially cruder than the seed's regulatory-genomics, chromatin-interaction, QTL and protein-network framework. The CD274 and GSDMA cases in F6 are concrete instances of what that crudeness produces.
3. Cytoband-level locus units are coarse. Two independent signals within one cytoband count as one shared locus, which inflates the sharing statistic; true sharing across a cytoband boundary is missed.
4. Discovery-power asymmetry was quantified but not corrected. The 47% East Asian locus-sharing rate is a lower bound.
5. eQTL reference-panel ancestry composition is **unverified**, not absent, after five HTTP 404s and one HTTP 410 on 2026-12-05. The tissue percentages come from the upcoming single-cell table only.
6. The GEO text contrast proxies research focus and not biology. It is reported only as failing to provide independent support.
7. Contact country in GEO is an imperfect proxy for cohort ancestry. A study contact in Denmark can recruit a non-European cohort and the reverse.
8. Several clinical claims rest on review-level sources ([PMID: 39845478](https://pubmed.ncbi.nlm.nih.gov/39845478/), [PMID: 38054794](https://pubmed.ncbi.nlm.nih.gov/38054794/), [PMID: 43080928](https://pubmed.ncbi.nlm.nih.gov/43080928/)), labelled as such. The two CRP meta-analyses are primary pooled analyses.
9. The ten-prediction decomposition in F12 and its verdict labels are judgement. The numeric score in the figure is a display device with no statistical meaning.
10. No South Asian, African, Hispanic or admixed population was examined, because the GWAS Catalog holds 0.26%, 1.82% and 0.82% of discovery person-entries for South Asian, African American or Afro-Caribbean, and Hispanic or Latin American. Conclusions here are restricted to the East Asian versus European axis the seed hypothesis names.

### Knowledge gaps

**G1. The seed pipeline was never rerun.** Scope: the entire assessment. Why it matters: this report tests the seed's conclusion, not its internal logic. What was checked: the abstract of PMID 42365073 was retrieved on 2026-12-05 and both snippets verified; input accessions and gene lists are not disclosed there and no supplementary files were retrieved. Resolution: obtain the authors' prioritized gene lists and QTL reference specification, then rerun with European loci downsampled to East Asian power.

**G2. eQTL reference-panel ancestry composition is unverified.** Scope: the artifact route to the seed's result. Why it matters: if European QTL panels are deeper as well as immune-weighted, the confound compounds. What was checked: `dataset_metadata.tsv` and four suffix variants returned HTTP 404 on 2026-12-05; the v2 REST API at `https://www.ebi.ac.uk/eqtl/api/v2/datasets/` returned HTTP 410. **Labelled unverified, not absent.** Resolution: a working release-file endpoint or direct correspondence with the eQTL Catalogue maintainers.

**G3. No ovary, granulosa or theca QTL reference panel exists.** Scope: variant-to-gene mapping for PCOS in every population. What was checked: 0 of 161 datasets in `dataset_metadata_upcoming.tsv`, retrieved 2026-12-05. Resolution: a granulosa and theca eQTL panel from follicular aspirates, which would also resolve G4.

**G4. No ancestry-matched granulosa-cell inflammasome comparison exists.** Scope: link 4 of the causal chain. What was checked: the PubMed query `PCOS granulosa cell inflammation NLRP3 inflammasome ovary` on 2026-12-05 returned 10 records, 0 with a European PCOS granulosa cohort; GEO holds 5 European against 32 East Asian granulosa or cumulus series. Resolution: NLRP3, caspase-1, GSDMD and IL-1beta quantified in granulosa cells from BMI-matched European and East Asian PCOS patients in one assay run.

**G5. Subtype composition of the compared cohorts is unknown.** Scope: the ancestry-versus-subtype confound. Why it matters: Dapas reproductive and metabolic subtypes exist within European ancestry with their own genetic associations, so differential subtype representation produces an apparent ancestry effect. What was checked: the seed abstract reports no subtype composition. Resolution: reclassify both ancestry cohorts into reproductive and metabolic subtypes before comparing pathways.

**G6. BMI distributions of the compared cohorts are unknown.** Scope: the strongest competing axis. What was checked: within-European BMI-stratum Jaccard 0.057 versus cross-ancestry 0.055, computed on the same catalogue with the same pipeline. Resolution: a BMI-matched ancestry comparison, or an ancestry-matched BMI comparison, in the same analysis framework.

**G7. The INSR 19p13.2 East Asian-private signal has no functional follow-up found.** Scope: the strongest supporting element of the East Asian arm. Resolution: fine-mapping and allele-specific expression at 19p13.2 in both ancestries, to establish whether the locus is genuinely private or untested at power in Europeans.

**G8. The IRF1/CARINH 5q31.1 European signal has no causal gene assignment found.** Scope: the other supporting element. Why it matters: CARINH is a lncRNA and the causal gene at 5q31.1 is not established. Resolution: colocalization with immune-cell and ovarian eQTLs, then CRISPR interference at the regulatory element.

**G9. No trial or pharmacogenomic dataset stratifying PCOS treatment response by ancestry was found.** Scope: the therapeutic clause. What was checked: three PubMed queries on 2026-12-05 returned 0 records each against a positive control returning 7; 0 of 7 response-predictor studies use ancestry (binomial p = 0.0078). This meets the standard for a documented absence. Resolution: an ancestry-stratified secondary analysis of an existing multi-centre ovulation-induction trial.

**G10. Whether East Asian metabolic liability is expressed at lower BMI thresholds is untested.** Scope: the one available reconciliation between F3 and the seed's East Asian metabolic arm. Why it matters: if true, it rescues part of the hypothesis without requiring different pathways. Resolution: BMI-by-ancestry interaction models on insulin sensitivity in a pooled PCOS cohort with both ancestries measured on the same instrument.

---

## Alternative models

**A1. Shared trans-ancestral gonadotropin architecture.** Alternative to the seed, and more parsimonious. One disease architecture centred on LHCGR, FSHR, DENND1A, THADA and YAP1, sampled at very different depths in the two populations. Explains the 33.8-fold locus sharing, the FDR-significant gonadotropin and steroidogenic enrichment, the bidirectional experimental replication of 9q33.3 and the FSHB region, and the Day 2018 finding that variants associate with hyperandrogenism, gonadotropin regulation and testosterone.

**A2. Adiposity-stratified heterogeneity.** Alternative of equal size. Lean and obese PCOS have partly different pathophysiology, with the inflammatory and ER-stress signal (IRF1, GSDMA, XBP1) in the lean stratum. Produces gene-set divergence of Jaccard 0.057, matching the 0.055 attributed to ancestry.

**A3. Reproductive versus metabolic subtype.** Alternative, operating within ancestry. Unsupervised clustering gives reproducible subtypes with distinct genetic associations inside a single European cohort. Confounded with ancestry in any cross-population comparison that does not report subtype composition.

**A4. Discovery-power asymmetry.** Artifact, not biology. 25.4-fold more European discovery samples means European analyses nominate more genes and sample more pathway space, which alone raises the hit rate on large annotated gene families such as cytokine signalling.

**A5. QTL reference tissue bias.** Artifact, not biology. 64.0% immune or blood-derived datasets means QTL-driven variant-to-gene mapping returns immune genes preferentially in whichever population has the most QTL power. Acts in the same direction as A4.

**A6. Nearest-gene mis-annotation.** Artifact, locus-specific. The apparent European immune checkpoint signal at 9p24.1 is CD274 appearing as the right-hand partner of the intergenic annotation "PLGRKT - CD274", where Day 2018 reports the locus as near PLGRKT.

**A7. Founder-population effects.** Artifact, cohort-specific. CHEK2 rs17879961 and rs182075939 and MSH6 enter the European PCOS gene set from Finnish and Estonian biobanks. These are DNA damage response genes from founder variants, not a European PCOS immune programme.

**A8. Hyperandrogenism-driven granulosa pyroptosis.** Downstream consequence, shared across populations. Androgen excess activates AR/STAT3/NLRP3 and TLR4/NF-kB/NLRP3 in granulosa cells, producing pyroptosis and follicular arrest. This sits downstream of the shared architecture in A1 and is modulated by adiposity per A2, which explains why the inflammatory arm appears in whichever population's granulosa cells are studied.

---

## Proposed follow-up experiments and discriminating tests

<i class="fa-flask"></i> **T1. Power-matched reanalysis of the seed pipeline.** Downsample European PCOS GWAS input to East Asian effective sample size, rerun the authors' prioritization, and compare pathway enrichment. Stratification: ancestry. Expected if the seed is correct: the metabolic versus immune contrast persists at matched power. Expected under A4: the European immune enrichment collapses. This is the cheapest decisive test and needs only the authors' supplementary files.

<i class="fa-flask"></i> **T2. Reference-swapped prioritization.** Rerun the same prioritization twice, once with immune-weighted QTL references and once with ovary-containing references. Expected under A5: the immune signature tracks the reference panel and not the ancestry. Blocker: no ovary, granulosa or theca eQTL panel currently exists, so T2 depends on T4.

<i class="fa-vial"></i> **T3. BMI-matched ancestry comparison of ovarian inflammation.** Granulosa cells from follicular aspirates of 40 European and 40 East Asian PCOS patients matched on BMI, age and Rotterdam phenotype, with 40 matched controls per group. Assay: NLRP3, caspase-1, GSDMD and IL-1beta protein and transcript, plus bulk RNA-seq, all in one batch. Expected if the seed is correct: higher inflammasome activation in European samples. Expected under A2: inflammasome activation tracks BMI within each ancestry with no ancestry main effect.

<i class="fa-dna"></i> **T4. Granulosa and theca eQTL panel.** Build a QTL reference from follicular aspirates in both ancestries, n >= 200 per ancestry. Resolves G3, enables T2, and gives the first ancestry-matched variant-to-gene map in the causal tissue of PCOS.

<i class="fa-dna"></i> **T5. Fine-mapping of INSR 19p13.2 and IRF1/CARINH 5q31.1.** Trans-ancestry fine-mapping plus allele-specific expression, then CRISPR interference at the credible-set regulatory elements in KGN granulosa cells. Expected if the loci are genuinely private: no European credible set at 19p13.2 and no East Asian credible set at 5q31.1 at matched power. Expected otherwise: both loci are shared and simply untested at power in the smaller cohort.

<i class="fa-pills"></i> **T6. Ancestry-stratified secondary analysis of an existing ovulation-induction trial.** Reanalyse PPCOS-type trial data with ancestry as a prespecified effect modifier alongside BMI, HOMA-IR and free androgen index. Expected if the seed's therapeutic clause holds: an ancestry-by-treatment interaction surviving correction. Expected under A2 and A3: BMI and insulin sensitivity carry the interaction and ancestry adds nothing, consistent with 0 of 7 published predictor models using ancestry.

---

## Curation leads

<i class="fa-triangle-exclamation"></i> **All items below are leads requiring curator verification. None should be applied without independent checking.**

### Candidate status changes

**C1. Lower the hypothesis status from EMERGING, or restrict its scope.** Rationale: 3 of 10 decomposed predictions are contradicted, 3 are not reproduced, 1 has a competing axis of equal size and 1 has no evidence base. The supporting evidence is a single 2026 computational study with no independent replication found. A scope restriction to "two population-private loci, INSR at 19p13.2 in East Asian and IRF1/CARINH at 5q31.1 in European" would make the entry defensible.

**C2. Remove or flag the therapeutic-responsiveness clause.** The sentence "These population-specific mechanistic differences may drive differential therapeutic responsiveness and clinical phenotypes across ancestry groups" is absent from the cited abstract and has no supporting evidence (0 of 7 predictor studies, binomial p = 0.0078; three targeted PubMed queries returning 0 records on 2026-12-05 against a control returning 7). Candidate label: **speculative, no supporting evidence found as of 2026-12-05**.

**C3. Restore the source's own qualifier.** The abstract of PMID 42365073 states the framework uncovers "both shared and population-specific functions". The seed YAML omits "shared". The shared component is the larger and better replicated one.

### Candidate evidence references with snippets to verify

| PMID | Snippet to verify verbatim | Stance to assign |
|---|---|---|
| 42365073 | "uncover both shared and population-specific functions" | Qualifies the seed |
| 22547425 | "Two strongly correlated Han Chinese PCOS risk variants on chromosome 9q33.3, rs10986105[C], and rs10818854[A], were replicated in samples of European ancestry" | Qualifies, limits scope |
| 26938199 | "rs11031010 was associated with PCOS in Han Chinese women (P = 2.76 x 10(-3)), even after adjustment for age and body mass index" | Qualifies, limits scope |
| 30566500 | "Linkage disequilibrium score regression analysis revealed genetic correlations with obesity, fasting insulin, type 2 diabetes, lipid levels and coronary artery disease" | Refutes the European-equals-inflammatory arm |
| 30566500 | "Identified variants were associated with hyperandrogenism, gonadotropin regulation and testosterone levels in affected women." | Competing: shared gonadotropin axis |
| 39845478 | "A growing body of evidence suggests that East Asian populations exhibit less hirsutism and adiposity compared with other groups." | Refutes the East Asian metabolic clinical corollary |
| 33800490 | "Pooled analysis of the 63 studies revealed significantly higher circulating CRP in PCOS women (n = 4086) versus controls (n = 3120) (SMD 1.26, 95%CI, 0.99, 1.53)" | Refutes European-restricted inflammation |
| 21168133 | "Women with PCOS exhibit an elevation in circulating CRP that is independent of obesity." | Refutes |
| 32574161 | "The clustering revealed 2 distinct PCOS subtypes: a \"reproductive\" group (21%-23%), characterized by higher luteinizing hormone (LH" | Competing within-ancestry model |
| 38408933 | "Two genome-wide significant loci were identified for lean PCOS, led by rs12000707 within DENND1A (P = 1.55 x 10-12) and rs2228260 within XBP1 (P = 3.68 x 10-8)." | Competing BMI axis |
| 37815748 | "NLRP3" | Refutes, provenance inversion of the inflammasome arm |
| 18440534 | "Insulin-resistant PCOS patients with low BMI are more likely to respond to metformin" | Refutes the therapeutic clause |
| 21530060 | "Higher levels of basal LH and lower levels of HDL-C are correlated with a positive response to metformin treatment in PCOS subjects." | Refutes the therapeutic clause |
| 43080928 | "Unsupervised analyses of patient data have identified related metabolic and reproductive or neuroendocrine profiles, although their composition and stability vary across studies." | Qualifies the competing model |

### Candidate pathophysiology nodes and edges

Candidate nodes: `INSR_19p13.2_EAS_private_locus`, `IRF1_CARINH_5q31.1_EUR_private_locus`, `shared_gonadotropin_locus_set` (LHCGR, FSHR, DENND1A, THADA, AOPEP, YAP1, RAB5B/SUOX, TOX3), `granulosa_cell_NLRP3_pyroptosis`, `lean_PCOS_stratum`, `reproductive_subtype`, `metabolic_subtype`.

Candidate edges to add: `shared_gonadotropin_locus_set --contributes_to--> hyperandrogenism` (well supported); `hyperandrogenism --activates--> granulosa_cell_NLRP3_pyroptosis` (supported in rodent and KGN models, PMID 41580826, 41948383, 38189995, with human causality inferred); `adiposity --modulates--> granulosa_cell_NLRP3_pyroptosis` (review-level, PMID 38054794); `IRF1_CARINH_5q31.1_EUR_private_locus --associated_with--> PCOS_risk_European` (four-study replication).

Candidate edges to mark unconfirmed: `ancestry --determines--> dominant_pathway_class` (the seed's central edge, not reproduced here); `dominant_pathway_class --determines--> therapeutic_response` (no evidence found).

### Candidate ontology terms

Cell types: granulosa cell (CL:0000501), cumulus cell (CL:0000714), theca cell (CL:0000503). Biological processes: ovarian steroidogenesis, gonad development (GO:0008406), NLRP3 inflammasome complex assembly (GO:0044546), pyroptosis (GO:0070269), insulin receptor signaling pathway (GO:0008286), hippo signaling (GO:0035329). Anatomy: ovary (UBERON:0000992), ovarian follicle (UBERON:0001305).

### Candidate `knowledge_gaps` entries and discussion prompts

G1 through G10 above are each written in the required scope, why-it-matters, what-was-checked and what-would-resolve-it form and can be transcribed directly. The two that most need a curator decision are **G2** (eQTL ancestry composition, explicitly labelled unverified rather than absent, with the HTTP 404 and 410 records) and **G9** (ancestry-stratified treatment response, which meets the standard for a documented absence with database, queries, filters, date and a positive control).

Discussion prompts: should a hypothesis whose sole evidence is one unreplicated computational study hold EMERGING status when an orthogonal test of its central prediction returns OR 1.47 and 1.58 with zero terms surviving FDR? Should the KB record a competing-axis annotation on any ancestry-stratified hypothesis where a within-ancestry BMI or subtype split produces equal divergence? Should curation flag KB entries whose description text contains claims absent from every cited abstract?

---

## Supported and refuted summary

| Claim | Status |
|---|---|
| PCOS shows population-specific molecular phenotypes at the locus level | <i class="fa-circle-check"></i> Supported, narrowly: INSR 19p13.2 and IRF1/CARINH 5q31.1 |
| East Asian PCOS shows predominant metabolic pathway enrichment | <i class="fa-circle-xmark"></i> Not reproduced (OR 1.47, p = 0.211, 0 terms surviving FDR); the dominant East Asian signal is gonadotropin and steroidogenic |
| European PCOS shows a stronger inflammatory and immune signature | <i class="fa-circle-xmark"></i> Not reproduced (OR 1.58, p = 0.139, 0 terms surviving FDR); the only FDR-significant European term is Hippo signalling |
| PCOS loci are largely population-specific | <i class="fa-circle-xmark"></i> Contradicted: 33.8-fold locus sharing, p = 1.80e-11, OR 74.0 |
| Europeans carry the inflammatory clinical phenotype | <i class="fa-circle-xmark"></i> Contradicted: CRP elevation is obesity-independent and largest in non-obese women; East Asians are the leanest group |
| The inflammasome arm is a European feature | <i class="fa-circle-xmark"></i> Contradicted by provenance: demonstrated in Chinese granulosa cells, no European primary study found |
| Transcriptomic data support the population split | <i class="fa-circle-xmark"></i> Not reproduced; ancestry-matched validation is barely feasible (5 European versus 32 East Asian granulosa series) |
| Ancestry is the organising axis of PCOS mechanistic heterogeneity | <i class="fa-scale-balanced"></i> Competing axes of equal size: BMI stratum (Jaccard 0.057 versus 0.055) and reproductive versus metabolic subtype |
| The differences drive differential therapeutic responsiveness | <i class="fa-circle-question"></i> No evidence found (0/7, p = 0.0078); the claim is absent from the cited source |


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist ancestry bias stats](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_ancestry_bias_stats.json)
- [OpenScientist bmi stratum vs ancestry](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_bmi_stratum_vs_ancestry.json)
- [OpenScientist eqtl dataset metadata](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_eqtl_dataset_metadata.tsv)
- [OpenScientist eqtl tissue bias](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_eqtl_tissue_bias.json)
- [OpenScientist geo inventory stats](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_geo_inventory_stats.json)
- [OpenScientist geo pcos expr annotated](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_geo_pcos_expr_annotated.tsv)
- [OpenScientist geo text contrast](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_geo_text_contrast.json)
- [OpenScientist locus classification](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_locus_classification.tsv)
- [OpenScientist locus overlap stats](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_locus_overlap_stats.json)
- [OpenScientist metformin response predictors](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_metformin_response_predictors.tsv)
- [OpenScientist pathway contrast stats](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_pathway_contrast_stats.json)
- [OpenScientist pcos ancestry](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_pcos_ancestry.tsv)
- [OpenScientist pcos genes by ancestry](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_pcos_genes_by_ancestry.json)
- [OpenScientist seed prediction scorecard](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_derived_seed_prediction_scorecard.tsv)
![OpenScientist fig01 locus sharing and power asymmetry](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig01_locus_sharing_and_power_asymmetry.png)
![OpenScientist fig02 composite locus power pathway contrast](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig02_composite_locus_power_pathway_contrast.png)
![OpenScientist fig03 eqtl tissue bias](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig03_eqtl_tissue_bias.png)
![OpenScientist fig04 bmi stratum vs ancestry divergence](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig04_bmi_stratum_vs_ancestry_divergence.png)
![OpenScientist fig05 geo feasibility country and tissue](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig05_geo_feasibility_country_and_tissue.png)
![OpenScientist fig06 geo text focus by country](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig06_geo_text_focus_by_country.png)
![OpenScientist fig07 geo resource inversion](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig07_geo_resource_inversion.png)
![OpenScientist fig08 metformin response predictors](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig08_metformin_response_predictors.png)
![OpenScientist fig09 seed prediction scorecard](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_figures_fig09_seed_prediction_scorecard.png)
- [OpenScientist checksums adler32](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_logs_checksums_adler32.tsv)
- [OpenScientist environment](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_logs_environment.json)
- [OpenScientist pubmed search log](openscientist_artifacts/kb_hypotheses_Polycystic_Ovary_Syndrome_population_stratified_mechanistic_heterogeneity_openscientist_artifacts_logs_pubmed_search_log.json)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist ancestry bias stats](openscientist_artifacts/provenance_ancestry_bias_stats.json)
- [OpenScientist bmi stratum vs ancestry](openscientist_artifacts/provenance_bmi_stratum_vs_ancestry.json)
- [OpenScientist checksums adler32](openscientist_artifacts/provenance_checksums_adler32.tsv)
- [OpenScientist enrichr results raw](openscientist_artifacts/provenance_enrichr_results_raw.tsv)
- [OpenScientist environment](openscientist_artifacts/provenance_environment.json)
- [OpenScientist eqtl dataset metadata](openscientist_artifacts/provenance_eqtl_dataset_metadata.tsv)
- [OpenScientist eqtl tissue bias](openscientist_artifacts/provenance_eqtl_tissue_bias.json)
- [OpenScientist geo inventory stats](openscientist_artifacts/provenance_geo_inventory_stats.json)
- [OpenScientist geo meta](openscientist_artifacts/provenance_geo_meta.json)
- [OpenScientist geo pcos expr annotated](openscientist_artifacts/provenance_geo_pcos_expr_annotated.tsv)
- [OpenScientist geo pcos series](openscientist_artifacts/provenance_geo_pcos_series.tsv)
- [OpenScientist geo text contrast](openscientist_artifacts/provenance_geo_text_contrast.json)
- [OpenScientist locus classification](openscientist_artifacts/provenance_locus_classification.tsv)
- [OpenScientist locus overlap stats](openscientist_artifacts/provenance_locus_overlap_stats.json)
- [OpenScientist metformin response predictors](openscientist_artifacts/provenance_metformin_response_predictors.tsv)
- [OpenScientist pathway contrast stats](openscientist_artifacts/provenance_pathway_contrast_stats.json)
- [OpenScientist pcos ancestry](openscientist_artifacts/provenance_pcos_ancestry.tsv)
- [OpenScientist pcos assoc](openscientist_artifacts/provenance_pcos_assoc.tsv)
- [OpenScientist pcos core assoc labeled](openscientist_artifacts/provenance_pcos_core_assoc_labeled.tsv)
- [OpenScientist pcos genes by ancestry](openscientist_artifacts/provenance_pcos_genes_by_ancestry.json)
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
- [OpenScientist plot 8](openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](openscientist_artifacts/provenance_plot_9.png)
- [OpenScientist pubmed search log](openscientist_artifacts/provenance_pubmed_search_log.json)
- [OpenScientist seed prediction scorecard](openscientist_artifacts/provenance_seed_prediction_scorecard.tsv)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 10 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 0 |

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `CL:0000714` (CL_0000714) (1 mention) - replaced by `CL:0000513`

9 of 10 terms resolved to a current term; the rest could not be looked up either way.