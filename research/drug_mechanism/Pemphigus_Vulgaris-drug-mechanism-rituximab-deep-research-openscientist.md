---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-11T04:20:59.785042'
end_time: '2026-12-11T04:49:00.479638'
duration_seconds: 1680.69
template_file: templates/drug_mechanism_research.md
template_sha: "39d2067d15700202e24fb289be3f60fcff9114f1"
template_variables:
  disease_name: Pemphigus Vulgaris
  drug: rituximab
  asserted_mechanism: Desmoglein-Specific B Cell Activation and Memory (depletion
    of CD20-positive desmoglein-specific memory B cells that replenish short-lived
    anti-desmoglein antibody-secreting cells)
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
    timeout: 3600
provider_instance_url: https://www.openscientist.io
provider_job_id: ebf7af1d-7221-4255-82d8-f072eb4059fb
provider_job_url: https://www.openscientist.io/job/ebf7af1d-7221-4255-82d8-f072eb4059fb
run_metadata:
  job_id: ebf7af1d-7221-4255-82d8-f072eb4059fb
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: openscientist
  succeeded: true
citation_count: 33
reference_validation:
  total_references: 33
  verified: 33
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 0
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:31392300
  - PMID:42836361
  relevance_assessed: 33
  on_topic: 24
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 16
  verified: 14
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 14
  labels_matching: 14
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Drug Therapeutic Mechanism Research Template

## Target Question

- **Disease:** Pemphigus Vulgaris
- **Drug:** rituximab
- **Mechanism asserted in the knowledge base:** Desmoglein-Specific B Cell Activation and Memory (depletion of CD20-positive desmoglein-specific memory B cells that replenish short-lived anti-desmoglein antibody-secreting cells)

## Research Objectives

A disease knowledge base links **rituximab** to the mechanism **"Desmoglein-Specific B Cell Activation and Memory (depletion of CD20-positive desmoglein-specific memory B cells that replenish short-lived anti-desmoglein antibody-secreting cells)"**
as the way it acts in **Pemphigus Vulgaris**. The drug's clinical effect may be well
established while its mechanism is not. Please determine **whether the mechanism by
which rituximab produces its therapeutic effect in Pemphigus Vulgaris has been established,
and if so, what it is.**

This report will be used to decide whether the knowledge base should record the
mechanism as known, as one of several candidates, or as an open knowledge gap.
Evidence that a mechanism is untested or disputed is as useful as evidence that it is
settled. Report it with the same care.

Every claim MUST cite a primary-literature source by PMID (or DOI) and include a short
verbatim quote from the cited paper's abstract that contains the claim. Do not
paraphrase. Do not invent PMIDs. If a claim is supported only by full text, say so.

---

### 1. Clinical effect

- State briefly what clinical benefit rituximab has in Pemphigus Vulgaris, and the strongest
  evidence for it (randomized trial, meta-analysis, observational, case series).
- Keep this short. It is context, not the question.

### 2. Candidate mechanisms

- List each molecular or cellular mechanism that has been proposed for rituximab's
  benefit **in this disease**, including "Desmoglein-Specific B Cell Activation and Memory (depletion of CD20-positive desmoglein-specific memory B cells that replenish short-lived anti-desmoglein antibody-secreting cells)".
- For each, say whether the drug's action on that target is itself established (for
  example, demonstrated binding or enzyme inhibition at clinically achieved
  concentrations).

### 3. Evidence that a mechanism mediates the benefit

This is the core question. For each candidate mechanism, report evidence that the
therapeutic effect **depends on** it, not merely that the drug also affects it:

- Genetic or pharmacological dissection (knockout, knockdown, a mutant target, a
  blocking agent) that abolishes the drug's effect.
- Target engagement or pathway readouts measured **in patients** with this disease,
  and whether they track clinical response.
- Analogues that hit the target without the benefit, or the benefit without the
  target.
- The model system for each finding (human, animal, cell culture), and whether its
  dose is clinically relevant.

### 4. Explicit statements of uncertainty

- Quote reviews, guidelines, trial protocols, or labels that state the mechanism in
  this disease is unknown, unclear, incompletely understood, or disputed.
- Quote any that state it is established.

### 5. Assessment

- Conclude with one of: **established** (state the mechanism), **leading candidate
  with partial support**, **several competing candidates**, or **unknown**.
- Say what experiment or measurement would most directly settle it.

### 6. Evidence refuting "Desmoglein-Specific B Cell Activation and Memory (depletion of CD20-positive desmoglein-specific memory B cells that replenish short-lived anti-desmoglein antibody-secreting cells)"

- Report findings that argue against the asserted mechanism mediating the benefit in
  Pemphigus Vulgaris, with PMIDs and quotes. Give these the same prominence as
  supporting findings.


## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

# Has rituximab's therapeutic mechanism in pemphigus vulgaris been established?

**Assessment: <i class="fa-scale-balanced"></i> several competing candidates.** The knowledge base should record "Desmoglein-Specific B Cell Activation and Memory" as one of several candidates, not as known.

## Summary

The clinical effect of NCIT:C1702 (Rituximab) in MONDO:0008219 (pemphigus vulgaris) is settled by a randomized trial with a large effect size. The mechanism is not. Across 80 papers reviewed in five iterations, no study dissects which of the changes rituximab produces in a patient is the one that delivers the benefit. Four mechanisms move together after a single dose, and every published measurement that separates responders from non-responders moves all four at once.

The asserted mechanism, depletion of CD20-positive desmoglein-specific memory B cells that replenish short-lived anti-desmoglein antibody-secreting cells, has the best in-patient pharmacodynamic support of the four. Anti-desmoglein IgG falls in remitters and rises in relapsers while antimicrobial IgG stays stable ([PMID: 18563177](https://pubmed.ncbi.nlm.nih.gov/18563177/)), and a corticosteroid-controlled post hoc analysis of the Ritux 3 trial shows IgG-switched desmoglein-specific CL:0000979 (IgG memory B cell) fall after rituximab and not after corticosteroids ([PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/)). Both are correlations within treated cohorts. The authors of the second paper attribute the durable response to a different candidate, the parallel loss of Dsg3-specific CL:0002038 (T follicular helper cell), measured in the same patients.

Four findings argue against the asserted mechanism in the specific form stated. Dsg3-specific memory B cells are detectable in healthy HLA-matched individuals and are significantly increased, not absent, in patients in clinical remission ([PMID: 31258541](https://pubmed.ncbi.nlm.nih.gov/31258541/)). The anti-DSG3 humoral response narrows but survives complete remission, with IgG4 still the dominant subclass ([PMID: 35371083](https://pubmed.ncbi.nlm.nih.gov/35371083/)). The readout is not specific to CD20 action, since FcRn blockade with efgartigimod lowers desmoglein-specific B cells without depleting B cells ([PMID: 35663943](https://pubmed.ncbi.nlm.nih.gov/35663943/)). The activation limb of the named mechanism fails pharmacologically, since BTK inhibition with rilzabrutinib missed its phase 3 primary endpoint ([PMID: 38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/)). A fifth observation weakens the quantitative form of the model: efficacy is flat from 100 mg to 2000 mg ([PMID: 40787442](https://pubmed.ncbi.nlm.nih.gov/40787442/), [PMID: 40688140](https://pubmed.ncbi.nlm.nih.gov/40688140/), [PMID: 43101486](https://pubmed.ncbi.nlm.nih.gov/43101486/)).

{{figure:plot_5.png|caption=Each candidate mechanism scored against the five criteria the research question asks for. No candidate has a causal dissection with rituximab. Drug action on the target is established for pan-CD20 depletion and for the desmoglein-specific subset, and indirect for the Tfh and regulatory B cell candidates.}}

---

## 1. Clinical effect

<i class="fa-heart-pulse"></i> Rituximab plus a short prednisone course beats CHEBI:8382 (prednisone) alone as first-line treatment for moderate-to-severe pemphigus.

| Study | Design | Result |
|---|---|---|
| Ritux 3, month 24 ([PMID: 31487383](https://pubmed.ncbi.nlm.nih.gov/31487383/)) | Open-label RCT, 25 French centres | "At month 24, 34 of 38 patients (90%) on rituximab plus prednisone achieved CRoff ≥ 2 months vs. 10 of 36 patients (28%) on prednisone alone." |
| Ritux 3, 7-year follow-up ([PMID: 38265821](https://pubmed.ncbi.nlm.nih.gov/38265821/)) | Extended follow-up of the same RCT | "Forty-three patients (93%) from the rituximab plus prednisone and 17 patients (39%) from the prednisone-alone group had achieved complete remission without corticosteroids at any time during the follow-up." |
| Network meta-analysis ([PMID: 32798583](https://pubmed.ncbi.nlm.nih.gov/32798583/)) | 10 RCTs, 592 patients | "rituximab was the most effective for achieving remission and was more effective than steroid alone (odds ratio, 14.35; 95% confidence interval [CI], 4.71-43.68)" |

A fraction of patients do not benefit ([PMID: 42836361](https://pubmed.ncbi.nlm.nih.gov/42836361/)): "approximately 20-30% of patients relapse or fail to respond".

That is the context. The rest of this report is about why rituximab works, which is the open question.

---

## 2. Candidate mechanisms

Rituximab binds CD20, the product of HGNC:7315 (MS4A1), on CL:0000236 (B cell). Target engagement and peripheral B cell depletion in pemphigus patients are established by direct measurement ([PMID: 18563177](https://pubmed.ncbi.nlm.nih.gov/18563177/)): "The total depletion of peripheral B cells led to a significant decrease of total serum IgM but not IgG levels."

| Candidate | Is drug action on the target established? | In-patient evidence it moves |
|---|---|---|
| **(a)** Depletion of desmoglein-specific CL:0000979 (IgG memory B cell), the asserted mechanism | <i class="fa-circle-check"></i> Yes. These cells carry CD20 and are depleted by the drug. | [PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/), [PMID: 23467561](https://pubmed.ncbi.nlm.nih.gov/23467561/), [PMID: 35983042](https://pubmed.ncbi.nlm.nih.gov/35983042/) |
| **(b)** Loss of Dsg3-specific CL:0002038 (T follicular helper cell) | <i class="fa-circle-question"></i> Indirect. Tfh cells do not carry CD20, so the effect is downstream of B cell loss. | [PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/), tetramer-defined |
| **(c)** Reconstitution with IL-10 regulatory B cells and CL:0000818 (transitional stage B cell) | <i class="fa-circle-question"></i> Indirect. This is a repopulation effect, not a depletion effect. | [PMID: 23467561](https://pubmed.ncbi.nlm.nih.gov/23467561/), [PMID: 18563177](https://pubmed.ncbi.nlm.nih.gov/18563177/) |
| **(d)** Non-specific pan-CD20 depletion of the whole autoreactive lineage | <i class="fa-circle-check"></i> Yes, and this is the simplest reading of the pharmacology. | [PMID: 25142730](https://pubmed.ncbi.nlm.nih.gov/25142730/), [PMID: 40826847](https://pubmed.ncbi.nlm.nih.gov/40826847/) |

### (a) Desmoglein-specific memory B cell depletion

The post hoc immunological analysis of the Ritux 3 RCT provides the measurement ([PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/)): "This post hoc analysis of the RITUX3 trial showed that RTX induced a significant decrease of IgG-switched DSG-specific memory B cells. Accordingly, anti-DSG antibody-secreting cells were no longer detected in patients in complete remission after RTX." The randomized comparator arm gives this its weight: "In contrast, corticosteroids did not modify the frequency or the phenotype of DSG-specific memory B cells, and anti-DSG antibody-secreting cells were still detected after treatment, even in patients in remission."

That second sentence cuts both ways. It shows rituximab does something corticosteroids do not. It also shows that clinical remission can occur while the desmoglein-specific memory compartment and its antibody-secreting output remain intact, since the corticosteroid patients in remission still had both. Depletion of this compartment is therefore not necessary for remission as such, at most for remission that lasts off therapy.

Timing of treatment relates to the size of the autoreactive memory pool ([PMID: 35983042](https://pubmed.ncbi.nlm.nih.gov/35983042/)): "the relative frequencies of desmoglein 3-specific CD11c+CD27-IgD- atypical memory B cells positively correlated with the periods from disease onset to rituximab treatment and to PRMT and the total systemic corticosteroid intake until PRMT."

### (b) Dsg3-specific T follicular helper cell loss

The same Ritux 3 post hoc paper measured this candidate in the same patients ([PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/)): "Using peptide-HLADRB1∗0402 tetramer staining, we identified DSG-3-specific T follicular helper cells, which dramatically decreased after RTX, while remaining stable after corticosteroid treatment." The paper's own conclusion favours this candidate: "Our findings suggest that long-lasting response to RTX in pemphigus relies on the decrease of DSG-specific circulating T follicular helper cells".

The mouse model supports a required T cell contribution ([PMID: 11857336](https://pubmed.ncbi.nlm.nih.gov/11857336/)): "pathogenic anti-Dsg3 IgG production was observed only with a combination of Dsg3(-/-) T and Dsg3(-/-) B cells but not with the other combinations." Autoreactive B cells alone do not produce disease.

### (c) Regulatory and transitional B cell reconstitution

In the longest-follow-up human series, 22 patients at a median 79 months ([PMID: 23467561](https://pubmed.ncbi.nlm.nih.gov/23467561/)): "patients in CR had a fourfold higher number of transitional B cells and interleukin-10-secreting regulatory B cells than those in IR". The same patients also showed the asserted mechanism's readout: "CR was associated with modification of the initial B cell repertoire and the disappearance of desmoglein-specific circulating immunoglobulin G-positive (IgG(+)) B lymphocytes, whereas a skewed B cell repertoire was observed in patients in IR."

The classical CL:0000815 (regulatory T cell) version of this candidate is not supported ([PMID: 27576321](https://pubmed.ncbi.nlm.nih.gov/27576321/)): "No direct relationship between clinical severity and CD4+CD25+FoxP3 cell counts was found."

### (d) Non-specific pan-CD20 depletion

Antibody phage display tracking of anti-Dsg3 IgG+ clones over 14 patient years found persistent clonal lines with almost no new clones arising ([PMID: 25142730](https://pubmed.ncbi.nlm.nih.gov/25142730/)): "Therapy such as rituximab, aimed at eliminating these aberrant sets of lineages, may be effective for disease because new ones are unlikely to develop." The hedge ("may be effective") and the sample size (n=2 for the rituximab observation) are the paper's own.

A fifth idea has been proposed without a specified molecular route ([PMID: 18997839](https://pubmed.ncbi.nlm.nih.gov/18997839/), titled *Rituximab immunotherapy in pemphigus: therapeutic effects beyond B-cell depletion*): "These novel aspects may contribute to the clinical responses observed in patients."

**Candidates (a) through (d) are not independent.** One dose of rituximab produces all four changes in the same patient at the same time, and every study cited above measured them in rituximab-treated patients without a way to vary one while holding the others fixed.

---

## 3. Evidence that a mechanism mediates the benefit

### 3.1 Genetic or pharmacological dissection

<i class="fa-circle-xmark"></i> **None exists for rituximab in pemphigus vulgaris.** This is a gap of execution, not of possibility. The dissection tool exists and has been used on three other interventions.

The Amagai active pemphigus model transfers Dsg3-deficient splenocytes into Rag2-deficient recipients expressing Dsg3, producing stable anti-Dsg3 IgG and suprabasilar acantholysis ([PMID: 11857336](https://pubmed.ncbi.nlm.nih.gov/11857336/), [PMID: 15327541](https://pubmed.ncbi.nlm.nih.gov/15327541/)), and was characterized across 90 mice ([PMID: 20201956](https://pubmed.ncbi.nlm.nih.gov/20201956/)).

| Intervention tested in the active PV mouse model | Result | PMID |
|---|---|---|
| <i class="fa-circle-check"></i> Anti-CD154 (CD40 ligand) blockade, before transfer | "anti-CD154 mAb almost completely blocked the anti-Dsg3 IgG production and prevented blister formation" | [16417225](https://pubmed.ncbi.nlm.nih.gov/16417225/) |
| <i class="fa-circle-check"></i> Treg adoptive transfer and depletion | "the adoptive transfer of Tregs and the depletion of endogenous Tregs suppressed and augmented, respectively, the anti-Dsg3 antibody production" | [21525154](https://pubmed.ncbi.nlm.nih.gov/21525154/) |
| <i class="fa-circle-check"></i> Cyclophosphamide, preventive | "Cyclophosphamide significantly inhibited disease development in a preventive setting, and mice were free of symptoms 35 days after discontinuing the treatment." | [20201956](https://pubmed.ncbi.nlm.nih.gov/20201956/) |
| <i class="fa-circle-check"></i> T and B cell requirement | "pathogenic anti-Dsg3 IgG production was observed only with a combination of Dsg3(-/-) T and Dsg3(-/-) B cells but not with the other combinations" | [11857336](https://pubmed.ncbi.nlm.nih.gov/11857336/) |
| <i class="fa-circle-xmark"></i> Anti-CD20 depletion | No published experiment retrieved | none found |

The CD40/CD154 experiment also shows the model can distinguish prevention from reversal, since the same antibody given after disease onset produced no significant suppression. A technical reason explains why anti-CD20 has not been run: rituximab binds human CD20 and not mouse CD20, so the experiment needs an anti-mouse CD20 reagent or a human CD20 transgenic host. Neither is out of reach.

{{figure:plot_3.png|caption=Left: the selectivity of rituximab's humoral effect in 21 pemphigus patients (PMID 18563177), with anti-desmoglein IgG falling in remitters and antimicrobial IgG stable. Right: interventions that have and have not been causally dissected in the Dsg3-deficient active pemphigus mouse model. Anti-CD20 depletion is the gap.}}

The one experiment that isolates the asserted target uses a cell therapy ([PMID: 32817591](https://pubmed.ncbi.nlm.nih.gov/32817591/)): "DSG3-CAART specifically lysed human anti-DSG3 B cells from PV patients and demonstrated activity consistent with a threshold dose in vivo, resulting in decreased target cell burden, decreased serum and tissue-bound autoantibodies, and increased DSG3-CAART engraftment", and "In a PV active immune model with physiologic anti-DSG3 IgG levels, DSG3-CAART inhibited antibody responses against pathogenic DSG3 epitopes and autoantibody binding to epithelial tissues, leading to clinical and histologic resolution of blisters." An earlier report of the platform confirms the specificity ([PMID: 27365313](https://pubmed.ncbi.nlm.nih.gov/27365313/)): "Dsg3 CAAR-T cells exhibit specific cytotoxicity against cells expressing anti-Dsg3 BCRs in vitro and expand, persist, and specifically eliminate Dsg3-specific B cells in vivo."

<i class="fa-lightbulb"></i> This is a **sufficiency** result for the desmoglein-specific compartment in a mouse, not a **necessity** result for rituximab in humans. Three gaps separate it from the asserted mechanism. The agent is a cell therapy, not rituximab. The system is a mouse active immune model. CAART kills any DSG3-binding B lineage cell including CL:0000786 (plasma cell) that has lost CD20, while rituximab spares those cells, so the two interventions do not engage the same cell set. No clinical efficacy result from the first-in-human DSG3-CAART trial was retrieved.

### 3.2 Target engagement tracked in patients

<i class="fa-circle-check"></i> The strongest in-patient support for the asserted mechanism is the selectivity of the humoral effect, in 21 prospectively followed patients ([PMID: 18563177](https://pubmed.ncbi.nlm.nih.gov/18563177/)): "In most patients, clinical response to rituximab was closely related to the evolution of anti-Dsg autoantibodies that decreased in patients who achieved complete remission, whereas they remained unchanged or reincreased in relapsing patients." The internal negative control is the strength of this study: "In contrast, serum antimicrobial IgG remained stable after rituximab treatment."

An alternative reading of that same selectivity exists. Anti-Dsg IgG may derive from short-lived antibody-secreting cells and antimicrobial IgG from long-lived bone marrow plasma cells. On that reading the dissociation reflects a difference in antibody-secreting cell lifespan, which is compatible with the asserted mechanism but does not require desmoglein-specific memory B cell depletion to be what delivers the clinical benefit.

Clonal evidence exists in two patients ([PMID: 25666671](https://pubmed.ncbi.nlm.nih.gov/25666671/)): "the disappearance of anti-Dsg3 B-cell clones in two patients during long-term rituximab-induced remission supports the therapeutic potential of rituximab".

<i class="fa-circle-xmark"></i> Bulk B cell repopulation does not track relapse, in the only prospective cohort that tested it directly (44 patients, 24 relapses) ([PMID: 40826847](https://pubmed.ncbi.nlm.nih.gov/40826847/)): "There was no significant difference in the relapse rates based on B-cell repopulation (p=0.20)." Depth of initial depletion does matter: "Early relapse rates were significantly higher in patients with incomplete B-cell depletion at 3 months (100% vs 35%; p=0.02)."

What tracks relapse is the breadth of the anti-DSG3 subclass repertoire ([PMID: 35371083](https://pubmed.ncbi.nlm.nih.gov/35371083/)): "The presence of three or more anti-DSG3 IgG subclasses was predictive of relapse, in particular when it included IgG3, with a positive predictive value of 62.5% and a negative predictive value of 92%."

All of these are correlations within treated cohorts. Every one of these readouts moves together after a single intervention, so none of them discriminates among candidates (a) through (d).

### 3.3 Analogues that hit the target without benefit, or benefit without the target

<i class="fa-scale-balanced"></i> Both directions exist, and both weaken the asserted mechanism.

**Benefit without engaging the asserted target.** Efgartigimod blocks FcRn and does not deplete B cells ([PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)): "Efgartigimod, a human IgG1 antibody Fc fragment, blocks the neonatal Fc receptor, decreasing IgG recycling and reducing both healthy and pathogenic IgG autoantibody levels."

**The asserted readout moves under a mechanistically unrelated drug.** The secondary analysis of the phase 2 efgartigimod trial is titled *FcRn Antagonism Leads to a Decrease of Desmoglein-Specific B Cells* ([PMID: 35663943](https://pubmed.ncbi.nlm.nih.gov/35663943/)). The abstract-level claim is "Treatment resulted in reduction of total IgG as well as autoreactive IgG antibody levels", and the study "assessed antigen-specific B-cell responses, followed T- and B-cell immunophenotypes, and analyzed how different immunophenotypes link to clinical response". <i class="fa-triangle-exclamation"></i> The desmoglein-specific B cell decrease itself appears in the title and the full text; this report does not quote an abstract sentence for it.

**Hitting the activation limb without benefit.** The asserted mechanism is named "Desmoglein-Specific B Cell **Activation** and Memory". Rilzabrutinib blocks BTK, the node downstream of the B cell receptor, in 65 patients versus 66 on placebo ([PMID: 38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/)): "was not significant for 13 of 54 (24%) rilzabrutinib versus 10 of 55 (18%) placebo patients with PV (P = .45)", following a phase 2 that had looked positive: "The phase 2 pemphigus study of oral, reversible, covalent Bruton tyrosine kinase inhibitor rilzabrutinib demonstrated rapid and sustained efficacy with well-tolerated safety." Blocking B cell receptor signalling does not remove cells, so this narrows the asserted mechanism to its depletion half.

{{figure:plot_2.png|caption=Left: rituximab efficacy in pemphigus is flat from 100 mg to 2000 mg, so exposure-response gives no mechanistic discrimination. Right: dissociation of target engagement from clinical benefit across four pemphigus drugs. Efgartigimod lowers desmoglein-specific B cells without depleting B cells; rilzabrutinib blocks B cell receptor signalling without clinical benefit.}}

### 3.4 Dose relevance

The dose-response for rituximab in pemphigus is close to flat across a twentyfold range, which is hard to reconcile with a mechanism requiring quantitative clearance of a rare cell population.

| Comparison | Result | PMID |
|---|---|---|
| High-dose vs low-dose, 5 comparative plus 9 single-arm studies | "Comparative data revealed no statistically significant differences between the high-dose and low-dose RTX groups in CR, relapse rates, TDC, time to CR, and cumulative corticosteroid dose." | [40787442](https://pubmed.ncbi.nlm.nih.gov/40787442/) |
| 2 x 500 mg (n=43) vs 2 x 1 g (n=14) | 97.5% vs 100% remission at 6 months, not statistically significant | [40688140](https://pubmed.ncbi.nlm.nih.gov/40688140/) |
| Single 100 mg infusion, one patient | "This case suggests that a single ultra-low-dose (100 mg) rituximab infusion may be a viable therapeutic option for pemphigus vulgaris, even without completing the planned two-dose regimen." | [43101486](https://pubmed.ncbi.nlm.nih.gov/43101486/) |
| Weight-adjusted vs fixed dosing, 105 patients | "Weight-adjusted rituximab dosing was associated with a higher likelihood of achieving CR off oral immunosuppressive therapy after the first rituximab cycle than the fixed-dose regimen (hazard ratio = 2.49, P = .01)." | [42857072](https://pubmed.ncbi.nlm.nih.gov/42857072/) |

<i class="fa-scale-balanced"></i> The last row contradicts the first three, so the dose question itself is unsettled. Peripheral CD20+ B cell depletion is near-complete at all of these doses, so a flat efficacy curve fits depletion saturating early and fits any other mechanism saturating at low occupancy equally well.

### 3.5 Model systems and dose relevance by finding

| Finding | System | Clinically relevant dose? |
|---|---|---|
| Ritux 3 efficacy and immunology ([31487383](https://pubmed.ncbi.nlm.nih.gov/31487383/), [33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/)) | Human, randomized | Yes, the approved regimen |
| Autoantibody selectivity ([18563177](https://pubmed.ncbi.nlm.nih.gov/18563177/)) | Human, prospective, n=21 | Yes |
| Regulatory B cell reconstitution ([23467561](https://pubmed.ncbi.nlm.nih.gov/23467561/)) | Human, n=22, median 79 months | Yes |
| Relapse biomarkers ([40826847](https://pubmed.ncbi.nlm.nih.gov/40826847/), [35371083](https://pubmed.ncbi.nlm.nih.gov/35371083/)) | Human cohorts | Yes |
| Dsg3-specific B cells in health and remission ([31258541](https://pubmed.ncbi.nlm.nih.gov/31258541/)) | Human, 14 patients plus 14 controls | No drug exposure under study |
| CD40/CD154, Treg, cyclophosphamide dissections ([16417225](https://pubmed.ncbi.nlm.nih.gov/16417225/), [21525154](https://pubmed.ncbi.nlm.nih.gov/21525154/), [20201956](https://pubmed.ncbi.nlm.nih.gov/20201956/)) | Mouse active PV model | Not applicable to rituximab |
| DSG3-CAART ([32817591](https://pubmed.ncbi.nlm.nih.gov/32817591/)) | Human cells in vitro plus mouse active immune model | Threshold dose defined in mouse |

---

## 4. Explicit statements of uncertainty

<i class="fa-book-open"></i> No source retrieved across 80 papers states that the mechanism of rituximab in pemphigus vulgaris is established.

Statements that it is unclear:

- [PMID: 38504438](https://pubmed.ncbi.nlm.nih.gov/38504438/), a 2024 narrative review on B cells in pemphigus vulgaris: "However, the exact pathomechanism, mechanisms of onset, disease course and relapse remain unclear."
- [PMID: 31392300](https://pubmed.ncbi.nlm.nih.gov/31392300/), a rituximab review that lists pemphigus vulgaris among the approved indications: "the exact mechanisms by which it exerts its effect in the aforementioned condition remain unclear but may be related to its long-term effects on plasma cell development and the impact on B-cell modulation of T cell responses". <i class="fa-triangle-exclamation"></i> The referent of "the aforementioned condition" is ambiguous in the retrievable abstract and may be renal disease, so this quote carries that caveat.
- [PMID: 18997839](https://pubmed.ncbi.nlm.nih.gov/18997839/), a commentary titled *Rituximab immunotherapy in pemphigus: therapeutic effects beyond B-cell depletion*: "These novel aspects may contribute to the clinical responses observed in patients."
- [PMID: 42836361](https://pubmed.ncbi.nlm.nih.gov/42836361/), a 2026 review listing mechanisms of rituximab failure: "persistence of long-lived plasma cells in bone marrow niches that evade anti-CD20 depletion".

The nearest thing to a positive claim is the Ritux 3 post hoc conclusion, which is hedged and names a different candidate from the asserted one ([PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/)): "Our findings suggest that long-lasting response to RTX in pemphigus relies on the decrease of DSG-specific circulating T follicular helper cells".

<i class="fa-triangle-exclamation"></i> **Label evidence not obtained.** Three attempts to retrieve section 12.1 of the RITUXAN prescribing information for the pemphigus vulgaris indication returned corrupted or truncated text. No claim is made here about what the label says.

---

## 5. Assessment

### <i class="fa-scale-balanced"></i> Several competing candidates

Depletion of CD20-positive desmoglein-specific memory B cells is the **leading candidate**, and its support is entirely correlative. The two strongest studies are the selectivity of the humoral effect with antimicrobial IgG spared ([PMID: 18563177](https://pubmed.ncbi.nlm.nih.gov/18563177/)) and the corticosteroid-controlled Ritux 3 post hoc measurement ([PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/)). Three other candidates are supported by measurements taken from the same patients at the same timepoints, so no published dataset separates them. The paper that supplies the best evidence for the asserted mechanism concludes in favour of a different one.

**Recommendation for the knowledge base:** record the mechanism as one of several candidates, not as known.

{{figure:plot_1.png|caption=Evidence map scoring each candidate mechanism for rituximab in pemphigus vulgaris against four criteria. Target engagement is established for the CD20-bearing candidates; causal dissection is absent for all four.}}

### What would settle it

<i class="fa-flask"></i> **First, the DSG3-CAART clinical efficacy readout in mucosal pemphigus vulgaris.** That agent removes the desmoglein-specific B cell compartment and leaves the rest of the CD20-positive pool intact. Benefit comparable to rituximab would establish the antigen-specific compartment as sufficient in humans. Failure would refute the asserted mechanism directly. The preclinical package is published ([PMID: 32817591](https://pubmed.ncbi.nlm.nih.gov/32817591/)) and the human efficacy result is not.

<i class="fa-flask"></i> **Second, anti-CD20 depletion in the Dsg3-deficient to Rag2-deficient active pemphigus model**, using an anti-mouse CD20 antibody or a human CD20 transgenic host, with depletion timed before and after disease onset. The model already supports this design ([PMID: 16417225](https://pubmed.ncbi.nlm.nih.gov/16417225/), [PMID: 21525154](https://pubmed.ncbi.nlm.nih.gov/21525154/), [PMID: 20201956](https://pubmed.ncbi.nlm.nih.gov/20201956/)), and the before-versus-after contrast in the anti-CD154 study shows it can distinguish prevention from reversal.

<i class="fa-vial"></i> **Third, a cheaper measurement that would narrow the field:** track tetramer-defined Dsg3-specific Tfh cells and Dsg-specific memory B cells in the same patients under efgartigimod, which produces measurable immunological effects without depleting B cells. Divergence between the two readouts in responders would separate candidates (a) and (b).

---

## 6. Evidence refuting the asserted mechanism

<i class="fa-circle-xmark"></i> Four findings argue against "depletion of CD20-positive desmoglein-specific memory B cells that replenish short-lived anti-desmoglein antibody-secreting cells" as the mediator of benefit. A fifth weakens its quantitative form.

### 6.1 The compartment persists through remission, and it exists in healthy people

Flow cytometry with fluorescently labelled recombinant human Dsg3 in 14 pemphigus vulgaris patients and 14 healthy individuals ([PMID: 31258541](https://pubmed.ncbi.nlm.nih.gov/31258541/)): "Dsg3-specific B cells could be detected at low frequencies (0.11-0.53% of CD19+ B cells) and numbers of Dsg3-specific memory B cells were significantly increased in PV patients in clinical remission receiving minimal immunosuppressive therapy." The persisting cells are functionally competent: "we confirmed in vitro that Dsg3-reactive memory B cells were able to produce anti-Dsg3 IgG autoantibodies upon ex vivo activation."

Desmoglein-directed autoreactivity also exists in the healthy T cell compartment ([PMID: 12496453](https://pubmed.ncbi.nlm.nih.gov/12496453/)): "healthy carriers of the PV-associated HLA class II alleles, DRB1*0402 and DQB1*0503, exhibited exclusively Dsg3-reactive Th1 cell responses, while healthy carriers of other HLA class II alleles did not", confirmed independently ([PMID: 9540980](https://pubmed.ncbi.nlm.nih.gov/9540980/)): "Healthy carriers of major histocompatibility complex class II alleles identical or similar to those that are highly prevalent in pemphigus vulgaris, namely DRbeta1*0402 and DRbeta1*1401, also mount T cell responses against Dsg3."

Presence of the compartment is therefore not sufficient for disease, and its absence is not required for remission. <i class="fa-triangle-exclamation"></i> The remission patients in [PMID: 31258541](https://pubmed.ncbi.nlm.nih.gov/31258541/) were on minimal immunosuppressive therapy and were not stated to be rituximab-treated, so this does not measure the post-rituximab compartment directly.

{{figure:plot_4.png|caption=Left: what the asserted depletion model predicts about the desmoglein-specific compartment in health, active disease and remission, set against what was measured (PMID 31258541, 12496453, 9540980). Right: anti-DSG3 IgG subclass breadth across treatment states (PMID 35371083), showing the autoreactive humoral response narrows but survives complete remission.}}

### 6.2 The autoreactive humoral response narrows but survives complete remission

Anti-DSG3 IgG subclass distribution measured by addressable-laser bead immunoassay in 65 baseline sera, 33 from rituximab-treated and 32 from corticosteroid-treated patients ([PMID: 35371083](https://pubmed.ncbi.nlm.nih.gov/35371083/)): "Sixty-three percent of these baseline sera contained 2 or more anti-DSG3 IgG subclasses versus 35.7% of sera from patients in complete remission (CR) and 75.0% of sera from patients with persistent disease activity after treatment." The dominant pathogenic subclass does not disappear: "IgG4 was the most frequently detected anti-DSG3 IgG subclass, both in patients with disease activity and in those in CR."

Remission coexists with a residual desmoglein-specific humoral output. That fits a model where rituximab reduces the quantity and restricts the diversity of autoreactive output and is hard to reconcile with a model requiring elimination of the desmoglein-specific memory compartment.

### 6.3 The readout is not specific to anti-CD20 action

Efgartigimod blocks FcRn, does not deplete B cells, and lowers desmoglein-specific B cells ([PMID: 35663943](https://pubmed.ncbi.nlm.nih.gov/35663943/), title; abstract-level claim: "Treatment resulted in reduction of total IgG as well as autoreactive IgG antibody levels"). A readout that moves under a mechanistically unrelated drug cannot by itself identify rituximab's mechanism. It also raises the reverse-causation possibility that the desmoglein-specific B cell decline follows reduced autoantibody-driven inflammation instead of driving it.

### 6.4 The activation limb fails pharmacologically

If benefit required interrupting desmoglein-specific B cell activation, blocking B cell receptor signalling should work. It did not, in 131 randomized patients ([PMID: 38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/)): "was not significant for 13 of 54 (24%) rilzabrutinib versus 10 of 55 (18%) placebo patients with PV (P = .45)".

### 6.5 Dose-response is flat

If benefit scaled with completeness of removing a rare cell population, dose should matter across a fourfold range ([PMID: 40787442](https://pubmed.ncbi.nlm.nih.gov/40787442/)): "Comparative data revealed no statistically significant differences between the high-dose and low-dose RTX groups in CR, relapse rates, TDC, time to CR, and cumulative corticosteroid dose." One real-world cohort contradicts this for weight-adjusted dosing ([PMID: 42857072](https://pubmed.ncbi.nlm.nih.gov/42857072/)).

### 6.6 What survives

The asserted mechanism retains real support: the selectivity of the humoral effect with antimicrobial IgG spared ([PMID: 18563177](https://pubmed.ncbi.nlm.nih.gov/18563177/)), the corticosteroid-controlled contrast in the Ritux 3 post hoc analysis ([PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/)), and the sufficiency of antigen-specific depletion in a mouse model ([PMID: 32817591](https://pubmed.ncbi.nlm.nih.gov/32817591/)). The refuting evidence does not eliminate it. It moves the probable mechanism from clonal erasure toward resetting the activated, class-switched, T-helper-supported fraction of a compartment that persists.

---

## Mechanistic model

The findings assemble into a causal chain in which the established links sit at the two ends and the untested link sits in the middle.

```dot
digraph mechanism {
  rankdir=TB;
  "Rituximab binds CD20\n(MS4A1)" -> "Peripheral B cell\ndepletion";
  "Peripheral B cell\ndepletion" -> "Dsg-specific IgG+\nmemory B cells fall\n(a, asserted)";
  "Peripheral B cell\ndepletion" -> "Dsg3-specific Tfh\ncells fall\n(b)";
  "Peripheral B cell\ndepletion" -> "Breg / transitional\nB cell reconstitution\n(c)";
  "Peripheral B cell\ndepletion" -> "Whole autoreactive\nlineage removed\n(d)";
  "Dsg-specific IgG+\nmemory B cells fall\n(a, asserted)" -> "Anti-Dsg IgG falls,\nantimicrobial IgG spared" [style=dashed];
  "Dsg3-specific Tfh\ncells fall\n(b)" -> "Anti-Dsg IgG falls,\nantimicrobial IgG spared" [style=dashed];
  "Breg / transitional\nB cell reconstitution\n(c)" -> "Anti-Dsg IgG falls,\nantimicrobial IgG spared" [style=dashed];
  "Whole autoreactive\nlineage removed\n(d)" -> "Anti-Dsg IgG falls,\nantimicrobial IgG spared" [style=dashed];
  "Anti-Dsg IgG falls,\nantimicrobial IgG spared" -> "Desmosome adhesion\nrestored";
  "Desmosome adhesion\nrestored" -> "Blisters heal,\n90% CR off steroids";
  "CD20-negative\nlong-lived plasma cells" -> "Persistent anti-Dsg IgG\nin 20-30% who fail";
}
```

The four dashed arrows are the untested step. Every published measurement sits either upstream of the branch point or downstream of the convergence, so no dataset assigns weight to any one of the four.

A second, structural observation constrains the model. The target compartment is not a disease-specific entity. Dsg3-specific B cells and Dsg3-reactive Th1 cells occur in healthy HLA-matched people, and Dsg3-specific memory B cells are higher in remission than in active disease. What distinguishes pemphigus vulgaris from health is the activation state and helper polarisation of these cells. That reframes the plausible mechanism as resetting an activated fraction, which is compatible with rituximab's benefit and with persistence of the compartment.

```dot
digraph compartment {
  rankdir=LR;
  "Dsg3-specific B cells\npresent in everyone" -> "Quiescent in health\nand in remission";
  "Dsg3-specific B cells\npresent in everyone" -> "Activated, IgG-switched,\nTh2/Tfh-supported" [label="disease"];
  "Activated, IgG-switched,\nTh2/Tfh-supported" -> "Short-lived anti-Dsg\nantibody-secreting cells";
  "Rituximab" -> "Activated, IgG-switched,\nTh2/Tfh-supported" [label="depletes", style=dashed];
  "Rituximab" -> "Quiescent in health\nand in remission" [label="compartment\nreturns"];
}
```

---

## Evidence base

| PMID | What it contributes | Direction |
|---|---|---|
| [31487383](https://pubmed.ncbi.nlm.nih.gov/31487383/) | Ritux 3 month-24 efficacy, 90% vs 28% | Clinical effect |
| [38265821](https://pubmed.ncbi.nlm.nih.gov/38265821/) | Ritux 3 at 7 years, 93% vs 39% | Clinical effect |
| [32798583](https://pubmed.ncbi.nlm.nih.gov/32798583/) | Network meta-analysis, OR 14.35 | Clinical effect |
| [33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/) | Dsg-specific memory B cells and Dsg3-specific Tfh in a randomized trial | <i class="fa-scale-balanced"></i> Supports (a), concludes for (b) |
| [18563177](https://pubmed.ncbi.nlm.nih.gov/18563177/) | Selective anti-Dsg decline, antimicrobial IgG spared, n=21 | <i class="fa-circle-check"></i> Supports (a) |
| [23467561](https://pubmed.ncbi.nlm.nih.gov/23467561/) | Fourfold higher transitional and IL-10 Breg in CR, n=22 | Supports (c), also supports (a) |
| [25142730](https://pubmed.ncbi.nlm.nih.gov/25142730/) | Persistent anti-Dsg3 clonal lines over 14 patient years | Supports (d) |
| [25666671](https://pubmed.ncbi.nlm.nih.gov/25666671/) | Clone disappearance in 2 rituximab-treated patients | Weak support for (a) |
| [35983042](https://pubmed.ncbi.nlm.nih.gov/35983042/) | Atypical memory B cell frequency correlates with treatment delay | Supports (a) |
| [32817591](https://pubmed.ncbi.nlm.nih.gov/32817591/) | DSG3-CAART resolves blisters in the active PV model | <i class="fa-circle-check"></i> Sufficiency for the asserted target, in mouse |
| [27365313](https://pubmed.ncbi.nlm.nih.gov/27365313/) | Dsg3 CAAR-T eliminates Dsg3-specific B cells in vivo | Specificity of the platform |
| [11857336](https://pubmed.ncbi.nlm.nih.gov/11857336/) | Autoreactive T and B cells both required | Supports (b) |
| [16417225](https://pubmed.ncbi.nlm.nih.gov/16417225/) | CD40/CD154 blockade prevents disease in the model | Shows dissection is feasible |
| [21525154](https://pubmed.ncbi.nlm.nih.gov/21525154/) | Treg transfer and depletion change anti-Dsg3 output | Shows dissection is feasible |
| [20201956](https://pubmed.ncbi.nlm.nih.gov/20201956/) | Cyclophosphamide in 90 characterized mice | Shows drug testing in the model |
| [15327541](https://pubmed.ncbi.nlm.nih.gov/15327541/) | Naive splenocyte transfer version of the model | Model validation |
| [31258541](https://pubmed.ncbi.nlm.nih.gov/31258541/) | Dsg3-specific memory B cells increased in remission, present in health | <i class="fa-circle-xmark"></i> Refutes (a) as stated |
| [12496453](https://pubmed.ncbi.nlm.nih.gov/12496453/) | Dsg3-reactive Th1 in healthy HLA carriers | <i class="fa-circle-xmark"></i> Refutes sufficiency |
| [9540980](https://pubmed.ncbi.nlm.nih.gov/9540980/) | Independent confirmation in healthy carriers | <i class="fa-circle-xmark"></i> Refutes sufficiency |
| [35371083](https://pubmed.ncbi.nlm.nih.gov/35371083/) | Subclass breadth predicts relapse, IgG4 persists in CR | <i class="fa-circle-xmark"></i> Refutes erasure model |
| [35663943](https://pubmed.ncbi.nlm.nih.gov/35663943/) | FcRn blockade lowers desmoglein-specific B cells | <i class="fa-circle-xmark"></i> Readout not specific |
| [42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/) | Efgartigimod mechanism, ADDRESS phase 3 | Analogue with a different target |
| [38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/) | Rilzabrutinib phase 3 miss, 24% vs 18%, P=.45 | <i class="fa-circle-xmark"></i> Activation limb fails |
| [40826847](https://pubmed.ncbi.nlm.nih.gov/40826847/) | Relapse not predicted by B cell repopulation (p=0.20) | <i class="fa-circle-xmark"></i> Constrains replenishment model |
| [40787442](https://pubmed.ncbi.nlm.nih.gov/40787442/) | Low-dose equals high-dose rituximab | <i class="fa-circle-xmark"></i> Flat dose-response |
| [40688140](https://pubmed.ncbi.nlm.nih.gov/40688140/) | 2x500 mg vs 2x1 g, no significant difference | Flat dose-response |
| [43101486](https://pubmed.ncbi.nlm.nih.gov/43101486/) | Single 100 mg infusion, one responder | Flat dose-response, n=1 |
| [42857072](https://pubmed.ncbi.nlm.nih.gov/42857072/) | Weight-adjusted dosing better, HR 2.49, P=.01 | <i class="fa-scale-balanced"></i> Contradicts flat dose-response |
| [27576321](https://pubmed.ncbi.nlm.nih.gov/27576321/) | FoxP3 Treg counts do not track severity | <i class="fa-circle-xmark"></i> Refutes classical Treg candidate |
| [38504438](https://pubmed.ncbi.nlm.nih.gov/38504438/) | "the exact pathomechanism ... remain unclear" | Uncertainty |
| [31392300](https://pubmed.ncbi.nlm.nih.gov/31392300/) | "the exact mechanisms ... remain unclear" | Uncertainty, ambiguous referent |
| [18997839](https://pubmed.ncbi.nlm.nih.gov/18997839/) | Effects beyond B cell depletion | Uncertainty |
| [42836361](https://pubmed.ncbi.nlm.nih.gov/42836361/) | 20-30% fail; CD20-negative plasma cells escape | Uncertainty, failure modes |

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **Abstract-only evidence.** The analysis rests on PubMed abstracts, as the citation rule requires verbatim abstract quotes. Claims that live only in figures, methods or full text are not quotable here. This affects [PMID: 35663943](https://pubmed.ncbi.nlm.nih.gov/35663943/), where the desmoglein-specific B cell decrease is in the title and full text, and [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/), where the numeric ADDRESS phase 3 result sits beyond the retrievable abstract text. Both are flagged in place.

<i class="fa-triangle-exclamation"></i> **Label text not retrieved.** Three attempts to obtain section 12.1 of the RITUXAN prescribing information for the pemphigus vulgaris indication returned corrupted or truncated content. The report makes no claim about the label.

<i class="fa-triangle-exclamation"></i> **Absence of evidence versus evidence of absence.** The claim that no anti-CD20 experiment has been run in the active pemphigus mouse model rests on targeted PubMed searches returning nothing. It is evidence of absence only to the extent those searches were sensitive. Several long multi-concept queries returned zero results during this investigation, which is a known limitation of the search interface used.

<i class="fa-triangle-exclamation"></i> **Sample sizes.** The two best human studies for the asserted mechanism have n=21 ([PMID: 18563177](https://pubmed.ncbi.nlm.nih.gov/18563177/)) and the Ritux 3 subset ([PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/)). The clonal disappearance observation is n=2. The refuting flow cytometry study is 14 patients and 14 controls.

<i class="fa-triangle-exclamation"></i> **Confounded remission state.** The patients in clinical remission in [PMID: 31258541](https://pubmed.ncbi.nlm.nih.gov/31258541/) were on minimal immunosuppressive therapy and were not stated to be rituximab-treated, so that study bears on whether compartment absence is required for remission in general and not on the post-rituximab compartment specifically.

**Open questions:**

- <i class="fa-circle-question"></i> Does rituximab's benefit require depletion of the desmoglein-specific subset, or does pan-CD20 depletion suffice?
- <i class="fa-circle-question"></i> Is the fall in Dsg3-specific Tfh cells a consequence of B cell depletion or a co-cause of the benefit?
- <i class="fa-circle-question"></i> Is the desmoglein-specific B cell decline a cause of reduced autoantibody or a consequence of reduced autoantibody-driven inflammation?
- <i class="fa-circle-question"></i> What distinguishes the quiescent desmoglein-specific memory B cells found in healthy people from the pathogenic ones, and does rituximab act on that difference?
- <i class="fa-circle-question"></i> Why does initial depth of depletion predict relapse while repopulation does not?

---

## Proposed follow-up experiments

<i class="fa-arrow-right"></i> **1. Report the DSG3-CAART first-in-human efficacy result.** This is the single most informative measurement available. The intervention removes the desmoglein-specific B cell compartment and spares the rest of the CD20-positive pool, so the clinical outcome directly tests the asserted mechanism's sufficiency in humans. Preclinical work is complete ([PMID: 32817591](https://pubmed.ncbi.nlm.nih.gov/32817591/)). <i class="fa-triangle-exclamation"></i> Interpretation needs care, since CAART also kills CD20-negative DSG3-binding plasma cells that rituximab spares, so a positive result would be sufficiency for the antigen-specific compartment broadly defined.

<i class="fa-arrow-right"></i> **2. Anti-CD20 depletion in the active pemphigus mouse model.** Use an anti-mouse CD20 antibody or a human CD20 transgenic host in the Dsg3-deficient to Rag2-deficient transfer system, with depletion timed before transfer and after disease onset, matching the design that worked for anti-CD154 ([PMID: 16417225](https://pubmed.ncbi.nlm.nih.gov/16417225/)). Read out anti-Dsg3 IgG, blister score, and the frequency of Dsg3-specific memory B cells and Tfh cells. A benefit that persists when Dsg3-specific B cells are spared would favour candidate (d); loss of benefit when only the Dsg3-specific subset is depleted would favour (a).

<i class="fa-arrow-right"></i> **3. Dual-readout tracking under efgartigimod.** Measure tetramer-defined Dsg3-specific Tfh cells and Dsg-specific memory B cells longitudinally in the same patients, using the assays from [PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/). If Dsg3-specific Tfh cells stay stable in efgartigimod responders while Dsg-specific memory B cells fall, candidate (b) is separable from (a) without any new intervention.

<i class="fa-arrow-right"></i> **4. Compare the phenotype of Dsg3-specific memory B cells in healthy carriers, active disease and post-rituximab remission** using the labelled-Dsg3 flow cytometry of [PMID: 31258541](https://pubmed.ncbi.nlm.nih.gov/31258541/) with the subclass assay of [PMID: 35371083](https://pubmed.ncbi.nlm.nih.gov/35371083/). This tests whether rituximab resets the activation state of a persistent compartment, which is the model the refuting evidence points to.

<i class="fa-arrow-right"></i> **5. Resolve the dose-response contradiction.** A randomized comparison of weight-adjusted versus fixed dosing would settle whether [PMID: 42857072](https://pubmed.ncbi.nlm.nih.gov/42857072/) or [PMID: 40787442](https://pubmed.ncbi.nlm.nih.gov/40787442/) is right. A genuine exposure-response relationship would strengthen target-mediated action; a flat one leaves exposure uninformative about mechanism.

---

## Ontology terms used

All identifiers below were resolved against the EBI OLS4 API and checked for obsolescence during this investigation. None was written from memory.

| CURIE | Label |
|---|---|
| MONDO:0008219 | pemphigus vulgaris |
| NCIT:C1702 | Rituximab |
| CHEBI:8382 | prednisone |
| CL:0000236 | B cell |
| CL:0000787 | memory B cell |
| CL:0000979 | IgG memory B cell |
| CL:0000818 | transitional stage B cell |
| CL:0000786 | plasma cell |
| CL:0000084 | T cell |
| CL:0002038 | T follicular helper cell |
| CL:0000815 | regulatory T cell |
| GO:0030057 | desmosome |
| HP:0008066 | Abnormal blistering of the skin |
| UBERON:0001003 | skin epidermis |
| HGNC:7315 | MS4A1 |
| HGNC:3050 | DSG3 |

<i class="fa-triangle-exclamation"></i> The two HGNC identifiers were returned by OLS4 with a lowercase prefix and are written here with the prefix form the research question specifies.


## Artifacts

- [OpenScientist final report](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Pemphigus_Vulgaris-drug-mechanism-rituximab-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 33 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 33 |
| On topic | 24 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31392300` *(abstract only)*: "However, the exact pathomechanism, mechanisms of onset, disease course and relapse remain unclear."
  - closest text in source: "However, the exact mechanisms by which it exerts its effect in the aforementioned condition remain unclear but may be related to its long-term effects on plasma cell development and the impact on B-cell modulation of T cell responses"
- `PMID:42836361` *(abstract only)*: "These novel aspects may contribute to the clinical responses observed in patients."
  - closest text in source: "Rational combination strategies and refined trial designs will be essential to translate the biological promise of these next-generation agents into clinical practice for patients with refractory pemphigus."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 16 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 14 |
| Terms named correctly | 14 |
| Terms named as a **different** term | 0 |

14 of 16 terms resolved to a current term; the rest could not be looked up either way.