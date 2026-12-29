---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-17T12:26:32Z'
end_time: '2026-12-17T12:29:26Z'
duration_seconds: 174.0
citation_count: 25
notes: >
  No automated deep-research provider was available in this environment (no
  provider API keys were configured and the claude CLI was not signed in, so
  the claude_code provider could not run). This review was compiled by direct
  PubMed literature search (PubMed E-utilities searches for "GOSR2", 74 hits,
  and "North Sea progressive myoclonus", 9 hits), NCBI Gene lookup of GOSR2,
  and reading of the retrieved abstracts and open PMC full texts cached with
  just fetch-reference. No GeneReviews chapter for GOSR2 or EPM6 exists in
  the committed Bookshelf index. ClinicalTrials.gov was not searched; no trial
  of a disease-specific therapy was found in the literature. Every PMID cited
  below was retrieved during this session.
---

## Question

Provide a disease-level review of progressive myoclonic epilepsy type 6
(EPM6; "North Sea" progressive myoclonus epilepsy; GOSR2-related progressive
myoclonus epilepsy; MONDO:0013526; OMIM:614018) suitable for dismech
curation: disease framing and lump/split, genetics, mechanism,
histopathology, phenotypes with frequencies, subtypes, diagnosis and
biomarkers, epidemiology, treatments and trials, natural history.

## Output

# Progressive Myoclonic Epilepsy Type 6 (EPM6, North Sea PME)

## 1. Disease framing, nomenclature and lump/split

EPM6 was defined in 2011 when a locus for progressive myoclonus epilepsy
(PME) was mapped to 17q21 in a consanguineous family and an
identical-by-descent homozygous GOSR2 variant, c.430G>T (p.Gly144Trp), was
found in that patient and four apparently unrelated individuals; the
phenotype comparison "defined a clinically distinct PME syndrome
characterized by early-onset ataxia, action myoclonus by age 6, scoliosis,
and mildly elevated serum creatine kinase" (PMID:21549339). In 2013 a
12-patient series showed that all carried the same variant on a shared
founder haplotype and came from countries bounding the North Sea, and the
authors coined "North Sea" PME (PMID:23449775). Movement-disorder groups
describe the same patients as progressive myoclonus ataxia (Ramsay Hunt
syndrome) because seizures can be infrequent (PMID:24458321; PMID:38844245).

Lump/split: EPM6 is one numbered member of the genetically heterogeneous PME
group (PMID:25194486). The dismech broader entry Progressive Myoclonus
Epilepsy treats each numbered PME with its own entry (EPM7, EPM8, EPM9, EPM11
are separate entries), so EPM6 belongs as its own disease entry. Beyond the
PME phenotype, biallelic GOSR2 variants are also reported with congenital
muscular dystrophy with alpha-dystroglycan hypoglycosylation
(PMID:29855340; PMID:33639315; PMID:34167170; PMID:39035823) and with
profound hearing loss from a start-codon variant (PMID:37074134). A 2025
systematic review of 42 patients with 11 GOSR2 variants groups these into
three phenotypes: PMA/PME, congenital muscular dystrophy and hearing loss
(PMID:41261947). The muscular dystrophy and hearing-loss presentations are
distinct clinical entities and are best kept outside this entry, noted only
as allelic disorders.

## 2. Etiology and genetics

- Gene: GOSR2 (Golgi SNAP receptor complex member 2; membrin, GS27),
  17q21.32, NCBI Gene 9570, HGNC:4431 (NCBI Gene record, this session).
- Inheritance: autosomal recessive (homozygous founder variant in
  consanguineous and outbred families; PMID:21549339; PMID:23449775).
- Founder variant c.430G>T, p.Gly144Trp at the -3 layer of the SNARE motif;
  "All 12 cases had the same variant (c.430G>T, G144W) and haplotype
  analyses confirmed a founder effect" (PMID:23449775). It is also found in
  an Afrikaans South African family (PMID:30838261).
- Compound heterozygotes: p.Gly144Trp with p.Lys164del in a 61-year-old
  woman with a milder course (PMID:30363482); c.336+1G>A with p.Glu122Lys in
  a boy with developmental delay, seizures and later myoclonus
  (PMID:37895210). Compound heterozygous variants of uncertain significance
  were found in two Chinese children with PME (PMID:31216804).
- Genotype-phenotype: p.Lys164del is functionally milder than p.Gly144Trp
  in yeast (PMID:28982678) and in liposome fusion assays (PMID:28978487).
  Null-leaning alleles in trans with p.Gly144Trp (for example c.2T>G, c.82C>T)
  associate with congenital muscular dystrophy (PMID:29855340;
  PMID:33639315).

## 3. Mechanism

Membrin is the Qb-SNARE of the cis-Golgi SNARE complex with syntaxin-5,
Bet1 and Sec22b that fuses ER-derived COPII vesicles with the cis-Golgi
(PMID:28982678; PMID:30954670). p.Gly144Trp disrupts the hydrophobic core
of the SNARE bundle; the orthologous yeast Bos1 mutant gives a "very severe
but not complete loss of function" (PMID:28982678). The original report
called the variant "equivalent to a loss of function" with failure of GOSR2
to localize to the cis-Golgi (PMID:21549339), but later work with a
validated antibody found mutant membrin at the cis-Golgi of patient
fibroblasts; the variants instead "cause partial reductions in SNARE-mediated
membrane fusion" (about 30% reduction for G144W orthologue in liposome
fusion) (PMID:28978487). In Drosophila, these partial defects "profoundly
impair dendritic growth" and cause "fragmentation of the presynaptic
cytoskeleton coupled with transsynaptic instability and hyperactive
neurotransmission" (PMID:28978487). The authors propose that neurons with
elaborate dendritic arbors such as cerebellar Purkinje cells are most
vulnerable, explaining ataxia (PMID:28978487).

Glial contribution: glial but not neuronal knockdown of membrin in
Drosophila produced progressive heat-induced seizure-like behaviour
(PMID:31682953); the perineurial glia and the gap-junction protein Innexin2
are implicated, with Innexin2 overexpression rescuing seizures
(PMID:41208742). Seizures in this model are suppressed by GABA-A-acting drugs
(sodium barbital, clonazepam, ganaxolone) and ethosuximide but not valproate
or levetiracetam (PMID:38781737).

Why a ubiquitous essential trafficking defect gives a mostly neurological
disease remains an open question (PMID:30954670; PMID:28978487).

## 4. Histopathology

One autopsy (the index case) showed slightly reduced brain weight and minor
Purkinje cell loss and gliosis in the cerebellar vermis (reported in
PMID:28982678 summarising PMID:21549339). Muscle biopsies were normal despite
raised creatine kinase in the 12-patient series (PMID:23449775).

## 5. Phenotype with frequencies

From the 12-patient series (PMID:23449775) and the 17-patient Dutch cohort
(PMID:32105965):
- Early-onset ataxia: all; mean onset about 2 years (PMID:23449775).
- Myoclonic seizures/action myoclonus: mean onset 6.5 years; cortical
  myoclonus (PMID:23449775; PMID:24458321). Myoclonus exacerbated by fever,
  illness, heat, emotion, stress, noise and light flashes (PMID:32105965);
  heat worsened symptoms in 86% of 14 interviewed patients (PMID:31682953).
- Negative myoclonus present in some GOSR2 patients and linked to falls
  (PMID:38385661).
- Generalized tonic-clonic seizures, absence seizures and drop attacks
  (PMID:23449775); epilepsy severity ranges from no or incidental seizures to
  daily seizures and status epilepticus (PMID:32105965).
- Scoliosis: all 12 by adolescence (PMID:23449775). Pes cavus 4/12,
  syndactyly 2/12 (PMID:23449775).
- Elevated serum creatine kinase: 12/12, median 734 IU (PMID:23449775).
- Areflexia; EMG signs of sensory neuronopathy and/or anterior horn cell
  involvement (5/5 in PMID:24458321; variable in PMID:32105965).
- EEG: generalized spike-and-wave discharges with posterior predominance and
  photosensitivity in all 12; focal features in 7 (PMID:23449775).
- Cognition relatively preserved until late stages (PMID:27618868).
- Dysarthria (PMID:37895210).
- Wheelchair dependence at mean 13 years (PMID:23449775).

## 6. Subtypes

No formal subtypes. Allelic GOSR2 disorders (congenital muscular dystrophy,
hearing loss) are distinct presentations (PMID:41261947).

## 7. Diagnosis and biomarkers

Clinical clues are early ataxia, areflexia, scoliosis and raised CK with
photosensitive generalized discharges (PMID:23449775; PMID:27618868).
Diagnosis is confirmed by GOSR2 sequencing; movement-disorder specialists
are advised to test GOSR2 in progressive myoclonus ataxia with areflexia
(PMID:24458321).

## 8. Epidemiology

Ultra-rare: about 20 patients reported by 2020 (PMID:32105965) and 42 patients
with any GOSR2 variant by 2024 (PMID:41261947). Concentrated around the North
Sea because of the founder variant (PMID:23449775). No population prevalence
estimate was found.

## 9. Treatment, management and trials

Symptomatic only; treatment combines 3-5 antiseizure medications, mostly
levetiracetam, clonazepam and valproic acid (PMID:41261947; PMID:38781737).
Modified Atkins diet in 4 patients: modest blinded myoclonus improvement in
all, sustained quality-of-life gain in one (PMID:28264719). Deep brain
stimulation of the caudal zona incerta in three related South African
patients reduced generalized tonic-clonic seizures (PMID:30838261). Vagus
nerve stimulation may reduce seizures but not myoclonus (cited in
PMID:28264719). Ganaxolone is proposed from the fly model (PMID:38781737). No
registered disease-specific trials were found.

## 10. Natural history and outcomes

Relentless decline in the founder series: wheelchair-bound at mean 13 years
and four deaths in the third or early fourth decade (PMID:23449775). Later
cohorts show wide variation in severity and progression rate
(PMID:32105965; PMID:37895210), and a compound heterozygous patient reached
age 61 with a milder course (PMID:30363482). Fever and illness can cause
lasting worsening (PMID:37895210).

## 11. Open questions

1. Neuronal versus glial primacy of the seizure mechanism (PMID:31682953;
   PMID:28978487).
2. Whether the neuromuscular involvement (areflexia, raised CK) reflects
   neuronopathy or myopathy (PMID:32105965; PMID:41261947).
3. Mislocalization versus partial fusion defect as the core lesion
   (PMID:21549339 versus PMID:28978487).

## References

- PMID:21549339
- PMID:23449775
- PMID:24458321
- PMID:25194486
- PMID:27618868
- PMID:28264719
- PMID:28978487
- PMID:28982678
- PMID:29855340
- PMID:30363482
- PMID:30838261
- PMID:30954670
- PMID:31216804
- PMID:31682953
- PMID:32105965
- PMID:33639315
- PMID:34167170
- PMID:37074134
- PMID:37895210
- PMID:38385661
- PMID:38781737
- PMID:38844245
- PMID:39035823
- PMID:41208742
- PMID:41261947

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614018` (1 mention)

1 of 3 terms resolved to a current term; the rest could not be looked up either way.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 25 |
| On topic | 22 |
| Off topic | 0 |

All extracted references resolved successfully.
