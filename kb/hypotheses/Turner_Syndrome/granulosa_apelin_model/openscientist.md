---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T03:56:23.137587'
end_time: '2026-12-05T05:44:42.919943'
duration_seconds: 6499.78
template_file: templates/hypothesis_deep_research.md
template_variables:
  disease_name: Turner Syndrome
  category: Genetic
  hypothesis_group_id: granulosa_apelin_model
  hypothesis_label: Granulosa-Cell Apelin/APJ Dysfunction Model of Ovarian Attrition
  hypothesis_status: EMERGING
  hypothesis_yaml: "hypothesis_group_id: granulosa_apelin_model\nhypothesis_label:\
    \ Granulosa-Cell Apelin/APJ Dysfunction Model of Ovarian Attrition\nstatus: EMERGING\n\
    description: |\n  A human 45,X iPSC-derived granulosa-cell study places reduced\
    \ apelin/APJ signaling upstream of abnormal granulosa differentiation and cell-cycle\
    \ progression, then proposes that defective somatic support during ovarian development\
    \ contributes to early oocyte loss. Ligand and Akt-pathway rescue provide model-specific\
    \ causal support for the signaling-to-cellular step; the relay from chromosome\
    \ dosage to apelin signaling and the translation from cultured cells to follicular\
    \ attrition in vivo remain unproven.\nevidence:\n- reference: PMID:39543104\n\
    \  reference_title: Identification of apelin/APJ signaling dysregulation in a\
    \ human iPSC-derived granulosa\n    cell model of Turner syndrome.\n  supports:\
    \ SUPPORT\n  evidence_source: IN_VITRO\n  snippet: We hypothesize that during\
    \ early embryonic development, failures in apelin/APJ signaling in\n    GCs of\
    \ Turner syndrome patients lead to abnormalities in ovarian development, ultimately\
    \ resulting\n    in early oocyte loss and infertility.\n  explanation: |\n   \
    \ The authors explicitly frame the in-vivo extension as a hypothesis; PARTIAL\
    \ preserves that status despite the in-vitro rescue evidence.\nnotes: |\n  This\
    \ model does not replace the established ovarian-attrition path. It supplies one\
    \ candidate somatic-cell relay within an arm whose responsible X-dosage-sensitive\
    \ gene or genes remain unidentified."
  artifact_dir: kb/hypotheses/Turner_Syndrome/granulosa_apelin_model/openscientist_artifacts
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
provider_job_id: 2ab047f7-228a-4789-92a3-27436d7f3fff
provider_job_url: https://www.openscientist.io/job/2ab047f7-228a-4789-92a3-27436d7f3fff
run_metadata:
  job_id: 2ab047f7-228a-4789-92a3-27436d7f3fff
citation_count: 0
term_validation:
  total_terms: 12
  verified: 11
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  service_unreachable: 1
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 31
artifact_sources:
  openscientist_artifacts_zip: 31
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
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_figures_fig_geneset_two_datasets.png
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_figures_fig_geneset_two_datasets.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig geneset two datasets
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_figures_fig_mapping_sensitivity.png
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_figures_fig_mapping_sensitivity.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig mapping sensitivity
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_figures_fig_seed_marker_claims.png
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_figures_fig_seed_marker_claims.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fig seed marker claims
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_ct_aplnr_poi.json
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_ct_aplnr_poi.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ct aplnr poi
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_ct_turner_apelin.json
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_ct_turner_apelin.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ct turner apelin
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_ct_turner_fertpres.json
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_ct_turner_fertpres.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ct turner fertpres
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_registry_search_log.md
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_registry_search_log.md
  media_type: text/markdown
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist registry search log
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_geneset_mapping_sensitivity.csv
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_geneset_mapping_sensitivity.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geneset mapping sensitivity
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_geneset_tests.csv
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_geneset_tests.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist geneset tests
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_gse282662_supporting_cells.csv
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_gse282662_supporting_cells.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gse282662 supporting cells
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_seed_marker_claims.csv
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_seed_marker_claims.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist seed marker claims
- filename: kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_xci_class_shift_GSE264742.csv
  path: openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_xci_class_shift_GSE264742.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist xci class shift GSE264742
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
---

## Question

# Mechanistic Hypothesis Search

You are evaluating a specific disease mechanism hypothesis for the Disorder
Mechanisms Knowledge Base. This is not a general disease overview. Use the
hypothesis YAML below as the seed claim, then search for evidence that supports,
refutes, qualifies, or competes with this hypothesis.

## Target Disease
- **Disease Name:** Turner Syndrome
- **Category:** Genetic

## Target Hypothesis
- **Hypothesis ID:** granulosa_apelin_model
- **Hypothesis Label:** Granulosa-Cell Apelin/APJ Dysfunction Model of Ovarian Attrition
- **Status in KB:** EMERGING

## Seed Hypothesis YAML

```yaml
hypothesis_group_id: granulosa_apelin_model
hypothesis_label: Granulosa-Cell Apelin/APJ Dysfunction Model of Ovarian Attrition
status: EMERGING
description: |
  A human 45,X iPSC-derived granulosa-cell study places reduced apelin/APJ signaling upstream of abnormal granulosa differentiation and cell-cycle progression, then proposes that defective somatic support during ovarian development contributes to early oocyte loss. Ligand and Akt-pathway rescue provide model-specific causal support for the signaling-to-cellular step; the relay from chromosome dosage to apelin signaling and the translation from cultured cells to follicular attrition in vivo remain unproven.
evidence:
- reference: PMID:39543104
  reference_title: Identification of apelin/APJ signaling dysregulation in a human iPSC-derived granulosa
    cell model of Turner syndrome.
  supports: SUPPORT
  evidence_source: IN_VITRO
  snippet: We hypothesize that during early embryonic development, failures in apelin/APJ signaling in
    GCs of Turner syndrome patients lead to abnormalities in ovarian development, ultimately resulting
    in early oocyte loss and infertility.
  explanation: |
    The authors explicitly frame the in-vivo extension as a hypothesis; PARTIAL preserves that status despite the in-vitro rescue evidence.
notes: |
  This model does not replace the established ovarian-attrition path. It supplies one candidate somatic-cell relay within an arm whose responsible X-dosage-sensitive gene or genes remain unidentified.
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
result beneath `kb/hypotheses/Turner_Syndrome/granulosa_apelin_model/openscientist_artifacts`. Do not create an empty bundle when no data
source was accessed and no analysis ran. Give each artifact a stable relative
path and connect computed claims to their input, method, and output artifacts.
Do not bundle large recoverable raw
downloads, a provider data lake, controlled/patient-level data, credentials, or
signed URLs; record their stable external identifiers, versions, and checksums
instead. State explicitly when an expected artifact is external, local-only,
missing, or was not produced.


## Output

# Granulosa-cell apelin/APJ dysfunction model of ovarian attrition in Turner syndrome

**Hypothesis ID:** `granulosa_apelin_model` | **Disease:** Turner Syndrome (genetic) | **KB status at run:** EMERGING
**Verdict:** <i class="fa-scale-balanced"></i> **Weakly supported**, with the upstream causal step contradicted and the originating evidence not corroborated by its own deposited data.
**Run date:** 2026-12-05 | **Artifact bundle:** `kb/hypotheses/Turner_Syndrome/granulosa_apelin_model/openscientist_artifacts`

---

## Summary

The hypothesis has three links: X monosomy reduces apelin/APJ signalling in granulosa cells, reduced apelin/APJ signalling impairs granulosa differentiation and proliferation, and impaired granulosa support causes early oocyte loss. The middle link holds. The upstream link is contradicted by direct data. The downstream link has never been measured in any species.

The middle link survives scrutiny on independent evidence. APLNR is a genuine component of the human ovarian supporting-cell program: in a FOXL2-driven human pluripotent-stem-cell model of early ovarian supporting-cell differentiation (GSE282662), APLNR rises from 2.25 to 6.79 median FPKM on induction, a log2 shift of +1.55 (2.9-fold), and clears 1 FPKM in 100% of samples. Apelin drives granulosa proliferation through PI3K/Akt in pig ([PMID 28532828](https://pubmed.ncbi.nlm.nih.gov/28532828/)) and promotes granulosa survival in buffalo ([PMID 36525863](https://pubmed.ncbi.nlm.nih.gov/36525863/)), matching the Akt/PKB rescue reported by the seed study. Whole-animal apln or aplnr deficiency accelerates reproductive ageing in mice ([PMID 29117554](https://pubmed.ncbi.nlm.nih.gov/29117554/)). Human Turner ovaries carry the monosomy in granulosa cells while surviving oocytes are largely euploid ([PMID 31398245](https://pubmed.ncbi.nlm.nih.gov/31398245/)), which makes a granulosa-autonomous defect the right place to look.

The upstream link fails on three independent tests. APLN sits at chrX:129.6 Mb (Xq25) but carries the Balaton 2015 consensus call "Mostly S", subject to X inactivation, with a Carrel hybrid escape fraction of 0.00 ([PMID 26500701](https://pubmed.ncbi.nlm.nih.gov/26500701/)). A 45,X cell and a 46,XX cell therefore have the same number of transcriptionally competent APLN alleles, so monosomy cannot halve apelin dosage in cis. In isogenic 45,X versus 46,XX human iPSCs (GSE264742), the dosage model reproduces cleanly (PAR median log2FC -0.954, escape -0.419, variable escape -0.306, XCI-subject +0.033; escape versus subject Mann-Whitney p=1.29e-09, Cohen d=-0.726) and APLN moves the wrong way, up +1.187 with padj=0.0080, the 98.3rd percentile of chrX. The whole apelin KEGG set is flat in that comparison (n=115, Cohen d=0.008, p=0.967) while the competing tight-junction set shifts down (d=-0.237, padj=0.0165).

The originating evidence does not corroborate itself at the transcriptome level. In GSE271780, the DESeq2 contrast the seed study deposited, APLNR reaches padj=0.999 and APELA padj=0.999, APLN has no row, and five of the six marker genes the abstract names as downregulated (GATA4, FOXL2, CYP19A1, FSHB, FSHR) have no row either, removed by independent filtering for low expression; AMHR2 is present at padj=0.569. The design is 2 donors per arm with no isogenic control, and only 51 of 15,402 testable genes reach padj<0.05 (0.33%). The single gene-set result that favours the hypothesis in that dataset, an apelin-set shift at padj=0.022, moves to padj=0.135 under a stricter Ensembl ID merge, while cell cycle (padj 7.0e-05) and homologous recombination (padj 7.0e-04) hold under both mappings. APLN and APLNR carry zero ClinGen gene-validity curations, zero GenCC submissions and zero ClinicalTrials.gov studies in Turner syndrome or ovarian insufficiency, each verified against a passing positive control.

---

## Executive judgment

<i class="fa-scale-balanced"></i> **Weakly supported.**

The hypothesis is not refuted as a statement about granulosa biology. It is refuted as a statement about X-chromosome dosage. Breaking it into its constituent claims:

| Claim | Status | Basis |
|---|---|---|
| Apelin/APJ signalling operates in the granulosa lineage at the stage when the follicle reserve is set | <i class="fa-circle-check"></i> Established | APLNR log2 +1.55 on FOXL2-driven pre-granulosa induction, GSE282662; granulosa expression in pig and buffalo ([PMID 28532828](https://pubmed.ncbi.nlm.nih.gov/28532828/), [PMID 35355567](https://pubmed.ncbi.nlm.nih.gov/35355567/)) |
| Apelin/APJ drives granulosa proliferation through Akt/PI3K | <i class="fa-circle-check"></i> Established | Porcine granulosa, apelin raises proliferation with Akt/PI3K, AMPK and ERK1/2 phosphorylation ([PMID 28532828](https://pubmed.ncbi.nlm.nih.gov/28532828/)); seed-study Akt rescue ([PMID 39543104](https://pubmed.ncbi.nlm.nih.gov/39543104/)) |
| The surviving Turner follicle carries its monosomy in the somatic compartment | <i class="fa-circle-check"></i> Established, with survivorship caveat | FISH on cryopreserved cortex from 10 TS patients aged 2-18 ([PMID 31398245](https://pubmed.ncbi.nlm.nih.gov/31398245/)) |
| Loss of one X reduces apelin ligand or receptor expression in 45,X cells | <i class="fa-circle-xmark"></i> Contradicted | APLN is XCI-subject (Balaton "Mostly S"); in isogenic 45,X hiPSC APLN rises +1.187 (padj 0.0080) and the apelin set is flat (p=0.967) |
| TS granulosa cells show reduced apelin-axis expression | <i class="fa-circle-xmark"></i> Not corroborated by the study's own deposited data | GSE271780: APLNR padj=0.999, APELA padj=0.999, APLN absent |
| Cell-cycle dysregulation is present in TS granulosa cells | <i class="fa-circle-check"></i> Supported, and the most stable result in the dataset | Cell-cycle set shifts down, padj=1.0e-04 (7.0e-05 on replay), stable to ID mapping |
| Defective granulosa apelin signalling causes follicular attrition in vivo | <i class="fa-circle-question"></i> Speculative, never tested | No primordial follicle counts exist for any Apln or Aplnr perturbation in any species |

The decisive caveat on the negative side: GSE264742 profiles undifferentiated hiPSC, not granulosa cells. An APLN decrease confined to the granulosa differentiation trajectory would be invisible there. The XCI-status argument is stronger than the expression argument, because it is a statement about allele count that holds in any cell type. The decisive caveat on the positive side: exogenous apelin ligand rescue demonstrates that apelin/Akt signalling is sufficient to drive granulosa cell-cycle progression. It does not establish that endogenous apelin signalling is deficient in 45,X cells, which is what the model requires.

---

## Key findings

### F001. APLN is X-linked but subject to X inactivation, so monosomy cannot lower its dosage in cis

Ensembl REST (GRCh38, retrieved 2026-12-05) places APLN at chrX:129,645,259-129,654,965 (Xq25, minus strand, ENSG00000171388) and APLNR at chr11:57,233,577-57,237,250 (ENSG00000134817). The Balaton 2015 consensus XCI table ([PMID 26500701](https://pubmed.ncbi.nlm.nih.gov/26500701/), supplementary MOESM1, 1,145 genes, retrieved live, HTTP 200, 323,952 bytes) gives APLN a consensus call of **"Mostly S"**, Carrel hybrid escape fraction 0.00 (0 of 9 hybrids), Cotton DNA-methylation call "all F S". For contrast the same table calls ZFX "E", DDX3X "E", EIF1AX "E", KDM6A "Mostly E", USP9X "Mostly E", KDM5C "Mostly E", RPS4X "Mostly E" and SHOX "PAR". Call distribution across the table: S 331, Mostly S 131, E 29, Mostly E 26, VE 37, Mostly VE 10, PAR 22, Discordant 44, No call 514.

A 46,XX cell and a 45,X cell both have exactly one active X. A gene subject to XCI therefore has the same number of transcriptionally competent alleles in both karyotypes. Reduced APLN expression in 45,X granulosa cells cannot be a direct cis gene-dosage consequence of losing one X. Any relay from chromosome dosage to apelin would have to run in trans through an escape gene, through XIST or Xi-dependent chromatin effects, or as a downstream consequence of granulosa differentiation that is already impaired, in which case apelin loss is a marker of the defect instead of its cause.

The empirical direction compounds the problem. Zhang et al. ([PMID 32071206](https://pubmed.ncbi.nlm.nih.gov/32071206/)) report that "in TS, almost all differentially expressed escape genes are down-regulated but most differentially expressed inactive genes are up-regulated", which predicts the opposite sign for APLN from what the seed model needs.

GTEx v8 medians add a stage caveat rather than a refutation: APLN in adult ovary is 3.30 TPM (rank 24 of 54 tissues, with brain and spinal cord at 10-40 TPM), and APLNR in adult ovary is only 0.43 TPM against 15.44 TPM in subcutaneous adipose and 8.77 TPM in left ventricle. The hypothesis concerns embryonic granulosa, a stage GTEx does not sample.

{{figure:plot_1.png|caption=APLN carries the Balaton 2015 consensus call "Mostly S" (subject to X inactivation) with a Carrel escape fraction of 0.00, placing it outside the dosage-sensitive escape, variable-escape and PAR classes. GTEx v8 adult ovary expression of the apelin axis is shown for context: APLN 3.30 TPM, APLNR 0.43 TPM.}}

### F002. Human Turner ovaries carry the monosomy in granulosa cells while surviving oocytes are largely euploid

Peek et al. ([PMID 31398245](https://pubmed.ncbi.nlm.nih.gov/31398245/)) performed X-chromosome FISH on cells isolated from cryopreserved ovarian cortex of 10 Turner syndrome patients aged 2-18 years with numerical X abnormalities. Small (<50 micrometre) primordial and primary follicles were present in half the patients. Their statement is direct: "Small ovarian follicles were detected in one-half of the patients studied, and X chromosome analysis revealed that most oocytes were normal, granulosa cells were largely monosomic, while stromal cells showed a high level of mosaicism." Turchinets et al. ([PMID 42483667](https://pubmed.ncbi.nlm.nih.gov/42483667/)) repeated the design in 5 adolescents with mosaic TS and ongoing spontaneous puberty, scoring 2-6 oocytes, 50-300 granulosa cells and 50 stromal cells per participant alongside follicle density, GDF9, BMP15 and CD117, and state that "the role of X-monosomy in ovarian somatic cells, which provide the microenvironment essential for oocyte survival and development, remains poorly understood".

This is the strongest human in vivo support for the architecture of the seed hypothesis, meaning the somatic-relay architecture in general. It argues against a strictly germ-cell-autonomous model as the sole explanation. It does not identify apelin as the specific granulosa defect, because none of these studies measured apelin, APJ or Akt signalling. The result also carries a survivorship caveat: every cell scored comes from a follicle that persisted to the age of biopsy, so the oocyte-normal pattern may reflect selective survival of euploid germ cells instead of the state of the fetal ovary.

### F003. Mouse apelin/APJ deficiency accelerates reproductive ageing, and granulosa apelin acts through Akt

Rai et al. ([PMID 29117554](https://pubmed.ncbi.nlm.nih.gov/29117554/), Cell Metabolism) report that "mice harboring genetic deficiency of aplnr or apln exhibit enhanced cardiovascular, renal, and reproductive aging", with apelin abrogation inducing cellular senescence through senescence-promoting transcription factors, and restoring apln in 15-month-old wild-type mice reversing cardiac hypertrophy and the exercise-induced hypertensive response.

In ovarian tissue, the porcine work "demonstrated expression of apelin and its receptor (APJ) in ovarian follicles of different sizes from mature pigs" and found that "apelin also increased cell proliferation and the phosphorylation level of 5'-monophosphate-activated protein kinase (AMPK), phosphatidyl inositol 3' kinase/Akt (Akt) and extracellular signal-regulated kinases (ERK1/2)" ([PMID 28532828](https://pubmed.ncbi.nlm.nih.gov/28532828/)). In buffalo, "the mRNA and protein abundance of APLN was the highest in GCs of LF while the APJ expression enhanced with follicle enlargement in GCs" ([PMID 35355567](https://pubmed.ncbi.nlm.nih.gov/35355567/)), and apelin treatment increased PCNA expression and inhibited CASPASE3 in granulosa cells ([PMID 36525863](https://pubmed.ncbi.nlm.nih.gov/36525863/)).

Two of the three links the hypothesis needs have independent support outside the iPSC model. The gap is specificity and timing. The mouse phenotype is age-related reproductive decline in adults, not fetal or perinatal follicle depletion. The ovarian expression work is in adult antral and preovulatory follicles of farm species, not embryonic granulosa precursors. No published study reports primordial follicle counts or ovarian reserve at birth in Apln or Aplnr null mice, which is the measurement the hypothesis actually predicts.

### F004. In isogenic 45,X human iPSCs APLN rises rather than falls, while escape genes fall as predicted

GEO **GSE264742** (isogenic hiPSC models of Turner syndrome, 52 samples, GSE264742_DEG.csv.gz, 17,920 genes, downloaded 2026-12-05, HTTP 200, 3,116,797 bytes) provides the first direct test of the unproven upstream edge in an isogenic human 45,X system.

In the 45,X versus 46,XX contrast (fXO, 3,397 genes at padj<0.05), **APLN has log2FC +1.187, padj=0.0080**, the 98.4th percentile of all chrX genes and the 98.1st percentile of XCI-subject chrX genes. Merging the table with Balaton consensus calls and grouping chrX genes:

| XCI class | n | Median log2FC (45,X vs 46,XX) |
|---|---|---|
| PAR | 12 | -0.954 |
| Escape (E, Mostly E) | 40 | -0.419 |
| Variable escape (VE, Mostly VE) | 19 | -0.306 |
| Subject (S, Mostly S) | 370 | +0.030 |

Escape versus subject: Mann-Whitney U=3088, one-sided p=6.99e-10, Cohen d=-0.73. One-sample Wilcoxon against zero: escape p=2.82e-07, subject p=0.045. Individual escape genes behave as expected: ZFX -0.756 (padj<0.001), KDM6A -1.184 (padj<0.001), XIST -12.247 (padj<0.001).

The two 45,X versus 46,XY contrasts act as an internal specificity control. Active-X dosage is unchanged there, and neither APLN (mXO1 +0.306, padj=0.639; mXO2 +0.727, padj=0.132) nor the escape genes move (ZFX +0.030, padj=0.897; KDM6A +0.368, padj=0.063). APLNR, on chr11, is not significant in the female contrast (+0.362, padj=0.442).

The sign is opposite to what the model needs: losing one X raises APLN about 2.3-fold. This matches the prediction from XCI status, since monosomy removes a silent allele and the observed rise must be a trans-regulatory or compensatory response. The same dataset reproduces the published Turner pattern of escape genes down and inactive genes up ([PMID 32071206](https://pubmed.ncbi.nlm.nih.gov/32071206/)), which validates the analysis independently. The limitation is cell type: GSE264742 profiles undifferentiated hiPSC, so a granulosa-trajectory-specific APLN decrease is not excluded.

{{figure:plot_2.png|caption=X-inactivation-class analysis of the isogenic 45,X versus 46,XX hiPSC contrast (GSE264742). PAR, escape and variable-escape genes shift down as the dosage model predicts (escape versus subject Mann-Whitney p=6.99e-10, Cohen d=-0.73), while APLN, an XCI-subject gene, rises to log2FC +1.187 (padj 0.0080).}}

### F005. The seed study's own deposited transcriptome shows no apelin-axis differential expression and rests on two donors per arm

GEO **GSE271780** is the dataset behind [PMID 39543104](https://pubmed.ncbi.nlm.nih.gov/39543104/), retrieved 2026-12-05 (series matrix HTTP 200; GSE271780_condition_disease_vs_control_result.csv.gz, HTTP 200, 935,788 bytes, 33,926 rows). The design read from the series matrix: control group GRC-WT2-10 (AG02102) and GRC-WT4-4 (AG08470), 2 iPSC-derived granulosa-cell samples; disease group GRC-TS1-1 and GRC-TS1-2 (both from proband GM01176) plus GRC-TS2-4 and GRC-TS2-6 (both from proband GM06563), 4 samples from 2 probands; a third "normal" group of 4 adult luteinized cumulus granulosa cells, a different cell type. The disease-versus-control contrast therefore has **2 biological donors per arm and no isogenic control**.

In the deposited DESeq2 output for that contrast: APLN (ENSG00000171388) is absent from the table entirely, as are XIST and BMP15, meaning they fell below the expression filter; APLNR log2FC -0.0004, p=0.938, padj=0.999; GATA4 +0.008; FOXL2 +0.000, padj=0.999; AMHR2 +0.011, padj=0.569; CYP19A1 -0.031, padj=0.039. Only **51 of 15,402** genes with a computable padj reach padj<0.05. The log2FC distribution is heavily shrunken (median absolute log2FC 0.002, 90th percentile 0.012, 99th percentile 0.031, maximum 12.4), so individual shrunken effect sizes understate raw fold changes, while the rank-based results (padj values and gene absence) are unaffected.

The deposited primary data do not independently corroborate the paper's gene-level claims. APLNR shows no difference (padj 0.999) and APLN is not expressed highly enough to be tested, which weakens the specific claim that endogenous apelin ligand supply is reduced in TS granulosa cells. The paper's pathway conclusion can still hold if it came from enrichment on a ranked unshrunken list, or from qPCR and protein assays. Heavy shrinkage with 2 donors per arm would suppress individual gene calls, and that is the problem: with n=2 non-isogenic donors, donor genetic background, reprogramming clone and differentiation efficiency are all confounded with karyotype. The ligand and Akt rescue experiments remain valid evidence that apelin/Akt signalling can drive granulosa cell-cycle progression. The authors state that "supplementation with apelin ligands and activation of apelin/APJ downstream signaling via Akt/PKB restored cell cycle progression and marker gene expression", which demonstrates sufficiency, not necessity or endogenous deficiency.

### F006. Apelin shifts only in the originating dataset; tight junction is what replicates in isogenic 45,X

Competitive gene-set tests (Mann-Whitney, set versus all other tested genes, Benjamini-Hochberg across 6 KEGG sets retrieved live from rest.kegg.jp on 2026-12-05: hsa04371 apelin signalling 140 symbols, hsa04530 tight junction 171, hsa04110 cell cycle 158, hsa04151 PI3K-Akt 362, hsa04115 p53 75, hsa03440 homologous recombination 138).

| Gene set | GSE271780 (TS-GC vs control-GC) | GSE264742 (isogenic 45,X vs 46,XX) |
|---|---|---|
| Apelin signalling | n=104, shift +0.124, d=+0.204, padj=**0.0215** | n=115, shift -0.0004, d=+0.008, p=0.967 |
| Tight junction | p=0.351 | n=127, shift -0.0475, d=-0.236, padj=**0.0166** |
| Cell cycle | n=146, shift -0.158, d=-0.252, padj=**1.0e-04** | n=145, shift +0.054, d=+0.285, padj=**1.0e-04** |
| Homologous recombination | n=99, shift -0.173, d=-0.253, padj=**7.0e-04** | n=110, shift +0.065, d=+0.341, padj=**1.0e-04** |
| PI3K-Akt | p=0.147 | p=0.377 |
| p53 | p=0.244 | not significant |

Apelin-set autosomal members were not enriched for differential expression in GSE264742 (27/115, 23.5%, versus 19.7% background; Fisher exact OR 1.25, p=0.346).

The pathway-level claim of the seed paper is reproducible inside its own data at padj=0.0215, and the cell-cycle and homologous-recombination shifts match the reported cell-cycle dysregulation. Two things qualify this. The apelin-set shift in GSE271780 is **positive**, meaning apelin pathway genes trend toward higher values in TS granulosa cells, the opposite direction from a reduced-signalling model, and the effect is small (Cohen d=0.20). The apelin signal does not replicate at all in an independent isogenic 45,X human system (p=0.967, d=0.008), while the tight-junction set does shift down there (padj=0.0166). That pattern favours the competing model Fukami describes, in which "45,X ovaries may tend to lose tight junctions which are essential for intercellular interactions" ([PMID 37033245](https://pubmed.ncbi.nlm.nih.gov/37033245/)), over the apelin model as the general consequence of X monosomy. PI3K-Akt as a whole is unchanged in both datasets, so neither result is explained by a generic growth-signalling shift. The comparison is not perfectly matched: GSE271780 profiles iPSC-derived granulosa cells and GSE264742 profiles undifferentiated hiPSC.

{{figure:plot_3.png|caption=Competitive KEGG gene-set tests across both 45,X datasets. The apelin set shifts only in the originating dataset (GSE271780, padj=0.0215) and in the upward direction, with no shift in isogenic 45,X hiPSC (p=0.967), while the tight-junction set shifts down in the isogenic data (padj=0.0166).}}

### F007. APLNR is part of the human ovarian supporting-cell program, rising 2.9-fold on FOXL2 induction

GEO **GSE282662** (FOXL2 drives the differentiation of supporting gonadal cells in early ovarian development; human pluripotent stem cell model; GSE282662_gene_fpkm.xls.gz, HTTP 200, 10,077,625 bytes, 58,735 rows, 36 sample columns spanning days 4-8, retrieved 2026-12-05). Comparing the 15 FOXL2-induced columns with the 15 matched control columns, median FPKM:

| Gene | Induced | Control | log2 ratio |
|---|---|---|---|
| FOXL2 (induction control) | 84.94 | 0.023 | +9.43 |
| **APLNR** | **6.79** | **2.25** | **+1.55** |
| APLN | 1.84 | 1.08 | +0.73 |
| APELA | 3.54 | 2.50 | +0.49 |
| TJP1 | 12.19 | 12.90 | -0.08 |
| GJA1 | 104.90 | 117.23 | -0.16 |
| AMHR2 | 4.91 | 6.44 | -0.39 |
| GATA4 | 42.39 | 78.89 | -0.89 |
| WT1 | 7.20 | 29.15 | -2.00 |

APLNR exceeded 1 FPKM in 100% of samples and APLN in 78%. For context, GTEx v8 adult ovary gives APLNR only 0.43 TPM.

This supplies the cell-type and developmental-stage plausibility the hypothesis needs, which the adult GTEx data did not. APLNR is expressed in human ovarian supporting cells and is induced when FOXL2 drives the pre-granulosa program, with a rise second only to FOXL2 itself in the panel tested. The apelin receptor belongs to the early ovarian supporting-cell transcriptional program, and the low adult-ovary level reflects stage instead of absence. This strengthens the middle link of the seed hypothesis, that apelin/APJ signalling operates in the granulosa lineage at the window when the follicle reserve is set. It says nothing about the upstream link, because this model is karyotypically normal and has no 45,X comparison. The two arms of the hypothesis separate cleanly: the apelin axis is a genuine component of the pre-granulosa program, and the evidence that X monosomy reduces it is what fails.

{{figure:plot_4.png|caption=Inventory of candidate human fetal gonad and ovarian supporting-cell datasets screened for a test of whether the apelin axis is expressed in human early pre-granulosa cells.}}

{{figure:plot_5.png|caption=Apelin-axis expression in the human ovarian supporting-cell differentiation model GSE282662. APLNR rises from 2.25 to 6.79 median FPKM on FOXL2 induction (log2 +1.55, 2.9-fold), second only to FOXL2 itself among the genes tested, while GATA4 and WT1 fall.}}

### F008. APLN and APLNR carry no human gene-disease validity assertion and no clinical trial in this phenotype

Three registry searches run 2026-12-05, each paired with a positive control passing through the identical endpoint, parser and filters.

| Source | Snapshot | Query | Result | Positive control |
|---|---|---|---|---|
| ClinGen gene-disease validity full export | file header "FILE CREATED: 2026-12-05", HTTP 200, 1,142,450 bytes, 3,747 lines | gene symbol APLN; gene symbol APLNR | <i class="fa-circle-xmark"></i> 0 rows each | FMR1 / fragile X / MONDO:0010383 / Definitive; NR5A1 / MONDO:1060211 / Definitive; 21 lines mention "ovarian" |
| GenCC submissions export | retrieved 2026-12-05, HTTP 200, 27,536,251 bytes, 48,560 lines | gene symbol APLN; gene symbol APLNR | <i class="fa-circle-xmark"></i> 0 rows each | BMP15 returns 4 rows (ovarian dysgenesis 2, Moderate x2 Ambry, Strong Labcorp; 46,XX gonadal dysgenesis, Supportive, Orphanet) |
| ClinicalTrials.gov API v2 | snapshot 2026-12-05 | cond="Turner Syndrome", term="apelin" | <i class="fa-circle-xmark"></i> totalCount 0 | cond="Turner Syndrome", term="fertility preservation" returns totalCount 4 (NCT05078892, NCT06518746, NCT03381300 among them) |
| ClinicalTrials.gov API v2 | snapshot 2026-12-05 | cond="ovarian insufficiency OR Turner Syndrome", term="APLNR OR apelin receptor" | <i class="fa-circle-xmark"></i> totalCount 0 | as above |

Sanitized API responses and the full search log are in the artifact bundle under `logs/`. Monarch, DisGeNET and Open Targets were not queried, and no claim is made about them.

The apelin axis has no foothold in human genetics for this phenotype. Genes in the same clinical space (BMP15, NR5A1, FMR1) are curated, so the zero counts reflect absence of assertions instead of a gap in registry coverage. The hypothesis rests on one in vitro model plus animal and farm-species granulosa work, with no human genetic variation, no patient biomarker and no interventional study behind it. This sets a low prior on APLN or APLNR being a dosage-sensitive driver gene that anyone has independently encountered in a patient cohort.

### F009. Replay confirms the gene-set results but shows the apelin signal is sensitive to gene-ID mapping

All analyses were re-run from scratch in a fresh executor namespace on 2026-12-05 with every input re-downloaded and checksummed (GSE271780 DE table sha256 `6bf779a5ced...`, 935,788 bytes; GSE264742_DEG sha256 `f8407706f0b...`, 3,116,797 bytes; GSE282662 fpkm sha256 `630a257c988...`, 10,077,625 bytes; Balaton MOESM1 sha256 `b886297112b...`, 323,952 bytes; KEGG hsa list sha256 `ec3c5896ed6...`, 2,622,690 bytes).

GSE271780 carries only versioned Ensembl IDs and no gene-symbol column, so symbols must be imposed from an external annotation. Two defensible merges against the GSE264742 annotation give different answers for the apelin set:

| Mapping | Testable genes | Apelin set n | Median shift | Cohen d | p | BH padj |
|---|---|---|---|---|---|---|
| Version suffix stripped | 13,701 | 104 | +0.124 | 0.203 | 0.011 | **0.022** |
| Versioned ID as deposited | 11,389 | 77 | +0.112 | 0.190 | 0.0677 | **0.135** |

Cell cycle is significant under both (d=-0.253 padj=7.0e-05 unversioned; d=-0.264 padj=2.2e-04 versioned), as is homologous recombination (padj 7.0e-04 and 7.1e-03). Tight junction is non-significant in GSE271780 under both (p=0.355 and 0.152). The independent isogenic result is unchanged on replay: GSE264742 apelin set n=115, d=0.008, p=0.967; tight junction d=-0.237, padj=0.0165; Fisher test 27/115 versus 19.7% background, OR 1.25, p=0.346. The XCI analysis reproduced exactly. GSE282662 reproduced with a documented pseudocount convention (+0.01 FPKM): APLNR log2 +1.59, APLN +0.77, APELA +0.50, GATA4 -0.90, WT1 -2.02.

The one gene-set result pointing toward the hypothesis is the one result that does not survive a routine analytical choice. Losing 2,312 genes and 27 apelin-set members to a stricter ID merge moves the apelin padj from 0.022 to 0.135, while the cell-cycle and homologous-recombination signals in the same dataset hold under both mappings and the isogenic null result holds exactly. With the apelin shift also pointing upward instead of downward, the pathway-level support for reduced apelin signalling in Turner granulosa cells is fragile in direction, in magnitude (d around 0.2, small) and in analytical stability. The cell-cycle arm of the seed study's claim is the part that is solid.

{{figure:plot_6.png|caption=Replay verification of the competitive KEGG gene-set tests in GSE271780 and GSE264742 after re-downloading and checksumming every input. Cell cycle and homologous recombination reproduce; the isogenic apelin null reproduces exactly.}}

{{figure:plot_7.png|caption=Sensitivity of the GSE271780 apelin gene-set result to Ensembl ID mapping. Version-stripped merge: 13,701 genes, apelin padj=0.022. Versioned merge as deposited: 11,389 genes, apelin padj=0.135. Cell cycle and homologous recombination are significant under both.}}

### F010. Five of six marker genes the seed paper names as downregulated are absent from its own deposited transcriptome

The abstract of [PMID 39543104](https://pubmed.ncbi.nlm.nih.gov/39543104/) states: "we observed the downregulation of specific genes-GATA4, FOXL2, AMHR2, CYP19A1, and FSH-in Turner syndrome-derived granulosa cells (TS-GCs)". Looking those genes up in GSE271780_condition_disease_vs_control_result.csv.gz, the DESeq2 table deposited by that study for the same contrast (retrieved 2026-12-05, sha256 `6bf779a5cedb38ce3c5fb57669a332e2c4ed4d6521d9ef7406c9f58bc58a6880`, 33,926 rows):

| Gene | Group | In DE table | baseMean | log2FC (shrunken) | p | padj |
|---|---|---|---|---|---|---|
| GATA4 | abstract-claimed down | <i class="fa-circle-xmark"></i> no | | | | |
| FOXL2 | abstract-claimed down | <i class="fa-circle-xmark"></i> no | | | | |
| AMHR2 | abstract-claimed down | yes | 33.7 | +0.0112 | 0.0132 | 0.569 |
| CYP19A1 | abstract-claimed down | <i class="fa-circle-xmark"></i> no | | | | |
| FSHB | abstract-claimed down | <i class="fa-circle-xmark"></i> no | | | | |
| FSHR | abstract-claimed down | <i class="fa-circle-xmark"></i> no | | | | |
| APLN | apelin axis | <i class="fa-circle-xmark"></i> no | | | | |
| APLNR | apelin axis | yes | 4.4 | -0.0001 | 0.938 | 0.999 |
| APELA | apelin axis | yes | 4.8 | -0.0004 | 0.897 | 0.999 |
| XIST | control | <i class="fa-circle-xmark"></i> no | | | | |
| BMP15 | control | <i class="fa-circle-xmark"></i> no | | | | |
| AKT1 | control | yes | 537.9 | -0.0148 | 0.341 | 0.999 |
| AKT2 | control | yes | 1721.1 | -0.0207 | 0.327 | 0.999 |
| CCND1 | control | yes | 26.4 | +0.0026 | 0.719 | 0.999 |

Background significance rate in this contrast: 51 of 15,402 genes with a computable padj, 0.33%.

Absence from a DESeq2 table means a gene was too lowly expressed to be tested, not that it was tested and found unchanged. This does not refute the measurements behind the abstract, which are most likely qPCR or protein. It does mean the deposited transcriptome fails to corroborate the paper's marker-gene and apelin-axis claims, and that the granulosa identity of these cultures is weak at the RNA level: GATA4, FOXL2 and CYP19A1 are the defining granulosa markers and none of them cleared the expression filter in either arm. AKT1 and AKT2 are abundantly expressed and completely unmoved, which matters because the Akt arm is where the rescue acts. With the two-donors-per-arm design and the 0.33% background significance rate, the transcriptomic foundation under the apelin claim is thin.

{{figure:plot_8.png|caption=The six marker genes named as downregulated in the PMID 39543104 abstract, tested against the DESeq2 contrast the same study deposited as GSE271780. Five have no row in the table (removed by independent filtering for low expression) and AMHR2 reaches padj=0.569; APLNR and APELA sit at padj=0.999.}}

---

## Mechanistic model and interpretation

The hypothesis as stated runs from chromosome dosage to clinical infertility. Mapping the evidence onto each arrow gives a chain that is strong in the middle and broken at both ends.

```dot
digraph apelin_model {
  rankdir=TB;
  "45,X monosomy" -> "Reduced active-X\ngene dosage";
  "Reduced active-X\ngene dosage" -> "Escape / PAR genes down\nZFX -0.76, KDM6A -1.18\nPAR median -0.95";
  "Reduced active-X\ngene dosage" -> "APLN down in\ngranulosa cells" [style=dashed, label="CONTRADICTED\nAPLN is XCI-subject;\n+1.19 in isogenic 45,X"];
  "APLN down in\ngranulosa cells" -> "Reduced apelin/APJ\nsignalling" [style=dashed, label="not corroborated\nAPLNR padj=0.999"];
  "Reduced apelin/APJ\nsignalling" -> "Less Akt/PI3K-driven\ngranulosa proliferation" [label="SUPPORTED\npig, buffalo, Akt rescue"];
  "Less Akt/PI3K-driven\ngranulosa proliferation" -> "Impaired granulosa\ndifferentiation, cell cycle" [label="cell-cycle set\npadj=1e-04"];
  "Impaired granulosa\ndifferentiation, cell cycle" -> "Accelerated follicle\nattrition" [style=dashed, label="MISSING\nno follicle counts in any\nApln or Aplnr model"];
  "Accelerated follicle\nattrition" -> "Premature ovarian\ninsufficiency, infertility";
  "Escape / PAR genes down\nZFX -0.76, KDM6A -1.18\nPAR median -0.95" -> "Tight junction set down\nd=-0.24, padj=0.017" [label="competing route"];
  "Tight junction set down\nd=-0.24, padj=0.017" -> "Oocyte-granulosa\ncoupling failure";
  "Oocyte-granulosa\ncoupling failure" -> "Accelerated follicle\nattrition";
  "FOXL2 pre-granulosa\nprogram" -> "APLNR up 2.9-fold\n(GSE282662)";
  "APLNR up 2.9-fold\n(GSE282662)" -> "Reduced apelin/APJ\nsignalling" [style=dashed, label="stage and cell-type\nplausibility only"];
}
```

Reading the diagram: the one arrow with human isogenic data pointing at it, X dosage to APLN, points the wrong way. The one arrow with cross-species mechanistic support, apelin to Akt to granulosa proliferation, is intact but demonstrates sufficiency and not endogenous deficiency. The one arrow the clinical phenotype demands, granulosa dysfunction to follicle attrition, has never been measured for this axis. The escape-gene arm, which is the dosage-sensitive route the isogenic data confirm quantitatively, feeds into tight-junction loss instead of apelin loss.

The most parsimonious reading of all ten findings: apelin/APJ is a real and stage-appropriate granulosa growth-factor axis whose manipulation changes granulosa proliferation in vitro, and the seed study found that manipulating it rescues a cell-cycle deficit that exists in its TS cultures for reasons the apelin axis does not explain. The cell-cycle deficit is the stable observation, reproducible in the deposited data under both ID mappings. Apelin is a lever that works on it, and the evidence that it is the cause of it is what fails.

---

## Evidence matrix

| Citation | Evidence type | Stance | Mechanistic claim tested | Key finding | Subtype / context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID 39543104](https://pubmed.ncbi.nlm.nih.gov/39543104/) | In vitro, hiPSC-derived granulosa | Supports (seed) | Apelin/APJ dysregulation upstream of granulosa differentiation and cell-cycle defects | Pathway "exhibited differential signaling between the healthy and TS groups"; apelin ligand and Akt/PKB activation "restored cell cycle progression and marker gene expression" | 45,X iPSC-derived GC, 2 TS probands | Low to moderate. Rescue shows sufficiency, not endogenous deficiency. Deposited data do not corroborate gene-level claims (F005, F010) |
| GSE271780 (deposited data for the above) | Computational re-analysis | Qualifies, refutes gene-level claims | Is the apelin axis differentially expressed in TS-GC? | APLNR padj=0.999, APELA padj=0.999, APLN absent; 5 of 6 named markers absent; 51/15,402 significant | Same cultures as the seed study | Moderate. Absence from the table means untested for low expression, not tested-and-null; n=2 donors per arm |
| GSE264742 (isogenic 45,X hiPSC) | Computational, isogenic human | <i class="fa-circle-xmark"></i> Refutes upstream link | Does X monosomy lower APLN? | APLN +1.187, padj=0.0080, 98.3rd percentile of chrX; apelin set flat (d=0.008, p=0.967); escape vs subject p=1.29e-09 | Undifferentiated hiPSC, isogenic pairs | High for the dosage question, moderate for granulosa relevance. Not granulosa cells |
| [PMID 26500701](https://pubmed.ncbi.nlm.nih.gov/26500701/) (Balaton consensus) | Computational, curated resource | <i class="fa-circle-xmark"></i> Refutes upstream link | Is APLN dosage-sensitive to X monosomy? | APLN consensus call "Mostly S", Carrel escape fraction 0.00 | Human X, all tissues | High. An allele-count argument that holds in any cell type |
| [PMID 32071206](https://pubmed.ncbi.nlm.nih.gov/32071206/) | Human functional genomics | Qualifies | Direction of change of XCI-subject genes in TS | "almost all differentially expressed escape genes are down-regulated but most differentially expressed inactive genes are up-regulated" | Turner and Klinefelter cohorts | High. Predicts the sign observed for APLN in GSE264742 |
| [PMID 31398245](https://pubmed.ncbi.nlm.nih.gov/31398245/) | Human clinical, FISH on ovarian cortex | Supports architecture | Does the monosomy reside in the somatic compartment of surviving follicles? | "most oocytes were normal, granulosa cells were largely monosomic, while stromal cells showed a high level of mosaicism" | 10 TS patients aged 2-18 | Moderate to high for architecture, none for apelin. Survivorship bias in biopsied follicles |
| [PMID 42483667](https://pubmed.ncbi.nlm.nih.gov/42483667/) | Human clinical, FISH | Supports architecture | Tissue mosaicism in TS adolescents with spontaneous puberty | "the role of X-monosomy in ovarian somatic cells ... remains poorly understood" | 5 mosaic TS adolescents | Moderate. Small n; states the gap the hypothesis addresses |
| [PMID 29117554](https://pubmed.ncbi.nlm.nih.gov/29117554/) | Model organism, mouse knockouts | Supports middle-to-downstream | Does apelin/APJ loss impair reproductive function in vivo? | "mice harboring genetic deficiency of aplnr or apln exhibit enhanced cardiovascular, renal, and reproductive aging" | Adult mouse, ageing | Moderate. Adult reproductive ageing, not fetal follicle endowment; no follicle counts |
| [PMID 28532828](https://pubmed.ncbi.nlm.nih.gov/28532828/) | In vitro, porcine granulosa | Supports middle link | Does apelin drive granulosa proliferation through Akt? | Apelin "increased cell proliferation and the phosphorylation level of AMPK, Akt and ERK1/2" | Mature pig antral follicles | Moderate. Cross-species, adult antral granulosa |
| [PMID 35355567](https://pubmed.ncbi.nlm.nih.gov/35355567/) | In vitro, buffalo granulosa | Supports cell-type plausibility | Is APJ expressed in granulosa and regulated with follicle growth? | "APJ expression enhanced with follicle enlargement in GCs" | Buffalo follicles | Moderate. Expression only |
| [PMID 36525863](https://pubmed.ncbi.nlm.nih.gov/36525863/) | In vitro, buffalo granulosa and luteal | Supports middle link | Does apelin promote granulosa survival? | Apelin increased PCNA, inhibited CASPASE3, raised E2 and CYP19A1 in GC | Buffalo follicles and corpora lutea | Moderate. Adult, farm species |
| GSE282662 (FOXL2 supporting-cell model) | Computational, human PSC model | Supports middle link | Is APLNR part of the early ovarian supporting-cell program? | APLNR 2.25 to 6.79 median FPKM, log2 +1.55, >1 FPKM in 100% of samples | Human pre-granulosa differentiation, days 4-8 | Moderate to high for stage plausibility. Karyotypically normal, no 45,X arm |
| [PMID 37033245](https://pubmed.ncbi.nlm.nih.gov/37033245/) | Review, directly synthesised | Competing | Alternative routes to TS ovarian failure | "45,X ovaries may tend to lose tight junctions which are essential for intercellular interactions"; "ovarian dysfunction ... is partly attributable to the reduced dosage of several genes on the X chromosome" | TS ovarian failure | Review-level. Names the competing models whose gene set replicates in isogenic 45,X |
| ClinGen, GenCC, ClinicalTrials.gov (2026-12-05) | Curated registries | Source-level absence | Human gene-disease validity and trial evidence for APLN/APLNR | 0 ClinGen rows, 0 GenCC submissions, 0 trials; positive controls FMR1, NR5A1, BMP15 and fertility-preservation trials all pass | Turner syndrome, ovarian insufficiency | High for the stated query. Monarch, DisGeNET, Open Targets not queried |
| [PMID 42145970](https://pubmed.ncbi.nlm.nih.gov/42145970/) | Computational, 72 TS patients vs 58 controls | Competing | Which X genes drive TS pathogenesis? | 10 escape genes (ASMTL, CD99, DHRSX, EIF1AX, JPX, KDM5C, KDM6A, SLC25A6, XIST, ZFX) proposed as core pathogenic factors; apelin not among them | TS transcriptomes, three RNA-seq datasets | Moderate. Bioinformatic prioritisation without perturbation |

---

## Data and tool use

### Source inventory

| # | Accession or URI | Repository, version | Retrieved | Access status | Query, subset, comparison | Resolved and relevant |
|---|---|---|---|---|---|---|
| S1 | GSE271780, supplementary `GSE271780_condition_disease_vs_control_result.csv.gz` | NCBI GEO FTP | 2026-12-05 | Accessed, HTTP 200, 935,788 bytes, sha256 `6bf779a5ced...` | TS iPSC-GC vs control iPSC-GC DESeq2 contrast, 33,926 rows, human | Yes; this is the seed study's own data |
| S2 | GSE271780 series matrix | NCBI GEO FTP | 2026-12-05 | Accessed, HTTP 200; checksum not computed (noted in MANIFEST) | Sample and group assignment only | Yes |
| S3 | GSE264742, `GSE264742_DEG.csv.gz` | NCBI GEO FTP | 2026-12-05 | Accessed, HTTP 200, 3,116,797 bytes, sha256 `f8407706f0b...` | Isogenic hiPSC, 52 samples; contrasts fXO (45,X vs 46,XX), mXO1, mXO2; 17,920 genes | Yes; the only isogenic human 45,X comparison used |
| S4 | GSE282662, `GSE282662_gene_fpkm.xls.gz` | NCBI GEO FTP | 2026-12-05 | Accessed, HTTP 200, 10,077,625 bytes, sha256 `630a257c988...` | 15 FOXL2-induced vs 15 matched control columns, days 4-8, human PSC | Yes; supplies the developmental stage GTEx lacks |
| S5 | Balaton et al. 2015 supplementary MOESM1 ([PMID 26500701](https://pubmed.ncbi.nlm.nih.gov/26500701/)) | Springer static content | 2026-12-05 | Accessed, HTTP 200, 323,952 bytes, sha256 `b886297112b...` | 1,145 genes, consensus XCI calls | Yes |
| S6 | `rest.kegg.jp/list/hsa` and `rest.kegg.jp/link/hsa/path:{hsa04371, hsa04530, hsa04110, hsa04151, hsa04115, hsa03440}` | KEGG REST | 2026-12-05 | Accessed, sha256 `ec3c5896ed6...` for the hsa list | Bulk entrez-to-symbol map plus 6 pathway memberships | Yes |
| S7 | Ensembl REST gene lookup, GRCh38 | Ensembl | 2026-12-05 | Accessed | ENSG00000171388 (APLN), ENSG00000134817 (APLNR) coordinates | Yes |
| S8 | GTEx v2 API, datasetId gtex_v8, gencodeVersion v26, GRCh38/hg38 | GTEx portal | 2026-12-05 | Accessed; derived table **reported-only**, not regenerated into the bundle | Median gene expression, APLN and APLNR, 54 tissues | Yes, with the caveat that GTEx has no fetal ovary |
| S9 | ClinGen gene-validity full export | search.clinicalgenome.org, build header 2026-12-05 | 2026-12-05 | Accessed, HTTP 200, 1,142,450 bytes, 3,747 lines; export itself deliberately not bundled | grep APLN, APLNR; positive controls FMR1, NR5A1 | Yes; negative with passing control |
| S10 | GenCC submissions export | search.thegencc.org | 2026-12-05 | Accessed, HTTP 200, 27,536,251 bytes, 48,560 lines; not bundled | grep APLN, APLNR; positive control BMP15 (4 rows) | Yes; negative with passing control |
| S11 | ClinicalTrials.gov API v2 | clinicaltrials.gov | 2026-12-05 | Accessed; 3 sanitized JSON responses bundled | cond and term pairs listed in F008 | Yes; negative with passing control |
| S12 | PubMed via `search_pubmed` | NCBI | iterations 1-5 | Accessed; 30 abstracts retrieved | Apelin/APJ, Turner ovarian failure, XCI escape, fertility preservation | Yes |
| S13 | GSE239758, GSE207114, GSE161421 | NCBI GEO | listed 2026-12-05 | **Cited only, not accessed.** Identified as candidate human fetal gonad resources; no download, no analysis | not applicable | Relevance plausible, unverified |

### Analysis inventory

| ID | Input | Method | Output | Outcome |
|---|---|---|---|---|
| A1 | S5, S7 | XCI consensus call lookup for APLN and APLNR plus call-distribution tabulation | Finding F001, `plot_1.png` | <i class="fa-circle-check"></i> Succeeded |
| A2 | S3, S5 | Join GSE264742 fXO contrast to Balaton calls; per-class medians; Mann-Whitney escape vs subject; one-sample Wilcoxon; percentile rank of APLN | Finding F004, `tables/xci_class_shift_GSE264742.csv`, `plot_2.png` | <i class="fa-circle-check"></i> Succeeded. The per-gene table was not produced (noted in MANIFEST) |
| A3 | S1, S2 | Parse series matrix for design; look up apelin axis and marker genes in the deposited DESeq2 table; background significance rate | Finding F005 | <i class="fa-circle-check"></i> Succeeded |
| A4 | S1, S3, S6 | Competitive Mann-Whitney gene-set tests, 6 KEGG sets, both datasets, BH within dataset; Cohen's d; Fisher enrichment | Findings F006 and F009, `tables/geneset_tests.csv`, `plot_3.png`, `plot_6.png`, code `01_geneset_tests.py` | <i class="fa-circle-check"></i> Succeeded |
| A5 | S1, S3 | Repeat the GSE271780 apelin test under versioned and version-stripped Ensembl merges | Finding F009, `tables/geneset_mapping_sensitivity.csv`, `plot_7.png`, code `02_mapping_sensitivity.py` | <i class="fa-circle-check"></i> Succeeded |
| A6 | S4 | Median FPKM of induced vs control columns for the apelin axis and 6 reference genes; fixed +0.01 FPKM pseudocount | Finding F007, `tables/gse282662_supporting_cells.csv`, `plot_4.png`, `plot_5.png`, code `03_xci_class_and_supporting_cells.py` | <i class="fa-circle-check"></i> Succeeded |
| A7 | GSE271780 raw counts | Re-run DESeq2 without log2FC shrinkage to recover unshrunken effect sizes | None | <i class="fa-circle-xmark"></i> **Skipped.** No count matrix appears in the GEO supplementary listing as of 2026-12-05. No R or DESeq2 was run in this job |
| A8 | S13 | Apelin-axis expression in human fetal gonad datasets | None | <i class="fa-circle-xmark"></i> **Skipped**, budget. No download attempted |
| A9 | S1, S3 | Look up the 6 abstract-named marker genes, the apelin axis and 5 controls, recording table membership separately from padj | Finding F010, `tables/seed_marker_claims.csv`, `plot_8.png`, code `05_marker_claim_check.py` | <i class="fa-circle-check"></i> Succeeded |
| A10 | S9, S10, S11 | Registry queries with matched positive controls; sanitized responses saved | Finding F008, `logs/registry_search_log.md`, `logs/ct_*.json`, code `04_registry_queries.sh` | <i class="fa-circle-check"></i> Succeeded |

### Environment and artifact bundle

Analysis environment, recorded in `environment.txt`: pandas 3.0.0, numpy 2.3.5, scipy 1.16.3, matplotlib 3.10.8, statsmodels 0.14.6, requests 2.34.2. Statistics used `scipy.stats.mannwhitneyu` (two-sided), `scipy.stats.fisher_exact` and `scipy.stats.false_discovery_control` (Benjamini-Hochberg); Cohen's d is the mean difference over the pooled standard deviation. No random number generation occurs anywhere, so no seed applies and every result is deterministic given the same inputs. The sandbox blocks `sys`, `io`, `gzip` and `hashlib`, so gzip files are read through `pandas.read_csv(..., compression="gzip")` and input checksums were computed host-side with `sha256sum`. The global namespace does not persist between calls, so each script re-downloads its inputs. No R, DESeq2 or apeglm was run; all DESeq2 results used here are the authors' deposited tables. Phenix was available and irrelevant to this hypothesis, so it was not run.

The bundle at `kb/hypotheses/Turner_Syndrome/granulosa_apelin_model/openscientist_artifacts` contains `MANIFEST.yaml` (schema version 1.0, bundle id `turner_syndrome__granulosa_apelin_model__openscientist_2026-12-05`) recording 11 inputs, 9 analyses, 18 checksummed outputs, `replay_verification` and `claim_to_artifact_links`. Status flags: `data_source_accessed: true`, `analysis_executed: true`, `fallback_to_literature_only: false`, `controlled_or_patient_level_data_used: false`, `large_raw_downloads_bundled: false`, `replay_verified: partial`, `expected_artifacts_missing: true`. Contents: 5 scripts under `code/`, 5 derived tables under `tables/`, 3 figures under `figures/`, 4 sanitized log files under `logs/`, and `environment.txt`.

<i class="fa-triangle-exclamation"></i> **Artifacts explicitly missing or external.** The GTEx derived table is **reported-only** and was not regenerated into the bundle. GSE271780 raw counts are **external and not found** in the GEO supplementary listing. The A2 per-gene XCI table was **not produced** (only the per-class summary). The GSE271780 series-matrix checksum was **not computed**. The ClinGen and GenCC exports are **external by design**, recorded by URI, size, line count and retrieval date instead of being bundled, with the deletion step written into `04_registry_queries.sh`. The PMID behind GSE264742 was not identified, which is recorded as a caveat in the MANIFEST.

---

## Mechanistic causal chain

| Step | Claim | Status | Evidence |
|---|---|---|---|
| 1 | 45,X monosomy halves the dosage of escape, variable-escape and PAR genes | <i class="fa-circle-check"></i> Strong | GSE264742: PAR -0.954, escape -0.419, VE -0.306, subject +0.033; escape vs subject p=1.29e-09, d=-0.726 |
| 2 | That dosage change lowers apelin ligand or receptor expression in granulosa cells | <i class="fa-circle-xmark"></i> Contradicted | APLN is XCI-subject ([PMID 26500701](https://pubmed.ncbi.nlm.nih.gov/26500701/)) and rises +1.187 (padj 0.0080) in isogenic 45,X; apelin set flat (p=0.967) |
| 3 | TS granulosa cells have reduced apelin/APJ signalling | <i class="fa-circle-question"></i> Asserted, not corroborated by deposited data | GSE271780: APLNR padj=0.999, APELA padj=0.999, APLN below filter |
| 4 | Apelin/APJ signalling drives granulosa proliferation through Akt/PI3K | <i class="fa-circle-check"></i> Strong, cross-species | [PMID 28532828](https://pubmed.ncbi.nlm.nih.gov/28532828/), [PMID 36525863](https://pubmed.ncbi.nlm.nih.gov/36525863/), and the Akt/PKB rescue in [PMID 39543104](https://pubmed.ncbi.nlm.nih.gov/39543104/) |
| 5 | Impaired granulosa proliferation and differentiation occur in 45,X cells | <i class="fa-circle-check"></i> Supported | Cell-cycle set padj=1.0e-04 in GSE271780, stable to ID mapping; homologous recombination padj=7.0e-04 |
| 6 | Impaired granulosa support causes accelerated follicular attrition and POI | <i class="fa-circle-question"></i> Missing | No primordial follicle counts for any apelin-axis perturbation in any species; mouse evidence is adult reproductive ageing only |

Steps 1, 4 and 5 are supported. Step 2 is contradicted, step 3 is unverified in the originating data, and step 6 has never been measured. The chain therefore does not connect X monosomy to the clinical phenotype through apelin at any point.

---

## Limitations and knowledge gaps

### Limitations of this analysis

<i class="fa-triangle-exclamation"></i> The strongest negative result (GSE264742) comes from undifferentiated hiPSC, not granulosa cells. An APLN decrease confined to the granulosa differentiation trajectory would be invisible there. The XCI-classification argument does not share this limitation, because allele count is cell-type-independent, but the expression argument does.

<i class="fa-triangle-exclamation"></i> Absence of a gene from a DESeq2 table means untested for low expression, not tested and null. F005 and F010 are therefore non-corroboration of the seed study's claims and not direct refutation of whatever qPCR or protein measurements lie behind the abstract.

<i class="fa-triangle-exclamation"></i> No raw counts were reprocessed anywhere in this run. All DESeq2 results are the authors' deposited tables, computed with apeglm-style shrinkage that makes individual log2FC values uninterpretable as fold changes. Rank-based conclusions (padj values, gene-set positions, table membership) are unaffected.

<i class="fa-triangle-exclamation"></i> The gene-set comparison between GSE271780 and GSE264742 is not cell-type matched, so the failure of the apelin set to replicate is consistent with either a false positive in the first dataset or a granulosa-specific effect absent from pluripotent cells.

<i class="fa-triangle-exclamation"></i> Competitive gene-set tests on a single DE table treat genes as independent, which they are not. The Mann-Whitney p-values are anti-conservative in absolute terms; the comparison between sets within a dataset, and between datasets for the same set, is the part to trust.

<i class="fa-triangle-exclamation"></i> The registry absences are verified only for ClinGen, GenCC and ClinicalTrials.gov on 2026-12-05. The PMID behind GSE264742 was not identified, so that dataset is used without its accompanying publication's methods. Three candidate human fetal gonad datasets (GSE239758, GSE207114, GSE161421) were identified and never accessed, so the hypothesis was not tested against primary human fetal ovarian tissue at any point.

### Knowledge gaps

**G1. The X-dosage-to-apelin edge has no mechanism and the one direct test contradicts it.**
Scope: the upstream arrow of the hypothesis. It matters because without it the model has no connection to Turner syndrome at all and becomes a general statement about granulosa growth factors. Checked: Balaton consensus XCI classification (APLN "Mostly S", escape fraction 0.00) and the isogenic GSE264742 contrast (APLN +1.187, padj 0.0080, wrong direction). Resolution: measure APLN and APLNR in isogenic 45,X versus 46,XX cells differentiated along the granulosa trajectory, with an escape-gene panel (ZFX, KDM6A, EIF1AX) as an internal dosage control.

**G2. The seed study's effect sizes cannot be recovered from the deposited data.**
Scope: all gene-level claims in [PMID 39543104](https://pubmed.ncbi.nlm.nih.gov/39543104/). It matters because the deposited table uses apeglm-style shrinkage with 2 donors per arm, so individual shrunken log2FC values are uninterpretable and most named marker genes were filtered out entirely. Checked: full lookup of all 14 genes in the deposited contrast (F010); search of the GSE271780 supplementary listing for a count matrix on 2026-12-05, which found none. Resolution: deposit of the raw count matrix, or publication of the unshrunken DE table and the exact enrichment input list.

**G3. No follicle-count phenotype exists for any apelin-axis perturbation.**
Scope: the downstream arrow from granulosa dysfunction to attrition. It matters because this arrow connects the model to the clinical phenotype of premature ovarian insufficiency. Checked: the available mouse evidence describes adult reproductive ageing ([PMID 29117554](https://pubmed.ncbi.nlm.nih.gov/29117554/)) and contains no primordial follicle counts. Resolution: ovarian reserve histomorphometry at postnatal day 7 and at 3, 6 and 12 months in Apln-null and Aplnr-null females against littermate controls.

**G4. Necessity versus sufficiency of apelin signalling in granulosa cells is untested.**
Scope: the middle arrow. It matters because exogenous ligand rescue of a cell-cycle deficit is compatible with apelin being a generic proliferative lever on cells arrested for an unrelated reason. Checked: the seed study's own framing, "supplementation with apelin ligands and activation of apelin/APJ downstream signaling via Akt/PKB restored cell cycle progression". Resolution: APLNR knockout or ML221 antagonism in karyotypically normal human granulosa-lineage cells, asking whether the TS phenotype is reproduced.

**G5. Conflicting replication across the two 45,X datasets.**
Scope: the pathway-level claim. The apelin set shifts in GSE271780 (padj 0.022, upward, d=0.20, unstable to ID mapping at padj 0.135) and is flat in GSE264742 (d=0.008, p=0.967), while the tight-junction set shows the reverse pattern. The cell type differs (iPSC-derived granulosa versus undifferentiated hiPSC), so this is not a clean failed replication. Resolution: run both gene sets on isogenic 45,X and 46,XX cells taken through the same granulosa differentiation protocol.

**G6. No human genetic or biomarker evidence links APLN or APLNR to ovarian insufficiency.**
Scope: source-level absence, verified. Checked on 2026-12-05 with passing positive controls: ClinGen gene-validity export (build 2026-12-05, 3,747 lines, 0 rows for APLN and APLNR, FMR1 and NR5A1 present), GenCC submissions (48,560 lines, 0 rows, BMP15 returns 4), ClinicalTrials.gov API v2 (0 studies on two queries, 4 on the fertility-preservation control). Resolution: rare-variant burden testing of APLN and APLNR in idiopathic primary ovarian insufficiency cohorts, or circulating apelin measurement in a TS cohort stratified by AMH.

**G7. Granulosa identity of the seed cultures is unverified at the RNA level.**
Scope: external validity of the model system. GATA4, FOXL2 and CYP19A1 are the defining granulosa markers and none cleared the expression filter in either arm of the deposited contrast, while AMHR2 sits at baseMean 33.7. Checked: F010. Resolution: side-by-side comparison of the iPSC-derived cultures against human fetal ovarian supporting cells, using the FOXL2-driven program of GSE282662 as the reference.

**G8. Monarch, DisGeNET and Open Targets were not queried.**
Scope: completeness of the source-absence claim in G6. The three registries actually checked are consistent in returning nothing, but a claim of complete absence across curated gene-disease resources is **unverified** without these. Resolution: run equivalent queries with matched positive controls and record the responses in the bundle.

---

## Alternative models

| Model | Relation to the seed hypothesis | Evidence standing in this run |
|---|---|---|
| **Escape-gene haploinsufficiency** (ZFX, KDM6A, EIF1AX, KDM5C, CD99, SLC25A6, XIST) | **Upstream cause.** The dosage-sensitive route the seed model needs but does not use | Quantitatively confirmed in isogenic 45,X: escape -0.419, PAR -0.954, subject +0.033, escape vs subject p=1.29e-09, d=-0.73. Prioritised independently across 72 TS patients and 58 controls ([PMID 42145970](https://pubmed.ncbi.nlm.nih.gov/42145970/)) |
| **Oocyte-granulosa tight-junction coupling failure** | **Parallel mechanism**, also somatic and granulosa-centred | The one competing set that replicates in isogenic 45,X (d=-0.237, padj=0.0165) where apelin does not. Named in [PMID 37033245](https://pubmed.ncbi.nlm.nih.gov/37033245/) |
| **Meiotic pairing failure and meiotic arrest** | **Alternative**, germ-cell-autonomous | Described in [PMID 37033245](https://pubmed.ncbi.nlm.nih.gov/37033245/). Partly in tension with the FISH finding that surviving oocytes are largely euploid ([PMID 31398245](https://pubmed.ncbi.nlm.nih.gov/31398245/)), which may reflect survivorship |
| **Reduced X-linked dosage of BMP15 and PGRMC1** | **Alternative** within the same reduced-dosage arm | Named in [PMID 37033245](https://pubmed.ncbi.nlm.nih.gov/37033245/). BMP15 has 4 GenCC submissions for ovarian dysgenesis where APLN has none, so it carries human genetic support the apelin axis lacks |
| **Generic cell-cycle and DNA-repair deficit in 45,X cells** | **Downstream consequence** that the apelin rescue acts on | Cell cycle and homologous recombination are the only sets significant in GSE271780 under both ID mappings (padj 7.0e-05 and 7.0e-04) and are also significant in isogenic 45,X |
| **Apelin loss as a marker of impaired granulosa differentiation** | **Reversed causal direction** within the seed model | Consistent with APLNR rising 2.9-fold on FOXL2 induction (GSE282662): a cell that fails to adopt the supporting-cell program would show low APLNR as a consequence of that failure |

---

## Discriminating tests

<i class="fa-flask"></i> **T1. Isogenic 45,X versus 46,XX granulosa differentiation time course.** Take matched isogenic hiPSC pairs (as in GSE264742) through a FOXL2-driven ovarian supporting-cell protocol (as in GSE282662) and sample at days 0, 4, 6 and 8. Measure APLN, APLNR, APELA, the tight-junction set (TJP1, CLDN11, GJA1), the escape panel (ZFX, KDM6A, EIF1AX) and cell-cycle markers. Expected under the seed model: APLN or APLNR falls specifically on the granulosa trajectory while escape genes fall at all timepoints. Expected under the alternatives: APLN stays flat or rises, and tight-junction genes fall. This single experiment resolves G1, G5 and G7 together and is the highest-value test available.

<i class="fa-flask"></i> **T2. Necessity test by receptor loss.** APLNR knockout or sustained ML221 antagonism in karyotypically normal human granulosa-lineage cells, scoring proliferation, GATA4 and FOXL2 expression, and cell-cycle distribution. Expected if apelin is necessary: the knockout phenocopies the TS culture phenotype. A null result would reduce the seed model to a statement that apelin is one of many Akt-activating levers.

<i class="fa-microscope"></i> **T3. Primordial follicle counts in Apln-null and Aplnr-null mice.** Serial-section histomorphometry at postnatal day 7, 3 months, 6 months and 12 months, females only, against littermate wild-type controls, with AMH as a secondary readout. This is the only measurement that tests the downstream arrow (G3). Expected under the seed model: reduced endowment at day 7 or accelerated depletion thereafter. The existing mouse data show accelerated reproductive ageing without any follicle count, so either outcome is informative.

<i class="fa-vial"></i> **T4. Apelin and ELABELA protein in TS ovarian cortex and follicular fluid.** Immunohistochemistry for apelin and APJ on cryopreserved cortex already collected in fertility-preservation programmes ([PMID 31398245](https://pubmed.ncbi.nlm.nih.gov/31398245/), [PMID 37120360](https://pubmed.ncbi.nlm.nih.gov/37120360/)), stratified by karyotype (45,X, 45,X/46,XX, structural X abnormality) and paired with the FISH scoring that establishes which granulosa cells are monosomic. Expected under the seed model: lower apelin or APJ staining in monosomic granulosa cells than in euploid neighbours within the same follicle, which gives a within-patient internal control.

<i class="fa-dna"></i> **T5. Rare-variant burden of APLN and APLNR in idiopathic primary ovarian insufficiency.** Exome or genome data from POI cohorts, testing APLN and APLNR against the curated POI gene set (BMP15, NR5A1, FMR1) as a positive control. This converts the registry absence (G6) from "nobody has looked" into a measured negative or a human genetic anchor.

<i class="fa-chart-column"></i> **T6. Re-analysis of GSE271780 from raw counts without shrinkage.** This requires the authors to deposit the count matrix, which was absent from the GEO supplementary listing on 2026-12-05. With counts, run DESeq2 with donor as a blocking factor where possible, report unshrunken log2FC, and re-run the apelin gene-set test with an explicit gene-ID mapping policy. This resolves G2 and settles whether the padj 0.022 versus 0.135 instability comes from annotation or from the underlying signal.

---

## Curation leads

<i class="fa-triangle-exclamation"></i> **All items below are leads requiring curator verification. None should be entered without independent checking of the snippet against the source abstract and of the computed values against the artifact bundle.**

### Candidate status change

Proposed: **EMERGING with an explicit contradicted-step annotation**, or **WEAKLY SUPPORTED** if the schema allows it. The grounds are that the upstream edge (X dosage to apelin) is contradicted by direct isogenic human data and by XCI classification, while the middle edge remains supported. A blanket downgrade would lose the genuine support for apelin in the granulosa lineage; leaving the status unqualified would overstate the chain.

### Candidate evidence references with exact abstract snippets to verify

| Reference | Stance | Snippet to verify |
|---|---|---|
| [PMID 32071206](https://pubmed.ncbi.nlm.nih.gov/32071206/) | REFUTE (upstream edge) | "In TS, almost all differentially expressed escape genes are down-regulated but most differentially expressed inactive genes are up-regulated." |
| [PMID 31398245](https://pubmed.ncbi.nlm.nih.gov/31398245/) | SUPPORT (somatic-relay architecture) | "Small ovarian follicles were detected in one-half of the patients studied, and X chromosome analysis revealed that most oocytes were normal, granulosa cells were largely monosomic, while stromal cells showed a high level of mosaicism." |
| [PMID 29117554](https://pubmed.ncbi.nlm.nih.gov/29117554/) | SUPPORT (signalling to reproductive phenotype) | "Reduced apln signaling perturbs organismal homeostasis; mice harboring genetic deficiency of aplnr or apln exhibit enhanced cardiovascular, renal, and reproductive aging." |
| [PMID 28532828](https://pubmed.ncbi.nlm.nih.gov/28532828/) | SUPPORT (apelin to Akt to granulosa proliferation) | "Apelin also increased cell proliferation and the phosphorylation level of 5'-monophosphate-activated protein kinase (AMPK), phosphatidyl inositol 3' kinase/Akt (Akt) and extracellular signal-regulated kinases (ERK1/2)." |
| [PMID 35355567](https://pubmed.ncbi.nlm.nih.gov/35355567/) | SUPPORT (cell-type plausibility) | "The mRNA and protein abundance of APLN was the highest in GCs of LF while the APJ expression enhanced with follicle enlargement in GCs" |
| [PMID 37033245](https://pubmed.ncbi.nlm.nih.gov/37033245/) | COMPETING | "Previous studies have shown that 45,X ovaries may tend to lose tight junctions which are essential for intercellular interactions." |
| [PMID 42483667](https://pubmed.ncbi.nlm.nih.gov/42483667/) | SUPPORT (states the gap) | "the role of X-monosomy in ovarian somatic cells, which provide the microenvironment essential for oocyte survival and development, remains poorly understood" |
| [PMID 39543104](https://pubmed.ncbi.nlm.nih.gov/39543104/) | QUALIFY the existing SUPPORT entry | "Supplementation with apelin ligands and activation of apelin/APJ downstream signaling via Akt/PKB restored cell cycle progression and marker gene expression." The explanation should state that this shows sufficiency, not endogenous deficiency |

### Candidate pathophysiology nodes and edges

Nodes to add: `apelin/APJ signalling in granulosa cells`; `ovarian supporting cell (pre-granulosa) differentiation program`; `oocyte-granulosa tight junction coupling`; `X-inactivation escape gene haploinsufficiency`.

Edges to add, with the proposed annotation:

- `FOXL2-driven supporting-cell program` → `APLNR expression`, **supported**, evidence GSE282662, log2 +1.55.
- `apelin/APJ signalling` → `granulosa proliferation via PI3K/Akt`, **supported**, evidence [PMID 28532828](https://pubmed.ncbi.nlm.nih.gov/28532828/), [PMID 36525863](https://pubmed.ncbi.nlm.nih.gov/36525863/), [PMID 39543104](https://pubmed.ncbi.nlm.nih.gov/39543104/).
- `45,X monosomy` → `reduced APLN expression`, **contradicted**, evidence Balaton "Mostly S" ([PMID 26500701](https://pubmed.ncbi.nlm.nih.gov/26500701/)) and GSE264742 (+1.187, padj 0.0080).
- `45,X monosomy` → `escape-gene haploinsufficiency` → `tight-junction loss`, **supported in isogenic data**, evidence GSE264742 (d=-0.237, padj 0.0165) and [PMID 37033245](https://pubmed.ncbi.nlm.nih.gov/37033245/).
- `impaired granulosa apelin signalling` → `follicular attrition`, **untested**, no evidence in any species.

### Candidate ontology terms

Cell types: granulosa cell (CL:0000501); ovarian supporting cell or pre-granulosa cell (CL:0002092, cumulus cell, is the nearest existing term and is a poor fit, so a curator should check for a fetal pre-granulosa term); induced pluripotent stem cell (CL:0002248). Processes: ovarian follicle development (GO:0001541); granulosa cell differentiation (GO:0060014); apelin receptor signaling pathway (GO:0060183); cell cycle (GO:0007049); bicellular tight junction assembly (GO:0070830); escape from X chromosome inactivation has no GO term, so a curator should decide on a free-text annotation. Disease: Turner syndrome (MONDO:0007075); premature ovarian failure (MONDO:0005387). All ontology identifiers above are proposals and were not resolved against a live ontology service in this run.

### Candidate subtype restrictions

The evidence base is almost entirely non-mosaic 45,X: GSE264742 is isogenic 45,X, the seed study used 2 probands (GM01176, GM06563), and the FISH studies cover numerical X abnormalities aged 2-18. Any entry should be restricted to **non-mosaic 45,X and mosaic TS with a 45,X line**, with no claim for structural X abnormalities. Clinical data support a karyotype gradient worth recording separately: 45,X patients show bilateral streak ovaries with no follicles while 45,X/46,XX patients retain the highest AMH, ovarian volume and estimated total follicle count ([PMID 41787530](https://pubmed.ncbi.nlm.nih.gov/41787530/)).

### Candidate `knowledge_gaps` entries

Each of G1 through G8 above is proposed verbatim as a `knowledge_gaps` entry, with G1 (contradicted upstream edge), G3 (no follicle-count phenotype) and G6 (verified registry absence) as the three that most change how the hypothesis should be read. G8 should be entered with the label **unverified** instead of as an absence claim, because Monarch, DisGeNET and Open Targets were not queried.

### Candidate discussion prompts

Does the KB want a convention for recording a hypothesis whose middle link is supported and whose upstream link is contradicted? The present status vocabulary collapses that onto a single axis. A second prompt: when a study's deposited data fail to corroborate its own abstract claims, as in F010, should that be recorded against the evidence item, against the hypothesis, or as a separate data-quality annotation?

---

## Proposed follow-up actions

<i class="fa-arrow-right"></i> Run T1 (isogenic granulosa differentiation time course). It is the single experiment that resolves the contradicted edge, the failed replication and the cell-identity problem at once, and both isogenic lines and the differentiation protocol already exist in published form.

<i class="fa-arrow-right"></i> Request the GSE271780 count matrix from the authors, or ask GEO curators to flag the submission as lacking raw counts. Without it, no independent party can recover the seed study's effect sizes.

<i class="fa-arrow-right"></i> Close G8 by querying Monarch, DisGeNET and Open Targets with matched positive controls, so the registry-absence claim becomes complete rather than partial.

<i class="fa-arrow-right"></i> Analyse GSE239758, GSE207114 and GSE161421 for apelin-axis expression in primary human fetal gonad, which would test whether APLNR induction in the GSE282662 model reflects the in vivo pre-granulosa program.

<i class="fa-arrow-right"></i> Record the tight-junction result as a candidate lead in its own right. It is the only gene set that moves in the direction the competing model predicts, in the isogenic system, at padj=0.0165, and it currently has no dedicated hypothesis entry.


## Artifacts

- [OpenScientist final report](openscientist_artifacts/final_report.html)
- [OpenScientist final report](openscientist_artifacts/final_report.pdf)
![OpenScientist fig geneset two datasets](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_figures_fig_geneset_two_datasets.png)
![OpenScientist fig mapping sensitivity](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_figures_fig_mapping_sensitivity.png)
![OpenScientist fig seed marker claims](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_figures_fig_seed_marker_claims.png)
- [OpenScientist ct aplnr poi](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_ct_aplnr_poi.json)
- [OpenScientist ct turner apelin](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_ct_turner_apelin.json)
- [OpenScientist ct turner fertpres](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_ct_turner_fertpres.json)
- [OpenScientist registry search log](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_logs_registry_search_log.md)
- [OpenScientist geneset mapping sensitivity](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_geneset_mapping_sensitivity.csv)
- [OpenScientist geneset tests](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_geneset_tests.csv)
- [OpenScientist gse282662 supporting cells](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_gse282662_supporting_cells.csv)
- [OpenScientist seed marker claims](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_seed_marker_claims.csv)
- [OpenScientist xci class shift GSE264742](openscientist_artifacts/kb_hypotheses_Turner_Syndrome_granulosa_apelin_model_openscientist_artifacts_tables_xci_class_shift_GSE264742.csv)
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
- [OpenScientist plot 7](openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](openscientist_artifacts/provenance_plot_8.png)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 12 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0010383` (1 mention)

11 of 12 terms resolved to a current term; the rest could not be looked up either way.