---
provider: openscientist
model: openscientist-autonomous
job_id: 6afb1699-70b5-4c09-8341-a01e4327a9d9
job_created_at: '2026-11-28T20:25:10.712567Z'
job_updated_at: '2026-11-28T22:13:03.926631Z'
fetched_at: '2026-11-28T22:35:29Z'
recovered_with: scripts/hypothesis_deep_research.py fetch
template_file: templates/hypothesis_deep_research.md
template_file_source: fetch-default
template_sha: 1058b49f7af15426533f5808c12fcde757216952
report_member: final_report.md
---

## Question

# Mechanistic Hypothesis Search

You are evaluating a specific disease mechanism hypothesis for the Disorder
Mechanisms Knowledge Base. This is not a general disease overview. Use the
hypothesis YAML below as the seed claim, then search for evidence that supports,
refutes, qualifies, or competes with this hypothesis.

## Target Disease
- **Disease Name:** GABA Aminotransaminase Deficiency
- **Category:** Mendelian

## Target Hypothesis
- **Hypothesis ID:** developmental_depolarizing_gaba
- **Hypothesis Label:** Depolarizing GABA in the Immature Brain
- **Status in KB:** ALTERNATIVE

## Seed Hypothesis YAML

```yaml
hypothesis_group_id: developmental_depolarizing_gaba
hypothesis_label: Depolarizing GABA in the Immature Brain
status: ALTERNATIVE
description: Explains seizures in a state of GABA excess by the excitatory action of GABA on immature
  neurons before the developmental chloride switch, starting prenatally. Competing explanations are silencing
  of inhibitory interneurons and receptor down-regulation.
evidence:
- reference: PMID:20052547
  reference_title: A new case of GABA transaminase deficiency facilitated by proton MR spectroscopy.
  supports: SUPPORT
  directness: INDIRECT
  evidence_source: HUMAN_CLINICAL
  snippet: Our results suggest that excessive prenatal GABA exposure in the central nervous system (CNS)
    was responsible for the clinical manifestations of GABA transaminase deficiency.
  explanation: The authors propose prenatal GABA excess acting on the developing brain; this is an interpretation
    of one patient's findings.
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
result beneath `kb/hypotheses/GABA_Aminotransaminase_Deficiency/developmental_depolarizing_gaba/openscientist_artifacts`. Do not create an empty bundle when no data
source was accessed and no analysis ran. Give each artifact a stable relative
path and connect computed claims to their input, method, and output artifacts.
Do not bundle large recoverable raw
downloads, a provider data lake, controlled/patient-level data, credentials, or
signed URLs; record their stable external identifiers, versions, and checksums
instead. State explicitly when an expected artifact is external, local-only,
missing, or was not produced.

## Output

# Depolarizing GABA in the immature brain: hypothesis search for GABA aminotransaminase deficiency

**Disease:** GABA aminotransaminase deficiency (ABAT deficiency, OMIM 613163), Mendelian, autosomal recessive
**Hypothesis:** `developmental_depolarizing_gaba`, "Depolarizing GABA in the Immature Brain"
**KB status:** ALTERNATIVE
**Report date:** 2026-11-28
**Iterations completed:** 5
**Artifact bundle:** `kb/hypotheses/GABA_Aminotransaminase_Deficiency/developmental_depolarizing_gaba/openscientist_artifacts` (29 files, 28 checksummed, replay-verified)

---

## Summary

The depolarizing-GABA hypothesis for ABAT deficiency is **weakly supported**. Its preconditions hold. ABAT is transcribed across the whole prenatal human brain, above 10 RPKM in 99.1% of 231 prenatal BrainSpan samples, so the enzymatic lesion is active during the window in which GABA is proposed to be excitatory, and that window is real, with KCC2 mRNA rising 9.37-fold from prenatal to postnatal neocortex (p=5.49e-46, d=+2.02) and the GABRA2/GABRA1 immaturity index falling from 12.58 at 9 pcw to 0.08 in adults (rho=-0.868, p=1.00e-111). What the hypothesis lacks is its own load-bearing step. The claim that GABA-A receptor opening is depolarizing in an ABAT-deficient neuron has never been measured in any species, in any preparation, at any age. The entire KB evidence base for it is one interpretive sentence about one patient ([PMID: 20052547](https://pubmed.ncbi.nlm.nih.gov/20052547/)), whose single quantitative GABA measurement (2.9 mmol/l) was taken postnatally in basal ganglia, one of the most chloride-mature regions in the prenatal brain by these data.

Every testable prediction examined in this run either failed or inverted. Across 231 prenatal samples there is no coupling between ABAT expression and the NKCC1/KCC2 immaturity index (rho=+0.048, p=0.47), and the GABA-load proxy correlates with chloride immaturity in the wrong direction (rho=-0.214, p=1.06e-03). An unbiased genome-wide co-expression test against a 19,520-gene empirical null places ABAT in the GABA clearance module (SLC6A1 rank 8, ALDH5A1 rank 23, GAD1 rank 59) with excitatory and pan-neuronal markers below the genome median (SLC17A7 59th percentile, SNAP25 73rd percentile, panel q=0.32 not significant). The therapeutic prediction of the framework, NKCC1 blockade, failed in the NEMO trial (NCT01434225) with no exposure-response relationship in the pharmacokinetic substudy. Vigabatrin, the pharmacological phenocopy, raises brain GABA in infants and suppresses infantile spasms in 50 to 95% of them while producing a dose-dependent, reversible imaging lesion in exactly the deep grey structures affected in the genetic disease (7 of 22 vigabatrin-treated versus 0 of 56 untreated, peak-dose p=0.0028 in 257 patients). One patient with two residual-activity missense alleles has the encephalopathy, hypotonia, hypersomnolence and choreiform movements with no seizures at 18 months, which means seizure status tracks enzyme dose and not the developmental window that every patient passes through.

The better-supported account of the same disease features is raised ambient GABA acting on extrasynaptic GABA-A receptors, producing tonic inhibition, with use-dependent receptor downregulation following. That competitor, named in the seed YAML, carries direct human in vivo neurophysiology in the sibling disorder SSADH deficiency (flumazenil-PET and TMS, [PMID: 19172412](https://pubmed.ncbi.nlm.nih.gov/19172412/)), human postmortem data showing 14 of 15 GABA-A subunits dysregulated with 7.7 to 9.9-fold downregulation of epsilon, theta, rho1 and rho2 ([PMID: 33557678](https://pubmed.ncbi.nlm.nih.gov/33557678/)), animal binding and electrophysiology, and a peripheral replication in retina. It also explains the inhibitory phenotype that dominates ABAT deficiency, which the seed hypothesis leaves unaddressed: hypersomnolence, depressed consciousness, hypotonia, central hypoventilation and burst-suppression EEG. One result pushes the other way and deserves weight: in `aldh5a1-/-` brain, GABA-A transcripts are downregulated and "may remain largely immature... characterized by excitatory as opposed to inhibitory outputs" ([PMID: 29460030](https://pubmed.ncbi.nlm.nih.gov/29460030/)). That is the strongest model-organism statement retrieved for anything resembling the seed hypothesis, with the causal arrow reversed. It describes maturational arrest caused by GABA excess, where the seed claims a pre-existing window that GABA excess exploits.

The decisive experiment is feasible now and has not been done. A database-level IMPC query, which corrected this run's own literature-only negative from four earlier iterations, found that an Abat-null mouse exists: `Abat<em2(IMPC)Bay>` (allele MGI:6257435, marker MGI:2443582), preweaning lethal with complete penetrance (p=0.0, effect size 1.0), with homozygous embryos recovered and phenotyped at E12.5 and E18.5. Of 467 statistical results across 60 procedures run on this allele, not one is electrophysiology, EEG, seizure susceptibility or chloride imaging. The rodent chloride switch completes over roughly the first two postnatal weeks, inside the span in which these animals are alive. Gramicidin-perforated-patch recording of E_GABA in `Abat<em2(IMPC)Bay>` homozygotes at P5 to P10 would settle the hypothesis in a single experiment.

---

## Executive judgment

### <i class="fa-solid fa-scale-balanced"></i> Verdict: weakly supported

The hypothesis survives as a stated possibility and fails as a demonstrated mechanism. The distinction matters for curation, because its KB status (ALTERNATIVE) implies a competing account with evidence behind it, and the evidence behind it is a single author inference.

**What holds.** Three preconditions are confirmed quantitatively in this run. ABAT is expressed across the entire prenatal brain in every region sampled, at levels exceeding GAD1 (3.86 RPKM) and ALDH5A1 (7.65 RPKM) in the same samples, so loss of the enzyme would raise GABA before birth. The developmental chloride switch is a real transition, indexed here by a 9.37-fold rise in SLC12A5 and a 100-fold fall in GABRA2/GABRA1. Clinical onset is neonatal or early infantile in all 10 patients in the largest series ([PMID: 28411234](https://pubmed.ncbi.nlm.nih.gov/28411234/)), with abnormal fetal movements and polyhydramnios reported in utero ([PMID: 41573381](https://pubmed.ncbi.nlm.nih.gov/41573381/)), consistent with prenatal disease activity.

**What does not hold.** The hypothesis requires GABA-A opening to be excitatory in ABAT-deficient neurons. That has never been measured. Five independent lines run against it:

1. The spatial prediction inverts. Prenatal tissue with more GABA synthesis relative to degradation capacity is tissue that has already advanced toward chloride maturity (rho=-0.214, p=1.06e-03, n=231).
2. ABAT is transcriptionally uncoupled from the excitatory neurons that depolarizing GABA is proposed to excite, and tracks the chloride extruder KCC2 (top 9.6% of 19,520 genes) more closely than the chloride loader NKCC1 (40th percentile).
3. NKCC1 blockade, the framework's direct therapeutic prediction, failed in term neonates with no exposure-response relationship ([PMID: 26189501](https://pubmed.ncbi.nlm.nih.gov/26189501/)).
4. Raising brain GABA in infants with vigabatrin suppresses seizures while producing a dose-dependent cytotoxic imaging lesion, the profile of toxic inhibition.
5. A patient with residual transaminase activity has the encephalopathy without seizures ([PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/)), so the explanatory variable is enzyme dose, not developmental timing.

**Caveats that keep the verdict at weakly supported and short of refuted.** <i class="fa-solid fa-triangle-exclamation"></i> None of the transcriptomic analyses measured ABAT-deficient tissue, because none exists in any source accessed. All four BrainSpan analyses test preconditions and ABAT's normal developmental context. Transcript ratios are an imperfect proxy for the reversal potential of GABA, which is set by KCC2 protein level, trafficking and phosphorylation, so the BrainSpan data cannot date the functional chloride switch and must not be read as doing so. Bulk tissue co-expression indexes shared developmental regulation and cannot assign ABAT to a cell type. The vigabatrin comparison is imperfect: partial reversible postnatal inhibition is not complete inhibition from early gestation, and vigabatrin does not remove the ABAT protein scaffold from the mitochondrial nucleoside salvage complex. NEMO tested acquired hypoxic-ischaemic seizures at n=14 with a dose-finding design, not a genetic GABA catabolic block. The seizure-free patient was 18 months old, too young to exclude later epilepsy.

**Recommended KB action:** retain as ALTERNATIVE, add the five counter-evidence items, and split the entry so that the acquired-maturational-arrest variant ([PMID: 29460030](https://pubmed.ncbi.nlm.nih.gov/29460030/)) is curated separately from the seed's pre-existing-window claim. They make opposite predictions about timing and imply different treatments.

---

## Evidence matrix

| Citation | Evidence type | Stance | Mechanistic claim tested | Key finding | Subtype or context | Confidence and limitations |
|---|---|---|---|---|---|---|
| [PMID: 20052547](https://pubmed.ncbi.nlm.nih.gov/20052547/) | Human clinical (n=1) | Supports (seed) | Prenatal GABA excess causes the clinical manifestations | GABA 2.9 mmol/l in basal ganglia by 1H-MRS; compound heterozygote for exon deletion plus c.275G>A | Index case, severe psychomotor retardation, episodic lethargy with intractable seizures | <i class="fa-solid fa-triangle-exclamation"></i> Low. The claim is framed by the authors as a suggestion. No prenatal or cord GABA was measured. MRS voxels were semioval centre and basal ganglia, so the reported elevation is in a chloride-mature region |
| [PMID: 40414180](https://pubmed.ncbi.nlm.nih.gov/40414180/) | In vitro (HEK-293, 10 variants) | Qualifies | Missense alleles have graded residual transaminase activity | p.R92Q grouped with p.F213C, p.G465D, p.G465R as "moderate structural and catalytic defects maintaining substantial transaminase activity" | Allelic series | Moderate. If c.275G>A is codon 92, the seed index patient retained substantial activity yet had intractable seizures. The codon mapping is an inference from coding position and needs a curator check against the primary text |
| [PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/) | Human clinical (n=1) plus in vitro assay | Refutes | Seizures follow obligately from prenatal GABA excess | Biallelic rare missense ABAT variants; at 18 months "milder than all previously reported patients and, most notably, did not include seizures" | Milder ABAT deficiency with residual activity | Moderate-high as a counterexample. Single patient, age 18 months, too young to exclude later epilepsy. Variant activity measured in heterologous cells |
| [PMID: 30644311](https://pubmed.ncbi.nlm.nih.gov/30644311/) | Human clinical (n=2 siblings) | Refutes | Seizures should attenuate when the chloride switch completes | Both siblings have "profound developmental impairment, intractable epilepsy, movement disorder, and behavioral fluctuations" into adolescence and adulthood | Long-survival ABAT deficiency | Moderate. Persistence is compatible with fixed structural damage from early GABA excess, so it constrains the ongoing mechanism and not the prenatal trigger |
| [PMID: 29478219](https://pubmed.ncbi.nlm.nih.gov/29478219/) | Human clinical (n=1, 10-year serial MRS/MRI) | Supports (partial) | GABA excess is an age-limited developmental insult | Basal ganglia GABA "markedly elevated at the age of 1-2 years, and subsequently decreased with increasing age (toward 5 years)"; DWI white-matter abnormality resolved by age 3, replaced by diffuse atrophy | Long-term survivor | Moderate. The only longitudinal human GABA measurement retrieved. Fits an age-dependent component. n=1, basal ganglia voxel only |
| [PMID: 28411234](https://pubmed.ncbi.nlm.nih.gov/28411234/) | Human clinical (n=10 series) | Refutes / qualifies | GABA excess produces an excitatory state | "All patients presented with neonatal or early infantile-onset encephalopathy; other features were hypotonia, hypersomnolence, epilepsy, choreoathetosis, and accelerated linear growth". Flumazenil gave "improved alertness and less excessive adventitious movements" over 20 months in one patient | Largest case series, 5 of 10 alive at 18 months to 9.5 years | High for phenotype. The dominant phenotype is excess inhibition. The flumazenil response does not discriminate depolarizing from hyperpolarizing GABA-A, since receptor block helps in either case |
| [PMID: 41573381](https://pubmed.ncbi.nlm.nih.gov/41573381/) | Human clinical (n=3 siblings) | Qualifies | Disease is active prenatally and the phenotype is inhibitory | "abnormal fetal movements and polyhydramnios in utero"; at birth "hypotonia, hypersomnolence, decreased level of consciousness, central hypoventilation, non-epileptic myoclonus, seizures, and neurogenic diabetes insipidus" in a p.Tyr426* homozygote; burst-suppression EEG; subtle EEG improvement on flumazenil | Severe neonatal nonsense-allele subtype | High. Supports prenatal onset and at the same time documents the inhibitory phenotype the seed hypothesis does not address |
| [PMID: 27376954](https://pubmed.ncbi.nlm.nih.gov/27376954/) | Human clinical (case plus review) | Qualifies | Phenotype is confined to cortical excitability | "signs of premature pubarche, thermal instability, and water-electrolyte imbalance" | Hypothalamic and neuroendocrine features | Moderate. Points to GABA acting on early-maturing hypothalamic circuits, outside the scope of a cortical chloride-switch account |
| [PMID: 11701271](https://pubmed.ncbi.nlm.nih.gov/11701271/) | Human clinical (review of trials) | Refutes | Raising GABA in the immature brain is pro-convulsant | Vigabatrin reduces infantile spasms in about 50% of patients, up to 95% in tuberous sclerosis complex | Infantile spasms, ages 3 to 12 months | High for direction of effect. <i class="fa-solid fa-triangle-exclamation"></i> Review-level. Partial reversible postnatal inhibition, not a genetic null from gestation |
| [PMID: 9377291](https://pubmed.ncbi.nlm.nih.gov/9377291/) | Human clinical (n=26 trial) | Refutes | Same | 13 of 26 infants with West syndrome became seizure-free on vigabatrin monotherapy over 24 months | West syndrome | Moderate-high. Primary trial data in the exact age window the hypothesis concerns |
| [PMID: 18783433](https://pubmed.ncbi.nlm.nih.gov/18783433/) | Human clinical (n=22 vs 56) | Qualifies | GABA excess is cytotoxic to specific deep structures | "new and reversible basal ganglia, thalamic, brainstem, or dentate nucleus abnormalities in 7 of 22 (32%) patients treated with vigabatrin"; "none of 56 patients with infantile spasms who were not treated with vigabatrin showed the same abnormalities" | Vigabatrin-associated brain abnormality | High. Controls for the underlying epilepsy. The anatomy matches the genetic disease and sits opposite the hypothesis's predicted hippocampal and neocortical targets |
| [PMID: 28230253](https://pubmed.ncbi.nlm.nih.gov/28230253/) | Human clinical (n=257, 507 MRIs) | Qualifies | The lesion scales with degree of GABA-T inhibition | "Risk of asymptomatic VABAM was dose-dependent, as peak (but not cumulative) VGB dosage was strongly associated with asymptomatic VABAM (p = 0.0028)" | Infantile spasms cohort | High. Establishes a dose-response between GABA-T inhibition and the imaging lesion |
| [PMID: 28169412](https://pubmed.ncbi.nlm.nih.gov/28169412/) | Human clinical (n=2) | Qualifies | The pharmacological and genetic phenotypes converge | Bilateral globus pallidus, thalamic, brainstem and dentate T2 and diffusion hyperintensity at up to 200 mg/kg/day, reversing after withdrawal; "The apparent cytotoxic effect on basal ganglia could simulate metabolic/mitochondrial diseases" | High-dose vigabatrin | Moderate. n=2, and it explicitly links the GABA-excess signature to metabolic and mitochondrial mimicry |
| [PMID: 39692122](https://pubmed.ncbi.nlm.nih.gov/39692122/) | Human clinical (n=1) | Qualifies | Same | A 7-month-old developed encephalopathy and tremor with symmetrical restricted-diffusion lesions in thalami, basal ganglia, brainstem and dentate nuclei | Infantile epileptic spasms syndrome | Low-moderate. Single case, confounded by concurrent ACTH and prednisolone |
| [PMID: 25765333](https://pubmed.ncbi.nlm.nih.gov/25765333/) | Human clinical trial (NCT01434225, n=14) | Refutes | NKCC1 blockade restores GABAergic inhibition in the immature brain | Open-label dose-finding phase 1/2 of IV bumetanide added to phenobarbital in term infants under 48 h with HIE and refractory electrographic seizures, 8 European NICUs; primary endpoint above 80% seizure-burden reduction in more than 50% of infants on 48 h cEEG | Acute neonatal seizures, HIE | High as a test of the framework's prediction. <i class="fa-solid fa-triangle-exclamation"></i> n=14, dose-finding design, acquired and not genetic aetiology |
| [PMID: 27147965](https://pubmed.ncbi.nlm.nih.gov/27147965/) | Review and trial commentary | Refutes | Same | "The diuretic bumetanide failed to treat acute seizures due to hypoxic ischemic encephalopathy (HIE) in newborn babies and was associated with hearing loss" | Same | High for the outcome. Review-level. Ben-Ari argues neonatal seizures are a special case and the drug remains promising elsewhere |
| [PMID: 26189501](https://pubmed.ncbi.nlm.nih.gov/26189501/) | Human clinical PK (n=14, 49 samples) | Refutes | Failure was due to underdosing | "No relationship was found between bumetanide exposure and its efficacy (reduction in seizure burden) or its toxicity (hearing loss)" | Term newborns, 13 cooled | Moderate-high. Removes the simplest rescue of the negative result |
| [PMID: 37690372](https://pubmed.ncbi.nlm.nih.gov/37690372/) | Systematic review (26 animal studies, 38 experiments; 2 human studies, n=57) | Refutes | NKCC1 blockade suppresses neonatal seizures | "The two human studies (n = 57) did not show the benefits of bumetanide as an add-on agent to phenobarbital in their primary analyses"; animal results antiseizure in 21, pro-seizure in 6, ineffective in 11; hearing impairment 5 of 37 versus 0 of 13 controls; certainty very low | Neonatal seizures, all aetiologies | High. The most complete synthesis of the framework's therapeutic test |
| [PMID: 33258158](https://pubmed.ncbi.nlm.nih.gov/33258158/) | Model organism (rat birth asphyxia, P11) | Refutes | Depolarizing GABA dominates neonatal seizures | "Phenobarbital significantly blocked seizures when applied before asphyxia at 30 mg/kg but not 15 mg/kg", while bumetanide at 0.3 mg/kg did not | Translational term-neonate model | Moderate-high. A GABA-A potentiator worked where NKCC1 blockade failed, the opposite of the prediction |
| [PMID: 33955541](https://pubmed.ncbi.nlm.nih.gov/33955541/) | Model organism (rat, P11) | Refutes / qualifies | Brain penetration explains the failure | Even 10 mg/kg bumetanide did not potentiate phenobarbital; bumepamine, which does not inhibit NKCC1, did and prevented hippocampal neurodegeneration | Same | Moderate. The effective compound is not an NKCC1 inhibitor, which weakens the pharmacokinetic rescue |
| [PMID: 33140458](https://pubmed.ncbi.nlm.nih.gov/33140458/) | In vitro and model organism | Competing explanation for the negative | Bumetanide failed on pharmacokinetics | Neonatal human and rat serum hydrolyse the prodrug DIMAEB to bumetanide at adult-comparable rates | Prodrug development | Moderate. Keeps the pharmacokinetic rescue open, so NEMO is indirect and not decisive evidence against the framework |
| [PMID: 25590049](https://pubmed.ncbi.nlm.nih.gov/25590049/) | Review (preclinical models) | Refutes | Same | "the recent termination of NEMO study [NCT01434225] on bumetanide, an NKCC1 antagonist, suggests that clinical utilization of bumetanide as an adjunct to treat neonatal seizures with PB may not be a viable option" | Acquired neonatal seizure models | Moderate. Review-level, and it notes model-specific variability in bumetanide efficacy |
| [PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/) | In vitro plus human clinical | Competing (parallel mechanism) | ABAT loss acts only through GABA | "an essential role for ABAT in a seemingly unrelated pathway, mitochondrial nucleoside salvage... mutations in this enzyme cause an autosomal recessive neurometabolic disorder and mtDNA depletion syndrome (MDS)". "Pharmacological inhibition of ABAT through the irreversible inhibitor Vigabatrin caused depletion of mtDNA in photoreceptor cells that was prevented through addition of dNTPs" | Homozygous ABAT missense, patient fibroblasts | High. Direct perturbation evidence (nucleoside rescue, co-IP) for a GABA-independent route from the same lesion |
| [PMID: 27906631](https://pubmed.ncbi.nlm.nih.gov/27906631/) | Review | Competing (parallel mechanism) | Same | ABAT listed among mtDNA depletion syndrome genes with TK2, DGUOK, SUCLA2, SUCLG1, MPV17 | mtDNA depletion syndromes | Moderate. Review-level orientation |
| [PMID: 19172412](https://pubmed.ncbi.nlm.nih.gov/19172412/) | Model organism plus human clinical | Competing (better supported) | Chronic GABA excess downregulates GABA-A and GABA-B receptors | "Binding and electrophysiological studies demonstrate use-dependent downregulation of GABA(A) and (B) receptors in the mutant mouse. Translational human studies similarly reveal downregulation of GABAergic activity in patients, utilizing flumazenil-PET and transcranial magnetic stimulation" | SSADH deficiency (ALDH5A1), sibling GABA catabolic block | High for the competitor. Cross-disease inference to ABAT deficiency is untested |
| [PMID: 21664777](https://pubmed.ncbi.nlm.nih.gov/21664777/) | Model organism plus human clinical | Competing | Same | Decreased GABA-A and GABA-B antagonist binding at P19 and P14; subunit downregulation by P14; GABA-A and GABA-B mediated potentials reduced P8 to P14; generalized spike-wave EEG; dentatopallidoluysian MRI pattern; SUDEP with excitotoxic injury in globus pallidus | SSADH deficiency | High. Gives the competitor a developmental time course with electrophysiology |
| [PMID: 33557678](https://pubmed.ncbi.nlm.nih.gov/33557678/) | Human postmortem (n=1, regional) | Competing | Same, in human brain tissue | "dysregulation in 14/15 GABAA receptor subunits in cerebellum, parietal, and frontal lobes with the most significant downregulation in ∊, θ, ρ1, and ρ2 subunits (7.7-9.9-fold)"; GABA-B and ionotropic glutamate receptors largely unaffected; SLC6A13 down up to 7.3-fold | SSADH deficiency, 37-year-old, SUDEP | Moderate-high. Single donor, and it is regionally resolved human molecular data the seed hypothesis has no equivalent of |
| [PMID: 33624531](https://pubmed.ncbi.nlm.nih.gov/33624531/) | Review (therapy design) | Competing | Receptor downregulation is primary | "a profound use-dependent downregulation of GABAA receptors in SSADHD indicates a risk that any sudden SSADH restoration might diminish GABAergic tone and provoke seizures" | SSADH deficiency, enzyme replacement | Moderate. Review-level, and the constraint on therapy design shows the effect size is large |
| [PMID: 29460030](https://pubmed.ncbi.nlm.nih.gov/29460030/) | Model organism (gene expression) | Supports a reframed version | Chronic GABA excess arrests GABA-A receptor maturation | "transcripts encoding GABAA receptors are down-regulated and may remain largely immature in aldh5a1-/- brain, characterized by excitatory as opposed to inhibitory outputs... agents altering chloride channel activity may be therapeutically relevant" | SSADH deficiency mouse | Moderate. The strongest model-organism support retrieved for any depolarizing-GABA account, framed as acquired arrest with the causal arrow reversed, and in ALDH5A1 and not ABAT |
| [PMID: 19484191](https://pubmed.ncbi.nlm.nih.gov/19484191/) | Human clinical (n=2, VEP) | Competing | Use-dependent receptor downregulation generalises | Delayed monocular P100 latencies 134-147 ms against a normal limit below 118 ms, attributed to use-dependent downregulation of retinal GABA-C receptors | SSADH deficiency | Low-moderate. n=2, and the interpretation is the authors' hypothesis. Valuable as a peripheral replication outside the chloride-switch window |
| [PMID: 26441542](https://pubmed.ncbi.nlm.nih.gov/26441542/) | Review | Background (states the premise) | GABA depolarizes immature neurons | "An accumulation of Cl(-) by the Na(+)-K(+)-2Cl(-) co-transporter (NKCC1) increases the intracellular Cl(-) concentration ([Cl(-)]i) such that GABA depolarizes neuronal precursors and immature neurons". "developmental shifts (decreases) in [Cl(-)]i parallel the maturation of the nervous system, e.g., early in the spinal cord, hypothalamus and thalamus, followed by the limbic system, and last in the neocortex" | Normal CNS development | High for the general premise, zero for the disease. The chloride switch is established physiology. Its operation in an ABAT-deficient brain is unmeasured |
| [PMID: 38624275](https://pubmed.ncbi.nlm.nih.gov/38624275/) | Review | Competing (tonic inhibition) | Ambient GABA acts through extrasynaptic receptors | "a novel nonsynaptic form of tonic inhibition in hippocampal pyramidal neurons, mediated by extrasynaptic GABAA receptors that are pharmacologically distinct from synaptic GABAA receptors" | Normal hippocampus | Moderate. Review-level. Defines the mechanism that raised ambient GABA would engage |
| [PMID: 32761409](https://pubmed.ncbi.nlm.nih.gov/32761409/) | Review and computational | Competing (tonic inhibition) | GAT-1 sets ambient GABA | "The transporter GAT-1 in glial (astrocytic) membrane controls concentration of GABA molecules by removing them from extracellular space" | Normal brain, schizophrenia modelling | Moderate. Identifies SLC6A1, ABAT's strongest co-expression partner here, as the controller of ambient GABA |
| [PMID: 29480352](https://pubmed.ncbi.nlm.nih.gov/29480352/) | Human clinical (n=2, metabolomics) | Background (biomarker) | GABA excess is measurable peripherally | 2-pyrrolidinone identified as a GABA biomarker informative in plasma, urine and CSF, pre- and post-flumazenil | ABAT deficiency | Moderate. Supplies the non-invasive biomarker needed for the stratification experiment |
| [PMID: 31133775](https://pubmed.ncbi.nlm.nih.gov/31133775/) | Human clinical (n=4 plus a cohort above 1000 plasma samples) | Background (biomarker) | Same | 3 of 4 patients had 2-pyrrolidinone Z-score at or above 2 in plasma, plus elevated succinimide in plasma, urine and CSF and homocarnosine in urine and CSF; 2-pyrrolidinone and succinimide correlated R=0.73; elevated 2-pyrrolidinone also associated with vigabatrin administration | ABAT deficiency | Moderate-high. The large comparison cohort makes this the most usable biomarker evidence, and it confirms vigabatrin as a metabolic phenocopy |
| IMPC `Abat<em2(IMPC)Bay>`, MGI:6257435 | Model organism (database) | Qualifies / gap-closing | An Abat-null animal exists and can be phenotyped | 4 genotype-phenotype calls, all MP:0011100 preweaning lethality complete penetrance, p=0.0, effect size 1.0; 467 statistical results across 60 procedures; homozygous embryos recovered at E12.5 and E18.5; no electrophysiology, EEG, seizure or chloride-imaging procedure | Mouse null | High for the existence and the lethality call. IMPC viability is scored on homozygote recovery at weaning and does not report cause of death. Allele construct and background strain not retrieved |
| BrainSpan (this run, A1-A4) | Computational | Refutes / qualifies | ABAT loss should matter most where chloride is most immature | See key findings below | Normal human brain development, 524 samples, 42 donors, 8 pcw to 40 yrs | Moderate. <i class="fa-solid fa-triangle-exclamation"></i> No ABAT-deficient tissue. Bulk tissue. Transcript is a poor proxy for chloride reversal potential |

---

## Key findings

### F1. The prenatal window exists and ABAT is active throughout it

<i class="fa-solid fa-circle-check"></i> The hypothesis requires ABAT to be transcribed in the fetal brain, so that loss of the enzyme raises GABA before the chloride switch. It is. In 231 prenatal BrainSpan samples spanning 8 to 37 post-conceptional weeks across six region groups, ABAT RPKM exceeded 10 in 99.1% of samples. Prenatal medians by region: striatum 62.1, cerebellum 53.2, amygdala 43.3, thalamus 42.2, hippocampus 35.2, neocortex 24.2 RPKM. In the same samples ABAT already exceeds the GABA-synthesising enzyme GAD1 (median 3.86 RPKM) and the downstream catabolic enzyme ALDH5A1 (7.65 RPKM). In neocortex alone (n=362 samples) ABAT rises from a prenatal mean of 27.19 to a postnatal mean of 52.39 RPKM (1.93-fold, Mann-Whitney p=2.88e-41, Cohen's d=+1.99; Spearman rho against age +0.708, p=2.69e-56).

The precondition is met for the whole prenatal period and not only late gestation. This is necessary and not sufficient: it shows the enzymatic lesion is active during the proposed window, and nothing about whether GABA is depolarizing. Independent clinical support for prenatal disease activity comes from a newborn "born to a G10P5 mother, with abnormal fetal movements and polyhydramnios in utero" ([PMID: 41573381](https://pubmed.ncbi.nlm.nih.gov/41573381/)).

### F2. The maturation indices define a window, and the mRNA crossover is far earlier than the functional switch

In BrainSpan neocortex (362 samples, 42 donors), SLC12A5 (KCC2) rises from a prenatal mean of 4.96 to a postnatal mean of 46.46 RPKM (9.37-fold, p=5.49e-46, d=+2.02), while SLC12A2 (NKCC1) rises 2.01 to 6.05 RPKM (3.00-fold, p=8.06e-38, d=+1.49). The NKCC1/KCC2 mRNA ratio falls from 0.80 prenatally to 0.33 postnatally (p=1.89e-24; rho against age -0.609, p=4.30e-38), first dropping below 1 at 12 pcw. GABRA1 rises 26.4-fold (1.87 to 49.30 RPKM, p=8.96e-54, d=+2.21), and the GABRA2/GABRA1 index falls from 12.58 at 9 pcw to 0.08 to 0.14 in adults (rho=-0.868, p=1.00e-111), the steepest developmental index of the 31 genes tested.

<i class="fa-solid fa-triangle-exclamation"></i> The two indices disagree on timing by more than a year. The receptor-subunit index stays immature into the first postnatal year; the transporter ratio crosses at 12 pcw. Transcript ratio is a poor proxy for E_GABA, because KCC2 transport capacity is set by protein level, membrane trafficking and phosphorylation and not by mRNA abundance. These data cannot date the functional chloride switch and are not used here to do so. What they do establish is graded, region-specific immaturity. Prenatal regional NKCC1/KCC2 medians: hippocampus 0.851 (most immature, KCC2 only 1.92 RPKM), neocortex 0.446, amygdala 0.385, cerebellum 0.276, striatum 0.168, thalamus 0.151. The region ordering partly recapitulates the independent statement that the switch occurs "early in the spinal cord, hypothalamus and thalamus, followed by the limbic system, and last in the neocortex" ([PMID: 26441542](https://pubmed.ncbi.nlm.nih.gov/26441542/)).

{{figure:plot_1.png|caption=BrainSpan developmental trajectories across 524 samples, 42 donors, 8 pcw to 40 yrs. ABAT is expressed above 10 RPKM in 99.1% of prenatal samples in every region. KCC2 (SLC12A5) rises 9.37-fold from prenatal to postnatal neocortex while the GABRA2/GABRA1 immaturity index falls about 100-fold. The prenatal window required by the hypothesis exists, and the enzymatic lesion is active inside it.}}

### F3. The spatial prediction inverts

<i class="fa-solid fa-circle-xmark"></i> If ABAT loss matters most in chloride-immature tissue, regions with high ABAT dependence should coincide with maximal depolarizing drive. They do not. Across 231 prenatal samples, age-adjusted partial Spearman (residuals on log10 post-conceptional days) gives ABAT against the NKCC1/KCC2 ratio rho=+0.048, p=0.47, no association. The GABA-load proxy (GAD1+GAD2)/ABAT against the immaturity index gives rho=-0.214, p=1.06e-03, pointing the wrong way: tissue with more GABA synthesis relative to degradation capacity has already advanced toward chloride maturity. ABAT tracks KCC2 positively (rho=+0.514, p=5.50e-17), so ABAT is co-regulated with GABAergic maturation and not with the immature state. The regional-level test (rho=-0.600, p=0.208, n=6) is underpowered and not significant.

The seed evidence has a specific anatomical weakness here. In [PMID: 20052547](https://pubmed.ncbi.nlm.nih.gov/20052547/), "locations were placed in the semioval center and the basal ganglia", and "(1)H-MRS analysis revealed an elevated GABA concentration in the basal ganglia (2.9 mmol/l)". In these data the striatum has the second-lowest prenatal NKCC1/KCC2 ratio (0.168) and the second-highest prenatal KCC2 (8.70 RPKM, against hippocampus 1.92). The single quantitative GABA elevation carrying the hypothesis was measured in one of the most chloride-mature regions sampled.

{{figure:plot_2.png|caption=Spatial test of the depolarizing-GABA prediction across 231 prenatal BrainSpan samples. ABAT expression shows no age-adjusted coupling to the NKCC1/KCC2 immaturity index (rho=+0.048, p=0.47), and the GABA-load proxy correlates negatively with immaturity (rho=-0.214, p=1.06e-03). The basal ganglia voxel of the seed paper sits among the most chloride-mature regions.}}

### F4. ABAT sits in the GABA clearance compartment and not with excitatory neurons

Age-adjusted partial Spearman against ABAT across all 524 samples, Benjamini-Hochberg corrected over 31 tests, ranks the panels: GABA transporters 0.504, GABAergic neuron 0.423, astrocyte 0.384, oligodendrocyte 0.329, extrasynaptic GABA-A 0.319, mitochondrial nucleoside salvage 0.136, excitatory and pan-neuronal 0.047. Strongest single partners: SLC6A1 (GAT-1) rho=+0.670, GAD1 +0.598, GAD2 +0.582, SLC32A1 (VGAT) +0.494, all q below 1e-4. Astrocyte markers AQP4 +0.481, SLC1A3 +0.462, GFAP +0.389, ALDH1L1 +0.381, GJA1 +0.369, GLUL +0.355, SLC1A2 +0.251, all q below 1e-4. GABRD +0.428, GABRA5 +0.209.

The excitatory and pan-neuronal panel is an internal specificity control, and it is flat: SLC17A7 +0.039 (p=0.38), RBFOX3 +0.019 (p=0.67), SYT1 +0.041 (p=0.35), SNAP25 -0.041 (p=0.35). These genes have steep developmental trajectories of their own, so their near-zero age-adjusted correlation with ABAT shows the positive correlations are not a generic age artifact.

{{figure:plot_3.png|caption=Age-adjusted co-expression of ABAT with cell-class marker panels across 524 BrainSpan samples. ABAT tracks GABA transporters (SLC6A1 rho=+0.670), GABAergic neuron markers and astrocyte markers, and is uncoupled from excitatory and pan-neuronal markers (panel mean +0.047, all non-significant). The lesion sits in the compartment that sets ambient extracellular GABA.}}

### F5. The genome-wide null confirms module membership without a prior gene list

<i class="fa-solid fa-circle-check"></i> The panel test above could have reflected a generic bulk-tissue correlation background. It does not. Filtering the full 52,376-row BrainSpan matrix to 19,520 genes expressed above 1 RPKM in at least 10% of samples and computing age-adjusted Spearman against ABAT for every one gives an empirical null of mean rho 0.095, SD 0.208, 95th percentile 0.438, 99th 0.548, 99.9th 0.643.

| Gene | Role | rho | Rank of 19,520 | Percentile |
|---|---|---|---|---|
| CIT | top partner | +0.717 | 1 | 0.005 |
| SLC6A1 | GABA transporter (GAT-1) | +0.670 | 8 | 0.04 |
| ALDH5A1 | next enzyme in the GABA shunt | +0.641 | 23 | 0.12 |
| GAD1 | GABA synthesis | +0.598 | 59 | 0.30 |
| GAD2 | GABA synthesis | +0.582 | 94 | 0.48 |
| SLC32A1 | vesicular GABA transporter | +0.494 | 456 | 2.3 |
| AQP4 | astrocyte | +0.480 | 558 | 2.9 |
| SLC1A3 | astrocyte | +0.462 | 710 | 3.6 |
| GABRD | extrasynaptic GABA-A delta | +0.428 | 1103 | 5.7 |
| SLC12A5 | KCC2, chloride extruder | +0.379 | 1872 | 9.6 |
| GABRA5 | extrasynaptic GABA-A alpha-5 | +0.209 | 6035 | 31 |
| SLC12A2 | NKCC1, chloride loader | +0.152 | 7751 | 40 |
| SLC17A7 | excitatory neuron | below median | 11523 | 59 |
| RBFOX3 | pan-neuronal | below median | 12217 | 63 |
| SNAP25 | pan-neuronal | below median | 14259 | 73 |

Mann-Whitney rank enrichment of panel ranks against all other genes (one-sided, asymptotic, BH across 6 panels): GABA shunt and clearance median percentile 1.41, q=9.8e-05; astrocyte 9.41, q=3.9e-04; extrasynaptic GABA-A 12.13, q=1.6e-02; chloride transport 17.69, q=2.6e-02; mitochondrial nucleoside salvage 44.31, q=0.56 (not significant); excitatory and pan-neuronal 58.61, q=0.32 (not significant).

The co-ranking of ALDH5A1 at position 23 of 19,520 is an unbiased recovery of the GABA shunt as a co-regulated unit, obtained with no prior gene list. Two refinements of F4 follow. The extrasynaptic claim rests on GABRD, and not on GABRA5, which is unremarkable at the 31st percentile. And ABAT tracks KCC2 (top 9.6%) far more closely than NKCC1 (40th percentile), the opposite of what the hypothesis needs if ABAT loss were to matter most in chloride-immature cells. The mitochondrial salvage panel is not enriched, which gives no positive support for the moonlighting route from this dataset and does not refute it, since a moonlighting activity need not be transcriptionally co-regulated.

{{figure:plot_4.png|caption=Genome-wide age-adjusted co-expression of ABAT against an empirical null of 19,520 expressed BrainSpan genes. ALDH5A1 ranks 23rd and SLC6A1 8th, recovering the GABA shunt without a prior gene list, while excitatory and pan-neuronal markers fall below the genome median. Panel rank enrichment: GABA shunt q=9.8e-05, astrocyte q=3.9e-04, mitochondrial salvage q=0.56 not significant, excitatory q=0.32 not significant.}}

### F6. The pharmacological phenocopy suppresses seizures and poisons deep grey matter

<i class="fa-solid fa-circle-xmark"></i> Vigabatrin is an irreversible GABA-transaminase inhibitor that raises CSF GABA. If raising brain GABA during the immature-brain window were sufficient to cause seizures, vigabatrin should be epileptogenic in infants. It reduces infantile spasms in about 50% of patients and up to 95% in tuberous sclerosis complex ([PMID: 11701271](https://pubmed.ncbi.nlm.nih.gov/11701271/)), and rendered 13 of 26 infants with West syndrome seizure-free on monotherapy over 24 months ([PMID: 9377291](https://pubmed.ncbi.nlm.nih.gov/9377291/)). These infants are 3 to 12 months old, inside the proposed window.

What vigabatrin does produce is the imaging phenotype of the genetic disease. New reversible T2 hyperintensity with restricted diffusion in basal ganglia, thalamus, brainstem tegmentum, corpus callosum and dentate nuclei appeared in 7 of 22 vigabatrin-treated patients and 0 of 56 infantile-spasms patients not given vigabatrin, with affected against unaffected median age 11 months against 5 years and dose 170 against 87 mg/kg/day ([PMID: 18783433](https://pubmed.ncbi.nlm.nih.gov/18783433/)). In 257 patients with 507 MRIs the risk was dose-dependent on peak dose (p=0.0028) ([PMID: 28230253](https://pubmed.ncbi.nlm.nih.gov/28230253/)). At up to 200 mg/kg/day the lesions reversed on withdrawal, and the authors note "the apparent cytotoxic effect on basal ganglia could simulate metabolic/mitochondrial diseases" ([PMID: 28169412](https://pubmed.ncbi.nlm.nih.gov/28169412/)). In genetic ABAT deficiency, MRI showed high diffusion-weighted signal in internal and external capsules and cerebral white matter in infancy, resolving by age 3 ([PMID: 29478219](https://pubmed.ncbi.nlm.nih.gov/29478219/)). Vigabatrin also reproduces the non-GABAergic arm: it "caused depletion of mtDNA in photoreceptor cells that was prevented through addition of dNTPs" ([PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/)). The biomarker overlap is direct: elevated 2-pyrrolidinone is associated with vigabatrin administration as well as with ABAT deficiency ([PMID: 31133775](https://pubmed.ncbi.nlm.nih.gov/31133775/)).

The profile is a concentration-dependent cytotoxic effect of GABA excess on specific deep structures, occurring while seizures are being suppressed. The anatomy disfavours the hypothesis independently: the structures that take the imaging hit (thalamus prenatal immaturity index 0.151, striatum 0.168) are the least chloride-immature, while hippocampus (0.851) and neocortex (0.446) are not the characteristic targets.

### F7. The therapeutic prediction failed in humans

<i class="fa-solid fa-circle-xmark"></i> NKCC1 blockade is the direct clinical prediction of the depolarizing-GABA framework. NEMO (NCT01434225) was an open-label dose-finding phase 1/2 trial of IV bumetanide added to phenobarbital in full-term infants under 48 h with hypoxic-ischaemic encephalopathy and electrographic seizures refractory to a phenobarbital load, across eight European NICUs. 30 infants were screened between 1 September 2011 and 28 September 2013 and 14 enrolled (0.05 mg/kg n=4, 0.1 mg/kg n=3, 0.2 mg/kg n=6, 0.3 mg/kg n=1). The primary endpoint was above 80% reduction in electrographic seizure burden without rescue antiepileptic drugs in more than 50% of infants on 48 h continuous EEG ([PMID: 25765333](https://pubmed.ncbi.nlm.nih.gov/25765333/)). The trial was terminated: bumetanide "failed to treat acute seizures due to hypoxic ischemic encephalopathy (HIE) in newborn babies and was associated with hearing loss" ([PMID: 27147965](https://pubmed.ncbi.nlm.nih.gov/27147965/)). Population pharmacokinetics in 14 term infants (13 cooled, 49 plasma samples) found "no relationship... between bumetanide exposure and its efficacy (reduction in seizure burden) or its toxicity (hearing loss)" ([PMID: 26189501](https://pubmed.ncbi.nlm.nih.gov/26189501/)), which removes underdosing as the simple explanation.

The systematic review of 26 animal studies (38 experiments) and 2 human studies (n=57 infants) found the human studies negative on primary analysis, animal results inconsistent (antiseizure in 21 experiments, pro-seizure in 6, ineffective in 11), hearing impairment in 5 of 37 surviving treated infants against 0 of 13 controls, and certainty of evidence very low ([PMID: 37690372](https://pubmed.ncbi.nlm.nih.gov/37690372/)). In a rat birth-asphyxia model built for translation to the term neonate, "phenobarbital significantly blocked seizures when applied before asphyxia at 30 mg/kg but not 15 mg/kg" while bumetanide at 0.3 mg/kg did not ([PMID: 33258158](https://pubmed.ncbi.nlm.nih.gov/33258158/)), and even 10 mg/kg failed to potentiate phenobarbital, whereas bumepamine, which does not inhibit NKCC1, did and prevented hippocampal neurodegeneration ([PMID: 33955541](https://pubmed.ncbi.nlm.nih.gov/33955541/)).

<i class="fa-solid fa-scale-balanced"></i> Two readings stay open. Either the framework is wrong or incomplete for neonatal seizures, or bumetanide is the wrong tool because of poor brain penetration and wide non-neuronal NKCC1 expression. Prodrug work keeps the second alive: neonatal human serum hydrolyses DIMAEB to bumetanide at adult-comparable rates ([PMID: 33140458](https://pubmed.ncbi.nlm.nih.gov/33140458/)). Either way, the framework has had its best clinical opportunity and did not deliver, which raises the burden of proof for importing it into an ultra-rare disease where it has never been tested. ClinicalTrials.gov API v2 on 2026-11-28 returned totalCount=0 for both "GABA transaminase deficiency" and "ABAT deficiency".

### F8. The clinical phenotype is dominated by excess inhibition

<i class="fa-solid fa-circle-xmark"></i> Across the reported case literature the leading features are inhibitory. In the 10-patient series, "all patients presented with neonatal or early infantile-onset encephalopathy; other features were hypotonia, hypersomnolence, epilepsy, choreoathetosis, and accelerated linear growth" ([PMID: 28411234](https://pubmed.ncbi.nlm.nih.gov/28411234/)). The most recent sibling report describes a p.Tyr426* homozygote who "presented with hypotonia, hypersomnolence, decreased level of consciousness, central hypoventilation, non-epileptic myoclonus, seizures, and neurogenic diabetes insipidus" with burst-suppression EEG ([PMID: 41573381](https://pubmed.ncbi.nlm.nih.gov/41573381/)). The seed case had recurrent episodic lethargy. Reported EEG patterns are burst-suppression, modified hypsarrhythmia, multifocal spikes and generalized spike-wave.

Hypersomnolence, depressed consciousness, hypotonia, central hypoventilation and burst suppression are the signature of too much inhibition. A mechanism in which GABA acts as an excitatory transmitter predicts the opposite arousal state. Neuroendocrine features ("premature pubarche, thermal instability, and water-electrolyte imbalance", [PMID: 27376954](https://pubmed.ncbi.nlm.nih.gov/27376954/)) fit GABA acting on early-maturing hypothalamic circuits. The one targeted therapy, the GABA-A benzodiazepine-site antagonist flumazenil, gave "improved alertness and less excessive adventitious movements" over 20 months in one patient ([PMID: 28411234](https://pubmed.ncbi.nlm.nih.gov/28411234/)) and subtle EEG improvement in a neonate ([PMID: 41573381](https://pubmed.ncbi.nlm.nih.gov/41573381/)). <i class="fa-solid fa-triangle-exclamation"></i> The flumazenil response does not discriminate between the hypotheses: blocking GABA-A helps whether the current is depolarizing or hyperpolarizing.

The honest reading is that the seed hypothesis is being asked to explain one feature, the seizures, while the rest of the phenotype is accounted for by excess inhibition, and the seizures themselves may come from a different arm of the lesion.

### F9. Seizures track enzyme dose, not the developmental window

<i class="fa-solid fa-circle-xmark"></i> This is the sharpest single counterexample. One patient presented at 6 months with global developmental delay, hypotonia, hypersomnolence and mild choreiform movements, and "at age 18 months, the subject's clinical presentation was still milder than all previously reported patients and, most notably, did not include seizures" ([PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/)). Whole exome sequencing found two rare predicted-damaging ABAT missense variants, both previously unreported and classified VUS. The authors built a cell-based system assaying both functions of the protein, GABA transaminase activity and mtDNA copy number, validated with vigabatrin as the irreversible inhibitor.

Every patient with biallelic ABAT variants passes through the same prenatal and early postnatal window with GABA excess. On the seed account, every one should seize. One does not. What separates this patient is dose: two missense alleles leaving residual transaminase activity, where nonsense and frameshift alleles leave none. A model in which seizure risk scales with the magnitude of GABA accumulation handles both the seizing and the non-seizing patients with a single variable. The window model handles only the seizing ones. The same tension appears in the seed case itself: if c.275G>A is codon 92, then the index patient carried an allele placed among "variants exhibiting moderate structural and catalytic defects maintaining substantial transaminase activity (p.R92Q, p.F213C, p.G465D, and p.G465R)" ([PMID: 40414180](https://pubmed.ncbi.nlm.nih.gov/40414180/)) and still had intractable seizures. <i class="fa-solid fa-triangle-exclamation"></i> That codon assignment is an inference from coding position and must be checked by a curator against the primary text.

### F10. Epilepsy persists into adulthood

Two affected siblings had "profound developmental impairment, intractable epilepsy, movement disorder, and behavioral fluctuations" in adolescence and adulthood ([PMID: 30644311](https://pubmed.ncbi.nlm.nih.gov/30644311/)). In the 10-patient series, 5 of 10 were alive at last follow-up between 18 months and 9.5 years, with the authors reporting a widened spectrum rather than lethality by age 2 ([PMID: 28411234](https://pubmed.ncbi.nlm.nih.gov/28411234/)). A mechanism depending on GABA being depolarizing before the chloride switch predicts seizures should attenuate in the first one to two postnatal years. They do not, unless a second non-developmental mechanism maintains the epilepsy or the early GABA excess causes fixed structural damage that is itself epileptogenic. The one dataset that fits the developmental framing is the 10-year serial study in which "GABA levels in the basal ganglia were shown to be markedly elevated at the age of 1-2 years, and subsequently decreased with increasing age (toward 5 years)" alongside clinical stabilisation ([PMID: 29478219](https://pubmed.ncbi.nlm.nih.gov/29478219/)).

### F11. The competing receptor-downregulation model has the human evidence the seed lacks

<i class="fa-solid fa-circle-check"></i> SSADH deficiency (ALDH5A1) is the sibling GABA catabolic block and the closest available human model of chronic GABA excess. This run's own genome-wide analysis supports the adjacency: ALDH5A1 is the 23rd closest age-adjusted co-expression partner of ABAT out of 19,520 expressed genes (rho=+0.641, top 0.12%), so the two enzymes are co-regulated across human brain development.

In SSADH deficiency, "binding and electrophysiological studies demonstrate use-dependent downregulation of GABA(A) and (B) receptors in the mutant mouse. Translational human studies similarly reveal downregulation of GABAergic activity in patients, utilizing flumazenil-PET and transcranial magnetic stimulation for GABA(A) and (B) activity, respectively" ([PMID: 19172412](https://pubmed.ncbi.nlm.nih.gov/19172412/)). The time course is resolved: decreased binding of GABA-A and GABA-B antagonists at P19 and P14, subunit downregulation by P14, and reduced GABA-A and GABA-B mediated potentials from P8 to P14 ([PMID: 21664777](https://pubmed.ncbi.nlm.nih.gov/21664777/)). Human postmortem tissue from a 37-year-old who died of SUDEP showed "dysregulation in 14/15 GABAA receptor subunits in cerebellum, parietal, and frontal lobes with the most significant downregulation in ∊, θ, ρ1, and ρ2 subunits (7.7-9.9-fold)", with GABA-B subunits and ionotropic glutamate receptors largely unaffected and SLC6A13 down up to 7.3-fold ([PMID: 33557678](https://pubmed.ncbi.nlm.nih.gov/33557678/)). The effect is large enough to constrain therapy: "a profound use-dependent downregulation of GABAA receptors in SSADHD indicates a risk that any sudden SSADH restoration might diminish GABAergic tone and provoke seizures" ([PMID: 33624531](https://pubmed.ncbi.nlm.nih.gov/33624531/)). An independent peripheral replication outside the chloride-switch window: delayed monocular P100 VEP latencies of 134 to 147 ms against a normal limit below 118 ms in two patients, attributed to use-dependent downregulation of retinal GABA-C receptors ([PMID: 19484191](https://pubmed.ncbi.nlm.nih.gov/19484191/)).

Receptor downregulation explains the two things the seed account cannot. It reconciles seizures with GABA excess by making the system progressively less inhibitable. And it predicts the flumazenil response in ABAT deficiency, since antagonising a chronically occupied benzodiazepine site should improve arousal.

<i class="fa-solid fa-scale-balanced"></i> The complication is that the two models are not cleanly separable in the sibling disorder. In `aldh5a1-/-` brain, "transcripts encoding GABAA receptors are down-regulated and may remain largely immature... characterized by excitatory as opposed to inhibitory outputs", leading the authors to conclude that "agents altering chloride channel activity may be therapeutically relevant in SSADHD" ([PMID: 29460030](https://pubmed.ncbi.nlm.nih.gov/29460030/)). That is the strongest model-organism statement retrieved in favour of anything resembling the seed hypothesis, and it reframes it. The version that survives is arrested maturation of GABAergic signalling caused by chronic GABA excess. The seed's version is a normal prenatal depolarizing window unmasked by GABA excess. The first is a consequence of the disease, the second a pre-existing state. They predict opposite timing, and no measurement of the chloride switch exists in ABAT deficiency or any Abat-null animal.

### F12. A parallel, GABA-independent mechanism exists from the same gene

ABAT functions in mitochondrial nucleoside salvage, converting dNDPs to dNTPs. A homozygous ABAT missense mutation produced encephalomyopathic mtDNA depletion syndrome with elevated brain GABA and decreased mtDNA in patient fibroblasts, with nucleoside rescue and co-immunoprecipitation evidence: "an essential role for ABAT in a seemingly unrelated pathway, mitochondrial nucleoside salvage... mutations in this enzyme cause an autosomal recessive neurometabolic disorder and mtDNA depletion syndrome (MDS)" ([PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/)). ABAT appears among mtDNA depletion syndrome genes with TK2, DGUOK, SUCLA2, SUCLG1 and MPV17 ([PMID: 27906631](https://pubmed.ncbi.nlm.nih.gov/27906631/)). This is a parallel route from the same lesion to encephalopathy, hypotonia and epilepsy, with direct biochemical perturbation evidence the depolarizing-GABA account lacks. It also offers the most economical explanation for the complete-penetrance perinatal lethality of the Abat-null mouse, which is more consistent with loss of a systemic function than with a chloride-gradient effect confined to immature neurons.

### F13. The Abat-null mouse exists and has never been recorded from

<i class="fa-solid fa-lightbulb"></i> Across four iterations, PubMed searches retrieved no publication describing an Abat-null animal, and this run labelled that a literature-level negative, explicitly unverified at the database level. A direct IMPC SOLR query on 2026-11-28 showed the opposite.

| Query | Core | numFound | Result |
|---|---|---|---|
| `marker_symbol:"Abat"` | genotype-phenotype | 4 | All MP:0011100 "preweaning lethality, complete penetrance", top-level mortality/aging |
| `marker_symbol:"Abat"` | statistical-result | 467 | 60 distinct procedures |
| `marker_symbol:"Slc12a5"` (positive control) | genotype-phenotype | 22 | Endpoint discriminates |
| `marker_symbol:"Aldh5a1"` (negative control) | genotype-phenotype | 0 | A zero result is interpretable |
| `mp_term_id:"MP:0011100"` (denominator) | genotype-phenotype | 3,985 of 83,166 | Corpus scale |

The allele is `Abat<em2(IMPC)Bay>` (allele accession MGI:6257435, marker accession MGI:2443582), zygosity homozygote, phenotyping centre BCM, procedure Viability Primary Screen, parameters "Homozygous animals viability", "Homozygous females viability" and "Homozygous males viability", p_value 0.0, effect_size 1.0. The 467 statistical results are dominated by Combined SHIRPA and Dysmorphology (79), Gross Morphology Embryo E18.5 (78), Gross Morphology Embryo E12.5 (72), Eye Morphology (36), X-ray (32), Gross Pathology and Tissue Collection (30), Open Field (30), ECG (15), Echo (14), Acoustic Startle and PPI (12), Placenta E12.5 and E18.5 (12 each), DEXA (10), Hematology (8), Grip Strength (7), IPGTT (5), Viability Primary Screen (5). <i class="fa-solid fa-circle-xmark"></i> No electrophysiology, EEG, seizure-susceptibility or chloride-imaging procedure appears anywhere in those 60 procedures.

Three consequences. The line is invisible in PubMed because it was never the subject of a paper, and it was never the subject of a neurological paper because homozygotes die before weaning, which is before the age at which epilepsy mechanisms are normally phenotyped. The rodent chloride switch completes over roughly the first two postnatal weeks, inside the span in which these animals are alive and in which homozygous embryos are already being recovered at E12.5 and E18.5, so the discriminating experiment is feasible rather than hypothetical. And the complete-penetrance perinatal lethality is friction for a purely neurological account. <i class="fa-solid fa-triangle-exclamation"></i> IMPC viability calls are scored on homozygote recovery at weaning and do not report cause of death; the allele construct and background strain were not retrieved. The Alliance of Genome Resources search API returned HTTP 200 with an empty result list for `q=Abat` and is recorded as could-not-verify, not as an absence.

{{figure:plot_5.png|caption=IMPC procedure coverage for Abat-em2(IMPC)Bay (467 statistical results, 60 procedures) against the developmental window in which the hypothesis could be tested. Homozygous embryos are recovered at E12.5 and E18.5 and the animals die preweaning, so the rodent chloride switch (roughly P0 to P14) falls inside their lifespan. No electrophysiology, EEG, seizure or chloride-imaging procedure has been run.}}

---

## Mechanistic model and interpretation

### The causal chain implied by the hypothesis

```dot
digraph seed_hypothesis {
  rankdir=TB;
  node [shape=box, fontsize=10];
  "Biallelic ABAT\nloss of function" -> "GABA-T activity\nabsent from early\ngestation";
  "GABA-T activity\nabsent from early\ngestation" -> "Brain GABA rises\nprenatally";
  "Brain GABA rises\nprenatally" -> "GABA-A receptors\nactivated before\nthe Cl- switch";
  "GABA-A receptors\nactivated before\nthe Cl- switch" -> "GABA-A opening is\ndepolarizing\n(E_GABA > V_rest)" [style=dashed, label="never measured"];
  "GABA-A opening is\ndepolarizing\n(E_GABA > V_rest)" -> "Network\nhyperexcitability" [style=dashed];
  "Network\nhyperexcitability" -> "Neonatal and\ninfantile seizures" [style=dashed];
}
```

| Step | Claim | Status | Evidence |
|---|---|---|---|
| 1 | Biallelic ABAT loss abolishes GABA-T activity | <i class="fa-solid fa-circle-check"></i> Established | [PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/), [PMID: 40414180](https://pubmed.ncbi.nlm.nih.gov/40414180/), [PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/); graded, with residual activity for some missense alleles |
| 2 | ABAT is active in the fetal brain, so GABA rises prenatally | <i class="fa-solid fa-circle-check"></i> Established for expression, inferred for the GABA rise | This run A1 (ABAT above 10 RPKM in 99.1% of 231 prenatal samples); [PMID: 41573381](https://pubmed.ncbi.nlm.nih.gov/41573381/) in-utero abnormality. No prenatal or cord GABA has ever been measured in any patient |
| 3 | The chloride switch is a real developmental transition | <i class="fa-solid fa-circle-check"></i> Established in normal brain | [PMID: 26441542](https://pubmed.ncbi.nlm.nih.gov/26441542/); this run A1 (KCC2 9.37-fold, GABRA2/GABRA1 rho=-0.868) |
| 4 | **GABA-A opening is depolarizing in ABAT-deficient neurons** | <i class="fa-solid fa-circle-question"></i> **Never measured, in any species** | Zero direct evidence. The whole KB basis is one interpretive sentence, [PMID: 20052547](https://pubmed.ncbi.nlm.nih.gov/20052547/). No gramicidin-perforated-patch, chloride-imaging or E_GABA measurement exists for ABAT deficiency |
| 5 | Depolarizing GABA produces network hyperexcitability | <i class="fa-solid fa-circle-xmark"></i> Contradicted by proxy | NKCC1 blockade failed ([PMID: 25765333](https://pubmed.ncbi.nlm.nih.gov/25765333/), [PMID: 26189501](https://pubmed.ncbi.nlm.nih.gov/26189501/), [PMID: 37690372](https://pubmed.ncbi.nlm.nih.gov/37690372/)); GABA-A potentiation worked where NKCC1 blockade did not ([PMID: 33258158](https://pubmed.ncbi.nlm.nih.gov/33258158/)) |
| 6 | Hyperexcitability causes the clinical seizures | <i class="fa-solid fa-circle-xmark"></i> Contradicted in scope | Raising GABA with vigabatrin suppresses infant seizures ([PMID: 11701271](https://pubmed.ncbi.nlm.nih.gov/11701271/), [PMID: 9377291](https://pubmed.ncbi.nlm.nih.gov/9377291/)); seizures are absent in a residual-activity patient ([PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/)); epilepsy persists into adulthood ([PMID: 30644311](https://pubmed.ncbi.nlm.nih.gov/30644311/)) |

Step 4 carries the entire hypothesis and has no evidence of any kind behind it. Steps 1 to 3 are the preconditions and they hold. Steps 5 and 6 are contradicted by the closest available proxies.

### The model the evidence supports

```dot
digraph supported_model {
  rankdir=LR;
  node [shape=box, fontsize=10];
  "Biallelic ABAT\nloss of function" -> "GABA-T activity lost";
  "Biallelic ABAT\nloss of function" -> "ABAT scaffold lost from\nmito nucleoside salvage";

  "GABA-T activity lost" -> "Ambient extracellular\nGABA rises";
  "Ambient extracellular\nGABA rises" -> "Tonic current via\nextrasynaptic GABA-A\n(GABRD)";
  "Ambient extracellular\nGABA rises" -> "Concentration-dependent\ncytotoxicity in deep grey\nand brainstem";
  "Ambient extracellular\nGABA rises" -> "Hypothalamic GABA\naction";

  "Tonic current via\nextrasynaptic GABA-A\n(GABRD)" -> "Hypersomnolence, hypotonia,\nhypoventilation,\nburst suppression";
  "Tonic current via\nextrasynaptic GABA-A\n(GABRD)" -> "Use-dependent GABA-A\nreceptor downregulation";
  "Use-dependent GABA-A\nreceptor downregulation" -> "Reduced inhibitory\nreserve";
  "Reduced inhibitory\nreserve" -> "Seizures";

  "Use-dependent GABA-A\nreceptor downregulation" -> "Arrested GABA-A subunit\nmaturation, excitatory output" [style=dashed];
  "Arrested GABA-A subunit\nmaturation, excitatory output" -> "Seizures" [style=dashed];

  "Concentration-dependent\ncytotoxicity in deep grey\nand brainstem" -> "T2/DWI lesions,\nmovement disorder";
  "Concentration-dependent\ncytotoxicity in deep grey\nand brainstem" -> "Fixed structural damage";
  "Fixed structural damage" -> "Seizures";

  "Hypothalamic GABA\naction" -> "Accelerated growth,\npremature pubarche,\nthermal instability,\ndiabetes insipidus";

  "ABAT scaffold lost from\nmito nucleoside salvage" -> "dNTP pool imbalance";
  "dNTP pool imbalance" -> "mtDNA depletion";
  "mtDNA depletion" -> "Encephalomyopathy,\nperinatal lethality in mouse";
}
```

Three arms run from the same lesion. The GABA arm raises ambient extracellular GABA, which is where ABAT's transcriptional neighbourhood sits (SLC6A1 rank 8, astrocyte panel q=3.9e-04, GABRD top 5.7%). Raised ambient GABA drives tonic current through extrasynaptic GABA-A receptors, which produces the hypersomnolence, hypotonia, central hypoventilation and burst suppression that dominate the phenotype, and which drives use-dependent receptor downregulation. Downregulation reduces inhibitory reserve, which is how seizures arise in a state of GABA excess. The dashed branch is the surviving form of the seed hypothesis, acquired maturational arrest ([PMID: 29460030](https://pubmed.ncbi.nlm.nih.gov/29460030/)), which reaches the same endpoint by a different route and makes different predictions about timing and about whether chloride modulation would help.

The second arm is concentration-dependent cytotoxicity in basal ganglia, thalamus, brainstem tegmentum and dentate nuclei, established by the vigabatrin dose-response (p=0.0028 in 257 patients) and matching the genetic disease anatomically. Fixed structural damage from this arm offers one explanation for epilepsy persisting into adulthood after GABA levels fall.

The third arm is GABA-independent: loss of the ABAT scaffold from mitochondrial nucleoside salvage, dNTP pool imbalance, mtDNA depletion. It has nucleoside-rescue and co-IP perturbation evidence and is the most economical account of complete-penetrance perinatal lethality in `Abat<em2(IMPC)Bay>`. This run's genome-wide test gives it no positive transcriptional support (mitochondrial salvage panel 44th percentile, q=0.56), which does not count against it, since a moonlighting activity need not be transcriptionally co-regulated.

---

## Data and tool use

### Data sources

| # | Source and accession or URI | Version or snapshot | Retrieved | Access status | Query, filters, organism, tissue, assay | Resolved and relevant? |
|---|---|---|---|---|---|---|
| S1 | BrainSpan Atlas of the Developing Human Brain, RNA-Seq Gencode v10 RPKM summarized to genes, `https://www.brainspan.org/api/v2/well_known_file_download/267666525` | Archive `bs.zip` 62,218,535 bytes, sha256 `c0e7293bcffde300272b56643ac17706268f4d4617eb5975f3fe8e2dd38b3b66`, md5 `a35f79af580e4bde5bdfa00e6482885f`; `expression_matrix.csv` 183,262,070 bytes, sha256 `e8d98aa02874f6b12fe7e071f4f88435b88256b6e5c4ba1d799e7b82aad28ee2` | 2026-11-28 | <i class="fa-solid fa-circle-check"></i> Accessed, after one HTTP 504 producing a 132-byte HTML file and a `BadZipFile`, retried successfully | Human, bulk brain, RNA-Seq. 524 samples, 42 donors, 8 pcw to 40 yrs, 26 structures collapsed to 6 region groups. Prenatal subset n=231, neocortex subset n=362. Genome-wide filter: above 1 RPKM in at least 10% of samples, 19,520 of 52,376 rows | Resolved. Relevant to the hypothesis preconditions and to ABAT's normal developmental context. <i class="fa-solid fa-triangle-exclamation"></i> Contains no ABAT-deficient tissue |
| S2 | NCBI ClinVar via E-utilities, `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi` | Live, 2026-11-28 | 2026-11-28 | <i class="fa-solid fa-circle-check"></i> Accessed | `ABAT[gene]`, germline, counts by clinical significance and molecular consequence | Resolved. 926 records: 96 P/LP (26 missense, 14 nonsense, 6 frameshift), 547 VUS, 560 B/LB. Directly relevant to the allelic series |
| S3 | NCBI MedGen via E-utilities | Live, 2026-11-28 | 2026-11-28 | <i class="fa-solid fa-circle-check"></i> Accessed | `"GABA transaminase deficiency"` | Resolved, single concept. Confirms disease-term normalisation |
| S4 | ClinicalTrials.gov API v2, `https://clinicaltrials.gov/api/v2/studies` | API v2, 2026-11-28 | 2026-11-28 | <i class="fa-solid fa-circle-check"></i> Accessed, negative result for the target disease | `query.term="GABA transaminase deficiency"` with `countTotal=true`, totalCount=0; `query.term="ABAT deficiency"`, totalCount=0; positive control `query.term="succinic semialdehyde dehydrogenase deficiency"`, 5 studies (NCT00132366, NCT00246870, NCT03758521, NCT01608178, NCT02019667) | Resolved. The positive control establishes the endpoint discriminates, so the zero is a genuine absence as of 2026-11-28 |
| S5 | IMPC SOLR genotype-phenotype core, `https://www.ebi.ac.uk/mi/impc/solr/genotype-phenotype/select` | Live, 2026-11-28 | 2026-11-28 | <i class="fa-solid fa-circle-check"></i> Accessed, positive result | `q=marker_symbol:"Abat"`, `wt=json`, `rows=50`, fl = marker_symbol, marker_accession_id, allele_symbol, allele_accession_id, zygosity, sex, mp_term_id, mp_term_name, top_level_mp_term_name, parameter_name, procedure_name, p_value, effect_size, phenotyping_center, life_stage_name, pipeline_name. Mouse. Controls: `marker_symbol:"Slc12a5"` (22), `marker_symbol:"Aldh5a1"` (0). Denominator: `mp_term_id:"MP:0011100"` (3,985 of 83,166) | Resolved. numFound=4. Directly relevant: the only genetic animal model of the disease |
| S6 | IMPC SOLR statistical-result core, `https://www.ebi.ac.uk/mi/impc/solr/statistical-result/select` | Live, 2026-11-28 | 2026-11-28 | <i class="fa-solid fa-circle-check"></i> Accessed | Same marker query, faceted on `procedure_name` with `facet.limit=60` | Resolved. numFound=467 across 60 procedures. Establishes which assays have and have not been run |
| S7 | JAX HPO API | Live, 2026-11-28 | 2026-11-28 | <i class="fa-solid fa-circle-check"></i> Accessed | Disease and gene term lookup for ABAT deficiency | Resolved. Used for ontology-term orientation only. No quantitative claim rests on it |
| S8 | Alliance of Genome Resources search API | Live, 2026-11-28 | 2026-11-28 | <i class="fa-solid fa-triangle-exclamation"></i> **Could not verify** | `q=Abat` | HTTP 200 with an empty result list. Recorded as could-not-verify and not as an absence. Not used to support any claim |
| S9 | GenCC | 2026-11-28 | 2026-11-28 | <i class="fa-solid fa-circle-xmark"></i> **Could not verify (HTTP 404)** | Gene-disease validity for ABAT | Endpoint did not resolve. No claim is made in either direction about GenCC content |
| S10 | EBI Expression Atlas E-MTAB-6814 | 2026-11-28 | 2026-11-28 | <i class="fa-solid fa-circle-xmark"></i> **Failed (HTTP 404)** | Intended as a developmental expression cross-check | Did not resolve. <i class="fa-solid fa-triangle-exclamation"></i> **Declared fallback:** the analysis was moved to BrainSpan (S1). Flagged `fallback_occurred: true` in MANIFEST.yaml |
| S11 | PubMed via `search_pubmed` | Live, iterations 1 to 5, 2026-11-28 | 2026-11-28 | <i class="fa-solid fa-circle-check"></i> Accessed | About 30 queries across ABAT deficiency, vigabatrin imaging, bumetanide and NEMO, SSADH receptor downregulation, chloride switch, tonic GABA, mtDNA depletion. 53 papers retrieved with full abstracts | Resolved. All verbatim snippets in this report were validated against stored abstracts |

<i class="fa-solid fa-triangle-exclamation"></i> **Not queried in this run:** MGI (beyond the accessions surfaced by IMPC), ClinGen, Monarch Initiative, DECIPHER, gnomAD, GEO, ArrayExpress beyond S10, and any single-nucleus human brain atlas. Their silence is not evidence and is recorded as unverified.

### Analyses

| ID | Input | Method | Output | Outcome | Limitations |
|---|---|---|---|---|---|
| **A1** | S1 BrainSpan, 524 samples | Region grouping (26 structures to 6 groups), prenatal and postnatal split, Mann-Whitney U, Cohen's d, Spearman against log10 post-conceptional days, 31 genes | `tables/brainspan_neocortex_by_age.csv`, `tables/brainspan_regional_summary.csv`, `figures/fig1_developmental_trajectories.png`; code `code/01`-`code/04` | <i class="fa-solid fa-circle-check"></i> **Succeeded** | Bulk tissue. Transcript is a poor proxy for E_GABA. Donor-level non-independence not modelled (multiple regions per donor) |
| **A2** | S1 prenatal subset, n=231 | OLS residualisation of log2(RPKM+1) on log10 age, sample-level partial Spearman of ABAT and (GAD1+GAD2)/ABAT against the NKCC1/KCC2 ratio, regional Spearman at n=6 | `tables/prenatal_regional_mismatch.csv`, `figures/fig2_regional_prenatal_mismatch.png`; code `code/05` | <i class="fa-solid fa-circle-check"></i> **Succeeded** | The regional test (n=6) is underpowered and reported as non-significant (rho=-0.600, p=0.208). The sample-level test is the interpretable one |
| **A3** | S1, 524 samples, 31 curated marker genes in 7 panels | Age-adjusted partial Spearman against ABAT, Benjamini-Hochberg over 31 tests, panel means | `tables/abat_celltype_coexpression.csv`, `figures/fig3_celltype_coexpression_panels.png`; code `code/06`-`code/07` | <i class="fa-solid fa-circle-check"></i> **Succeeded** | Candidate-gene design, superseded in rigour by A4. Bulk co-expression cannot assign ABAT to a cell type |
| **A4** | S1 full 52,376-row matrix | Filter to 19,520 genes (above 1 RPKM in at least 10% of samples), log2(RPKM+1), vectorised OLS residualisation on log10 age, rank transform, Pearson on ranks, t-approximation p-values, empirical null, Mann-Whitney panel rank enrichment (one-sided, `method="asymptotic"`, BH over 6 panels) | `tables/abat_genomewide_coexpr_top200.csv`, `tables/abat_genomewide_coexpr_bottom100.csv`, `tables/abat_genomewide_rho_null_summary.csv`, `tables/abat_panel_rank_enrichment.csv`, `figures/fig4_genomewide_null_and_enrichment.png`; code `code/08_genomewide_coexpression.py` | <i class="fa-solid fa-circle-check"></i> **Succeeded and replay-verified** | Same bulk-tissue caveat. No ABAT-deficient tissue. `method="asymptotic"` was required: scipy's default `"auto"` attempts an exact Mann-Whitney for small panels against 19,512 background values and exceeded the 60 s executor timeout |
| **A5** | S2, S3, S4, S7, S9 live APIs | Dated HTTP queries with recorded parameters and response counts, positive and negative controls on S4 | `logs/db_query_log.json`; code `code/01_preflight_environment_and_apis.py` | <i class="fa-solid fa-scale-balanced"></i> **Partial** | S9 (GenCC) returned HTTP 404 and is labelled could-not-verify. Not replayable, since live databases change |
| **A6** | S11 PubMed | Literature search for an Abat-null animal model across 4 iterations | Recorded in `logs/executed_cells.jsonl`, flagged `searched_no_usable_result` and explicitly `unverified at the database level` | <i class="fa-solid fa-circle-xmark"></i> **Searched, no usable result. SUPERSEDED by A7** | <i class="fa-solid fa-triangle-exclamation"></i> This analysis reached the wrong conclusion. A literature-only search was the wrong instrument for a database-level question. Retained in MANIFEST.yaml with `superseded_by: A7` and the top-level flag `prior_negative_corrected: true` rather than deleted |
| **A7** | S5, S6, S8 | IMPC SOLR queries with field selection, procedure faceting, positive control (Slc12a5), negative control (Aldh5a1) and corpus denominator (MP:0011100) | `logs/model_organism_query_log.json`, `figures/fig5_abat_null_mouse_window.png`; code `code/09_impc_model_organism_queries.py` | <i class="fa-solid fa-circle-check"></i> **Succeeded** | IMPC viability is scored on homozygote recovery at weaning and does not report cause of death. Allele construct and background strain not retrieved. S8 returned empty and is recorded as could-not-verify |

**Analyses proposed and not performed**, stated here so that no proposal is mistaken for a result: single-nucleus RNA-seq cell-type assignment of ABAT (`not_produced`, no dataset accessed); any analysis of ABAT-deficient human tissue or iPSC-derived neurons (`missing`, none located in any source accessed); any quantitative correlation between measured residual ABAT activity and seizure status across the reported cohort (`not_produced`, the per-patient activity values were not retrieved).

### Environment and replay

Python executor, allowed imports: pandas, numpy, scipy, matplotlib, seaborn, statsmodels, sklearn, math, statistics, collections, itertools, functools, operator, datetime, time, re, json, os, requests, networkx, scanpy, anndata, h5py. Exact versions are recorded in `env/environment.txt`. No random seeds are needed: every method is rank correlation, OLS residualisation or Mann-Whitney, with no sampling or stochastic initialisation. This determinism statement is recorded in MANIFEST.yaml.

**Replay verification** (`logs/replay_verification.txt`): A4, the analysis carrying the heaviest inferential weight, was re-executed end to end from `bs/expression_matrix.csv` in 9.3 s. 19,520 genes in both runs, gene ordering identical, maximum absolute difference in rho 2.964e-08, ALDH5A1 rank 23 and SLC6A1 rank 8 reproduced exactly. **Verdict: PASS.** Scope is declared **partial**: A1 to A3 were not replayed (deterministic, outputs checksummed), and A5 and A7 are not replayable because they issue live queries against databases that change.

### Artifact bundle

`kb/hypotheses/GABA_Aminotransaminase_Deficiency/developmental_depolarizing_gaba/openscientist_artifacts`, 29 files, 28 checksummed, both YAML files validated by `yaml.safe_load`.

`MANIFEST.yaml` (schema_version 1) has 14 top-level sections: target, status_flags, external_inputs_not_bundled, analyses (A1 to A7), replay_verification, environment, execution_log, claim_to_artifact_links, missing_or_external_artifacts, artifacts (per-file byte counts and SHA-256). Status flags: `data_source_accessed: true`, `analysis_executed: true`, `fallback_occurred: true` (E-MTAB-6814 HTTP 404, fell back to BrainSpan), `disease_tissue_analysed: false`, `prior_negative_corrected: true`, `controlled_or_patient_level_data_included: false`, `credentials_or_signed_urls_included: false`, `large_raw_downloads_included: false`, `replay_verified: true`.

Contents: `code/01_preflight_environment_and_apis.py` through `code/09_impc_model_organism_queries.py`; `env/environment.txt`; `figures/fig1` to `fig5`; `inputs/external_inputs.yaml`; `logs/db_query_log.json`, `logs/executed_cells.jsonl` (all 19 code cells verbatim with descriptions), `logs/model_organism_query_log.json`, `logs/replay_verification.txt`; 8 derived tables.

**Deliberately not bundled, recorded by URI and checksum in `inputs/external_inputs.yaml`:** `bs.zip` (62,218,535 bytes) and `bs/expression_matrix.csv` (183,262,070 bytes), both recoverable from the BrainSpan URI in S1.

**Declared missing or external:** single-nucleus human brain data (`not_produced`); ABAT-deficient human tissue or iPSC line (`missing`); neurophenotyping of `Abat<em2(IMPC)Bay>` (`missing`, feasible and never performed); iteration-4 transcript (`external`); raw BrainSpan download (`external`).

<i class="fa-solid fa-triangle-exclamation"></i> `disease_tissue_analysed: false` is the single most important declaration in the manifest. No ABAT-deficient human or animal tissue exists in any source accessed, so all four transcriptomic analyses test the preconditions of the hypothesis and ABAT's normal developmental context, and none of them measures the disease state.

---

## Limitations and knowledge gaps

### Limitations of this run

1. **No disease tissue was analysed.** Every computational result tests preconditions or ABAT's normal context. None measures an ABAT-deficient brain. This is the ceiling on all computational claims here.
2. **Transcript is a poor proxy for chloride reversal potential.** KCC2 transport capacity depends on protein level, trafficking and phosphorylation. The BrainSpan indices define a window qualitatively and cannot date the functional switch.
3. **Bulk tissue cannot assign a cell type.** The co-expression results index shared developmental regulation. A single-nucleus dataset would be needed to say whether ABAT is astrocytic, neuronal or both, and none was accessed.
4. **Donor-level non-independence** was not modelled. 524 samples come from 42 donors with multiple regions each, so nominal p-values on sample-level tests are anticonservative.
5. **A literature-only absence was the wrong instrument.** Analysis A6 concluded from four iterations of PubMed searching that no Abat-null animal exists. A single IMPC query showed otherwise. The claim is retained in the manifest with `superseded_by: A7` rather than removed, because the error is itself a curation lesson: model-organism absence requires a model-organism database query.
6. **Several databases were never queried**: MGI directly, ClinGen, Monarch, DECIPHER, gnomAD, GEO. Their silence is unverified and is not used as evidence.

### Knowledge gaps

**G1. E_GABA has never been measured in an ABAT-deficient neuron.** Scope: the load-bearing causal step (chain step 4). Why it matters: without it the hypothesis has no direct evidence in any species. What was checked: PubMed across 5 iterations; IMPC statistical-result core, 467 records across 60 procedures for `Abat<em2(IMPC)Bay>` on 2026-11-28, containing no electrophysiology, EEG, seizure-susceptibility or chloride-imaging procedure. Resolution: gramicidin-perforated-patch recording of E_GABA in `Abat<em2(IMPC)Bay>` homozygotes at P5 to P10 against littermate controls (test T1).

**G2. Brain GABA has never been measured prenatally in ABAT deficiency.** Scope: chain step 2. Why it matters: the seed claim is specifically about prenatal exposure, and the only quantitative measurement in the seed paper is postnatal and in basal ganglia. What was checked: PubMed; the longitudinal series ([PMID: 29478219](https://pubmed.ncbi.nlm.nih.gov/29478219/)) begins at 1 to 2 years. Resolution: fetal MRS where a sibling-informed prenatal diagnosis is available, or amniotic-fluid 2-pyrrolidinone and succinimide ([PMID: 31133775](https://pubmed.ncbi.nlm.nih.gov/31133775/)).

**G3. Whether the chloride switch is itself perturbed by chronic GABA excess.** Scope: distinguishes the seed's pre-existing window from acquired maturational arrest. Why it matters: these two models predict opposite timing and different treatments. What was checked: [PMID: 29460030](https://pubmed.ncbi.nlm.nih.gov/29460030/) reports GABA-A transcripts remaining "largely immature" in `aldh5a1-/-` brain, and no KCC2 or NKCC1 protein or E_GABA time course in either disorder was retrieved. Resolution: KCC2 and NKCC1 protein and phospho-KCC2 western blot plus E_GABA across P0 to P21 in `Abat<em2(IMPC)Bay>`.

**G4. The genotype-phenotype relationship between residual ABAT activity and seizure status.** Scope: patient stratification. Why it matters: one residual-activity patient has no seizures ([PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/)) and the seed index patient may have carried a residual-activity allele ([PMID: 40414180](https://pubmed.ncbi.nlm.nih.gov/40414180/)), so the two cases conflict unless activity is quantified. What was checked: ClinVar `ABAT[gene]` on 2026-11-28, 96 P/LP against 547 VUS, so the allelic series is small and VUS-dominated. Resolution: run the two-arm cell assay of [PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/) on every reported allele and correlate GABA-T activity with seizure status (test T3).

**G5. Which arm of the lesion causes the seizures.** Scope: GABA against mitochondrial nucleoside salvage. Why it matters: ABAT has two functions and both are lost together in patients. What was checked: direct perturbation evidence exists for the mitochondrial arm ([PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/)); this run's genome-wide test found no transcriptional co-regulation of the salvage panel (44th percentile, q=0.56), which neither supports nor refutes it. Resolution: separation-of-function alleles, one preserving transaminase activity and one preserving scaffold function (test T4).

**G6. The mechanism of vigabatrin-associated brain abnormality.** Scope: a treatment-mechanism unknown tied directly to this hypothesis. Why it matters: VABAM is the closest available model of GABA-excess tissue injury and it affects the same structures as the genetic disease, dose-dependently ([PMID: 28230253](https://pubmed.ncbi.nlm.nih.gov/28230253/)). What was checked: PubMed. The primary reports describe the lesion as reversible and possibly osmotic or myelin-related and do not establish a mechanism. Resolution: regional histology and water-content measurement in vigabatrin-treated rodent pups.

**G7. No registered trial exists for this disease.** Scope: source-level absence. Database: ClinicalTrials.gov API v2, queries `query.term="GABA transaminase deficiency"` and `query.term="ABAT deficiency"` with `countTotal=true`, search date 2026-11-28, both totalCount=0, positive control "succinic semialdehyde dehydrogenase deficiency" returning 5 studies. Why it matters: the two assays that would most directly discriminate the hypotheses, cortical excitability by TMS and GABA-A receptor PET, have already been run in SSADH deficiency and never in ABAT deficiency.

**G8. GenCC gene-disease validity for ABAT is unverified.** Scope: source-level. Status: HTTP 404 on 2026-11-28, labelled unverified and not absent. No claim about GenCC content is made in either direction.

**G9. Whether ABAT is astrocytic, neuronal or both in human brain.** Scope: cell-type assignment of the lesion. Why it matters: an astrocytic lesion predicts raised ambient GABA and tonic inhibition; a neuronal lesion predicts intracellular GABA accumulation with different consequences. What was checked: this run's bulk co-expression places ABAT with both GABAergic neuron markers (GAD1 rank 59) and astrocyte markers (AQP4 rank 558), which bulk data cannot resolve. No single-nucleus dataset was accessed, so this is declared `not_produced` rather than negative.

---

## Alternative models

| Model | Relation to the seed hypothesis | Evidence | Assessment |
|---|---|---|---|
| **M1. Raised ambient GABA drives tonic inhibition through extrasynaptic GABA-A** | Alternative at the receptor step, upstream of M2 | This run: ABAT co-expresses with SLC6A1 (rank 8 of 19,520), astrocyte markers (q=3.9e-04) and GABRD (top 5.7%). GAT-1 "controls concentration of GABA molecules by removing them from extracellular space" ([PMID: 32761409](https://pubmed.ncbi.nlm.nih.gov/32761409/)); extrasynaptic GABA-A receptors mediate a "nonsynaptic form of tonic inhibition in hippocampal pyramidal neurons" ([PMID: 38624275](https://pubmed.ncbi.nlm.nih.gov/38624275/)). Explains hypersomnolence, hypotonia, hypoventilation and burst suppression | <i class="fa-solid fa-circle-check"></i> Best fit to the dominant phenotype. Does not by itself explain the seizures |
| **M2. Use-dependent GABA-A and GABA-B receptor downregulation** | Alternative named in the seed YAML, downstream of M1 | Direct human flumazenil-PET and TMS plus mouse binding and electrophysiology in SSADH deficiency ([PMID: 19172412](https://pubmed.ncbi.nlm.nih.gov/19172412/), [PMID: 21664777](https://pubmed.ncbi.nlm.nih.gov/21664777/)); human postmortem 14 of 15 GABA-A subunits dysregulated, 7.7 to 9.9-fold in epsilon, theta, rho1, rho2 ([PMID: 33557678](https://pubmed.ncbi.nlm.nih.gov/33557678/)); large enough to constrain enzyme-replacement design ([PMID: 33624531](https://pubmed.ncbi.nlm.nih.gov/33624531/)); peripheral replication in retina ([PMID: 19484191](https://pubmed.ncbi.nlm.nih.gov/19484191/)) | <i class="fa-solid fa-circle-check"></i> Best-supported competitor. Explains seizures in a state of GABA excess and predicts the flumazenil response. <i class="fa-solid fa-triangle-exclamation"></i> All direct evidence is in ALDH5A1 and not ABAT |
| **M3. Acquired arrest of GABA-A receptor maturation** | A reframing of the seed hypothesis with the causal arrow reversed, downstream of M1 and M2 | "transcripts encoding GABAA receptors are down-regulated and may remain largely immature in aldh5a1-/- brain, characterized by excitatory as opposed to inhibitory outputs... agents altering chloride channel activity may be therapeutically relevant" ([PMID: 29460030](https://pubmed.ncbi.nlm.nih.gov/29460030/)) | <i class="fa-solid fa-lightbulb"></i> The surviving form of the seed idea. GABA excess causes the immature state instead of exploiting a pre-existing one. Predicts late-onset rather than prenatal depolarizing GABA, and predicts chloride modulation could still help |
| **M4. mtDNA depletion through loss of ABAT's nucleoside-salvage scaffold** | Parallel, GABA-independent mechanism from the same gene | Nucleoside rescue and co-IP ([PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/)); ABAT listed with TK2, DGUOK, SUCLA2, SUCLG1, MPV17 ([PMID: 27906631](https://pubmed.ncbi.nlm.nih.gov/27906631/)); vigabatrin phenocopies it in photoreceptors. Most economical account of the complete-penetrance perinatal lethality of `Abat<em2(IMPC)Bay>` | <i class="fa-solid fa-circle-check"></i> Has direct perturbation evidence. <i class="fa-solid fa-triangle-exclamation"></i> No transcriptional support from this run's genome-wide test (q=0.56), which is uninformative for a moonlighting activity |
| **M5. Concentration-dependent GABA cytotoxicity in deep grey and brainstem** | Parallel mechanism, upstream of acquired structural epilepsy | Dose-dependent VABAM, 7 of 22 against 0 of 56, peak-dose p=0.0028 in 257 patients ([PMID: 18783433](https://pubmed.ncbi.nlm.nih.gov/18783433/), [PMID: 28230253](https://pubmed.ncbi.nlm.nih.gov/28230253/)); "apparent cytotoxic effect on basal ganglia could simulate metabolic/mitochondrial diseases" ([PMID: 28169412](https://pubmed.ncbi.nlm.nih.gov/28169412/)); matching anatomy in the genetic disease ([PMID: 29478219](https://pubmed.ncbi.nlm.nih.gov/29478219/)) | <i class="fa-solid fa-circle-check"></i> Explains the imaging phenotype and the movement disorder. Fixed damage from this arm offers one account of epilepsy persisting past the switch. The mechanism itself is unresolved (G6) |
| **M6. Silencing of inhibitory interneurons by GABA autoinhibition** | Alternative named in the seed YAML | <i class="fa-solid fa-circle-question"></i> No direct evidence retrieved for or against in either ABAT or ALDH5A1 deficiency across about 30 PubMed queries | Untested. Should be recorded as a gap and not as a refuted competitor |

---

## Proposed follow-up experiments and actions

### <i class="fa-solid fa-flask"></i> T1. E_GABA in the Abat-null mouse (highest priority)

Model: `Abat<em2(IMPC)Bay>` homozygotes (MGI:6257435), which survive to weaning, against littermate heterozygotes and wild type. Sample: acute hippocampal CA3 and neocortical layer 2/3 slices at P2, P5, P8, P12 and P18, spanning the rodent chloride switch. Assay: gramicidin-perforated-patch recording of E_GABA under local muscimol puff, plus cell-attached recording of GABA-evoked firing direction. Perturbation: bath bumetanide (10 µM) on a subset.

Expected result if the seed hypothesis holds: E_GABA is depolarized relative to resting potential in `Abat-/-` neurons at ages at which it is already hyperpolarizing in wild type, with bumetanide reversing the shift. Expected result if M1 or M2 hold: E_GABA is unchanged or hyperpolarized relative to wild type, with reduced GABA-A current amplitude. Expected result if M3 holds: E_GABA is normal early and becomes abnormal after prolonged GABA exposure.

<i class="fa-solid fa-lightbulb"></i> This is the single experiment that converts the hypothesis from untested to resolved, it uses a line that already exists, and nothing like it appears among the 467 IMPC results for this allele.

### <i class="fa-solid fa-flask"></i> T2. Seizure susceptibility and EEG in the Abat-null mouse before weaning

Model: the same line. Assay: continuous video-EEG from P5 to P18 with cortical and hippocampal depth electrodes, plus flurothyl or hyperthermia seizure-threshold testing at P10 and P15. Perturbation arms: vehicle, a bumetanide prodrug (DIMAEB or bumepamine, given that free bumetanide penetrates poorly, [PMID: 33140458](https://pubmed.ncbi.nlm.nih.gov/33140458/), [PMID: 33955541](https://pubmed.ncbi.nlm.nih.gov/33955541/)), and flumazenil.

Expected if the seed hypothesis holds: spontaneous seizures before P14, a lowered threshold, and a response to NKCC1 blockade that disappears after the switch. Expected if M2 holds: seizures emerging later and worsening with age as receptor downregulation accumulates, with a flumazenil response and no bumetanide response. <i class="fa-solid fa-triangle-exclamation"></i> The preweaning lethality constrains the recording window, which must be planned around it rather than discovered during the study.

### <i class="fa-solid fa-vial"></i> T3. Residual-activity stratification across the reported allelic series

Stratification: all reported ABAT patients, grouped by predicted genotype class (null/null, null/missense, missense/missense). Assay: the two-arm cell-based system of [PMID: 27903293](https://pubmed.ncbi.nlm.nih.gov/27903293/), measuring GABA transaminase activity and mtDNA copy number for each allele in HEK-293 or patient fibroblasts, cross-referenced to the 10-variant biochemical classification of [PMID: 40414180](https://pubmed.ncbi.nlm.nih.gov/40414180/). Biomarkers: CSF GABA, plasma and urine 2-pyrrolidinone and succinimide, CSF homocarnosine ([PMID: 29480352](https://pubmed.ncbi.nlm.nih.gov/29480352/), [PMID: 31133775](https://pubmed.ncbi.nlm.nih.gov/31133775/)). Outcome: seizure presence, age at onset, EEG pattern.

Expected if seizure risk is dose-dependent: a monotonic relationship between measured residual transaminase activity and seizure status, with the non-seizing patient at the high-activity end. Expected if the developmental window is the explanatory variable: no relationship, since all patients share the window. This test also separates the two arms of the lesion, by asking whether neurological severity tracks the GABA measurement, the mtDNA measurement, or both (G5).

### <i class="fa-solid fa-dna"></i> T4. Separation-of-function alleles

Model: knock-in mice carrying an ABAT allele that abolishes transaminase activity while preserving the nucleoside-salvage scaffold, and a second that preserves transaminase activity while disrupting the salvage interaction identified by co-IP in [PMID: 25738457](https://pubmed.ncbi.nlm.nih.gov/25738457/). Readouts: survival to weaning, brain GABA, mtDNA copy number, EEG, E_GABA. Expected: if perinatal lethality tracks the salvage allele and seizures track the transaminase allele, the two arms are separable and the KB should carry them as distinct pathophysiology branches.

### <i class="fa-solid fa-brain"></i> T5. Flumazenil-PET and TMS in ABAT deficiency patients

Assay: `[11C]`flumazenil PET for GABA-A binding and paired-pulse TMS for GABA-A and GABA-B mediated cortical inhibition, in the same protocol used in SSADH deficiency ([PMID: 19172412](https://pubmed.ncbi.nlm.nih.gov/19172412/)). Cohort: all reachable ABAT-deficient patients old enough to cooperate with TMS, with an age-matched control group. Expected if M2 holds: reduced flumazenil binding and reduced TMS-measured inhibition, matching SSADH deficiency. Expected if the seed hypothesis holds: binding is near normal and the abnormality is in the direction of the GABA-A effect and not in receptor density.

This is the most directly translatable test, because both assays are already validated in the sibling disorder and ClinicalTrials.gov returned zero registered studies of any kind for this disease (G7).

### <i class="fa-solid fa-microscope"></i> T6. Cell-type assignment of ABAT in developing human brain

Data: a single-nucleus RNA-seq atlas of prenatal and early-postnatal human cortex. Analysis: ABAT expression by cell class (astrocyte, GABAergic neuron, excitatory neuron, OPC), compared against SLC6A1, SLC1A3 and GAD1. Expected if M1 holds: ABAT is enriched in astrocytes alongside SLC6A1, consistent with a lesion in the ambient-GABA compartment. <i class="fa-solid fa-triangle-exclamation"></i> No such dataset was accessed in this run, so this is a proposal and nothing in this report depends on its outcome.

---

## Curation leads

All items below are **leads requiring curator verification** and not confirmed KB entries.

### Candidate status change

**C1.** Retain `developmental_depolarizing_gaba` as **ALTERNATIVE**, with an explicit strength annotation of **weakly supported**, and add a note that the seed evidence item is an author interpretation of a single postnatal MRS measurement with no prenatal measurement.

**C2.** Split the entry. Create a separate hypothesis, provisionally `acquired_gabaa_maturational_arrest`, for the model in which chronic GABA excess holds GABA-A receptors in an immature, excitatory-capable configuration ([PMID: 29460030](https://pubmed.ncbi.nlm.nih.gov/29460030/)). It is a consequence of the disease, where the seed claims a pre-existing developmental state. They predict opposite timing and imply different treatments, so merging them loses the distinction that matters clinically.

**C3.** Consider promoting the receptor-downregulation competitor to a first-class hypothesis entry with its own evidence list, since it currently appears only as a phrase in the seed description while carrying direct human neurophysiological evidence in the sibling disorder.

### Candidate evidence references with verbatim snippets to verify

| Reference | Stance | Snippet to verify against the abstract |
|---|---|---|
| PMID:27903293 | REFUTE / DIRECT / HUMAN_CLINICAL | "At age 18 months, the subject's clinical presentation was still milder than all previously reported patients and, most notably, did not include seizures." |
| PMID:11701271 | REFUTE / INDIRECT / HUMAN_CLINICAL | "Vigabatrin (VGB) was found to be an effective anti-epileptic drug to reduce infantile spasms in about 50% of patients and it has been found most effective in infantile spasms due to tuberous sclerosis (TSC) in which up to 95% of infants had complete cessation of their spasms." |
| PMID:9377291 | REFUTE / INDIRECT / HUMAN_CLINICAL | "Following the introduction of VGB, 13 patients became seizure free, a special efficacy in one case of tuberous sclerosis." |
| PMID:18783433 | QUALIFY / INDIRECT / HUMAN_CLINICAL | "we detected new and reversible basal ganglia, thalamic, brainstem, or dentate nucleus abnormalities in 7 of 22 (32%) patients treated with vigabatrin"; "All affected patients were treated for infantile spasms; none of 56 patients with infantile spasms who were not treated with vigabatrin showed the same abnormalities." |
| PMID:28230253 | QUALIFY / INDIRECT / HUMAN_CLINICAL | "Risk of asymptomatic VABAM was dose-dependent, as peak (but not cumulative) VGB dosage was strongly associated with asymptomatic VABAM (p = 0.0028)." |
| PMID:25765333 | REFUTE / INDIRECT / HUMAN_CLINICAL | "Preclinical data suggest that the loop-diuretic bumetanide might be an effective treatment for neonatal seizures. We aimed to assess dose and feasibility of intravenous bumetanide as an add-on to phenobarbital for treatment of neonatal seizures." |
| PMID:27147965 | REFUTE / INDIRECT / REVIEW | "The diuretic bumetanide failed to treat acute seizures due to hypoxic ischemic encephalopathy (HIE) in newborn babies and was associated with hearing loss (NEMO trial, Pressler et al., 2015)." |
| PMID:26189501 | REFUTE / INDIRECT / HUMAN_CLINICAL | "No relationship was found between bumetanide exposure and its efficacy (reduction in seizure burden) or its toxicity (hearing loss)." |
| PMID:37690372 | REFUTE / INDIRECT / REVIEW | "The two human studies (n = 57) did not show the benefits of bumetanide as an add-on agent to phenobarbital in their primary analyses, but one study reported benefit on post-hoc analysis." |
| PMID:19172412 | COMPETING / DIRECT / MIXED | "Binding and electrophysiological studies demonstrate use-dependent downregulation of GABA(A) and (B) receptors in the mutant mouse. Translational human studies similarly reveal downregulation of GABAergic activity in patients, utilizing flumazenil-PET and transcranial magnetic stimulation for GABA(A) and (B) activity, respectively." |
| PMID:33557678 | COMPETING / DIRECT / HUMAN_POSTMORTEM | "Evaluation of gene expression (RT2 Profiler PCR Arrays, GABA, glutamate; Qiagen) revealed dysregulation in 14/15 GABAA receptor subunits in cerebellum, parietal, and frontal lobes with the most significant downregulation in ∊, θ, ρ1, and ρ2 subunits (7.7-9.9-fold)." |
| PMID:29460030 | SUPPORT (reframed) / INDIRECT / MODEL_ORGANISM | "Gene expression analyses have revealed that transcripts encoding GABAA receptors are down-regulated and may remain largely immature in aldh5a1-/- brain, characterized by excitatory as opposed to inhibitory outputs, the latter being the expected action in the mature central nervous system. This indicates that agents altering chloride channel activity may be therapeutically relevant in SSADHD." |
| PMID:33624531 | COMPETING / INDIRECT / REVIEW | "Specifically, a profound use-dependent downregulation of GABAA receptors in SSADHD indicates a risk that any sudden SSADH restoration might diminish GABAergic tone and provoke seizures." |
| PMID:25738457 | COMPETING (parallel) / DIRECT / IN_VITRO | "We report an essential role for ABAT in a seemingly unrelated pathway, mitochondrial nucleoside salvage, and demonstrate that mutations in this enzyme cause an autosomal recessive neurometabolic disorder and mtDNA depletion syndrome (MDS)." |
| PMID:30644311 | REFUTE / INDIRECT / HUMAN_CLINICAL | "We report 2 affected siblings in adolescence and adulthood, both with profound developmental impairment, intractable epilepsy, movement disorder, and behavioral fluctuations." |
| PMID:28411234 | QUALIFY / DIRECT / HUMAN_CLINICAL | "All patients presented with neonatal or early infantile-onset encephalopathy; other features were hypotonia, hypersomnolence, epilepsy, choreoathetosis, and accelerated linear growth." |
| PMID:41573381 | QUALIFY / DIRECT / HUMAN_CLINICAL | "At birth, she presented with hypotonia, hypersomnolence, decreased level of consciousness, central hypoventilation, non-epileptic myoclonus, seizures, and neurogenic diabetes insipidus."; "We report a case of a newborn female born to a G10P5 mother, with abnormal fetal movements and polyhydramnios in utero." |
| PMID:29478219 | SUPPORT (partial) / INDIRECT / HUMAN_CLINICAL | "Using proton magnetic resonance spectroscopy, GABA levels in the basal ganglia were shown to be markedly elevated at the age of 1-2 years, and subsequently decreased with increasing age (toward 5 years)." |
| PMID:40414180 | QUALIFY / DIRECT / IN_VITRO | "variants exhibiting moderate structural and catalytic defects maintaining substantial transaminase activity (p.R92Q, p.F213C, p.G465D, and p.G465R)" |
| PMID:20052547 | Existing seed item, add context | "For (1)H-MRS, locations were placed in the semioval center and the basal ganglia."; "(1)H-MRS analysis revealed an elevated GABA concentration in the basal ganglia (2.9 mmol/l)." Curator note: the anatomical site weakens the inference, since basal ganglia is among the most chloride-mature prenatal regions in BrainSpan |
| PMID:31133775 | Background / biomarker | "these data demonstrate the power of combining broad scale genotyping and phenotyping technologies to diagnose inherited neurometabolic disorders and support the use of metabolic phenotyping of plasma to screen for GABA-transaminase deficiency" |

### Candidate pathophysiology nodes

`ABAT loss of function`, `GABA transaminase activity loss`, `mitochondrial nucleoside salvage scaffold loss`, `elevated ambient extracellular GABA`, `tonic current through extrasynaptic GABA-A receptors`, `use-dependent GABA-A receptor downregulation`, `arrested GABA-A subunit maturation`, `deep grey and brainstem cytotoxicity`, `dNTP pool imbalance`, `mtDNA depletion`, `hypothalamic GABA action`, `reduced inhibitory reserve`, `seizures`, `hypersomnolence and depressed consciousness`, `burst-suppression EEG`, `central hypoventilation`, `choreoathetosis`, `accelerated linear growth`.

### Candidate edges with directness

| Source | Target | Directness | Supporting reference |
|---|---|---|---|
| ABAT loss of function | GABA transaminase activity loss | DIRECT | PMID:25738457, PMID:40414180 |
| ABAT loss of function | mitochondrial nucleoside salvage scaffold loss | DIRECT | PMID:25738457 |
| GABA transaminase activity loss | elevated ambient extracellular GABA | DIRECT | PMID:20052547, PMID:29478219, PMID:31133775 |
| elevated ambient extracellular GABA | tonic current through extrasynaptic GABA-A | INFERRED | PMID:38624275, PMID:32761409, plus this run's co-expression (GABRD top 5.7%) |
| tonic current through extrasynaptic GABA-A | hypersomnolence, hypotonia, hypoventilation, burst suppression | INFERRED | PMID:28411234, PMID:41573381 |
| tonic current through extrasynaptic GABA-A | use-dependent GABA-A receptor downregulation | DIRECT in ALDH5A1, INFERRED in ABAT | PMID:19172412, PMID:21664777, PMID:33557678 |
| use-dependent GABA-A receptor downregulation | reduced inhibitory reserve, then seizures | INFERRED | PMID:33624531 |
| use-dependent GABA-A receptor downregulation | arrested GABA-A subunit maturation, excitatory output | INFERRED | PMID:29460030 |
| elevated ambient extracellular GABA | deep grey and brainstem cytotoxicity | INFERRED from the pharmacological phenocopy | PMID:18783433, PMID:28230253, PMID:28169412 |
| mitochondrial nucleoside salvage scaffold loss | dNTP pool imbalance, then mtDNA depletion | DIRECT | PMID:25738457, PMID:27906631 |
| elevated ambient extracellular GABA | hypothalamic GABA action, then neuroendocrine features | INFERRED | PMID:27376954, PMID:41573381 |
| **elevated ambient extracellular GABA** | **depolarizing GABA-A response in immature neurons** | <i class="fa-solid fa-circle-question"></i> **UNCONFIRMED, no evidence in any species** | Seed claim only, PMID:20052547 |

### Candidate ontology terms

Cell types (CL): astrocyte `CL:0000127`, GABAergic neuron `CL:0000617`, glutamatergic neuron `CL:0000679`, neural progenitor cell `CL:0011020`.
Biological processes (GO): gamma-aminobutyric acid catabolic process `GO:0009448`, gamma-aminobutyric acid signaling pathway `GO:0007214`, gamma-aminobutyric acid transport `GO:0015812`, chloride transmembrane transport `GO:1902476`, regulation of membrane potential `GO:0042391`, mitochondrial DNA replication `GO:0006264`, pyrimidine nucleotide salvage `GO:0008655`.
Mouse phenotype (MP): preweaning lethality complete penetrance `MP:0011100`.
Disease: OMIM 613163.

### Candidate `knowledge_gaps` entries

Nine gaps, G1 to G9 as set out above, each with scope, what was checked (including database, query, filters and search date for every negative), and the experiment that would resolve it. The three that most need curator attention are G1 (the load-bearing causal step has never been measured in any species, with the IMPC procedure inventory as the evidence that it has not), G4 (the conflict between the seizure-free residual-activity patient and the possibly-residual-activity seed index patient), and G7 (zero registered trials, established by a dated query with a working positive control).

### Candidate discussion prompts

1. Should a hypothesis whose central causal step has never been measured in any species carry the status ALTERNATIVE, or does the KB need a distinct status for a stated-but-untested mechanism?
2. The seed description names receptor downregulation as a competitor. In the sibling disorder, that competitor has flumazenil-PET, TMS, postmortem subunit data and mouse electrophysiology, while the seed has one interpretive sentence. Should the competitor become the primary entry?
3. [PMID: 29460030](https://pubmed.ncbi.nlm.nih.gov/29460030/) supports an excitatory GABA-A output with the causal arrow reversed. Does the KB model distinguish a pre-existing developmental state from an acquired maturational arrest, and if not, should it?
4. Cross-disease inference from ALDH5A1 to ABAT carries most of the weight on both sides of this comparison. The two enzymes are co-expressed at rank 23 of 19,520 across human brain development, which supports the inference, and they remain different genes. How should the KB annotate evidence borrowed from a sibling disorder?
5. Analysis A6 of this run drew a false negative from literature search alone and was corrected by a single database query. Should the KB require a model-organism database query (IMPC, MGI) before any "no animal model exists" claim is recorded?
