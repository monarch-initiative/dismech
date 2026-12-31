---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T01:38:49.005072'
end_time: '2026-12-05T02:15:28.541171'
duration_seconds: 2199.54
template_file: templates/lead_cardiovascular_aop_evidence.md
template_sha: "77658b300d45e2d0e065e36c63950e82c5de9ec6"
provider_config:
  timeout: 7200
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
provider_job_id: 1e8ac015-d0fb-4b89-bfd1-e28dde6c942c
provider_job_url: https://www.openscientist.io/job/1e8ac015-d0fb-4b89-bfd1-e28dde6c942c
run_metadata:
  job_id: 1e8ac015-d0fb-4b89-bfd1-e28dde6c942c
citation_count: 42
reference_validation:
  total_references: 46
  verified: 46
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 5
  relevance_assessed: 46
  on_topic: 22
  off_topic: 1
  off_topic_references:
  - PMID:181901
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 0
  verified: 0
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Lead and the Cardiovascular System — Evidence for a Proposed AOP

## The task

Find and report the primary literature that supports or refutes each step of the
pathway below, one step at a time. **An unevidenced step is a finding; report it as
one.** Do not fill a gap with a plausible-looking citation.

## The proposed pathway

Exposure side (lead-specific, upstream of the mechanism): exposure to lead by ingestion
or inhalation → absorption → systemic distribution → **blood lead**.

Mechanism side, the AOP under test, referred to below as **the proposed pathway**:

| | Event |
|---|---|
| MIE | Formation of metal–protein inclusion complexes in proximal tubule epithelium |
| KE | Proximal tubule epithelial cell injury and dysfunction |
| KE | Tubulointerstitial inflammation, fibrosis and nephron loss |
| KE | Decreased glomerular filtration rate |
| AO | Hypertension |

It is a proposal and may be refuted. The MIE is its weakest point: it rests on one
review sentence describing lead "accumulation in proximal renal tubular lining cells in
the form of morphologically discernible inclusion bodies which are lead-protein
complexes," and it is not clear whether that is the event that *initiates* tubular
injury or a histological marker accompanying it.

## Two starting points

- **Navas-Acien A, et al. Environ Health Perspect 2007;115(3):472–482. PMID:17431501.**
  Systematic review to August 2006, graded against the 2004 Surgeon General criteria:
  **sufficient** to infer causality for hypertension, **suggestive but not sufficient**
  for clinical cardiovascular end points and for heart rate variability. Associations
  occur below 5 µg/dL and no lower threshold is established. Its proposed mediators are
  blood pressure and impaired renal function; it does not discuss Na+/K+-ATPase or
  cardiac calcium handling anywhere.
- **Teeguarden JG, et al. Environ Sci Technol 2016;50(9):4579–4586. PMID:26759916.**
  Absorption and distribution describe lead moving through the body rather than a
  biological process being perturbed, so the mechanism starts downstream of them. Blood
  lead is the practical measure of what the mechanism responds to.

**Do not cite AOP-Wiki, an AOP number or a Key Event number as evidence.** They name
hypotheses.

---

## Questions

**1. The exposure-to-outcome association.** Whether lead has a cardiovascular effect is
settled; which effect, at what grain, at what exposure, and on whose primary data is
not. Update the 2007 grading against post-2006 literature. Report subclinical and
physiological endpoints in their own right (blood pressure as a continuous measure, QT
and QRS, heart rate variability, arterial stiffness, left ventricular mass, endothelial
function), not only diagnosed disease or mortality. **Source each grading back to its
primary studies** — a review's grading is not a citation for an edge. Report whether
exposure was assigned per individual or per group, the metric (blood, bone, urine,
environmental medium), the concentration range, and the route where identifiable. Report
any evidence of reversal after exposure reduction, and any null or critical study.

Follow up one specific finding: the review reports that tibia lead was associated with
intraventricular conduction defects and increased QT duration in subjects under 65
(Cheng et al. 1998), with blood lead showing no such association. Retrieve the primary
study and any replication.

**2. Each event of the proposed pathway.** For each, what is measured, in what system,
at what lead concentration. State whether the step has been demonstrated **under lead
exposure specifically** or is general renal pathophysiology assumed to apply. For the
MIE, resolve whether it initiates injury or marks it, report the primary work on what
the complexes contain, and say whether a better-characterised molecular initiating event
exists for lead in the proximal tubule. If no defensible MIE can be sourced, say so.
Also report whether other nephrotoxic metals produce the same event — if cadmium and
mercury do not, it is probably lead histology rather than a general event.

The three curated edges cite PMID:2650022, PMID:9300927 and PMID:8475950, all reviews.
Identify the primary studies behind each claim.

**3. Concordance between adjacent events.** For each pair: dose concordance, temporal
order, essentiality (does blocking, chelating or removing exposure prevent the
downstream event), and any quantitative response-response relationship. Report absences
explicitly.

One pair may already be quantitative in humans: the review reports an inverse
association between estimated GFR and blood lead below 5 µg/dL (Ekong et al. 2006,
Muntner et al. 2005). Retrieve those studies.

**4. Is the renal route the right one to propose?** Three candidates:

- **Renal** — the proposed pathway. Named as a mediator by the review; three cited edges,
  all from reviews.
- **Vascular** — oxidative stress, nitric oxide and soluble guanylate cyclase
  down-regulation, renin-angiotensin → vascular tone and peripheral resistance →
  hypertension. Emphasised in the review's mechanism section.
- **Direct cardiac** — Na+/K+-ATPase inhibition → intracellular Na+ → impaired Na+/Ca2+
  exchange → calcium overload → contractile failure. Absent from the review's mechanism
  discussion, but the only route predicting the QT/QRS finding above. Lead's inhibition
  of this pump is established in erythrocyte and brain preparations; report whether it is
  demonstrated in cardiomyocytes at environmentally relevant blood lead, with
  concentrations.

Add any route the literature supports that is not listed. Then answer directly: which is
best supported, and should the proposed pathway stay the renal one? If the vascular route
is better supported, set out its events at the same level of detail.

**5. Exposure to internal dose.** What quantifies the relationship between lead in each
medium and blood lead (slopes, with age dependence)? What governs fractional absorption?
What is the primary basis for ~90% of body lead being in bone, its half-life, and when it
re-enters blood? Is blood lead or renal cortical lead the concentration the mechanism
responds to, and has any study measured both? Has a concentration sufficient to produce
the MIE been established?

---

## Deliverable

A table, one row per step above plus the exposure-to-outcome association:

| Step | Evidence class | Best citation | What it shows | What is missing |

Evidence class: human with individually measured exposure; human with dose-response;
human with group-level exposure assignment; human case report or small series;
exposure-reduction or intervention; human clinical or ex vivo; human cell; animal in
vivo; animal or heterologous in vitro; inferred from another stressor at the same target;
no evidence located.

Then one short section: **what the figure should say** — which route, which outcome at
which grain, which steps can be drawn as evidenced and which as hypothesised.

## Evidence rules

- Every claim carries a PMID or DOI and a short verbatim quote containing it. Do not
  paraphrase a quote. Do not invent an identifier.
- Cite the primary work. A review citation where a primary study exists is a defect —
  replacing review citations with primary ones is part of the point of this run.
- Give species, system and exposure concentration with units for every experimental
  claim.
- Where sources disagree, report the disagreement and which study is larger, more recent
  or better controlled. Do not resolve it silently.
- Distinguish an association from a demonstrated mechanism, and a marker of a process
  from the process itself. Several events above are at risk of being markers.
- Do not treat the proposed pathway as established. Refuting it is a valid outcome.


## Output

# Lead and the cardiovascular system: evidence for a proposed AOP

## Summary

The proposed renal pathway fails on its own primary literature and should not be drawn as the mechanism linking lead to hypertension. Its molecular initiating event, the formation of metal-protein inclusion complexes in proximal tubule epithelium, traces to one sentence in a 1989 review ([PMID: 2650022](https://pubmed.ncbi.nlm.nih.gov/2650022/)). The primary work behind that sentence, Moore and Goyer 1974 ([PMID: 4364645](https://pubmed.ncbi.nlm.nih.gov/4364645/)), characterises the complexes and concludes that they "function as an intracellular depot of nondiffusible lead". A second group reaches the same reading: the inclusion "probably protects sensitive subcellular systems, such as the heme pathway, from lead toxicity" ([PMID: 3327431](https://pubmed.ncbi.nlm.nih.gov/3327431/)). The one experiment that blocks the event fails the essentiality test. In rats on 0.5% lead acetate in drinking water for 24 weeks, CaNa2EDTA abolished the inclusion bodies but "does not significantly influence the progression of lead induced nephropathy" ([PMID: 102714](https://pubmed.ncbi.nlm.nih.gov/102714/)). Cadmium and mercury, the two other classic nephrotoxic metals, do not form these bodies; they use metallothionein ([PMID: 8793195](https://pubmed.ncbi.nlm.nih.gov/8793195/), [PMID: 6314607](https://pubmed.ncbi.nlm.nih.gov/6314607/)). This is lead histology, not a general key event. No defensible molecular initiating event for lead in the proximal tubule can be sourced.

Two further edges of the proposed pathway fail explicit tests. The proximal tubule key event is demonstrated in humans and does not progress: 134 children re-examined 8 to 13 years after chelation for severe lead poisoning showed 70% aminoaciduria and a partial Fanconi syndrome, with "no evidence of hypertension or reduced kidney function as assessed by serum creatinine (Cr) concentrations" ([PMID: 9630041](https://pubmed.ncbi.nlm.nih.gov/9630041/)). The blood lead to GFR edge, the only pair with a quantitative human response-response relationship, is confounded in direction: regression models explain 68% of the variance in blood lead clearance and ">98% of explained variance [is] attributed to CsCr" ([PMID: 30983525](https://pubmed.ncbi.nlm.nih.gov/30983525/)), so falling GFR mechanically raises blood lead.

The vascular route should replace it. Four chemically distinct interventions reverse lead-induced hypertension in rats, one of them with withdrawal re-induction, and a human coronary endothelial cell experiment at 1 ppm lead acetate shows the endothelial nitric oxide synthase effect "points to a direct as opposed to an indirect (eg, HTN-mediated) effect of lead on NO metabolism" ([PMID: 11230275](https://pubmed.ncbi.nlm.nih.gov/11230275/)). The direct cardiac route has downstream evidence (human iPSC cardiomyocyte calcium transients at 0.5 and 5 µM lead) but no cardiomyocyte Na+/K+-ATPase experiment was located at any concentration, so its first step does not exist in the literature. Two endpoints in the same cohort, QT/QRS and pulse pressure, show cumulative tibia lead associated and current blood lead null, which means blood lead is the wrong exposure anchor for the endpoints that respond. The honest weak point of the vascular route is dose, not logic: its mechanistic steps are rat and cell work at 0.01% to 100 ppm lead acetate, while the human association sits at 1 to 5 µg/dL blood lead.

## Key findings

### <i class="fa-solid fa-circle-xmark"></i> The molecular initiating event is a sequestration depot, and its primary authors say so

Moore and Goyer 1974 isolated lead-induced inclusion bodies from rat renal tubular cells by differential centrifugation ([PMID: 4364645](https://pubmed.ncbi.nlm.nih.gov/4364645/)). The composition is quantified: "They contain about 40-50 mug of lead/mg protein, but only about 10% of this is tightly bound." Calcium, iron, zinc, copper and cadmium are also present. The protein runs as a single band on acrylamide gel in 6 M urea, molecular weight 27,500, rich in glutamic and aspartic acids, glycine and cystine. The authors' functional interpretation is explicit: "It is suggested that the inclusion bodies function as an intracellular depot of nondiffusible lead."

No injury endpoint is measured as a consequence of complex formation in that paper. Oskarsson and Fowler 1987 reach the same reading from a different direction ([PMID: 3327431](https://pubmed.ncbi.nlm.nih.gov/3327431/)): "The intracellular binding of lead within intranuclear inclusion bodies in the proximal tubule cells and to high-affinity cytosolic lead-binding proteins probably protects sensitive subcellular systems, such as the heme pathway, from lead toxicity." They also report that "Chronic low-level lead exposure in rats results in relatively small effects on renal heme biosynthetic pathway enzymes." Two independent primary groups assign the complex a sequestering function. The direction of effect proposed for the MIE is the opposite of what the primary literature reports.

The better-characterised lead target in this cell type is the set of high-affinity cytosolic lead-binding proteins named in the same sentence. No study was located that links occupancy of those proteins to a quantified tubular injury endpoint, so they cannot be substituted as a replacement MIE either. The answer to "is there a better-characterised molecular initiating event for lead in the proximal tubule" is no.

### <i class="fa-solid fa-circle-xmark"></i> Removing the inclusion bodies does not stop the nephropathy

Goyer, Cherian and Delaquerriere-Richardson 1978 gave rats 0.5% lead acetate in drinking water for 24 weeks, with or without repeated CaNa2EDTA ([PMID: 102714](https://pubmed.ncbi.nlm.nih.gov/102714/)). Kidney lead fell significantly with EDTA (p < 0.05). The histology is unambiguous on both halves of the test. The event was abolished: "Nuclei of renal tubular cells of lead exposed rats had inclusion bodies, but these were not present in lead exposed, EDTA treated rats." The downstream event was not: "repeated treatment of rats with EDTA during continuous exposure to lead reduces renal lead concentration but does not significantly influence the progression of lead induced nephropathy." The nephropathy itself is described in the same animals as "an early interstitial nephropathy characterized by peritubular fibrosis and variation in size of tubular cells", which is the third event of the proposed pathway.

This is the only direct block-the-MIE experiment located in any species, and it is negative. Under AOP essentiality rules, that is sufficient to reject the inclusion complex as the initiating event for tubular injury. The result also resolves the initiator-versus-marker question the task flagged: the complex is a marker of lead presence in the cell and the injury proceeds without it.

{{figure:plot_4.png|caption=Essentiality ledger. Every experiment located that blocks, chelates or removes something and then asks whether the downstream event is prevented, grouped by route. The renal route's single test at the molecular initiating event is negative (Goyer 1978): the inclusion bodies go, the nephropathy continues. The vascular route carries four positive reversal experiments plus a human endothelial cell experiment. No block or removal experiment was located for the direct cardiac route.}}

### <i class="fa-solid fa-circle-xmark"></i> The event is lead histology, not a general nephrotoxic-metal event

Boulahdour and Berry 1996 reviewed the primary ultrastructural and microanalytical series ([PMID: 8793195](https://pubmed.ncbi.nlm.nih.gov/8793195/)): "Abnormal intranuclear dense bodies are observed in several varieties of cells after intoxication by four varieties of metals: lead, bismuth, beryllium and neptumium." Cadmium and mercury are absent from that list. Even the other inclusion-forming metal makes a structurally different body: "The ultrastructure of the dense bodies produced by bismuth are clearly distinct from beryllium, neptunium or lead inclusions." The primary bismuth work is Ghadially and Young 1976 ([PMID: 181901](https://pubmed.ncbi.nlm.nih.gov/181901/)), rabbit kidney tubules, parenteral bismuth subnitrate, bismuth confirmed in the inclusions by electron-probe analysis.

Cherian and Nordberg 1983 separate the two cellular routes ([PMID: 6314607](https://pubmed.ncbi.nlm.nih.gov/6314607/)): "morphologically distinct intranuclear inclusion bodies are formed in the kidneys of experimental animals and in humans on continuous exposure to lead or bismuth salts", whereas metallothionein "synthesis is induced by both essential (Zn2+ and Cu2+) and non-essential (Cd2+ and Hg2+) metals." Cadmium and mercury damage the proximal tubule without forming these inclusions, so the inclusion is not necessary for metal-induced proximal tubule injury. The same distinction appears in the source review itself ([PMID: 2650022](https://pubmed.ncbi.nlm.nih.gov/2650022/)): "Cadmium accumulates in renal tubular lining cells bound to metallothionein, a small protein containing 30% cystine." The task's own test applies: cadmium and mercury do not produce this event, so it is lead histology rather than a general key event.

### <i class="fa-solid fa-circle-xmark"></i> Four of the five pathway events trace to one 1989 review paragraph

The three curated edges cite [PMID: 2650022](https://pubmed.ncbi.nlm.nih.gov/2650022/) (Goyer 1989, *Mechanisms of lead and cadmium nephrotoxicity*), [PMID: 9300927](https://pubmed.ncbi.nlm.nih.gov/9300927/) (Loghman-Adham 1997, *Renal effects of environmental and occupational lead exposure*) and [PMID: 8475950](https://pubmed.ncbi.nlm.nih.gov/8475950/) (Batuman 1993, *Lead nephropathy, gout, and hypertension*). All three are reviews. None contains primary data.

Goyer 1989 is the verbatim source of the MIE wording: "Exposure to lead results in accumulation in proximal renal tubular lining cells in the form of morphologically discernible inclusion bodies which are lead-protein complexes." The same review supplies the whole downstream chain in two further sentences: "Acute nephrotoxicity consists of proximal tubular dysfunction and can be reversed by treatment with chelating agents. Chronic lead nephrotoxicity consists of interstitial fibrosis and progressive nephron loss, azotaemia and renal failure." The terminal edge is hedged in its own source: "Potential complications of lead nephropathy include gout and hypertension." A pathway whose adverse outcome is stated as a possibility in the only citation offered for it is a hypothesis, not a graded edge.

The primary studies behind those sentences exist and are different bodies of work: Moore and Goyer 1974 for the complexes, the paediatric lead Fanconi syndrome literature for acute reversible tubular dysfunction, and the Wedeen renal biopsy series for chronic interstitial fibrosis. They have never been assembled into one dose-concordant sequence in one system.

Loghman-Adham 1997 reports the temporal-order failure against its own thesis ([PMID: 9300927](https://pubmed.ncbi.nlm.nih.gov/9300927/)): "A high incidence of nephropathy was reported during the early part of this century from Queensland, Australia, in persons with a history of childhood lead poisoning. No such sequela has been found in studies of three cohorts of lead-poisoned children from the United States." It also flags the marker problem directly: "The relationship between renal dysfunction detected by these sensitive tests and the future development of chronic renal disease remains uncertain." Three independent US cohorts fail the temporal-order test that Queensland is cited to pass.

### <i class="fa-solid fa-circle-check"></i> The tubular key event is real in humans and does not progress

Loghman-Adham 1998 re-examined 134 children and young adults 8 to 13 years after chelation therapy for severe childhood lead poisoning, with 19 healthy age-matched controls ([PMID: 9630041](https://pubmed.ncbi.nlm.nih.gov/9630041/)). "Urinary alpha-amino nitrogen (Uaan) concentrations were significantly increased compared with 19 healthy age-matched controls. Ninety-four children (70%) had aminoaciduria (Uaan/Cr >0.23)." "Thirty-two children (24%) had glycosuria (>125 mg/24 h). Fractional excretion of phosphate was normal in all children." The conclusion: "We conclude that a partial Fanconi syndrome can persist up to 13 years after childhood lead poisoning."

In the same subjects, the two events the pathway places downstream are absent: "There was no evidence of hypertension or reduced kidney function as assessed by serum creatinine (Cr) concentrations." A partial Fanconi syndrome persisting 13 years without a measurable fall in renal function or a rise in blood pressure is a direct negative test of the KE1-to-KE3 and KE1-to-AO links on temporal order, in the species of interest, at the highest exposures that occur outside occupational settings. The caveat is that serum creatinine is an insensitive measure of GFR and the subjects were young, so a later divergence is not excluded. Those are the grounds on which this finding could be overturned, and they are testable.

### <i class="fa-solid fa-scale-balanced"></i> The fibrosis key event is Wedeen, and the lesion it shows is immune

Wedeen, Malik and Batuman 1979 is the primary human histology behind the Batuman 1993 review claim ([PMID: 760684](https://pubmed.ncbi.nlm.nih.gov/760684/)). "Reduced glomerular filtration rates (GFR less than 90 ml/min/1.73 sq m) were found in 21 of 57 lead workers in whom excessive body lead burdens had been shown by the urinary excretion of more than 1,000 microgram of lead per day during an edetate disodium calcium lead-mobilization test. In 12 patients, renal biopsies confirmed the diagnosis of occupational lead nephropathy and further excluded other possible causes of kidney disease."

The mechanism the biopsies suggest is immunological: "Glomerular and tubular immunoglobulin deposition in seven of eight biopsy specimens examined by immunofluorescent microscopy raises the possibility that an autoimmune response may contribute to the interstitial nephritis of occupational lead nephropathy." The same series provides an intervention result: "The GFR increased 20% or more in four of eight patients treated with 1 g of edetate disodium calcium three times weekly for from six to 50 months, further confirming the diagnosis of lead nephropathy and indicating a favorable response to prolonged chelation therapy." The earlier series, Wedeen 1975 ([PMID: 1200035](https://pubmed.ncbi.nlm.nih.gov/1200035/)), reports that "chelation therapy increased the glomerular filtration rate, p-aminohippurate (PAH) extraction, the maximal PAH secretion rate (TmPAH) and improved proximal tubule ultrastructure, despite decreased renal plasma flow", with "Proximal tubule abnormalities were seen in each of the three patients who underwent biopsy."

Van de Vyver 1988 quantified how often an occupational-level burden appears in end-stage renal disease ([PMID: 3129611](https://pubmed.ncbi.nlm.nih.gov/3129611/)): "We found that in 5% of the hemodialysis population studied, bone lead concentrations approximated levels found in active lead workers", with transiliac bone lead tracking the EDTA mobilisation test closely (r = 0.87 and 0.83).

Two problems remain. The lesion points to immunoglobulin deposition rather than to inclusion-body-initiated injury. The exposure is occupational and extreme (chelatable lead above 1,000 µg/day), far above the 1 to 5 µg/dL blood lead range at which the hypertension association is reported, so there is no dose concordance between where this key event is demonstrated and where the adverse outcome is claimed. The series is small (12 biopsies, 8 treated) and uncontrolled.

### <i class="fa-solid fa-scale-balanced"></i> The GFR edge is quantified, and its direction is unresolved

Spector 2011 analysed 3,941 adults in the NHANES 1999-2002 cystatin C subsample, geometric mean blood lead 1.7 µg/dL ([PMID: 21248295](https://pubmed.ncbi.nlm.nih.gov/21248295/)). "After multivariable adjustment, differences [95% confidence interval (CI)] in mean eGFR for a doubling of blood lead were -1.9 (-3.2, -0.7), -1.7 (-3.0, -0.5) and -1.4 (-2.3, -0.5) mL/min/1.73 m(2), using the cystatin C single variable, multivariable and combined creatinine/cystatin C equations". The creatinine-based equations in the same study are null: "The corresponding differences (95% CI) were -0.9 (-1.9, 0.02) and -0.9 (-1.8, 0.01) using the creatinine-based MDRD and CKD-EPI equations, respectively." That internal disagreement matters because creatinine and lead share tubular handling.

Fadrowski 2010 replicated in 769 adolescents aged 12-20 from NHANES III ([PMID: 20065202](https://pubmed.ncbi.nlm.nih.gov/20065202/)): "Median whole blood lead level was 1.5 microg/dL", with "A doubling of blood lead level was associated with a 2.9 mL/min/1.73 m(2)-lower estimated GFR (95% confidence interval, -0.7 to -5.0 mL/min/1.73 m(2))". The signal appears below 5 µg/dL and in young people with no occupational exposure, which is what Ekong and Muntner were cited for.

Diamond 2019 undermines the direction of the arrow across roughly 7,600 NHANES 2009-2016 subjects ([PMID: 30983525](https://pubmed.ncbi.nlm.nih.gov/30983525/)): "Median CbPb in adults was 0.04 L/day (5th-95th percentile range: 0.01-0.12). Linear regression models explained approximately 68% of variance in CbPb in adults, with >98% of explained variance attributed to CsCr. These results provide an improved quantitative understanding of the possible effects of reverse causality in the interpretation of studies of associations between blood Pb and decrements in GFR." Blood lead is cleared renally, so a falling GFR raises blood lead mechanically. Cross-sectional NHANES cannot separate the two directions, and every study in the preceding paragraph is cross-sectional.

Joo 2022 is the clean negative at median blood lead 1.165 µg/dL in Korean adolescents ([PMID: 34448022](https://pubmed.ncbi.nlm.nih.gov/34448022/)): "there was no association between the blood Pb level and eGFRcr in the adjusted model" and "High blood levels of all three heavy metals were not associated with the risk of hypertension."

{{figure:plot_3.png|caption=Panel A: eGFR change per doubling of blood lead across the primary studies, showing the split between cystatin C equations (significant) and creatinine equations (null) within Spector 2011, and the adolescent replication in Fadrowski 2010. Panel B: the variance decomposition that competes with those estimates, from Diamond 2019, where over 98% of the explained variance in blood lead clearance is attributed to creatinine clearance.}}

### <i class="fa-solid fa-circle-check"></i> The vascular route has four reversal experiments and a human cell experiment

All rat work below is in Sprague-Dawley rats.

Gonick 1997, 0.01% lead acetate for 3 months, established oxidative stress with units ([PMID: 9403571](https://pubmed.ncbi.nlm.nih.gov/9403571/)): "assay of plasma and kidney cortex malondialdehyde by high-pressure liquid chromatography, as a measure of reactive oxygen species, was elevated in lead-treated rats compared with that in control rats (plasma: lead group, 4.74+1.27, versus controls, 2.14+.49 micromol/L, P<.001; kidney cortex: lead group, 28.75+3.46, versus controls, 16.38+2.37 nmol/g wet weight, P<.001)".

Ding, Vaziri and Gonick 1998, 100 ppm lead acetate for 3 months, is the decisive route experiment ([PMID: 9515065](https://pubmed.ncbi.nlm.nih.gov/9515065/)). "Baseline mean blood pressure (MBP) was elevated in lead-treated animals (Pb) compared to that in controls(C), returning toward normal after DMSA (105 +/- 2 mmHg, C, vs 149 +/- 2, Pb, and 124 +/- 1, DMSA, P < 0.001)." Nitric oxide production fell and was restored by chelation: "Measurement of urinary nitrite + nitrate (NOx) by chemiluminescence revealed at baseline a reduced level in Pb, restored to normal by DMSA (6.6 +/- 1.5 nmol/min/100 g BW, C, vs 3.3 +/- 1.7, Pb, P < 0.05, vs 5.8 +/- 2.6, DMSA, P = NS)." Plasma malondialdehyde fell with chelation: "3.6 +/- 0.4 mumol/L, Pb, vs 1.9 +/- 0.2, C, and 1.9 +/- 0.3, DMSA, P < 0.01". The acute rescue is the part the renal pathway cannot explain: "Infusion of Arg caused a fall in MBP in all animals, normalizing the MBP in Pb-treated animals." An L-arginine infusion normalises blood pressure within the timeframe of an infusion. Nephron loss and interstitial fibrosis are structural and irreversible on that timescale, so the pressure in these animals is held up by something still modifiable.

Vaziri, Ding and Ni 1999 removed the chelation confound ([PMID: 10523326](https://pubmed.ncbi.nlm.nih.gov/10523326/)), lead acetate 100 ppm in drinking water for 12 weeks: "Vitamin E supplementation ameliorated hypertension, lowered plasma MDA concentration, and raised urinary NOx excretion while significantly lowering vascular, but not renal, tissue eNOS and iNOS expression." Vitamin E is not a chelator, so the lead stays in the animal while the outcome reverses. The tissue specificity (vascular, not renal) points at the compartment where the mechanism operates.

Vaziri, Ding and Ni 2001 added withdrawal re-induction with tempol 15 mmol/kg/day intraperitoneally for 2 weeks ([PMID: 11454931](https://pubmed.ncbi.nlm.nih.gov/11454931/)): "Administration of tempol ameliorated HTN, increased urinary NO(chi) excretion, and reversed the compensatory up-regulation of NOS isoforms in rats with lead-induced HTN. These abnormalities recurred within 2 wk after discontinuation of tempol." Remove the mediator and the outcome goes; restore the condition and it returns. That is the strongest essentiality design available short of a randomised human trial, and nothing equivalent exists anywhere in the renal arm at the level of a mechanistic event.

Vaziri and Ding 2001 moved the target into human cells ([PMID: 11230275](https://pubmed.ncbi.nlm.nih.gov/11230275/)), cultured human coronary endothelial cells in "medium containing lead acetate, 1 ppm". "Lead-treated cells showed a significant upregulation of endothelial NOS (eNOS) protein abundance (P:<0.002) and a significant increase in the production of NO metabolites (NO(2)(-) +NO(3)(-)=NOx, P:<0.01). Cotreatment with either tempol or lazaroid abrogated the lead-induced upregulation of eNOS protein and NO(x) production." The authors draw the inference that matters for route selection: "This phenomenon points to a direct as opposed to an indirect (eg, HTN-mediated) effect of lead on NO metabolism."

<i class="fa-solid fa-scale-balanced"></i> There is a disagreement inside the vascular work and it should be reported rather than smoothed. Gonick 1997 at 0.01% lead acetate found plasma and urinary nitric oxide and cGMP unchanged, while Ding 1998 at 100 ppm found urinary NOx reduced and restored by DMSA. The later, higher-dose studies and the consistent NOS up-regulation across tissues favour functional nitric oxide deficiency through superoxide-mediated inactivation over reduced synthesis, which also reconciles the cell result (eNOS and NOx both rise under lead in isolated endothelium with no superoxide sink). The exposure gap is real: 1 ppm lead acetate in culture medium is roughly 0.55 mg/L lead, far above the 1 to 5 µg/dL blood lead at which the human association is reported, so the human-cell result establishes direction and not dose.

### <i class="fa-solid fa-circle-question"></i> The direct cardiac route's first step was not located

Lead's inhibition of Na+/K+-ATPase is established in erythrocyte and brain preparations. **No study was located demonstrating lead inhibition of Na+/K+-ATPase in cardiomyocytes at any concentration**, let alone at environmentally relevant blood lead. The task asked specifically whether this is demonstrated in cardiomyocytes with concentrations. The answer is that it is not, in the literature retrieved. That link is inferred from another cell type, which places it in the lowest evidence class.

Downstream of that missing step, the evidence exists. Klinova 2022 used outbred white male rats given lead acetate intraperitoneally three times weekly ([PMID: 35457235](https://pubmed.ncbi.nlm.nih.gov/35457235/)): "Isolated multicellular preparations of the right ventricle myocardium were used to study contractility in isometric and physiological modes of contraction." Lead altered the myosin heavy chain ratio and in vitro motility sliding velocity, and "Exercise under lead intoxication normalized the level of calcium and activity of the angiotensin-converting enzyme in the blood serum, normalized the isoelectric line voltage and T-wave amplitude on the electrocardiogram".

Sala-Hamrick 2026 is the first human-cell demonstration at the calcium node ([PMID: 42926463](https://pubmed.ncbi.nlm.nih.gov/42926463/)): "We exposed 2 iPSC lines, from 1 male and 1 female donor, to Pb (0.5 µM or 5 µM) or control during only the first 8 days of differentiation, prior to functional maturation", and "we found significant Pb-induced changes in calcium (Ca) transients and action potential dynamics that were concentration and cell line specific and persisted well after exposure had ended." 0.5 µM lead is roughly 10 µg/dL, so the concentrations bracket occupational rather than general-population exposure. The persistence after exposure ends is a developmental programming result, which is a different causal shape from the acute pump inhibition the proposed cardiac route describes.

<i class="fa-solid fa-scale-balanced"></i> The human left ventricular mass studies disagree in direction. Kasperczyk 2005, 88 exposed zinc and lead steelworkers vs 55 referents ([PMID: 16457475](https://pubmed.ncbi.nlm.nih.gov/16457475/)): "In the group exposed to lead, EF decreased by 3 %, increased LVDd by 6 %, and raised LVM by 11 % and LVMI by 10 %", with weak correlations (PbB to LVDd R = 0.18, PbB to LVM R = 0.14). Chen 2021, 486 preschool children of whom 310 were from an e-waste area, found the opposite sign ([PMID: 33143894](https://pubmed.ncbi.nlm.nih.gov/33143894/)): "the exposed group showed smaller left ventricle (including interventricular septum, LV posterior wall, and LV mass index) and impaired LV systolic function (including LV fractional shortening and LV ejection fraction) regardless gender." Tepper 2001, 108 battery workers, is null ([PMID: 11439398](https://pubmed.ncbi.nlm.nih.gov/11439398/)): "Both hypertension (defined as currently medicated or systolic > 160 mmHg or diastolic > 95 mmHg) and LVM increased nonsignificantly with increasing lead exposure (P-values > or = 0.17 for hypertension and > or = 0.20 for LVM)." Chen is the largest and most recent but is paediatric and e-waste co-exposed; Kasperczyk is adult and occupational but small with weak correlations; Tepper is null in the same occupational setting as Kasperczyk. The endpoint is not established in either direction.

### <i class="fa-solid fa-circle-check"></i> The metric split replicates: bone lead associated, blood lead null

Cheng 1998 studied 775 men in the Normative Aging Study, mean age 68, with K-x-ray fluorescence tibia and patella lead and graphite furnace atomic absorption blood lead ([PMID: 9732886](https://pubmed.ncbi.nlm.nih.gov/9732886/)). "The mean (SD) values for blood lead, tibia lead, and patella lead were 5.8 (3.4) microg/dl, 22.2 (13.4) microg/g, and 30.8 (19.2) microg/g, respectively." The ECG result: "in men <65 years of age, a 10 microg/g increase in tibia lead was associated with an increase in the QT interval of 5.03 ms (95% confidence interval [CI], 0.83 to 9.22) and with an increase in the QRS interval of 4.83 ms (95% CI, 1.83 to 7.83) in multivariate regression models." For conduction defects: "an elevated bone lead level was found to be positively associated with an increased risk of intraventricular block in men <65 years of age and with an increased risk of atrioventricular (AV) block in men > or = 65 years of age", with "an odds ratio (OR) of 2.23 (95% CI, 1.28 to 3.90)" per 10 µg/g tibia lead. The task asked for replication of this study. None was located for the ECG endpoint itself.

Perlstein 2007 replicated the metric split at a different endpoint in 593 men from the same cohort not on antihypertensive medication ([PMID: 18087585](https://pubmed.ncbi.nlm.nih.gov/18087585/)). "In a cross-sectional analysis of 593 men not treated with antihypertensive medication, tibia lead was positively associated with pulse pressure (p < 0.001)." "Men with tibia lead above the median (19.0 microg/g) had, on average, a 4.2-mmHg (95% confidence interval, 1.9-6.5) higher pulse pressure than men with tibia lead level below the median. In contrast, blood lead level was not associated with pulse pressure." The authors place the mechanism in the vessel wall: "Lead accumulates in the vasculature and is associated with vascular oxidative stress, which can promote functional and structural vascular disease".

Two endpoints, one cohort, the same split. If the endpoints that respond are indexed by cumulative dose, then blood lead is the wrong exposure variable for the mechanism and a single blood measurement will systematically understate the effect. This also weakens the direct cardiac route's claim on the QT/QRS result: a conduction effect driven by cumulative skeletal burden fits slow structural change better than acute pump inhibition, which should track circulating concentration. Both analyses are cross-sectional, male-only and elderly, with no stated multiple-comparison control across ECG intervals in Cheng 1998, and the QT/QRS association is restricted to men under 65.

### <i class="fa-solid fa-arrow-trend-up"></i> Post-2006 update to the 2007 grading

**Blood pressure as a continuous measure.** Nawrot 2002 meta-analysed 58,518 subjects from 19 general-population surveys and 12 occupational studies ([PMID: 11850770](https://pubmed.ncbi.nlm.nih.gov/11850770/)): "a two-fold increase in blood lead concentration was associated with a 1.0 mm Hg rise in the systolic pressure (95% CI +0.5 to +1.4 mm Hg; P < 0.001) and with a 0.6 mm Hg increase in the diastolic pressure (95% CI +0.4 to +0.8 mm Hg; P < 0.001)." The authors' own summary is the honest grain: "On balance, this meta-analysis suggests that there can only be a weak association between BP and blood lead." The 2007 grading of "sufficient" for hypertension stands as a statement about existence, and the effect size is small.

**Clinical endpoints and mortality.** Lanphear 2018 linked 14,289 NHANES-III adults to the National Death Index to 31 December 2011 ([PMID: 29544878](https://pubmed.ncbi.nlm.nih.gov/29544878/)). "The geometric mean concentration of lead in blood was 2·71 μg/dL (geometric SE 1·31)." "During median follow-up of 19·3 years (IQR 17·6-21·0), 4422 people died, 1801 (38%) from cardiovascular disease and 988 (22%) from ischaemic heart disease." An increase from 1.0 to 6.7 µg/dL (10th to 90th percentile) gave an all-cause mortality hazard ratio of 1.37 (95% CI 1.17-1.60), with urinary cadmium measured and adjusted. This moves the 2007 grading for clinical cardiovascular endpoints from "suggestive but not sufficient" toward sufficient: it is prospective, individually measured, large, with 19 years of follow-up and the main competing metal controlled. The exposure contrast lies entirely below 10 µg/dL, confirming no lower threshold. It does not identify a route, because mortality is compatible with all three candidates.

**Chronic kidney disease below 5 µg/dL.** Muntner 2005 pooled NHANES III (n = 16,609) and NHANES 1999-2002 (n = 9,961) ([PMID: 16217007](https://pubmed.ncbi.nlm.nih.gov/16217007/)): "persons in the highest quartile (>or=2.47 microg/dL [>or=0.12 micromol/L]) compared with those in the lowest quartile (<1.06 microg/dL [<0.05 micromol/L]) of blood lead levels were 2.72 (95% CI, 1.47-5.04) and 1.92 (95% CI, 1.02-3.61) times more likely to have chronic kidney disease and peripheral arterial disease, respectively". It is cross-sectional, so the Diamond 2019 objection applies in full. The peripheral arterial disease association of similar magnitude is a vascular outcome sitting outside the renal pathway, which is itself an argument for the vascular route. The same paper documents the exposure decline: "The geometric mean blood lead level declined 41% from 2.76 microg/dL (0.13 micromol/L) in 1988-1994 to 1.64 microg/dL (0.08 micromol/L) in 1999-2002."

**Heart rate variability.** Park 2006, 413 elderly men with bone lead by K-x-ray fluorescence ([PMID: 17107858](https://pubmed.ncbi.nlm.nih.gov/17107858/)), found "Inverse but nonstatistically significant associations of both tibia and patella lead levels with HFnorm" in the whole cohort. The association appeared only after stratification by metabolic syndrome. The main effect is null, so the 2007 grading of "suggestive but not sufficient" for HRV should not be upgraded.

**Endothelial function.** No primary flow-mediated dilation study in lead-exposed humans was located.

### <i class="fa-solid fa-circle-xmark"></i> The critical occupational null

Weaver 2003 studied 803 current and former Korean lead workers plus 135 controls at individually measured blood lead 32.0 (SD 15.0) µg/dL, tibia lead 37.2 (40.4) µg/g and DMSA-chelatable lead 767.8 (862.1) µg/g creatinine ([PMID: 12883015](https://pubmed.ncbi.nlm.nih.gov/12883015/)). "Higher lead measures were associated with worse renal function in 16/42 models. When influential outliers were removed, higher lead measures remained associated with worse renal function in nine models. An additional five associations were in the opposite direction." At blood lead roughly six times the NHANES general-population level, 9 of 42 models showed harm and 5 ran the other way, which is the hyperfiltration pattern. The tubular injury marker is not lead-specific in this cohort: "Higher CdU levels were associated with higher NAG." If the renal pathway were correct, this is the cohort in which it should be unmistakable.

Muntner 2003 inverts the proposed order ([PMID: 12631086](https://pubmed.ncbi.nlm.nih.gov/12631086/)): the graded blood lead association with CKD was present among hypertensives (highest versus lowest quartile OR 2.60, 95% CI 1.52-4.45) and absent among normotensives, "The analogous adjusted odds ratios (95% CI) among normotensives were 1.09 (0.53, 2.22) and 1.09 (0.41, 2.89), respectively." Hypertension behaves as a precondition or effect modifier, not as a consequence of lead-induced GFR loss. The proposed pathway requires the opposite ordering.

### <i class="fa-solid fa-pills"></i> Chelation trials are the strongest essentiality evidence in the renal arm, and they skip every intermediate event

Lin-Tan 2007 ran a 4-year randomised trial in 116 non-diabetic CKD patients (serum creatinine 1.5-3.9 mg/dL) with high-normal body lead burden (>60 and <600 µg) and no occupational lead history ([PMID: 17556414](https://pubmed.ncbi.nlm.nih.gov/17556414/)): "Mean change in the glomerular filtration rate (GFR) in the chelation group was -1.8 +/- 8.8 ml/min/1.73 m(2), as compared with -12.7 +/- 8.4 ml/min/1.73 m(2) in the control group (P <0.0001) at study end." Lin 2006 extended it to low-normal body lead burden (≥20 and <80 µg) with 32 patients randomised ([PMID: 16887418](https://pubmed.ncbi.nlm.nih.gov/16887418/)): "The mean glomerular filtration rate (GFR) change in the chelation group patients was 6.6+/-10.7 mL/min/1.73m(2), compared with -4.6+/-4.3 mL/min/1.73 m2 in control group patients (P <.001) at the end of the intervention period." The earlier trial is Lin 2003 ([PMID: 12540640](https://pubmed.ncbi.nlm.nih.gov/12540640/)), 202 patients observed and 64 randomised.

This satisfies essentiality for the relationship between internal lead dose and GFR, in humans, by randomised allocation, at body lead burdens found in the general population. It does not test any event in the proposed pathway: no inclusion bodies, tubular injury markers or interstitial fibrosis were measured, so it cannot distinguish a renal parenchymal mechanism from a direct vascular or haemodynamic effect of lead on the kidney. All three trials come from one group in Taiwan and have not been independently replicated, and EDTA chelation is itself nephrotoxic in other settings.

### <i class="fa-solid fa-circle-check"></i> Exposure to internal dose is the best-quantified part of the diagram

**Medium to blood lead, individually paired.** Lewin 1999 studied 1,015 children aged 6-71 months at four Superfund sites with household-specific environmental sampling, blood lead 0.5-40.2 µg/dL, soil 18.1-9,980 mg/kg, house dust 5.2-71,000 mg/kg, paint 0-16.5 mg/cm² and tap water 0.3-103 µg/L ([PMID: 10361026](https://pubmed.ncbi.nlm.nih.gov/10361026/)): "we found a slope factor of 0.1388 with a 95% confidence interval of 0.09-0.19 for the dose-response relationship between the natural log of the soil lead level and the natural log of the blood lead level."

**Age dependence and exposure reduction.** von Lindern 2003, Bunker Hill Superfund Site, more than 4,000 paired blood lead and environmental observations ([PMID: 12568769](https://pubmed.ncbi.nlm.nih.gov/12568769/)): "Slope factors derived for the relationship between blood lead, soil and dust concentrations are age-dependent and similar to literature reported values. Repeat measures analysis assessing year to year changes found that the remediation effort (without intervention) had approximately a 7.5 microg/dl effect in reducing a 2-year-old child's mean blood lead level over the course of the last ten years." That is the one demonstrated reversal after exposure reduction located, and it is measured at the internal dose, not at any cardiovascular outcome.

**Fractional absorption.** von Lindern 2016 ([PMID: 26745545](https://pubmed.ncbi.nlm.nih.gov/26745545/)): "Absolute soil and house dust bioavailability averaged 33% (SD ± 4%) and 28% (SD ± 6%), respectively." No primary source was retrieved for the fasting, iron and calcium determinants of fractional absorption.

**The bone compartment.** Rabinowitz 1976 studied five healthy men on constant low-lead diets with an enriched lead-204 tracer and a three-compartment kinetic model ([PMID: 783195](https://pubmed.ncbi.nlm.nih.gov/783195/)): "Pool three resides primarily in the skeleton, contains the vast quantity of body lead, and has a very slow mean life." That is the primary basis for the roughly 90% figure. No numerical skeletal half-life was retrieved from a primary source.

**When bone lead re-enters blood.** Manton 2003 followed 12 women by lead isotope ratios from the second trimester to 8 months postpartum ([PMID: 12854694](https://pubmed.ncbi.nlm.nih.gov/12854694/)): "Bone resorption rather than dietary absorption controls changes in blood lead"; "In lactation, the whole skeleton undergoes resorption and the blood leads of nursing mothers continue to rise, reaching a maximum 6-8 months after delivery." Gulson 2003 quantified the steady-state contribution in 15 migrants to Australia with isotopically distinguishable skeletal lead ([PMID: 12568766](https://pubmed.ncbi.nlm.nih.gov/12568766/)): "the geometric mean skeletal lead contribution to blood lead using the isotopic composition was approximately 33% (range 10-88%) for 14 subjects". Gulson 2004 gives the magnitude of the pregnancy and postpartum rise ([PMID: 15531434](https://pubmed.ncbi.nlm.nih.gov/15531434/)), about 25% in the third trimester and about 65% postpartum from the late-pregnancy minimum, with calcium supplementation delaying rather than preventing the rise.

<i class="fa-solid fa-circle-xmark"></i> **No study was located measuring renal cortical lead and blood lead in the same subjects.** The concentration the putative renal mechanism would respond to has never been determined in humans. **No concentration sufficient to produce the inclusion complexes has been established** at environmentally relevant exposure in any species. The exposure side of the diagram is the best-quantified part of it, and it stops exactly where the biology begins.

Teeguarden 2016, offered as a starting point, contains no lead data ([PMID: 26759916](https://pubmed.ncbi.nlm.nih.gov/26759916/)): "we propose the aggregate exposure pathway (AEP) concept as the natural and complementary companion in the exposure sciences to the adverse outcome pathway (AOP) concept in the toxicological sciences". It names a structure for organising exposure data and is not evidence for any edge here.

{{figure:plot_1.png|caption=Panel A: forest plot of the primary effect estimates retrieved, colour-coded by exposure metric (blood lead versus bone lead), showing the bone-positive and blood-null pattern at the cardiac and vascular endpoints. Panel B: evidence map of the five proposed pathway steps, scored 0 to 3 on the strength of the primary evidence located for each.}}

## Mechanistic model and interpretation

The proposed pathway and the route that should replace it, drawn against the evidence located for each step. Dashed links are the ones where the located experiment is negative or the direction is unresolved.

```dot
digraph routes {
  rankdir=LR;
  node [shape=box, fontsize=10];

  exp [label="Ingestion /\ninhalation"];
  abs [label="Absorption\n33% soil, 28% dust"];
  pbb [label="Blood lead\n1-5 ug/dL"];
  bone [label="Bone lead\n~90% of burden"];

  exp -> abs;
  abs -> pbb [label="slope 0.1388"];
  pbb -> bone;
  bone -> pbb [label="33% of PbB"];

  mie [label="MIE: Pb-protein\ninclusion complexes", color=red];
  ke1 [label="KE1: proximal tubule\ninjury"];
  ke2 [label="KE2: interstitial fibrosis,\nnephron loss"];
  ke3 [label="KE3: decreased GFR"];
  ao [label="AO: hypertension\n+1.0 mmHg systolic", color=green];

  pbb -> mie [style=dashed, label="no threshold"];
  mie -> ke1 [style=dashed, color=red, label="EDTA removes MIE,\nnephropathy continues"];
  ke1 -> ke2 [style=dashed, color=red, label="13 yr, no progression"];
  ke2 -> ke3;
  ke3 -> ao [style=dashed, label="direction unresolved"];
  ke3 -> pbb [style=dashed, label="reverse: >98% of\nclearance variance"];

  v1 [label="V1: superoxide in\nvessel wall"];
  v2 [label="V2: NO inactivation,\nfunctional NO deficit"];
  v3 [label="V3: compensatory\nNOS up-regulation"];
  v4 [label="V4: raised vascular tone,\nperipheral resistance"];

  pbb -> v1;
  bone -> v1 [label="tibia Pb vs pulse\npressure, QT"];
  v1 -> v2;
  v2 -> v3;
  v2 -> v4;
  v4 -> ao;

  c1 [label="Na+/K+-ATPase\ninhibition in cardiomyocytes", color=red];
  c2 [label="Ca overload, altered\naction potential"];
  c3 [label="QT, QRS, conduction\ndefects"];
  pbb -> c1 [style=dashed, label="no study located"];
  c1 -> c2 [style=dashed];
  c2 -> c3;
  bone -> c3 [label="+5.03 ms QT per\n10 ug/g tibia"];
}
```

### The vascular route at the same level of detail

| Event | What is measured | System and concentration | Primary citation |
|---|---|---|---|
| <i class="fa-solid fa-flask"></i> V1: superoxide generation in vessel wall and plasma | Plasma and kidney cortex malondialdehyde by HPLC: plasma 4.74 ± 1.27 vs 2.14 ± 0.49 µmol/L; cortex 28.75 ± 3.46 vs 16.38 ± 2.37 nmol/g wet weight, both P < 0.001 | Sprague-Dawley rat, 0.01% lead acetate, 3 months | [PMID: 9403571](https://pubmed.ncbi.nlm.nih.gov/9403571/) |
| V2: nitric oxide inactivation, functional NO deficit | Urinary NOx by chemiluminescence: 6.6 ± 1.5 (control) vs 3.3 ± 1.7 (Pb) vs 5.8 ± 2.6 (DMSA) nmol/min/100 g BW | Sprague-Dawley rat, 100 ppm lead acetate, 3 months | [PMID: 9515065](https://pubmed.ncbi.nlm.nih.gov/9515065/) |
| V3: compensatory NOS up-regulation, direct at the endothelium | eNOS protein abundance up (P < 0.002), NOx up (P < 0.01), both abrogated by tempol or lazaroid | Cultured human coronary endothelial cells, 1 ppm lead acetate in medium | [PMID: 11230275](https://pubmed.ncbi.nlm.nih.gov/11230275/) |
| V4: raised vascular tone and peripheral resistance | Mean blood pressure 105 ± 2 (control) vs 149 ± 2 (Pb) mmHg; L-arginine infusion normalises MBP | Sprague-Dawley rat, 100 ppm lead acetate, 3 months | [PMID: 9515065](https://pubmed.ncbi.nlm.nih.gov/9515065/) |
| AO: hypertension, reversible and re-inducible | Tempol 15 mmol/kg/day for 2 weeks ameliorates HTN; "These abnormalities recurred within 2 wk after discontinuation of tempol" | Sprague-Dawley rat, 100 ppm lead acetate, 12 weeks | [PMID: 11454931](https://pubmed.ncbi.nlm.nih.gov/11454931/) |

### Route comparison against AOP concordance criteria

| Criterion | Renal (proposed) | Vascular | Direct cardiac |
|---|---|---|---|
| Dose concordance | <i class="fa-solid fa-circle-xmark"></i> KE2 demonstrated at chelatable Pb > 1,000 µg/day, AO claimed at 1-5 µg/dL | <i class="fa-solid fa-triangle-exclamation"></i> mechanism at 0.01% to 1 ppm, not at 1-5 µg/dL | <i class="fa-solid fa-triangle-exclamation"></i> human cells at 0.5-5 µM (≈10-100 µg/dL) |
| Temporal order | <i class="fa-solid fa-circle-xmark"></i> 13 yr of tubular dysfunction, no GFR loss, no hypertension | <i class="fa-solid fa-circle-check"></i> oxidative stress precedes pressure rise in the same animals | <i class="fa-solid fa-circle-question"></i> not tested |
| Essentiality | <i class="fa-solid fa-circle-xmark"></i> MIE removed, nephropathy continues | <i class="fa-solid fa-circle-check"></i> four reversals, one with withdrawal re-induction | <i class="fa-solid fa-circle-xmark"></i> no block or removal experiment located |
| Quantitative response-response | <i class="fa-solid fa-scale-balanced"></i> -1.9 mL/min per doubling, direction confounded | <i class="fa-solid fa-triangle-exclamation"></i> single-dose designs, no gradient | <i class="fa-solid fa-circle-check"></i> +5.03 ms QT per 10 µg/g tibia lead |
| First step sourced to primary work | <i class="fa-solid fa-circle-xmark"></i> MIE is a depot, per its own authors | <i class="fa-solid fa-circle-check"></i> human endothelial cells, direct effect | <i class="fa-solid fa-circle-xmark"></i> no cardiomyocyte Na+/K+-ATPase study |

{{figure:plot_2.png|caption=The renal, vascular and direct cardiac routes scored against five AOP concordance criteria using only the primary studies retrieved. The routes fail on different criteria: the renal route on essentiality and temporal order, the vascular route on dose relevance to human exposure, the cardiac route on the existence of its first step.}}

### Direct answer: which route

The vascular route is best supported and the proposed pathway should not stay the renal one. The decisive asymmetry is essentiality. Four chemically distinct interventions (DMSA, L-arginine, vitamin E, tempol) each reverse lead-induced hypertension, and tempol withdrawal re-induces it. Vitamin E matters most because it is not a chelator: the lead stays in the animal while the outcome reverses, which separates the oxidative mechanism from lead removal. The human coronary endothelial cell experiment removes the main alternative explanation by showing the eNOS effect is direct and not secondary to raised pressure. The renal route has one experiment at its initiating event and it is negative, two edges with explicit negative human tests, and a terminal edge whose direction is reversed by renal clearance of the exposure biomarker itself.

An unlisted route the located literature supports is the slow vascular-structural one implied by the metric split: cumulative skeletal burden, not current circulating lead, tracks pulse pressure and ventricular conduction. That points to arterial wall remodelling over decades rather than to an acute pharmacological action on any pump or transporter. The Perlstein authors say as much in their own abstract.

The renal arm should not be deleted. It should be redrawn as a separate, high-dose occupational branch: cumulative occupational lead to interstitial nephritis with immunoglobulin deposition to reduced GFR, evidenced by Wedeen's biopsies and reversible in part by chelation. That branch has human histology and a randomised intervention at its endpoint. What it does not have is an arrow to population hypertension at 1 to 5 µg/dL.

{{figure:plot_5.png|caption=What the figure should say. Left: the proposed renal pathway drawn against the evidence located for each step, with failed edges dotted and annotated with the experiment that fails them. Right: the vascular route that should replace it, with every edge carrying a primary experiment. Green marks an evidenced step, amber a step evidenced at the wrong dose or grain, red a step refuted or with no evidence located.}}

## Evidence base

### The deliverable table

| Step | Evidence class | Best citation | What it shows | What is missing |
|---|---|---|---|---|
| Exposure medium to blood lead | Human with dose-response | [PMID: 10361026](https://pubmed.ncbi.nlm.nih.gov/10361026/) Lewin 1999, n = 1,015 children | Log-log soil to blood slope 0.1388 (95% CI 0.09-0.19), household-specific sampling | Apportionment between ingestion and inhalation within the same children |
| Absorption, fractional | Human with individually measured exposure | [PMID: 26745545](https://pubmed.ncbi.nlm.nih.gov/26745545/) von Lindern 2016 | Absolute bioavailability 33% ± 4% soil, 28% ± 6% dust | Primary source for fasting, iron and calcium determinants of absorption |
| Distribution to bone | Human with individually measured exposure (stable isotope) | [PMID: 783195](https://pubmed.ncbi.nlm.nih.gov/783195/) Rabinowitz 1976, n = 5 | Three-compartment model; skeletal pool "contains the vast quantity of body lead" with "a very slow mean life" | No numerical skeletal half-life in the primary abstract |
| Bone lead back to blood | Human with individually measured exposure (isotope ratio) | [PMID: 12568766](https://pubmed.ncbi.nlm.nih.gov/12568766/) Gulson 2003, n = 15 | Geometric mean skeletal contribution to blood lead 33% (range 10-88%) | Equivalent quantification outside migration, pregnancy and lactation |
| Association: blood pressure, continuous | Human with dose-response (meta-analysis of primary studies) | [PMID: 11850770](https://pubmed.ncbi.nlm.nih.gov/11850770/) Nawrot 2002, n = 58,518 | +1.0 mm Hg systolic (95% CI 0.5-1.4), +0.6 diastolic (0.4-0.8) per doubling of blood lead | Authors call it weak; no bone lead meta-analysis at comparable scale |
| Association: mortality | Human with individually measured exposure, prospective | [PMID: 29544878](https://pubmed.ncbi.nlm.nih.gov/29544878/) Lanphear 2018, n = 14,289, 19.3 yr | All-cause mortality HR 1.37 (1.17-1.60) for 1.0 to 6.7 µg/dL; geometric mean 2.71 µg/dL | Does not discriminate between routes |
| Association: QT and QRS | Human with dose-response | [PMID: 9732886](https://pubmed.ncbi.nlm.nih.gov/9732886/) Cheng 1998, n = 775 men | +5.03 ms QT (0.83-9.22), +4.83 ms QRS (1.83-7.83) per 10 µg/g tibia lead in men < 65; blood lead null; AV block OR 2.23 (1.28-3.90) | Cross-sectional, male, elderly; no replication of the ECG endpoint located |
| Association: arterial stiffness | Human with individually measured exposure | [PMID: 18087585](https://pubmed.ncbi.nlm.nih.gov/18087585/) Perlstein 2007, n = 593 men | +4.2 mm Hg pulse pressure (1.9-6.5) above 19.0 µg/g tibia lead; "blood lead level was not associated with pulse pressure" | Cross-sectional; no pulse wave velocity measurement |
| Association: heart rate variability | Human with individually measured exposure | [PMID: 17107858](https://pubmed.ncbi.nlm.nih.gov/17107858/) Park 2006, n = 413 | "Inverse but nonstatistically significant associations of both tibia and patella lead levels with HFnorm"; signal only on metabolic syndrome stratification | Main effect null; grading should not be upgraded |
| Association: left ventricular mass | Human with individually measured exposure, conflicting | [PMID: 16457475](https://pubmed.ncbi.nlm.nih.gov/16457475/) Kasperczyk 2005 vs [PMID: 33143894](https://pubmed.ncbi.nlm.nih.gov/33143894/) Chen 2021 vs [PMID: 11439398](https://pubmed.ncbi.nlm.nih.gov/11439398/) Tepper 2001 | LVM +11% in 88 adult steelworkers; smaller LV in 486 children; null in 108 battery workers | Direction unresolved; no study with bone lead and echocardiography together |
| Association: endothelial function | No evidence located | - | - | No primary flow-mediated dilation study in lead-exposed humans retrieved |
| Reversal after exposure reduction | Exposure-reduction or intervention | [PMID: 12568769](https://pubmed.ncbi.nlm.nih.gov/12568769/) von Lindern 2003, > 4,000 paired observations | Remediation reduced 2-year-olds' mean blood lead by about 7.5 µg/dL over ten years | No cardiovascular outcome measured alongside the blood lead fall |
| MIE: Pb-protein inclusion complexes | Animal in vivo with ex vivo biochemistry, refuting | [PMID: 4364645](https://pubmed.ncbi.nlm.nih.gov/4364645/) Moore and Goyer 1974 | 40-50 µg Pb/mg protein, only ~10% tightly bound; 27,500 Da protein; "function as an intracellular depot of nondiffusible lead" | Any injury endpoint caused by complex formation; any threshold concentration; any human measurement |
| MIE essentiality test | Animal in vivo with intervention, negative | [PMID: 102714](https://pubmed.ncbi.nlm.nih.gov/102714/) Goyer 1978, rat, 0.5% lead acetate 24 wk | Inclusions abolished by CaNa2EDTA; "does not significantly influence the progression of lead induced nephropathy" | A positive essentiality test anywhere at the MIE |
| MIE specificity across metals | Animal in vivo, ultrastructural | [PMID: 8793195](https://pubmed.ncbi.nlm.nih.gov/8793195/) Boulahdour 1996; [PMID: 6314607](https://pubmed.ncbi.nlm.nih.gov/6314607/) Cherian 1983 | Inclusions after lead, bismuth, beryllium, neptunium; cadmium and mercury use metallothionein; bismuth inclusions structurally distinct | Nothing; this is a clean negative for generality |
| KE1: proximal tubule injury and dysfunction | Human with individually measured exposure | [PMID: 9630041](https://pubmed.ncbi.nlm.nih.gov/9630041/) Loghman-Adham 1998, n = 134 | 70% aminoaciduria, 24% glycosuria, partial Fanconi syndrome persisting 13 yr; no hypertension, no reduced kidney function | Progression to any downstream event; predictive value explicitly unknown ([PMID: 9300927](https://pubmed.ncbi.nlm.nih.gov/9300927/)) |
| KE2: tubulointerstitial inflammation, fibrosis, nephron loss | Human clinical with biopsy | [PMID: 760684](https://pubmed.ncbi.nlm.nih.gov/760684/) Wedeen 1979, 12 biopsies of 57 workers | Occupational lead nephropathy confirmed histologically at chelatable Pb > 1,000 µg/day; immunoglobulin deposition in 7 of 8 specimens | Dose concordance with the AO; the lesion suggests an immune mechanism, not inclusion-body injury |
| KE3: decreased GFR | Human with dose-response | [PMID: 21248295](https://pubmed.ncbi.nlm.nih.gov/21248295/) Spector 2011, n = 3,941 | -1.9 (-3.2, -0.7) mL/min/1.73 m² per doubling on cystatin C; creatinine equations null at -0.9 (-1.9, 0.02) | Direction: [PMID: 30983525](https://pubmed.ncbi.nlm.nih.gov/30983525/) attributes > 98% of explained blood lead clearance variance to creatinine clearance |
| KE3 essentiality | Exposure-reduction or intervention | [PMID: 17556414](https://pubmed.ncbi.nlm.nih.gov/17556414/) Lin-Tan 2007, randomised, n = 116, 4 yr | GFR change -1.8 ± 8.8 vs -12.7 ± 8.4 mL/min/1.73 m² (P < 0.0001) | No intermediate event measured; one group in Taiwan, unreplicated |
| AO: hypertension | Human with dose-response | [PMID: 11850770](https://pubmed.ncbi.nlm.nih.gov/11850770/) Nawrot 2002, n = 58,518 | +1.0 mm Hg systolic per doubling of blood lead | Null in low-exposure adolescents ([PMID: 34448022](https://pubmed.ncbi.nlm.nih.gov/34448022/)); CKD link absent in normotensives ([PMID: 12631086](https://pubmed.ncbi.nlm.nih.gov/12631086/)) |
| Vascular: oxidative stress and NO deficit | Animal in vivo with intervention | [PMID: 9515065](https://pubmed.ncbi.nlm.nih.gov/9515065/) Ding 1998, rat, 100 ppm 3 mo | MBP 105 ± 2 vs 149 ± 2 vs 124 ± 1 (DMSA) mmHg; L-arginine infusion normalises MBP | Human study measuring lead, an NO index and blood pressure together |
| Vascular: direct endothelial target | Human cell | [PMID: 11230275](https://pubmed.ncbi.nlm.nih.gov/11230275/) Vaziri 2001, human coronary endothelial cells, 1 ppm lead acetate | eNOS up (P < 0.002), NOx up (P < 0.01), abrogated by tempol or lazaroid; "a direct as opposed to an indirect (eg, HTN-mediated) effect" | Concentration ≈ 0.55 mg/L, far above 1-5 µg/dL; no dose-response series |
| Vascular: essentiality with re-induction | Animal in vivo with intervention | [PMID: 11454931](https://pubmed.ncbi.nlm.nih.gov/11454931/) Vaziri 2001, rat, 100 ppm 12 wk | Tempol reverses hypertension; "These abnormalities recurred within 2 wk after discontinuation of tempol" | Human equivalent |
| Vascular: non-chelator reversal | Animal in vivo with intervention | [PMID: 10523326](https://pubmed.ncbi.nlm.nih.gov/10523326/) Vaziri 1999, rat, 100 ppm 12 wk | Vitamin E ameliorates hypertension, lowers MDA, raises urinary NOx, lowers vascular but not renal eNOS and iNOS | Dose-response for vitamin E; no human trial |
| Direct cardiac: Na+/K+-ATPase inhibition in cardiomyocytes | No evidence located | - | - | The entire first step; pump inhibition is sourced only from erythrocyte and brain preparations |
| Direct cardiac: calcium handling | Human cell | [PMID: 42926463](https://pubmed.ncbi.nlm.nih.gov/42926463/) Sala-Hamrick 2026, iPSC cardiomyocytes, 0.5 and 5 µM Pb | "significant Pb-induced changes in calcium (Ca) transients and action potential dynamics that were concentration and cell line specific and persisted well after exposure had ended" | The upstream arrow into this node; environmentally relevant concentrations |
| Direct cardiac: myocardial contractility | Animal in vivo | [PMID: 35457235](https://pubmed.ncbi.nlm.nih.gov/35457235/) Klinova 2022, rat right ventricle | Altered myosin heavy chain ratio and sliding velocity; exercise normalised T-wave amplitude and serum calcium | Blood lead not reported in µg/dL; no pump measurement |
| Renal cortical lead versus blood lead | No evidence located | - | - | No study measured both in the same subjects; the concentration the renal mechanism responds to is undetermined |

### Review citations replaced with primary work

The task required identifying the primary studies behind the three curated edge citations. All three are reviews, and two of the three report evidence against the pathway they are cited to support.

| Curated edge citation | What it is | Primary work behind the claim |
|---|---|---|
| <i class="fa-solid fa-book-open"></i> [PMID: 2650022](https://pubmed.ncbi.nlm.nih.gov/2650022/) Goyer 1989 | Review; verbatim source of the MIE sentence and of the whole downstream chain | [PMID: 4364645](https://pubmed.ncbi.nlm.nih.gov/4364645/) Moore and Goyer 1974 for the complexes; [PMID: 102714](https://pubmed.ncbi.nlm.nih.gov/102714/) for the EDTA removal experiment |
| [PMID: 9300927](https://pubmed.ncbi.nlm.nih.gov/9300927/) Loghman-Adham 1997 | Review; reports three US cohorts with no nephropathy sequela, and that the markers' predictive value is unknown | [PMID: 9630041](https://pubmed.ncbi.nlm.nih.gov/9630041/) Loghman-Adham 1998, the same author's primary cohort of 134 |
| [PMID: 8475950](https://pubmed.ncbi.nlm.nih.gov/8475950/) Batuman 1993 | Review; chronic tubulointerstitial disease and the EDTA mobilisation test | [PMID: 760684](https://pubmed.ncbi.nlm.nih.gov/760684/) Wedeen 1979 and [PMID: 1200035](https://pubmed.ncbi.nlm.nih.gov/1200035/) Wedeen 1975, the biopsy series |

### Disagreements reported rather than resolved

| Question | Study A | Study B | Which is stronger |
|---|---|---|---|
| Does blood lead lower eGFR below 5 µg/dL? | [PMID: 21248295](https://pubmed.ncbi.nlm.nih.gov/21248295/) Spector, n = 3,941, cystatin C significant | [PMID: 34448022](https://pubmed.ncbi.nlm.nih.gov/34448022/) Joo, Korean adolescents, null | Both cross-sectional; the direction question ([PMID: 30983525](https://pubmed.ncbi.nlm.nih.gov/30983525/)) applies to A and not to B's null |
| Does lead reduce nitric oxide production? | [PMID: 9403571](https://pubmed.ncbi.nlm.nih.gov/9403571/) Gonick, NO and cGMP unchanged at 0.01% | [PMID: 9515065](https://pubmed.ncbi.nlm.nih.gov/9515065/) Ding, urinary NOx reduced at 100 ppm, restored by DMSA | B is higher dose and later; the reconciliation is inactivation rather than reduced synthesis |
| Does lead raise left ventricular mass? | [PMID: 16457475](https://pubmed.ncbi.nlm.nih.gov/16457475/) Kasperczyk, n = 88 exposed, LVM +11% | [PMID: 33143894](https://pubmed.ncbi.nlm.nih.gov/33143894/) Chen, n = 486 children, smaller LV | B is larger and more recent but paediatric and co-exposed; [PMID: 11439398](https://pubmed.ncbi.nlm.nih.gov/11439398/) Tepper is null in A's setting |
| Does occupational lead reduce renal function? | [PMID: 17556414](https://pubmed.ncbi.nlm.nih.gov/17556414/) Lin-Tan, randomised, large GFR benefit from chelation | [PMID: 12883015](https://pubmed.ncbi.nlm.nih.gov/12883015/) Weaver, n = 938, 9 of 42 models harmful, 5 opposite | A is randomised and therefore stronger on causation; B is the higher-exposure population and should show it more clearly |

## What the figure should say

**Which route.** Draw the vascular route as the mechanism. Lead in the vessel wall generates superoxide, superoxide inactivates nitric oxide, the resulting functional nitric oxide deficit raises vascular tone and peripheral resistance, and that produces hypertension. Each of those four arrows carries a primary experiment with species, concentration and units, and three of the four have a reversal experiment attached. The renal pathway should appear as a separate high-dose occupational branch ending in lead nephropathy, drawn from Wedeen's biopsies at chelatable lead above 1,000 µg/day, with no arrow from it to population hypertension.

**Which outcome at which grain.** Hypertension at the population grain, labelled with the number: +1.0 mm Hg systolic (95% CI 0.5-1.4) and +0.6 mm Hg diastolic (0.4-0.8) per doubling of blood lead across 58,518 subjects. Do not draw "hypertension" as a diagnosed disease state, because the source meta-analysis states "there can only be a weak association between BP and blood lead". All-cause mortality (HR 1.37, 14,289 adults, 19.3 years) can be drawn as a terminal outcome with no route attribution, because it is compatible with all three candidates.

**Which exposure metric.** Label the exposure axis with cumulative bone lead and not blood lead. Two endpoints in the Normative Aging Study, ventricular conduction and pulse pressure, are associated with tibia lead and null for blood lead. A diagram anchored on blood lead will systematically understate the effects it is drawn to explain. Blood lead should appear as the practical measurement, with an explicit note that it is a short-residence compartment fed about 33% by skeletal resorption.

**Which steps are evidenced.** Draw solid: exposure medium to blood lead (slope 0.1388); absorption (33% soil, 28% dust); the bone compartment and its resorption contribution; V1 through V4 of the vascular route; the adverse outcome at the population grain; KE1 proximal tubule dysfunction (70% aminoaciduria, demonstrated in humans); KE2 interstitial fibrosis at occupational dose.

**Which steps are hypothesised or refuted.** Draw the MIE in red with a cross: its primary authors call it a depot and the one removal experiment is negative. Draw the MIE to KE1 edge as refuted. Draw the KE1 to KE2 edge as refuted on temporal order (13 years, no progression). Draw the KE3 to AO edge as unresolved in direction, with the reverse arrow (GFR to blood lead, more than 98% of explained clearance variance) shown alongside it. Draw the direct cardiac route's first step as a dangling arrow with no source, and its calcium-handling node as evidenced in human cells at 0.5 and 5 µM.

**Two absences to print on the figure.** No study has measured renal cortical lead and blood lead in the same subjects. No concentration sufficient to produce the inclusion complexes has been established.

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> All quotations come from PubMed abstracts. Full texts were not read, so methods details beyond what the abstracts state (randomisation procedure, blinding, exact covariate sets, animal numbers per group) were not verified. Several conclusions rest on single sentences in abstracts that a full-text reading could qualify.

<i class="fa-solid fa-triangle-exclamation"></i> The dose gap in the vascular route is the strongest objection to the conclusion. Every mechanistic step is rat work at 0.01% to 100 ppm lead acetate or human cells at 1 ppm, roughly 0.55 mg/L. The human hypertension association is reported at 1 to 5 µg/dL blood lead. The direction of the mechanism is established; the dose at which it operates in humans is not. The vascular route wins on essentiality and loses on dose concordance, and the renal route loses on both.

<i class="fa-solid fa-triangle-exclamation"></i> The Cheng 1998 and Perlstein 2007 results come from the same cohort of elderly men in the Boston area. The metric split is replicated across two endpoints but not across two populations, and it may reflect a property of that cohort rather than of lead.

<i class="fa-solid fa-triangle-exclamation"></i> The Lin chelation trials, the only randomised evidence anywhere in the renal arm, come from one group in Taiwan and have not been independently replicated. CaNa2EDTA is nephrotoxic in other settings, which makes independent replication more important than usual.

<i class="fa-solid fa-triangle-exclamation"></i> The rejection of the MIE rests on one removal experiment from 1978 in rats at 0.5% lead acetate, a dose far above human exposure. A high-dose negative does not strictly exclude a low-dose role, although it does exclude the mechanism as written.

Gaps that were searched and not filled, reported here rather than papered over:

- No primary source for the determinants of fractional lead absorption (fasting state, iron status, calcium status), although the effect of calcium supplementation on pregnancy mobilisation is sourced ([PMID: 15531434](https://pubmed.ncbi.nlm.nih.gov/15531434/)).
- No numerical skeletal half-life from a primary source. Rabinowitz 1976 gives "a very slow mean life" without a figure in the abstract.
- No primary endothelial function study (flow-mediated dilation) in lead-exposed humans.
- The renin-angiotensin component of the vascular route was not sourced to a primary study. It appears only in review statements and as a serum ACE measurement inside a rat cardiac study ([PMID: 35457235](https://pubmed.ncbi.nlm.nih.gov/35457235/)).
- No study measuring renal cortical lead and blood lead in the same subjects. A search for autopsy or biopsy series pairing the two returned nothing relevant.
- No cardiomyocyte Na+/K+-ATPase inhibition experiment at any lead concentration.
- No threshold concentration for forming the inclusion complexes in any species.
- No replication of the Cheng 1998 ECG findings in an independent cohort.

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **Lower the vascular route's dose.** Repeat the Vaziri human coronary endothelial cell design ([PMID: 11230275](https://pubmed.ncbi.nlm.nih.gov/11230275/)) as a concentration series spanning medium lead equivalent to 0.1 to 10 µg/dL, measuring eNOS protein, NOx and superoxide at each point, with tempol co-treatment at each concentration. This is the single experiment that would decide whether the mechanism that wins on essentiality operates at the exposure that produces the human association. A null at the low end would leave the field with no route evidenced at environmental dose, which is itself the result worth knowing.

<i class="fa-solid fa-heart-pulse"></i> **Measure the human intermediate.** No study has measured lead, an oxidative or nitric oxide index and blood pressure together with individually measured exposure. In a cohort with K-x-ray fluorescence bone lead, add urinary NOx by chemiluminescence and plasma malondialdehyde by HPLC, and test whether the NO index mediates the tibia lead to pulse pressure association reported by Perlstein ([PMID: 18087585](https://pubmed.ncbi.nlm.nih.gov/18087585/)). A formal mediation analysis would convert the strongest animal mechanism into a human key event relationship.

<i class="fa-solid fa-vial"></i> **Pair renal cortical lead with blood lead.** An autopsy or nephrectomy series measuring lead in renal cortex and in blood from the same individuals would establish, for the first time, which concentration the renal mechanism would respond to if it operated. Without it, no renal AOP for lead can state its dose axis, and the MIE cannot be given a threshold even in principle.

<i class="fa-solid fa-flask"></i> **Settle the cardiac pump question.** Measure Na+/K+-ATPase activity in human iPSC-derived cardiomyocytes across 0.05 to 5 µM lead, alongside the calcium transient and action potential readouts already established at 0.5 and 5 µM ([PMID: 42926463](https://pubmed.ncbi.nlm.nih.gov/42926463/)). A negative result would close the direct cardiac route; a positive result at the low end would make it competitive with the vascular route and would supply the first step it currently lacks.

<i class="fa-solid fa-chart-line"></i> **Replicate the metric split outside the Normative Aging Study.** Any cohort with both bone lead and ECG or pulse wave velocity, in women or in a younger population, would test whether bone-positive and blood-null is a property of lead toxicology or of one elderly male cohort. This determines which exposure variable regulatory dose-response should use.

<i class="fa-solid fa-pills"></i> **Replicate the chelation trial independently and add intermediates.** The Lin-Tan design ([PMID: 17556414](https://pubmed.ncbi.nlm.nih.gov/17556414/)) should be repeated outside Taiwan with urinary NAG, α1-microglobulin and an imaging or biopsy endpoint measured alongside GFR, so that the trial tests an intermediate event rather than only the endpoint. Adding ambulatory blood pressure would test whether the GFR benefit is renal or haemodynamic.

<i class="fa-solid fa-magnifying-glass"></i> **Break the reverse-causality deadlock with a longitudinal design.** The Diamond 2019 objection ([PMID: 30983525](https://pubmed.ncbi.nlm.nih.gov/30983525/)) applies to every cross-sectional NHANES analysis of blood lead and eGFR. A cohort with baseline bone lead (which is not cleared renally) and repeated eGFR over a decade would test the exposure to GFR arrow with a biomarker that cannot be raised by falling GFR.

<i class="fa-solid fa-arrow-right"></i> **Stop citing the three reviews as edge evidence.** [PMID: 2650022](https://pubmed.ncbi.nlm.nih.gov/2650022/), [PMID: 9300927](https://pubmed.ncbi.nlm.nih.gov/9300927/) and [PMID: 8475950](https://pubmed.ncbi.nlm.nih.gov/8475950/) contain no primary data. The replacements are listed above. Two of the three report evidence against the pathway they are cited to support, which is visible only once the primary layer is reached.


## Artifacts

- [OpenScientist final report](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Lead_Poisoning-cardiovascular-aop-evidence-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 46 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 46 |
| On topic | 22 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:181901` (2 mentions) - Ultrastructural and x-ray analytical studies on intranuclear bismuth inclusions.
  - shared terms: cell

Weighed against this report's own most characteristic terms: `lead`, `class`, `renal`, `exposure`, `fa-solid`, `human`, `blood`, `primary`, `route`, `hypertension`, `pathway`, `vascular`, `effect`, `cell`, `concentration`, `event`, `direct`, `dose`, `direction`, `mechanism`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

No ontology term identifiers were found in this report.