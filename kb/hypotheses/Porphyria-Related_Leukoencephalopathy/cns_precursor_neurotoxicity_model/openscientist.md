---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T04:05:10.863461'
end_time: '2026-12-05T05:57:10.341384'
duration_seconds: 6719.48
template_file: templates/hypothesis_deep_research.md
template_variables:
  disease_name: Porphyria-Related Leukoencephalopathy
  category: Mendelian
  hypothesis_group_id: cns_precursor_neurotoxicity_model
  hypothesis_label: CNS Porphyrin-Precursor Neurotoxicity Model
  hypothesis_status: EMERGING
  hypothesis_yaml: "hypothesis_group_id: cns_precursor_neurotoxicity_model\nhypothesis_label:\
    \ CNS Porphyrin-Precursor Neurotoxicity Model\nstatus: EMERGING\ndescription:\
    \ 'The white matter injury is driven by porphyrin precursors acting within the\
    \ central nervous\n  system, where porphobilinogen and 5-aminolevulinic acid are\
    \ constitutively elevated in cerebrospinal\n  fluid independently of hepatic heme\
    \ synthesis. The likelier of the two precursors is porphobilinogen:\n  Doss porphyria\
    \ (biallelic ALAD) raises ALA without PBG and causes a peripheral neuropathy with\
    \ no CNS\n  disease, so ALA elevation alone appears insufficient for white matter\
    \ injury.'\nnotes: A concrete molecular candidate exists for the ALA arm - antagonism\
    \ of the GABA-A receptor shown\n  in human as well as rat cortical membranes -\
    \ but whether CNS precursor concentrations reach the required\n  range has not\
    \ been measured. This is one of two competing, non-canonical explanations; therapeutically\n\
    \  it would motivate a CNS-penetrant precursor-lowering agent.\nevidence:\n- reference:\
    \ PMID:41731635\n  reference_title: 'Biallelic pathogenic hydroxymethylbilane\
    \ synthase gene variants of a neurodegenerative\n    disorder with progressive\
    \ cystic leukoencephalopathy: a case report.'\n  supports: SUPPORT\n  evidence_source:\
    \ HUMAN_CLINICAL\n  snippet: the heme precursors 5-aminolevulinic acid or porphobilinogen\
    \ originating from the liver or\n    central nervous system could be causative,\
    \ and absolute heme deficiency in the central nervous system\n    is another hypothesis\n\
    \  explanation: States the precursor-neurotoxicity arm as one of the two unresolved\
    \ hypotheses.\n- reference: PMID:41731635\n  reference_title: 'Biallelic pathogenic\
    \ hydroxymethylbilane synthase gene variants of a neurodegenerative\n    disorder\
    \ with progressive cystic leukoencephalopathy: a case report.'\n  supports: SUPPORT\n\
    \  evidence_source: HUMAN_CLINICAL\n  snippet: Patients with Doss porphyria, caused\
    \ by biallelic pathogenic ALAD variants, show high elevations\n    of ALA and\
    \ coproporphyrin but not of PBG and uroporphyrin. They often exhibit severe peripheral\
    \ polyneuropathy,\n    but they do not develop an affection of the CNS.\n  explanation:\
    \ The human natural experiment that makes PBG rather than ALA the likelier precursor\
    \ driver\n    of the central disease.\n- reference: PMID:11478735\n  reference_title:\
    \ 5-Aminolevulinic acid inhibits [3H]muscimol binding to human and rat brain synaptic\n\
    \    membranes.\n  supports: SUPPORT\n  directness: INDIRECT\n  evidence_source:\
    \ IN_VITRO\n  snippet: The similarity in the potency and mechanism of the ALA-induced\
    \ inhibition of muscimol binding\n    in rat and human membranes indicate that\
    \ rat studies are useful to evaluate the neurotoxic properties\n    of ALA towards\
    \ the human GABAergic system\n  explanation: Supplies a concrete molecular candidate\
    \ for precursor neurotoxicity - ALA antagonism of\n    the GABA-A receptor in\
    \ human as well as rat brain membranes."
  artifact_dir: kb/hypotheses/Porphyria-Related_Leukoencephalopathy/cns_precursor_neurotoxicity_model/openscientist_artifacts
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
provider_job_id: 18042d8f-617c-4173-b838-eb22714bbdfa
provider_job_url: https://www.openscientist.io/job/18042d8f-617c-4173-b838-eb22714bbdfa
run_metadata:
  job_id: 18042d8f-617c-4173-b838-eb22714bbdfa
citation_count: 28
term_validation:
  total_terms: 16
  verified: 14
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  service_unreachable: 2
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
- filename: kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A1_exposure_model.csv
  path: openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A1_exposure_model.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist A1 exposure model
- filename: kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A2_gtex_v8_heme_pathway_brain_vs_liver.csv
  path: openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A2_gtex_v8_heme_pathway_brain_vs_liver.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist A2 gtex v8 heme pathway brain vs liver
- filename: kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A3a_hpa_brain_region_heme_pathway.csv
  path: openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A3a_hpa_brain_region_heme_pathway.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist A3a hpa brain region heme pathway
- filename: kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A4_hpa_myelin_heme_correlation.csv
  path: openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A4_hpa_myelin_heme_correlation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist A4 hpa myelin heme correlation
- filename: kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_environment.json
  path: openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_environment.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist environment
- filename: kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_logs_db_query_log.csv
  path: openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_logs_db_query_log.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist db query log
- filename: kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_logs_failed_and_missing_artifacts.md
  path: openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_logs_failed_and_missing_artifacts.md
  media_type: text/markdown
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist failed and missing artifacts
- filename: kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_logs_pubmed_search_log.csv
  path: openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_logs_pubmed_search_log.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist pubmed search log
- filename: provenance.json
  path: openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_A1_exposure_model.csv
  path: openscientist_artifacts/provenance_A1_exposure_model.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist A1 exposure model
- filename: provenance_db_query_log.csv
  path: openscientist_artifacts/provenance_db_query_log.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist db query log
- filename: provenance_db_query_log_iter2.csv
  path: openscientist_artifacts/provenance_db_query_log_iter2.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist db query log iter2
- filename: provenance_gtex_v8_heme_pathway_brain_vs_liver.csv
  path: openscientist_artifacts/provenance_gtex_v8_heme_pathway_brain_vs_liver.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex v8 heme pathway brain vs liver
- filename: provenance_hpa_brain_region_heme_pathway.csv
  path: openscientist_artifacts/provenance_hpa_brain_region_heme_pathway.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa brain region heme pathway
- filename: provenance_hpa_myelin_heme_correlation.csv
  path: openscientist_artifacts/provenance_hpa_myelin_heme_correlation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa myelin heme correlation
- filename: provenance_hpa_query_log.csv
  path: openscientist_artifacts/provenance_hpa_query_log.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpa query log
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
- **Disease Name:** Porphyria-Related Leukoencephalopathy
- **Category:** Mendelian

## Target Hypothesis
- **Hypothesis ID:** cns_precursor_neurotoxicity_model
- **Hypothesis Label:** CNS Porphyrin-Precursor Neurotoxicity Model
- **Status in KB:** EMERGING

## Seed Hypothesis YAML

```yaml
hypothesis_group_id: cns_precursor_neurotoxicity_model
hypothesis_label: CNS Porphyrin-Precursor Neurotoxicity Model
status: EMERGING
description: 'The white matter injury is driven by porphyrin precursors acting within the central nervous
  system, where porphobilinogen and 5-aminolevulinic acid are constitutively elevated in cerebrospinal
  fluid independently of hepatic heme synthesis. The likelier of the two precursors is porphobilinogen:
  Doss porphyria (biallelic ALAD) raises ALA without PBG and causes a peripheral neuropathy with no CNS
  disease, so ALA elevation alone appears insufficient for white matter injury.'
notes: A concrete molecular candidate exists for the ALA arm - antagonism of the GABA-A receptor shown
  in human as well as rat cortical membranes - but whether CNS precursor concentrations reach the required
  range has not been measured. This is one of two competing, non-canonical explanations; therapeutically
  it would motivate a CNS-penetrant precursor-lowering agent.
evidence:
- reference: PMID:41731635
  reference_title: 'Biallelic pathogenic hydroxymethylbilane synthase gene variants of a neurodegenerative
    disorder with progressive cystic leukoencephalopathy: a case report.'
  supports: SUPPORT
  evidence_source: HUMAN_CLINICAL
  snippet: the heme precursors 5-aminolevulinic acid or porphobilinogen originating from the liver or
    central nervous system could be causative, and absolute heme deficiency in the central nervous system
    is another hypothesis
  explanation: States the precursor-neurotoxicity arm as one of the two unresolved hypotheses.
- reference: PMID:41731635
  reference_title: 'Biallelic pathogenic hydroxymethylbilane synthase gene variants of a neurodegenerative
    disorder with progressive cystic leukoencephalopathy: a case report.'
  supports: SUPPORT
  evidence_source: HUMAN_CLINICAL
  snippet: Patients with Doss porphyria, caused by biallelic pathogenic ALAD variants, show high elevations
    of ALA and coproporphyrin but not of PBG and uroporphyrin. They often exhibit severe peripheral polyneuropathy,
    but they do not develop an affection of the CNS.
  explanation: The human natural experiment that makes PBG rather than ALA the likelier precursor driver
    of the central disease.
- reference: PMID:11478735
  reference_title: 5-Aminolevulinic acid inhibits [3H]muscimol binding to human and rat brain synaptic
    membranes.
  supports: SUPPORT
  directness: INDIRECT
  evidence_source: IN_VITRO
  snippet: The similarity in the potency and mechanism of the ALA-induced inhibition of muscimol binding
    in rat and human membranes indicate that rat studies are useful to evaluate the neurotoxic properties
    of ALA towards the human GABAergic system
  explanation: Supplies a concrete molecular candidate for precursor neurotoxicity - ALA antagonism of
    the GABA-A receptor in human as well as rat brain membranes.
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
result beneath `kb/hypotheses/Porphyria-Related_Leukoencephalopathy/cns_precursor_neurotoxicity_model/openscientist_artifacts`. Do not create an empty bundle when no data
source was accessed and no analysis ran. Give each artifact a stable relative
path and connect computed claims to their input, method, and output artifacts.
Do not bundle large recoverable raw
downloads, a provider data lake, controlled/patient-level data, credentials, or
signed URLs; record their stable external identifiers, versions, and checksums
instead. State explicitly when an expected artifact is external, local-only,
missing, or was not produced.


## Output

# CNS porphyrin-precursor neurotoxicity model: hypothesis-search report

**Disease:** Porphyria-Related Leukoencephalopathy (Mendelian), MONDO:0958226
**Hypothesis:** `cns_precursor_neurotoxicity_model`, "CNS Porphyrin-Precursor Neurotoxicity Model"
**Status in KB at input:** EMERGING
**Run:** OpenScientist autonomous discovery loop, 5 iterations, 2026-12-05. 65 papers reviewed, 16 findings recorded, 7 computational analyses attempted (5 succeeded, 2 failed).

---

## Summary

The hypothesis is **partially supported**, and it should be split into two nodes with different statuses rather than accepted or rejected as a unit. Its upstream claim, that ALA and PBG are produced inside the CNS and accumulate in CSF independently of hepatic heme synthesis, has direct human interventional support and two independent transcriptomic datasets behind it. Its downstream claim, that those precursors reach concentrations that injure white matter, has exactly one direct test in the literature and that test was negative. Its identity claim, that PBG is the likelier of the two precursors, inverts the available mechanistic evidence.

The strongest support comes from a single patient with biallelic *HMBS* c.251C>A p.Ala84Asp in whom peripheral precursor levels were unchanged after liver transplantation, CSF precursor levels were constitutively elevated and were not reduced by haem arginate, and the leukodystrophy progressed regardless ([PMID: 41377573](https://pubmed.ncbi.nlm.nih.gov/41377573/)). The R167Q+/+ knock-in mouse supplies the matching controlled comparison: ALA and PBG are markedly elevated in CSF and CNS regions, myelination is delayed and total myelin volume is reduced, and brain heme is similar to the milder T1/T2 genotype ([PMID: 30615115](https://pubmed.ncbi.nlm.nih.gov/30615115/)). That last result is the single best argument for the precursor arm over the competing absolute-CNS-heme-deficiency arm, because the variable that tracked the myelin phenotype was precursor concentration while bulk brain heme did not differ. My own expression analyses add the missing upstream step: GTEx v8 and the Human Protein Atlas independently place HMBS as the least abundant enzyme of the CNS heme pathway (brain mean 7.10 TPM at 0.72 of liver; 8.5 nTPM at 0.39 of liver), so a biallelic coding block in the ubiquitous housekeeping transcript ([PMID: 3422427](https://pubmed.ncbi.nlm.nih.gov/3422427/)) falls on the step with the least spare capacity, in every sampled CNS region.

The exposure step fails on the evidence available. The only study that measured CSF ALA and PBG and compared them to in vitro effect thresholds found them "well below" those thresholds ([PMID: 897913](https://pubmed.ncbi.nlm.nih.gov/897913/)). My pharmacokinetic model puts the shortfall at roughly 5-fold between plasma ALA in a severe attack and the 228 µM human GABA-A IC50, before any blood-brain barrier term is applied. The measurement has never been made in biallelic *HMBS* deficiency: a PubMed search on 2026-12-05 for "porphobilinogen cerebrospinal fluid concentration" returns 2 primary papers in total, from 1971 and 1977, neither in this disease. Separately, the hypothesis nominates PBG on the strength of the Doss-porphyria natural experiment, but PBG has no demonstrated molecular target or toxic concentration after 45 years, and was non-toxic in the one head-to-head test where ALA killed cultured neurons at 10 µM ([PMID: 6114570](https://pubmed.ncbi.nlm.nih.gov/6114570/)). The Doss pillar itself rests on 8 reported cases worldwide, all male, 2 of them dead, with no brain MRI series and no CSF data ([PMID: 33199206](https://pubmed.ncbi.nlm.nih.gov/33199206/)).

---

## Executive judgment

<i class="fa-solid fa-scale-balanced"></i> **Verdict: partially supported. Recommend splitting the hypothesis.**

| Component claim | Status | Basis |
|---|---|---|
| Precursors are synthesised within the CNS and accumulate there independently of the liver | <i class="fa-solid fa-circle-check"></i> Near-established | PMID:41377573 (human, post-transplant CSF), PMID:30615115 (mouse CSF and CNS), PMID:3422427 (housekeeping promoter), PMID:9595293 (cerebellum makes PBG from ALA), analyses A2 and A3a |
| Hepatically directed therapy cannot correct the CNS compartment in this subtype | <i class="fa-solid fa-circle-check"></i> Supported | PMID:41377573; verified trial absence (analysis A5) |
| Precursors reach concentrations that damage white matter | <i class="fa-solid fa-circle-xmark"></i> Contradicted by the only direct measurement, and untested in this disease | PMID:897913; analysis A1 exposure gap; PubMed 2026-12-05 shows 2 primary CSF papers in total |
| PBG is the likelier toxic precursor | <i class="fa-solid fa-circle-xmark"></i> Contradicted | PMID:6114570 (PBG non-toxic, ALA toxic at 10 µM in the same experiment); no PBG target in 45 years; Doss pillar n=8 with no imaging |
| ALA antagonises GABA-A in human cortical membranes | <i class="fa-solid fa-circle-check"></i> Established in vitro, <i class="fa-solid fa-triangle-exclamation"></i> unestablished as an in vivo exposure | PMID:11478735, IC50 199 µM rat and 228 µM human over a 0.1-10 mM range |
| Oligodendrocytes are the vulnerable cell type | <i class="fa-solid fa-circle-question"></i> Plausible, unresolved in this run | PMID:39501820, PMID:42140371, analysis A4; analysis A3b (per-cell-type expression) FAILED |
| Precursor dose predicts the degree of CNS pathology | <i class="fa-solid fa-circle-xmark"></i> Broken in two mouse models | PMID:10207164 (axonopathy with ALA normal or 2-fold up), PMID:32916704 (ventricular dilatation with precursors slightly increased) |

The most important caveats. First, the negative CSF measurement ([PMID: 897913](https://pubmed.ncbi.nlm.nih.gov/897913/)) comes from 4 variegate porphyria patients during acute attacks, a subtype with no leukoencephalopathy, using 1970s colorimetric assays with unstated detection limits. It constrains the hypothesis without closing it, because it does not test the biallelic *HMBS* situation where the precursor source is intraparenchymal and chronic. Second, brain heme in the mouse model was measured as a bulk tissue pool, which can mask a deficit in a labile regulatory pool or in oligodendrocytes specifically. Third, my exposure model uses an assumed brain efflux clearance for ALA because that parameter has never been measured, so its output is an order-of-magnitude statement.

---

## Key findings

### 1. CSF precursors in biallelic HMBS leukodystrophy survive liver transplantation and haem arginate

<i class="fa-solid fa-heart-pulse"></i> This is the strongest direct human evidence for the hypothesis. In a patient homozygous for *HMBS* c.251C>A p.Ala84Asp, "porphyrin precursor levels are unchanged following liver transplantation in the periphery and ... porphyrin precursor levels are constitutively elevated in the cerebrospinal fluid and are not reduced by haem arginate therapy" ([PMID: 41377573](https://pubmed.ncbi.nlm.nih.gov/41377573/)). The leukodystrophy progressed clinically despite the transplant, and the authors conclude that "liver transplantation and hepatically directed therapies are not likely to be effective for leukodystrophy due to biallelic HMBS variants."

This is a single patient with no quantitative CSF concentrations reported in the abstract and no control CSF range. What it does establish is that the precursor pool bathing the CNS in this subtype is generated behind the blood-brain barrier and is not set by hepatic flux. It removes the hepatic-source alternative and predicts, correctly in this case, that givosiran, hemin and transplantation will fail here. It does not establish that the elevated precursor is causing the injury.

### 2. The R167Q+/+ mouse dissociates CNS precursor excess from CNS heme deficiency

<i class="fa-solid fa-dna"></i> R167Q+/+ knock-in mice with roughly 5% residual HMBS activity show constitutively elevated plasma and urinary ALA and PBG, early-onset ataxia, delayed motor development and impaired rotarod performance. "Notably, ALA and PBG concentrations in the cerebral spinal fluid and CNS regions were markedly elevated in R167Q+/+ mice compared with T1/T2 mice." "Central nervous system (CNS) histology was grossly intact, but CNS myelination was delayed and overall myelin volume was decreased." And the discriminating observation: "Heme concentrations in liver and brain were similar to those of T1/T2 mice" ([PMID: 30615115](https://pubmed.ncbi.nlm.nih.gov/30615115/)). Independent work in the same model found "aberrant myelination" alongside hippocampal mitochondrial dysfunction and a depression-like phenotype ([PMID: 32197664](https://pubmed.ncbi.nlm.nih.gov/32197664/)).

Within one genetic series, the variable that tracks the CNS phenotype is CSF and CNS precursor concentration, while bulk brain heme does not differ between the severe and mild genotypes. That is the best available argument for the precursor arm over the absolute-heme-deficiency arm. The comparison is between genotypes and not a precursor-lowering perturbation at fixed genotype, which is the experiment that would close it.

### 3. The CNS runs a complete heme pathway in which HMBS is the narrowest step

<i class="fa-solid fa-database"></i> GTEx v8 median gene expression (`/expression/medianGeneExpression`, `datasetId=gtex_v8`, 540 records across 54 tissues, retrieved 2026-12-05) shows every enzyme of the pathway expressed in all 13 sampled CNS regions. Brain means in TPM: ALAD 57.2, UROD 36.8, ALAS1 31.7, UROS 18.1, PPOX 15.7, CPOX 15.2, FECH 9.2, HMBS 7.1. HMBS is the lowest-expressed pathway gene in brain at 0.72 of the liver level (7.1 vs 9.9 TPM), present in 13 of 13 regions, range 4.74 TPM (amygdala) to 12.85 TPM (cervical spinal cord). The ALAS1:HMBS transcript ratio is 4.47 in brain against 8.07 in liver. SLC15A2 (PEPT2), the carrier that moves ALA at the choroid plexus ([PMID: 10854277](https://pubmed.ncbi.nlm.nih.gov/10854277/)), is brain-enriched at 7.87 vs 0.47 TPM in liver.

The gene-structure basis for this mattering is that *HMBS* "mRNAs arise from two overlapping transcription units. The first one (upstream) is active in all tissues and its promoter has some of the structural features of a housekeeping promoter; the second, located 3 kilobases downstream, is active only in erythroid cells" ([PMID: 3422427](https://pubmed.ncbi.nlm.nih.gov/3422427/)). Biallelic coding variants disrupt the housekeeping transcript, so the block is enforced in every CNS region. Local synthetic capacity is confirmed functionally: rat cerebellum minimal tissue units make PBG from ALA, with "porphobilinogen biosynthesis ... 170% increased when cerebellum MTUs were incubated with 1.0 mM ALA for 4 hr in the presence of SOD" ([PMID: 9595293](https://pubmed.ncbi.nlm.nih.gov/9595293/)).

Transcript abundance is a proxy for capacity and not for flux, and GTEx bulk tissue does not resolve oligodendrocytes, astrocytes or choroid plexus.

{{figure:plot_2.png|caption=GTEx v8 median expression of the heme-biosynthesis pathway across 13 brain regions against liver. Every CNS region expresses the full pathway, and HMBS is its least abundant enzyme at a brain mean of 7.1 TPM, 0.72 of the liver level. This supplies the upstream step of the hypothesis: the CNS makes its own precursors behind the blood-brain barrier, and the biallelic block falls on the step with the least reserve.}}

### 4. The Human Protein Atlas replicates the bottleneck on a second platform

<i class="fa-solid fa-chart-column"></i> Analysis A3a, SUCCEEDED. HPA `search_download.php`, columns `g,eg,brain_RNA_*` plus `t_RNA_liver`, 12 genes, HTTP 200 for all, retrieved 2026-12-05T05:26:31Z, 11 resolved brain regions. Mean nTPM: ALAD 93.1, UROS 54.4, ALAS1 52.3, UROD 41.6, CPOX 35.4, FECH 16.5, PPOX 11.0, HMBS 8.5. HMBS ranks 1 of 8 for lowest abundance, brain:liver 0.39 (8.5 vs 21.9 nTPM), ranging from 5.2 nTPM in hippocampal formation to 12.1 in spinal cord. SLC15A2 is 31.1 vs 0.9 nTPM in liver, a 34.6-fold brain enrichment that replicates the GTEx result.

Two platforms with different normalisations give the same rank order. `brain_RNA_white_matter` did not resolve, so white matter itself was not measured.

{{figure:plot_3.png|caption=Human Protein Atlas brain-region nTPM for the heme pathway and myelin genes, an independent-platform replication of the GTEx result. HMBS is again the least abundant pathway enzyme in brain at 8.5 nTPM, 0.39 of liver. The failed single-cell query is recorded on the figure rather than filled with a substituted value.}}

### 5. Heme import and heme synthesis both scale with myelin content, pointing at oligodendrocytes

<i class="fa-solid fa-brain"></i> Analysis A4 correlated each gene against PLP1 as a myelin-content proxy across the 11 HPA regions, Spearman, Benjamini-Hochberg across 10 genes: CPOX rho 0.982 (q 1e-5), HMBS rho 0.881 (q 0.0015), FECH rho 0.836 (q 0.0043), SLC48A1 rho 0.664 (q 0.065), ALAS1 rho 0.627 (q 0.078). The specificity controls are null: UROS rho -0.282 (q 0.50), UROD rho -0.100 (q 0.86), so the positive correlations are not a global composition artifact. Brain-to-liver abundance ratios run in opposite directions for the two routes to heme: SLC48A1 is 10.8-fold brain-enriched (158.1 vs 14.7 nTPM) while HMBS is 0.39-fold.

The cell-type assignment comes from the literature, where "Slc48a1, encoding the heme transporter Hrg1, is expressed at higher levels in OLs than any other cell type in rodent and humans", and where the authors "confirmed reduced myelin iron levels in Hrg1 null animals in vivo, and show that OLs in vitro can directly import both the fluorescent heme analogue ZnMP and heme itself, which rescued iron deficiency induced inhibition of OL differentiation in a heme-oxidase-dependent manner" ([PMID: 39501820](https://pubmed.ncbi.nlm.nih.gov/39501820/)). Oligodendrocytes are also the cell type most affected by mitochondrial inhibition in a comparative proteomic study ([PMID: 42140371](https://pubmed.ncbi.nlm.nih.gov/42140371/)).

The human brain runs the opposite strategy to liver: it raises heme import capacity 10.8-fold while holding HMBS at 0.39 of the hepatic level. A cell that covers its heme need by import is partly protected against an HMBS defect, which limits how far simple heme starvation can take the competing model. A cell whose heme need rises with myelin output has the least HMBS reserve exactly where the lesion occurs. <i class="fa-solid fa-triangle-exclamation"></i> n = 11 bulk regions that are not statistically independent, and no cell-type deconvolution was performed, so this correlation is compatible with both competing models and does not discriminate between them.

{{figure:plot_5.png|caption=Heme synthesis and heme import both scale with myelin content across 11 human brain regions, with UROS and UROD as negative controls showing the correlation is not a composition artifact. HMBS rho 0.881 (q 0.0015) against PLP1, SLC48A1 rho 0.664 (q 0.065), UROS rho -0.282 (q 0.50), UROD rho -0.100 (q 0.86).}}

{{figure:plot_4.png|caption=The oligodendrocyte heme importer SLC48A1/Hrg1 tracks myelin gene abundance across human brain regions, as the competing CNS heme-deficiency model predicts. SLC48A1 is 10.8-fold brain-enriched over liver while HMBS is 0.39-fold, so the brain covers heme demand by import where the liver covers it by synthesis.}}

### 6. The exposure step: a roughly 5-fold concentration shortfall, and one direct negative measurement

<i class="fa-solid fa-circle-xmark"></i> Percy and Shanley measured ALA and PBG in urine, serum, CSF and stool in 4 variegate porphyria patients during acute attacks. CSF concentrations were much lower than concurrent serum and "were well below levels at which these substances have been shown to exert effects on neural tissue in vitro" ([PMID: 897913](https://pubmed.ncbi.nlm.nih.gov/897913/)). The only other primary human CSF datum is one AIP patient in whom "considerable amounts of porphobilinogen were also found in the cerebrospinal fluid of the patient", with no quantitation against any threshold ([PMID: 5288250](https://pubmed.ncbi.nlm.nih.gov/5288250/)).

Analysis A1 modelled whether the exposure is reachable at all. The molecular candidate the hypothesis cites has a measured potency: "ALA (0.1-10 mM) significantly inhibited the binding of [3H]muscimol (12 nM), with a similar potency in rat and human membranes (IC50 = 199 vs. 228 microM, respectively)" ([PMID: 11478735](https://pubmed.ncbi.nlm.nih.gov/11478735/)). Passive permeation is governed by the uncharged tautomer fraction, which for ALA is 1.413e-05, about 48 times that of GABA and still below 1e-4. Carrier-mediated transport is measured: "the K(i) for [(14)C]ALA was 3-fold less than that for [(14)C]mannitol, a molecule of similar size" ([PMID: 12493610](https://pubmed.ncbi.nlm.nih.gov/12493610/)), so peripheral ALA penetrates the brain less well than a standard impermeant marker. Under a one-compartment steady state with influx Ki 0.20 µL/g/min and an assumed efflux clearance of 0.1-0.3 µL/g/min, the brain:plasma ratio is 0.67-2.0, so reaching the 228 µM human IC50 in brain interstitium needs plasma ALA of 114-342 µM against roughly 40 µM in a severe attack: 5.0-fold short of the rat IC50 and 5.7-fold short of the human one.

<i class="fa-solid fa-triangle-exclamation"></i> The efflux clearance has never been measured for ALA, so this is an order-of-magnitude statement and not a determination. The 1977 CSF measurement is also not a test of the biallelic situation.

{{figure:plot_1.png|caption=Quantitative test of the CNS precursor-neurotoxicity model: zwitterion speciation governing passive permeation, a steady-state brain:plasma model built on the measured rat ALA influx constant, and the potency-exposure ladder for ALA. Reaching the 228 micromolar human GABA-A IC50 requires plasma ALA of 114 to 342 micromolar, roughly 4 to 23 times the level of a severe acute attack.}}

### 7. The hypothesis nominates PBG, but every demonstrated mechanism belongs to ALA

<i class="fa-solid fa-circle-xmark"></i> A PubMed search on 2026-12-05 for "porphobilinogen neurotoxicity neurons" returned 6 results, none of which reports a molecular target, a binding constant, or a toxic concentration for PBG. The one experiment that tested the two precursors head to head found that "only ALA (10 microM) and glutamic acid (1 mM) were toxic towards neurons in culture, as measured by cell survival after 5 days' exposure", with PBG tested in the same assay and inert, and neither precursor displacing kainate from striatal binding sites ([PMID: 6114570](https://pubmed.ncbi.nlm.nih.gov/6114570/)).

Against this, ALA carries three demonstrated activities. GABA-A antagonism at IC50 199 µM rat and 228 µM human ([PMID: 11478735](https://pubmed.ncbi.nlm.nih.gov/11478735/)). Adenylate cyclase inhibition, "maximal inhibition of 38%, at 1 mM", prevented by glutathione, ascorbate and trolox, so mediated by oxidative damage to the enzyme ([PMID: 11099779](https://pubmed.ncbi.nlm.nih.gov/11099779/)). And autoxidation to reactive oxygen species, which is the arm most relevant to a lipid-dense white matter target: in rat cerebellum "malondialdehyde levels increased with ALA concentration and incubation time (72% at 1.0 mM ALA and 127% at 4.0 mM ALA for 4 hr), and conjugated diene formation was enhanced 50% in incubations with 1.0 mM ALA for 4 hr" ([PMID: 9595293](https://pubmed.ncbi.nlm.nih.gov/9595293/)), and in vivo "administration of pharmacological doses of melatonin reduced and/or prevented ALA-induced lipid peroxidation (LPO) in both cerebral cortex and cerebellum" after ALA 40 mg/kg i.p. ([PMID: 9468112](https://pubmed.ncbi.nlm.nih.gov/9468112/)). The chemistry responsible is specific to the alpha-aminoketone group of ALA, reviewed with iron release from ferritin, cardiolipin-vesicle lipid peroxidation and DNA strand breaks ([PMID: 9070373](https://pubmed.ncbi.nlm.nih.gov/9070373/), review-level). PBG lacks that group and is not expected to share the chemistry.

The CSF observation in the seed index case cuts the same way for the hypothesis as written: "in his urine, 5-aminolevulinic acid and porphobilinogen were markedly elevated, but in cerebrospinal fluid just porphobilinogen" ([PMID: 41731635](https://pubmed.ncbi.nlm.nih.gov/41731635/)). The precursor that demonstrably reaches the CSF compartment in that patient is the one with no mechanism, and the precursor with every mechanism was not elevated there.

{{figure:plot_6.png|caption=The concentration gap between achievable CNS precursor exposures and the concentrations at which ALA has demonstrated effects, with the evidence tally by causal step. CSF in biallelic HMBS deficiency is drawn as a hatched bar because no such measurement exists. Every demonstrated mechanism belongs to ALA; PBG is either tested and negative or never tested.}}

### 8. The Doss-porphyria pillar is underpowered and was never tested with imaging

<i class="fa-solid fa-triangle-exclamation"></i> The seed hypothesis chooses PBG over ALA on the premise that Doss porphyria raises ALA without PBG and spares the CNS. "5-Aminolevulinic acid dehydratase (ALAD) porphyria (ADP) is an ultrarare autosomal recessive disease, with only eight documented cases, all of whom were males", and "two patients have died and reported follow up for the others is limited, so the natural history of this disease is poorly understood and treatment experience limited" ([PMID: 33199206](https://pubmed.ncbi.nlm.nih.gov/33199206/)). No systematic brain MRI series, CSF precursor measurement, or longitudinal white matter assessment in ADP appeared in any retrieved record.

With n = 8, male-only ascertainment, 2 early deaths and no imaging protocol, the absence of reported CNS disease is as consistent with absent ascertainment as with absent pathology. The inference should be demoted from a natural experiment to a weak observational argument. There is also a biochemical objection: in ADP the block sits one step below ALAS1 and is hepatically inducible, whereas in biallelic *HMBS* the block is intraparenchymal and constitutive, so the CNS exposure profiles are not comparable even if peripheral ALA is.

### 9. Dose-response is broken in two mouse models in opposite directions

<i class="fa-solid fa-circle-xmark"></i> A precursor-driven model predicts that CNS pathology scales with precursor elevation. Two independent reports break that link. PBGD-deficient mice develop a chronic progressive motor neuropathy with large-caliber axon loss, and "the neuropathy in PBGD-/- mice developed chronically and progressively and in the presence of normal or only slightly (twofold) increased plasma and urinary levels of the putative neurotoxic heme precursor delta-aminolevulinic acid" ([PMID: 10207164](https://pubmed.ncbi.nlm.nih.gov/10207164/)). AIP mice "developed chronic dilatation of the cerebral ventricles" while porphyrin precursors were only slightly increased ([PMID: 32916704](https://pubmed.ncbi.nlm.nih.gov/32916704/)). The hypothesis as written carries no quantitative exposure-response relationship that survives these two observations.

### 10. ALA is not unconditionally myelinotoxic

<i class="fa-solid fa-scale-balanced"></i> In chronic experimental autoimmune neuritis, oral 5-ALA plus sodium ferrous citrate at 100 mg/kg produced "direct neuroprotective effects, evidenced by restored mitochondrial ATP production, decreased oxidative DNA damage, upregulated antioxidant heme oxygenase-1 (HO-1), and improved myelin sheath integrity" ([PMID: 40943433](https://pubmed.ncbi.nlm.nih.gov/40943433/)). That dose exceeds the 40 mg/kg i.p. that caused brain lipid peroxidation in [PMID: 9468112](https://pubmed.ncbi.nlm.nih.gov/9468112/), so the discrepancy is not explained by dose. The model is rat peripheral nerve autoimmune demyelination, not CNS white matter, and the co-administered ferrous iron drives ALA toward heme rather than toward accumulation.

The reframing this forces is useful. Whether ALA damages tissue depends on whether it is channelled into heme or left to autoxidise, which is set by downstream pathway capacity. In biallelic *HMBS* deficiency the pathway is blocked at HMBS, so the same molecule that is protective when it can flow to heme becomes a source of reactive oxygen species when it cannot. This does not refute the hypothesis, and it does refute the simple form of it ("ALA is toxic"). It also means any dose-response argument built on exogenous ALA studies is confounded by iron availability and downstream flux.

### 11. Verified absence of any trial that could test the therapeutic corollary

<i class="fa-solid fa-magnifying-glass"></i> ClinicalTrials.gov API v2, queried 2026-12-05, HTTP 200 on all queries.

| Query | totalCount | What resolved |
|---|---|---|
| `query.term="HMBS leukodystrophy"` | 0 | Verified absence |
| `query.cond="porphyria leukoencephalopathy"` | 1 | NCT00006057, a generic genetic-disorder diagnostic and screening study, not interventional for this disease |
| `query.cond="acute hepatic porphyria"` + `query.term="central nervous system"` | 1 | NCT05344599, a prevalence study in postural tachycardia syndrome |
| `query.intr="givosiran"` | 6 | NCT02452372, NCT02949830, NCT03338816 (ENVISION), NCT03505853, NCT04883905 (ELEVATE), all hepatically directed with attack-rate endpoints |

The CNS-penetrant precursor-lowering agent the hypothesis motivates has no registered development programme as of the search date. Every porphyria trial asset is hepatically directed and uses attack frequency as the endpoint, which is structurally incapable of testing the CNS arm because biallelic *HMBS* patients do not have attacks.

---

## Evidence matrix

| Citation | Evidence type | Direction | Mechanistic claim tested | Key finding | Disease subtype or context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 41377573](https://pubmed.ncbi.nlm.nih.gov/41377573/) | Human clinical | Supports | CNS precursor pool is independent of hepatic heme synthesis | Peripheral precursors unchanged after liver transplant; CSF precursors constitutively elevated and not reduced by haem arginate; disease progressed | Biallelic *HMBS* c.251C>A p.Ala84Asp leukodystrophy | High for the autonomy claim. n=1, no quantitative CSF values in the abstract, no control range |
| [PMID: 30615115](https://pubmed.ncbi.nlm.nih.gov/30615115/) | Model organism | Supports, and discriminates against heme deficiency | Precursor excess vs heme deficiency as the driver of the myelin phenotype | CSF and CNS ALA and PBG markedly elevated; myelination delayed, myelin volume decreased; brain heme similar to T1/T2 | R167Q+/+ HD-AIP knock-in, ~5% HMBS activity | High. Bulk brain heme can mask a labile or cell-specific pool; genotype comparison, not a precursor-lowering perturbation |
| [PMID: 32197664](https://pubmed.ncbi.nlm.nih.gov/32197664/) | Model organism | Supports (replication) | Myelin phenotype in severe HMBS deficiency | "aberrant myelination" plus hippocampal mitochondrial dysfunction and depression-like behaviour | Same R167Q model | Moderate. Independent replication of the phenotype, not of the mechanism |
| [PMID: 41731635](https://pubmed.ncbi.nlm.nih.gov/41731635/) | Human clinical | Supports exposure, qualifies identity | Which precursor reaches CSF | Urine ALA and PBG both markedly elevated, CSF PBG only | Biallelic *HMBS* cystic leukoencephalopathy, seed index case | Moderate. n=1. Detaches the CSF exposure from the ALA-based mechanism |
| [PMID: 11478735](https://pubmed.ncbi.nlm.nih.gov/11478735/) | In vitro | Supports (indirect) | ALA antagonism of GABA-A in human tissue | IC50 199 µM rat, 228 µM human, over 0.1-10 mM | Human and rat cortical synaptic membranes | High as an in vitro fact. High micromolar potency; relevance depends on an unmeasured CNS concentration |
| [PMID: 11099779](https://pubmed.ncbi.nlm.nih.gov/11099779/) | In vitro | Supports (indirect) | A second ALA target in human brain | 38% inhibition of basal adenylate cyclase at 1 mM, prevented by glutathione, ascorbate and trolox | Rat cerebellum, cortex, striatum; human cortex | Moderate. Millimolar, and the mechanism is oxidative damage to the enzyme |
| [PMID: 9595293](https://pubmed.ncbi.nlm.nih.gov/9595293/) | In vitro | Supports (indirect), and supports CNS autonomy | ALA autoxidation drives brain lipid peroxidation; brain makes PBG locally | MDA +72% at 1.0 mM and +127% at 4.0 mM ALA; conjugated dienes +50% at 1.0 mM; PBG synthesis +170% | Rat cerebellum minimal tissue units | Moderate. Millimolar potency, an order of magnitude above the GABA-A IC50 |
| [PMID: 9468112](https://pubmed.ncbi.nlm.nih.gov/9468112/) | Model organism | Supports (indirect) | Systemic ALA causes oxidative damage in brain in vivo | Lipid peroxidation in cortex and cerebellum after 40 mg/kg i.p., prevented by melatonin | Rat | Moderate. Pharmacological bolus, not a constitutive elevation |
| [PMID: 9070373](https://pubmed.ncbi.nlm.nih.gov/9070373/) | Review | Supports (orientation) | ALA as an in vivo prooxidant | Iron release from ferritin, cardiolipin-vesicle lipid peroxidation, DNA strand breaks, increased GABA-receptor Kd in brain extracts of ALA-treated rats | AIP and lead poisoning | Review-level. Orientation only, not primary evidence |
| [PMID: 3422427](https://pubmed.ncbi.nlm.nih.gov/3422427/) | In vitro, molecular | Supports | HMBS is expressed outside erythroid tissue | Two overlapping transcription units; the upstream one is active in all tissues with housekeeping promoter features | Human *HMBS* gene structure | High. Establishes that biallelic coding variants impose the block in CNS |
| [PMID: 12493610](https://pubmed.ncbi.nlm.nih.gov/12493610/) | Model organism | Qualifies | Blood-brain permeability of ALA | Ki for [14C]ALA 3-fold less than for [14C]mannitol, a molecule of similar size | Rat | High for the measurement. Supplies the influx constant used in analysis A1 |
| [PMID: 10854277](https://pubmed.ncbi.nlm.nih.gov/10854277/) | In vitro | Qualifies | Route of ALA entry to CSF | Two uptake mechanisms at choroid plexus; PEPT2-mediated, inhibited by Gly-Gly and cefadroxil, not by captopril; PEPT2 present and PEPT1 absent by western blot | Isolated rat lateral ventricle choroid plexus | High. Blood-CSF transfer is carrier-mediated and saturable, not free diffusion |
| [PMID: 897913](https://pubmed.ncbi.nlm.nih.gov/897913/) | Human clinical | **Refutes the exposure step** | Do measured CSF precursors reach in vitro effect concentrations | CSF ALA and PBG much lower than concurrent serum and "well below levels at which these substances have been shown to exert effects on neural tissue in vitro" | 4 variegate porphyria patients during acute attacks | High as the only direct test. VP has no leukoencephalopathy; 1970s colorimetric assays, detection limits unstated |
| [PMID: 5288250](https://pubmed.ncbi.nlm.nih.gov/5288250/) | Human clinical | Supports exposure, unquantified | Does PBG reach human CSF | "Considerable amounts of porphobilinogen were also found in the cerebrospinal fluid of the patient" | 1 AIP patient, 1971 | Low. No quantitation, no threshold comparison |
| [PMID: 6114570](https://pubmed.ncbi.nlm.nih.gov/6114570/) | In vitro | **Refutes the PBG identity claim** | Head-to-head neurotoxicity of ALA vs PBG | "Only ALA (10 microM) and glutamic acid (1 mM) were toxic towards neurons in culture"; PBG tested in the same experiment and inert; neither displaced kainate | Cultured neurons, striatal binding | High for the direction. Neurons, not oligodendrocytes; 1981 methods |
| [PMID: 33199206](https://pubmed.ncbi.nlm.nih.gov/33199206/) | Human clinical | **Limits the Doss argument** | Does ALA elevation alone spare the CNS | Only 8 documented ADP cases, all male; 2 dead, limited follow-up, natural history poorly understood | ALAD deficiency porphyria | High for the ascertainment problem. No MRI series, no CSF data |
| [PMID: 10207164](https://pubmed.ncbi.nlm.nih.gov/10207164/) | Model organism | **Refutes dose-response** | Does neural injury require precursor accumulation | Chronic progressive motor neuropathy with ALA normal or only 2-fold increased | PBGD-/- mice | High. Peripheral nerve, not CNS white matter |
| [PMID: 32916704](https://pubmed.ncbi.nlm.nih.gov/32916704/) | Human clinical and model organism | Competing, and refutes dose-response | Cerebral hypoperfusion as an alternative CNS mechanism | 7 of 8 severely affected AIP patients had ventricular enlargement; AIP mice "developed chronic dilatation of the cerebral ventricles" with precursors only slightly increased; "correction of the metabolic defect using liver-directed gene therapy restored brain perfusion and afforded protection against ventricular enlargement" | Monoallelic AIP, human and mouse | High for AIP. Hepatic correctability is the opposite of the biallelic case, so this is subtype-restricted |
| [PMID: 34089223](https://pubmed.ncbi.nlm.nih.gov/34089223/) | Human clinical | Qualifies, scopes the hypothesis | Is biallelic *HMBS* disease the same entity as AIP | "Biallelic variants in HMBS cause a phenotype that is distinct from AIP" | Biallelic *HMBS* leukoencephalopathy series | High. Justifies a subtype restriction on the hypothesis |
| [PMID: 39501820](https://pubmed.ncbi.nlm.nih.gov/39501820/) | Model organism and in vitro | **Competing model** | Oligodendrocytes meet heme demand by import | *Slc48a1*/Hrg1 top-expressed heme importer in OLs in rodent and human; Hrg1-null mice have reduced myelin iron and myelin ultrastructural defects; heme rescued iron-deficiency inhibition of OL differentiation | Rodent and human oligodendrocytes | High. Gives the heme-deficiency model a concrete, testable transporter |
| [PMID: 42140371](https://pubmed.ncbi.nlm.nih.gov/42140371/) | In vitro, proteomics | Competing, parallel | Cell-type vulnerability to mitochondrial failure | Oligodendrocytes most affected; enriched cholesterol synthesis, fatty acid degradation and heme catabolism | Neurons, OLs, astrocytes | Moderate. Cell culture with chemical inhibitors |
| [PMID: 40943433](https://pubmed.ncbi.nlm.nih.gov/40943433/) | Model organism | **Refutes simple ALA myelinotoxicity** | Is exogenous ALA myelinotoxic | Oral 5-ALA plus sodium ferrous citrate at 100 mg/kg "improved myelin sheath integrity", restored mitochondrial ATP, upregulated HO-1 | Chronic experimental autoimmune neuritis, rat peripheral nerve | Moderate. Peripheral nerve, iron co-administration, pharmacological bolus |
| [PMID: 9516677](https://pubmed.ncbi.nlm.nih.gov/9516677/) | Review | Orientation | The two competing pathogenetic hypotheses | States ALA neurotoxicity and nervous-tissue heme deficiency as the two candidates, with multiple interacting mechanisms likely | Acute hepatic porphyrias | Review-level. Frames the competition, supplies no new primary data |
| [PMID: 23931806](https://pubmed.ncbi.nlm.nih.gov/23931806/) | Review | Orientation | Mechanisms of porphyric neuropathy | "The main hypotheses include toxicity of porphyrin precursors and deficiency of heme synthesis" | Acute hepatic porphyrias | Review-level |
| [PMID: 33026560](https://pubmed.ncbi.nlm.nih.gov/33026560/) | Review | Orientation, qualifies | Where ALA acts | "The major pathophysiologic mechanism is δ-aminolevulinic acid (ALA)-induced neurotoxicity. The less restrictive blood-nerve barrier in the autonomic ganglia and myenteric plexus may explain the frequency of dysautonomic manifestations" | Porphyric neuropathy | Review-level, and the barrier argument applies to peripheral sites, not CNS white matter |

---

## Data and tool use

### Sources

| Source | Identifier or URI | Version or snapshot | Status | Query, filters, comparison | Resolved and relevant |
|---|---|---|---|---|---|
| GTEx Portal API v2 | `https://gtexportal.org/api/v2/expression/medianGeneExpression` | `datasetId=gtex_v8`, retrieved 2026-12-05T05:21:53Z, replayed 05:33:27Z | <i class="fa-solid fa-circle-check"></i> Accessed, 540 records | 10 genes (ALAS1, ALAD, HMBS, UROS, UROD, CPOX, PPOX, FECH, SLC15A2, SLC48A1) by GENCODE ID, all 54 tissues, comparison 13 `Brain_*` vs `Liver` and `Whole_Blood`, human, bulk RNA-seq | Yes. Supplies CNS pathway capacity, which the hypothesis needs and had not documented |
| Human Protein Atlas | `https://www.proteinatlas.org/api/search_download.php` | No release version returned by the API; identified by retrieval date 2026-12-05T05:26:31Z | <i class="fa-solid fa-circle-check"></i> Accessed for brain regions (A3a); <i class="fa-solid fa-circle-xmark"></i> failed for cell types (A3b) | Columns `g,eg,brain_RNA_*,t_RNA_liver`, 12 genes, 11 resolved regions. `brain_RNA_white_matter` did not resolve | Yes for A3a. A3b returned `{Gene, Ensembl}` with no values |
| ClinicalTrials.gov API v2 | `https://clinicaltrials.gov/api/v2/studies` | Live, 2026-12-05 | <i class="fa-solid fa-circle-check"></i> Accessed, HTTP 200 on all 4 queries | `query.term="HMBS leukodystrophy"`; `query.cond="porphyria leukoencephalopathy"`; `query.cond="acute hepatic porphyria"` with `query.term="central nervous system"`; `query.intr="givosiran"` | Yes. Tests the therapeutic corollary directly |
| EBI OLS4 | `https://www.ebi.ac.uk/ols4/api/v2` | Live, 2026-12-05 | <i class="fa-solid fa-circle-check"></i> Accessed, 16 terms resolved | Term lookup for MONDO, HP, CL, GO, UBERON and CHEBI identifiers | Yes. Supplies curation leads |
| ClinGen gene-disease validity | `https://search.clinicalgenome.org/api/curations/gene/HMBS` | Attempted 2026-12-05 | <i class="fa-solid fa-circle-xmark"></i> HTTP 404, could not be verified | Gene symbol HMBS | <i class="fa-solid fa-triangle-exclamation"></i> UNVERIFIED. Not reported as an absence |
| GenCC submissions | `https://search.thegencc.org/api/submissions?gene_symbol=HMBS` | Attempted 2026-12-05 | <i class="fa-solid fa-circle-xmark"></i> HTTP 404, could not be verified | Gene symbol HMBS | <i class="fa-solid fa-triangle-exclamation"></i> UNVERIFIED. Not reported as an absence |
| PubMed | `search_pubmed` tool | Live, 2026-12-05 | <i class="fa-solid fa-circle-check"></i> 8 queries succeeded, 6 failed on a tool length limit | Full query list and result counts in `logs/pubmed_search_log.csv` | Yes. The 6 zero-result long queries are logged as tool failures, not as evidence absences |
| HPA single-cell RNA matrix | `https://www.proteinatlas.org/download/rna_single_cell_type.tsv.zip` | n/a | <i class="fa-solid fa-triangle-exclamation"></i> EXTERNAL, not downloaded | Excluded by the bundle rule on large recoverable raw downloads. No checksum recorded because the file was never retrieved | Would be relevant; its absence is why A3b has no result |
| GTEx v8 full median TPM matrix | `GTEx_Analysis_2017-06-05_v8_RNASeQCv1.1.9_gene_median_tpm.gct.gz`, dbGaP phs000424.v8.p2 | v8 | <i class="fa-solid fa-triangle-exclamation"></i> EXTERNAL, not downloaded | Only the derived 15-tissue by 10-gene slice is bundled | Yes, superseded by the API slice |
| Human CSF ALA and PBG in biallelic *HMBS* deficiency | none | n/a | <i class="fa-solid fa-circle-xmark"></i> DOES NOT EXIST in any accessible repository | PubMed 2026-12-05, "porphobilinogen cerebrospinal fluid concentration", 2 results, neither in this disease | This is the single most hypothesis-critical data absence |
| rdkit | n/a | n/a | <i class="fa-solid fa-circle-xmark"></i> NOT AVAILABLE in the sandbox | Preflighted before A1. Physicochemical properties computed from cited pKa constants instead, disclosed in the code header and in `environment.json` | Convenient, not required |

### Analyses

| ID | Analysis | Input | Method | Output | Outcome | Limitation |
|---|---|---|---|---|---|---|
| A1 | Can CNS ALA reach its GABA-A antagonist concentration | Published pKa constants; PMID:11478735, 11099779, 6114570, 9595293, 12493610 | Henderson-Hasselbalch speciation plus one-compartment steady-state brain PK | `derived/A1_exposure_model.csv` | <i class="fa-solid fa-circle-check"></i> Succeeded | Brain efflux clearance for ALA has never been measured; the 0.1-0.3 µL/g/min bracket is assumed. The output is an order-of-magnitude statement |
| A2 | CNS heme pathway expression and its narrowest step | GTEx v8 API | Median TPM, 10 genes, 13 `Brain_*` plus Liver and Whole_Blood | `derived/A2_gtex_v8_heme_pathway_brain_vs_liver.csv` | <i class="fa-solid fa-circle-check"></i> Succeeded (first attempt failed with HTTP 200 and empty `data`, caused by a missing `datasetId`; both calls logged) | Bulk tissue, adult donors, postmortem RNA. No protein, no enzyme activity, no cell-type resolution |
| A3a | Independent-platform replication of the bottleneck | HPA brain-region nTPM | 12 genes, 11 regions plus liver | `derived/A3a_hpa_brain_region_heme_pathway.csv` | <i class="fa-solid fa-circle-check"></i> Succeeded | `brain_RNA_white_matter` did not resolve. No HPA release version is returned, so an exact future replay is not guaranteed |
| A3b | Assign the HMBS bottleneck to a CNS cell type | HPA single-cell endpoints | Requested `cell_RNA_*` and `scs,scst,scsn` columns; also the per-gene JSON | none | <i class="fa-solid fa-circle-xmark"></i> **FAILED** | No numeric values at any endpoint tried. **No fallback used and no literature value substituted.** The cell type carrying the bottleneck is left as an explicit gap |
| A4 | Does heme handling scale with myelin content | `derived/A3a_hpa_brain_region_heme_pathway.csv` | Spearman and log-log Pearson vs PLP1 across 11 regions, Benjamini-Hochberg across 10 genes | `derived/A4_hpa_myelin_heme_correlation.csv` | <i class="fa-solid fa-circle-check"></i> Succeeded | n = 11 bulk regions, not statistically independent. No deconvolution. Compatible with both competing models |
| A5 | Trial landscape for a CNS precursor-lowering agent | ClinicalTrials.gov API v2 | 4 countTotal queries | `logs/db_query_log.csv` | <i class="fa-solid fa-circle-check"></i> Succeeded, **verified absence** | None material |
| A6 | Ontology term resolution for curation leads | EBI OLS4 API | 16 term lookups | `logs/db_query_log.csv` | <i class="fa-solid fa-circle-check"></i> Succeeded | None material |
| A7 | Gene-disease validity curation status for HMBS | ClinGen, GenCC | API lookup by gene symbol | none | <i class="fa-solid fa-circle-xmark"></i> **FAILED**, both HTTP 404 | Absence of a curation is **UNVERIFIED** and is not reported as an absence |

Environment: OpenScientist `execute_code` sandbox, Python 3, pandas 3.0.0, numpy 2.3.5, scipy 1.16.3, matplotlib 3.10.8, scikit-learn 1.8.0, statsmodels 0.14.6, requests 2.34.2. `rdkit` is not available. `import sys` is blocked by the sandbox allowlist, so no interpreter-level version preflight was possible. No random seed: A1, A2, A3a and A4 are fully deterministic. Replay: A2 was re-executed at 2026-12-05T05:33:27Z and returned 540 identical records with identical median values against the first run at 05:21:53Z.

### Artifact bundle

`kb/hypotheses/Porphyria-Related_Leukoencephalopathy/cns_precursor_neurotoxicity_model/openscientist_artifacts`, 11 files, 23,657 bytes.

| Path | Bytes | SHA-256 prefix | Role |
|---|---|---|---|
| `MANIFEST.yaml` | n/a | excluded, it records the digests | manifest |
| `code/A1_exposure_model.py` | 3123 | `f96135b59b625a62` | code |
| `code/A2_gtex_heme_pathway.py` | 2384 | `600cce155a64c671` | code |
| `code/A3_A4_hpa_brain_and_myelin.py` | 4039 | `e79d10ac600cacaa` | code |
| `derived/A1_exposure_model.csv` | 553 | `50c6eca597bb5764` | output |
| `derived/A2_gtex_v8_heme_pathway_brain_vs_liver.csv` | 1244 | `d7e75f46903c8951` | output |
| `derived/A3a_hpa_brain_region_heme_pathway.csv` | 997 | `48a8f8b4a16ccbf1` | output |
| `derived/A4_hpa_myelin_heme_correlation.csv` | 613 | `5fb8478ebbf14731` | output |
| `environment.json` | 1095 | `824e9019c58232e2` | environment |
| `logs/db_query_log.csv` | 3677 | `25bd1a72ecec6472` | log, 14 rows |
| `logs/failed_and_missing_artifacts.md` | 3552 | `c3dadd7cbd30b244` | log |
| `logs/pubmed_search_log.csv` | 2380 | `f597bd91bce7b516` | log, 14 rows |

`MANIFEST.yaml` carries `schema_version: "1.0"` and the status flags `any_analysis_run: true`, `any_analysis_failed: true`, `any_fallback_used: false`, `literature_substituted_for_failed_analysis: false`, `patient_level_data_used: false`, `credentials_or_signed_urls_bundled: false`, `large_raw_downloads_bundled: false`, `empty_bundle: false`.

Figures `plot_1.png` to `plot_6.png` are **local-only** in `provenance/` in the job directory, embedded in this report and in the run record, not copied into the bundle, and reproducible from `code/`. Two large matrices are recorded as **external and not downloaded** with no checksum, because they were never retrieved.

---

## Mechanistic causal chain

```dot
digraph chain {
  rankdir=TB;
  "Biallelic HMBS\nvariant" -> "HMBS housekeeping\ntranscript lost in\nall CNS cells" [label="ESTABLISHED"];
  "HMBS housekeeping\ntranscript lost in\nall CNS cells" -> "ALA and PBG made\nlocally behind the\nblood-brain barrier" [label="ESTABLISHED"];
  "ALA and PBG made\nlocally behind the\nblood-brain barrier" -> "Constitutive CSF\nprecursor elevation,\nliver-independent" [label="ESTABLISHED"];
  "Constitutive CSF\nprecursor elevation,\nliver-independent" -> "Concentration reaches\n~200 uM at the target" [label="CONTRADICTED /\nUNMEASURED", style=dashed];
  "Concentration reaches\n~200 uM at the target" -> "ALA: GABA-A block,\nadenylate cyclase,\nautoxidation to ROS" [label="SPECULATIVE in vivo", style=dashed];
  "Concentration reaches\n~200 uM at the target" -> "PBG: no known\nmolecular target" [label="CONTRADICTED", style=dashed];
  "ALA: GABA-A block,\nadenylate cyclase,\nautoxidation to ROS" -> "Oligodendrocyte injury,\nmyelin lipid peroxidation" [label="SPECULATIVE", style=dashed];
  "PBG: no known\nmolecular target" -> "Oligodendrocyte injury,\nmyelin lipid peroxidation" [style=dashed];
  "Oligodendrocyte injury,\nmyelin lipid peroxidation" -> "Progressive cystic\nleukoencephalopathy" [label="PHENOTYPE\nESTABLISHED"];
  "HMBS housekeeping\ntranscript lost in\nall CNS cells" -> "Heme supply to\noligodendrocytes" [label="COMPETING MODEL", style=dashed];
  "Heme supply to\noligodendrocytes" -> "Oligodendrocyte injury,\nmyelin lipid peroxidation" [style=dashed];
  "SLC48A1 / Hrg1 import,\n10.8x liver" -> "Heme supply to\noligodendrocytes" [label="buffers the\nsynthesis block"];
}
```

| Step | Claim | Grade | Evidence |
|---|---|---|---|
| 1 | Biallelic *HMBS* variants remove HMBS from CNS cells | <i class="fa-solid fa-circle-check"></i> ESTABLISHED | PMID:3422427 housekeeping promoter; A2 and A3a confirm CNS expression in 13 of 13 and 11 of 11 regions |
| 2 | The CNS makes its own ALA and PBG | <i class="fa-solid fa-circle-check"></i> ESTABLISHED | PMID:9595293 cerebellum makes PBG from ALA; A2 and A3a show the full pathway present |
| 3 | Precursors accumulate in CSF independently of the liver | <i class="fa-solid fa-circle-check"></i> ESTABLISHED | PMID:41377573 post-transplant human CSF; PMID:30615115 mouse CSF and CNS regions |
| 4 | They reach neurotoxic concentrations | <i class="fa-solid fa-circle-xmark"></i> CONTRADICTED by the one measurement, UNTESTED in this disease | PMID:897913; A1 shows a 5.0-fold (rat) to 5.7-fold (human) shortfall before any barrier term |
| 5 | A specific molecular target is hit | <i class="fa-solid fa-circle-question"></i> SPECULATIVE for ALA, <i class="fa-solid fa-circle-xmark"></i> CONTRADICTED for PBG | PMID:11478735, 11099779, 9595293 for ALA; PMID:6114570 and a 6-result PubMed search for PBG |
| 6 | Oligodendrocytes are injured and myelin fails | <i class="fa-solid fa-circle-question"></i> SPECULATIVE | No evidence links a precursor target to an oligodendrocyte; PMID:40943433 shows ALA improving myelin in another setting |
| 7 | Progressive leukoencephalopathy results | <i class="fa-solid fa-circle-check"></i> ESTABLISHED as the phenotype | PMID:34089223, PMID:41731635, PMID:41377573; PMID:30615115 in mouse |

The chain is strong at both ends and broken in the middle. Steps 1 to 3 and step 7 are supported. Steps 4 to 6, the ones that make the hypothesis a mechanism rather than a correlation, are where it fails or has never been tested.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-circle-question"></i> **Gap 1. No CSF precursor concentration has ever been measured in biallelic HMBS deficiency.** Scope: the central quantitative step of the hypothesis. Why it matters: without a number in micromolar, step 4 cannot be graded. What was checked: PubMed 2026-12-05, "porphobilinogen cerebrospinal fluid concentration", 2 results in total (PMID:897913, variegate porphyria 1977; PMID:5288250, AIP 1971). The 2026 index case reports CSF PBG as elevated with no concentration. Resolution: paired CSF and plasma ALA and PBG by LC-MS/MS in living biallelic *HMBS* patients, reported against the 199 and 228 µM in vitro thresholds.

<i class="fa-solid fa-circle-question"></i> **Gap 2. PBG has no identified molecular target.** Scope: the precursor the hypothesis nominates. What was checked: PubMed 2026-12-05, "porphobilinogen neurotoxicity neurons", 6 results, none reporting a target, a binding constant, or a toxic concentration. PMID:6114570 tested PBG directly and found it inert where ALA killed neurons at 10 µM. Resolution: a PBG concentration-response in primary oligodendrocytes and in oligodendrocyte progenitor differentiation, with ALA as a positive comparator.

<i class="fa-solid fa-circle-xmark"></i> **Gap 3. The cell type carrying the CNS HMBS bottleneck is unresolved, and the analysis that would have resolved it failed.** Analysis A3b returned `{Gene, Ensembl}` with no values at every HPA single-cell endpoint tried. **No literature value was substituted and the cell-level claim was dropped from this report rather than estimated.** The required matrix (`rna_single_cell_type.tsv.zip`) is external and was not downloaded under the bundle rule on large recoverable downloads. Why it matters: the two competing models make different cell-level predictions. The precursor model predicts accumulation where the ALAS1:HMBS ratio is highest; the heme-deficiency model predicts injury where heme demand is highest and import capacity lowest.

<i class="fa-solid fa-circle-xmark"></i> **Gap 4. Brain efflux clearance for ALA has never been measured.** Analysis A1 assumed a 0.1-0.3 µL/g/min bracket, which is why its output is an order-of-magnitude statement and not a determination. Resolution: a brain efflux index or microdialysis study in rodent, which would convert A1 from a bracket into a number.

<i class="fa-solid fa-circle-xmark"></i> **Gap 5. There is no quantitative exposure-response relationship that survives the mouse data.** PMID:10207164 reports axonopathy with ALA normal or 2-fold raised; PMID:32916704 reports ventricular dilatation with precursors slightly increased. Resolution: a precursor-lowering perturbation at fixed genotype in R167Q+/+ mice, testing whether lowering CNS precursors changes the myelin phenotype.

<i class="fa-solid fa-scale-balanced"></i> **Gap 6. Bulk brain heme was normal, and the labile and cell-specific pools were not measured.** PMID:30615115 measured heme as a bulk tissue pool. A deficit confined to a regulatory labile pool or to oligodendrocytes would be invisible at that resolution, and would rescue the competing model.

<i class="fa-solid fa-circle-question"></i> **Gap 7. The Doss-porphyria comparator has never been imaged.** No systematic brain MRI series, CSF measurement, or longitudinal white matter assessment in ADP appeared in any retrieved record. With n = 8, all male, 2 dead (PMID:33199206), the reported CNS sparing is not an established negative. Resolution: brain MRI plus CSF ALA and PBG in every surviving ADP patient. The cohort size makes this feasible as an international study.

<i class="fa-solid fa-circle-xmark"></i> **Gap 8. Verified trial absence.** ClinicalTrials.gov API v2, 2026-12-05, HTTP 200, `query.term="HMBS leukodystrophy"`, totalCount 0. All 6 givosiran studies are hepatically directed with attack-rate endpoints, which biallelic patients cannot generate. The therapeutic corollary the hypothesis motivates has no registered programme and no endpoint that could test it.

<i class="fa-solid fa-triangle-exclamation"></i> **Gap 9. Gene-disease validity curation status for HMBS is UNVERIFIED, not absent.** ClinGen (`search.clinicalgenome.org/api/curations/gene/HMBS`) and GenCC (`search.thegencc.org/api/submissions?gene_symbol=HMBS`) both returned HTTP 404 on 2026-12-05. No claim about the presence or absence of a curation is made here.

Further limitations on what was done. Transcript abundance in A2 and A3a is a proxy for enzymatic capacity, with no protein and no activity measurement. The A4 correlation uses 11 bulk brain regions that are not statistically independent, so its q values are optimistic. The strongest human evidence in the whole report is a single patient. The PubMed tool returns 0 results for queries above roughly 5 content words, which cost 6 queries; each was re-run in short form where it mattered, and none of the 6 is counted as an evidence absence.

---

## Alternative models

| Model | Relation to the seed hypothesis | Evidence | Assessment |
|---|---|---|---|
| **Absolute CNS heme deficiency** | Direct alternative with the same upstream cause | PMID:41731635 names it as the competing hypothesis. PMID:39501820 gives it a transporter: *Slc48a1*/Hrg1 is the top-expressed heme importer in oligodendrocytes, Hrg1-null mice have reduced myelin iron and myelin ultrastructural defects, and heme rescued iron-deficiency inhibition of OL differentiation. My A4 result shows SLC48A1 at 10.8x liver while HMBS is at 0.39x | <i class="fa-solid fa-scale-balanced"></i> Weakened by normal bulk brain heme in R167Q+/+ mice (PMID:30615115) and by the 10.8-fold import capacity that buffers a synthesis block. Still live for a labile or cell-specific heme pool, which no one has measured |
| **Cerebral hypoperfusion and PRES** | Parallel mechanism, subtype-restricted to monoallelic AIP | 7 of 8 severely affected AIP patients had ventricular enlargement, AIP mice had reduced cerebral blood flow, and liver-directed gene therapy "restored brain perfusion and afforded protection against ventricular enlargement" (PMID:32916704). Recurrent PRES in AIP (PMID:41943033, PMID:41180247, PMID:39139849), with elevated catecholamines during an attack (PMID:40186107) | <i class="fa-solid fa-circle-check"></i> Supported for AIP, <i class="fa-solid fa-circle-xmark"></i> does not transfer. AIP lesions are posterior, reversible and hepatically correctable. Biallelic *HMBS* lesions are periventricular, deep white matter and thalamic, progressive, and uncorrected by transplant (PMID:34089223, PMID:41377573) |
| **Mitochondrial dysfunction in oligodendrocytes** | Downstream consequence of either upstream model, or a parallel mechanism | R167Q+/+ mice show hippocampal mitochondrial dysfunction with aberrant myelination (PMID:32197664). Oligodendrocytes are the cell type most affected by mitochondrial inhibition, with enriched cholesterol synthesis, fatty acid degradation and heme catabolism (PMID:42140371) | <i class="fa-solid fa-circle-question"></i> Plausible convergence point. Both heme deficiency (cytochrome assembly) and ALA autoxidation (oxidative damage) would land here |
| **Developmental myelination failure** | Reframes the phenotype rather than the cause | PMID:30615115 reports myelination delayed and myelin volume decreased, which is a developmental description and not a demyelinating one. Human onset is early with progressive cystic change | <i class="fa-solid fa-circle-question"></i> Changes the therapeutic window: if the lesion is a failure to build myelin rather than destruction of built myelin, intervention must be early and adult precursor-lowering would not reverse it |

---

## Proposed follow-up experiments: discriminating tests

<i class="fa-solid fa-vial"></i> **Test 1. Paired CSF and plasma ALA and PBG by LC-MS/MS in living biallelic *HMBS* patients.** Stratification: biallelic *HMBS* leukodystrophy, with monoallelic AIP carriers and non-porphyric neurological controls. Sample: CSF and matched plasma at the same draw. Readout: micromolar concentrations against the 199 µM rat and 228 µM human GABA-A IC50 and against the 1.0 mM lipid-peroxidation threshold. Expected under the hypothesis: CSF ALA or PBG at or above 100 µM. Expected against it: low micromolar, consistent with PMID:897913. This is the single highest-value experiment in the set and it closes gap 1.

<i class="fa-solid fa-flask"></i> **Test 2. PBG concentration-response in primary oligodendrocytes and in OPC differentiation.** Perturbation: PBG across 1 µM to 1 mM, with ALA as a positive comparator and uroporphyrin I as a spontaneous-condensation control. Readout: survival, MBP and PLP1 expression, lipid peroxidation, mitochondrial respiration. Expected under the hypothesis: PBG toxic in the range the CSF actually reaches. Expected against it: PBG inert, replicating PMID:6114570 in the relevant cell type. Closes gap 2.

<i class="fa-solid fa-dna"></i> **Test 3. Precursor-lowering at fixed genotype in R167Q+/+ mice.** Perturbation: CNS-delivered ALAS1 knockdown (intracerebroventricular siRNA or AAV) against the hepatic givosiran comparator, both against vehicle. Readout: CSF and CNS ALA and PBG, myelin volume, MBP and MAG, rotarod. Expected under the hypothesis: CNS-directed knockdown rescues myelin while hepatic knockdown does not. This converts the genotype comparison in PMID:30615115 into a causal test and closes gap 5.

<i class="fa-solid fa-microscope"></i> **Test 4. Per-cell-type expression of HMBS, ALAS1, SLC48A1 and SLC15A2 in human brain.** Source: the HPA single-cell matrix or a human brain snRNA-seq atlas. Readout: the ALAS1:HMBS ratio and the import:synthesis ratio per cell type. Expected under the precursor model: oligodendrocytes have the highest ALAS1:HMBS ratio. Expected under the heme model: oligodendrocytes have the highest heme demand with the lowest import reserve. This is the analysis my run attempted and failed (A3b), it is roughly a day of work, and it closes gap 3.

<i class="fa-solid fa-heart-pulse"></i> **Test 5. Labile heme measurement in HMBS-deficient oligodendrocytes.** Method: a genetically encoded heme sensor or ZnMP uptake in patient-derived or CRISPR *HMBS*-edited iPSC oligodendrocytes, with and without exogenous heme rescue. Expected under the heme model: the labile pool is depleted even where bulk heme is normal, and exogenous heme rescues differentiation as it does in PMID:39501820. Closes gap 6, which bulk measurement in PMID:30615115 could not.

<i class="fa-solid fa-brain"></i> **Test 6. Brain MRI plus CSF precursors in every surviving ADP patient.** Cohort: the 8 reported Doss-porphyria cases minus the 2 deceased (PMID:33199206), as an international collaboration. Readout: white matter signal, ventricular volume, CSF ALA and PBG. Expected under the hypothesis: no white matter disease despite high ALA, which would support the PBG nomination. Expected against it: subclinical white matter change, which would remove the hypothesis's main argument for choosing PBG. Closes gap 7.

---

## Curation leads

All items below are **leads requiring curator verification**.

### Status and scope changes

- **Split the hypothesis into two nodes.** Node A, "CNS-autonomous porphyrin-precursor pool", proposed status SUPPORTED or near-established, carrying PMID:41377573, PMID:30615115, PMID:3422427, PMID:9595293 and analyses A2 and A3a. Node B, "CNS precursor neurotoxicity", status EMERGING with an explicit `knowledge_gap` on the unmeasured CSF concentration.
- **Add a subtype restriction** limiting the hypothesis to biallelic *HMBS* leukodystrophy (MONDO:0958226) and severe HMBS deficiency, excluding monoallelic AIP (MONDO:0008294), on the basis that "biallelic variants in HMBS cause a phenotype that is distinct from AIP" (PMID:34089223) and that the AIP CNS phenotype is hepatically correctable (PMID:32916704).
- **Demote the Doss-porphyria argument** from a natural experiment to a weak observational argument, with the ascertainment limitation attached (PMID:33199206).
- **Flag the precursor-identity claim as contradicted.** The hypothesis text nominates PBG; the only head-to-head test found PBG inert and ALA toxic at 10 µM (PMID:6114570).

### Candidate evidence references with snippets to verify

| PMID | Snippet to verify against the abstract | Proposed role |
|---|---|---|
| 41377573 | "porphyrin precursor levels are unchanged following liver transplantation in the periphery and ... porphyrin precursor levels are constitutively elevated in the cerebrospinal fluid and are not reduced by haem arginate therapy" | SUPPORT, HUMAN_CLINICAL, DIRECT |
| 41377573 | "Liver transplantation and hepatically directed therapies are not likely to be effective for leukodystrophy due to biallelic HMBS variants." | SUPPORT, therapeutic corollary |
| 30615115 | "Notably, ALA and PBG concentrations in the cerebral spinal fluid and CNS regions were markedly elevated in R167Q+/+ mice compared with T1/T2 mice." | SUPPORT, MODEL_ORGANISM |
| 30615115 | "Central nervous system (CNS) histology was grossly intact, but CNS myelination was delayed and overall myelin volume was decreased." | SUPPORT, phenotype |
| 30615115 | "Heme concentrations in liver and brain were similar to those of T1/T2 mice." | REFUTES the competing heme-deficiency model at bulk resolution |
| 897913 | "were well below levels at which these substances have been shown to exert effects on neural tissue in vitro" | **REFUTE**, HUMAN_CLINICAL, the exposure step |
| 6114570 | "Only ALA (10 microM) and glutamic acid (1 mM) were toxic towards neurons in culture, as measured by cell survival after 5 days' exposure." | **REFUTE**, the PBG identity claim |
| 33199206 | "5-Aminolevulinic acid dehydratase (ALAD) porphyria (ADP) is an ultrarare autosomal recessive disease, with only eight documented cases, all of whom were males." | QUALIFIES, limits the Doss argument |
| 33199206 | "Two patients have died and reported follow up for the others is limited, so the natural history of this disease is poorly understood and treatment experience limited." | QUALIFIES, ascertainment |
| 10207164 | "the neuropathy in PBGD-/- mice developed chronically and progressively and in the presence of normal or only slightly (twofold) increased plasma and urinary levels of the putative neurotoxic heme precursor delta-aminolevulinic acid" | **REFUTE**, dose-response |
| 32916704 | "developed chronic dilatation of the cerebral ventricles" | COMPETING, and refutes dose-response |
| 32916704 | "correction of the metabolic defect using liver-directed gene therapy restored brain perfusion and afforded protection against ventricular enlargement" | COMPETING, subtype-restricted to AIP |
| 34089223 | "Biallelic variants in HMBS cause a phenotype that is distinct from AIP." | QUALIFIES, supports the subtype restriction |
| 3422427 | "We demonstrate that the two mRNAs arise from two overlapping transcription units. The first one (upstream) is active in all tissues and its promoter has some of the structural features of a housekeeping promoter; the second, located 3 kilobases downstream, is active only in erythroid cells" | SUPPORT, upstream step |
| 9595293 | "Porphobilinogen biosynthesis was 170% increased when cerebellum MTUs were incubated with 1.0 mM ALA for 4 hr in the presence of SOD" | SUPPORT, the CNS makes PBG locally |
| 9595293 | "Malondialdehyde levels increased with ALA concentration and incubation time (72% at 1.0 mM ALA and 127% at 4.0 mM ALA for 4 hr), and conjugated diene formation was enhanced 50% in incubations with 1.0 mM ALA for 4 hr." | SUPPORT (indirect), and quantifies the millimolar requirement |
| 9468112 | "Administration of pharmacological doses of melatonin reduced and/or prevented ALA-induced lipid peroxidation (LPO) in both cerebral cortex and cerebellum" | SUPPORT (indirect), in vivo |
| 11099779 | "ALA dose-dependently decreased cAMP levels (maximal inhibition of 38%, at 1 mM), due to an inhibition of basal adenylate cyclase activity" | SUPPORT (indirect), a second ALA target |
| 11478735 | "ALA (0.1-10 mM) significantly inhibited the binding of [3H]muscimol (12 nM), with a similar potency in rat and human membranes (IC50 = 199 vs. 228 microM, respectively)." | SUPPORT (indirect), the molecular candidate with its potency |
| 12493610 | "The K(i) for [(14)C]ALA was 3-fold less than that for [(14)C]mannitol, a molecule of similar size." | QUALIFIES, permeability |
| 10854277 | "The presence of PEPT2 and absence of PEPT1 in the choroid plexus were confirmed by western blotting." | QUALIFIES, carrier-mediated blood-CSF transfer |
| 39501820 | "Slc48a1, encoding the heme transporter Hrg1, is expressed at higher levels in OLs than any other cell type in rodent and humans" | COMPETING, strengthens the heme model |
| 39501820 | "we confirmed reduced myelin iron levels in Hrg1 null animals in vivo, and show that OLs in vitro can directly import both the fluorescent heme analogue ZnMP and heme itself, which rescued iron deficiency induced inhibition of OL differentiation in a heme-oxidase-dependent manner" | COMPETING, and limits how far a synthesis block can starve OLs of heme |
| 40943433 | "5-ALA exerted direct neuroprotective effects, evidenced by restored mitochondrial ATP production, decreased oxidative DNA damage, upregulated antioxidant heme oxygenase-1 (HO-1), and improved myelin sheath integrity" | **REFUTE** simple ALA myelinotoxicity |
| 5288250 | "Considerable amounts of porphobilinogen were also found in the cerebrospinal fluid of the patient" | SUPPORT (unquantified), exposure |
| 42140371 | Oligodendrocytes are the cell type most vulnerable to mitochondrial inhibition, with enriched cholesterol synthesis, fatty acid degradation and heme catabolism | COMPETING or parallel, cell-type vulnerability |
| 41731635 | "In his urine, 5-aminolevulinic acid and porphobilinogen were markedly elevated, but in cerebrospinal fluid just porphobilinogen." | QUALIFIES the identity claim, from the seed reference itself |

### Candidate pathophysiology nodes and edges

New nodes: "CNS-autonomous heme pathway" (A2, A3a); "CNS HMBS bottleneck, lowest-abundance pathway enzyme" (A2, A3a); "oligodendrocyte heme import via SLC48A1/Hrg1" (PMID:39501820, A4); "myelination failure" distinguished from "demyelination" (PMID:30615115).

New edges: *HMBS* biallelic variant → CNS HMBS loss (ESTABLISHED, PMID:3422427); CNS HMBS loss → constitutive CSF precursor elevation (ESTABLISHED, PMID:41377573, PMID:30615115); CSF precursor elevation → white matter injury (UNCONFIRMED, needs the concentration measurement); CNS HMBS loss → oligodendrocyte heme deficit (UNCONFIRMED, buffered by a 10.8-fold import capacity).

Edge to deprecate or re-scope: hepatic precursor overproduction → CNS injury, refuted for this subtype by PMID:41377573, holding only for monoallelic AIP via the perfusion route (PMID:32916704).

### Candidate ontology terms (resolved via EBI OLS4, 2026-12-05)

MONDO:0958226 leukoencephalopathy, porphyria-related. MONDO:0700520 homozygous dominant acute intermittent porphyria. MONDO:0700382 HMBS-related neurovisceral porphyria. MONDO:0008294 acute intermittent porphyria. HP:0002352 Leukoencephalopathy. HP:0006980 Progressive leukoencephalopathy. CL:0000128 oligodendrocyte. CL:0002453 oligodendrocyte precursor cell. CL:4072003 mature myelinating oligodendrocyte. GO:0006783 heme biosynthetic process. GO:0042552 myelination. GO:0022010 central nervous system myelination. UBERON:0001359 cerebrospinal fluid. UBERON:0003210 blood-cerebrospinal fluid barrier. CHEBI:17549 5-aminolevulinic acid. CHEBI:17381 porphobilinogen.

### Candidate `knowledge_gaps` entries

1. No CSF ALA or PBG concentration has been measured in biallelic *HMBS* deficiency (PubMed 2026-12-05, 2 primary CSF papers in total, neither in this disease).
2. PBG has no identified molecular target or toxic concentration (PubMed 2026-12-05, "porphobilinogen neurotoxicity neurons", 6 results, none reporting one).
3. The cell type carrying the CNS HMBS bottleneck is unresolved; the analysis that would have resolved it (HPA per-cell-type nTPM) failed and no value was substituted.
4. Brain efflux clearance for ALA has never been measured, so the exposure model is a bracket.
5. No exposure-response relationship survives PMID:10207164 and PMID:32916704.
6. Labile and cell-specific brain heme pools have not been measured; PMID:30615115 measured bulk heme only.
7. ADP patients have never been imaged or had CSF measured, so the CNS sparing that anchors the PBG nomination is not an established negative.
8. Verified absence: no registered trial targets biallelic *HMBS* leukoencephalopathy (ClinicalTrials.gov API v2, 2026-12-05, `query.term="HMBS leukodystrophy"`, totalCount 0, HTTP 200).
9. Unverified, not absent: ClinGen and GenCC gene-disease validity for *HMBS* (both HTTP 404 on 2026-12-05).

### Discussion prompts for curators

Should the therapeutic corollary, a CNS-penetrant precursor-lowering agent, be retained in the hypothesis text while step 4 is contradicted and unmeasured? Should "CNS precursor neurotoxicity" and "absolute CNS heme deficiency" be modelled as mutually exclusive, given that both converge on oligodendrocyte mitochondrial failure and could operate together? Should the phenotype edge be labelled "myelination failure" rather than "demyelination" on the basis of PMID:30615115, and does that change the intervention window?


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
- [OpenScientist A1 exposure model](openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A1_exposure_model.csv)
- [OpenScientist A2 gtex v8 heme pathway brain vs liver](openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A2_gtex_v8_heme_pathway_brain_vs_liver.csv)
- [OpenScientist A3a hpa brain region heme pathway](openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A3a_hpa_brain_region_heme_pathway.csv)
- [OpenScientist A4 hpa myelin heme correlation](openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_derived_A4_hpa_myelin_heme_correlation.csv)
- [OpenScientist environment](openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_environment.json)
- [OpenScientist db query log](openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_logs_db_query_log.csv)
- [OpenScientist failed and missing artifacts](openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_logs_failed_and_missing_artifacts.md)
- [OpenScientist pubmed search log](openscientist_artifacts/kb_hypotheses_Porphyria-Related_Leukoencephalopathy_cns_precursor_neurotoxicity_model_openscientist_artifacts_logs_pubmed_search_log.csv)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist A1 exposure model](openscientist_artifacts/provenance_A1_exposure_model.csv)
- [OpenScientist db query log](openscientist_artifacts/provenance_db_query_log.csv)
- [OpenScientist db query log iter2](openscientist_artifacts/provenance_db_query_log_iter2.csv)
- [OpenScientist gtex v8 heme pathway brain vs liver](openscientist_artifacts/provenance_gtex_v8_heme_pathway_brain_vs_liver.csv)
- [OpenScientist hpa brain region heme pathway](openscientist_artifacts/provenance_hpa_brain_region_heme_pathway.csv)
- [OpenScientist hpa myelin heme correlation](openscientist_artifacts/provenance_hpa_myelin_heme_correlation.csv)
- [OpenScientist hpa query log](openscientist_artifacts/provenance_hpa_query_log.csv)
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
| Terms checked | 16 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |

### Terms the ontology service could not be reached for

2 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0002352` (1 mention)
- `GO:0042552` (1 mention)

14 of 16 terms resolved to a current term; the rest could not be looked up either way.