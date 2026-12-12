---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-12T21:54:30Z'
end_time: '2026-12-12T21:58:20Z'
duration_seconds: 230.0
citation_count: 20
notes: >
  Literature review written in an agent session from connector searches, not
  by a deep-research-client provider (`just research-disorder` was not used:
  the claude_code provider could not sign in and no Edison, OpenScientist,
  Perplexity or OpenAI key was available). Sources were found with the PubMed
  connector (search and article metadata), NCBI E-utilities (PubMed esummary
  and efetch, and PMC full text of PMID:43150172) and the Firecrawl research
  paper index (recency search for reports newer than the 2026 reviews).
  Consensus was used for literature discovery: it was not connected in the
  session that wrote this report, so one Consensus search ("monocarboxylate
  transporter 1 (SLC16A1) deficiency recurrent ketoacidosis", 20 results) was
  run in another session of the same project, and its hits were looked up in
  PubMed and are cited here by PMID, not by Consensus link. Full text was read from the
  repository's references_cache for PMID:26608392, PMID:31380330,
  PMID:35729663 and PMID:42724849, and from PMC for PMID:43150172; other
  papers were read as abstracts. Searches covered PubMed to 2026-12-12; no
  ketoacidosis case report newer than PMID:43150172 and PMID:42724849 was
  found. Counts below are as reported by the cited authors.
---

## Question

Provide a mechanistically focused disease-level review of ketoacidosis due to
monocarboxylate transporter-1 deficiency (MCT1 deficiency; MONDO:0014490;
OMIM:616095; causal gene SLC16A1) suitable for dismech curation: disease
framing against the allelic SLC16A1 disorders, genetics and inheritance,
mechanism, phenotypes with frequencies, genotype-phenotype correlation,
treatment, and any reports newer than the 2026 systematic reviews.

## Output

# Ketoacidosis Due to MCT1 Deficiency (SLC16A1): Mechanistic Summary

## Disease framing and lumping/splitting

MCT1 deficiency with recurrent ketoacidosis was first described in 2014 by
exome sequencing of a patient with recurrent, severe ketoacidosis, followed by
screening of 96 patients suspected of having ketolytic defects, which found
seven additional inactivating SLC16A1 variants, homozygous and heterozygous
(PMID:25390740). It sits with the disorders of ketolysis (SCOT deficiency,
OXCT1; MAT/beta-ketothiolase deficiency, ACAT1) in the differential of
recurrent ketoacidosis with normal SCOT and ACAT1 activities (PMID:36082648,
PMID:43150172).

SLC16A1 causes three allelic phenotypes that should stay separate in dismech,
because their mechanisms point in opposite directions (PMID:43150172):

1. **Recurrent ketoacidosis (this entry).** Loss of MCT1 transport impairs
   uptake of ketone bodies by extrahepatic tissues. In the 2026 systematic
   review this is the ketone-dominant group A_K (21 patients).
2. **Exertional lactate-transport defect (myopathy).** Exercise intolerance,
   exercise-induced hyperlactic acidemia with or without rhabdomyolysis and a
   defect in erythrocyte lactate efflux, without ketoacidosis
   (PMID:10590411; group A_L, 5 patients, in PMID:43150172). dismech models
   this as Metabolic Myopathy Due To Lactate Transporter Defect
   (MONDO:0009501).
3. **Exercise-induced hyperinsulinism (OMIM:610021).** Dominant promoter
   variants cause failed silencing of MCT1 in pancreatic beta cells, so
   pyruvate from anaerobic exercise triggers insulin release and
   hypoglycemia (PMID:17701893). This is a gain of expression, not a loss of
   function. A 2026 report adds a 94-bp promoter deletion causing adult-onset
   hyperinsulinism (PMID:43114544), and a 2025 adult case presented with a
   seizure after exercise (PMID:39715334). The 2026 review counts 54 such
   individuals (group B) (PMID:43150172).

## Genetics and inheritance

- **Gene:** SLC16A1 (OMIM:600682) encodes MCT1, a proton-coupled transporter
  of L-lactate, pyruvate and ketone bodies with 12 transmembrane helices. MCT1
  needs its chaperone basigin (CD147) for plasma membrane expression and
  activity (PMID:23506875, PMID:43150172).
- **Inheritance:** autosomal recessive for the severe form, with clinically
  relevant heterozygous carriers. In the original series, mutational status
  correlated with ketoacidosis severity, MCT1 protein level and transport
  capacity (PMID:25390740). A heterozygous p.Arg328Ter variant in two
  half-brothers with recurrent ketoacidosis, shared by their healthy mother,
  supports that a single variant can cause recurrent
  ketoacidosis (PMID:26608392). Heterozygous relatives of homozygous patients
  were often asymptomatic, suggesting that heterozygous variants cause disease
  together with other genetic or environmental factors (PMID:31380330,
  PMID:35729663). In curation terms this is AR plus AD with incomplete
  penetrance and variable expressivity.
- **Variant spectrum:** in group A_K, many infants carried truncating
  (frameshift or nonsense) variants (PMID:43150172). Recent homozygous
  missense variants include p.Gly25Val and p.Leu403Phe in Palestinian
  families (PMID:40464101); a heterozygous p.Ile101Met missense variant was
  found in a child with cyclic vomiting and ketoacidosis (PMID:36082648); a
  homozygous c.747_750del frameshift was found in a patient with ketotic and
  lactic acidosis (PMID:35729663); a homozygous c.218delG (p.Gly73ValfsX8)
  frameshift was found in an infant with onset at 3 days and complex white
  and gray matter disease with heterotopia (PMID:31380330).
- **Genotype-phenotype:** homozygous patients present younger, have more
  profound ketoacidosis and are more likely to have developmental delay and
  epilepsy (PMID:25390740 as summarized in PMID:31380330, PMID:32318771,
  PMID:40464101). Heterozygous patients are mostly developmentally normal
  (PMID:36082648, PMID:26608392).
- **Population:** the 2026 review lists group A_K patients of Palestinian,
  British, Dutch, Syrian, Irish, Sephardic Jewish, Turkish, Moroccan and, in a
  separate report, Egyptian origin (PMID:43150172, PMID:42724849). Orphanet
  gives a prevalence below 1 in 1,000,000 (ORPHA:438075, as cited in
  PMID:43150172). The 2025 systematic review found eight genetically confirmed
  cases in seven studies from six countries (PMID:42724849); the 2026 review,
  with broader inclusion, counts 21 ketone-dominant patients
  (PMID:43150172).

## Core mechanistic story

1. **SLC16A1 loss of function** (truncating or damaging missense variants)
   lowers MCT1 protein and monocarboxylate transport capacity
   (PMID:25390740). Erythrocyte lactate transport assays, reported mainly in
   the exertional lactate-transport group, show reduced maximal transport (Vmax about 30% of normal) with a lower
   apparent Km (PMID:43150172).
2. **Impaired extrahepatic ketone body uptake.** The liver exports
   acetoacetate and 3-hydroxybutyrate during fasting; peripheral tissues
   (brain, heart, skeletal muscle) take them up through MCT1 to oxidize them.
   With reduced MCT1, uptake and utilization fall, so production exceeds use
   (PMID:25390740, PMID:43150172).
3. **Ketone accumulation under catabolic stress.** Fasting and intercurrent
   infection raise hepatic ketogenesis. Illness (mainly infection) was the
   reported trigger in 6/21 and fasting in 2/21 group A_K patients
   (PMID:43150172). The ketogenic diet is a specific iatrogenic trigger: it
   caused severe metabolic acidosis in a child with early-onset absence
   epilepsy (PMID:31812089), and the 2025 review notes the diet was harmful in
   reported patients (PMID:42724849). The diet is contraindicated
   (PMID:34797406).
4. **Episodic high-anion-gap ketoacidosis.** Acute decompensation was present
   in all 21 group A_K patients (PMID:43150172), with vomiting, dehydration,
   lethargy and reduced consciousness (PMID:25390740, PMID:40464101). Glucose,
   lactate and ammonia are usually normal, which makes the profile
   nonspecific (PMID:42724849).
5. **Secondary features.** Hypoglycemia accompanies some episodes (8/21)
   (PMID:43150172, PMID:31380330). Lactate was raised in 2/9 patients where
   measured (PMID:43150172), and one homozygous patient had persistent ketotic
   and lactic acidosis with redox-related organic aciduria and impaired
   mitochondrial bioenergetics in fibroblasts (PMID:35729663). Hyperuricemia
   is reported (PMID:40464101).
6. **Neurodevelopmental and brain structural involvement (mainly
   homozygous).** Seizures (5/21) and developmental delay (5/21), with
   epilepsy in 2, and abnormal brain imaging in 5 of 10 imaged patients,
   including corpus callosum agenesis or hypoplasia in 4 (PMID:43150172). The
   MRI pattern includes signal change at the gray-white matter junction,
   subcortical white matter, basal ganglia and thalami (PMID:32318771,
   PMID:35729663, PMID:31380330). Whether this reflects reduced
   developmental supply of lactate and ketones to the brain or injury from
   recurrent crises is not established. MCT1 in oligodendroglia supplies
   lactate to axons, and its loss causes axon damage in mice, which makes
   oligodendrocyte supply a plausible but unproven link (PMID:22801498).

**Animal models.** Mct1 null mice die as embryos; heterozygous mice develop
normally and resist diet-induced obesity, without a change in plasma lactate
or ketone bodies under the conditions tested (PMID:24367518). No model of
fasting ketoacidosis was found.

## Suggested ontology terms

- Molecular function: GO:0008028 monocarboxylic acid transmembrane transporter
  activity (decreased).
- Biological processes: GO:0015718 monocarboxylic acid transport;
  GO:1902224 ketone body metabolic process; GO:0042594 response to starvation.
- Cell types: CL:0000232 erythrocyte (transport assays); CL:0000057
  fibroblast; CL:0000540 neuron; CL:0000746 cardiac muscle cell; CL:0000188
  cell of skeletal muscle; CL:0000128 oligodendrocyte.

## Phenotypes and frequencies

Frequencies are from the ketone-dominant group (n = 21) of PMID:43150172
unless noted; they come from case reports with incomplete reporting.

| Phenotype | HPO | Evidence |
|---|---|---|
| Episodic ketoacidosis | HP:0005974 | Acute decompensation in 21/21 (PMID:43150172) |
| Elevated serum anion gap | HP:0031962 | Consistently high anion gap (PMID:42724849) |
| Episodic vomiting | HP:0002572 | Among the most common presenting features (PMID:42724849) |
| Lethargy | HP:0001254 | Among the most common presenting features (PMID:42724849) |
| Hypotonia | HP:0001252 | Among the most common presenting features (PMID:42724849) |
| Dehydration | HP:0001944 | Severe in Palestinian patients (PMID:40464101) |
| Reduced consciousness | HP:0004372 | With dehydration after vomiting and fasting (PMID:35729663) |
| Hypoglycemia | HP:0001943 | 8/21 (PMID:43150172) |
| Increased circulating lactate concentration | HP:0002151 | 2/9 measured (PMID:43150172) |
| Hyperuricemia | HP:0002149 | PMID:40464101 |
| Seizure | HP:0001250 | 5/21; epilepsy in 2 (PMID:43150172) |
| Global developmental delay | HP:0001263 | 5/21 (PMID:43150172) |
| Agenesis of corpus callosum | HP:0001274 | Agenesis or hypoplasia in 4/21 (PMID:43150172, PMID:32318771) |
| Abnormal cerebral white matter morphology | HP:0002500 | PMID:35729663, PMID:32318771 |
| Abnormal basal ganglia MRI signal intensity | HP:0012751 | PMID:32318771, PMID:35729663 |
| Ketonuria | HP:0002919 | Increased urinary ketones in acute episodes (PMID:43150172, PMID:31380330) |

## Temporal development

Onset is usually in infancy or early childhood (PMID:43150172); the 2025
review reports onset from 2 months to 6 years (PMID:42724849), and one patient
had her first hypoglycemic ketoacidotic episode at 3 days (PMID:31380330).
Episodes recur with intercurrent illness or fasting. Outcomes were generally
favorable among reported patients, some with residual mild cognitive or
developmental delay, and no deaths were reported across the reviewed studies
(PMID:42724849); follow-up data are sparse.

## Treatment

- **Acute crisis:** intravenous dextrose with saline and electrolytes, and
  sodium bicarbonate for severe acidosis (PMID:26608392, PMID:31380330,
  PMID:35729663). Bicarbonate therapy caused severe rebound hypokalemia
  (potassium 1.7 mmol/L) in one patient, so electrolytes need close monitoring
  (PMID:42724849).
- **Prevention:** avoid prolonged fasting and physical stress, feed frequently
  with adequate hydration, increase carbohydrate intake, and teach caregivers
  to recognize decompensation early (PMID:42724849, PMID:43150172). Identify
  triggers even in heterozygous individuals (PMID:26608392).
- **Avoid the ketogenic diet**, including for seizures (PMID:31812089,
  PMID:34797406, PMID:42724849).
- **Seizures:** antiepileptic drugs, with variable response (PMID:42724849).
- **Genetic counseling** given autosomal recessive inheritance and
  consanguinity in several families (PMID:42724849).

No disease-specific therapy or trial exists.

## Gaps

- No natural-history cohort; frequencies come from about 20 case reports.
- The basis of the brain malformations and white matter changes is unknown.
- Penetrance of heterozygous loss-of-function variants is not quantified.
- Whether hypoglycemia reflects MCT1 loss itself or prolonged fasting is not
  established.

## Further literature found but not read

These came from the Consensus search. They have no abstract in PubMed and no
full text in the indexes used, so nothing in this report rests on them.

- PMID:25651259. van Hasselt PM, Ferdinandusse S, van Haaften G. Reply letter, Monocarboxylate transporter 1 deficiency and ketone utilization. N Engl J Med 2015. https://pubmed.ncbi.nlm.nih.gov/25651259/
- PMID:33504614. Sass JO, Grünert SC. Impaired ketone body utilisation as a cause of life-threatening ketoacidosis. Postgrad Med J 2022 (letter). https://pubmed.ncbi.nlm.nih.gov/33504614/
- A 2018 review by Sass and colleagues in J Inborn Errors Metab Screen and a 2022 book chapter on ketolysis defects were also listed. Neither has a PubMed record, so neither is cited.

## References

- PMID:25390740. van Hasselt PM et al. Monocarboxylate transporter 1 deficiency and ketone utilization. N Engl J Med 2014. https://pubmed.ncbi.nlm.nih.gov/25390740/
- PMID:43150172. da Silva M, Grünert SC, Sass JO. Monocarboxylate transporter 1 (MCT1): SLC16A1 variants and associated clinical phenotypes. Orphanet J Rare Dis 2026. https://pmc.ncbi.nlm.nih.gov/articles/PMC13846197/
- PMID:42724849. Khalifa YM et al. Monocarboxylate transporter 1 deficiency: a rare case report and systematic review of genetically confirmed cases. 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC13561253/
- PMID:26608392. Balasubramaniam S et al. Heterozygous MCT1 (SLC16A1) deficiency as a cause of recurrent ketoacidosis. JIMD Rep 2016. https://pmc.ncbi.nlm.nih.gov/articles/PMC5059203/
- PMID:31380330. Al-Khawaga S et al. A SLC16A1 mutation in an infant with ketoacidosis and neuroimaging assessment. Front Pediatr 2019. https://pmc.ncbi.nlm.nih.gov/articles/PMC6657212/
- PMID:35729663. Stanescu S et al. Mitochondrial bioenergetic is impaired in MCT1 deficiency: a new clinical case and review of the literature. Orphanet J Rare Dis 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC9215049/
- PMID:40464101. Dweikat I et al. Genotype and clinical phenotype of MCT1 deficiency in three Palestinian children. Am J Med Genet A 2025. https://pubmed.ncbi.nlm.nih.gov/40464101/
- PMID:36082648. Bozacı AE, Ünal AT. Rare cause of ketolysis: MCT1 deficiency. Turk J Pediatr 2022. https://pubmed.ncbi.nlm.nih.gov/36082648/
- PMID:32318771. Nicolas-Jilwan M et al. The neuroimaging findings of MCT1 deficiency. Neuroradiology 2020. https://pubmed.ncbi.nlm.nih.gov/32318771/
- PMID:34797406. Mir A et al. SLC gene mutations and pediatric neurological disorders in a Saudi Arabian population. Hum Genet 2022. https://pubmed.ncbi.nlm.nih.gov/34797406/
- PMID:31812089. Le A et al. MCT1 deficiency results in severe metabolic acidosis with ketogenic diet in early onset absence epilepsy. Seizure 2020. https://pubmed.ncbi.nlm.nih.gov/31812089/
- PMID:10590411. Merezhinskaya N et al. Mutations in MCT1 cDNA in patients with symptomatic deficiency in lactate transport. Muscle Nerve 2000. https://pubmed.ncbi.nlm.nih.gov/10590411/
- PMID:17701893. Otonkoski T et al. Physical exercise-induced hypoglycemia caused by failed silencing of MCT1 in pancreatic beta cells. Am J Hum Genet 2007. https://pmc.ncbi.nlm.nih.gov/articles/PMC1950828/
- PMID:43114544. A 94-bp deletion in the promoter of the beta-cell disallowed gene SLC16A1 causing adult-onset hyperinsulinism. J Clin Endocrinol Metab 2026. https://pubmed.ncbi.nlm.nih.gov/43114544/
- PMID:39715334. Frampton R et al. Hypoglycaemia following physical exercise in a patient with novel SLC16A1 variant. Eur J Endocrinol 2025. https://pubmed.ncbi.nlm.nih.gov/39715334/
- PMID:23506875. Halestrap AP. The SLC16 gene family: structure, role and regulation in health and disease. Mol Aspects Med 2013. https://pubmed.ncbi.nlm.nih.gov/23506875/
- PMID:22801498. Lee Y et al. Oligodendroglia metabolically support axons and contribute to neurodegeneration. Nature 2012. https://pmc.ncbi.nlm.nih.gov/articles/PMC3408792/
- PMID:24367518. Lengacher S et al. Resistance to diet-induced obesity in haploinsufficient MCT1 mice. PLoS One 2013. https://pmc.ncbi.nlm.nih.gov/articles/PMC3867350/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 28 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 28 |
| On topic | 22 |
| Off topic | 0 |

All extracted references resolved successfully.
