---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-17T11:49:49Z'
end_time: '2026-12-17T12:16:10Z'
duration_seconds: 1581.0
citation_count: 34
notes: >
  No automated deep-research provider was available in this environment (no
  provider API keys were configured and the claude CLI was not signed in, so
  the claude_code provider could not run). This review was compiled by direct
  PubMed literature search (PubMed E-utilities search for
  "ataxia-telangiectasia-like disorder" / ATLD together with MRE11, 77 hits
  screened by title; a GeneReviews search by disease name and by gene) and by
  reading the retrieved abstracts and, where open access, PMC full texts.
  No GeneReviews chapter covers this disease; the Ataxia-Telangiectasia
  chapter does not discuss MRE11 in its abstract. ClinicalTrials.gov was not
  searched; no disease-specific trial is described in the literature read.
  Every PMID cited below was retrieved during this session.
---

## Question

Provide a disease-level review of ataxia-telangiectasia-like disorder 1
(ATLD1; MRE11-related ataxia-telangiectasia-like disorder; MONDO:0024557,
OMIM 604391) suitable for dismech curation: disease framing and lump/split,
genetics, mechanism, neuropathology, phenotypes with frequencies, subtypes,
diagnosis and biomarkers, epidemiology, treatments, natural history.

## Output

# Ataxia-Telangiectasia-Like Disorder 1 (MRE11)

## 1. Disease framing and lump/split

ATLD was defined in 1999 when hypomorphic mutations in hMRE11, and not in ATM,
were found in individuals with an ataxia-telangiectasia-like disorder; their
cells showed ionising-radiation hypersensitivity, radioresistant DNA
synthesis and loss of ATM-dependent events, and radiation-induced MRE11 and
NBS1 foci were absent (PMID:10612394). The name reflects the clinical
resemblance to ataxia-telangiectasia (A-T): progressive cerebellar ataxia,
oculomotor apraxia and cellular radiosensitivity, with later onset and slower
progression than A-T (PMID:30584599; PMID:37808486). MONDO places it under
the ataxia-telangiectasia-like disorder parent (MONDO:0011457) beside
ATLD2, which is PCNA-related and mechanistically a different disease.

Lump/split. ATLD1 is one of three MRN-complex disorders: NBN (Nijmegen
breakage syndrome), RAD50 (NBS-like disorder) and MRE11 (ATLD)
(PMID:32668560; PMID:35153719). Despite the shared complex, deficiency of
MRE11 and of NBS1 does not give the same clinical picture (PMID:15279810).
Within MRE11 disease there is a severe end: two unrelated Japanese patients
with NBS-like severe microcephaly (head circumference -10.2 and -12.8 SD)
carried MRE11A mutations (PMID:21227757), and four of eight Saudi W210C
patients ascertained had microcephaly (PMID:15574463). These sit within the
MRE11 allelic spectrum rather than forming a separately named MONDO/OMIM
subtype, so a single DISEASE entry with the microcephalic end recorded as
variable expression is appropriate. No subtypes with separate identifiers
were found.

## 2. Genetics

- Gene: MRE11 (formerly MRE11A), chromosome 11q21, encoding the nuclease
  and DNA-binding subunit of MRE11-RAD50-NBS1 (PMID:29170652;
  PMID:37808486).
- Inheritance: autosomal recessive; homozygous or compound heterozygous
  (PMID:15574463; PMID:15269180; PMID:29170652).
- Alleles are hypomorphic (PMID:10612394; PMID:15269180). Knockout of
  Mre11, Rad50 or Nbs1 is embryonic lethal in mice (PMID:32668560), and Mre11
  nuclease deficiency alone causes early embryonic lethality
  (PMID:18854157).
- Allele classes: missense (W210C homozygous in 10 Saudi patients from
  three families, PMID:15574463; T481K in trans with R571X, PMID:15269180;
  A47V / c.140C>T, PMID:24332946 and PMID:24733832); nonsense R571X, which
  undergoes nonsense-mediated decay and is effectively null, so patients
  survive because of the partially functional allele in trans
  (PMID:11371508; PMID:15269180); the original ATLD1 C-terminal truncation
  removing 76 residues (PMID:41075274); splice variants including an
  in-frame exon-skipping allele (MRE11 ASM) found in two Japanese siblings
  (PMID:29973640) and a French founder c.424G>A with splice variants
  c.544G>A and c.314+4_314+7del (PMID:31033087). A homozygous apparently
  synonymous c.657C>T (p.Asn219=) abolishes normal splicing; no MRE11
  transcript or protein was detected, showing that complete MRE11 absence
  is compatible with life (PMID:30584599).
- Carrier frequency: W210C heterozygotes were 2/428 Saudi nationals (0.5%;
  allele frequency 0.2%) (PMID:18652530).

## 3. Mechanism

1. Hypomorphic MRE11 alleles reduce the amount and/or integrity of the MRN
   complex. Patient lymphoblastoid cells were defective for MRE11, RAD50 and
   NBS1 protein expression (PMID:15269180); W210C fibroblasts had very low
   NBS1 (PMID:15574463); several alleles reduce levels of the whole complex
   (PMID:38888340; PMID:41075274). Recombinant MRN complexes carrying the
   ATLD1/2 and ATLD3/4 alleles keep exonuclease activity and DNA binding but
   show reduced endonuclease activity (PMID:12966088). N-terminal mutations perturb MRE11-NBS1
   interaction and MRE11 homodimerisation, whereas the C-terminal allele
   keeps interactions but lowers complex levels (PMID:23912341).
2. Functional MRN is required for ATM activation after DSBs
   (PMID:14532133; PMID:14657032); MRN tethers DNA ends and NBS1 converts ATM
   monomers to active kinase, which explains the ATLD cell phenotype
   (PMID:16622404). Patient cells show reduced ATM Ser1981
   autophosphorylation and reduced phosphorylation of p53, CHK2 and SMC1
   (PMID:15574463; PMID:15269180), failure to form MRE11 foci, and defective
   G1 checkpoint arrest (PMID:15269180).
3. Consequences: cellular hypersensitivity to ionising radiation and
   radioresistant DNA synthesis (PMID:10612394); chromosomal instability
   (increased translocation frequency, PMID:20087742; pronounced
   chromosomal instability in Mre11 ATLD1/ATLD1 mice, PMID:14690604).
4. Caveats. Low wild-type MRE11 levels in mice do not reproduce the ATM
   activation defect, so the ATM defect reflects specific hypomorphic
   perturbation of MRN rather than low levels alone (PMID:38888340). Three
   French patients showed no consistent ATM-pathway defect but an S-phase
   checkpoint defect after camptothecin (PMID:31033087). The W243R allele
   (fission yeast analogue) keeps ATM/Tel1 activation but blocks end
   processing and DSB repair (PMID:23080121). Mre11 nuclease activity is
   required for homology-directed repair independently of ATM activation
   (PMID:18854157).
5. Neurodegeneration. Mre11 ATLD1/ATLD1 neural tissue resists DNA
   damage-induced apoptosis, associated with defective Atm activation
   (PMID:19171781). Deleting Mre11 only in mouse Purkinje cells does not
   kill them (PMID:35153719), so the cerebellar degeneration is unlikely to
   be a simple cell-autonomous Purkinje cell loss; autopsy of two Japanese
   siblings showed absent neuronal nuclear MRE11 and 8-OHdG oxidative DNA
   damage in granule cells and Bergmann glia (PMID:20087742). Quantitative
   oculography suggests damage at granule cell-parallel fibre-Purkinje cell
   synapses of the vermis (PMID:29170652).
6. Mouse: Mre11 ATLD1/ATLD1 mice show impaired ATM function and
   chromosomal instability but are not tumour prone, while p53+/- tumour
   latency is shortened (PMID:14690604).

## 4. Neuropathology and imaging

Cerebellar atrophy on MRI in all imaged Saudi W210C patients
(PMID:18083591; 5/5 in PMID:38380400). Autopsy: atrophy of vermis and medial
hemispheres (PMID:20087742). MR spectroscopy in the Italian siblings showed
widespread neuronal and axonal involvement (PMID:23436002). One adult A47V
patient with progressive myoclonic ataxia had no cerebellar atrophy
(PMID:24332946).

## 5. Phenotypes (with frequencies where reported)

- Progressive cerebellar ataxia: early-onset, slowly progressive; all 10
  Saudi patients (PMID:15574463; PMID:18083591); late-onset cerebellar
  degeneration progressing until puberty in the Italian siblings
  (PMID:15269180).
- Oculomotor apraxia: characteristic (PMID:15574463; PMID:23436002);
  absent in one adult case with dystonia (PMID:37808486).
- Saccadic dysfunction without head thrusts and abnormal convergence in
  most Saudi patients; nystagmus with abnormal pursuit and VOR in older
  patients (PMID:18083591); hypermetric saccades, square-wave jerks and
  macrosaccadic oscillations in Italian adults (PMID:29170652).
- Dysarthria (PMID:37808486; PMID:30584599); dystonia, including cervical
  and facial (PMID:37808486; PMID:33531947; PMID:24733832); writing dystonia
  (PMID:24733832).
- Axonal sensorimotor neuropathy: reduced sural SNAP in 3/8 and median SNAP
  in 2/7 Saudi patients (PMID:38380400).
- Microcephaly: 4/8 Saudi patients (PMID:15574463); severe (-10 to -13 SD)
  in two Japanese patients (PMID:21227757).
- Intellectual disability / developmental delay in some families
  (PMID:30584599; PMID:19732584); cognition preserved in others
  (PMID:38380400).
- Myoclonus (PMID:24332946).
- Hypergonadotropic hypogonadism with primary amenorrhoea and hypersegmented
  neutrophils in one patient (PMID:24733832).
- Cancer: lung adenocarcinoma in two Japanese siblings, fatal at 9 and 16
  years (PMID:19732584; PMID:20087742; PMID:29973640); childhood cancer
  linked to N-terminal alleles (PMID:23912341); no tumours even in the
  oldest Saudi patient (PMID:15574463).
- Absent features that distinguish ATLD from A-T: telangiectasia, raised
  alpha-fetoprotein and reduced immunoglobulins absent in the Saudi cohort
  (PMID:15574463); no conjunctival telangiectasia (PMID:18083591); no
  telangiectasia or obvious immunodeficiency (PMID:30584599).

## 6. Diagnosis

Molecular: MRE11 sequencing, now usually by exome/panel sequencing
(PMID:37808486; PMID:33531947; PMID:30584599). Functional: radiosensitivity
and reduced MRN protein levels on western blot (PMID:24733832;
PMID:15269180); an S-phase checkpoint activation assay after camptothecin
has been proposed to evaluate pathogenicity of MRE11 variants
(PMID:31033087). Differential: A-T (ATM), AOA1 (APTX), AOA2 (SETX); W210C was
found in two of four Saudi families with ataxia and oculomotor apraxia
(PMID:21324166); NBS and NBSLD at the microcephalic end (PMID:21227757).

## 7. Epidemiology

Extremely rare: about 25 confirmed cases worldwide, the largest cohort in
Saudi Arabia (PMID:37808486); 23 cases in the literature by 2017
(PMID:29170652); about 20 patients by 2013 (PMID:23436002).

## 8. Treatment

No disease-modifying therapy or trial was found. Management is supportive.
Proteasome inhibition corrected mislocalisation of the MRE11 ASM product in
cells, raised as a therapeutic prospect only (PMID:29973640). Carrier,
premarital and prenatal screening for W210C was proposed in Saudi Arabia
(PMID:18652530).

## 9. Natural history

Slow progression: 30 years of follow-up in Italian siblings showed very slow
deterioration in adulthood (PMID:23436002); patients were aged 5-37 in the
Saudi cohort without tumours (PMID:15574463); eye movement control
deteriorates with age (PMID:18083591). Survival is shortened where lung
adenocarcinoma occurred (PMID:20087742).

## Citations

- PMID:10612394
- PMID:11371508
- PMID:12966088
- PMID:14532133
- PMID:14657032
- PMID:14690604
- PMID:15269180
- PMID:15279810
- PMID:15574463
- PMID:16622404
- PMID:18083591
- PMID:18652530
- PMID:18854157
- PMID:19171781
- PMID:19732584
- PMID:20087742
- PMID:21227757
- PMID:21324166
- PMID:23080121
- PMID:23436002
- PMID:23912341
- PMID:24332946
- PMID:24733832
- PMID:29170652
- PMID:29973640
- PMID:30584599
- PMID:31033087
- PMID:32668560
- PMID:33531947
- PMID:35153719
- PMID:37808486
- PMID:38380400
- PMID:38888340
- PMID:41075274

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 34 |
| On topic | 29 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |

Every term resolved, and every label the report gave matched.
