---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T03:56:22.939914'
end_time: '2026-12-05T04:52:36.150248'
duration_seconds: 3373.21
template_file: templates/hypothesis_deep_research.md
template_variables:
  disease_name: Hypogonadotropic Hypogonadism 7 With or Without Anosmia
  category: Mendelian
  hypothesis_group_id: dominant_negative_er_retention
  hypothesis_label: Dominant-negative retention of the wild-type receptor by misfolded
    mutants
  hypothesis_status: ALTERNATIVE
  hypothesis_yaml: "hypothesis_group_id: dominant_negative_er_retention\nhypothesis_label:\
    \ Dominant-negative retention of the wild-type receptor by misfolded mutants\n\
    status: ALTERNATIVE\ndescription: In transfected cells, misfolded human GnRH receptor\
    \ mutants oligomerize with the wild-type\n  receptor and hold it in the endoplasmic\
    \ reticulum. If this happened in gonadotropes, a single misfolding\n  allele could\
    \ lower receptor function below half and contribute to disease in heterozygotes.\
    \ Against\n  it, heterozygous carriers of misfolding alleles in the reported families,\
    \ including E90K, are clinically\n  normal.\nevidence:\n- reference: PMID:15105440\n\
    \  reference_title: 'Human loss-of-function gonadotropin-releasing hormone receptor\
    \ mutants retain wild-type\n    receptors in the endoplasmic reticulum: molecular\
    \ basis of the dominant-negative effect.'\n  supports: SUPPORT\n  evidence_source:\
    \ IN_VITRO\n  snippet: the dominant-negative effect, which occurs for human (but\
    \ not for rodent) GnRHR, results from\n    WT receptor retention in the endoplasmic\
    \ reticulum by mislocalized mutants\n  explanation: The effect and its mechanism\
    \ as observed in co-transfected cells.\n- reference: PMID:11318785\n  reference_title:\
    \ A novel homozygous mutation in the second transmembrane domain of the gonadotrophin\n\
    \    releasing hormone receptor gene.\n  supports: REFUTE\n  evidence_source:\
    \ HUMAN_CLINICAL\n  snippet: Both parents and an unaffected brother were heterozygous\
    \ carriers of one mutant allele\n  explanation: Heterozygous carriers of E90K,\
    \ a mutant shown to retain the wild-type receptor in cells,\n    are unaffected,\
    \ so the effect is not sufficient to cause disease in carriers."
  artifact_dir: kb/hypotheses/Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia/dominant_negative_er_retention/openscientist_artifacts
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
provider_job_id: 32f196e3-b95f-4129-b472-752a00476436
provider_job_url: https://www.openscientist.io/job/32f196e3-b95f-4129-b472-752a00476436
run_metadata:
  job_id: 32f196e3-b95f-4129-b472-752a00476436
citation_count: 17
term_validation:
  total_terms: 9
  verified: 7
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  obsolete_terms:
  - term_id: GO:0071712
    ontology_label: obsolete ER-associated misfolded protein catabolic process
    replaced_by: GO:0036503
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 30
artifact_sources:
  openscientist_artifacts_zip: 30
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
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T1_gnomad_v41_gnrhr_misfolding_alleles.csv
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T1_gnomad_v41_gnrhr_misfolding_alleles.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist T1 gnomad v41 gnrhr misfolding alleles
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T2_gnomad_v41_ancestry_stratified.csv
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T2_gnomad_v41_ancestry_stratified.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist T2 gnomad v41 ancestry stratified
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T3_gencc_gnrhr_submissions.tsv
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T3_gencc_gnrhr_submissions.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist T3 gencc gnrhr submissions
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T4_clinvar_gnrhr_characterised_alleles.csv
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T4_clinvar_gnrhr_characterised_alleles.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist T4 clinvar gnrhr characterised alleles
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T5_topology_and_mutant_pairs.csv
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T5_topology_and_mutant_pairs.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist T5 topology and mutant pairs
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T6_clingen_chh_panel.csv
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T6_clingen_chh_panel.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist T6 clingen chh panel
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T7_gnomad_constraint_gpcr_mechanism_classes.csv
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T7_gnomad_constraint_gpcr_mechanism_classes.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist T7 gnomad constraint gpcr mechanism classes
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T8_cohort_power_and_incidental_carriers.csv
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T8_cohort_power_and_incidental_carriers.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist T8 cohort power and incidental carriers
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F1_popgen_penetrance_ceiling.png
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F1_popgen_penetrance_ceiling.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist F1 popgen penetrance ceiling
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F2_topology_negative_result.png
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F2_topology_negative_result.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist F2 topology negative result
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F3_threshold_model_and_ancestry.png
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F3_threshold_model_and_ancestry.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist F3 threshold model and ancestry
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F4_clingen_chh_panel.png
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F4_clingen_chh_panel.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist F4 clingen chh panel
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F5_selection_signature_tests.png
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F5_selection_signature_tests.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist F5 selection signature tests
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F6_cohort_power_and_posterior.png
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F6_cohort_power_and_posterior.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist F6 cohort power and posterior
- filename: kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_logs_search_log.md
  path: openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_logs_search_log.md
  media_type: text/markdown
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist search log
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
- **Disease Name:** Hypogonadotropic Hypogonadism 7 With or Without Anosmia
- **Category:** Mendelian

## Target Hypothesis
- **Hypothesis ID:** dominant_negative_er_retention
- **Hypothesis Label:** Dominant-negative retention of the wild-type receptor by misfolded mutants
- **Status in KB:** ALTERNATIVE

## Seed Hypothesis YAML

```yaml
hypothesis_group_id: dominant_negative_er_retention
hypothesis_label: Dominant-negative retention of the wild-type receptor by misfolded mutants
status: ALTERNATIVE
description: In transfected cells, misfolded human GnRH receptor mutants oligomerize with the wild-type
  receptor and hold it in the endoplasmic reticulum. If this happened in gonadotropes, a single misfolding
  allele could lower receptor function below half and contribute to disease in heterozygotes. Against
  it, heterozygous carriers of misfolding alleles in the reported families, including E90K, are clinically
  normal.
evidence:
- reference: PMID:15105440
  reference_title: 'Human loss-of-function gonadotropin-releasing hormone receptor mutants retain wild-type
    receptors in the endoplasmic reticulum: molecular basis of the dominant-negative effect.'
  supports: SUPPORT
  evidence_source: IN_VITRO
  snippet: the dominant-negative effect, which occurs for human (but not for rodent) GnRHR, results from
    WT receptor retention in the endoplasmic reticulum by mislocalized mutants
  explanation: The effect and its mechanism as observed in co-transfected cells.
- reference: PMID:11318785
  reference_title: A novel homozygous mutation in the second transmembrane domain of the gonadotrophin
    releasing hormone receptor gene.
  supports: REFUTE
  evidence_source: HUMAN_CLINICAL
  snippet: Both parents and an unaffected brother were heterozygous carriers of one mutant allele
  explanation: Heterozygous carriers of E90K, a mutant shown to retain the wild-type receptor in cells,
    are unaffected, so the effect is not sufficient to cause disease in carriers.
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
result beneath `kb/hypotheses/Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia/dominant_negative_er_retention/openscientist_artifacts`. Do not create an empty bundle when no data
source was accessed and no analysis ran. Give each artifact a stable relative
path and connect computed claims to their input, method, and output artifacts.
Do not bundle large recoverable raw
downloads, a provider data lake, controlled/patient-level data, credentials, or
signed URLs; record their stable external identifiers, versions, and checksums
instead. State explicitly when an expected artifact is external, local-only,
missing, or was not produced.


## Output

# Dominant-negative ER retention of wild-type GnRHR: a hypothesis search

**Disease:** Hypogonadotropic Hypogonadism 7 With or Without Anosmia (Mendelian, GNRHR)
**Hypothesis ID:** `dominant_negative_er_retention`
**Hypothesis label:** Dominant-negative retention of the wild-type receptor by misfolded mutants
**Status in KB at input:** ALTERNATIVE
**Run:** OpenScientist autonomous discovery agent, 5 iterations, 13 findings, 50 papers reviewed, 11 analyses executed
**Search and retrieval date:** 2026-12-05
**Gene identifiers:** HGNC:4421, ENSG00000109163, ENST00000226413, UniProt P30968, chr4q13.2
**Artifact bundle:** `kb/hypotheses/Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia/dominant_negative_er_retention/openscientist_artifacts` (22 files, 862,161 bytes, `MANIFEST.yaml` sha256 `360d5fdbef0840ca7e0f4ba1ff39f1522ad9d2145aad78876beb95461c6ad109`)

---

## Summary

The hypothesis has two parts, and the evidence splits cleanly between them. The first part says misfolded human GnRH receptor mutants oligomerize with the wild-type receptor and hold it in the endoplasmic reticulum. That part is established, reproduced across laboratories, mechanistically explained through trafficking efficiency, and confirmed in vivo at the level of mutant ER retention and pharmacoperone rescue. The second part says that a single misfolding allele therefore lowers gonadotrope receptor function below half and contributes to disease in heterozygotes. That part is refuted by population genetics at a strength the original single-family pedigree observation could not reach.

The decisive number is allele frequency. Pooling 12 GNRHR alleles with published misfolding, mislocalisation or dominant-negative characterisation gives Q = 5.61e-3 in gnomAD v4.1 across 807,105 individuals, so one person in 90 carries one. Benchmarked against the most generous GNRHR-attributable normosmic CHH prevalence of 1 in 100,000, the maximum penetrance of a single allele is 8.96e-4. Q106R homozygotes sit at exactly the Hardy-Weinberg expectation (10 observed, 10.10 expected, two-sided Poisson p = 1.00), so a general adult reference population is not depleted even of biallelic misfolding genotypes. Within the gene, predicted loss-of-function alleles are 1.92-fold more depleted than missense (Poisson likelihood-ratio test G = 7.09, df 1, p = 0.0077), which is the opposite of what sequestration predicts, because a nonsense allele cleared by nonsense-mediated decay makes no protein to trap wild-type receptor. Across 16 GPCR disease genes, GNRHR missense constraint (mis_z 0.352) falls inside the recessive cluster with FSHR, KISS1R, LHCGR and TACR3 rather than with CASR, EDNRB and the other dominant genes (median 1.26 against 0.38, Mann-Whitney one-sided p = 0.0141, rank-biserial 0.66). The only in vivo model, the E90K knock-in mouse, uses the exact allele that demonstrated wild-type retention in cells and is described as recessive.

What survives is a restricted version of the hypothesis. Co-expressing pairs of mutant GnRHRs in COS-7 cells gave a dominant-negative outcome in 3 of 10 pairs, an additive outcome in 3 and an active predominant outcome in 4, with two of the three dominant-negative pairs containing L314X, a truncation that still makes protein. A genotype-function model shows why this is the only place the effect can act: because carriers of a null misfolding allele are clinically normal, the gonadotrope threshold T must satisfy d ≤ 1 - 2T, so any dominant-negative strength up to that bound is absorbed by receptor reserve. The reserve itself has an independent explanation. The wild-type human receptor is already largely ER-retained, which is the same property that makes it susceptible to the dominant-negative effect in the first place. The recommendation to curators is to keep the hypothesis as ALTERNATIVE with an explicit subtype restriction to compound heterozygotes and an explicit refutation of the heterozygote clause.

---

## Executive judgment

<i class="fa-scale-balanced"></i> **Verdict: partially supported, with the scope restricted to compound heterozygotes. The heterozygote clause of the hypothesis is refuted.**

Five independent lines of quantitative evidence converge on the refutation.

1. **Allele frequency.** Carrier frequency 2Q(1-Q) = 1.116e-2, one person in 90. Penetrance ceiling 8.96e-4 at a 1-in-100,000 prevalence, 2.99e-3 even against total male CHH prevalence from all genes. A penetrant dominant mechanism is excluded by three to four orders of magnitude.

2. **Homozygote counts.** Q106R homozygotes at the Hardy-Weinberg expectation, p = 1.00. No selective removal of biallelic misfolding genotypes, let alone monoallelic ones.

3. **Selection signature within the gene.** pLoF obs/exp 0.498 against missense 0.958, p = 0.0077, ratio of ratios 1.92, direction opposite to the mechanism's prediction.

4. **Selection signature across genes.** GNRHR mis_z 0.352, rank 5 of 16 from least constrained, inside the recessive GPCR cluster, p = 0.0141.

5. **The only in vivo model.** E90K knock-in mouse described as recessive ([PMID: 24324164](https://pubmed.ncbi.nlm.nih.gov/24324164/)), matching the human pedigree in [PMID: 11318785](https://pubmed.ncbi.nlm.nih.gov/11318785/) where both parents and an unaffected brother carry one E90K allele.

Two caveats cut in opposite directions and travel with this verdict.

<i class="fa-triangle-exclamation"></i> **Against the refutation.** The dominant-negative effect is species-restricted. Rat wild-type GnRHR escapes it because rat mutants route to the plasma membrane more efficiently ([PMID: 15886197](https://pubmed.ncbi.nlm.nih.gov/15886197/)), and human susceptibility is attributed to the primate-specific Lys191 insertion. The mouse knock-in therefore tests the hypothesis in the species least able to show it. The mouse result alone cannot refute a human effect; the population data can and do.

<i class="fa-triangle-exclamation"></i> **Against a clean recessive reading.** GNRHR pLoF is itself moderately depleted (o/e 0.498, lof_z 2.26) despite pLI 0.021. If that depletion is real rather than an artefact of 14 observed LoF alleles, it points to mild haploinsufficiency, a dominant effect of having too little protein, which is the opposite mechanism from sequestration by protein that is present.

---

## Evidence matrix

| Citation | Evidence type | Direction | Mechanistic claim tested | Key finding | Subtype or context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 15105440](https://pubmed.ncbi.nlm.nih.gov/15105440/) | In vitro | <i class="fa-circle-check"></i> Supports | Misfolded hGnRHR mutants retain wild-type receptor in the ER | "the dominant-negative effect, which occurs for human (but not for rodent) GnRHR, results from WT receptor retention in the endoplasmic reticulum by mislocalized mutants" | Co-transfected cells, E90K, L266R, S168R | High for the cellular effect. Overexpression and non-native mutant:WT stoichiometry; no gonadotrope, no in vivo readout |
| [PMID: 11318785](https://pubmed.ncbi.nlm.nih.gov/11318785/) | Human clinical | <i class="fa-circle-xmark"></i> Refutes | A single misfolding allele causes disease in carriers | "Both parents and an unaffected brother were heterozygous carriers of one mutant allele" | E90K family | High for the pedigree, low power as a single family |
| gnomAD v4.1 (this run, A1) | Computational | <i class="fa-circle-xmark"></i> Refutes | Heterozygote penetrance of misfolding alleles | Carrier frequency 1.116e-2 (1 in 90); penetrance ceiling 8.96e-4 at 1/100,000 prevalence | Population reference, 807,105 individuals | High. Depends on completeness of the published pathogenic allele set and on the assumed prevalence |
| gnomAD v4.1 (this run, A1) | Computational | <i class="fa-circle-xmark"></i> Refutes | Selection against biallelic misfolding genotypes | Q106R homozygotes 10 observed vs 10.10 expected, Poisson p = 1.00; R262Q 7 vs 1.89, p = 6.7e-3 (excess) | Population reference | High for Q106R. The R262Q excess reflects population structure and consanguinity |
| [PMID: 24324164](https://pubmed.ncbi.nlm.nih.gov/24324164/) | Model organism | <i class="fa-scale-balanced"></i> Qualifies | Does the flagship DN allele act dominantly in vivo? | "This recessive mutation (GnRHR E(90)K) causes hypogonadotropic hypogonadism (failed puberty associated with low or apulsatile luteinizing hormone) in both humans and in the mouse model described" | E90K knock-in mouse | High for the allele. Mouse receptor background is the species shown to escape the DN effect |
| [PMID: 24324164](https://pubmed.ncbi.nlm.nih.gov/24324164/) | Model organism | <i class="fa-circle-check"></i> Supports (misfolding step) | Is the mutant genuinely ER-retained and rescuable in vivo? | "pulsatile pharmacoperone therapy restores E(90)K from ER retention to the plasma membrane, concurrently with responsiveness to the endogenous natural ligand" | E90K knock-in mouse | High |
| [PMID: 15886197](https://pubmed.ncbi.nlm.nih.gov/15886197/) | In vitro | <i class="fa-scale-balanced"></i> Qualifies | Is the DN effect general or trafficking-dependent? | "Rat WT retains the ability to oligomerize (since human and mouse mutants exert a DN effect on rat (r) WT sequence) but, unlike human or mouse, escapes the DN effect of GnRH receptor (Gn-RHR) mutants because rGnRHR mutants route to the plasma membrane with higher efficiency" | Species comparison | High. Makes DN magnitude a continuous quantity set by trafficking efficiency |
| [PMID: 15886197](https://pubmed.ncbi.nlm.nih.gov/15886197/) | In vitro | <i class="fa-scale-balanced"></i> Qualifies | Why is the human receptor susceptible? | "The homologous amino acid in the hGn-RHR is also Ser and is compensated for by the primate-unique insertion of Lys(191) that, alone, dramatically decreases routing of the receptor." | Human vs rodent sequence | High |
| [PMID: 15728205](https://pubmed.ncbi.nlm.nih.gov/15728205/) | In vitro | <i class="fa-circle-check"></i> Supports (restricted scope) | Does the DN effect operate between two mutant alleles? | "an active predominant effect (Q106R/L266R, A171T/Q106R, T32I/C200Y, and R262Q/A129D mutant GnRHR pairs), an additive effect (R262Q/Q106R, N10K/Q106R, and R262Q/Y284C human GnRHR pairs), or a dominant-negative effect (L314X((stop))/Q106R, Q106R+S217R/R262Q, and L314X((stop))/R262Q GnRHRs)" | Compound heterozygotes | High for the cell data, 3 of 10 pairs. COS-7, not gonadotropes |
| [PMID: 15728205](https://pubmed.ncbi.nlm.nih.gov/15728205/) | In vitro | <i class="fa-circle-check"></i> Supports (restricted scope) | Does the DN term shape patient phenotype? | "The clinical phenotype in patients expressing complex heterozygous alleles appears to be dictated by both the contribution from each mutant and a dominant-negative effect similar to that reported for mutants and wild-type receptor." | Compound heterozygotes | Moderate. Phenotype link inferred from cell data, not measured in patients |
| [PMID: 10999776](https://pubmed.ncbi.nlm.nih.gov/10999776/) | Human clinical | <i class="fa-circle-xmark"></i> Refutes | Carrier phenotype | "Heterozygous patients with GnRHR mutations had normal pubertal development and fertility." | L314X/Q106R family | High for the pedigree, limited sample |
| [PMID: 25016926](https://pubmed.ncbi.nlm.nih.gov/25016926/) | Human clinical | <i class="fa-circle-xmark"></i> Refutes | Are monoallelic patients pathogenic? | "One boy with CDGP was heterozygous for the p.Q106R variant, which was not considered to be pathogenic." and "Eleven IHH patients (10%) carried biallelic GNRHR mutations." | 110 normosmic IHH | High. A cohort of 110 expects 1.23 incidental carriers |
| [PMID: 28611058](https://pubmed.ncbi.nlm.nih.gov/28611058/) | Human clinical | <i class="fa-lightbulb"></i> Competing | Explanation for monoallelic GNRHR patients | "One patient had a heterozygous GNRHR mutation associated with a heterozygous PROKR2 mutation, thus suggesting a possible role of synergistic heterozygosity in the pathogenesis of the disorder." | 40 unrelated nCHH | Moderate. Single patient, oligogenic call is inferential |
| [PMID: 20696889](https://pubmed.ncbi.nlm.nih.gov/20696889/) | Human clinical | <i class="fa-lightbulb"></i> Competing | Frequency of oligogenic CHH | "oligogenicity in isolated GnRH deficiency was as frequent as homozygosity/compound heterozygosity at a single locus (2.5%)" | 397 patients, 179 controls | High. Largest cohort with controls in this evidence set |
| [PMID: 33968656](https://pubmed.ncbi.nlm.nih.gov/33968656/) | Human clinical and in vitro | <i class="fa-circle-xmark"></i> Refutes (specificity) | Does the DN model cover the allelic spectrum? | "The GNRHR RSV has no effect on the expression of mRNA and protein, whereas damaged ERK1/2 activation and inositol triphosphate/calcium signaling." | R240Q in 4 sporadic IHH | High. R240Q is signalling-defective with normal expression, so it cannot act by ER retention |
| [PMID: 30575316](https://pubmed.ncbi.nlm.nih.gov/30575316/) | Human clinical | <i class="fa-circle-xmark"></i> Refutes | Is one transmitted allele enough? | "SNP array revealed the inheritance of two homologous chromosomes 4 from the mother (maternal heterodisomy; hUPD) with two loss of heterozygosity regions, one of them containing the mutated gene (maternal isodisomy; iUPD)" | G99E, normosmic CHH | High. Natural experiment: affected only through isodisomy, heterozygous mother unaffected |
| [PMID: 26783137](https://pubmed.ncbi.nlm.nih.gov/26783137/) | Review | <i class="fa-scale-balanced"></i> Qualifies | Baseline trafficking of wild-type hGnRHR | "The hGnRHR is a naturally misfolded protein that is retained mostly in the endoplasmic reticulum; however, this mechanism can be overcome by treatment with several pharmacoperones, therefore, increasing the amount of receptors in the cell membrane." | Human receptor, no mutation | Review-level. Supplies the receptor-reserve premise the threshold model needs |
| [PMID: 22595961](https://pubmed.ncbi.nlm.nih.gov/22595961/) | In vitro | <i class="fa-scale-balanced"></i> Qualifies | Is wild-type trafficking submaximal? | "deletion of residue K(191), a modification that increases trafficking to the plasma membrane" | Human receptor | High. A single-residue change raises wild-type surface expression |
| [PMID: 20389088](https://pubmed.ncbi.nlm.nih.gov/20389088/) | Review | <i class="fa-scale-balanced"></i> Qualifies | Allelic architecture and reversibility | "The Gln106Arg and Arg262Gln mutations comprise nearly half of the identified alleles." and "one genotype (homozygosity for Gln106Arg) may be reversible in patients with IHH" | GNRHR genotype-phenotype | Review-level but directly relevant: the two commonest alleles are the ones the population tests use |
| GenCC export (this run, A2) | Computational (curation source) | <i class="fa-circle-xmark"></i> Refutes (weakly) | Is a dominant mechanism curated? | 4 GNRHR submissions: Labcorp Strong AR, PanelApp Australia Strong AR, Ambry Limited AD, Orphanet Supportive AD | Gene-disease validity | High for the retrieval. AD assertions exist but at the two weakest tiers |
| ClinVar (this run, A2) | Computational (curation source) | <i class="fa-circle-question"></i> Source absence | Does any submitter record an inheritance mode? | 0 `ModeOfInheritance` and 0 `Zygosity` elements across 4 VCV XMLs totalling 333 kB | Q106R, R262Q, E90K, L266R | High for the negative. ClinVar cannot adjudicate dominance for these alleles |
| ClinGen export (this run, A4) | Computational (curation source) | <i class="fa-circle-question"></i> Source absence | Has an expert panel ruled on GNRHR? | 0 GNRHR curations among 3741 over 3088 genes, file created 2026-12-05 | CHH panel comparison | High. Informative because 7 of 20 CHH panel genes are curated, 3 HH loci at Definitive |

---

## Key findings

### <i class="fa-dna"></i> F1. Misfolding GNRHR alleles are carried by 1 person in 90, which caps heterozygote penetrance below 0.1%

The decisive test of a dominant mechanism is arithmetic. If a single misfolding allele caused or materially contributed to hypogonadotropic hypogonadism, disease prevalence would approach carrier frequency. gnomAD v4.1 (GRCh38, GraphQL API, retrieved 2026-12-05, N = 807,105 individuals, maximum AN 1,614,210) gives a pooled frequency Q = 5.61e-3 for the 12 GNRHR alleles with published misfolding, mislocalisation or dominant-negative characterisation: Q106R, R262Q, R240Q, R139H, N10K, A129D, L266R, C200Y, E90K, Y284C, A171T and L314X. Carrier frequency is 2Q(1-Q) = 1.116e-2, one person in 90.

Q106R alone contributes most of that: AC 5708 of AN 1,613,870, AF 3.54e-3. R262Q adds AF 1.53e-3. E90K, the allele with the strongest in vitro dominant-negative credentials, is rare at AF 6.2e-6.

Benchmarked against the most generous GNRHR-attributable normosmic CHH prevalence of 1 in 100,000, the implied maximum heterozygote penetrance is 8.96e-4. At 1 in 1,000,000 it is 8.96e-5. Even against total CHH prevalence in males from all genes combined (1 in 30,000), the ceiling is 2.99e-3. Mutation-selection balance under a dominant model (q = mu/s, mu = 1e-8 per site per generation) implies a selection coefficient of 2.8e-6 for Q106R and 6.5e-6 for R262Q, which is indistinguishable from neutral for a dominant allele.

The pedigree observation in the seed YAML, that E90K carriers are clinically normal, is a single family. This is the same observation at a scale of 807,105 people, and it is supported directly by [PMID: 10999776](https://pubmed.ncbi.nlm.nih.gov/10999776/): "Heterozygous patients with GnRHR mutations had normal pubertal development and fertility."

{{figure:plot_1.png|caption=Population-genetic test of the dominant-negative hypothesis in gnomAD v4.1. Observed against Hardy-Weinberg expected homozygote counts, the penetrance ceiling implied by a 1-in-90 carrier frequency across three prevalence benchmarks, implied selection coefficients under dominant and recessive mutation-selection balance, and gene-level constraint for GNRHR.}}

### <i class="fa-chart-column"></i> F2. Q106R homozygotes sit at exactly the Hardy-Weinberg expectation, with no depletion

GNRHR p.Gln106Arg (4-67754019-T-C) has AF 3.537e-3 and 10 observed homozygotes against an HWE expectation of 10.10 (ratio 0.99, two-sided Poisson p = 1.00). p.Arg262Gln (4-67740682-C-T) has AF 1.531e-3 with 7 homozygotes against an expectation of 1.89 (ratio 3.70, two-sided Poisson p = 6.7e-3), an excess rather than a deficit, consistent with population structure and consanguinity in the reference set.

Two conclusions follow. There is no selective removal of homozygous misfolding genotypes from a general adult reference population, so even biallelic hypomorphic GNRHR genotypes are incompletely penetrant. The pooled biallelic genotype frequency predicted by HWE is Q² = 3.15e-5, one in 31,722, which exceeds a 1-in-100,000 GNRHR-attributable prevalence by roughly 3.2-fold. That fits the clinical picture: [PMID: 20389088](https://pubmed.ncbi.nlm.nih.gov/20389088/) reports that "one genotype (homozygosity for Gln106Arg) may be reversible in patients with IHH", and reversal is documented in 10 to 15% of male CHH with GNRHR variants favouring it ([PMID: 38437850](https://pubmed.ncbi.nlm.nih.gov/38437850/)).

GNRHR also shows no missense depletion at all: missense obs/exp 0.958 (90% CI 0.879-1.044), missense Z 0.35, pLI 0.021. From the lower confidence bound, the maximum fraction of GNRHR missense alleles that could be fully penetrant, dominant and fertility-reducing is 0.121; the point estimate is zero depletion.

The same paper establishes why Q106R and R262Q are the right alleles to test: "The Gln106Arg and Arg262Gln mutations comprise nearly half of the identified alleles."

### <i class="fa-circle-xmark"></i> F3. The only in vivo model of a misfolding GnRHR allele is explicitly recessive

Janovick et al. ([PMID: 24324164](https://pubmed.ncbi.nlm.nih.gov/24324164/)) generated a GnRHR E90K knock-in mouse. E90K is the same allele Brothers et al. ([PMID: 15105440](https://pubmed.ncbi.nlm.nih.gov/15105440/)) used to demonstrate dominant-negative retention of wild-type GnRHR, selected there because it is one of the mutants "known to be fully rescuable" by a pharmacological chaperone. The mouse paper states that the mutation is recessive, with failed puberty and low or apulsatile LH in homozygotes. No heterozygous phenotype is reported.

The misfolding half of the mechanism reproduces fully in the animal: "pulsatile pharmacoperone therapy restores E(90)K from ER retention to the plasma membrane, concurrently with responsiveness to the endogenous natural ligand", together with restored spermatogenesis and androgen levels. The dominant-negative half does not reproduce. One E90K allele in a mouse gonadotrope, at native expression level and native 1:1 stoichiometry with wild type, produces nothing. The likely reason is that the co-transfection assays overexpress mutant relative to wild type, whereas a heterozygote expresses both from endogenous promoters, leaving enough escaping wild-type receptor to clear the gonadotrope threshold.

<i class="fa-triangle-exclamation"></i> This result must be read against F5: the mouse receptor is the background in which the dominant-negative effect is weakest.

### <i class="fa-lightbulb"></i> F4. Monoallelic GNRHR patients are better explained by oligogenic synergistic heterozygosity

The clinical observation the dominant-negative hypothesis exists to explain is patients found with only one GNRHR allele. A competing explanation has direct support. Gonçalves et al. ([PMID: 28611058](https://pubmed.ncbi.nlm.nih.gov/28611058/)) screened 40 unrelated nCHH patients: 4 had biallelic GNRHR mutations, and the single monoallelic GNRHR patient also carried a heterozygous PROKR2 mutation, which the authors attribute to "synergistic heterozygosity". Sykiotis et al. ([PMID: 20696889](https://pubmed.ncbi.nlm.nih.gov/20696889/)), in 397 patients against 179 unaffected controls, found "oligogenicity in isolated GnRH deficiency was as frequent as homozygosity/compound heterozygosity at a single locus (2.5%)".

The dominant-negative model also fails a specificity test. Chen et al. ([PMID: 33968656](https://pubmed.ncbi.nlm.nih.gov/33968656/)) identified the same heterozygous R240Q in four sporadic IHH patients and found that it "has no effect on the expression of mRNA and protein, whereas damaged ERK1/2 activation and inositol triphosphate/calcium signaling". R240Q is a signalling-defective allele with normal expression and trafficking, so it cannot act by ER retention of the wild-type receptor at all. One of the recurrently reported heterozygous alleles is therefore outside the mechanism's reach.

The oligogenic model has wider support in the CHH field. Digenic CHD7 and SMCHD1 inheritance was reported in a family presenting mainly with hypogonadotropic hypogonadism ([PMID: 38148819](https://pubmed.ncbi.nlm.nih.gov/38148819/)), and incomplete penetrance of PROKR2 mutations was resolved oligogenically in two Tunisian families ([PMID: 34539727](https://pubmed.ncbi.nlm.nih.gov/34539727/)).

### <i class="fa-scale-balanced"></i> F5. The dominant-negative effect is species-specific and trafficking-dependent, which bounds its scope

Knollman et al. ([PMID: 15886197](https://pubmed.ncbi.nlm.nih.gov/15886197/)) showed that "Rat WT retains the ability to oligomerize (since human and mouse mutants exert a DN effect on rat (r) WT sequence) but, unlike human or mouse, escapes the DN effect of GnRH receptor (Gn-RHR) mutants because rGnRHR mutants route to the plasma membrane with higher efficiency than mouse or human mutants." The difference maps mainly to Ser216 in the rat receptor, and human susceptibility is attributed to the primate-specific Lys191 insertion: "The homologous amino acid in the hGn-RHR is also Ser and is compensated for by the primate-unique insertion of Lys(191) that, alone, dramatically decreases routing of the receptor." The same paper states that these studies "establish the relation between the DN effect and altered receptor trafficking". Brothers et al. report the same restriction: the effect occurs for human but not rodent GnRHR.

Two consequences follow. The dominant-negative effect is a continuous quantity set by the fraction of wild-type receptor that escapes the ER, with no threshold switch, which is why it can be real in cells and contribute nothing detectable in a heterozygote. The species restriction creates a methodological gap: the mouse knock-in cannot by itself refute a human effect, because the mouse receptor is the species shown to escape it. A humanised GNRHR knock-in heterozygote, or human gonadotrope-like cells, is the single most informative missing experiment.

### <i class="fa-circle-xmark"></i> F6. No curated source asserts a dominant mechanism at the variant level

The GenCC submissions export (`search.thegencc.org`, submissions-export-tsv, 27,536,251 bytes, 31,856 rows, retrieved 2026-12-05) contains exactly 4 GNRHR submissions:

| Submitter | Disease term | Classification | Mode of inheritance |
|---|---|---|---|
| Labcorp Genetics (formerly Invitae) | Hypogonadotropic hypogonadism 7 with or without anosmia | Strong | Autosomal recessive |
| PanelApp Australia | Hypogonadotropic hypogonadism 7 with or without anosmia | Strong | Autosomal recessive |
| Ambry Genetics | Hypogonadotropic hypogonadism 7 with or without anosmia | Limited | Autosomal dominant |
| Orphanet | Hypogonadotropic hypogonadism (broader term) | Supportive | Autosomal dominant |

A dominant assertion exists and should not be ignored, but it sits at the two weakest GenCC tiers, from one commercial laboratory and from Orphanet under a broader disease label, while both recessive assertions are Strong.

ClinVar (E-utils, db=clinvar, term=`GNRHR[gene]`, 255 records, retrieved 2026-12-05) classifies every characterised misfolding allele as Pathogenic or Pathogenic/Likely pathogenic with multiple submitters and no conflicts: Q106R, R262Q, E90K, L266R, S168R, A129D, A171T, C200Y, N10K, R139H. Y284C is Likely pathogenic, R240Q is Conflicting, and T32I is absent. Parsing VCV XML for Q106R (167 kB), R262Q (105 kB), E90K (32 kB) and L266R (29 kB) returned zero `ModeOfInheritance` and zero `Zygosity` elements. No ClinVar submitter has recorded an inheritance mode for these alleles, which is a source-level absence rather than evidence either way.

### <i class="fa-circle-xmark"></i> F7. Negative result: misfolding alleles are not positionally restricted to transmembrane helices

UniProt P30968 (GNRHR_HUMAN, entry version 221, sequence version 1, 328 aa) defines 7 transmembrane helices covering 141 of 328 residues, 43.0% of the protein. Mapping the 11 alleles with published mislocalisation or ER-retention phenotypes gives 6 of 11 (55%) in a TM helix. The rest sit in extracellular loops (N10K at 10, T32I at 32, Q106R at 106, C200Y at 200) or a cytoplasmic loop (L266R at 266).

ClinVar GNRHR missense variants give P/LP n = 30 with 16 of 30 (53.3%) in TM, B/LB n = 1 with 0 of 1 in TM, and VUS n = 58. A Fisher exact test of P/LP against B/LB gives an infinite odds ratio with p = 0.484. A binomial test of the P/LP TM fraction against the 0.430 protein-wide baseline gives p = 0.168. Neither is significant.

The test is underpowered in a way ClinVar alone cannot fix: GNRHR has only one benign missense record, so there is no usable neutral comparison set. That is a dataset-level absence. Independent of power, the ER-retained alleles are scattered across all three topological compartments, with the commonest in an extracellular loop. Mislocalisation of GnRHR is not a simple consequence of disrupting buried helix packing; it reflects a receptor whose wild-type trafficking is already inefficient, which [PMID: 15886197](https://pubmed.ncbi.nlm.nih.gov/15886197/) attributes to the primate-unique Lys191 insertion. A curator cannot infer dominant-negative potential from variant position.

{{figure:plot_2.png|caption=Topology test. GNRHR pathogenic missense alleles are not enriched in transmembrane helices relative to the 43.0% of residues those helices occupy (binomial p = 0.168), and the ER-retained alleles are distributed across extracellular, transmembrane and cytoplasmic compartments.}}

### <i class="fa-dna"></i> F8. Founder structure gives Ashkenazi Jewish and Finnish populations a 1-in-80 carrier burden with no excess of hypogonadism

gnomAD v4.1 ancestry-stratified frequencies (GraphQL variant query, retrieved 2026-12-05) show Q106R ranging 140-fold across ancestries.

| Allele | Ancestry | AC / AN | AF | Homozygotes |
|---|---|---|---|---|
| Q106R | Ashkenazi Jewish | 185 / 29,604 | 6.25e-3 | 1 |
| Q106R | Middle Eastern | 32 / 6,062 | 5.28e-3 | 0 |
| Q106R | Non-Finnish European | 4,927 / 1,179,728 | 4.18e-3 | 7 |
| Q106R | East Asian | 2 / 44,882 | 4.5e-5 | 0 |
| R262Q | Finnish | 373 / 64,000 | 5.83e-3 | 0 |
| R262Q | South Asian | 191 / 90,902 | 2.10e-3 | 5 |
| R262Q | Non-Finnish European | - | 1.52e-3 | - |
| R262Q | East Asian | 0 / 44,810 | 0 | 0 |
| E90K | Admixed American only | 10 / 60,002 | 1.67e-4 | 0 |
| L266R | African/African-American only | 12 / 74,756 | 1.61e-4 | 0 |

Maximum carrier frequency is 1.25e-2, one in 80 Ashkenazi Jewish individuals. Founder structure creates a natural experiment the dominant-negative hypothesis fails: if one misfolding allele caused or materially contributed to hypogonadotropic hypogonadism, normosmic CHH would be common in Ashkenazi Jewish and Finnish populations at roughly 1 case per 80 to 90 people. No population survey reports such an excess. The two alleles carrying the dominant-negative label are each confined to a different founder background, so a chance observation in one cohort cannot be generalised to the gene. The South Asian R262Q homozygote count of 5 is about 25-fold above the HWE expectation of 0.2, consistent with consanguinity.

### <i class="fa-lightbulb"></i> F9. A genotype-function model shows the effect is clinically inert in carriers for every parameter combination compatible with human data

Define f(WT/WT) = 1, f(WT/mut) = 0.5(1-d) + 0.5m, f(mut/mut) = m, where d is the fraction of wild-type receptor sequestered in the ER per misfolding allele, m is residual mutant activity, and disease occurs when f falls below a gonadotrope threshold T. A 120 x 120 grid over T in [0.01, 0.60] and d in [0, 1] was evaluated. Requiring carriers of a null misfolding allele (m = 0, as for E90K) to be unaffected gives the analytic bound d ≤ 1 - 2T.

| Threshold T | Maximum dominant-negative strength d |
|---|---|
| 0.05 | 0.90 |
| 0.10 | 0.80 |
| 0.20 | 0.60 |
| 0.30 | 0.40 |
| 0.40 | 0.20 |
| 0.50 | 0 |

40.8% of the grid is feasible. The observation that carriers are clinically normal does not require d = 0. It requires only that T be low enough that half the wild-type receptor minus the sequestered fraction still clears threshold. Since human and mouse data both show normal carriers, the data themselves force T below 0.5, meaning the gonadotrope has substantial receptor reserve. Within that reserve, any dominant-negative strength up to 1 - 2T is absorbed without a phenotype.

This reconciles the in vitro and clinical literature without either being wrong, and relocates the hypothesis. Mutant-pair co-expression data ([PMID: 15728205](https://pubmed.ncbi.nlm.nih.gov/15728205/)) support exactly the restricted role.

| Outcome in COS-7 co-expression | Allele pairs | Count |
|---|---|---|
| Active predominant | Q106R/L266R, A171T/Q106R, T32I/C200Y, R262Q/A129D | 4 |
| Additive | R262Q/Q106R, N10K/Q106R, R262Q/Y284C | 3 |
| Dominant-negative | L314X/Q106R, Q106R+S217R/R262Q, L314X/R262Q | 3 |

Two of the three dominant-negative pairs contain L314X, a truncation that still produces protein, which predicts that alleles making stable misfolded protein are the ones where the dominant-negative term matters. The same paper states that "The clinical phenotype in patients expressing complex heterozygous alleles appears to be dictated by both the contribution from each mutant and a dominant-negative effect similar to that reported for mutants and wild-type receptor."

{{figure:plot_3.png|caption=Ancestry-stratified gnomAD v4.1 allele frequencies for the characterised GNRHR alleles, and the feasible region of the genotype-function threshold model. The requirement that heterozygous carriers of a null misfolding allele be unaffected gives the analytic bound d ≤ 1 - 2T, which leaves 40.8% of the parameter grid feasible and excludes any gonadotrope threshold at or above half of normal receptor function.}}

### <i class="fa-database"></i> F10. No expert panel has ruled on GNRHR: ClinGen holds zero curations while three neighbouring CHH loci are Definitive

The ClinGen gene-disease validity export (`https://search.clinicalgenome.org/kb/gene-validity/download`, HTTP 200, 1,142,450 bytes, 3747 lines, embedded header "FILE CREATED: 2026-12-05", parsed with skiprows=4) holds 3741 curations covering 3088 distinct genes. GNRHR curations: 0.

The absence is informative rather than incidental, because 7 of 20 genes on a congenital hypogonadotropic hypogonadism panel are curated.

| Gene | Curated | Classification | MOI |
|---|---|---|---|
| ANOS1 | Yes | Definitive (hypogonadotropic hypogonadism 1) | XL |
| PROK2 | Yes | Definitive (HH4) | SD |
| PROKR2 | Yes | Definitive (HH3) | AD |
| FGFR1 | Yes | Definitive (Pfeiffer type 1), Limited (osteoglophonic dysplasia), Moderate (Hartsfield) | AD |
| FGF8 | Yes | Moderate | AD |
| CHD7 | Yes | Definitive | AD |
| SOX10 | Yes | Definitive | AD |
| **GNRHR** | **No** | **none** | **none** |
| KISS1, KISS1R, TAC3, TACR3, GNRH1, HS6ST1, SEMA3A, IL17RD, WDR11, FEZF1, LHB, FSHB | No | none | none |

Mode of inheritance across all 3741 curations: AR 1884 (50.4%), AD 1505 (40.2%), XL 209, SD 59, MT 55, UD 29.

The dominant-negative hypothesis is not contradicted by an expert panel, because no expert panel has ruled on GNRHR. That changes the status of the GenCC AD assertions: they are unreviewed submitter-level claims, not a curated dissent from the recessive model. The contrast with PROKR2 matters mechanistically. ClinGen calls PROKR2 Definitive AD for HH3, and PROKR2 is the gene reported as the second hit in the oligogenic GNRHR case of [PMID: 28611058](https://pubmed.ncbi.nlm.nih.gov/28611058/). The field accepts dominant GPCR alleles when the evidence supports them, and has accepted one for the receptor that partners GNRHR in a digenic report, while GNRHR itself has never been adjudicated. The ALTERNATIVE status of this hypothesis cannot be resolved by deferring to an authority.

{{figure:plot_4.png|caption=ClinGen gene-disease validity coverage of a 20-gene congenital hypogonadotropic hypogonadism panel, retrieved 2026-12-05. GNRHR has no curation, while ANOS1, PROK2 and PROKR2 reach Definitive, which makes the GNRHR absence a source-level gap rather than an implicit judgement.}}

### <i class="fa-chart-column"></i> F11. GNRHR carries the selection signature of a recessive gene

Three tests of natural selection, all on gnomAD v4.1 constraint retrieved 2026-12-05.

**Test 1, within GNRHR.** pLoF obs/exp = 14/28.09 = 0.498 (90% CI 0.329-0.779) against missense 366/382.11 = 0.958 (0.880-1.044). A Poisson likelihood-ratio test of a shared depletion ratio gives G = 7.09, df 1, p = 0.0077, with a missense/pLoF ratio of ratios of 1.92. Dominant-negative ER retention needs mutant protein present. A nonsense allele cleared by nonsense-mediated decay cannot sequester wild-type receptor; a misfolding missense allele can. The mechanism therefore predicts missense selection at least as strong as pLoF selection, and the data show the reverse by a factor of 1.92.

**Test 2, across genes.** One aliased GraphQL query returned constraint for all 16 requested GPCR disease genes.

| Gene | Mechanism class | missense Z |
|---|---|---|
| CASR | dominant | 5.00 |
| GPR161 | dominant | 2.14 |
| EDNRB | dominant | 1.90 |
| RHO | dominant | 1.28 |
| FZD4 | dominant | 1.24 |
| PROKR2 | dominant | 1.10 |
| TSHR | dominant | 0.91 |
| MC4R | dominant | -0.10 |
| GPR179 | recessive | 1.82 |
| ADGRG1 | recessive | 1.11 |
| TACR3 | recessive | 0.59 |
| MC2R | recessive | 0.41 |
| **GNRHR** | **recessive** | **0.35** |
| LHCGR | recessive | -0.38 |
| KISS1R | recessive | -1.26 |
| FSHR | recessive | -1.91 |

Dominant median 1.26 against recessive median 0.38, Mann-Whitney U = 53, one-sided p = 0.0141, rank-biserial r = 0.66. GNRHR ranks 5th of 16 from least constrained, inside the recessive cluster with the gonadal-axis receptors FSHR, LHCGR and KISS1R, far below CASR and EDNRB where dominant-negative receptor alleles are established.

**Test 3, allele level.** The 8 alleles reported as ER-retained in vitro are not rarer than the 4 that traffic normally (median AF 8.09e-6 against 1.84e-4; Mann-Whitney one-sided U = 11, p = 0.230, rank-biserial 0.31). Their summed frequency is higher (3.71e-3 against 1.90e-3) because the commonest pathogenic allele, Q106R, is itself ER-retained. This test is the weakest of the three: 8 against 4 alleles, with frequencies dominated by founder history, so it can only exclude a large effect.

<i class="fa-triangle-exclamation"></i> One detail cuts the other way. GNRHR pLoF is itself moderately depleted (o/e 0.498, lof_z 2.26) despite pLI 0.021. If that depletion is real rather than an artefact of 14 observed LoF alleles, it points to mild haploinsufficiency, a dominant effect of having no protein, which is the opposite mechanism from sequestration by protein that is present.

{{figure:plot_5.png|caption=Selection-signature tests in gnomAD v4.1. Within GNRHR, predicted loss-of-function alleles are 1.92-fold more depleted than missense (Poisson LRT p = 0.0077), the direction opposite to a dominant-negative missense mechanism. Across 16 GPCR disease genes, GNRHR missense constraint sits inside the recessive cluster (one-sided p = 0.0141). At allele level, ER-retained variants are not rarer than trafficking-competent ones.}}

### <i class="fa-scale-balanced"></i> F12. The wild-type human receptor is itself inefficiently trafficked, which supplies the receptor reserve the threshold model requires

The human GnRH receptor is largely retained intracellularly even with no mutation present. [PMID: 26783137](https://pubmed.ncbi.nlm.nih.gov/26783137/) states that "The hGnRHR is a naturally misfolded protein that is retained mostly in the endoplasmic reticulum; however, this mechanism can be overcome by treatment with several pharmacoperones, therefore, increasing the amount of receptors in the cell membrane." [PMID: 22595961](https://pubmed.ncbi.nlm.nih.gov/22595961/) shows "deletion of residue K(191), a modification that increases trafficking to the plasma membrane", and that constitutively active transmembrane-6 mutants only become detectable after pharmacoperone rescue or that deletion, because quality control otherwise holds them in the ER. [PMID: 15886197](https://pubmed.ncbi.nlm.nih.gov/15886197/) ties the dominant-negative effect to this same trafficking inefficiency and makes it primate-specific through Lys191.

The same property that makes the dominant-negative effect visible in transfected cells argues against it mattering in people. Human GnRHR traffics poorly even when wild type, so a normal gonadotrope already displays a fraction of the receptor it synthesises and still produces normal pulsatile LH. Surface receptor number therefore sits well above the functional threshold, which is what the threshold model in F9 independently derives from clinically normal carriers. A heterozygote that loses half its receptor and a further fraction d to ER sequestration stays above threshold.

This also explains why pharmacoperone rescue works in the E90K knock-in mouse ([PMID: 24324164](https://pubmed.ncbi.nlm.nih.gov/24324164/)) without any heterozygote phenotype: moving a small amount of receptor back to the membrane crosses the threshold from below in a homozygote, while in a heterozygote the threshold was never crossed.

### <i class="fa-magnifying-glass"></i> F13. One reported monoallelic patient is what chance predicts, and published cohorts lack the power to see a real effect

At a carrier frequency of 1.116e-2, the expected number of incidental monoallelic GNRHR carriers in a CHH cohort is as follows.

| Cohort | N | Expected carriers | P(≥1) | P(≥2) | Carriers needed for one-sided p < 0.05 |
|---|---|---|---|---|---|
| PMID:25016926 nCHH only | 110 | 1.23 | 0.71 | 0.35 | 4 |
| PMID:25016926 nCHH + CDGP | 160 | 1.79 | 0.83 | 0.54 | 5 |
| PMID:20696889 GnRH deficiency | 397 | 4.43 | 0.99 | 0.94 | 9 |
| Hypothetical | 1000 | 11.16 | 1.00 | 1.00 | 18 |

Power of a one-sided binomial test at alpha 0.05 against the population carrier rate:

| N | 2-fold enrichment | 3-fold | 5-fold |
|---|---|---|---|
| 110 | 0.23 | 0.50 | 0.87 |
| 397 | 0.53 | 0.92 | 1.00 |
| 1000 | 0.85 | 1.00 | 1.00 |

Posterior that one observed monoallelic case is causal rather than incidental, given P(≥1 by chance in 110) = 0.71: a prior of 0.05 gives 0.07, a prior of 0.25 gives 0.32, a prior of 0.50 gives 0.59. This assumes P(case is causal | a dominant-negative mechanism operates) = 1, which is generous to the hypothesis.

The published cohort data match the chance expectation. [PMID: 25016926](https://pubmed.ncbi.nlm.nih.gov/25016926/) reports that "Eleven IHH patients (10%) carried biallelic GNRHR mutations" and that "One boy with CDGP was heterozygous for the p.Q106R variant, which was not considered to be pathogenic". Every GNRHR-attributed case was biallelic.

The cleanest single pedigree for this question is [PMID: 30575316](https://pubmed.ncbi.nlm.nih.gov/30575316/): a normosmic CHH man homozygous for p.Gly99Glu through maternal uniparental isodisomy of chromosome 4. "SNP array revealed the inheritance of two homologous chromosomes 4 from the mother (maternal heterodisomy; hUPD) with two loss of heterozygosity regions, one of them containing the mutated gene (maternal isodisomy; iUPD)." Only one parent transmitted the allele, and that heterozygous mother is unaffected. That is what a recessive mechanism with no dominant-negative contribution looks like.

The correct reading of the clinical literature is that case counting has never had the power to detect a monoallelic effect, while the population-scale tests that do have power show nothing. Discriminating evidence has to come from carrier-frequency comparison in a cohort of at least 1000 CHH patients against ancestry-matched controls.

{{figure:plot_6.png|caption=Evidentiary weight of a reported monoallelic GNRHR patient. Expected incidental carriers by cohort size at a 1-in-90 carrier frequency, power of a one-sided binomial test to detect carrier enrichment, and the posterior probability that one observed case is causal across priors.}}

---

## Mechanistic model and interpretation

The hypothesis implies a chain from mutation to clinical phenotype. Four steps are supported, one is inferred with no native-tissue evidence, and two are broken at the population level. A parallel branch, operating between two mutant alleles, carries what survives.

```dot
digraph mechanism {
  rankdir=TB;
  "GNRHR missense\nmutation" -> "Misfolded receptor\nprotein";
  "Misfolded receptor\nprotein" -> "ER retention by\nquality control";
  "ER retention by\nquality control" -> "Oligomerization with\nWT receptor" [style=dashed];
  "Oligomerization with\nWT receptor" -> "WT receptor held\nin the ER";
  "WT receptor held\nin the ER" -> "Surface receptor\nbelow 50% in het" [style=dashed];
  "Surface receptor\nbelow 50% in het" -> "Gonadotrope falls\nbelow threshold T" [style=dashed];
  "Gonadotrope falls\nbelow threshold T" -> "Low or apulsatile LH\nfailed puberty";

  "WT receptor held\nin the ER" -> "Two mutant alleles\nin compound het";
  "Two mutant alleles\nin compound het" -> "Severity modulation\n3 of 10 pairs DN";
  "Severity modulation\n3 of 10 pairs DN" -> "Partial vs complete\nCHH phenotype";

  "Primate Lys191\ninsertion" -> "WT hGnRHR traffics\npoorly at baseline";
  "WT hGnRHR traffics\npoorly at baseline" -> "Gonadotrope receptor\nreserve, T < 0.5";
  "Gonadotrope receptor\nreserve, T < 0.5" -> "Heterozygote stays\nabove threshold";
  "Heterozygote stays\nabove threshold" -> "Carrier normal puberty\nand fertility";
}
```

**Step 1, mutation to misfolded protein. Strong.** Established for the characterised allele set across multiple laboratories and in vivo for E90K.

**Step 2, misfolded protein to ER retention. Strong.** Confirmed morphologically and functionally in cells, and confirmed in the E90K knock-in mouse where pharmacoperone treatment moves the receptor from the ER to the plasma membrane.

**Step 3, ER retention to oligomerization with wild type. Inferred.** The oligomerization requirement is demonstrated indirectly: human and mouse mutants exert a dominant-negative effect on rat wild-type sequence, which the authors read as showing rat wild type retains the ability to oligomerize. No direct demonstration of GnRHR oligomerization in native gonadotropes was retrieved by PubMed search on 2026-12-05 (query 4 in the search log, zero hits). This is a genuine gap in the chain.

**Step 4, wild-type retention to surface receptor below 50% in a heterozygote. Broken at the population level.** The cell data establish that the effect exists; the population data establish it does not reach the clinic. The threshold model quantifies the reconciliation: carriers being normal forces d ≤ 1 - 2T, so any dominant-negative strength up to that bound is absorbed.

**Step 5, below-50% surface receptor to gonadotrope dysfunction. Broken.** Human gonadotropes have receptor reserve. The wild-type human receptor is itself largely ER-retained and gonadotropes still make normal pulsatile LH, so the surface pool sits above threshold with room to spare.

**Step 6, gonadotrope dysfunction to clinical phenotype. Strong, but only for biallelic genotypes.** Biallelic GNRHR genotypes produce the phenotype at 10% in a normosmic IHH cohort, with a genotype-severity relationship and documented reversibility.

The parallel branch is where the hypothesis survives. When both alleles are mutant, the dominant-negative term operates between two mutant proteins, and co-expression of 10 pairs gave a dominant-negative outcome in 3. Two of those three contain L314X, a truncation that still makes protein, which predicts that alleles producing stable misfolded protein are the ones where the term matters, and alleles producing none are not.

### Claim status summary

| Claim | Status | Basis |
|---|---|---|
| Human GnRHR disease mutants misfold and are ER-retained | <i class="fa-circle-check"></i> Established | In vitro across laboratories; confirmed in vivo for E90K |
| Pharmacoperones rescue trafficking of misfolded mutants | <i class="fa-circle-check"></i> Established | In vitro and in the E90K knock-in mouse with restored spermatogenesis |
| Misfolded mutants retain wild-type receptor in the ER in cells | <i class="fa-circle-check"></i> Established | PMID:15105440, reproduced in the species comparison of PMID:15886197 |
| The effect depends on trafficking efficiency and is primate-restricted | <i class="fa-circle-check"></i> Established | PMID:15886197, mapped to Ser216 and Lys191 |
| GnRHR oligomerizes in native gonadotropes | <i class="fa-circle-question"></i> Speculative | Inferred from cross-species DN transfer; no direct native evidence retrieved on 2026-12-05 |
| A single misfolding allele reduces gonadotrope function below threshold | <i class="fa-circle-xmark"></i> Contradicted | Carrier frequency 1 in 90, penetrance ceiling 8.96e-4, recessive selection signature, recessive knock-in mouse |
| Heterozygous carriers are at measurably increased CHH risk | <i class="fa-circle-xmark"></i> Contradicted | Pedigrees, cohort counts matching chance, founder populations with no excess |
| The DN term modulates severity between two mutant alleles | <i class="fa-lightbulb"></i> Emerging | 3 of 10 pairs in COS-7; no patient-level confirmation |
| GNRHR has mild haploinsufficiency | <i class="fa-circle-question"></i> Speculative | lof_z 2.26 against pLI 0.021 on 14 observed LoF alleles |

---

## Evidence base

### Papers supporting the cellular mechanism

[PMID: 15105440](https://pubmed.ncbi.nlm.nih.gov/15105440/) is the seed support and the strongest direct evidence for the hypothesis. It establishes that "the dominant-negative effect, which occurs for human (but not for rodent) GnRHR, results from WT receptor retention in the endoplasmic reticulum by mislocalized mutants", using E90K, L266R and S168R chosen because they are fully, partially and non-rescuable by a pharmacological chaperone. The limitation is built into the design: co-transfection sets mutant:wild-type stoichiometry by plasmid dose, not by gene dosage.

[PMID: 15886197](https://pubmed.ncbi.nlm.nih.gov/15886197/) both strengthens and bounds the mechanism. It establishes "the relation between the DN effect and altered receptor trafficking" and explains the human-specific susceptibility through the primate-unique Lys191 insertion. Read as support, it gives the effect a mechanism. Read as a limit, it makes the effect a continuous quantity that can be large in a transfected cell and negligible in a gonadotrope.

[PMID: 22595961](https://pubmed.ncbi.nlm.nih.gov/22595961/) and [PMID: 26783137](https://pubmed.ncbi.nlm.nih.gov/26783137/) establish the baseline: the human receptor is already mostly ER-retained without any mutation, and a single-residue deletion raises its trafficking. These two papers supply the physiological premise the threshold model needs, and they turn the same property that creates the dominant-negative susceptibility into the reason it does not matter in carriers.

### Papers refuting the heterozygote clause

[PMID: 11318785](https://pubmed.ncbi.nlm.nih.gov/11318785/) is the seed refutation: "Both parents and an unaffected brother were heterozygous carriers of one mutant allele". [PMID: 10999776](https://pubmed.ncbi.nlm.nih.gov/10999776/) generalises it: "Heterozygous patients with GnRHR mutations had normal pubertal development and fertility."

[PMID: 24324164](https://pubmed.ncbi.nlm.nih.gov/24324164/) is the strongest single refutation in the literature, because it tests the same allele in an animal: "This recessive mutation (GnRHR E(90)K) causes hypogonadotropic hypogonadism (failed puberty associated with low or apulsatile luteinizing hormone) in both humans and in the mouse model described." The same paper confirms the misfolding step with "pulsatile pharmacoperone therapy restores E(90)K from ER retention to the plasma membrane", so it separates the two halves of the hypothesis cleanly.

[PMID: 30575316](https://pubmed.ncbi.nlm.nih.gov/30575316/) is the cleanest natural experiment: a patient affected only because maternal uniparental isodisomy made a single allele homozygous, with the transmitting heterozygous mother unaffected.

[PMID: 25016926](https://pubmed.ncbi.nlm.nih.gov/25016926/) provides the cohort arithmetic: 11 of 110 biallelic, one heterozygous Q106R boy with constitutional delay judged non-pathogenic. That single carrier is what chance produces at a carrier frequency of 1 in 90.

### Papers supporting the competing oligogenic model

[PMID: 28611058](https://pubmed.ncbi.nlm.nih.gov/28611058/) supplies the alternative explanation for the exact observation the seed hypothesis addresses: the one monoallelic GNRHR patient in 40 also carried a heterozygous PROKR2 mutation, "thus suggesting a possible role of synergistic heterozygosity". [PMID: 20696889](https://pubmed.ncbi.nlm.nih.gov/20696889/) establishes the frequency in the largest cohort with controls: "oligogenicity in isolated GnRH deficiency was as frequent as homozygosity/compound heterozygosity at a single locus (2.5%)". [PMID: 34539727](https://pubmed.ncbi.nlm.nih.gov/34539727/) and [PMID: 38148819](https://pubmed.ncbi.nlm.nih.gov/38148819/) extend the pattern to PROKR2 and to digenic CHD7/SMCHD1.

[PMID: 33968656](https://pubmed.ncbi.nlm.nih.gov/33968656/) challenges the hypothesis on specificity: R240Q "has no effect on the expression of mRNA and protein, whereas damaged ERK1/2 activation and inositol triphosphate/calcium signaling", so a recurrently reported heterozygous allele acts outside the ER-retention mechanism entirely.

### Papers supporting the restricted version

[PMID: 15728205](https://pubmed.ncbi.nlm.nih.gov/15728205/) is the one paper that tests the hypothesis in the configuration where it survives. Co-expression of 10 mutant pairs gave three distinct outcomes, with the dominant-negative outcome in 3 pairs, and the authors state that patient phenotype "appears to be dictated by both the contribution from each mutant and a dominant-negative effect".

[PMID: 20389088](https://pubmed.ncbi.nlm.nih.gov/20389088/) and [PMID: 38437850](https://pubmed.ncbi.nlm.nih.gov/38437850/) frame the clinical context the restricted model has to fit. The first establishes that Q106R and R262Q "comprise nearly half of the identified alleles" and that Q106R homozygosity "may be reversible in patients with IHH". The second reports that individuals with CHH reversal "had a significantly higher rate of rare variants in GNRHR than did those without reversal (nine [12%] of 75 vs three [3%] of 95; p=0·025)", which is consistent with GNRHR genotypes sitting near a threshold rather than well below it.

---

## Limitations and knowledge gaps

### Limitations of this analysis

The penetrance ceiling in F1 depends on two inputs that carry uncertainty. The pooled pathogenic allele frequency Q = 5.61e-3 assumes the published allele set is complete; novel misfolding alleles would raise Q and tighten the ceiling further, so the direction of this error favours the refutation. The GNRHR-attributable normosmic CHH prevalence of 1 in 100,000 is the most generous figure available and is itself poorly measured.

The cohort power calculations in F13 assume that cohort ancestry matches the gnomAD pooled frequency. Q106R varies 140-fold across ancestries, so a real analysis needs ancestry-matched controls. The Bayes posterior assumes P(case is causal | a dominant-negative mechanism operates) = 1; any penetrance below 1 lowers the posterior further.

Test 1 of F11 compares missense obs/exp, which is diluted by neutral missense across the whole coding sequence, against pLoF obs/exp, which is not. Test 2 exists to control for that, because the same dilution applies to every gene in both groups, but the control is indirect, and the dominant/recessive class assignment for the 16 genes was made by the analyst from published disease mechanism rather than from a curated source. Test 3 is underpowered at 8 against 4 alleles.

The topology test cannot be powered from ClinVar, which holds one benign GNRHR missense record. That result is a dataset-level absence as much as a biological negative.

MedGen was a partial failure and contributed nothing to the inheritance-mode assessment. OMIM, ClinicalTrials.gov, GTEx, the Human Protein Atlas and pituitary single-cell atlases were not queried, and no claim in this report depends on them. No fallback from a failed analysis to literature synthesis occurred at any point; the one partial failure and one rate-limit error are recorded in the artifact bundle with their fixes.

The restricted hypothesis, that the dominant-negative term modulates severity between two mutant alleles, rests on a single COS-7 co-transfection study with 10 allele pairs. It has no patient-level confirmation and should be recorded as emerging.

### Knowledge gaps

**G1. GnRHR oligomerization in native gonadotropes has never been demonstrated.** The chain step from mutant ER retention to wild-type sequestration requires the two receptor copies to physically associate. All evidence is from transfected heterologous cells, with oligomerization inferred from the cross-species transfer of the dominant-negative effect to rat wild-type sequence. Checked by PubMed query 4 (`GnRH receptor oligomerization dimerization gonadotrope native pituitary`, 2026-12-05, zero hits). Resolved by co-immunoprecipitation or FRET/BRET in primary gonadotropes or a gonadotrope line expressing both alleles at endogenous level.

**G2. Gonadotrope receptor reserve has no published number.** The threshold model derives T < 0.5 from the clinical normality of carriers, but no measurement of how many surface GnRH receptors a gonadotrope needs for normal pulsatile LH exists in the retrieved literature. Checked three times by PubMed queries 9, 10 and 13 (2026-12-05, all zero hits). This is the largest missing quantity in the chain.

**G3. No humanised GNRHR knock-in heterozygote exists.** The only in vivo test used the mouse receptor background, which [PMID: 15886197](https://pubmed.ncbi.nlm.nih.gov/15886197/) identifies as partly resistant to the dominant-negative effect. This gap means the mouse evidence against the hypothesis is weaker than it looks, and the population evidence carries the refutation.

**G4. No patient-level comparison of a dominant-negative GPCR mechanism was retrieved.** The vasopressin V2 receptor is the obvious comparator. Checked by PubMed queries 11 and 12 (2026-12-05, both zero hits). Without a worked comparator it is harder to calibrate what a genuine dominant-negative GPCR disease looks like at the population level.

**G5. ClinVar records no mode of inheritance for any GNRHR allele.** Zero `ModeOfInheritance` and zero `Zygosity` elements across 333 kB of VCV XML for Q106R, R262Q, E90K and L266R (db=clinvar, `GNRHR[gene]`, 255 records, 2026-12-05).

**G6. ClinGen has never curated GNRHR.** Zero curations among 3741 over 3088 genes (export file created 2026-12-05). The ALTERNATIVE status of this hypothesis cannot be resolved by deferring to an expert panel, because none exists for this gene. This is the highest-value curation lead from the run.

**G7. The benign missense set for GNRHR has one record.** ClinVar holds 30 P/LP missense and 1 B/LB missense, so no topology or constraint test using a neutral comparison set can be powered from ClinVar alone (Fisher p = 0.484, binomial p = 0.168).

**G8. The lof_z 2.26 against pLI 0.021 discrepancy is unresolved.** GNRHR pLoF depletion (o/e 0.498) is stronger than a purely recessive gene needs, on only 14 observed LoF alleles. If real, it points to mild haploinsufficiency.

**G9. The compound-heterozygote dominant-negative claim has no patient-level test.** The 3-of-10 pair result is from COS-7 co-transfection. Whether the dominant-negative term predicts severity in patients carrying those exact allele pairs has not been tested.

**G10. Pharmacoperone mechanism in a heterozygous context is untested.** Pharmacoperone rescue is established in homozygotes in vitro and in the E90K mouse. Whether a pharmacoperone changes anything in a heterozygote, which the hypothesis predicts it should if sequestration is operating, has not been measured. ClinicalTrials.gov was not queried in this run, so no statement about human pharmacoperone trials is made.

---

## Alternative models

| Model | Relation to seed hypothesis | Evidence | Assessment |
|---|---|---|---|
| **Residual-function threshold (biallelic hypomorphs)** | Alternative, and the better-supported explanation | Biallelic genotypes in 11/110 normosmic IHH ([PMID: 25016926](https://pubmed.ncbi.nlm.nih.gov/25016926/)); Q106R homozygotes at HWE expectation; reversal in 10-15% of male CHH favoured by GNRHR variants ([PMID: 38437850](https://pubmed.ncbi.nlm.nih.gov/38437850/)) | <i class="fa-circle-check"></i> Explains the data more parsimoniously. Requires only that two hypomorphic alleles drop function below a threshold with reserve above it |
| **Oligogenic synergistic heterozygosity** | Alternative explanation for exactly the observation the seed hypothesis addresses | One GNRHR+PROKR2 double heterozygote in 40 nCHH ([PMID: 28611058](https://pubmed.ncbi.nlm.nih.gov/28611058/)); oligogenicity at 2.5% in 397 patients against 179 controls ([PMID: 20696889](https://pubmed.ncbi.nlm.nih.gov/20696889/)); digenic CHD7/SMCHD1 ([PMID: 38148819](https://pubmed.ncbi.nlm.nih.gov/38148819/)); PROKR2 penetrance resolved oligogenically ([PMID: 34539727](https://pubmed.ncbi.nlm.nih.gov/34539727/)) | <i class="fa-circle-check"></i> Directly competes and wins for monoallelic patients. PROKR2 is ClinGen Definitive AD, so a genuine dominant partner exists |
| **Signalling-defective alleles with normal trafficking** | Parallel mechanism, outside the seed hypothesis | R240Q has normal mRNA and protein with impaired ERK1/2 and IP3/Ca²⁺ signalling ([PMID: 33968656](https://pubmed.ncbi.nlm.nih.gov/33968656/)) | <i class="fa-circle-check"></i> Establishes that the allelic spectrum is wider than misfolding. Any mechanism claim must specify which alleles it covers |
| **Mild haploinsufficiency** | Alternative dominant mechanism, opposite direction | GNRHR lof_z 2.26, pLoF o/e 0.498 on 14 observed alleles, despite pLI 0.021 | <i class="fa-circle-question"></i> Untested. Small counts; would predict LH abnormalities in LoF heterozygotes, which has not been measured |
| **Baseline wild-type ER retention as a permissive condition** | Upstream cause of the seed hypothesis's own mechanism | Human GnRHR "is a naturally misfolded protein that is retained mostly in the endoplasmic reticulum" ([PMID: 26783137](https://pubmed.ncbi.nlm.nih.gov/26783137/)); Lys191 deletion raises trafficking ([PMID: 22595961](https://pubmed.ncbi.nlm.nih.gov/22595961/)) | <i class="fa-circle-check"></i> Explains both why the effect is visible in human cells and why it is inert in human carriers. The same property creates the susceptibility and the reserve that absorbs it |
| **Dominant-negative severity modulation inside compound heterozygotes** | Restricted version of the seed hypothesis | 3 of 10 mutant pairs dominant-negative, 2 containing L314X ([PMID: 15728205](https://pubmed.ncbi.nlm.nih.gov/15728205/)) | <i class="fa-lightbulb"></i> The surviving niche. Emerging, with no patient-level test |

---

## Data and tool use

### Sources

| Source | Accession / URI | Version / snapshot | Retrieved | Status | Query and filters | Resolved and relevant |
|---|---|---|---|---|---|---|
| gnomAD | `POST https://gnomad.broadinstitute.org/api` | v4.1, `gnomad_r4`, GRCh38 | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | `gene(gene_symbol:"GNRHR", reference_genome:GRCh38){ gnomad_constraint, variants(dataset: gnomad_r4) }`; 1117 variants, ENSG00000109163, ENST00000226413 | Yes, yes |
| gnomAD | same endpoint | v4.1 | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | `variant(variantId:"4-67754019-T-C", dataset: gnomad_r4)` and 3 others; ancestry strata returned | Yes, yes |
| gnomAD | same endpoint | v4.1 | 2026-12-05 | <i class="fa-triangle-exclamation"></i> Accessed after a rate-limit failure | One aliased query `g0..g15: gene(gene_symbol:"<16 GPCR genes>"){ gnomad_constraint }`; 16 requested, 16 returned. 16 separate POSTs had returned HTTP 429 | Yes, yes |
| ClinVar | `eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=GNRHR[gene]` | live | 2026-12-05 | <i class="fa-circle-check"></i> Accessed; <i class="fa-circle-xmark"></i> negative for inheritance mode | 255 records, esummary for all, efetch rettype=vcv for 4. 0 `ModeOfInheritance`, 0 `Zygosity` across 333 kB of XML | Yes, yes |
| GenCC | `https://search.thegencc.org/download/action/submissions-export-tsv` | live export | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | 27,536,251 bytes, 31,856 rows, filter `gene_symbol == "GNRHR"`, 4 submissions | Yes, yes |
| ClinGen | `https://search.clinicalgenome.org/kb/gene-validity/download` | file created 2026-12-05 | 2026-12-05 | <i class="fa-circle-check"></i> Accessed; <i class="fa-circle-xmark"></i> negative for GNRHR | HTTP 200, 1,142,450 bytes, 3747 lines, parsed with skiprows=4, filter `GENE SYMBOL == "GNRHR"`. 0 curations | Yes, yes |
| UniProt | `https://rest.uniprot.org/uniprotkb/P30968.json` | entry v221, sequence v1 | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | Full entry; 328 aa, 7 TM helices, Transmembrane and Topological domain features | Yes, yes |
| MedGen | `esearch.fcgi?db=medgen&term=Hypogonadotropic hypogonadism 7 with or without anosmia` | live | 2026-12-05 | <i class="fa-triangle-exclamation"></i> **Partial failure** | 20 UIDs returned, none matching the HH7 concept; efetch on the top hit contained no inheritance string and no HP term. Not used as evidence for inheritance mode | Resolved but off-target |
| Ensembl REST | `https://rest.ensembl.org/lookup/symbol/homo_sapiens/GNRHR` | live | 2026-12-05 | <i class="fa-circle-check"></i> Accessed, preflight only | HTTP 200, ENSG00000109163, chr4, strand -1. Not used for a claim | Yes, preflight |
| MyVariant.info | `https://myvariant.info/v1/query?q=GNRHR&size=1` | live | 2026-12-05 | <i class="fa-circle-check"></i> Accessed, preflight only | HTTP 200. Not used for a claim | Yes, preflight |
| PubMed | `search_pubmed` (NCBI E-utils backed) | live | 2026-12-05 | <i class="fa-circle-check"></i> Accessed | 16 queries, 50 papers reviewed, 6 zero-hit queries | Yes, yes |
| OMIM | - | - | - | <i class="fa-circle-xmark"></i> **Not accessed** (API key required) | No query issued. The HH7 phenotype MIM number is cited from the disease name only | Not attempted |
| ClinicalTrials.gov | - | - | - | <i class="fa-circle-xmark"></i> **Not accessed** | No query issued. No claim about trials is made in this report | Not attempted |
| GTEx, Human Protein Atlas, pituitary single-cell atlases | - | - | - | <i class="fa-circle-xmark"></i> **Not accessed** | No query issued. This report makes no claim about GNRHR expression level or gonadotrope co-expression stoichiometry | Not attempted |

### Negative PubMed searches

Six queries returned zero hits. These are recorded as genuine negative results of this search tool on 2026-12-05, with exact query text, and are not a claim that no such literature exists anywhere.

1. `GnRH receptor oligomerization dimerization gonadotrope native pituitary` (query 4). No paper showing GnRHR oligomerisation in native gonadotropes.
2. `hypogonadotropic hypogonadism reversal GNRHR Q106R homozygous incomplete penetrance threshold` (query 6). Too specific; reformulated as query 7, which returned 12 hits.
3. `GnRH receptor number gonadotrope receptor reserve LH secretion threshold` (query 9). No paper quantifying gonadotrope GnRHR reserve.
4. `Gnrhr hypomorphic mouse residual receptor expression fertility` (query 10). No allelic-series mouse quantifying the receptor threshold.
5. `dominant-negative GPCR mutant endoplasmic reticulum retention patients vasopressin V2 receptor nephrogenic diabetes insipidus` (query 11), reformulated as `dominant negative vasopressin V2 receptor mutant oligomerization retention` (query 12). No patient-level comparison case of a dominant-negative GPCR.
6. `gonadotrope GnRH receptor spare receptors LH secretion dose response desensitization` (query 13). Third failed attempt at the gonadotrope receptor-reserve gap.

Queries 9, 10 and 13 all target the same gap. Three independent attempts failed, which makes gonadotrope receptor reserve the largest missing number in the mechanistic chain.

### Analyses

| ID | Analysis | Input | Method | Output artifact | Outcome |
|---|---|---|---|---|---|
| A1 | gnomAD population genetics | gnomAD v4.1 GraphQL, 16 characterised alleles | HWE homozygote prediction, two-sided Poisson test, penetrance ceiling, mutation-selection balance, ancestry stratification | `data/T1_gnomad_v41_gnrhr_misfolding_alleles.csv`, `data/T2_gnomad_v41_ancestry_stratified.csv`, `figures/F1_popgen_penetrance_ceiling.png`, `code/A1_gnomad_popgen.py` | <i class="fa-circle-check"></i> Succeeded |
| A2 | Curated source retrieval | GenCC TSV export, ClinVar esearch/esummary/efetch | Paged esearch 500 at a time, batched esummary 200 at a time with 0.34 s sleeps, VCV XML element parsing | `data/T3_gencc_gnrhr_submissions.tsv`, `data/T4_clinvar_gnrhr_characterised_alleles.csv`, `code/A2_clinvar_gencc_medgen_sources.py` | <i class="fa-circle-check"></i> Succeeded |
| A2-MedGen | MedGen inheritance lookup | MedGen esearch/efetch | Free-text concept search | Documented in `logs/search_log.md` | <i class="fa-triangle-exclamation"></i> **Partial failure.** Concept not retrieved; not used as evidence |
| A3a | Topology enrichment test | UniProt P30968 features, ClinVar missense classifications | Binomial test of P/LP TM fraction against 0.430 baseline; Fisher exact P/LP vs B/LB | `data/T5_topology_and_mutant_pairs.csv`, `figures/F2_topology_negative_result.png`, `code/A3_topology_and_threshold_model.py` | <i class="fa-circle-check"></i> Succeeded, <i class="fa-circle-xmark"></i> negative and unpowered |
| A3b | Genotype-function threshold model | d, m, T parameters; carrier-normal constraint | 120 x 120 grid, analytic bound d ≤ 1 - 2T | `figures/F3_threshold_model_and_ancestry.png` | <i class="fa-circle-check"></i> Succeeded |
| A4 | ClinGen gene validity | ClinGen export | `pd.read_csv(skiprows=4)`, drop `+++` separator rows, filter 20-gene CHH panel | `data/T6_clingen_chh_panel.csv`, `figures/F4_clingen_chh_panel.png`, `code/A4_clingen_gene_validity.py` | <i class="fa-circle-check"></i> Succeeded |
| A5a | pLoF vs missense depletion | gnomAD v4.1 GNRHR constraint | Poisson likelihood-ratio test of a shared depletion ratio, df 1 | `data/T7_gnomad_constraint_gpcr_mechanism_classes.csv`, `figures/F5_selection_signature_tests.png`, `code/A5_selection_signature.py` | <i class="fa-circle-check"></i> Succeeded, p = 0.0077 |
| A5b | Cross-gene missense constraint | gnomAD v4.1, 16 GPCR genes | Mann-Whitney U one-sided, rank-biserial effect size | same as A5a | <i class="fa-circle-check"></i> Succeeded, p = 0.0141 |
| A5c | Allele-level selection on ER-retained variants | gnomAD AF (T1), ER-retention flags (T5) | Mann-Whitney U one-sided | same as A5a | <i class="fa-circle-check"></i> Succeeded, <i class="fa-circle-xmark"></i> not significant (p = 0.230), underpowered |
| A6 | Cohort power and incidental carriers | Q = 5.6117e-3 from A1; cohort sizes from PMID:25016926 and PMID:20696889 | Poisson tail probabilities, one-sided binomial power at alpha 0.05, Bayes posterior with P(causal given DN operates) = 1 | `data/T8_cohort_power_and_incidental_carriers.csv`, `figures/F6_cohort_power_and_posterior.png`, `code/A6_cohort_power.py` | <i class="fa-circle-check"></i> Succeeded |
| S2 | GTEx / HPA gonadotrope expression | - | - | - | <i class="fa-circle-xmark"></i> **Skipped.** No claim about expression level is made |
| S3 | ClinicalTrials.gov pharmacoperone trials | - | - | - | <i class="fa-circle-xmark"></i> **Skipped.** No claim about trials is made |

Totals: 9 succeeded, 1 partial, 0 failed, 2 skipped. No fallback from a failed analysis to literature synthesis or model knowledge occurred.

### Environment and reproducibility

All analyses ran in the OpenScientist `execute_code` sandbox on Python 3.12 with pandas, numpy, scipy, matplotlib and requests. Importable modules are restricted to an allow list; `urllib.request`, `io` and `hashlib` were blocked, which is why all HTTP goes through `requests` and all checksums were computed host-side with `sha256sum`. The sandbox filesystem does not persist between calls, so every script refetches its inputs within a single process and each file in `code/` is self-contained.

No credentials were used. Every endpoint is public HTTPS. No controlled-access or patient-level data was accessed or bundled. Large raw downloads (the 27 MB GenCC export, the 1.1 MB ClinGen export) are not bundled; their stable URIs, byte counts, retrieval dates and the exact filters applied are recorded instead, together with the small derived tables that substitute for them.

All six scripts are deterministic. The only randomness is display jitter in panel 3 of F5, which uses `numpy.default_rng(0)` and affects rendering only. Expected drift on replay: gnomAD v4.1 is a frozen release and should return identical numbers; ClinVar, GenCC and ClinGen are live and will drift as submissions accumulate, so the retrieval date and file byte counts are recorded for each.

---

## Proposed follow-up experiments and actions

**1. <i class="fa-dna"></i> Carrier-frequency comparison in a CHH cohort of at least 1000 against ancestry-matched controls.** This is the discriminating test the published literature has never had the power to run. Power at N = 1000 is 0.85 for a two-fold carrier enrichment and 1.00 for three-fold, against 0.23 and 0.50 at N = 110. Stratify by ancestry, because Q106R ranges 140-fold across populations and the Ashkenazi Jewish carrier frequency of 1 in 80 would otherwise dominate any unmatched comparison. Expected result under the seed hypothesis: monoallelic carrier frequency in patients significantly above 1.116e-2. Expected result under the threshold-plus-oligogenic model: no difference, with the monoallelic patients carrying a second hit in another CHH gene on sequencing.

**2. <i class="fa-flask"></i> Humanised GNRHR knock-in mouse, heterozygous for a misfolding allele.** The existing E90K knock-in uses the mouse receptor background, which [PMID: 15886197](https://pubmed.ncbi.nlm.nih.gov/15886197/) identifies as resistant. Replace the mouse coding sequence with human GNRHR carrying E90K on one allele and human wild type on the other, then measure surface receptor density in isolated gonadotropes, LH pulse amplitude and frequency, and fertility. Expected result under the seed hypothesis: surface receptor below 50% of the human-wild-type control with measurable LH changes. Expected result otherwise: surface receptor near 50%, normal LH.

**3. <i class="fa-microscope"></i> Direct oligomerization measurement in native gonadotropes.** BRET or FRET between differentially tagged wild-type and E90K human GnRHR expressed from endogenous-level promoters in a gonadotrope line, with the pharmacoperone IN3 as the perturbation. This closes G1, the one step of the causal chain with no direct evidence. Expected result under the seed hypothesis: a BRET signal that falls on pharmacoperone treatment as the mutant leaves the ER.

**4. <i class="fa-heart-pulse"></i> Quantify gonadotrope receptor reserve.** A GnRHR allelic series in mouse (homozygous null, hypomorph, one wild-type allele, two wild-type alleles, and an overexpressing allele) with surface receptor quantification and frequent-sampling LH pulsatility at each dosage. This measures T directly and converts the threshold model from a bounded inference into a calibrated prediction. Three PubMed queries failed to find this number.

**5. <i class="fa-vial"></i> Compound-heterozygote genotype-phenotype test in patients.** Pool CHH cohorts to assemble enough carriers of the specific allele pairs tested in COS-7, then compare phenotype severity between the three cell-assay classes: dominant-negative (L314X/Q106R, Q106R+S217R/R262Q, L314X/R262Q), additive (R262Q/Q106R, N10K/Q106R, R262Q/Y284C) and active predominant (Q106R/L266R, A171T/Q106R, T32I/C200Y, R262Q/A129D). Stratify on testicular volume, basal gonadotropins, inhibin B and reversal status. Expected result under the restricted hypothesis: dominant-negative pairs show the most complete phenotype and the lowest reversal rate. This is the test that would move the hypothesis from emerging to established within its restricted scope.

**6. <i class="fa-pills"></i> Pharmacoperone response as a mechanistic readout in heterozygotes.** If sequestration operates, a pharmacoperone should raise surface receptor in a heterozygous gonadotrope by more than the mutant allele's own contribution, because it also releases trapped wild type. Measure this in the humanised heterozygous model from experiment 2. A null result confirms that nothing wild-type is being held.

**7. <i class="fa-database"></i> Request a ClinGen gene-disease validity curation for GNRHR.** No expert panel has ruled on this gene, while ANOS1, PROK2, PROKR2, FGFR1, FGF8, CHD7 and SOX10 are all curated. A curation would settle whether the Ambry Limited AD and Orphanet Supportive AD assertions survive expert review.

---

## Discriminating tests ranked by efficiency

| Rank | Test | Distinguishes | Cost | Expected result if the seed hypothesis is right |
|---|---|---|---|---|
| 1 | Carrier frequency in 1000 CHH patients vs ancestry-matched controls | Seed hypothesis vs threshold + oligogenic | Low (reuses existing sequencing) | Carrier frequency significantly above 1.116e-2 |
| 2 | Compound-heterozygote genotype-phenotype stratification | Restricted seed hypothesis vs pure additive | Low (reuses existing cohorts) | DN pairs most severe, lowest reversal rate |
| 3 | BRET/FRET oligomerization in gonadotropes | Closes G1, the inferred chain step | Moderate | Signal present, falls on pharmacoperone treatment |
| 4 | Humanised GNRHR knock-in heterozygote | Seed hypothesis vs species artefact | High | Surface receptor below 50%, LH changes |
| 5 | GnRHR allelic series with LH pulsatility | Measures T, closes G2 | High | Not a direct test of the hypothesis, but calibrates every threshold argument |
| 6 | Pharmacoperone response in a heterozygote | Confirms or excludes active sequestration | High (requires test 4) | Surface receptor gain exceeds the mutant allele's own contribution |

---

## Curation leads

These are leads requiring curator verification, not finalised KB entries.

### Candidate status change

<i class="fa-arrow-right"></i> Keep `dominant_negative_er_retention` as **ALTERNATIVE** but add an explicit subtype restriction: "operates between two mutant alleles in compound heterozygotes; refuted as a cause of disease in heterozygous carriers". Add a `scope` field naming the compound-heterozygote context and a `refuted_claim` field holding the heterozygote clause with the population-genetic evidence attached.

### Candidate evidence references with snippets to verify

| PMID | Direction | Snippet to verify |
|---|---|---|
| 24324164 | REFUTE (in vivo, heterozygote clause) | "This recessive mutation (GnRHR E(90)K) causes hypogonadotropic hypogonadism (failed puberty associated with low or apulsatile luteinizing hormone) in both humans and in the mouse model described." |
| 15886197 | QUALIFY (scope restriction) | "Rat WT retains the ability to oligomerize (since human and mouse mutants exert a DN effect on rat (r) WT sequence) but, unlike human or mouse, escapes the DN effect of GnRH receptor (Gn-RHR) mutants because rGnRHR mutants route to the plasma membrane with higher efficiency than mouse or human mutants." |
| 15728205 | SUPPORT (restricted to compound heterozygotes) | "an active predominant effect (Q106R/L266R, A171T/Q106R, T32I/C200Y, and R262Q/A129D mutant GnRHR pairs), an additive effect (R262Q/Q106R, N10K/Q106R, and R262Q/Y284C human GnRHR pairs), or a dominant-negative effect (L314X((stop))/Q106R, Q106R+S217R/R262Q, and L314X((stop))/R262Q GnRHRs)." |
| 25016926 | REFUTE (human clinical) | "One boy with CDGP was heterozygous for the p.Q106R variant, which was not considered to be pathogenic." |
| 28611058 | COMPETING (oligogenic) | "One patient had a heterozygous GNRHR mutation associated with a heterozygous PROKR2 mutation, thus suggesting a possible role of synergistic heterozygosity in the pathogenesis of the disorder." |
| 33968656 | REFUTE (specificity) | "The GNRHR RSV has no effect on the expression of mRNA and protein, whereas damaged ERK1/2 activation and inositol triphosphate/calcium signaling." |
| 30575316 | REFUTE (natural experiment) | "SNP array revealed the inheritance of two homologous chromosomes 4 from the mother (maternal heterodisomy; hUPD) with two loss of heterozygosity regions, one of them containing the mutated gene (maternal isodisomy; iUPD)." |
| 26783137 | QUALIFY (receptor reserve premise) | "The hGnRHR is a naturally misfolded protein that is retained mostly in the endoplasmic reticulum; however, this mechanism can be overcome by treatment with several pharmacoperones, therefore, increasing the amount of receptors in the cell membrane." |
| 20696889 | COMPETING (oligogenic frequency) | "oligogenicity in isolated GnRH deficiency was as frequent as homozygosity/compound heterozygosity at a single locus (2.5%)" |
| 10999776 | REFUTE (carrier phenotype) | "Heterozygous patients with GnRHR mutations had normal pubertal development and fertility." |
| 22595961 | QUALIFY (baseline trafficking) | "deletion of residue K(191), a modification that increases trafficking to the plasma membrane" |

### Candidate pathophysiology nodes

`GNRHR misfolding`, `ER quality control retention`, `GnRHR oligomerization` (mark unconfirmed in native tissue), `wild-type receptor sequestration`, `gonadotrope surface receptor density`, `gonadotrope signalling threshold`, `pulsatile LH secretion`, `pharmacoperone-mediated trafficking rescue`, `compound-heterozygote allele interaction`.

### Candidate edges

| Edge | Confidence | Note |
|---|---|---|
| `GNRHR missense` → `misfolded protein` | High | Established in vitro and in vivo |
| `misfolded protein` → `ER retention` | High | Established |
| `ER retention` → `GnRHR oligomerization` | Low | <i class="fa-circle-question"></i> No native-tissue evidence; flag as unconfirmed |
| `GnRHR oligomerization` → `wild-type sequestration` | Moderate | In transfected cells only |
| `wild-type sequestration` → `gonadotrope dysfunction in heterozygote` | <i class="fa-circle-xmark"></i> Refuted | Add as a negative edge with the population evidence |
| `compound-heterozygote allele interaction` → `phenotype severity` | Moderate | 3 of 10 pairs; no patient-level test |
| `primate Lys191 insertion` → `baseline wild-type ER retention` | High | Upstream permissive condition |
| `baseline wild-type ER retention` → `gonadotrope receptor reserve` | Moderate | Inferred; the reserve itself is unquantified |

### Candidate ontology terms

- Cell type: **CL:0000720** (gonadotroph)
- Processes: **GO:0006621** (protein retention in ER lumen), **GO:0071712** (ER-associated misfolded protein catabolic process), **GO:0072659** (protein localization to plasma membrane), **GO:0032274** (gonadotropin secretion), **GO:0051260** (protein homooligomerization)
- Phenotypes: **HP:0000044** (hypogonadotropic hypogonadism), **HP:0000458** (anosmia)

### Candidate source-absence records

| Record | Database and version | Query | Date | Result |
|---|---|---|---|---|
| No ClinGen gene-disease validity curation for GNRHR | ClinGen gene-validity export, file created 2026-12-05 | `GENE SYMBOL == "GNRHR"` over 3741 curations and 3088 genes | 2026-12-05 | 0 curations |
| No ClinVar submitted mode of inheritance for GNRHR alleles | ClinVar via E-utils, live | `GNRHR[gene]`, efetch rettype=vcv for Q106R, R262Q, E90K, L266R | 2026-12-05 | 0 `ModeOfInheritance`, 0 `Zygosity` across 333 kB XML |
| No published demonstration of GnRHR oligomerization in native gonadotropes retrieved | PubMed via `search_pubmed` | `GnRH receptor oligomerization dimerization gonadotrope native pituitary` | 2026-12-05 | 0 hits |
| No published quantification of gonadotrope GnRHR receptor reserve retrieved | PubMed via `search_pubmed` | queries 9, 10 and 13 (see `logs/search_log.md`) | 2026-12-05 | 0 hits, three attempts |
| MedGen HH7 concept not retrieved | MedGen via E-utils, live | `Hypogonadotropic hypogonadism 7 with or without anosmia` | 2026-12-05 | 20 off-target UIDs; <i class="fa-triangle-exclamation"></i> partial failure, not used as evidence |

### Candidate knowledge_gaps entries

Add G1 through G10 from the Limitations and knowledge gaps section as structured `knowledge_gaps` entries, each carrying its scope, what was checked, the database or tool with version and date, and the experiment that would resolve it.

### Analyst-assigned classification caveat

<i class="fa-triangle-exclamation"></i> The dominant/recessive mechanism class used for the 16 GPCR genes in analysis A5b was assigned by the analyst from published disease mechanism, not from a curated source. The cross-gene constraint result (one-sided p = 0.0141) depends on those assignments. A curator should verify the class of each gene before this result is used as KB evidence. The assignments are recorded in `data/T7_gnomad_constraint_gpcr_mechanism_classes.csv`.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist T1 gnomad v41 gnrhr misfolding alleles](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T1_gnomad_v41_gnrhr_misfolding_alleles.csv)
- [OpenScientist T2 gnomad v41 ancestry stratified](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T2_gnomad_v41_ancestry_stratified.csv)
- [OpenScientist T3 gencc gnrhr submissions](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T3_gencc_gnrhr_submissions.tsv)
- [OpenScientist T4 clinvar gnrhr characterised alleles](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T4_clinvar_gnrhr_characterised_alleles.csv)
- [OpenScientist T5 topology and mutant pairs](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T5_topology_and_mutant_pairs.csv)
- [OpenScientist T6 clingen chh panel](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T6_clingen_chh_panel.csv)
- [OpenScientist T7 gnomad constraint gpcr mechanism classes](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T7_gnomad_constraint_gpcr_mechanism_classes.csv)
- [OpenScientist T8 cohort power and incidental carriers](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_data_T8_cohort_power_and_incidental_carriers.csv)
![OpenScientist F1 popgen penetrance ceiling](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F1_popgen_penetrance_ceiling.png)
![OpenScientist F2 topology negative result](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F2_topology_negative_result.png)
![OpenScientist F3 threshold model and ancestry](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F3_threshold_model_and_ancestry.png)
![OpenScientist F4 clingen chh panel](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F4_clingen_chh_panel.png)
![OpenScientist F5 selection signature tests](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F5_selection_signature_tests.png)
![OpenScientist F6 cohort power and posterior](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_figures_F6_cohort_power_and_posterior.png)
- [OpenScientist search log](openscientist_artifacts/kb_hypotheses_Hypogonadotropic_Hypogonadism_7_With_Or_Without_Anosmia_dominant_negative_er_retention_openscientist_artifacts_logs_search_log.md)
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
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0071712` (obsolete ER-associated misfolded protein catabolic process) (1 mention) - replaced by `GO:0036503`

7 of 9 terms resolved to a current term; the rest could not be looked up either way.