---
provider: openscientist
model: openscientist-autonomous
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pyruvate Dehydrogenase Deficiency
  mondo_id: MONDO:0019169
  category: Mendelian
  causal_genes: PDHA1, LONP1, PDHB, DLAT, DLD, PDHX, PDP1
  omim_id: not recorded
  synonyms: PDH; PDHC; Pyruvate Dehydrogenase Complex Deficiency; pyruvate decarboxylase deficiency
provider_config:
  parameters:
    max_iterations: 5
    investigation_mode: autonomous
recovery:
  openscientist_job_id: 0cce1fbf-5555-4a39-8bd6-7b066f6c5606
  job_status: cancelled
  job_created_at: '2026-12-07T15:05:01.552161Z'
  job_cancelled_at: '2026-12-07T16:06:00.252513Z'
  iterations_completed: 5 of 5
  how_obtained: >-
    The deep-research client cancelled this job at its 3600 s deadline while the
    job was on its final iteration. OpenScientist serves the final report only
    for completed jobs, so final_report.md was taken from the job's artifacts
    ZIP (GET /api/v1/jobs/{id}/artifacts) and is reproduced below unchanged.
    Because the report did not pass through the client, the client's
    run-time fields (start/end time, duration, cache flag) are absent; reference
    and term validation were run afterwards on this file with
    `just validate-research-reference` and `just validate-research-terms`.
---

# Pyruvate dehydrogenase deficiency (MONDO:0019169)

## Summary

Pyruvate dehydrogenase complex deficiency is a Mendelian disorder of mitochondrial
carbohydrate oxidation in which the pyruvate dehydrogenase complex fails to convert
pyruvate to acetyl-CoA. The dominant causal gene is **PDHA1** (HGNC:8806, Xp22.12),
which encodes the E1-alpha catalytic subunit and accounts for 81% of patients in the
only nationwide population cohort published (44 of 54 patients, PMID 41980228). The
remaining cases come from **PDHB** (E1-beta), **DLAT** (E2), **PDHX** (E3-binding
protein), **DLD** (E3) and **PDP1** (the activating phosphatase), all autosomal
recessive, plus **LONP1**, which is not a component of the complex and causes the same
biochemical phenotype indirectly by leaving E1-alpha hyperphosphorylated.

The disease is nervous-system dominant. Across 149 HPO annotations retrieved for the
six OMIM subtypes, 38.3% fall in the nervous system category and 17.4% in metabolism
or laboratory abnormality, with only 1 cardiovascular and 2 respiratory annotations.
Birth prevalence is 2.43 per 100,000 live births (95% CI 1.86-3.17) and point
prevalence 0.44 per 100,000 population (95% CI 0.40-0.65).

This report combines literature with original computational analysis of ClinVar
(1,267 PDHA1 submissions), gnomAD v4 constraint and variant data for all seven genes,
UniProt P08559 functional residue annotations, the HPO and Orphanet annotation sets,
and the ClinicalTrials.gov v2 API. Five quantitative results were generated here and
are marked **[computational, this work]**.

---

## 1. Disease information

### Overview

The pyruvate dehydrogenase complex sits at the junction between glycolysis and the
tricarboxylic acid cycle. It catalyses the irreversible oxidative decarboxylation of
pyruvate to acetyl-CoA in the mitochondrial matrix, with CO2 release and NADH
production. When the complex fails, pyruvate accumulates and is diverted to lactate
and to alanine by transamination, while acetyl-CoA supply to the TCA cycle, to fatty
acid and sterol synthesis, and to acetylcholine synthesis falls. The brain depends on
glucose oxidation almost exclusively under normal conditions, so the clinical picture
is neurological: congenital lactic acidosis in the severest form, global developmental
delay with epilepsy in the common infantile form, and attenuated episodic ataxia or
dystonia with later onset.

"Pyruvate dehydrogenase complex deficiency (PDCD) is a heterogenous mitochondrial
inborn error in carbohydrate oxidation manifesting as congenital lactic acidosis"
(PMID 41898592).

### Identifiers

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0019169 |
| OMIM phenotypic series | PS312170 |
| Orphanet | ORPHA:765 |
| DOID | DOID:3649 |
| NCIT | NCIT:C103968 |
| UMLS | C0034345 |
| SNOMED CT | 46683007 |
| MedGen | 19610 |
| ICD-9 | 277.89 |
| ICD-11 foundation | 1124597954 |
| GARD | GARD:0007513 |
| NANDO | NANDO:2200518 |
| NORD | NORD:1641 |

Six gene-specific subtypes sit under the parent term:

| Subtype | Gene | MONDO | OMIM | Orphanet |
|---|---|---|---|---|
| E1-alpha deficiency | PDHA1 | MONDO:0010717 | 312170 | ORPHA:79243 |
| E1-beta deficiency | PDHB | MONDO:0013580 | 614111 | ORPHA:255138 |
| E2 deficiency | DLAT | MONDO:0009502 | 245348 | ORPHA:79244 |
| E3-binding protein deficiency | PDHX | MONDO:0009503 | 245349 | ORPHA:255182 |
| E3 deficiency | DLD | MONDO:0009529 | 246900 | ORPHA:2394 |
| Phosphatase deficiency | PDP1 | MONDO:0012120 | 608782 | ORPHA:79246 |

Lipoic acid synthetase deficiency (MONDO:0013762, OMIM 614462, ORPHA:401859) is a
descendant term, since lipoylation failure disables the E2 lipoyl domain.

### Synonyms

PDH deficiency, PDHC deficiency, pyruvate dehydrogenase complex deficiency, pyruvate
decarboxylase deficiency, PDCD, PDHD.

### Information provenance

Phenotype frequencies here come from aggregated disease-level resources (HPO,
Orphanet) cross-checked against individual-patient cohort data (the Swedish nationwide
study, PMID 41980228 and PMID 42559713, and the 891-individual international PDHA1
series, PMID 41239557). Variant-level data come from ClinVar submissions and gnomAD v4
allele counts. No electronic health record data were used.

---

## 2. Etiology

### Causal factors

The cause is monogenic in every confirmed case. There is no infectious, toxic or
multifactorial etiology. Seven genes are listed for this MONDO term, and they divide
into two mechanistic classes:

**Structural causes.** PDHA1 and PDHB encode the two E1 subunits that form the
alpha2beta2 heterotetramer carrying out thiamine-dependent decarboxylation. DLAT
encodes E2, the dihydrolipoyl transacetylase that forms the 60-mer core. PDHX encodes
E3BP, which tethers E3 to the core. DLD encodes E3, the shared dihydrolipoyl
dehydrogenase also used by the branched-chain ketoacid dehydrogenase and
2-oxoglutarate dehydrogenase complexes, which is why DLD disease has a wider metabolic
signature. PDP1 encodes the pyruvate dehydrogenase phosphatase that reactivates E1 by
dephosphorylating Ser232, Ser293 and Ser300.

**Regulatory cause.** LONP1 encodes the ATP-dependent mitochondrial matrix Lon
protease and is not part of the complex. Biallelic LONP1 c.2282C>T p.Pro761Leu in two
siblings of healthy consanguineous parents produced reduced PDH activity with normal
mtDNA levels, normal mitochondrial transcripts and normal activity of OXPHOS complexes
I to V. "PDH dysfunction was caused by increased levels of the phosphorylated E1alpha
subunit of PDH, which inhibits enzyme activity. Blocking E1alpha phosphorylation
activated PDH and reduced intracellular lactate concentrations" (PMID 30304514).
LONP1 controls the turnover of pyruvate dehydrogenase kinase 4 (PDK4) (PMID 42302976),
which supplies the inferred route from protease loss to kinase excess to E1-alpha
hyperphosphorylation.

### Genetic risk factors

The causal variant is the risk factor. **[computational, this work]** gnomAD v4
constraint separates PDHA1 from every other gene in the set:

| Gene | Chr | pLI | LOEUF | obs/exp pLoF | missense Z |
|---|---|---|---|---|---|
| PDHA1 | X | 1.000 | 0.144 | 1 / 32.98 | 3.72 |
| PDHB | 3 | 0.459 | 0.596 | 17 / 42.78 | 2.60 |
| PDP1 | 8 | 0.669 | 0.589 | 14 / 37.14 | 1.85 |
| DLD | 7 | 1.0e-6 | 0.765 | 36 / 62.18 | 1.17 |
| DLAT | 11 | 3.6e-9 | 0.815 | 43 / 68.05 | 1.05 |
| PDHX | 11 | 1.3e-6 | 0.798 | 33 / 55.32 | -0.04 |
| LONP1 | 19 | 1.000 | 0.425 | 31 / 98.46 | 0.17 |

PDHA1 shows 97.0% depletion of truncating alleles (Poisson p < 1e-13) and is the only
gene in the set exceeding the conventional missense Z threshold of 3.09. PDHX missense
variation is at the exact neutral expectation.

### Environmental risk factors

Sex is the strongest non-genetic determinant of outcome. In the Swedish PDHA1 subgroup
(30 female, 14 male) "All but 1 affected female survived (97%), whereas more than 40%
of affected male patients died (log-rank p < 0.001)" (PMID 41980228). No occupational,
toxic or infectious risk factor is established. Consanguinity raises risk for the five
autosomal recessive subtypes and for LONP1.

### Protective factors

No protective allele is known. Random X-inactivation is protective in heterozygous
females, who retain a population of cells expressing wild-type E1-alpha. The
mechanistic demonstration is in the mouse: "Male embryos died prenatally but
heterozygous females were born... Immunohistochemical analysis of several brain regions
showed that approximately 40% of cells were PDH(-)" (PMID 23840713).

The protective environmental factor is dietary. Ketogenic diet supplies acetyl-CoA
downstream of the block and prevents metabolic decompensation (section 12).

### Gene-environment interactions

Three interactions are established.

1. **Carbohydrate load and crisis.** A glucose load drives flux into a blocked step and
   worsens lactic acidosis, so intravenous dextrose during intercurrent illness can
   precipitate decompensation. This is the rationale for ketogenic diet and for
   avoiding glucose-only emergency regimens.
2. **Thiamine and cofactor-site variants.** Pharmacological thiamine raises
   intracellular thiamine pyrophosphate and can partially restore holoenzyme formation
   where the variant weakens cofactor binding rather than destabilising the fold. The
   positional analysis in section 4 shows that pathogenic PDHA1 missense variants
   concentrate at exactly those residues.
3. **GSTZ1 genotype and dichloroacetate.** "DCA is metabolized by and inhibits the
   bifunctional zeta-1 family isoform of glutathione transferase/maleylacetoacetate
   isomerase. Polymorphic variants of this enzyme differ in their kinetic properties
   toward DCA, thereby influencing its biotransformation and toxicity" (PMID 18647626).
   The phase III trial dosed by GSTZ1 haplotype for this reason.

---

## 3. Phenotypes

### Frequency-calibrated phenotype set

**[computational, this work]** Orphanet frequency classes for ORPHA:765 were checked
against observed frequencies in the Swedish cohort (PMID 42559713). All 5 testable
terms fall inside their assigned Orphanet band, so the curated classes can be used
quantitatively for this disease.

| Phenotype | HPO | Observed (Sweden) | Wilson 95% CI | Orphanet class |
|---|---|---|---|---|
| Impaired adaptive functioning | HP:0001249 | 31/35 (89%) | 74-96% | Frequent |
| Intellectual disability | HP:0001249 | 33/42 (79%) | 64-88% | Frequent |
| Polyneuropathy | HP:0001271 | 24/41 (59%) | 43-72% | **not annotated** |
| Bulbar signs | HP:0001283 | 22/41 (54%) | 39-68% | **not annotated** |
| Spasticity | HP:0001257 | 19/41 (46%) | 32-61% | Frequent |
| Lifetime epilepsy | HP:0001250 | 16/41 (39%) | 26-54% | Frequent |
| Ataxia | HP:0001251 | 13/41 (32%) | 20-47% | Frequent |
| Dystonia | HP:0001332 | 9/41 (22%) | 12-37% | Occasional |
| Not ambulatory | HP:0002540 | 12/39 (31%) | 19-47% | Frequent (gait HP:0001288) |

Two phenotypes present in more than half of surviving patients have no ORPHA:765
annotation: polyneuropathy (HP:0001271) and bulbar dysfunction (HP:0001283). The
Orphanet set is weighted toward the infantile encephalopathic presentation described in
older case reports and under-represents what survivors carry. This is an actionable
annotation gap.

### Orphanet frequency classes in full (ORPHA:765, 35 terms)

**Very frequent (80-99%):** lethargy HP:0001254, growth delay HP:0001510, hypotonia
HP:0001252, feeding difficulties in infancy HP:0008872, abnormal facial shape
HP:0001999.

**Frequent (30-79%):** global developmental delay HP:0001263, seizure HP:0001250,
ataxia HP:0001251, spasticity HP:0001257, tremor HP:0001337, choreoathetosis
HP:0001266, abnormal pyramidal sign HP:0007256, dysarthria HP:0001260,
aplasia/hypoplasia of corpus callosum HP:0007370, microcephaly HP:0000252, intrauterine
growth retardation HP:0001511, tachypnea HP:0002789, abnormality of eye movement
HP:0000496, gait disturbance HP:0001288, osteolytic defects of the middle phalanx of
the 4th toe HP:0100453.

**Occasional (5-29%):** dystonia HP:0001332, ventriculomegaly HP:0002119, cerebral
palsy HP:0100021, dyspnea HP:0002094, hypertelorism HP:0000316, epicanthus HP:0000286,
upslanted palpebral fissure HP:0000582, trigonocephaly HP:0000243, narrow face
HP:0000275, frontal bossing HP:0002007, wide nasal bridge HP:0000431, high palate
HP:0000218, long philtrum HP:0000343, pectus excavatum HP:0000767, multiple lipomas
HP:0001012.

### Core terms shared across subtypes

**[computational, this work]** Of 149 HPO annotations across the six OMIM subtypes, only
two terms appear in all six: **global developmental delay HP:0001263** and **lactic
acidosis HP:0003128**. Five of six carry autosomal recessive inheritance HP:0000007.
Four of six carry seizure HP:0001250, hypotonia HP:0001252, dystonia HP:0001332,
microcephaly HP:0000252 and decreased activity of the pyruvate dehydrogenase complex
HP:0002928. Three of six carry metabolic acidosis HP:0001942, feeding difficulties
HP:0011968, increased circulating pyruvate HP:0003542, infantile onset HP:0003593,
intellectual disability HP:0001249, ataxia HP:0001251 and generalized hypotonia
HP:0001290.

Annotation counts per subtype: E1-alpha 48, E3BP 29, E2 28, E3 24, PDP1 13, E1-beta 7.
Organ-system distribution: nervous system 57 (38.3%), metabolism/laboratory abnormality
26 (17.4%), head and neck 14, eye 11, musculature 11, clinical course 7, inheritance 6,
digestive 6, cellular phenotype 4, respiratory 2, cardiovascular 1, limbs 1, growth 1,
skeletal 1.

### Laboratory phenotypes

Increased circulating lactate HP:0002151, increased CSF lactate HP:0002490, increased
circulating pyruvate HP:0003542, lactic acidosis HP:0003128, severe lactic acidosis
HP:0004900, chronic lactic acidosis HP:0004925, hyperalaninemia HP:0003348 (frequency
11/11 for OMIM:312170), elevated lactate:pyruvate ratio HP:0032653 (1/2, and see
section 10 for why this term is usually inappropriate), decreased activity of the
pyruvate dehydrogenase complex HP:0002928.

### Neuroimaging phenotypes

In 62 MRI studies across 34 patients (PMID 34873726): prenatal developmental lesions in
16, prenatal clastic lesions in 18, postnatal clastic lesions in 15, Leigh-like globus
pallidus lesions in 12, leukoencephalopathy in 6, stroke-like episodes in 3. Unilateral
periventricular leukomalacia is reported as an atypical pattern (PMID 21895644).

### Onset, severity, progression

Onset is neonatal or infantile in 405 of 529 PDHA1 patients (77%), with pre- or
perinatal abnormalities reported in 47% (159 of 342) (PMID 41239557). Median age at
presentation is 2 months in females (IQR 7.0, n = 224) versus 8 months in males (IQR
16.6, n = 233). Severity ranges from congenital lactic acidosis with neonatal death to
adult-onset attenuated neurological disease; median age at last assessment is 6 years
with a range of 0-80 years (n = 622). The course is progressive with superimposed
episodic decompensations triggered by illness, fasting or carbohydrate load.

### Quality of life

No EQ-5D or SF-36 data exist for this disease. The functional data stand in their
place: 31 of 35 patients (89%) have significant impairment of adaptive functioning,
27 of 39 (69%) are ambulatory but only 8 of 39 (21%) achieved age-appropriate walking
(PMID 42559713). In DLD deficiency, partial ketogenic diet improved survival but "there
is no significant improvement in QOL" compared with a historical cohort (PMID 34684524).
Ketogenic diet therapy reports describe improvements in quality of life alongside
seizure control, motor function and cognition (PMID 42341672).

---

## 4. Genetic and molecular information

### Causal genes

| Gene | HGNC | Protein | Component | OMIM gene | Inheritance |
|---|---|---|---|---|---|
| PDHA1 | HGNC:8806 | E1-alpha, P08559 | catalytic, ThDP-dependent | 300502 | X-linked |
| PDHB | HGNC:8808 | E1-beta, P11177 | catalytic partner | 179060 | AR |
| DLAT | HGNC:2896 | E2, P10515 | 60-mer core, transacetylase | 608770 | AR |
| PDHX | HGNC:21350 | E3BP, O00330 | E3 tether | 608769 | AR |
| DLD | HGNC:2898 | E3, P09622 | shared dehydrogenase | 238331 | AR |
| PDP1 | HGNC:9279 | PDP1, Q9P0J1 | activating phosphatase | 605993 | AR |
| LONP1 | HGNC:9479 | LonP1, P36776 | matrix protease, regulatory | 605490 | AR |

### ClinVar variant classification

**[computational, this work]** Counts retrieved from ClinVar in December 2026:

| Gene | Total | Pathogenic | Likely path. | VUS | Benign/LB | Conflicting |
|---|---|---|---|---|---|---|
| PDHA1 | 1267 | 634 | 222 | 492 | 602 | 41 |
| DLD | 796 | 211 | 116 | 339 | 475 | 39 |
| PDHX | 506 | 113 | 30 | 441 | 364 | 30 |
| DLAT | 438 | 79 | 15 | 316 | 267 | 26 |
| PDHB | 457 | 68 | 31 | 184 | 313 | 19 |
| PDP1 | 248 | 60 | 8 | 210 | 171 | 9 |
| LONP1 | 1214 | 96 | 25 | 1166 | 1078 | 98 |

PDHA1 contributes 856 pathogenic or likely pathogenic submissions, 53.9% of the total
across the six core complex genes.

### Variant types

In PDHA1, among pathogenic/likely pathogenic records: SNV 232, duplication 111,
deletion 58, copy number loss 28, copy number gain 26, microsatellite 12, insertion 8,
indel 5, inversion 3, complex 1. In the 891-individual international series, 331
distinct PDHA1 variants were found, 69% private, with missense at 50% and frameshift at
20%; the 10 most frequent variants cover 36% of diagnoses (PMID 41239557).

### Pathogenic missense variants cluster at the cofactor site

**[computational, this work]** UniProt P08559 annotates 12 distinct thiamine
pyrophosphate and Mg2+ binding residues in E1-alpha (92, 118, 119, 157, 165, 167, 196,
197, 198, 225, 227, 292) and three regulatory phosphoserines (Ser232 by PDK1; Ser293
and Ser300 by PDK1-4). Distances from 301 ClinVar missense variants to the nearest
cofactor residue:

- Pathogenic/likely pathogenic: median 10 residues (IQR 4-23), n = 191
- Uncertain significance: median 24 residues (IQR 11-58.5), n = 110
- Mann-Whitney U = 6648, p = 5.6e-08, rank-biserial r = 0.37
- Within 5 residues: 30.4% versus 10.0%, OR 3.92 (95% CI 1.96-7.86), p = 3.2e-05
- Within 10 residues: 52.9% versus 24.5%, OR 3.45 (95% CI 2.05-5.80), p = 1.9e-06
- Within 20 residues: 73.3% versus 48.2%, OR 2.95 (95% CI 1.80-4.83), p = 1.9e-05

An earlier observation in this investigation, that pathogenic variants concentrate in
residues 112-224, was **refuted** as an independent effect. Logistic regression on both
predictors gives cofactor distance OR 0.791 per 10 residues (95% CI 0.711-0.879,
p = 1.5e-05) but window membership adjusted OR 0.988 (95% CI 0.542-1.800, p = 0.97),
and within the window the two classes are indistinguishable (median 8 versus 8,
p = 0.16). The window was a consequence of 8 of the 12 binding residues lying inside
it. Negative control: the mitochondrial transit peptide (residues 1-29), cleaved on
import, is depleted of pathogenic missense variants, 4/191 versus 8/110, OR 0.27,
p = 0.034, which does not survive Bonferroni correction over the 7 positional tests.
Six of 7 tests survive Bonferroni.

This gives a usable positional prior: a PDHA1 missense variant within 10 residues of a
cofactor-binding site carries roughly 3.5-fold higher odds of being pathogenic.
Independent clinical support: "In silico analysis of the novel p.(Ile87Thr) variant
suggested impaired thiamine pyrophosphate binding" (PMID 41432672).

A naive reading of the literature's observation that arginine residues are frequently
mutated was also **refuted**: comparing arginine-reference missense variants between
P/LP and VUS gives OR 1.08, p = 0.86. The published arginine excess is a case-count
effect driven by recurrent alleles such as Arg302 and Arg349, not a residue-level
enrichment of pathogenic alleles.

### Allele frequencies and functional consequence

**[computational, this work]** Rare high-confidence pLoF allele frequencies (gnomAD v4,
AF <= 0.001, LOFTEE HC):

| Gene | pLoF alleles | summed q | carrier frequency |
|---|---|---|---|
| PDHX | 95 | 2.72e-4 | 1 in 1,836 |
| DLAT | 116 | 2.52e-4 | 1 in 1,984 |
| DLD | 87 | 2.23e-4 | 1 in 2,245 |
| PDP1 | 56 | 1.30e-4 | 1 in 3,836 |
| PDHB | 57 | 1.14e-4 | 1 in 4,372 |

Two gnomAD pLoF calls were excluded as implausible for a severe recessive disease: a
DLAT splice acceptor at 11-112028911-A-G with AF 0.0165, and a cluster of frameshift
calls at the X-19345745 homopolymer in PDHA1 reaching AF 0.253. The gnomAD constraint
pipeline counts only 1 pLoF allele in PDHA1, confirming these are indel-calling
artefacts.

Functional consequence is loss of function in all cases. No gain-of-function or
dominant-negative mechanism is established. Variants are germline; the only somatic
contribution is postzygotic mosaicism (PMID 16412675). No somatic driver role is
recorded in COSMIC for these genes in the context of this disease.

### Modifier genes

- **X-inactivation skewing** is the dominant modifier in heterozygous females and
  explains much of the variable expressivity. It is a cis-acting epigenetic modifier
  rather than a gene.
- **GSTZ1** modifies dichloroacetate pharmacokinetics and neuropathy risk
  (PMID 18647626). It modifies treatment response, not disease severity.
- **PDK1-4 and PDP1/PDP2** set the phosphorylation equilibrium of E1-alpha and are
  candidate severity modifiers. This is inferred from the LONP1 mechanism
  (PMID 30304514), not demonstrated by association study.
- No genome-wide association study of modifiers exists for this disease.

### Epigenetic information

No DNA methylation or histone modification signature specific to PDC deficiency has
been published. The relevant epigenetic process is **X-chromosome inactivation**
(GO:0009048), which determines the fraction of PDH-negative cells in heterozygous
female tissue. The mouse model fixes this quantitatively at approximately 40% of brain
cells PDH-negative (PMID 23840713). A second inferred epigenetic consequence is
reduced histone acetylation downstream of acetyl-CoA depletion, since nuclear
acetyl-CoA is the acetyl donor for histone acetyltransferases. This step is inferred
and has not been measured in patient tissue.

### Chromosomal abnormalities

Contiguous gene deletions at Xp22.12 involving PDHA1 are recorded in ClinVar as copy
number loss (28 records) and copy number gain (26 records) among pathogenic
submissions. Chromosomal microarray detects these; sequencing alone may not. No
recurrent translocation or aneuploidy is associated.

---

## 5. Environmental information

This is a monogenic disease with no environmental cause. Environmental factors act as
**triggers of decompensation** rather than causes:

- High carbohydrate intake and intravenous dextrose increase flux into the blocked step
  and raise lactate.
- Fasting, intercurrent febrile illness and catabolic stress precipitate crises.
- Physical exertion precipitates episodic ataxia and exercise intolerance in attenuated
  forms; relapses were prevented in 15 of 15 patients on ketogenic diet (PMID 42559713).
- Thiamine deficiency would compound a cofactor-binding variant. This interaction is
  inferred from the biochemistry, not reported as a clinical series.

No infectious agent causes the disease. Infection is a precipitant of crisis and
accounted for 2 of 8 deaths in the Swedish cohort (PMID 41980228). No occupational,
radiation or pollution exposure is implicated. Relevant chemical entities: pyruvate
CHEBI:15361, lactate CHEBI:24996, acetyl-CoA CHEBI:15351, thiamine pyrophosphate
CHEBI:9532, L-alanine CHEBI:16977, lipoic acid CHEBI:16494.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. A variant in **PDHA1** (or PDHB, DLAT, PDHX, DLD, PDP1) **leads to** loss or
   impairment of one component of the pyruvate dehydrogenase complex. For PDHA1
   missense variants the commonest lesion is a substitution near the thiamine
   pyrophosphate and Mg2+ coordination shell, which **results in** weakened cofactor
   binding or distorted active-site geometry **[computational, this work; OR 3.45 for
   pathogenicity within 10 residues of a binding site]**.

   *Branch A, truncating alleles in males:* a frameshift or nonsense variant in an
   NMD-competent exon **leads to** complete absence of E1-alpha, which **results in**
   prenatal lethality. Only NMD-escape truncating alleles are seen in living males
   (44/401 = 11% of male cases versus 151/461 = 33% of female cases, OR 0.253,
   95% CI 0.175-0.366, p = 7.1e-15) **[computational, this work, from PMID 41239557
   counts]**.

   *Branch B, LONP1:* loss of Lon protease activity **leads to** stabilisation of PDK4
   (inferred, PMID 42302976), which **results in** hyperphosphorylation of E1-alpha at
   Ser232, Ser293 and Ser300 and inactivation of a structurally intact complex
   (demonstrated, PMID 30304514).

   *Branch C, females:* random X-inactivation **results in** a mosaic tissue with
   roughly 40% PDH-negative cells (demonstrated in mouse, PMID 23840713), which
   **leads to** partial rather than complete loss of flux and survival with variable
   expressivity.

2. Reduced complex activity **leads to** failure of the oxidative decarboxylation of
   pyruvate to acetyl-CoA (GO:0006086 acetyl-CoA biosynthetic process from pyruvate;
   GO:0004739 pyruvate dehydrogenase (acetyl-transferring) activity), in the
   mitochondrial matrix (GO:0005759) of the pyruvate dehydrogenase complex
   (GO:0045254).

3. The block **results in** accumulation of pyruvate upstream, which **leads to** two
   simultaneous diversions: reduction to lactate by lactate dehydrogenase, producing
   lactic acidosis (HP:0003128), and transamination to alanine, producing
   hyperalaninemia (HP:0003348, frequency 11/11 for OMIM:312170). Because the lesion
   lies upstream of the respiratory chain, the cytosolic NADH/NAD+ ratio is not
   primarily disturbed, so the **lactate:pyruvate ratio stays normal** (section 10).

4. The block **leads to** reduced entry of carbon into the TCA cycle, which **results
   in** reduced NADH and FADH2 delivery to oxidative phosphorylation and a fall in ATP
   output. In the C. elegans dld-1 model, ATP fell while respiratory chain enzyme
   activities and mitochondrial membrane potential were unchanged (PMID 36278487),
   confirming that the defect is substrate supply rather than respiratory chain
   failure.

5. Reduced acetyl-CoA **leads to** reduced de novo lipogenesis. In PDC-deficient mouse
   brain slices, "the oxidation of glucose to CO2 and incorporation of glucose-carbon
   into fatty acids were reduced" (PMID 23840713). This **results in** impaired myelin
   and membrane lipid synthesis during the period of most rapid brain growth.

6. Steps 4 and 5 together **lead to** failure of prenatal and early postnatal brain
   development, which **results in** the developmental lesions seen on MRI: corpus
   callosum agenesis or hypoplasia (HP:0007370), ventriculomegaly (HP:0002119),
   microcephaly (HP:0000252) and neuronal migration abnormality. In the mouse, "cell
   proliferation, migration and differentiation into neurons by newly generated cells
   were reduced" with "reduced dendritic arbors in Purkinje neurons" (PMID 23840713).
   16 of 62 MRI studies showed prenatal developmental lesions (PMID 34873726).

7. In parallel, the ATP deficit **leads to** selective energy failure in the highest
   demand grey matter structures, which **results in** necrotic and clastic lesions in
   the basal ganglia and brainstem, the Leigh-like pattern seen in the globus pallidus
   in 12 of 62 MRI studies (PMID 34873726). This branch is episodic and is driven by
   catabolic stress.

8. Basal ganglia damage **leads to** dystonia (HP:0001332), choreoathetosis
   (HP:0001266) and gait disturbance (HP:0001288). Cerebellar and Purkinje cell damage
   **leads to** ataxia (HP:0001251) and dysarthria (HP:0001260). Cortical and white
   matter lesions **lead to** epilepsy (HP:0001250) and intellectual disability
   (HP:0001249). Corticospinal involvement **leads to** spasticity (HP:0001257) and
   pyramidal signs (HP:0007256). Peripheral nerve involvement **leads to**
   polyneuropathy (HP:0001271) in 59% of survivors; the mechanism is inferred to be
   energy failure in long axons and has not been confirmed by nerve biopsy in this
   disease.

9. Reduced acetyl-CoA **leads to** reduced acetylcholine synthesis (inferred; acetyl-CoA
   is the obligate acetyl donor via choline acetyltransferase). This is a plausible
   contributor to hypotonia and bulbar dysfunction but has not been demonstrated in
   patient tissue.

10. Severe uncompensated lactic acidosis **results in** neonatal death. Congenital
    lactic acidosis accounted for 4 of 8 deaths in the Swedish cohort, stroke for 2
    and infection for 2 (PMID 41980228).

### Pathways

KEGG hsa00010 (glycolysis/gluconeogenesis), hsa00020 (TCA cycle), hsa00620 (pyruvate
metabolism). Reactome R-HSA-204174 (regulation of pyruvate dehydrogenase complex) and
R-HSA-70268 (pyruvate metabolism). No signalling cascade (Wnt, MAPK, mTOR, PI3K-AKT) is
primarily involved. One report links hippocampal PDHA1 knockout to PI3K/AKT and aerobic
glycolysis in a cognitive dysfunction model (PMID 39374880), which is a downstream
association rather than a disease mechanism.

### Cellular processes and cell types

Affected processes: GO:0006090 pyruvate metabolic process, GO:0006086 acetyl-CoA
biosynthetic process from pyruvate, GO:0006629 lipid metabolic process, GO:0022008
neurogenesis, GO:0001764 neuron migration, GO:0007409 axonogenesis, GO:0042552
myelination, GO:1902600 proton transmembrane transport.

Cell types: neuron CL:0000540, Purkinje cell CL:0000121 (reduced dendritic arbors
demonstrated), cerebellar granule cell CL:0001031, oligodendrocyte CL:0000128
(myelination inferred), astrocyte CL:0000127 (lactate shuttle, inferred), skeletal
muscle fibre CL:0008002, fibroblast CL:0000057 (diagnostic tissue), hepatocyte
CL:0000182 (DLD subtype).

### Protein dysfunction

E1-alpha is a 390-residue protein with a 29-residue mitochondrial transit peptide
(UniProt P08559). Pathogenic missense variants act by impairing thiamine pyrophosphate
or Mg2+ binding, by destabilising the alpha2beta2 tetramer interface, or by reducing
protein steady-state level. No aggregation or gain-of-function mechanism is reported.
Structures of the human complex are available in the PDB (E1 component 1NI4, 3EXE).

### Metabolomics

Raised lactate, pyruvate and alanine in plasma, CSF and urine. In the zebrafish dldh
model, raised pyruvate and lactate were accompanied by raised valine, leucine,
isoleucine, alpha-ketoisovalerate and alpha-ketoglutarate (PMID 39163131), the
signature specific to E3 deficiency because DLD is shared with the branched-chain
ketoacid and 2-oxoglutarate dehydrogenase complexes. No MetaboLights or Metabolomics
Workbench study of a human PDC deficiency cohort was identified.

### Immune involvement and tissue damage

No autoimmune or immunodeficiency component. LONP1 loss can trigger mtDNA release and
cGAS-STING-dependent inflammation (PMID 42302976), which is relevant to the LONP1
subtype only and is inferred rather than demonstrated in these patients. Tissue damage
is by energy failure and necrosis, not fibrosis or inflammation. Oxidative stress is
plausible downstream of impaired NADPH supply but has not been quantified in patient
brain.

### Molecular profiling gaps

No transcriptomic, proteomic, single-cell, spatial transcriptomic or CRISPR screen
dataset specific to human PDC deficiency was identified in GEO, PRIDE, Human Cell Atlas
or DepMap. This is a documented gap.

---

## 7. Anatomical structures affected

### Organ level

**Primary:** brain (UBERON:0000955), central nervous system (UBERON:0001017).
**Secondary:** peripheral nervous system (UBERON:0000010), polyneuropathy in 59% of
survivors; skeletal muscle (UBERON:0001134), hypotonia and exercise intolerance; liver
(UBERON:0002107), hepatomegaly and fatty liver in DLD deficiency; eye
(UBERON:0000970), abnormal eye movements and ptosis.

Cardiovascular and respiratory involvement is minimal: across 149 HPO annotations there
is 1 cardiovascular and 2 respiratory terms, the latter being tachypnea HP:0002789 and
dyspnea HP:0002094, which are compensatory responses to acidosis rather than organ
disease.

### Brain regions

Basal ganglia UBERON:0002420, globus pallidus UBERON:0001875 (Leigh-like lesions in 12
of 62 MRI studies), corpus callosum UBERON:0002336 (agenesis or hypoplasia, a prenatal
developmental lesion), cerebellum UBERON:0002037 and cerebellar cortex UBERON:0002129
(Purkinje cell loss, progressive atrophy in LONP1 disease), brainstem UBERON:0002298,
cerebral white matter UBERON:0002316 (leukoencephalopathy in 6 of 62), lateral ventricle
UBERON:0002285 (ventriculomegaly), periventricular white matter UBERON:0012174.

### Lateralization

Lesions are predominantly bilateral and symmetric, which is characteristic of metabolic
rather than vascular injury. Unilateral periventricular leukomalacia is reported as an
exception (PMID 21895644).

### Tissue, cell and subcellular level

Nervous tissue UBERON:0003714 and skeletal muscle tissue UBERON:0002385 are the
affected tissue types. Cell types are listed in section 6. Subcellular localisation:
mitochondrion GO:0005739, mitochondrial matrix GO:0005759, pyruvate dehydrogenase
complex GO:0045254, mitochondrial pyruvate dehydrogenase complex GO:0005967.

---

## 8. Temporal development

### Onset

Congenital to adult, with a strong infantile mode. 77% of PDHA1 patients present
neonatally or in infancy (405 of 529), with pre- or perinatal abnormalities in 47%
(159 of 342) (PMID 41239557). In the Swedish cohort, prenatal onset occurred in 20
female and 2 male patients (PMID 41980228). Onset pattern is chronic with acute
decompensations superimposed; the neonatal form presents acutely with congenital lactic
acidosis.

### Stages

1. **Prenatal.** Structural brain lesions form in utero: corpus callosum agenesis,
   migration abnormality, intrauterine growth retardation. These are fixed at birth.
2. **Neonatal to infantile.** Congenital lactic acidosis, hypotonia, lethargy, feeding
   difficulty, seizures. Highest mortality.
3. **Childhood.** Global developmental delay, epilepsy, movement disorder, episodic
   decompensation with ataxia and dystonia triggered by illness or exertion.
4. **Survivor phase.** Progressive polyneuropathy, bulbar dysfunction, spasticity,
   fixed intellectual disability. Median age at last assessment 6 years, range 0-80.

### Progression

Variable rate. The Swedish neurological study title captures the spread: "From Severe
Neonatal Encephalopathy to Slowly Neurologic Progressive Disease" (PMID 41432672). The
course is stepwise rather than linear, with each metabolic crisis adding fixed deficit.
The disease is lifelong with no spontaneous remission. Treatment-induced remission of
episodes is achievable: relapses of dystonia, ataxia, exercise intolerance and lactic
acidosis were prevented in 15 of 15 affected individuals on ketogenic diet
(PMID 42559713).

### Critical periods

The therapeutic window is early. Brain-targeted AAV gene therapy in newborn mice
"significantly improved survival and restored PDH enzyme activity, metabolite profiles,
and brain histopathology to near wild-type levels. However, mice treated by postnatal
day 100 (P100) showed impaired motor function" (PMID 42436859). The same ceiling
appeared in the human phase III dichloroacetate trial, where lactate and survival moved
but the 4-month motor score did not. Prenatal lesions cannot be reversed by any
postnatal intervention, which sets the ultimate limit on treatment.

---

## 9. Inheritance and population

### Epidemiology

Birth prevalence 2.43 per 100,000 live births (95% CI 1.86-3.17), equivalent to 1 in
41,152. Point prevalence 0.44 per 100,000 population (95% CI 0.40-0.65). These are from
the only nationwide population-based study, covering all individuals diagnosed in
Sweden between 2003 and 2022 (n = 54) (PMID 41980228). Orphanet lists a point prevalence
of less than 1 per 1,000,000, which is lower than the measured Swedish figure and
should be updated.

### Inheritance patterns

X-linked for PDHA1 (81% of patients), autosomal recessive for PDHB, DLAT, PDHX, DLD,
PDP1 and LONP1. Inheritance HPO terms: X-linked inheritance HP:0001417 (or X-linked
dominant HP:0001423, since heterozygous females are affected), autosomal recessive
HP:0000007.

### Penetrance, expressivity and de novo rate

Penetrance is complete in hemizygous males. In heterozygous females, expressivity is
highly variable and depends on X-inactivation skewing, with the mouse showing roughly
40% PDH-negative brain cells as the mechanistic basis (PMID 23840713). "We detected 331
different (118 unpublished) PDHA1 variants, of which 75% (305/405) had occurred de
novo" (PMID 41239557), so most families have low recurrence risk. Germline mosaicism is
documented and means recurrence risk is low but not zero. Somatic mosaicism also occurs
and attenuates the phenotype: a mosaic male had PDC activity 27-37% of normal in
fibroblasts and skeletal muscle but normal activity in lymphocytes, with 60% of
fibroblasts E1-alpha positive (PMID 16412675). No genetic anticipation; this is not a
repeat expansion disorder.

### Sex ratio

**[computational, this work]** The sex ratio is inverted relative to a typical X-linked
disease. The Swedish PDHA1 subgroup is 30 female and 14 male, a female fraction of 0.68
(one-sided binomial p = 0.0113); the whole cohort is 35 of 54 female (p = 0.0201). The
international series is 53% female. The cause is nonsense-mediated decay: truncating
alleles are 4.0-fold enriched in females (11.0% of male cases versus 32.8% of female
cases, OR 0.253, 95% CI 0.175-0.366, p = 7.1e-15), because a hemizygous male with a
truncating allele in an NMD-competent exon makes no E1-alpha and does not survive
gestation. "Frameshift/nonsense (FS/N) variants in males (44/401, 11%) were confined to
regions escaping nonsense-mediated decay (NMD)" (PMID 41239557).

### Carrier frequency

**[computational, this work]** For the autosomal recessive genes, truncating-allele
carrier frequencies range from 1 in 1,836 (PDHX) to 1 in 4,372 (PDHB) in gnomAD v4
(table in section 4). Summing q^2 across the five genes predicts only 2.17e-7 affected
conceptions per birth, 1 in 4,600,845. Against the observed autosomal recessive residual
of 18.5% x 2.43e-5 = 4.50e-6 births, truncating alleles explain just **4.8%** of the
autosomal recessive case load. About 95% of autosomal recessive cases therefore arise
from missense and other non-truncating alleles, consistent with complete loss of E2 or
E1-beta being lethal. There is no carrier reservoir at all for the X-linked majority
subtype, since 75% of PDHA1 variants are de novo.

### Founder effects, consanguinity, geography

One founder allele is documented: DLD p.Asp479Val (also written D444V in the mature
protein) is homozygous in all 16 patients in an Israeli series and is an Ashkenazi
Jewish founder variant (PMID 34684524). Consanguinity contributes to the autosomal
recessive subtypes and to LONP1 (the p.Pro761Leu siblings had consanguineous parents,
PMID 30304514). No systematic geographic variation is established for PDHA1, which
behaves as a de novo mutation disease with no population clustering. Population-specific
prevalence data outside Sweden are not available.

### Age distribution

Median age at last assessment 6 years, range 0-80 years (n = 622) (PMID 41239557). The
distribution is bimodal in effect: a neonatal group with high early mortality,
predominantly male, and a surviving group skewed female and reaching adulthood.

---

## 10. Diagnostics

### Biochemical discriminator

The defining feature is **raised lactate with a normal lactate:pyruvate ratio**. The
lesion sits upstream of the respiratory chain, so lactate and pyruvate rise together
and the ratio stays at or below about 20-25. In respiratory chain disease the NADH/NAD+
ratio rises, pyruvate is pulled to lactate, and the ratio exceeds 25. A PDHA1 case
documents the pattern with raised plasma and CSF lactate, raised plasma pyruvate and a
normal ratio, with the diagnosis confirmed by fibroblast assay and E1-alpha mutation
analysis (PMID 21895644). The original biochemical method, incubating fibroblasts in
glucose medium and measuring accumulated lactate and pyruvate plus 1-14C-pyruvate
oxidation to 14CO2, is described in PMID 3136149. The assay has analytical limits: "the
values can fluctuate as a result of culture medium, cell passage number, cell number and
viability" (PMID 16120400).

Two exceptions break the rule and matter for the knowledge base:

- **LONP1 disease:** the fibroblast lactate:pyruvate ratio is raised while the plasma
  ratio is normal (PMID 30304514), so a plasma-only workup misses it.
- **Mosaicism:** the defect is tissue-restricted. "PDC activity was low in skin
  fibroblasts and skeletal muscle (27-37%) but normal in lymphocytes" (PMID 16412675).

### Laboratory tests

Plasma, CSF and urine lactate and pyruvate with calculated ratio; plasma amino acids for
alanine (hyperalaninemia HP:0003348 at 11/11 frequency); blood gas for metabolic
acidosis HP:0001942; urine organic acids to exclude organic acidemias; PDC enzyme
activity in cultured skin fibroblasts (CL:0000057) or skeletal muscle, expressed as
activated and non-activated fractions; E1-alpha immunoblot and immunocytochemistry,
which detects mosaicism. LOINC codes exist for lactate (2524-7 plasma, 2519-7 CSF) and
pyruvate (2532-0).

### Imaging and electrophysiology

Brain MRI is the structural test and should be read for the two lesion classes
separately: prenatal developmental lesions (corpus callosum agenesis, migration
abnormality, ventriculomegaly) and acquired clastic or Leigh-like lesions in the globus
pallidus and brainstem (PMID 34873726). MR spectroscopy shows a lactate peak. EEG is
used for epilepsy characterisation; epileptic encephalopathy with spasms and with
prominent focal seizures were the commonest syndromes in early-onset mitochondrial
disease, with PDC deficiency among the two diagnoses most associated with epilepsy
(PMID 31102535). Nerve conduction studies document the polyneuropathy present in 59% of
survivors.

### Genetic testing

Exome or genome sequencing is now the first-line test, because 81% of cases are PDHA1,
75% of PDHA1 variants are de novo and 69% are private, so no targeted panel assumption
holds. A mitochondrial disease gene panel covering PDHA1, PDHB, DLAT, DLD, PDHX, PDP1,
LONP1 and lipoylation genes is an acceptable alternative. Single-gene PDHA1 testing is
reasonable only when the biochemical and imaging picture is classic. Chromosomal
microarray is needed to detect the Xp22.12 contiguous gene deletions that account for
28 copy number loss records in ClinVar. mtDNA testing is used to exclude mitochondrial
DNA disease in the differential, not to diagnose this one; repeat expansion testing does
not apply. Where a variant of uncertain significance is found, the enzyme assay moves
from diagnosis to interpretation: it decides whether the variant reduces flux. The
positional prior from this work (OR 3.45 for pathogenicity within 10 residues of a
cofactor-binding site) supports a PP3-style weight for PDHA1 missense classification.

### Clinical criteria and differential diagnosis

The 2026 international consensus guideline is the current standard. "Each
recommendation was assigned a GRADE rating reflecting strength and quality of evidence.
Consensus was achieved using a Delphi methodology" (PMID 42823914), with 199
recommendations covering classification, recognition, diagnostic evaluation, dietary and
non-dietary management, surveillance, genetic counselling and transition to adult
services.

Differential diagnosis of congenital lactic acidosis with a normal lactate:pyruvate
ratio: pyruvate carboxylase deficiency (raised lactate with raised 3-hydroxybutyrate and
citrulline), biotinidase and holocarboxylase synthetase deficiency, lipoic acid
synthetase deficiency. With a raised ratio: respiratory chain complex deficiencies,
including complex I disease (PMID 26008862). Secondary lactic acidosis from
hypoperfusion, respiratory failure or sepsis must be excluded first, and transient
neonatal hyperlactatemia can resolve spontaneously (PMID 32312239). Leigh syndrome is a
radiological and clinical syndrome, not a separate diagnosis: 3 of 4 patients in an
Argentine PDHA1 series met Leigh criteria (PMID 41432672).

### Screening

PDC deficiency is **not** on any newborn screening panel. There is no acylcarnitine or
amino acid marker detectable by the standard tandem mass spectrometry newborn screen,
and lactate is not measured on dried blood spots. Carrier screening is of little value,
as shown in section 9: truncating alleles cover 4.8% of autosomal recessive cases and
the X-linked majority is de novo. Cascade testing of relatives is appropriate only for
the autosomal recessive subtypes and for confirmed inherited PDHA1 alleles.

---

## 11. Outcome and prognosis

### Survival and mortality

In the Swedish nationwide cohort, 8 of 54 patients (15%) died during a study period
covering diagnoses from 2003 to 2022. Causes were congenital lactic acidosis (4), stroke
(2) and infection (2) (PMID 41980228). Survival is strongly sex-dependent: 97% of
affected females survived while more than 40% of affected males died, log-rank p < 0.001.
Reconstructing the counts gives an odds ratio of 21.8 (Fisher p = 0.0024)
**[computational, this work]**. The phase III dichloroacetate trial reported that
"Survival of participants was significantly greater than that of a natural history
cohort (log-rank P = 0.027)" (PMID 42770298). No 5-year or 10-year survival rates have
been published in a form that permits a standard actuarial estimate.

### Morbidity and function

Intellectual disability in 33 of 42 (79%), significant impairment of adaptive
functioning in 31 of 35 (89%), ambulatory in 27 of 39 (69%) but age-appropriate walking
in only 8 of 39 (21%), polyneuropathy in 24 of 41 (59%), bulbar symptoms in 22 of 41
(54%), spasticity in 19 of 41 (46%), ataxia in 13 of 41 (32%), dystonia in 9 of 41 (22%),
lifetime epilepsy in 16 of 41 (39%) (PMID 42559713).

### Complications

Metabolic crisis with lactic acidosis, status epilepticus and epilepsia partialis
continua, stroke-like episodes, aspiration from bulbar dysfunction, failure to thrive
and feeding dependence, contractures from spasticity.

### Prognostic factors

1. **Sex**, acting through X-inactivation mosaicism, is the strongest single factor.
2. **Variant class and position.** Truncating alleles in NMD-competent regions are
   incompatible with male survival. Frameshift and nonsense variants in the
   NMD-predicted region increase the odds of fetal findings 3.9-fold (95% CI
   1.54-11.04) and of neonatal presentation 3.01-fold (95% CI 1.279-7.616)
   (PMID 41239557).
3. **Age at onset.** Prenatal onset carries fixed structural lesions and worse outcome.
4. **Presence of prenatal lesions on MRI**, which no treatment reverses.
5. **Ketogenic diet**, which prevents episodic relapse (15 of 15) and reduces seizures
   (8 of 9).

### Prognostic biomarkers

Plasma lactate is the accepted biochemical response marker and fell by 0.48 mmol/L, 20%,
on dichloroacetate (P = 0.006). Residual PDC activity in fibroblasts correlates with
severity in principle but has not been shown to predict outcome quantitatively in a
cohort. No validated prognostic biomarker panel exists.

---

## 12. Treatment

No curative treatment exists. "While no curative treatment exists for PDCD, certain
therapeutic modalities may improve prognosis and ameliorate symptom severity"
(PMID 41898592).

### Ketogenic diet (NCIT:C62282)

The intervention with the most consistent clinical effect. It bypasses the block
entirely by supplying acetyl-CoA from fatty acid oxidation and ketone bodies, so unlike
the pharmacological agents it is not limited by residual enzyme activity. In the Swedish
cohort, "Ketogenic diet treatment, administered to 30 individuals, was effective in both
prenatal- and postnatal-onset disease. Seizure frequency decreased in individuals with
epilepsy (8/9; 89%) and relapses of dystonia, ataxia, exercise intolerance, and lactic
acidosis were prevented in all affected individuals (15/15)" (PMID 42559713). A global
practice review covering 40 studies and 129 published patients found that "All physician
respondents supported referral for KDT at diagnosis regardless of genotype", with
classical ketogenic diets most commonly prescribed and target beta-hydroxybutyrate
typically 2-4 mmol/L (PMID 42341672). A retrospective inborn-error cohort reported
clinical benefit in 84% of patients, seizure reduction above 50% in 73.9% of 23 children
with epilepsy including 4 seizure-free, improvement in ataxia in 83.3% and involuntary
movements in 60%, with lactate falling in all PDCD patients; the diet was stopped in 12
patients for insufficient efficacy (5) or adverse effects (7) (PMID 42012479). The
evidence grade is low: case reports and series plus one national cohort, with no
randomised comparison.

### Dichloroacetate (CHEBI:36386, NCIT:C61191 dichloroacetic acid)

A pyruvate analogue that inhibits pyruvate dehydrogenase kinase, keeping E1 in its
dephosphorylated active state so residual enzyme carries more flux. "Dichloroacetate
(DCA) is an orally administered structural analog of pyruvate, an endogenous pyruvate
dehydrogenase kinase inhibitor" (PMID 42770298). The phase III crossover trial in 34
children (NCT02616484) gave a mixed result: "The primary endpoint, ObsROmotor, was not
statistically significantly different between the treatment and placebo groups
(P = 0.512). However, longer-term treatment, including the open-label extension, showed
a statistically significant treatment effect (P = 0.002), especially in participants
with higher baseline motor impairment (ObsROmotor >= 8; P = 0.001). DCA decreased plasma
lactate -0.48 (0.82) mmol/L (-20%; P = 0.006). Survival of participants was
significantly greater than that of a natural history cohort (log-rank P = 0.027)"
(PMID 42770298). Dosing is assigned by **GSTZ1 haplotype** (PharmGKB-relevant
pharmacogenomics), which governs biotransformation and peripheral neuropathy risk
(PMID 18647626). Expanded access is available under NCT06931262. The outcome instrument
was purpose-built for this trial (PMID 29129554).

### Thiamine (NCIT:C911; CHEBI:26948 thiamine, CHEBI:9532 thiamine pyrophosphate)

Pharmacological thiamine at high dose. Mechanistically targeted rather than general: it
can only help where the variant weakens cofactor binding, which the positional analysis
in section 4 shows is where pathogenic PDHA1 missense variants concentrate. All 4
patients in an Argentine series received thiamine plus ketogenic diet with favourable
outcomes for seizure control, neurodevelopment and metabolic stability (PMID 41432672).
In the C. elegans DLD model, of dichloroacetate, thiamine, riboflavin, AICAR,
L-carnitine and lipoic acid tested, "Only dichloroacetate and thiamine showed individual
and synergistic therapeutic benefits" (PMID 36278487). Thiamine also improved swim
activity in the dldh zebrafish (PMID 39163131).

### Phenylbutyrate (sodium phenylbutyrate NCIT:C1314; glycerol phenylbutyrate)

Acts on the same regulatory node as dichloroacetate by a different route, increasing the
unphosphorylated active fraction of E1. Sodium phenylbutyrate completed a phase 2 study
with a single participant (NCT03734263). Glycerol phenylbutyrate (RAVICTI) is in a phase
2 trial of 15 participants, recruiting since October 2025 (NCT06887777).

### Triheptanoin (NCIT:C165631)

An odd-chain triglyceride that supplies anaplerotic C5 ketone bodies, filling the TCA
cycle downstream of the block. A phase 1 study in 6 children with primary PDC deficiency
is recruiting (NCT06340685). An earlier compassionate-use protocol is closed
(NCT01461304).

### Gene therapy

Preclinical only, no human trial. In a brain-specific Pdha1 knockout mouse, "Low-dose
AAV-F and high-dose AAV9 significantly improved survival and restored PDH enzyme
activity, metabolite profiles, and brain histopathology to near wild-type levels.
However, mice treated by postnatal day 100 (P100) showed impaired motor function"
(PMID 42436859). AAV-F gave broad CNS transduction with minimal liver expression. No
CRISPR, antisense oligonucleotide, siRNA, mRNA, cell therapy or immunotherapy programme
exists for this disease.

### Supportive care and rehabilitation

Carnitine (NCIT:C61619) and lipoic acid (CHEBI:16494) are used empirically without
controlled evidence; neither helped in the C. elegans screen. Antiseizure medication,
gastrostomy feeding for bulbar dysfunction, physiotherapy (NCIT:C15346), occupational
therapy (NCIT:C15349), speech and language therapy (NCIT:C15360), orthopaedic management
of spasticity. Emergency management avoids glucose-only intravenous regimens and treats
acidosis. No surgical intervention is specific to this disease.

### Treatment algorithm

1. Confirm diagnosis, then start ketogenic diet at diagnosis regardless of genotype.
2. Add high-dose thiamine, with the strongest rationale for PDHA1 missense variants near
   cofactor-binding residues.
3. Consider dichloroacetate with GSTZ1-guided dosing, monitoring for peripheral
   neuropathy. Expect lactate reduction, and expect motor benefit only over long
   exposure and mainly in those with higher baseline impairment.
4. Treat epilepsy, feeding and spasticity symptomatically.
5. Write an emergency protocol avoiding glucose loading.
6. Enrol in natural history studies (NCT03056794, n = 150; NCT05257005, n = 50).

### Trial summary

| NCT | Intervention | Phase | n | Status |
|---|---|---|---|---|
| NCT02616484 | sodium dichloroacetate | 3 | 34 | active, not recruiting |
| NCT06887777 | glycerol phenylbutyrate | 2 | 15 | recruiting |
| NCT03734263 | sodium phenylbutyrate | 2 | 1 | completed |
| NCT06340685 | triheptanoin | 1 | 6 | recruiting |
| NCT06931262 | dichloroacetate | expanded access | n/a | available |
| NCT01461304 | triheptanoin | expanded access | n/a | no longer available |
| NCT03056794 | natural history | observational | 150 | recruiting |
| NCT05257005 | natural history | observational | 50 | unknown |

---

## 13. Prevention

### Primary prevention

Not possible for de novo variants, which account for 75% of PDHA1 cases. For families
with a known pathogenic variant, prevention is reproductive: preimplantation genetic
testing for monogenic disease, prenatal diagnosis by chorionic villus sampling or
amniocentesis with targeted variant testing, and donor gametes. For the autosomal
recessive subtypes, counselling about consanguinity applies.

### Secondary prevention

No population newborn screening exists and none is currently feasible, since lactate is
not measurable on routine dried blood spots and there is no acylcarnitine or amino acid
signature on the standard tandem mass spectrometry panel. Early recognition therefore
depends on clinical suspicion when a neonate has unexplained lactic acidosis with a
normal lactate:pyruvate ratio, hypotonia or corpus callosum agenesis on imaging. Rapid
exome or genome sequencing in the neonatal intensive care setting is the practical
substitute for screening and has the strongest claim to improving outcome, given that
the mouse gene therapy data put the therapeutic window in the newborn period.

Carrier screening has low yield for this disease **[computational, this work]**:
truncating alleles cover only 4.8% of the autosomal recessive case load, and the X-linked
majority subtype has no carrier reservoir. A gene panel built on truncating alleles would
miss nearly all cases.

### Tertiary prevention

This is where most of the achievable benefit sits. Ketogenic diet prevented relapses of
dystonia, ataxia, exercise intolerance and lactic acidosis in 15 of 15 affected
individuals (PMID 42559713). Written emergency protocols avoiding glucose loading,
prompt treatment of intercurrent infection (2 of 8 deaths), seizure control, nutritional
support and aspiration prevention, and surveillance as specified in the 2026 consensus
guideline (PMID 42823914).

### Counselling

For PDHA1, 75% de novo means recurrence risk for most couples is low, with a residual
risk from germline mosaicism that should be stated rather than quoted as zero. An
affected female transmits the variant to 50% of offspring of either sex, with daughters
variably affected and sons severely affected or non-viable. For the autosomal recessive
subtypes, recurrence risk is 25% per pregnancy. Carrier testing of relatives is
appropriate for inherited alleles only.

### Not applicable

Immunization, vector control, sanitation and environmental remediation have no role in a
monogenic metabolic disease. No prophylactic medication prevents onset.

---

## 14. Other species and natural disease

### Orthologous genes

| Species | NCBI Taxon | PDHA1 ortholog | NCBI Gene |
|---|---|---|---|
| Human | 9606 | PDHA1 | 5160 |
| Mouse | 10090 | Pdha1 | 18597 |
| Rat | 10116 | Pdha1 | 29554 |
| Zebrafish | 7955 | pdha1a / pdha1b | 436248 / 393932 |
| C. elegans | 6239 | pdha-1 | 174987 |
| D. melanogaster | 7227 | Pdha | 38438 |

DLD orthologs: mouse Dld (13382), zebrafish dldh, C. elegans dld-1. The complex is
conserved from bacteria (E. coli aceE, aceF, lpdA) to humans, and the thiamine
pyrophosphate binding fold is one of the most conserved enzyme architectures known,
which is why the cofactor-site clustering of pathogenic variants in section 4 is
expected.

### Natural disease in other species

No naturally occurring pyruvate dehydrogenase complex deficiency is recorded in OMIA for
companion animals, livestock or wildlife. A related entity exists: thiamine deficiency
in ruminants, carnivores and farmed fish inactivates the complex functionally by
removing its cofactor and produces an analogous encephalopathy
(polioencephalomalacia in cattle and sheep, Chastek paralysis in mink and foxes), with
bilateral symmetric necrosis of grey matter that resembles the Leigh-like pattern. This
is an acquired cofactor-deficiency phenocopy rather than a Mendelian disease, and it is
the strongest comparative-pathology argument that the human lesions arise from loss of
complex flux in high-demand grey matter. No VBO breed predisposition applies. There is
no zoonotic potential and no cross-species transmission; the disease is genetic.

### Comparative pathology

The mouse reproduces the sex-dependent lethality exactly, with prenatal male death and
viable heterozygous females (PMID 23840713). Zebrafish dldh knockouts survive to larval
stages and show liver and muscle involvement more prominently than brain
(PMID 39163131), which differs from the human nervous-system dominance and reflects
species differences in the metabolic burden of the developing brain. C. elegans dld-1
knockdown reproduces pyruvate accumulation and neuromuscular dysfunction without
respiratory chain impairment (PMID 36278487), which isolates the substrate-supply defect
cleanly.

---

## 15. Model organisms

### Mouse (NCBITaxon:10090; MGI)

**Systemic Pdha1 knockout** (PMID 23840713). "Male embryos died prenatally but
heterozygous females were born. PDC activity was reduced in the brain and other tissues
in female progeny compared to age-matched control females. Immunohistochemical analysis
of several brain regions showed that approximately 40% of cells were PDH(-)." In brain
slices from 15-day-old deficient females, oxidation of glucose to CO2 and incorporation
of glucose carbon into fatty acids were both reduced. At 35 days there were alterations
in white and grey matter, reduced total cell number and reduced dendritic arbors in
Purkinje neurons, with reduced cell proliferation, migration and neuronal
differentiation pre- and postnatally. Locomotor activity in a novel environment was
normal.

*Recapitulation:* excellent for sex-dependent lethality, X-inactivation mosaicism,
reduced lipogenesis from glucose carbon and developmental brain lesions. *Limitations:*
normal locomotor activity, so the movement disorder is not reproduced; lactic acidosis
severity is not directly comparable.

**Brain-specific conditional Pdha1 knockout** (PMID 42436859). Used to test
intracerebroventricular AAV9 and the synthetic neurotropic AAV-F capsid carrying human
PDHA1 under a CAG promoter in newborns. Low-dose AAV-F and 10-fold higher-dose AAV9
improved survival and restored PDH activity, metabolite profiles and brain
histopathology to near wild-type; treatment by postnatal day 100 left motor function
impaired. *Application:* defines the therapeutic window and nominates AAV-F as the
capsid for CNS-restricted delivery.

**Hippocampus-restricted PDHA1 knockout** (PMID 39374880). Cognitive impairment with
attenuated aerobic glycolysis. *Application:* isolating the cognitive component.
*Limitation:* built for a pharmacology study rather than as a disease model.

### Zebrafish (NCBITaxon:7955; ZFIN)

**dldh-cri3 knockout** (PMID 39163131), the first viable vertebrate DLD deficiency
model. Shortened larval survival, uninflated swim bladder, hepatomegaly, fatty liver,
reduced swim activity, raised pyruvate and lactate, raised valine, leucine, isoleucine,
alpha-ketoisovalerate and alpha-ketoglutarate, and enlarged mitochondria with severe
cristae disruption in liver, intestine and muscle. Probucol and thiamine improved swim
activity. *Recapitulation:* good for the combined PDC plus branched-chain ketoacid
dehydrogenase signature of E3 deficiency and for liver involvement. *Limitation:* brain
pathology is not the dominant feature, unlike the human disease.

### C. elegans (NCBITaxon:6239; WormBase)

**Graded dld-1(RNAi)** (PMID 36278487). Raised pyruvate, reduced brood size, adult length
and neuromuscular function, induction of the mitochondrial unfolded protein response and
adaptive mitochondrial proliferation, reduced ATP with unchanged respiratory chain
enzyme activities and membrane potential. Of six empirically used supplements, only
dichloroacetate and thiamine showed benefit. *Application:* dose-graded severity and
rapid therapeutic screening. *Limitation:* no nervous system anatomy comparable to the
human lesions.

### Cellular models

Primary patient skin fibroblasts (CL:0000057) are the standard in vitro system, used for
PDC activity assay, lactate:pyruvate ratio, 1-14C-pyruvate oxidation, E1-alpha
immunoblot and immunocytochemistry, and for rescue experiments such as wild-type LonP1
overexpression (PMID 30304514). No PDC deficiency iPSC line, cerebral organoid model or
CRISPR screen dataset was identified.

### Resources

MGI (mouse), RGD (rat), ZFIN (zebrafish), WormBase (C. elegans), Alliance of Genome
Resources, IMPC and KOMP for Pdha1 alleles, IMSR and MMRRC for strain distribution.

---

## Hypotheses supported and refuted

### Supported

1. **Pathogenic PDHA1 missense variants cluster at the thiamine pyrophosphate cofactor
   site.** Median distance 10 versus 24 residues, Mann-Whitney p = 5.6e-08; OR 3.45
   (95% CI 2.05-5.80) within 10 residues. Mechanism: impaired cofactor binding or
   active-site geometry.
2. **Selective constraint tracks inheritance mode.** PDHA1 LOEUF 0.144 with 1 observed
   pLoF against 32.98 expected, versus LOEUF 0.59-0.82 for the autosomal genes.
   Mechanism: X-linked hemizygous lethality purges truncating alleles within a
   generation.
3. **Nonsense-mediated decay sets the inverted sex ratio.** Truncating alleles 4.0-fold
   enriched in females, OR 0.253 (95% CI 0.175-0.366), p = 7.1e-15.
4. **Truncating alleles cannot account for the autosomal recessive case load.**
   Predicted 1 in 4.6 million from gnomAD against an observed autosomal recessive
   residual of 4.50e-6 births; 4.8% coverage.
5. **Orphanet frequency classes are correctly calibrated for this disease.** 5 of 5
   testable terms fall inside their assigned band.
6. **LONP1 acts through E1-alpha hyperphosphorylation, not through the complex itself.**

### Refuted

1. **The residues 112-224 window is an independent determinant of pathogenicity.**
   Refuted: adjusted OR 0.988 (95% CI 0.542-1.800), p = 0.97. The window was a
   by-product of 8 of 12 cofactor residues lying inside it.
2. **Arginine residues are preferentially mutated in pathogenic PDHA1 alleles.**
   Refuted at the variant level: OR 1.08, p = 0.86. The published arginine excess is a
   case-count effect from recurrent alleles.
3. **Pathogenic variants target the regulatory phosphoserines Ser232/293/300.** Not
   supported as an independent effect; the apparent shift (median 48 versus 67.5,
   p = 0.0019) is confounded by the overall distribution shift toward the catalytic
   domain.

---

## Limitations

1. The population epidemiology rests on a single country (Sweden, n = 54). Birth
   prevalence may differ elsewhere, and no non-European population data exist.
2. ClinVar P/LP versus VUS is an imperfect proxy for pathogenic versus benign. VUS are
   enriched for genuinely pathogenic alleles, which biases the cofactor-proximity odds
   ratios toward the null; the true effect is probably larger than 3.45.
3. The carrier frequency calculation counts only LOFTEE high-confidence truncating
   alleles. Pathogenic missense alleles were not included because no calibrated
   classifier exists for these genes, so the 4.8% figure is a lower bound on predicted
   prevalence and an upper bound on the gap it describes.
4. The survival odds ratio of 21.8 was reconstructed from reported percentages, not from
   individual-level data, and its confidence interval is wide.
5. No human transcriptomic, proteomic, metabolomic or single-cell dataset for this
   disease was found in public repositories, so section 6 relies on model organisms for
   the lipogenesis and neurodevelopmental steps.
6. Steps 9 (acetylcholine) and the peripheral nerve mechanism in step 8 of the causal
   chain are inferred from biochemistry and have not been demonstrated in patient
   tissue.
7. The 2026 consensus guideline (PMID 42823914) was read through its abstract; the
   individual GRADE ratings of its 199 recommendations were not available.

## Future directions

1. Test the cofactor-proximity prior against functional assay data to establish whether
   it merits formal ACMG PP3 or PM1 weight for PDHA1.
2. Test the prediction that thiamine responsiveness is concentrated in variants within
   10 residues of a cofactor-binding site. This is directly testable in existing
   fibroblast collections.
3. Add polyneuropathy (HP:0001271) and bulbar dysfunction (HP:0001283) to the ORPHA:765
   annotation set, and update the Orphanet prevalence from less than 1 per 1,000,000 to
   the measured 0.44 per 100,000 point prevalence.
4. Determine whether dichloroacetate benefit concentrates in the LONP1 and PDP1
   subtypes, where the lesion is regulatory and the complex is structurally intact.
5. Run a randomised or registry-controlled evaluation of ketogenic diet, which currently
   has the largest apparent effect on the weakest study design.
6. Move AAV-F gene therapy toward a neonatal trial, given that the mouse data place the
   window before postnatal day 100 and that rapid genome sequencing can now deliver a
   diagnosis in that window.

---

## Ontology terms for the knowledge base entry

**Disease:** MONDO:0019169 and the six subtype terms listed in section 1.

**Genes:** HGNC:8806 PDHA1, HGNC:8808 PDHB, HGNC:2896 DLAT, HGNC:21350 PDHX, HGNC:2898
DLD, HGNC:9279 PDP1, HGNC:9479 LONP1.

**GO biological process:** GO:0006090, GO:0006086, GO:0006099, GO:0006629, GO:0022008,
GO:0001764, GO:0042552, GO:0009048.

**GO molecular function:** GO:0004739 pyruvate dehydrogenase (acetyl-transferring)
activity, GO:0004742 dihydrolipoyllysine-residue acetyltransferase activity, GO:0004148
dihydrolipoyl dehydrogenase activity, GO:0004741 pyruvate dehydrogenase (acetyl-
transferring) phosphatase activity, GO:0004252 serine-type endopeptidase activity
(LONP1), GO:0030976 thiamine pyrophosphate binding.

**GO cellular component:** GO:0005739, GO:0005759, GO:0045254, GO:0005967.

**UBERON:** 0000955 brain, 0001017 CNS, 0002420 basal ganglia, 0001875 globus pallidus,
0002336 corpus callosum, 0002037 cerebellum, 0002129 cerebellar cortex, 0002298
brainstem, 0002316 cerebral white matter, 0002285 lateral ventricle, 0012174
periventricular white matter, 0000010 peripheral nervous system, 0001134 skeletal muscle,
0002107 liver, 0000970 eye.

**CL:** 0000540 neuron, 0000121 Purkinje cell, 0001031 cerebellar granule cell, 0000128
oligodendrocyte, 0000127 astrocyte, 0008002 skeletal muscle fibre, 0000057 fibroblast,
0000182 hepatocyte.

**CHEBI:** 15361 pyruvate, 24996 lactate, 15351 acetyl-CoA, 9532 thiamine pyrophosphate,
26948 thiamine, 16977 L-alanine, 16494 lipoic acid, 36386 dichloroacetate, 17968
butyrate (phenylbutyrate class).

**NCIT:** C103968 pyruvate dehydrogenase deficiency, C62282 ketogenic diet, C911
thiamine, C1314 sodium phenylbutyrate, C165631 triheptanoin, C61619 levocarnitine,
C15346 physical therapy, C15349 occupational therapy, C15360 speech therapy.

**HPO:** as listed throughout section 3, with HP:0001263 and HP:0003128 as the two terms
annotated across all six subtypes.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 27 |
| On topic | 25 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 149 |
| Resolved | 128 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 19 |
| Terms whose name was checked | 22 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 10 |
| Terms whose name is worth a second look | 10 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0019169` (3 mentions) - the report calls it "MONDO"; MONDO calls it **pyruvate dehydrogenase deficiency**
- `DOID:3649` (1 mention) - the report calls it "DOID"; DOID calls it **pyruvate decarboxylase deficiency**
- `NCIT:C103968` (1 mention) - the report calls it "NCIT"; NCIT calls it **Pyruvate Dehydrogenase Deficiency**
- `MONDO:0009502` (1 mention) - the report calls it "DLAT"; MONDO calls it **pyruvate dehydrogenase E2 deficiency**
- `HP:0001249` (4 mentions) - the report calls it "Impaired adaptive functioning", "Intellectual disability"; HP calls it **Intellectual disability**
- `HP:0001332` (4 mentions) - the report calls it "Dystonia", "Basal ganglia damage **leads to** dystonia"; HP calls it **Dystonia**
- `CL:0000127` (1 mention) - the report calls it "lactate shuttle, inferred"; CL calls it **astrocyte**
- `CL:0000057` (3 mentions) - the report calls it "diagnostic tissue"; CL calls it **fibroblast**
- `CL:0000182` (1 mention) - the report calls it "DLD subtype"; CL calls it **hepatocyte**
- `UBERON:0002316` (1 mention) - the report calls it "leukoencephalopathy in 6 of 62"; UBERON calls it **white matter**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `UBERON:0012174` (obsolete geniculate nucleus) (1 mention)
- `GO:0005967` (obsolete mitochondrial pyruvate dehydrogenase complex) (2 mentions) - replaced by `GO:0045254`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0010717` (1 mention) - the report calls it "PDHA1"; MONDO calls it **pyruvate dehydrogenase E1-alpha deficiency**, and lists "PDHAD" among its other names
- `MONDO:0013580` (1 mention) - the report calls it "PDHB"; MONDO calls it **pyruvate dehydrogenase E1-beta deficiency**, and lists "PDHBD" among its other names
- `MONDO:0009503` (1 mention) - the report calls it "PDHX"; MONDO calls it **pyruvate dehydrogenase E3-binding protein deficiency**, and lists "PDHXD" among its other names
- `MONDO:0009529` (1 mention) - the report calls it "DLD"; MONDO calls it **pyruvate dehydrogenase E3 deficiency**, and lists "DLDD" among its other names
- `MONDO:0012120` (1 mention) - the report calls it "PDP1"; MONDO calls it **pyruvate dehydrogenase phosphatase deficiency**, and lists "PDHPD" among its other names
- `HP:0001271` (4 mentions) - the report calls it "Polyneuropathy", "Add polyneuropathy"; HP calls it **Polyneuropathy**
- `HP:0001283` (3 mentions) - the report calls it "Bulbar signs"; HP calls it **Bulbar palsy**, and lists "Bulbar palsies" among its other names
- `HP:0001250` (4 mentions) - the report calls it "Lifetime epilepsy"; HP calls it **Seizure**, and lists "Epilepsy" among its other names
- `HP:0002540` (1 mention) - the report calls it "Not ambulatory"; HP calls it **Inability to walk**, and lists "Non-ambulatory" among its other names
- `UBERON:0002285` (1 mention) - the report calls it "ventriculomegaly"; UBERON calls it **telencephalic ventricle**, and lists "tectal ventricle" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001249` - called "Impaired adaptive functioning", "Intellectual disability"
- `HP:0001271` - called "Polyneuropathy", "Add polyneuropathy"
- `HP:0001332` - called "Dystonia", "Basal ganglia damage **leads to** dystonia"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `GARD`, `NANDO`, `NORD`, `OMIM`.
