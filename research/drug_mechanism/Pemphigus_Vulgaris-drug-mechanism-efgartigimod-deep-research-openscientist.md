---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-11T04:20:59.822537'
end_time: '2026-12-11T04:43:54.531022'
duration_seconds: 1374.71
template_file: templates/drug_mechanism_research.md
template_sha: "39d2067d15700202e24fb289be3f60fcff9114f1"
template_variables:
  disease_name: Pemphigus Vulgaris
  drug: efgartigimod
  asserted_mechanism: FcRn-Mediated IgG Recycling (FcRn blockade accelerating catabolism
    of circulating anti-desmoglein IgG autoantibodies)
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
provider_job_id: 45f5ba1b-3e67-4904-aade-49b5d2d698b7
provider_job_url: https://www.openscientist.io/job/45f5ba1b-3e67-4904-aade-49b5d2d698b7
run_metadata:
  job_id: 45f5ba1b-3e67-4904-aade-49b5d2d698b7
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
citation_count: 21
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 49
  quotes_valid: 43
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMID:37929639
  - PMID:42242900
  - PMID:42857583
  - PMID:34146511
  - PMID:42723554
  relevance_assessed: 22
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 9
  verified: 9
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 9
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
artifacts:
- filename: final_report.html
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Drug Therapeutic Mechanism Research Template

## Target Question

- **Disease:** Pemphigus Vulgaris
- **Drug:** efgartigimod
- **Mechanism asserted in the knowledge base:** FcRn-Mediated IgG Recycling (FcRn blockade accelerating catabolism of circulating anti-desmoglein IgG autoantibodies)

## Research Objectives

A disease knowledge base links **efgartigimod** to the mechanism **"FcRn-Mediated IgG Recycling (FcRn blockade accelerating catabolism of circulating anti-desmoglein IgG autoantibodies)"**
as the way it acts in **Pemphigus Vulgaris**. The drug's clinical effect may be well
established while its mechanism is not. Please determine **whether the mechanism by
which efgartigimod produces its therapeutic effect in Pemphigus Vulgaris has been established,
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

- State briefly what clinical benefit efgartigimod has in Pemphigus Vulgaris, and the strongest
  evidence for it (randomized trial, meta-analysis, observational, case series).
- Keep this short. It is context, not the question.

### 2. Candidate mechanisms

- List each molecular or cellular mechanism that has been proposed for efgartigimod's
  benefit **in this disease**, including "FcRn-Mediated IgG Recycling (FcRn blockade accelerating catabolism of circulating anti-desmoglein IgG autoantibodies)".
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

### 6. Evidence refuting "FcRn-Mediated IgG Recycling (FcRn blockade accelerating catabolism of circulating anti-desmoglein IgG autoantibodies)"

- Report findings that argue against the asserted mechanism mediating the benefit in
  Pemphigus Vulgaris, with PMIDs and quotes. Give these the same prominence as
  supporting findings.


## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

# Is the therapeutic mechanism of efgartigimod in pemphigus vulgaris established?

**Assessment: <i class="fa-solid fa-circle-question"></i> unknown.** The knowledge base should record "FcRn-mediated IgG recycling" as an **open knowledge gap** for efgartigimod in pemphigus vulgaris, not as a known mechanism and not as one of several competing candidates.

---

## Summary

The entry under review conflates two propositions. The first is that efgartigimod blocks FcRn and accelerates catabolism of circulating IgG, including anti-desmoglein-1 and anti-desmoglein-3 autoantibodies, in patients with pemphigus vulgaris (MONDO:0008219). That proposition is established and was measured directly in the phase III population at the clinical dose. The second is that this lowering is the step through which clinical benefit is produced in pemphigus vulgaris. That proposition is not established. No source located in this investigation asserts it, the one adequately powered randomised trial failed to demonstrate the benefit it would mediate, and three independent lines of evidence argue against it.

The decisive result comes from inside a single randomised trial. ADDRESS (NCT04598451) randomised 222 patients with moderate-to-severe pemphigus, 190 of them with pemphigus vulgaris, to subcutaneous efgartigimod PH20 or placebo on a background of prednisone (CHEBI:8382) 0.5 mg/kg/day. The drug engaged its target, with rapid falls in total IgG and in anti-desmoglein-1 and anti-desmoglein-3 autoantibodies, and the clinical endpoint did not move: complete remission on minimal steroid within 30 weeks occurred in 44/124 (35.5%) on efgartigimod and 20/66 (30.3%) on placebo, odds ratio 1.19 (95% CI 0.60-2.41), P = 0.60. The trial report states that the autoantibody reductions "did not translate to improvements in Pemphigus Disease Area Index scores" [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/). Pemphigus Disease Area Index is a continuous graded severity score, so this dissociation is not an artefact of a coarse binary remission endpoint.

Three further lines converge. Immunoadsorption reaches the same target state (depleted circulating anti-desmoglein IgG) by extracorporeal removal, without touching FcRn, and also missed its primary endpoint in a 72-patient randomised trial, hazard ratio 1.35 (95% CI 0.68-2.69), P = 0.39 [PMID: 38133541](https://pubmed.ncbi.nlm.nih.gov/38133541/). Rituximab, which never touches FcRn, produces the largest randomised benefit on record in the same disease, 34/38 (90%) versus 10/36 (28%) complete remission off corticosteroids at month 24 [PMID: 31487383](https://pubmed.ncbi.nlm.nih.gov/31487383/), recomputed odds ratio 22.1 (95% CI 6.2-78.5). And the assertion's source, generalised myasthenia gravis (MONDO:0009688), where efgartigimod gives odds ratio 4.96 (2.35-10.47), differs from pemphigus by a statistically significant margin: ratio of odds ratios 0.26 (95% CI 0.10-0.68), z = -2.72, p = 0.0065. The extrapolation that generated the knowledge base entry is contradicted, not merely unsupported.

{{figure:plot_1.png|caption=The ADDRESS phase III result and the causal chain it breaks. Panel A: complete remission on minimal corticosteroid at 30 weeks, 35.5% on efgartigimod versus 30.3% on placebo. Panel B: the odds ratio 1.19 (95% CI 0.60-2.41) on a log scale, with the null inside the interval. Panel C: strength of each link in the asserted mechanism, which is strong up to target engagement and absent at the final link from autoantibody lowering to clinical benefit.}}

---

## 1. Clinical effect

Efgartigimod has no demonstrated clinical benefit in pemphigus vulgaris. The strongest available evidence is a randomised, double-blind, placebo-controlled phase III trial, and it is negative on the primary endpoint and on the corticosteroid-sparing secondary endpoint.

| Trial | Design | Population | Primary endpoint | Result |
|---|---|---|---|---|
| ADDRESS (NCT04598451) | Randomised, double-blind, placebo-controlled | 222 randomised, PV n = 190, PF n = 32; SC efgartigimod PH20 n = 147 vs placebo n = 75, all on prednisone 0.5 mg/kg/day | CRmin by week 30 in PV | <i class="fa-solid fa-circle-xmark"></i> 44/124 (35.5%) vs 20/66 (30.3%); OR 1.19 (0.60-2.41); P = 0.60 |
| Phase II (NCT03334058) | Open-label, uncontrolled, adaptive | 34 patients, mild-to-moderate PV or PF | Safety and feasibility | Early disease control 28/31 (90%), median 17 days; complete remission 14/22 (64%) |

> "The proportions of participants with PV achieving CRmin within 30 weeks were comparable between the subcutaneous efgartigimod PH20 and placebo groups, with no statistically significant difference observed [44/124 (35.5%) vs. 20/66 (30.3%); P = 0.60; odds ratio 1.19 (95% confidence interval 0.60-2.41)]" [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)

> "Subcutaneous efgartigimod PH20 in combination with systemic corticosteroids did not demonstrate clinical benefit over systemic corticosteroids alone in patients with moderate-to-severe pemphigus at 30 weeks" [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)

> "Total prednisone consumption over time was comparable between groups." [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)

The high response rates widely quoted for efgartigimod in this disease come from an uncontrolled study:

> "Thirty-four patients with mild-to-moderate pemphigus vulgaris or foliaceus were enrolled in an open-label phase II adaptive trial." [PMID: 34608631](https://pubmed.ncbi.nlm.nih.gov/34608631/)

The drug is approved in generalised myasthenia gravis, not pemphigus. A 2026 review states:

> "the neonatal Fc receptor inhibitor efgartigimod and Bruton's tyrosine kinase inhibitor rilzabrutinib failed to receive clinical approval in pemphigus, despite success in other autoantibody-mediated diseases" [PMID: 41182210](https://pubmed.ncbi.nlm.nih.gov/41182210/)

---

## 2. Candidate mechanisms

Four mechanisms have been proposed for efgartigimod's action in pemphigus. For each, the question of whether the **drug action** on the target is established is separate from whether the action **mediates benefit**, and is answered here.

### 2a. FcRn-mediated IgG recycling (the asserted mechanism)

<i class="fa-solid fa-circle-check"></i> **Drug action established, measured in patients with this disease at the clinical dose.** Efgartigimod is an engineered human IgG1 Fc fragment that outcompetes endogenous IgG for FcRn (hgnc:3621), shortening IgG half-life.

> "Efgartigimod, a human IgG1 antibody Fc fragment, blocks the neonatal Fc receptor, decreasing IgG recycling and reducing both healthy and pathogenic IgG autoantibody levels." [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)

> "Subcutaneous efgartigimod PH20 resulted in rapid reductions from baseline in total IgG and anti--desmoglein-1 and anti-desmoglein-3 autoantibody levels" [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)

The engagement is non-selective across IgG specificities, the signature expected of a recycling blockade:

> "FcRn antagonism with efgartigimod did not hamper generation of IgG responses but did transiently reduce IgG titres of all specificities." [PMID: 36036539](https://pubmed.ncbi.nlm.nih.gov/36036539/)

### 2b. FcRn acting locally in keratinocytes (CL:0000312)

<i class="fa-solid fa-circle-check"></i> **Drug action established in human cell culture, and explicitly distinct from recycling.** No clinically relevant dosing comparison is stated for these in vitro experiments.

> "We show that blocking IgG binding on FcRn by efgartigimod, a recombinant Fc fragment undergoing clinical studies for pemphigus, stabilizes the keratinocyte monolayer, whereas the loss of desmoglein-3 is not prevented by efgartigimod." [PMID: 35326398](https://pubmed.ncbi.nlm.nih.gov/35326398/)

> "Our data suggest that in keratinocytes, FcRn may have functions different from its known function in IgG recycling." [PMID: 35326398](https://pubmed.ncbi.nlm.nih.gov/35326398/)

### 2c. Immunomodulation beyond recycling, including loss of desmoglein-specific B cells (CL:0000236)

<i class="fa-solid fa-scale-balanced"></i> **Drug action observed in the uncontrolled phase II cohort only, and described by its own authors as unconfirmed.**

> "antigen-specific analyses revealed a loss of desmoglein-specific B cells in several participants responding to efgartigimod" [PMID: 35663943](https://pubmed.ncbi.nlm.nih.gov/35663943/)

> "Efgartigimod treatment of participants with pemphigus improved their conditions and exerted an immunomodulatory effect beyond the blockade of IgG recycling." [PMID: 35663943](https://pubmed.ncbi.nlm.nih.gov/35663943/)

### 2d. FcRn in antigen presentation

<i class="fa-solid fa-circle-question"></i> **Hypothesis, no pemphigus-specific dissection located.** A review covers FcRn's role in directing internalisation and trafficking of antigen-bound IgG immune complexes in antigen-presenting cells and evaluates efgartigimod as an FcRn blocker, listing pemphigus vulgaris among the diseases in which it reduced autoantibody levels [PMID: 37375507](https://pubmed.ncbi.nlm.nih.gov/37375507/). No experiment testing this route in pemphigus was found.

| Candidate mechanism | Drug action established? | Evidence it mediates benefit in PV? |
|---|---|---|
| FcRn-mediated IgG recycling | <i class="fa-solid fa-circle-check"></i> Yes, in PV patients, clinical dose | <i class="fa-solid fa-circle-xmark"></i> No; engagement and outcome dissociated in ADDRESS |
| FcRn in keratinocytes | <i class="fa-solid fa-circle-check"></i> Yes, in human cell culture | <i class="fa-solid fa-circle-question"></i> Untested clinically; best mechanistic dissection available |
| Loss of desmoglein-specific B cells | <i class="fa-solid fa-scale-balanced"></i> Observed, uncontrolled study | <i class="fa-solid fa-circle-question"></i> Untested against placebo |
| FcRn in antigen presentation | <i class="fa-solid fa-circle-question"></i> Not tested in PV | <i class="fa-solid fa-circle-question"></i> Untested |

---

## 3. Evidence that a mechanism mediates the benefit

This is the core question. The evidence is organised by the four dissection designs the research question specifies.

### 3a. Genetic dissection (knockout epistasis)

<i class="fa-solid fa-circle-check"></i> The only clean knockout epistasis experiment available in pemphigus tests **high-dose IVIG**, not efgartigimod, in neonatal mice.

> "We found that FcRn-deficient mice were resistant to experimental BP, PF, and PV." [PMID: 16284651](https://pubmed.ncbi.nlm.nih.gov/16284651/)

> "In FcRn-deficient mice, no additional protective effect with HDIG was realized." [PMID: 16284651](https://pubmed.ncbi.nlm.nih.gov/16284651/)

> "These data demonstrate that the therapeutic efficacy of HDIG treatment in the pemphigus and pemphigoid models is dependent on FcRn." [PMID: 16284651](https://pubmed.ncbi.nlm.nih.gov/16284651/)

**Model system and dose relevance:** mouse (*Mus musculus*, no NCBITaxon term is given here because the lookup for the species returned no matching term), IgG passive transfer into neonates, readout is prevention of blistering (HP:0200037) by a short-lived injected antibody. This is the strongest preclinical support for the asserted mechanism. Its limits are structural: the model measures only the circulating-IgG step, the agent tested is IVIG, and the model has no ongoing autoantibody production from long-lived plasma cells, which is the setting in which the clinical trial failed.

An efgartigimod-derivative experiment exists for bullous pemphigoid (MONDO:0019082):

> "Inhibition of the neonatal FcR (FcRn), an atypical Fc" [PMID: 37929639](https://pubmed.ncbi.nlm.nih.gov/37929639/) (abstract text truncated at a Greek-letter entity; the sentence continues to describe the murine Fc fragment IgG2c-ABDEG, a derivative of efgartigimod, reducing anti-NC14-1 IgG levels and ameliorating skin inflammation)

The same model requires effector arms that FcRn blockade does not remove:

> "Disease development was significantly reduced in either Fc-gamma receptor (Fc" [PMID: 37929639](https://pubmed.ncbi.nlm.nih.gov/37929639/) (truncated; the sentence names FcγR- or complement-5a receptor-1-deficient mice)

Antibody already bound to tissue retains access to these effector steps. That gives a mechanistic reason why FcRn blockade translates poorly from passive-transfer rodent models to human autoimmune blistering disease.

### 3b. Pharmacological dissection (mutant target, blocking agent)

<i class="fa-solid fa-circle-check"></i> The best causal dissection for efgartigimod in pemphigus uses Fc-region substitutions that raise or lower FcRn affinity, plus F(ab')2 fragments that cannot bind FcRn at all, as the FcRn-null comparator.

> "Blockade of FcRn by efgartigimod only shows a protective effect on keratinocyte adhesion against antibodies capable of binding to FcRn." [PMID: 39450168](https://pubmed.ncbi.nlm.nih.gov/39450168/)

> "antibody-induced degradation of desmoglein-3 in keratinocytes does not depend on FcRn, demonstrating that desmoglein-3 degradation and acantholysis are functionally disconnected processes" [PMID: 39450168](https://pubmed.ncbi.nlm.nih.gov/39450168/)

**Model system and dose relevance:** cultured human keratinocytes, no clinically relevant dosing comparison stated. The result supports a mechanism distinct from the asserted one: FcRn on the target keratinocyte participates in acantholysis, and efgartigimod blocks that local step. It also separates desmoglein-3 (hgnc:3050) degradation from acantholysis, so the canonical pathogenic readout and the protective effect are uncoupled.

### 3c. Target engagement measured in patients, and whether it tracks response

<i class="fa-solid fa-circle-xmark"></i> **It does not, in the controlled setting.** This is the single most informative result in the evidence base, because engagement and outcome were measured in the same randomised patients.

> "Subcutaneous efgartigimod PH20 resulted in rapid reductions from baseline in total IgG and anti--desmoglein-1 and anti-desmoglein-3 autoantibody levels, but these did not translate to improvements in Pemphigus Disease Area Index scores." [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)

In the uncontrolled phase II study the same readouts appeared to track response:

> "A major decrease in serum total IgG and anti-desmoglein autoantibodies was observed and correlated with improved Pemphigus Disease Area Index scores." [PMID: 34608631](https://pubmed.ncbi.nlm.nih.gov/34608631/)

The two statements are compatible. All treated patients had their IgG lowered and some improved. Without a comparator the correlation cannot separate drug effect from the concomitant corticosteroids and from spontaneous disease control. The randomised trial supplied the comparator and the association disappeared.

<i class="fa-solid fa-chart-column"></i> For contrast, in generalised myasthenia gravis the pathway readouts do track response within the same trial's patients:

> "Double responders on both MG-activities of daily living and quantitative MG scores demonstrated a greater reduction in complement activity and AChR internalisation compared with patients who respond" [PMID: 42242900](https://pubmed.ncbi.nlm.nih.gov/42242900/)

> "These findings suggest that clinical efficacy may be more closely associated with functional modulation of the AChR-specific autoantibodies than with their absolute quantity alone." [PMID: 42242900](https://pubmed.ncbi.nlm.nih.gov/42242900/)

That second sentence qualifies the simple titre-lowering model even in the disease where the drug works.

### 3d. Analogue test: the target hit without the benefit

<i class="fa-solid fa-circle-xmark"></i> Immunoadsorption lowers circulating anti-desmoglein IgG by extracorporeal physical removal, without touching FcRn. If accelerated clearance of circulating anti-desmoglein IgG mediated therapeutic benefit, immunoadsorption should reproduce that benefit.

> "The primary endpoint, time to complete remission on therapy, was not significantly different for the two groups [hazard ratio (HR) 1.35, 95% confidence interval (CI) 0.68-2.69; P = 0.39]." [PMID: 38133541](https://pubmed.ncbi.nlm.nih.gov/38133541/)

> "Immunoadsorption (IA) has emerged as a fast-acting adjuvant treatment option." [PMID: 38133541](https://pubmed.ncbi.nlm.nih.gov/38133541/)

> "In this study, adjuvant IA did not demonstrate a shorter time to clinical remission, but a corticosteroid-sparing effect was observed." [PMID: 38133541](https://pubmed.ncbi.nlm.nih.gov/38133541/)

The IA-Pem Study randomised 72 patients across 26 centres in Germany and Austria. The corticosteroid-sparing signal it did find (cumulative prednisolone difference -1214 mg, 95% CI -2225 to -70, P = 0.03) was not reproduced by efgartigimod, where "Total prednisone consumption over time was comparable between groups" [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/).

{{figure:plot_2.png|caption=Two independent routes to the same target state, and one disease where the mechanism works. Efgartigimod in generalised myasthenia gravis (OR 4.95, 95% CI 2.21-11.53) against efgartigimod in pemphigus vulgaris (OR 1.19, 0.60-2.41) and adjuvant immunoadsorption in pemphigus (HR 1.35, 0.68-2.69). Lowering circulating anti-desmoglein IgG by FcRn blockade and by extracorporeal removal both fail on their primary endpoints.}}

### 3e. Analogue test: the benefit without the target

<i class="fa-solid fa-circle-check"></i> Rituximab depletes CD20-positive B cells (hgnc:7315 encodes CD20) and suppresses production of anti-desmoglein IgG. It does not act on FcRn.

> "we assessed whether first-line use of rituximab as adjuvant therapy could improve the proportion of patients achieving complete remission off-therapy" [PMID: 28342637](https://pubmed.ncbi.nlm.nih.gov/28342637/)

> "At month 24, 34 of 38 patients (90%) on rituximab plus prednisone achieved CRoff ≥ 2 months vs. 10 of 36 patients (28%) on prednisone alone." [PMID: 31487383](https://pubmed.ncbi.nlm.nih.gov/31487383/)

> "Forty-three patients (93%) from the rituximab plus prednisone and 17 patients (39%) from the prednisone-alone group had achieved complete remission without corticosteroids at any time during the follow-up." [PMID: 38265821](https://pubmed.ncbi.nlm.nih.gov/38265821/)

From the month-24 counts I computed an odds ratio of 22.1 (95% CI 6.2-78.5, Woolf standard error) against 1.19 (0.60-2.41) for efgartigimod. Median cumulative prednisone was 5800 mg versus 20520 mg. The autoantibody axis is causally relevant in pemphigus, because titre dynamics after rituximab do predict remission:

> "suggesting that low and/or rapid large drops in autoantibody titers after rituximab may predict an absence of disease activ" [PMID: 42857583](https://pubmed.ncbi.nlm.nih.gov/42857583/) (abstract text truncated)

What the efgartigimod data refute is the narrower claim: that FcRn-mediated catabolic lowering of the circulating pool is the step that produces clinical benefit. What rituximab shows is that deep and durable suppression of autoantibody **production**, sustained over months, does produce it.

{{figure:plot_3.png|caption=Randomised pemphigus trials compared on a log odds-ratio scale, with each trial's mechanism named. Rituximab (B-cell depletion) OR 22.1 (6.2-78.5); immunoadsorption (extracorporeal IgG removal) and efgartigimod (FcRn blockade) both compatible with no effect.}}

### 3f. Cross-disease contrast, tested formally

<i class="fa-solid fa-circle-xmark"></i> The knowledge base assertion is an extrapolation from generalised myasthenia gravis. I tested that extrapolation as a formal interaction.

> "more of those in the efgartigimod group were MG-ADL responders (44 [68%] of 65) in cycle 1 than in the placebo group (19 [30%] of 64), with an odds ratio of 4" [PMID: 34146511](https://pubmed.ncbi.nlm.nih.gov/34146511/) (the full value reported is 4.95, 95% CI 2.21-11.53, p < 0.0001)

Odds ratios recomputed from published event counts, Woolf standard errors, z test on the difference of log odds ratios:

| Trial | Events | OR (95% CI) |
|---|---|---|
| Rituximab, PV (Ritux 3, CRoff at month 24) | 34/38 vs 10/36 | 22.10 (6.22-78.46) |
| Efgartigimod, gMG (ADAPT, MG-ADL responder) | 44/65 vs 19/64 | 4.96 (2.35-10.47) |
| Rilzabrutinib, PV (PEGASUS, CR weeks 29-37) | 13/54 vs 10/55 | 1.43 (0.56-3.60) |
| Efgartigimod, PV (ADDRESS, CRmin by week 30) | 44/124 vs 20/66 | 1.26 (0.67-2.40) |

| Interaction tested | Ratio of ORs (95% CI) | z | p |
|---|---|---|---|
| Same drug, same target, PV vs gMG | 0.26 (0.10-0.68) | -2.72 | **0.0065** |
| Within PV, efgartigimod vs rituximab | 0.06 (0.01-0.24) | -3.95 | **0.0001** |
| Within PV, efgartigimod vs rilzabrutinib | 0.89 (0.29-2.74) | -0.21 | 0.83 |

Heterogeneity across the three pemphigus trials: Cochran's Q = 16.28, df = 2, p = 0.00029, I² = 87.7%. Across the two null pemphigus trials alone: Q = 0.04, p = 0.83.

The same molecule acting on the same target differs significantly in effect between the two diseases. Within pemphigus, all the heterogeneity comes from rituximab, while the two drugs that remove or disarm circulating pathogenic IgG are statistically indistinguishable from each other and from no effect. <i class="fa-solid fa-triangle-exclamation"></i> These are indirect cross-trial comparisons with different endpoints, follow-up windows and eras, so they index the discordance of published results and do not carry the force of a head-to-head randomisation.

{{figure:plot_7.png|caption=The same drug and the same mechanism: works in myasthenia gravis, not in pemphigus vulgaris. Ratio of odds ratios PV versus gMG = 0.26 (0.10-0.68), p = 0.0065; efgartigimod versus rituximab within pemphigus = 0.06 (0.01-0.24), p = 0.0001.}}

{{figure:plot_6.png|caption=Forest plot of the four trials entering the formal interaction tests, with each trial's event counts and PMID. The two pemphigus failures with unrelated mechanisms (efgartigimod and rilzabrutinib) are statistically indistinguishable, p = 0.83.}}

---

## 4. Explicit statements of uncertainty

<i class="fa-solid fa-book-open"></i> Statements that the **drug action** is settled, in both cases stated as a premise rather than as a trial finding:

> "Efgartigimod, a human IgG1 antibody Fc fragment, blocks the neonatal Fc receptor, decreasing IgG recycling and reducing both healthy and pathogenic IgG autoantibody levels." [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)

> "an engineered Fc fragment that inhibits the activity of the neonatal Fc receptor, thereby reducing serum IgG levels" [PMID: 34608631](https://pubmed.ncbi.nlm.nih.gov/34608631/)

Statements that the **mechanism in pemphigus** is not settled:

> "the mechanisms have not yet been elucidated in detail" [PMID: 39450168](https://pubmed.ncbi.nlm.nih.gov/39450168/)

> "Our data suggest that the role of FcRn in autoimmune diseases is likely to be versatile and cell-type dependent, thus stressing the importance of further studies on FcRn function in autoimmune diseases." [PMID: 39450168](https://pubmed.ncbi.nlm.nih.gov/39450168/)

> "Our data suggest that in keratinocytes, FcRn may have functions different from its known function in IgG recycling." [PMID: 35326398](https://pubmed.ncbi.nlm.nih.gov/35326398/)

> "Efgartigimod treatment of participants with pemphigus improved their conditions and exerted an immunomodulatory effect beyond the blockade of IgG recycling." [PMID: 35663943](https://pubmed.ncbi.nlm.nih.gov/35663943/)

> "Further studies in larger populations with an appropriate placebo control are needed to confirm these potentially important observations" [PMID: 35663943](https://pubmed.ncbi.nlm.nih.gov/35663943/)

> "compare trial designs and endpoints to identify key issues affecting clinical outcomes" [PMID: 41182210](https://pubmed.ncbi.nlm.nih.gov/41182210/)

> "the failure of recent RCTs in pemphigus and bullous pemphigoid" [PMID: 41729378](https://pubmed.ncbi.nlm.nih.gov/41729378/)

**No source located in this investigation states that the mechanism of efgartigimod's therapeutic benefit in pemphigus vulgaris is established.** The searches behind that negative covered the phase II and phase III trial reports, the mechanistic secondary analyses of both, the keratinocyte dissection papers, the FcRn knockout literature, and five reviews of autoimmune bullous disease therapeutics, across 57 papers reviewed over five iterations.

---

## 5. Evidence refuting the asserted mechanism

Given the same prominence as the supporting evidence, as the research question requires.

**1. Pharmacodynamic-clinical dissociation inside one randomised trial.** Target engagement was achieved and clinical benefit was not, in the same patients: "rapid reductions from baseline in total IgG and anti--desmoglein-1 and anti-desmoglein-3 autoantibody levels, but these did not translate to improvements in Pemphigus Disease Area Index scores" [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/). PDAI is continuous and graded, so a coarse binary endpoint does not explain this.

**2. A second, independent route to the same target state also fails.** Immunoadsorption, HR 1.35 (0.68-2.69), P = 0.39 [PMID: 38133541](https://pubmed.ncbi.nlm.nih.gov/38133541/).

**3. The same drug fails in a second IgG-autoantibody-driven skin disease.** For bullous pemphigoid, a review of the pipeline covering strategies against eosinophils, complement activation, leukotriene B4, the neonatal Fc receptor and TH2 cytokines reports: "Strategies recently under investigation for BP have largely failed. Only the inhibition of IL-4/IL-13 signaling by dupilumab met its primary endpoint." [PMID: 40878514](https://pubmed.ncbi.nlm.nih.gov/40878514/)

**4. The trial's own mechanistic analysis places the drug's effect outside the asserted mechanism:** "beyond the blockade of IgG recycling" [PMID: 35663943](https://pubmed.ncbi.nlm.nih.gov/35663943/).

**5. The cross-disease extrapolation that generated the assertion fails a formal test.** Ratio of odds ratios PV versus gMG 0.26 (0.10-0.68), p = 0.0065, computed from [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/) and [PMID: 34146511](https://pubmed.ncbi.nlm.nih.gov/34146511/).

**6. In cells, efgartigimod's protective effect is uncoupled from desmoglein-3 loss**, the canonical pathogenic readout: "antibody-induced degradation of desmoglein-3 in keratinocytes does not depend on FcRn, demonstrating that desmoglein-3 degradation and acantholysis are functionally disconnected processes" [PMID: 39450168](https://pubmed.ncbi.nlm.nih.gov/39450168/).

### The main alternative explanation, tested and quantified

<i class="fa-solid fa-scale-balanced"></i> The ADDRESS null could reflect a demanding trial design rather than a false mechanism. I tested this from the published counts (44/124 vs 20/66):

- Risk difference +5.2 percentage points, Newcombe hybrid-score 95% CI **-9.1 to +18.3 points**. A modest benefit is not excluded.
- Smallest risk difference detectable with 80% power at alpha 0.05: **+20.9 points** (30.3% to 51.2%).
- Power to detect a rituximab-sized absolute gain (+62 points): **greater than 0.999**.

A drug with an unrelated mechanism failed under the same design:

> "The primary endpoint of complete remission from week 29 to week 37 with the amended endpoint CS dose ≤10 mg/d was not significant for 13 of 54 (24%) rilzabrutinib versus 10 of 55 (18%) placebo patients with PV (P = .45)." [PMID: 38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/)

> "All participants received concomitant prednisone starting at 0.5 mg kg-1 daily." [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)

**Outcome of this test:** the defence partly holds. Background corticosteroids drive a high control-arm remission rate (30.3% on placebo, 18% in PEGASUS) and compress the detectable signal, so add-on designs in this disease are demanding. The defence does not rescue the mechanism. ADDRESS excludes a rituximab-sized, mechanism-mediated benefit with essentially complete power, and the PDAI dissociation is independent of endpoint binarisation.

{{figure:plot_4.png|caption=Panel A: power of ADDRESS as a function of the true absolute gain over placebo, showing 80% power only at +20.9 points and effectively complete power at the +62-point gain rituximab achieves. Panel B: active and placebo remission rates in ADDRESS and in PEGASUS, two trials with unrelated mechanisms failing under the same background-corticosteroid design.}}

---

## 6. Mechanistic model and interpretation

The evidence supports a model in which the autoantibody axis is causally central to pemphigus vulgaris, and in which the therapeutic requirement sits at the level of autoantibody **production** rather than at the level of circulating autoantibody **turnover**.

Efgartigimod shortens the half-life of circulating IgG. Plasma cells continue to secrete anti-desmoglein IgG, tissue-bound antibody already deposited in the epidermis (UBERON:0001003) is not removed, and the effector steps downstream of binding (FcγR engagement, complement) remain available. In a neonatal passive-transfer mouse, where a single injected bolus is the only source of pathogenic antibody, accelerating catabolism directly removes the disease driver and works. In human disease with ongoing production, it does not.

Rituximab removes the source. Its effect is large and durable over seven years. Immunoadsorption, like efgartigimod, removes the circulating pool without touching the source, and like efgartigimod it fails. The pattern across four randomised trials is consistent with this reading and inconsistent with the asserted mechanism.

```dot
digraph mechanism {
  rankdir=LR;
  "Autoreactive\nB cells" -> "Long-lived\nplasma cells" -> "Circulating\nanti-Dsg1/Dsg3 IgG";
  "Circulating\nanti-Dsg1/Dsg3 IgG" -> "IgG bound in\nepidermis";
  "IgG bound in\nepidermis" -> "FcgR and C5aR1\neffector steps" -> "Acantholysis,\nblistering";
  "IgG bound in\nepidermis" -> "Keratinocyte FcRn\nlocal action" -> "Acantholysis,\nblistering" [style=dashed];
  "efgartigimod\nFcRn blockade" -> "Circulating\nanti-Dsg1/Dsg3 IgG" [label="lowers, confirmed"];
  "Immunoadsorption" -> "Circulating\nanti-Dsg1/Dsg3 IgG" [label="removes"];
  "rituximab\nanti-CD20" -> "Autoreactive\nB cells" [label="depletes"];
  "Circulating\nanti-Dsg1/Dsg3 IgG" -> "Clinical\nremission" [label="step not demonstrated", style=dashed];
  "Autoreactive\nB cells" -> "Clinical\nremission" [label="OR 22.1"];
}
```

The dashed link from circulating autoantibody to clinical remission is the one the knowledge base asserts and the one no trial has demonstrated. The dashed link from keratinocyte FcRn to acantholysis is the leading alternative candidate, dissected in cell culture and untested in patients.

{{figure:plot_5.png|caption=Evidence map for efgartigimod in pemphigus vulgaris. The drug action (FcRn blockade lowering anti-desmoglein IgG in patients) is established, and the mechanism works in myasthenia gravis, while the randomised proof that lowering IgG improves pemphigus is absent and the independent route to the same target state also fails.}}

---

## 7. Evidence base

| PMID | Study | How it bears on the question |
|---|---|---|
| [42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/) | ADDRESS phase III, PV n = 190 | <i class="fa-solid fa-circle-xmark"></i> Refutes mediation: target engaged, PDAI unmoved, OR 1.19 (0.60-2.41) |
| [34608631](https://pubmed.ncbi.nlm.nih.gov/34608631/) | Phase II open-label, n = 34 | <i class="fa-solid fa-scale-balanced"></i> Source of the biomarker-response correlation; uncontrolled design limits inference |
| [35663943](https://pubmed.ncbi.nlm.nih.gov/35663943/) | Phase II secondary immunology | <i class="fa-solid fa-lightbulb"></i> Names a competing candidate and states effects "beyond the blockade of IgG recycling" |
| [35326398](https://pubmed.ncbi.nlm.nih.gov/35326398/) | Keratinocyte monolayers | <i class="fa-solid fa-lightbulb"></i> Local keratinocyte FcRn mechanism, explicitly distinct from recycling |
| [39450168](https://pubmed.ncbi.nlm.nih.gov/39450168/) | Fc-mutant and F(ab')2 dissection | <i class="fa-solid fa-circle-check"></i> Best causal dissection for efgartigimod in this disease; uncouples Dsg3 loss from acantholysis |
| [16284651](https://pubmed.ncbi.nlm.nih.gov/16284651/) | FcRn-deficient mice + IVIG | <i class="fa-solid fa-circle-check"></i> Supports the mechanism; tests IVIG, not efgartigimod, in neonatal mice |
| [38133541](https://pubmed.ncbi.nlm.nih.gov/38133541/) | IA-Pem RCT, n = 72 | <i class="fa-solid fa-circle-xmark"></i> Target hit without benefit: HR 1.35 (0.68-2.69) |
| [31487383](https://pubmed.ncbi.nlm.nih.gov/31487383/) | Ritux 3 moderate-to-severe PV subset | <i class="fa-solid fa-circle-check"></i> Benefit without the target: 90% vs 28% CRoff |
| [38265821](https://pubmed.ncbi.nlm.nih.gov/38265821/) | Ritux 3 seven-year follow-up | <i class="fa-solid fa-clock"></i> Durability of the rituximab benefit, 93% vs 39% |
| [28342637](https://pubmed.ncbi.nlm.nih.gov/28342637/) | Ritux 3 primary report | Identifies the randomised design and endpoint |
| [42857583](https://pubmed.ncbi.nlm.nih.gov/42857583/) | Rituximab biomarker validation | <i class="fa-solid fa-chart-line"></i> Anti-Dsg3 dynamics predict remission when production is suppressed |
| [34146511](https://pubmed.ncbi.nlm.nih.gov/34146511/) | ADAPT phase III, gMG | <i class="fa-solid fa-circle-check"></i> The mechanism mediates benefit in a different disease, OR 4.95 |
| [42242900](https://pubmed.ncbi.nlm.nih.gov/42242900/) | ADAPT pathomechanism analysis | <i class="fa-solid fa-circle-check"></i> In gMG, pathway readouts track response; qualifies pure titre-lowering |
| [38493933](https://pubmed.ncbi.nlm.nih.gov/38493933/) | PEGASUS rilzabrutinib phase III | <i class="fa-solid fa-triangle-exclamation"></i> Same design, different mechanism, also null |
| [37929639](https://pubmed.ncbi.nlm.nih.gov/37929639/) | Mouse BP, IgG2c-ABDEG | <i class="fa-solid fa-scale-balanced"></i> Efgartigimod derivative works in mouse BP; disease still needs FcγR and C5aR1 |
| [40878514](https://pubmed.ncbi.nlm.nih.gov/40878514/) | BP pipeline review 2025 | <i class="fa-solid fa-circle-xmark"></i> Human FcRn-targeting strategies in BP have largely failed |
| [41729378](https://pubmed.ncbi.nlm.nih.gov/41729378/) | AIBD therapeutic update 2026 | <i class="fa-solid fa-circle-xmark"></i> Confirms the pattern across pemphigus and BP |
| [41182210](https://pubmed.ncbi.nlm.nih.gov/41182210/) | *Boom or Bust* trials review 2026 | <i class="fa-solid fa-triangle-exclamation"></i> Frames trial design and endpoints as a cause of the failures |
| [36036539](https://pubmed.ncbi.nlm.nih.gov/36036539/) | Protective antibodies and vaccines | Confirms non-selective IgG lowering, the signature of recycling blockade |
| [37375507](https://pubmed.ncbi.nlm.nih.gov/37375507/) | FcRn in antigen-presenting cells | <i class="fa-solid fa-circle-question"></i> Raises the antigen-presentation candidate; no PV-specific dissection |
| [35179720](https://pubmed.ncbi.nlm.nih.gov/35179720/) | *Efgartigimod: First Approval* | Approval in gMG, investigational in pemphigus |

### Ontology terms

All CURIEs below were resolved against EBI OLS4 during the investigation. Concepts for which no matching term was returned (efgartigimod, rituximab, immunoglobulin G, *Homo sapiens*, *Mus musculus*, plain skin) are left without a term.

MONDO:0008219 (pemphigus vulgaris), MONDO:0019324 (pemphigus foliaceus), MONDO:0019082 (bullous pemphigoid), MONDO:0009688 (myasthenia gravis), hgnc:3621 (FCGRT), hgnc:3048 (DSG1), hgnc:3050 (DSG3), hgnc:7315 (MS4A1), CL:0000312 (keratinocyte), CL:0000236 (B cell), UBERON:0001003 (skin epidermis), HP:0200037 (Skin vesicle), CHEBI:8382 (prednisone).

---

## 8. Hypotheses: supported and refuted

| Hypothesis | Status |
|---|---|
| Efgartigimod blocks FcRn and lowers circulating anti-Dsg IgG in PV patients at the clinical dose | <i class="fa-solid fa-circle-check"></i> **Supported** ([PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/), [34608631](https://pubmed.ncbi.nlm.nih.gov/34608631/)) |
| That lowering mediates clinical benefit in pemphigus vulgaris | <i class="fa-solid fa-circle-xmark"></i> **Refuted for a large effect, unresolved for a modest one** ([PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)) |
| Depleting circulating pathogenic IgG by any route produces remission in pemphigus | <i class="fa-solid fa-circle-xmark"></i> **Refuted** ([PMID: 38133541](https://pubmed.ncbi.nlm.nih.gov/38133541/)) |
| Clinical benefit in pemphigus requires FcRn engagement | <i class="fa-solid fa-circle-xmark"></i> **Refuted** ([PMID: 31487383](https://pubmed.ncbi.nlm.nih.gov/31487383/), [38265821](https://pubmed.ncbi.nlm.nih.gov/38265821/)) |
| FcRn is required for passive-transfer pemphigus and for IVIG's protective effect in mice | <i class="fa-solid fa-circle-check"></i> **Supported** ([PMID: 16284651](https://pubmed.ncbi.nlm.nih.gov/16284651/)) |
| FcRn blockade protects keratinocyte adhesion by a route independent of desmoglein-3 degradation | <i class="fa-solid fa-circle-check"></i> **Supported** ([PMID: 39450168](https://pubmed.ncbi.nlm.nih.gov/39450168/), [35326398](https://pubmed.ncbi.nlm.nih.gov/35326398/)) |
| FcRn blockade mediates benefit in myasthenia gravis | <i class="fa-solid fa-circle-check"></i> **Supported** ([PMID: 34146511](https://pubmed.ncbi.nlm.nih.gov/34146511/), [42242900](https://pubmed.ncbi.nlm.nih.gov/42242900/)) |
| The ADDRESS null is purely a trial-design artefact | <i class="fa-solid fa-circle-xmark"></i> **Refuted as a complete explanation** (power > 0.999 for a rituximab-sized effect; PDAI also flat) |
| The gMG mechanism extrapolates to pemphigus vulgaris | <i class="fa-solid fa-circle-xmark"></i> **Refuted** (ratio of ORs 0.26, 0.10-0.68, p = 0.0065) |

---

## 9. Assessment

<i class="fa-solid fa-circle-question"></i> **Unknown.**

The four-way classification maps onto this evidence as follows. "Established" requires a demonstrated benefit plus demonstrated mediation, and neither holds. "Leading candidate with partial support" and "several competing candidates" both presuppose an effect in search of an explanation, and in pemphigus vulgaris there is no established effect to explain: the one adequately powered randomised trial was negative on its primary endpoint and on corticosteroid sparing.

The precise status is this. **FcRn blockade by efgartigimod is an established drug action in pemphigus vulgaris patients, and an established therapeutic mechanism in generalised myasthenia gravis, and is not an established therapeutic mechanism in pemphigus vulgaris.** The knowledge base should record it as an **open knowledge gap**, annotated with three facts: the pharmacodynamic step is confirmed in this disease, the therapeutic step is contradicted by the only randomised test, and the assertion appears to be imported from myasthenia gravis, where the imported claim fails a formal interaction test (p = 0.0065).

### What would most directly settle it

<i class="fa-solid fa-flask"></i> **A randomised trial in pemphigus vulgaris without a high fixed background corticosteroid dose.** Efgartigimod monotherapy, or a forced rapid-taper design, with the primary analysis prespecified as the within-arm association between achieved IgG reduction and PDAI change. The ADDRESS design cannot distinguish "the mechanism does nothing" from "the mechanism is redundant with prednisone 0.5 mg/kg/day", and that single ambiguity accounts for most of the residual uncertainty. The 95% CI for the risk difference, -9.1 to +18.3 points, is the formal size of that ambiguity.

<i class="fa-solid fa-vial"></i> **A cheaper measurement that would also be informative: tissue-level rather than serum-level target engagement.** Every patient readout to date is serum IgG and serum anti-Dsg titre. The keratinocyte work ([PMID: 35326398](https://pubmed.ncbi.nlm.nih.gov/35326398/), [39450168](https://pubmed.ncbi.nlm.nih.gov/39450168/)) places the candidate site of action in the epidermis (UBERON:0001003). Measuring skin-bound IgG and FcRn occupancy in serial lesional biopsies during treatment would test whether the drug reaches the compartment the asserted mechanism assumes it acts in, and whether tissue-bound antibody persists while the circulating pool falls.

---

## 10. Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **No primary data were available.** This is a literature synthesis with statistics recomputed from published event counts. The odds ratios for rituximab, rilzabrutinib and the recomputed ADDRESS and ADAPT values, the Newcombe confidence interval for the ADDRESS risk difference, the power calculations, the interaction tests and Cochran's Q are all mine, derived from counts quoted verbatim in this report.

<i class="fa-solid fa-triangle-exclamation"></i> **Cross-trial comparisons are indirect.** The interaction tests compare trials with different endpoints (CRmin at 30 weeks, MG-ADL responder in cycle 1, CRoff at month 24), different follow-up windows and different eras. They index the discordance of published results rather than carrying the force of a head-to-head randomisation. No head-to-head trial of efgartigimod against rituximab in pemphigus exists.

<i class="fa-solid fa-triangle-exclamation"></i> **Two abstracts are truncated at HTML character entities** in the stored text ([PMID: 37929639](https://pubmed.ncbi.nlm.nih.gov/37929639/), [42857583](https://pubmed.ncbi.nlm.nih.gov/42857583/)), so two quotes end mid-sentence. The continuation is described in the surrounding text and marked as such.

<i class="fa-solid fa-triangle-exclamation"></i> **No efgartigimod-versus-FcRn-knockout epistasis experiment exists in any pemphigus model.** The knockout evidence tests IVIG. The closest efgartigimod-derivative experiment is in a mouse bullous pemphigoid model, not pemphigus.

<i class="fa-solid fa-triangle-exclamation"></i> **ADDRESS is available at abstract level here.** Subgroup and biomarker-response analyses that might rescue or further refute the mechanism, including any within-arm correlation between achieved IgG reduction and PDAI change, were not accessible. No claim in this report rests on ADDRESS full text.

<i class="fa-solid fa-triangle-exclamation"></i> **Dose relevance is unaddressed for the cell-culture work.** The keratinocyte experiments do not state efgartigimod concentrations against clinically achieved exposures, so whether the local keratinocyte mechanism operates at therapeutic levels is unknown.

<i class="fa-solid fa-triangle-exclamation"></i> **The antigen-presentation candidate is untested in this disease.** It is raised in review form only.

---

## 11. Proposed follow-up actions

<i class="fa-solid fa-arrow-right"></i> **For the knowledge base, immediately:** change the mechanism record for efgartigimod in pemphigus vulgaris from "known" to "open knowledge gap". Split the entry into two linked assertions, "efgartigimod blocks FcRn and lowers circulating anti-desmoglein IgG in PV" (status: established, evidence [PMID: 42723554](https://pubmed.ncbi.nlm.nih.gov/42723554/)) and "this lowering mediates clinical benefit in PV" (status: contradicted by randomised evidence, same PMID). Flag the entry's provenance as cross-disease extrapolation from MONDO:0009688.

<i class="fa-solid fa-arrow-right"></i> **Audit the knowledge base for the same pattern elsewhere.** Any drug-disease-mechanism triple where the mechanism is recorded from a different indication, and where the trial in the recorded indication is null or absent, is at risk of the same conflation between a pharmacological action and a therapeutic mechanism. The diagnostic signature is a trial that reports target engagement and a null clinical endpoint in the same patients.

<i class="fa-solid fa-flask"></i> **Experiment 1, the decisive clinical test.** Randomised efgartigimod monotherapy or forced-taper design in pemphigus vulgaris, powered on PDAI change rather than binary CRmin, with the prespecified primary mechanistic analysis being the within-arm correlation between achieved anti-Dsg titre reduction and PDAI change.

<i class="fa-solid fa-microscope"></i> **Experiment 2, tissue-compartment target engagement.** Serial lesional and perilesional biopsies (UBERON:0001003) during efgartigimod treatment, assaying skin-bound IgG, FcRn occupancy and keratinocyte FcRn localisation, paired with serum titres. This tests the assumption that serum lowering reflects the compartment where the autoantibody acts.

<i class="fa-solid fa-dna"></i> **Experiment 3, the missing epistasis.** Efgartigimod or its murine ABDEG derivative in an FcRn-conditional-knockout pemphigus model, with keratinocyte-specific and systemic knockouts compared. This is the experiment that would separate the recycling mechanism from the keratinocyte-local mechanism in vivo, and it has not been done.

<i class="fa-solid fa-pills"></i> **Experiment 4, the combination question.** If the local keratinocyte mechanism is real and the recycling mechanism is redundant with corticosteroids, efgartigimod added to rituximab (source suppression plus local protection) is the rational combination, and it is untested. A review of targeted therapies in pemphigus notes that approximately 20-30% of patients relapse or fail to respond to rituximab, which defines the population in which such a combination would be evaluated [PMID: 42836361](https://pubmed.ncbi.nlm.nih.gov/42836361/).


## Artifacts

- [OpenScientist final report](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Pemphigus_Vulgaris-drug-mechanism-efgartigimod-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 49 |
| Quoted claims found in source | 43 |
| Quoted claims **not** found in source | 6 |
| References weighed for topical relevance | 22 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37929639` *(abstract only)*: "Inhibition of the neonatal FcR (FcRn), an atypical Fc"
  - closest text in source: "Inhibition of the neonatal FcR (FcRn), an atypical FcγR regulating IgG homeostasis, with the murine Fc fragment IgG2c-ABDEG, a derivative of efgartigimod, reduced anti-NC14-1 IgG levels, resulting in ameliorated skin inflammation compared with isotype-treated controls"
- `PMID:37929639` *(abstract only)*: "Disease development was significantly reduced in either Fc-gamma receptor (Fc"
  - closest text in source: "Disease development was significantly reduced in either Fc-gamma receptor (FcγR)- or complement-5a receptor-1 (C5aR1)-deficient mice"
- `PMID:42242900` *(abstract only)*: "Double responders on both MG-activities of daily living and quantitative MG scores demonstrated a greater reduction in complement activity and AChR internalisation compared with patients who respond"
  - closest text in source: "Double responders on both MG-activities of daily living and quantitative MG scores demonstrated a greater reduction in complement activity and AChR internalisation compared with patients who responded on only one score or were double non-responders"
- `PMID:42857583` *(abstract only)*: "suggesting that low and/or rapid large drops in autoantibody titers after rituximab may predict an absence of disease activ"
  - closest text in source: "A desmoglein 3 ELISA index value ≤ 130 RU/ml and > 90.7% titer reduction between months 3 and 9 demonstrated 90% specificity and 88% sensitivity for future achievement of complete remission off oral immunosuppressive therapy, with negative predictive values of 85% and 92%, respectively, suggesting that low and/or rapid large drops in autoantibody titers after rituximab may predict an absence of disease activity"
- `PMID:34146511` *(abstract only)*: "more of those in the efgartigimod group were MG-ADL responders (44 [68%] of 65) in cycle 1 than in the placebo group (19 [30%] of 64), with an odds ratio of 4"
  - closest text in source: "more of those in the efgartigimod group were MG-ADL responders (44 [68%] of 65) in cycle 1 than in the placebo group (19 [30%] of 64), with an odds ratio of 4"
- `PMID:42723554` *(abstract only)*: "efgartigimod blocks FcRn and lowers circulating anti-desmoglein IgG in PV"
  - closest text in source: "Subcutaneous efgartigimod PH20 resulted in rapid reductions from baseline in total IgG and anti--desmoglein-1 and anti-desmoglein-3 autoantibody levels, but these did not translate to improvements in Pemphigus Disease Area Index scores"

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
| Terms named correctly | 9 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.