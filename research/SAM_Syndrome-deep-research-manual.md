---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-12T22:18:34Z'
end_time: '2026-12-12T22:29:48Z'
duration_seconds: 674.0
citation_count: 48
notes: >
  No automated deep-research provider was available in this environment (no
  provider API keys were configured and the claude CLI was not signed in, so
  the claude_code provider could not run). This review was compiled by direct
  PubMed/literature search (PubMed E-utilities searches for "SAM syndrome
  desmoglein", "severe dermatitis multiple allergies metabolic wasting",
  "desmoplakin SAM syndrome", desmoglein 1 and eosinophilic esophagitis, and
  related queries; abstracts and, where available, PMC full texts were read).
  Every PMID below was retrieved in this session. ClinicalTrials.gov could not
  be queried directly from this environment (host not reachable); a web
  search for registered SAM syndrome or desmoglein 1 trials returned none.
---

## Question

Provide a disease-level review of SAM syndrome (severe dermatitis, multiple
allergies and metabolic wasting; MONDO:0014218; OMIM 615508) suitable for
dismech curation: disease framing and lump/split, etiology and genetics
(variant classes, penetrance, modifiers, allelic disorders), mechanism,
histopathology, phenotypes with frequencies where available, subtypes with
MONDO/OMIM identifiers, diagnosis and biomarkers, epidemiology, treatments
(including standalone drugs, supportive care and surgery), clinical trials,
and natural history and outcomes.

## Output

# SAM Syndrome (DSG1; SAM-like disease from DSP)

## 1. Disease framing and lump/split

SAM syndrome was defined in 2013 in two consanguineous families with
congenital erythroderma, palmoplantar keratoderma, hypotrichosis, severe food
allergies, markedly raised IgE, recurrent infections and metabolic wasting,
caused by homozygous loss-of-function variants in DSG1, which encodes the
desmosomal cadherin desmoglein 1 (PMID:23974871). Desmoglein 1 is the dominant
desmosomal cadherin of the upper spinous and granular layers of the epidermis,
and the disease belongs with Netherton syndrome and peeling skin syndrome type
B in a group of recessive disorders of upper-epidermal adhesion and
desquamation that share erythroderma, barrier failure and multiple allergies
(PMID:25282561, PMID:24636350, PMID:29349851, PMID:26164154). MONDO:0014218 and
OMIM 615508 are defined by DSG1. A clinically overlapping SAM-like disease is
caused by heterozygous, usually de novo, missense variants in the spectrin
repeat 6 region of the desmoplakin (DSP) plakin domain (PMID:26073755,
PMID:31106887, PMID:31037311, PMID:29066275). Reviews and case reports now
describe SAM syndrome as caused by biallelic DSG1 or heterozygous DSP variants
(PMID:36140582, PMID:33818390, PMID:39644136), but no separate MONDO or OMIM
identifier exists for the DSP form, so a single disorder entry with genetic
heterogeneity is the natural framing. The same DSP spectrin repeat also
causes erythrokeratodermia-cardiomyopathy syndrome (PMID:26604139), and
cardiomyopathy risk distinguishes DSP-related from DSG1-related cases
(PMID:31037311).

The allelic disorder is striate palmoplantar keratoderma type 1: heterozygous
DSG1 null alleles cause keratoderma alone, and heterozygous carriers in the
SAM families have keratoderma (PMID:23974871, PMID:34352264). Severity tracks
residual functional desmoglein 1 rather than allele number: a homozygous
leaky splice allele (c.685-3T>A) that leaves some wild-type transcript causes
only non-syndromic striate keratoderma (PMID:40878888), and conversely a
single dominant-negative transmembrane allele can cause SAM syndrome
(PMID:34352264, PMID:30943110).

## 2. Genetics

### Variant classes
SAM-causing DSG1 alleles include canonical splice-site variants (the founder
c.49-1G>A signal-peptide splice allele and c.1892-1delG), frameshift and
nonsense variants, deep-intronic splice variants, missense variants and, more
recently, a gross deletion (PMID:23974871, PMID:27154412, PMID:25041099,
PMID:33818390, PMID:39644136, PMID:41781296). In a 2026 Dutch/Belgian/French
series, eleven novel DSG1 variants across three SAM and eleven PPK patients
comprised missense (n=4), nonsense (n=4), splice-site (n=2), small
deletion/duplication (n=3) and one gross deletion (PMID:41781296). Truncating
alleles cause nonsense-mediated decay and loss of desmoglein 1
(PMID:25041099); a deep-intronic c.1688-30A>T allele creates a cryptic splice
site leading to NMD, so intronic DSG1 regions must be analysed when only one
variant is found (PMID:33818390). Further homozygous families have been
reported from Norway (milder disease; PMID:26288349), India (PMID:33666035,
PMID:38240109), Spain (PMID:32126589), Turkey (missense p.Trp303Cys with
pulmonary stenosis; PMID:39644136) and China (PMID:27154412, PMID:33818390).
A compound heterozygote carrying one dominant and one recessive DSG1 allele
had atypical SAM syndrome (PMID:27632246), and Japanese cases suggest
genotype-phenotype correlation by variant type and position
(PMID:34657339).

### Dominant-negative DSG1
The heterozygous DSG1 transmembrane-domain variant G562R causes SAM syndrome.
Modelling predicts it shortens the transmembrane domain, and it compromises
lipid-raft association and desmosome incorporation (PMID:30943110). Compared
with a PPK-causing transmembrane variant, the SAM allele is stable and acts
dominant-negatively, whereas the PPK allele is unstable and acts by loss of
function (PMID:34352264).

### DSP
De novo heterozygous DSP missense variants in spectrin repeat 6
(p.His586Pro, p.His586Tyr, p.Ser610Pro) cause a SAM-like disease with woolly
hair, nail dystrophy, pustulosis and a cardiomyopathy risk
(PMID:26073755, PMID:31037311, PMID:31106887, PMID:29066275).

### Penetrance and modifiers
No quantitative penetrance estimate exists. Biallelic null DSG1 carriers in
the reported families are all affected, and heterozygous carriers show
palmoplantar keratoderma (PMID:23974871). Clinical expression is extremely
variable even with predicted-null alleles, which led Taiber et al. to
propose potent modifier traits (PMID:29604126); no modifier gene has been
identified. Severity correlates with total versus partial loss of
extracellular DSG1 in skin, and extracellular/transmembrane variants are
more severe than intracellular ones (PMID:41781296).

## 3. Mechanism

1. **Loss of desmoglein 1 from the keratinocyte surface.** Both founding
   alleles abolish membrane DSG1 (PMID:23974871). The signal-peptide allele
   impairs trafficking: the mutant inserts poorly into the ER and accumulates
   in the cytoplasm; a retromer (VPS35)-dependent recycling pathway returns
   Dsg1 to the membrane, and the retromer chaperone R55 restored membrane
   localization of the SAM signal-peptide mutant in vitro and enhanced Dsg1 at
   the membrane in mouse epidermis (PMID:36495876). This is preclinical.
2. **Desmosome failure in the upper epidermis.** Electron microscopy shows
   uneven, abnormal desmosomes confined to the upper epidermis and
   acantholysis in all patients; in DSP disease keratin filaments detach from
   poorly formed desmosomal plaques and corneodesmosomes are almost absent
   (PMID:23974871, PMID:26073755). A distinct "desmosomal-type acantholysis"
   histological pattern has been defined across desmosomal genodermatoses
   including SAM syndrome (PMID:42029647).
3. **Barrier failure and allergic sensitization.** Barrier dysfunction is
   proposed to expose the immune system to environmental antigens and drive
   Th2 responses; DSP-SAM infants were sensitized to foods never eaten
   (PMID:23974871, PMID:26073755).
4. **Keratinocyte-intrinsic inflammation.** DSG1-deficient patient
   keratinocytes overexpress TSLP, IL5 and TNF (PMID:23974871). Deletion of
   the three tandem Dsg1 genes in mice produces a psoriasis-like
   IL-17/IL-36-skewed signature before birth that is shared with patient skin,
   with raised epidermal IL-23 (PMID:34905516). Th17/IL-23 skewing is also
   found in DSP spectrin repeat 6 disease (PMID:29066275), and IL-36G is raised
   in SAM skin (PMID:40207438). A Th17-mediated dermatitis has been proposed as
   the rationale for biologics in barrier disorders (PMID:32583554,
   PMID:31774967).
5. **Gap junction turnover.** Dsg1 loss increases PKC-dependent Cx43 S368
   phosphorylation and Cx43 lysosomal turnover; lesional SAM skin (n=7) shows
   reduced membrane Dsg1 and Cx43 (PMID:31465738).
6. **Oesophageal epithelium.** DSG1 is reduced in eosinophilic oesophagitis
   biopsies; DSG1 silencing in oesophageal epithelial cells weakens epithelial
   integrity, causes cell separation and impaired barrier function, and
   induces periostin; IL-13 downregulates DSG1 (PMID:24220297, PMID:26418324).
   DSG1 downregulation persists even in histological remission of EoE
   (PMID:39343172). This gives a plausible tissue mechanism for the
   eosinophilic oesophagitis of SAM syndrome.
7. **Signalling and metabolism.** Dsg1 attenuates EGFR/Erk signalling through
   Erbin to promote keratinocyte differentiation (PMID:30655320), and Dsg1
   loss increases membrane GLUT1, a possible link to epidermal metabolism
   (PMID:36495876). Their contribution to metabolic wasting is unproven.

A naturally occurring homozygous DSG1 frameshift in a Rottweiler dog causes
footpad hyperkeratosis with atopic-like dermatitis and recurrent skin
infections, a canine counterpart (PMID:32344723).

## 4. Histopathology

Psoriasiform dermatitis with alternating para- and orthokeratosis, hypo- and
hypergranulosis, and widespread acantholysis in the spinous and granular
layers with subcorneal and intragranular separation (PMID:23974871). Reviews
note that psoriasiform hyperplasia and hyperkeratosis are not specific
(PMID:36140582). Intraepidermal neutrophils and pustular lakes occur,
especially with DSP variants (PMID:31106887, PMID:26073755).

## 5. Phenotypes

No cohort large enough to give reliable frequencies exists; the evidence is
case reports and series of one to three patients (PMID:29604126,
PMID:41781296, PMID:43114026). Cardinal features: severe erythroderma,
failure to thrive, atopic manifestations, recurrent infections, hypotrichosis
and palmoplantar keratoderma (PMID:29604126); treatment-resistant dermatitis
starting in the early postnatal period (PMID:39644136). Additional features:
- Skin: ichthyosis, severe pruritus, superficial pustulosis, nail dystrophy
  and woolly hair (DSP) (PMID:26073755, PMID:31106887, PMID:31037311,
  PMID:36140582).
- Allergy/immunology: multiple food allergies, markedly raised IgE (up to
  ~10,900 IU/ml), eosinophilia (PMID:23974871, PMID:26073755, PMID:36140582).
- Gastrointestinal: eosinophilic oesophagitis, severe oesophageal reflux,
  vomiting, diarrhoea (PMID:23974871, PMID:26073755). Malabsorption and
  hypoalbuminaemia are named only in a later report, as features of earlier
  cases that its own patient lacked (PMID:25041099); no primary report
  retrieved here documents them in a SAM patient, so they are not curated.
- Infection: recurrent skin and respiratory infections, staphylococcal sepsis,
  severe herpes simplex in a DSP case (PMID:23974871, PMID:26073755,
  PMID:31037311).
- Metabolic: perinatal hypernatraemia, metabolic wasting, low
  25-hydroxyvitamin D (PMID:23974871, PMID:36140582).
- Other: mild global developmental delay in the first DSP case
  (PMID:26073755), microcephaly, minor cardiac defects (ventricular
  septal defect, pulmonary stenosis), brain lesions in a DSP case, dental and
  ophthalmic abnormalities (PMID:23974871, PMID:39644136, PMID:31037311,
  PMID:36140582); cardiomyopathy in DSP cases (PMID:31037311).
A 2026 retrospective series of epidermal barrier disorders included two
DSG1-associated/SAM-like patients alongside Netherton syndrome, with neonatal
onset, growth delay, infections, eosinophilia and high IgE common across the
group (PMID:43114026).

## 6. Subtypes

There are no MONDO or OMIM subtypes. MONDO:0014218 / OMIM 615508 (DSG1) is
the only term. The DSP-associated SAM-like disease has no identifier. The
related DSP disorder, erythrokeratodermia-cardiomyopathy syndrome
(MONDO:0014355), is a separate entity (PMID:26604139).

## 7. Diagnosis and biomarkers

Genetic analysis together with the typical clinical picture is the
diagnostic standard (PMID:36140582). Testing should include DSG1, DSP and
other desmosomal genes (PMID:26073755) and DSG1 intronic regions
(PMID:33818390). Skin immunofluorescence for DSG1 shows absent or reduced
extracellular DSG1 that correlates with severity (PMID:41781296). Raised
IgE, eosinophilia and low vitamin D are supportive but not diagnostic
(PMID:36140582). SAM syndrome is one of the primary atopic disorders /
inborn errors that mimic severe atopic dermatitis; red flags include eczema
before two months of age, recurrent infections, chronic diarrhoea and failure
to thrive, and upfront genome sequencing is advocated (PMID:33548520,
PMID:39381601, PMID:26593686, PMID:26209898). Differentials are Netherton
syndrome, peeling skin syndrome type B, hyper-IgE syndromes, Omenn syndrome,
IPEX and generalized pustular psoriasis (PMID:23974871, PMID:26593686,
PMID:31106887).

## 8. Epidemiology

No population prevalence or incidence estimate exists. A 2022 review counted
16 reported individuals with DSG1-related SAM syndrome since the 2013
description (PMID:36140582); the literature has grown since then with
reports from Europe, the Middle East, South Asia and East Asia
(PMID:39644136, PMID:41781296, PMID:38240109, PMID:43114026). It is
ultra-rare; parental consanguinity is common in the recessive families
(PMID:23974871, PMID:33666035).

## 9. Treatment

There is no approved or guideline-recommended treatment, and no randomized
or registered trial was found (PMID:36140582).
- **Supportive care:** emollients and skin care, infection control,
  nutritional support with gastrostomy feeding; IVIG reduced septic episodes
  in one DSP case (PMID:26073755).
- **Acitretin:** improved keratoderma and ichthyosis in DSP cases, with
  topical pimecrolimus; gabapentin relieved itch (PMID:26073755,
  PMID:31106887, PMID:36140582).
- **Ustekinumab (IL-12/IL-23):** improved skin lesions in two DSG1-deficient
  patients with transcriptome normalization, and in two DSP spectrin repeat 6
  children after retinoids and immunosuppressants failed; another DSP patient
  responded favourably (PMID:34905516, PMID:29066275, PMID:31037311).
- **Secukinumab (IL-17A):** reported successful in SAM syndrome and SAM-like
  syndrome (PMID:36140582; primary letters PMID:33205394, PMID:37768788,
  PMID:31774967, PMID:32583554 have no PubMed abstract).
- **Dupilumab (IL-4R alpha):** IL-4-directed biologics are reported effective
  (PMID:40207438; primary letters PMID:37466956, PMID:37170963 have no
  PubMed abstract).
- **Spesolimab (IL-36R):** with acitretin, remission in an 8-year-old girl
  with infection-triggered flares (PMID:40207438).
- **Immunoprofiling-guided choice** of biologic has been proposed
  (PMID:39936550, PMID:40207438).
- **Preclinical:** retromer chaperone R55 to restore membrane trafficking of
  signal-peptide mutant DSG1 (PMID:36495876).

## 10. Natural history and outcomes

Onset is at birth or in the first weeks. Severe cases can be lethal in early
childhood from sepsis (a sibling died at two years; PMID:23974871), whereas
milder cases have keratoderma with dermatitis and allergy and survive to
adulthood (PMID:25041099, PMID:26288349, PMID:29604126). Outcomes improve
with nutritional support and anti-inflammatory treatment in individual
patients (PMID:26073755, PMID:34905516).

## 11. Gaps

No natural-history cohort, frequency data, penetrance estimate, registry or
trial exists. Evidence for biologics is limited to single cases and tiny
series, and several key treatment reports lack PubMed abstracts.

## References

- PMID:23974871
- PMID:25282561
- PMID:24636350
- PMID:29349851
- PMID:26164154
- PMID:26073755
- PMID:31106887
- PMID:31037311
- PMID:29066275
- PMID:36140582
- PMID:33818390
- PMID:39644136
- PMID:26604139
- PMID:34352264
- PMID:40878888
- PMID:30943110
- PMID:27154412
- PMID:25041099
- PMID:41781296
- PMID:26288349
- PMID:33666035
- PMID:38240109
- PMID:32126589
- PMID:27632246
- PMID:34657339
- PMID:29604126
- PMID:36495876
- PMID:42029647
- PMID:34905516
- PMID:40207438
- PMID:32583554
- PMID:31774967
- PMID:31465738
- PMID:24220297
- PMID:26418324
- PMID:39343172
- PMID:30655320
- PMID:32344723
- PMID:43114026
- PMID:33548520
- PMID:39381601
- PMID:26593686
- PMID:26209898
- PMID:33205394
- PMID:37768788
- PMID:37466956
- PMID:37170963
- PMID:39936550
