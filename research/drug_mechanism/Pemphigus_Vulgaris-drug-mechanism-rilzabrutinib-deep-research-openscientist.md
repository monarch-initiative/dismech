---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-11T04:20:59.803062'
end_time: '2026-12-11T04:43:25.483367'
duration_seconds: 1345.68
template_file: templates/drug_mechanism_research.md
template_sha: "39d2067d15700202e24fb289be3f60fcff9114f1"
template_variables:
  disease_name: Pemphigus Vulgaris
  drug: rilzabrutinib
  asserted_mechanism: B Cell Receptor Signaling Through Bruton Tyrosine Kinase (BTK
    inhibition blocking activation of desmoglein-specific B cells and Fc receptor
    signaling in innate immune cells)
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
provider_job_id: d98728a0-5689-4646-b1f6-3e7a921650b9
provider_job_url: https://www.openscientist.io/job/d98728a0-5689-4646-b1f6-3e7a921650b9
run_metadata:
  job_id: d98728a0-5689-4646-b1f6-3e7a921650b9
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
citation_count: 22
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 34
  quotes_valid: 33
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:3760574
  relevance_assessed: 22
  on_topic: 17
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 21
  verified: 18
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 18
  labels_matching: 18
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Drug Therapeutic Mechanism Research Template

## Target Question

- **Disease:** Pemphigus Vulgaris
- **Drug:** rilzabrutinib
- **Mechanism asserted in the knowledge base:** B Cell Receptor Signaling Through Bruton Tyrosine Kinase (BTK inhibition blocking activation of desmoglein-specific B cells and Fc receptor signaling in innate immune cells)

## Research Objectives

A disease knowledge base links **rilzabrutinib** to the mechanism **"B Cell Receptor Signaling Through Bruton Tyrosine Kinase (BTK inhibition blocking activation of desmoglein-specific B cells and Fc receptor signaling in innate immune cells)"**
as the way it acts in **Pemphigus Vulgaris**. The drug's clinical effect may be well
established while its mechanism is not. Please determine **whether the mechanism by
which rilzabrutinib produces its therapeutic effect in Pemphigus Vulgaris has been established,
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

- State briefly what clinical benefit rilzabrutinib has in Pemphigus Vulgaris, and the strongest
  evidence for it (randomized trial, meta-analysis, observational, case series).
- Keep this short. It is context, not the question.

### 2. Candidate mechanisms

- List each molecular or cellular mechanism that has been proposed for rilzabrutinib's
  benefit **in this disease**, including "B Cell Receptor Signaling Through Bruton Tyrosine Kinase (BTK inhibition blocking activation of desmoglein-specific B cells and Fc receptor signaling in innate immune cells)".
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

### 6. Evidence refuting "B Cell Receptor Signaling Through Bruton Tyrosine Kinase (BTK inhibition blocking activation of desmoglein-specific B cells and Fc receptor signaling in innate immune cells)"

- Report findings that argue against the asserted mechanism mediating the benefit in
  Pemphigus Vulgaris, with PMIDs and quotes. Give these the same prominence as
  supporting findings.


## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

# Does BTK inhibition explain rilzabrutinib's effect in pemphigus vulgaris?

**Answer: unknown, and the asserted mechanism is the weaker of the available readings.**

The drug's action on BTK `HGNC:1133 (BTK)` is established. Everything after that, in this disease, is untested, and two of the links the mechanism depends on have evidence against them.

---

## Summary

The knowledge base records rilzabrutinib `CHEBI:755717 (rilzabrutinib)` as acting in pemphigus vulgaris `MONDO:0008219 (pemphigus vulgaris)` through "B Cell Receptor Signaling Through Bruton Tyrosine Kinase (BTK inhibition blocking activation of desmoglein-specific B cells and Fc receptor signaling in innate immune cells)". That statement conflates three separate questions, and they have three different answers. Does the drug inhibit BTK? Yes, demonstrated. Does the drug help patients with pemphigus vulgaris? Not shown in a controlled trial. Does any benefit flow through BTK inhibition of B cells and innate Fc receptor signalling? Never tested in a patient with this disease.

Five iterations of literature analysis graded the eight links the asserted mechanism requires. One is established, five are untested in pemphigus vulgaris, and two face contrary evidence. The established link is the drug-target relation: rilzabrutinib shows "potent and selective BTK enzyme and cellular activity" and inhibits B cells `CL:0000236 (B cell)` and innate cells without killing them ([PMID: 33674445](https://pubmed.ncbi.nlm.nih.gov/33674445/)). The untested links are everything that would connect that action to clinical benefit in this disease: no BTK occupancy measured in a pemphigus vulgaris patient, no B cell phenotype, no anti-desmoglein titre tracking response, no genetic or pharmacological dissection in any pemphigus model, and no analogue reproducing a benefit.

The two contrary findings deserve the prominence the brief asks for. The ADDRESS phase 3 trial cut anti-desmoglein autoantibodies in pemphigus and produced no clinical improvement, which breaks the intermediate node the B cell clause depends on ([PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)). Separately, pemphigus acantholysis `HP:0100792 (Acantholysis)` proceeds without Fc receptor engagement or complement: Fc-free F(ab')2 fragments of pemphigus vulgaris IgG blister neonatal mice, and genetically C5-deficient neonates blister as readily as complement-sufficient controls ([PMID: 3760574](https://pubmed.ncbi.nlm.nih.gov/3760574/), [PMID: 9325073](https://pubmed.ncbi.nlm.nih.gov/9325073/)). The innate Fc receptor clause of the asserted mechanism has no effector target in this disease.

The recommendation for the knowledge base is to record the entry as an **open knowledge gap**. If the entry is retained, split it: the drug-target relation (rilzabrutinib inhibits BTK) is established and should be recorded as such; the disease-mechanism relation (BTK inhibition mediates therapeutic benefit in pemphigus vulgaris) is an untested a priori hypothesis with contrary evidence against both of its clauses.

---

## 1. Clinical effect

<i class="fa-solid fa-circle-xmark"></i> **The therapeutic effect itself is not established by controlled evidence.**

The only placebo-controlled trial of rilzabrutinib in pemphigus vulgaris, PEGASUS (phase 3, n = 131 randomised, 109 with pemphigus vulgaris analysed for the primary endpoint), missed its primary endpoint: "The primary endpoint of complete remission from week 29 to week 37 with the amended endpoint CS dose ≤10 mg/d was not significant for 13 of 54 (24%) rilzabrutinib versus 10 of 55 (18%) placebo patients with PV (P = .45)" ([PMID: 38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/)). No secondary endpoint rescued the result: "Secondary endpoints showed numerical but nonsignificant improvements with rilzabrutinib (vs placebo) in reduced CS use, prolonged complete remission duration, and faster time to first complete remission."

My recomputation from the published counts gives a Fisher exact odds ratio of 1.43 (p = 0.489), a risk difference of 5.9% (95% CI -9.4% to +21.2%), and Cohen's h = 0.145, which means the trial had roughly 12% power for the difference it actually observed. The confidence interval is wide enough to contain a modest real effect, so this is an inconclusive trial, not a demonstration of no effect.

The supporting evidence is uncontrolled. The phase 2 BELIEVE study reported "The primary endpoint, CDA, was achieved in 14 patients (52%, 95% confidence interval 32-71): 11 using low-dose CS and three using no CS" ([PMID: 33942286](https://pubmed.ncbi.nlm.nih.gov/33942286/)), from a single arm of 27 patients on concomitant corticosteroids `NCIT:C770 (Prednisone)` for the comparator class. An independent review records the regulatory outcome: "the neonatal Fc receptor inhibitor efgartigimod and Bruton's tyrosine kinase inhibitor rilzabrutinib failed to receive clinical approval in pemphigus, despite success in other autoantibody-mediated diseases" ([PMID: 41182210](https://pubmed.ncbi.nlm.nih.gov/41182210/)).

{{figure:plot_1.png|caption=PEGASUS phase 3 primary endpoint with Wilson score confidence intervals. Complete remission from week 29 to 37 on corticosteroid 10 mg/d or less reached 13/54 (24%) on rilzabrutinib against 10/55 (18%) on placebo, P = .45. The recomputed risk difference is 5.9% (95% CI -9.4% to +21.2%), giving the trial about 12% power for the difference observed.}}

A mechanism cannot be said to mediate a benefit whose existence is unproven. This matters for the rest of the report: in pemphigus vulgaris there is no demonstrated therapeutic effect for a mechanism to explain.

---

## 2. Candidate mechanisms

<i class="fa-solid fa-circle-question"></i> **One mechanism has ever been proposed in this disease, and it was stated as a trial rationale before any patient data existed.**

Across the 15 PubMed records linking rilzabrutinib to pemphigus, no author proposes any mechanism other than BTK inhibition acting on B cells and innate immune cells. The phase 2 trial states the rationale prospectively: "Bruton tyrosine kinase (BTK) inhibition targets B-cell and other non-T-cell immune cells implicated in the pathophysiology of pemphigus, an autoimmune disease driven by anti-desmoglein autoantibodies" ([PMID: 33942286](https://pubmed.ncbi.nlm.nih.gov/33942286/)). A 2022 review confirms the framing: "rilzabrutinib and tirabrutinib are being studied as potential treatments for pemphigus" ([PMID: 35175630](https://pubmed.ncbi.nlm.nih.gov/35175630/)).

| Proposed mechanism | Drug action on the target established? | Evidence it mediates benefit in pemphigus vulgaris |
|---|---|---|
| BTK inhibition blocking desmoglein-specific B cell activation (asserted clause 1) | <i class="fa-solid fa-circle-check"></i> Yes, in human and rodent assays | <i class="fa-solid fa-circle-xmark"></i> None, and contrary evidence from ADDRESS |
| BTK inhibition blocking Fc receptor signalling in innate immune cells (asserted clause 2) | <i class="fa-solid fa-circle-check"></i> Yes, in rodent models of other diseases | <i class="fa-solid fa-circle-xmark"></i> None, and contrary evidence from pemphigus passive-transfer biology |
| BTK inhibition at the Toll-like receptor node | <i class="fa-solid fa-circle-question"></i> Stated as a pathway BTK links, not quantified for this drug | <i class="fa-solid fa-circle-question"></i> Never proposed as the operative route in pemphigus, never tested |
| Off-target, keratinocyte-directed, T cell, or corticosteroid-pharmacokinetic routes | <i class="fa-solid fa-circle-question"></i> Not proposed | <i class="fa-solid fa-circle-question"></i> Not proposed |

**The drug-target relation is secure.** Rilzabrutinib is a reversible covalent BTK inhibitor, and the preclinical pharmacology paper states: "In addition to potent and selective BTK enzyme and cellular activity, rilzabrutinib inhibited activation and inflammatory activities of B cells and innate cells such as macrophages, basophils, mast cells, and neutrophils, without cell death (in human and rodent assay systems)" ([PMID: 33674445](https://pubmed.ncbi.nlm.nih.gov/33674445/)). The cells named map to `CL:0000235 (macrophage)`, `CL:0000767 (basophil)`, `CL:0000097 (mast cell)` and `CL:0000775 (neutrophil)`. The medicinal chemistry source confirms durability: "These compounds have exhibited potent and durable inhibition of BTK, in vivo efficacy in rodent arthritis models, and clinical efficacy in canine pemphigus foliaceus" ([PMID: 35302767](https://pubmed.ncbi.nlm.nih.gov/35302767/)).

**The Fc receptor arm is demonstrated, but outside pemphigus.** The same paper reports "demonstrated reductions in autoantibody-mediated FcγR signaling in vitro and in vivo, with blockade of rat Arthus reaction, kidney protection in mouse Ab-induced nephritis, and reduction in platelet loss in mouse immune thrombocytopenia" ([PMID: 33674445](https://pubmed.ncbi.nlm.nih.gov/33674445/)). Every one of those models is an Fcγ receptor-dependent effector model `GO:0038094 (Fc-gamma receptor signaling pathway)`. None is pemphigus.

**A third BTK-linked pathway is omitted by the asserted mechanism.** A 2026 review notes that "Bruton tyrosine kinase (BTK) is a central signaling molecule that links the B-cell receptor (BCR), Fc receptors, and Toll-like receptors (TLRs)" ([PMID: 42942140](https://pubmed.ncbi.nlm.nih.gov/42942140/)). The knowledge-base assertion names two of these three nodes.

The one pemphigus-specific mechanistic observation in a human treated with this drug is a serological switch from pemphigus vulgaris to pemphigus foliaceus `MONDO:0019324 (pemphigus foliaceus)` after discontinuation, and the authors state: "The factors underlying this transition are largely unknown" ([PMID: 40576630](https://pubmed.ncbi.nlm.nih.gov/40576630/)).

---

## 3. Evidence that a mechanism mediates the benefit

This is the core question, and it is where the record is empty.

### 3.1 Target engagement in patients

<i class="fa-solid fa-circle-xmark"></i> **Never measured in a human with pemphigus vulgaris.**

No published study reports BTK occupancy, phospho-BTK, or any BTK pathway readout in a patient with pemphigus vulgaris treated with rilzabrutinib. The only measurement of drug-target binding in any pemphigus study of this drug is in four dogs: "Drug bound to target was measured in peripheral blood mononuclear cells (PBMC)" ([PMID: 32803903](https://pubmed.ncbi.nlm.nih.gov/32803903/)), in an open trial of canine pemphigus foliaceus `MONDO:1013180 (pemphigus foliaceus, non-human animal)`.

This absence is a design feature of the trials. BELIEVE prespecified clinical and safety endpoints only: "The primary endpoints were CDA within 4 weeks on zero-to-low-dose CS and safety" ([PMID: 33942286](https://pubmed.ncbi.nlm.nih.gov/33942286/)). The PEGASUS abstract reports remission, corticosteroid use and safety, with no mechanistic readout. The contrast case is ADDRESS, which did state "Pharmacodynamics and safety were also assessed" ([PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)), which is precisely why its mechanism-efficacy dissociation became visible at all.

{{figure:plot_2.png|caption=The two phase 3 pemphigus trials and the causal chain the asserted mechanism requires. PEGASUS tested the drug and measured no mechanism. ADDRESS measured the mechanism and found it did not deliver benefit. Each link in the chain is marked by whether it has been tested in pemphigus vulgaris.}}

### 3.2 Pathway readouts tracking clinical response

<i class="fa-solid fa-circle-xmark"></i> **Never reported for rilzabrutinib, and reported for the comparator drug whose mechanism is established.**

The asserted mechanism makes a direct prediction: blocking desmoglein-specific B cell activation should lower anti-DSG3 `HGNC:3050 (DSG3)` and anti-DSG1 `HGNC:3048 (DSG1)` autoantibody titres in step with clinical response. That prediction has not been confirmed in pemphigus for this drug.

In the canine trial, all four dogs improved within two weeks and three reached near complete remission, yet the autoantibody readout did not follow: "Anti-DSC-1 IgG titre decreased dramatically in one dog, was undetectable in two and was uninterpretable in one dog. No dogs had detectable IgG to DSG1" ([PMID: 32803903](https://pubmed.ncbi.nlm.nih.gov/32803903/)). In the single published human case, the authors write: "However, further studies are needed to clearly define the effect of rilzabrutinib (and immunosuppressive therapies in general) on anti-DSG1 and anti-DSG3 antibodies" ([PMID: 40576630](https://pubmed.ncbi.nlm.nih.gov/40576630/)).

A 2026 review states the inference problem directly: "However, these cellular effects should not be equated with suppression of established autoantibody production or durable disease modification" ([PMID: 42942140](https://pubmed.ncbi.nlm.nih.gov/42942140/)).

What the evidence looks like when a mechanism in this disease *is* established comes from rituximab `NCIT:C1702 (Rituximab)`: "This post hoc analysis of the RITUX3 trial showed that RTX induced a significant decrease of IgG-switched DSG-specific memory B cells. Accordingly, anti-DSG antibody-secreting cells were no longer detected in patients in complete remission after RTX" ([PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/)). That is a patient-level measurement of the proposed node, tracking the clinical state, with memory B cells `CL:0000787 (memory B cell)` as the measured population. No equivalent dataset exists for rilzabrutinib in any pemphigus patient.

There is also a kinetic argument against the B cell clause. The canine responses appeared within two weeks. Circulating IgG has a half-life near three weeks and is sustained by long-lived plasma cells `CL:0000786 (plasma cell)`, so a two-week response is too fast to be explained by shutting down desmoglein-specific B cell help to that pool.

### 3.3 Genetic or pharmacological dissection

<i class="fa-solid fa-scale-balanced"></i> **The one clean Btk dissection in blistering disease is in pemphigoid, across exactly the biological boundary that makes it inapplicable here.**

Olbrich et al. performed the dissection the brief asks for, in the wrong disease for this question. "We examined the effect of neutrophil-specific Btk gene deficiency and of the Btk inhibitor ibrutinib on disease in the antibody-transfer model of bullous pemphigoid (BP)-like epidermolysis bullosa acquisita (EBA), a model that solely reflects the effector phase." The result: "Both neutrophil-specific Btk deficiency and ibrutinib administration, systemic or topical, markedly protected against skin inflammation and disrupted established inflammation." Their conclusion names the axis: "Our findings demonstrate that EBA skin inflammation is critically controlled by a Fcγ receptor-Btk-LTB4 axis" ([PMID: 41549045](https://pubmed.ncbi.nlm.nih.gov/41549045/)).

That is a genetic knockout plus a pharmacological block, both abolishing disease, in a neutrophil-driven, Fcγ receptor-dependent subepidermal disease. Pemphigus vulgaris is intraepidermal and driven by direct autoantibody action on desmogleins without a required neutrophil or complement step (section 5.2). Transferring the EBA result to pemphigus crosses the one difference that makes it not transfer. No Btk knockout, knockdown, or conditional deletion experiment has been reported in any pemphigus model, murine or canine.

### 3.4 Analogues: a second BTK inhibitor in the same disease

<i class="fa-solid fa-circle-xmark"></i> **Tirabrutinib's uncontrolled complete remission rate equals the PEGASUS placebo rate.**

If BTK inhibition mediated the benefit, a second potent and selective BTK inhibitor should reproduce it. Tirabrutinib was tested in "a multicenter, open-label, single-arm phase 2 study of Japanese patients with refractory pemphigus receiving appropriate treatment with an oral corticosteroid and adjuvant therapies", and "The complete remission rate after 24 weeks of treatment (primary endpoint) was 18.8 % (3/16; 95 % confidence interval, 6.6 %-43.0 %)" ([PMID: 34376340](https://pubmed.ncbi.nlm.nih.gov/34376340/)).

18.8% uncontrolled at 24 weeks against 18% on placebo in PEGASUS. With no control arm and concomitant corticosteroids and adjuvants, that number cannot be separated from corticosteroid tapering and natural history. The target class provides no independent confirmation that the pathway mediates benefit.

### 3.5 Model systems and dose relevance

| Evidence | Model system | Disease | Clinically relevant dose? | What it establishes |
|---|---|---|---|---|
| BTK enzyme and cellular inhibition ([PMID: 33674445](https://pubmed.ncbi.nlm.nih.gov/33674445/)) | Human and rodent assays | None (in vitro) | Yes | Drug action on target |
| Arthus, nephritis, ITP models ([PMID: 33674445](https://pubmed.ncbi.nlm.nih.gov/33674445/)) | Rat and mouse | Not pemphigus | In vivo efficacy doses | FcγR effector blockade |
| Canine pemphigus foliaceus, n = 4 ([PMID: 32803903](https://pubmed.ncbi.nlm.nih.gov/32803903/)) | Dog, natural disease | Pemphigus foliaceus | Yes, with PBMC occupancy | Target engagement plus clinical response, uncontrolled, different pemphigus subtype |
| Btk knockout plus ibrutinib ([PMID: 41549045](https://pubmed.ncbi.nlm.nih.gov/41549045/)) | Mouse, antibody transfer | EBA, pemphigoid-like | Effector phase only | Btk mediates pemphigoid skin inflammation |
| BELIEVE phase 2 ([PMID: 33942286](https://pubmed.ncbi.nlm.nih.gov/33942286/)) | Human, single arm, n = 27 | Pemphigus vulgaris | Yes | Clinical signal, no mechanism measured |
| PEGASUS phase 3 ([PMID: 38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/)) | Human, randomised, n = 109 analysed | Pemphigus vulgaris | Yes | Primary endpoint missed, no mechanism measured |

### 3.6 Quantifying the absence

<i class="fa-solid fa-chart-column"></i> **The gap is measurable, not rhetorical.**

PubMed counts run 2026-12-11: "rilzabrutinib" returns 90 records; "rilzabrutinib AND pemphigus" returns 15. Classifying all 15 by publication type gives 8 reviews, 1 indexed trial (PEGASUS), 1 case report, the two BELIEVE reports, the preclinical pharmacology paper, the medicinal chemistry paper, and a Cochrane bullous pemphigoid review. The query "rilzabrutinib AND pemphigus AND (occupancy OR pharmacodynamic* OR target engagement)" returns exactly one record, and it is the preclinical paper, which states: "We examined the pharmacodynamic profile of rilzabrutinib and its preclinical mechanisms of action" ([PMID: 33674445](https://pubmed.ncbi.nlm.nih.gov/33674445/)). For comparison, "rituximab AND pemphigus AND (desmoglein-specific OR Dsg-specific OR autoreactive B)" returns 24 records, and "efgartigimod AND pemphigus AND (IgG OR desmoglein)" returns 11.

{{figure:plot_4.png|caption=PubMed record counts for rilzabrutinib in pemphigus against two comparator drugs in the same disease. Of 15 rilzabrutinib-pemphigus records, 8 are reviews and exactly 1 matches target-engagement or pharmacodynamic terms, and that one is the preclinical rodent and canine paper. Rituximab and efgartigimod each have published patient-level pathway readouts in this disease.}}

More than half the pemphigus literature for this drug is secondary. That is how a mechanistic rationale acquires the appearance of consensus through repetition without a new primary measurement behind it. A representative review states its own purpose: "In this mini review, we present evidence regarding the mechanisms affected by BTK inhibition and the concept of BTK inhibition as an emerging new treatment in pemphigus" ([PMID: 34447768](https://pubmed.ncbi.nlm.nih.gov/34447768/)).

---

## 4. Explicit statements of uncertainty and of establishment

<i class="fa-solid fa-book-open"></i> **No source states the mechanism in this disease is established.**

**Statements claiming support.** The strongest affirmative claim comes from the PEGASUS authors, and it rests on a sensitivity analysis run after the primary endpoint failed: "However, results from a prespecified sensitivity analysis using CS dose ≤5 mg/d, considering all observations, and including all patients support Bruton tyrosine kinase inhibition as a viable therapeutic approach for pemphigus" ([PMID: 38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/)). The phase 2 authors used conditional language: "These data suggest that BTK inhibition may be a promising treatment strategy and support further investigation of rilzabrutinib for the treatment of pemphigus" ([PMID: 33942286](https://pubmed.ncbi.nlm.nih.gov/33942286/)). A 2021 review classifies the human evidence base: "A proof-of-concept, multicenter, phase 2 trial has recently showed the efficacy and safety of oral rilzabrutinib in pemphigus vulgaris" ([PMID: 34447768](https://pubmed.ncbi.nlm.nih.gov/34447768/)).

**Statements of uncertainty.** A 2026 review of BTK inhibitors in skin disease: "Clinical value remains uncertain in pemphigus and HS, rilzabrutinib did not meet its primary AD efficacy endpoint and topical atuzabrutinib showed no exploratory efficacy benefit, and psoriasis evidence is preclinical" ([PMID: 42942140](https://pubmed.ncbi.nlm.nih.gov/42942140/)). The same review decouples the cellular effects from the proposed mechanism: "However, these cellular effects should not be equated with suppression of established autoantibody production or durable disease modification."

A 2026 pemphigus therapy review records the trial outcome: "Bruton tyrosine kinase inhibitors, particularly rilzabrutinib, demonstrated rapid disease control and meaningful steroid-sparing effects in phase 2 trials, though the pivotal PEGASUS phase 3 trial did not meet its primary endpoint" ([PMID: 42836361](https://pubmed.ncbi.nlm.nih.gov/42836361/)). A 2026 therapeutic update places the failures in context: "the failure of recent RCTs in pemphigus and bullous pemphigoid demonstrate, on the one hand, the high medical need for effective and safe therapies in AIBDs and, on the other hand, the apparent difficulty in finding suitable compounds and appropriate trial designs" ([PMID: 41729378](https://pubmed.ncbi.nlm.nih.gov/41729378/)).

<i class="fa-solid fa-triangle-exclamation"></i> The US prescribing label for rilzabrutinib was not retrievable in this investigation, and no claim here rests on it.

---

## 5. Evidence refuting the asserted mechanism

Both clauses of the knowledge-base assertion have specific evidence against them, and the two failures are of different kinds.

### 5.1 The desmoglein-specific B cell clause: reaching the node gives no benefit

<i class="fa-solid fa-circle-xmark"></i> **ADDRESS cut anti-desmoglein autoantibodies in pemphigus and the patients did not improve.**

The ADDRESS phase 3 randomised controlled trial (NCT04598451, n = 222, 190 with pemphigus vulgaris) tested subcutaneous efgartigimod PH20, an FcRn blocker, against placebo on a background of prednisone 0.5 mg/kg/d. The drug hit its pharmacodynamic goal and the clinical effect did not follow: "Subcutaneous efgartigimod PH20 resulted in rapid reductions from baseline in total IgG and anti--desmoglein-1 and anti-desmoglein-3 autoantibody levels, but these did not translate to improvements in Pemphigus Disease Area Index scores" ([PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)).

The primary efficacy result: "The proportions of participants with PV achieving CRmin within 30 weeks were comparable between the subcutaneous efgartigimod PH20 and placebo groups, with no statistically significant difference observed [44/124 (35.5%) vs. 20/66 (30.3%); P = 0.60; odds ratio 1.19 (95% confidence interval 0.60-2.41)]." My recomputed Fisher exact p = 0.52. The authors' conclusion: "Subcutaneous efgartigimod PH20 in combination with systemic corticosteroids did not demonstrate clinical benefit over systemic corticosteroids alone in patients with moderate-to-severe pemphigus at 30 weeks."

The asserted mechanism assumes a chain: BTK inhibition lowers desmoglein-specific B cell activation, which lowers anti-DSG3 and anti-DSG1 IgG, which stops acantholysis and blistering. ADDRESS tested the last two links directly, with a drug that reliably cuts the circulating autoantibody pool, and the chain broke. This does not prove autoantibodies are irrelevant to pemphigus pathogenesis. It removes the strongest indirect argument that an upstream B cell-directed drug must work through that route, and it shows the proposed intermediate readout is not sufficient for benefit at the dose and duration tested.

<i class="fa-solid fa-scale-balanced"></i> A counter-reading exists. A 2026 review attributes the ADDRESS null to design, suggesting the result was likely due to corticosteroid confounding rather than biological inefficacy ([PMID: 42836361](https://pubmed.ncbi.nlm.nih.gov/42836361/)). That reading weakens the refutation without restoring the mechanism, since the same corticosteroid background was present in PEGASUS.

### 5.2 The innate Fc receptor clause: there is no effector target in this disease

<i class="fa-solid fa-circle-xmark"></i> **Pemphigus acantholysis proceeds without Fc engagement and without complement.**

Passive-transfer experiments from 1986 and 1997 settle the effector biology. Anhalt et al. injected peptic F(ab')2 fragments of human pemphigus vulgaris IgG, which lack the Fc region and cannot bind Fcγ receptors, into neonatal mice: "Peptic F(ab')2 fragments were prepared from PV IgG and were injected into seven newborn mice, and all animals developed acantholytic skin blisters without local complement activation, as shown by direct immunofluorescence." The complement arm was equally clear: "Intact PV IgG was injected in 20 genetically C5-deficient neonates (B10-D2-OSN strain) and 20 control neonates (B10-D2-NSN, normal complementemic). Extensive blistering, with a positive Nikolsky sign, was produced in all 40 animals" ([PMID: 3760574](https://pubmed.ncbi.nlm.nih.gov/3760574/)).

Espana et al. reached the same conclusion in pemphigus foliaceus: "We conclude that neither complement activation nor IgG-mediated cell surface antigen crosslinking is required for the induction of acantholysis in the experimental PF model" ([PMID: 9325073](https://pubmed.ncbi.nlm.nih.gov/9325073/)).

The contrast with pemphigoid is explicit in the pemphigoid literature, where "several key cellular and molecular events leading to the bullous pemphigus disease phenotype were identified, including IgG binding, complement activation, mast cell degranulation, and neutrophil infiltration and activation" ([PMID: 14870984](https://pubmed.ncbi.nlm.nih.gov/14870984/)).

The asserted clause presupposes that innate cells acting through `GO:0038094 (Fc-gamma receptor signaling pathway)` are required to produce the tissue lesion. In pemphigus vulgaris they are not. The autoantibody acts directly on keratinocytes `CL:0000312 (keratinocyte)` to cause acantholysis. Rilzabrutinib's best-validated preclinical effects (Arthus reaction, antibody-induced nephritis, murine ITP) are all Fcγ receptor-dependent effector models, which makes them poor analogues for this disease.

{{figure:plot_3.png|caption=The effector requirements of pemphigoid and pemphigus vulgaris diverge at exactly the step the asserted mechanism targets. Pemphigoid blistering needs IgG binding, complement, mast cells and neutrophils, and a Fc-gamma receptor-Btk-LTB4 axis mediates it. Pemphigus vulgaris blistering proceeds with Fc-free F(ab prime)2 fragments in complement-deficient mice, so there is no Fc receptor effector step to block.}}

### 5.3 The cross-indication pattern

<i class="fa-solid fa-circle-xmark"></i> **The drug has now missed the primary endpoint in both inflammatory skin indications tested in randomised trials, and succeeded where Fcγ receptors drive the lesion.**

In moderate-to-severe atopic dermatitis, the randomised placebo-controlled phase 2 trial of rilzabrutinib at 800 mg/d and 1200 mg/d for 16 weeks with percentage change in EASI as the primary endpoint reported: "The primary endpoint did not reach statistical significance" ([PMID: 40317187](https://pubmed.ncbi.nlm.nih.gov/40317187/)).

In chronic immune thrombocytopenia `MONDO:0008558 (autoimmune thrombocytopenic purpura)`, the drug works and is approved: "The approval of rilzabrutinib for persistent and chronic ITP represents an important addition to the therapeutic armamentarium for the disease" ([PMID: 42106923](https://pubmed.ncbi.nlm.nih.gov/42106923/)).

The efficacy pattern tracks the disease biology. The drug works where the lesion is produced by Fcγ receptor-mediated effector cells and fails where it is not. That reading is coherent with the Fc-independence of pemphigus acantholysis, and it argues the asserted mechanism is a correct description of what rilzabrutinib does and an incorrect description of how it would have to act to treat pemphigus vulgaris.

---

## 6. Assessment

<i class="fa-solid fa-circle-question"></i> **Verdict: unknown.**

Grading each of the eight links the asserted mechanism requires:

| # | Link | Status | Evidence |
|---|---|---|---|
| 1 | Rilzabrutinib inhibits BTK potently and selectively | <i class="fa-solid fa-circle-check"></i> Established | [PMID: 33674445](https://pubmed.ncbi.nlm.nih.gov/33674445/), [PMID: 35302767](https://pubmed.ncbi.nlm.nih.gov/35302767/) |
| 2 | Clinical benefit in pemphigus vulgaris | <i class="fa-solid fa-circle-xmark"></i> Not established | 24% vs 18%, P = .45 ([PMID: 38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/)) |
| 3 | Target engagement in pemphigus vulgaris patients | <i class="fa-solid fa-circle-question"></i> Never measured | Only in 4 dogs ([PMID: 32803903](https://pubmed.ncbi.nlm.nih.gov/32803903/)) |
| 4 | Pathway readout tracking response in patients | <i class="fa-solid fa-circle-question"></i> Never reported | BELIEVE endpoints were clinical and safety only ([PMID: 33942286](https://pubmed.ncbi.nlm.nih.gov/33942286/)) |
| 5 | Genetic or pharmacological dissection in a pemphigus model | <i class="fa-solid fa-circle-question"></i> None exists | The only one is in EBA ([PMID: 41549045](https://pubmed.ncbi.nlm.nih.gov/41549045/)) |
| 6 | An analogue reproducing the benefit | <i class="fa-solid fa-circle-xmark"></i> Not shown | Tirabrutinib 18.8% uncontrolled, equal to the placebo rate ([PMID: 34376340](https://pubmed.ncbi.nlm.nih.gov/34376340/)) |
| 7 | Lowering anti-desmoglein IgG produces benefit | <i class="fa-solid fa-circle-xmark"></i> Contrary evidence | ADDRESS ([PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)) |
| 8 | Innate Fc receptor signalling is required for the lesion | <i class="fa-solid fa-circle-xmark"></i> Contrary evidence | [PMID: 3760574](https://pubmed.ncbi.nlm.nih.gov/3760574/), [PMID: 9325073](https://pubmed.ncbi.nlm.nih.gov/9325073/) |

One established, five untested, two with contrary evidence.

{{figure:plot_5.png|caption=Evidence grading across all eight links the asserted mechanism requires, scored 2 = established, 1 = partial, 0 = untested in pemphigus vulgaris, -1 = contrary evidence. Only the drug-target link is established. Five links have never been tested in this disease, and the two clauses of the asserted mechanism each face specific contrary evidence.}}

**The correct category is "unknown", not "several competing candidates".** There is a single candidate mechanism, asserted a priori from BTK's known position in `GO:0050853 (B cell receptor signaling pathway)` and `GO:0038094 (Fc-gamma receptor signaling pathway)`, carried unchanged from the 2021 trial design through eight reviews, and never measured in a patient with this disease. No author has proposed an alternative. "Competing candidates" would require at least two.

### Recommendation for the knowledge base

<i class="fa-solid fa-arrow-right"></i> **Record as an open knowledge gap.**

If the entry must be retained, split it into two relations with different confidence levels:

| Relation | Record as |
|---|---|
| Rilzabrutinib inhibits BTK and dampens B cell and innate cell activation | Established |
| BTK inhibition mediates therapeutic benefit in pemphigus vulgaris | Untested hypothesis, with contrary evidence against both of its clauses |

### What would settle it

<i class="fa-solid fa-flask"></i> A biomarker-embedded trial of rilzabrutinib in pemphigus vulgaris measuring, at matched timepoints alongside PDAI:

1. <i class="fa-solid fa-vial"></i> BTK occupancy in peripheral blood mononuclear cells, using the assay already validated in the canine study ([PMID: 32803903](https://pubmed.ncbi.nlm.nih.gov/32803903/)).
2. <i class="fa-solid fa-dna"></i> Desmoglein-specific memory B cells and antibody-secreting cells by tetramer and ELISpot, using the RITUX3 post-hoc protocol that detected the rituximab effect ([PMID: 33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/)).
3. <i class="fa-solid fa-heart-pulse"></i> Anti-DSG1 and anti-DSG3 titres.

Then run a formal mediation analysis of PDAI change on the occupancy and B cell measures. If occupancy is achieved, the B cell compartment is suppressed, and PDAI does not move, the mechanism is refuted in humans. If PDAI moves and the mediation path is significant, it is confirmed.

<i class="fa-solid fa-microscope"></i> In parallel, the preclinical test that has never been done: rilzabrutinib in the pemphigus vulgaris IgG passive-transfer neonatal mouse model and in human skin organ culture, at clinically achieved concentrations, with a Btk-deficient arm. Given that the lesion in that model is Fc-independent, the prediction from section 5.2 is no protection. A negative result there would close the question cheaply, before another trial is run.

---

## Mechanistic interpretation

The asserted mechanism describes a real drug action attached to a disease where the required effector step does not exist. The diagram below marks each link by its evidential status.

```dot
digraph mechanism {
  rankdir=TB;
  "Rilzabrutinib\n(reversible covalent)" -> "BTK inhibited\nPMID 33674445" [label="established"];
  "BTK inhibited\nPMID 33674445" -> "Dsg-specific B cell\nactivation reduced" [style=dashed, label="never measured\nin PV patients"];
  "BTK inhibited\nPMID 33674445" -> "Innate Fc receptor\nsignalling blocked" [style=dashed, label="never measured\nin PV patients"];
  "Dsg-specific B cell\nactivation reduced" -> "Anti-DSG1/DSG3\nIgG falls" [style=dashed];
  "Anti-DSG1/DSG3\nIgG falls" -> "PDAI improves" [style=dashed, label="REFUTED\nADDRESS PMID 42723554"];
  "Innate Fc receptor\nsignalling blocked" -> "Acantholysis prevented" [style=dashed, label="NO TARGET\nFab2 blisters\nPMID 3760574"];
  "PV IgG" -> "Direct action on\nkeratinocyte desmosomes";
  "Direct action on\nkeratinocyte desmosomes" -> "Acantholysis\nHP:0100792";
  "Acantholysis\nHP:0100792" -> "Suprabasal blister";
}
```

The upper path is the asserted mechanism. The lower path is what the passive-transfer literature shows actually produces the lesion: autoantibody acting directly on keratinocyte desmosomes, with no required Fc receptor or complement step. The asserted mechanism's two clauses terminate at nodes that the disease biology bypasses.

Why the drug succeeds in immune thrombocytopenia and fails here follows from the same diagram. In immune thrombocytopenia the lesion is made by Fcγ receptor-mediated clearance, so blocking the Fcγ receptor-BTK node removes the effector. In pemphigus vulgaris that node is not on the path to the lesion.

A compact statement of the three questions and their three answers:

| Question | Answer | Strongest evidence |
|---|---|---|
| Does rilzabrutinib inhibit BTK? | Yes | [PMID: 33674445](https://pubmed.ncbi.nlm.nih.gov/33674445/) |
| Does rilzabrutinib help pemphigus vulgaris patients? | Not shown | [PMID: 38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/) |
| Does any benefit flow through BTK inhibition in this disease? | Never tested, two clauses contradicted | [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/), [PMID: 3760574](https://pubmed.ncbi.nlm.nih.gov/3760574/) |

---

## Evidence base

| PMID | What it contributes | Direction |
|---|---|---|
| [33674445](https://pubmed.ncbi.nlm.nih.gov/33674445/) | Rilzabrutinib's BTK and Fcγ receptor actions, in human and rodent assays and rodent disease models | Supports the drug-target relation, outside pemphigus |
| [35302767](https://pubmed.ncbi.nlm.nih.gov/35302767/) | Potent and durable BTK inhibition; the pemphigus efficacy cited is canine | Supports the drug-target relation |
| [38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/) | PEGASUS phase 3: primary endpoint missed, 24% vs 18%, P = .45; sponsor sensitivity analysis | The benefit is unproven |
| [33942286](https://pubmed.ncbi.nlm.nih.gov/33942286/) | BELIEVE phase 2: CDA 52% single-arm; endpoints clinical and safety only; states the a priori BTK rationale | Origin of the mechanism as a hypothesis |
| [42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/) | ADDRESS phase 3: anti-DSG IgG fell, PDAI did not improve, 35.5% vs 30.3%, P = 0.60 | Refutes the autoantibody clause |
| [3760574](https://pubmed.ncbi.nlm.nih.gov/3760574/) | F(ab')2 fragments blister 7/7 neonates without complement; 40/40 blister regardless of C5 status | Refutes the innate Fc clause |
| [9325073](https://pubmed.ncbi.nlm.nih.gov/9325073/) | Neither complement nor antigen crosslinking required for pemphigus acantholysis | Refutes the innate Fc clause |
| [41549045](https://pubmed.ncbi.nlm.nih.gov/41549045/) | Neutrophil-specific Btk deficiency and ibrutinib both protect in EBA; Fcγ receptor-Btk-LTB4 axis | Supports BTK mediation in pemphigoid, not pemphigus |
| [34376340](https://pubmed.ncbi.nlm.nih.gov/34376340/) | Tirabrutinib 18.8% complete remission at 24 weeks, uncontrolled | No class confirmation |
| [32803903](https://pubmed.ncbi.nlm.nih.gov/32803903/) | Canine pemphigus foliaceus, n = 4, PBMC target occupancy, inconsistent autoantibody fall | The only target engagement datum in any pemphigus study |
| [33766510](https://pubmed.ncbi.nlm.nih.gov/33766510/) | Rituximab reduces Dsg-specific memory B cells; antibody-secreting cells absent in remission | The contrast case of an established mechanism |
| [42942140](https://pubmed.ncbi.nlm.nih.gov/42942140/) | "Clinical value remains uncertain in pemphigus"; cellular effects should not be equated with autoantibody suppression; names the TLR node | Statement of uncertainty |
| [42836361](https://pubmed.ncbi.nlm.nih.gov/42836361/) | PEGASUS did not meet its primary endpoint; corticosteroid-confounding reading of ADDRESS | Mixed |
| [41729378](https://pubmed.ncbi.nlm.nih.gov/41729378/) | Classifies the recent pemphigus and pemphigoid RCTs as failures | Context |
| [41182210](https://pubmed.ncbi.nlm.nih.gov/41182210/) | Rilzabrutinib and efgartigimod failed to gain approval in pemphigus | Regulatory outcome |
| [40317187](https://pubmed.ncbi.nlm.nih.gov/40317187/) | Rilzabrutinib missed the primary endpoint in atopic dermatitis | Cross-indication pattern |
| [42106923](https://pubmed.ncbi.nlm.nih.gov/42106923/) | Rilzabrutinib approved in persistent and chronic ITP | Cross-indication pattern |
| [40576630](https://pubmed.ncbi.nlm.nih.gov/40576630/) | Single human case: PV to PF serological switch; effect on anti-DSG antibodies undefined | The only human pemphigus mechanistic observation, unexplained |
| [34447768](https://pubmed.ncbi.nlm.nih.gov/34447768/) | Review framing the human evidence as proof-of-concept phase 2 | Context |
| [35175630](https://pubmed.ncbi.nlm.nih.gov/35175630/) | Confirms BTK inhibition is the only framing applied to rilzabrutinib in pemphigus | Context |
| [14870984](https://pubmed.ncbi.nlm.nih.gov/14870984/) | Pemphigoid effector phase requires complement, mast cells, neutrophils | Contrast with pemphigus |

54 papers were reviewed across the five iterations. The 21 above carry the claims in this report.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Every quotation in this report comes from a PubMed abstract.** Full texts were not accessible. A trial that measured BTK occupancy and reported it only in a supplementary table, or a review that discusses mechanism in its body text but not its abstract, would be invisible to this analysis. The literature audit in section 3.6 bounds how much could be hiding: 15 records total, so the unexamined full-text volume is small, but it is not zero.

<i class="fa-solid fa-triangle-exclamation"></i> **BELIEVE part B ([PMID: 35686647](https://pubmed.ncbi.nlm.nih.gov/35686647/)) has no abstract in PubMed.** Its endpoints and any mechanistic readouts could not be assessed. No claim in this report rests on it, and no claim excludes what it might contain.

<i class="fa-solid fa-triangle-exclamation"></i> **The US prescribing label for rilzabrutinib was not retrievable.** Section 4 therefore quotes trial reports and reviews, not a regulatory document.

<i class="fa-solid fa-triangle-exclamation"></i> **PEGASUS was underpowered for the effect it observed.** With 12% power for a 5.9% risk difference, the trial cannot distinguish "no effect" from "modest effect". Unknown mechanism here means untested, not disproven. A real but small benefit, working through BTK, remains inside the 95% CI of -9.4% to +21.2%.

<i class="fa-solid fa-triangle-exclamation"></i> **The ADDRESS refutation of the autoantibody clause has a competing reading.** [PMID: 42836361](https://pubmed.ncbi.nlm.nih.gov/42836361/) attributes the null to corticosteroid confounding. A trial on a lower corticosteroid background would test that. Until one is run, the ADDRESS result weakens the autoantibody clause without eliminating it.

<i class="fa-solid fa-triangle-exclamation"></i> **The Fc-independence evidence is from 1986 and 1997 passive-transfer models.** Those experiments are clean and have not been overturned in the literature reviewed here, but they test the effector phase in neonatal mice, not the full chronic human disease. An Fc-dependent contribution to chronic pemphigus that the acute model cannot detect is not excluded by them.

<i class="fa-solid fa-triangle-exclamation"></i> **No primary data were analysed.** This investigation had no uploaded dataset. The statistics reported here are recomputations from published counts (Fisher exact tests, Wilson score intervals, risk differences, post-hoc power) and PubMed record counts, not analyses of patient-level data.

### Open questions

<i class="fa-solid fa-circle-question"></i> Is BTK occupancy achieved in pemphigus vulgaris patients at 400 mg twice daily, and for how long between doses?

<i class="fa-solid fa-circle-question"></i> Does rilzabrutinib change the desmoglein-specific B cell compartment in pemphigus patients at all?

<i class="fa-solid fa-circle-question"></i> Does rilzabrutinib protect against PV IgG-induced acantholysis in human skin organ culture at clinically achieved concentrations? This is the cheapest discriminating experiment available and has not been reported.

<i class="fa-solid fa-circle-question"></i> If any benefit is real, does it run through the Toll-like receptor node that the asserted mechanism omits ([PMID: 42942140](https://pubmed.ncbi.nlm.nih.gov/42942140/))?

---

## Proposed follow-up actions

<i class="fa-solid fa-arrow-right"></i> **For the knowledge base.** Change the rilzabrutinib-pemphigus vulgaris mechanism entry from known to open knowledge gap, or split it into the two relations tabulated in section 6. Attach the two contrary findings ([PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/), [PMID: 3760574](https://pubmed.ncbi.nlm.nih.gov/3760574/)) to the entry so downstream users see them alongside the assertion.

<i class="fa-solid fa-arrow-right"></i> **Audit sibling entries.** The same inference pattern, where a trial-design rationale is promoted to a recorded mechanism through review repetition, is likely present for other drugs whose pemphigus development stopped at phase 2 or 3. The literature-count method in section 3.6 is a cheap screen: a mechanism entry where the drug-disease pair has mostly review records and zero records matching target-engagement terms is a candidate for the same reclassification.

<i class="fa-solid fa-flask"></i> **Preclinical first.** Test rilzabrutinib in the pemphigus vulgaris IgG passive-transfer neonatal mouse model and in human skin organ culture at clinically achieved concentrations, with Btk-deficient and wild-type arms. Section 5.2 predicts no protection. This costs far less than a trial and would resolve whether the Fc-independence argument applies to this drug.

<i class="fa-solid fa-flask"></i> **Clinical, if the preclinical result is positive.** Run the biomarker-embedded trial described in section 6, with BTK occupancy, Dsg-specific B cell and antibody-secreting cell counts, and anti-DSG titres measured alongside PDAI, and prespecify the mediation analysis. Power it on the observed PEGASUS effect size rather than an assumed one: detecting a 6% absolute difference at 80% power needs roughly 1000 patients per arm, which is itself an argument for settling the mechanism before committing to another trial.

<i class="fa-solid fa-arrow-right"></i> **Retrieve the two inaccessible sources.** The BELIEVE part B full text ([PMID: 35686647](https://pubmed.ncbi.nlm.nih.gov/35686647/)) and the US prescribing label, to close the two documented gaps in section 4 and the limitations.


## Artifacts

- [OpenScientist final report](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Pemphigus_Vulgaris-drug-mechanism-rilzabrutinib-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 34 |
| Quoted claims found in source | 33 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 22 |
| On topic | 17 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:3760574` *(abstract only)*: "Acantholysis prevented"
  - Text part not found as substring: 'Acantholysis prevented' (note: only abstract available for PMID:3760574, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 21 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 18 |
| Terms named correctly | 18 |
| Terms named as a **different** term | 0 |

18 of 21 terms resolved to a current term; the rest could not be looked up either way.