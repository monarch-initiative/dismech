---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-17T12:29:26Z'
end_time: '2026-12-17T12:41:00Z'
duration_seconds: 694.0
citation_count: 37
notes: >
  No automated deep-research provider was available in this environment (no
  provider API keys were configured and the claude CLI was not signed in, so
  the claude_code provider could not run). This review was compiled by direct
  PubMed literature search (PubMed E-utilities esearch and esummary, including
  the query (MMP2 OR "matrix metalloproteinase 2" OR "MMP-2") AND (osteolysis
  OR MONA OR nodulosis OR Torg) in title/abstract, 81 hits screened, and a
  GeneReviews book search for MMP2), plus reading of the retrieved abstracts,
  the GeneReviews chapter abstract, and open-access PMC full text where
  available. ClinicalTrials.gov was not searched; no trial registrations for
  this disease were found in the literature. Every PMID cited below was
  retrieved during this session.
---

## Question

Provide a disease-level review of MMP2-related multicentric osteolysis,
nodulosis, and arthropathy (MONA; MONDO:0009809; OMIM 259600) suitable for
dismech curation: disease framing and lump/split against the MMP14-related
Winchester syndrome, etiology and genetics, mechanism, histopathology,
phenotypes with frequencies, subtypes, diagnosis and biomarkers, epidemiology,
treatments and trials, natural history and outcomes.

## Output

# MMP2-Related Multicentric Osteolysis, Nodulosis, and Arthropathy (MONA)

## 1. Disease framing, nomenclature and lump/split

MONA is an autosomal recessive skeletal dysplasia caused by biallelic
loss-of-function variants in MMP2, which encodes matrix metalloproteinase 2
(gelatinase A, 72-kDa type IV collagenase). The GeneReviews chapter (PMID:27413800)
defines it as "a skeletal dysplasia characterized by progressive osteolysis
(particularly of the carpal and tarsal bones), osteoporosis, subcutaneous
nodules on the palms and soles, and progressive arthropathy", and establishes
the diagnosis by biallelic MMP2 pathogenic variants or decreased MMP2 enzyme
activity.

Historical names converge on this one gene:
- Nodulosis-arthropathy-osteolysis (NAO) syndrome, described in 10 Saudi
  patients from 6 consanguineous families (PMID:10861675; radiology in 14
  patients, PMID:12107587).
- Multicentric osteolysis with arthritis (MOA) / Al-Aqeel Sewairi syndrome,
  a Torg-like Saudi family (PMID:10861676, PMID:15756348), mapped to 16q12-21
  and shown to carry MMP2 R101H and Y244X (PMID:11431697).
- Torg syndrome: compound heterozygous MMP2 variants with complete loss of
  activity; Torg, NAO and "Winchester" were proposed as allelic, under the
  name Torg-Winchester syndrome (PMID:17059372).
- Clinically diagnosed "Winchester syndrome" families with homozygous MMP2
  variants (E404K, PMID:15691365; a catalytic-domain variant in two sisters,
  PMID:16542393).

Lump/split. The eponym "Winchester syndrome" is now attached to MMP14
(MT1-MMP): the original Winchester sisters carry MMP14 p.Thr17Arg
(PMID:22922033). The
2019 nosological review grouped MMP2, MMP14 and SH3PXD2B disorders in a
"defective collagen-remodelling spectrum" while keeping them as gene-defined
disorders (PMID:31218820). MONDO records the EXACT synonym
"multicentric osteolysis, nodulosis and arthropathy, MMP2-related" with the
2023 skeletal nosology (PMID:36779427) as its source; the nosology abstract
itself does not name the disorder. In dismech the MMP14 disease is the separate
entry Winchester_Syndrome (MONDO:0010201), whose notes leave all MMP2 cases to
this term. A separate DISEASE entry for the MMP2 disease, with the older MMP2
"Winchester" families counted here, is therefore consistent. Distinguishing
laboratory point: MMP2-deficient cells show no zymographic pro- or active
MMP-2, whereas MMP14-deficient cells secrete pro-MMP2 that is poorly
activated (recorded in the Winchester entry).

## 2. Etiology and genetics

- Inheritance: autosomal recessive; most families consanguineous
  (PMID:10861675, PMID:27413800).
- Gene: MMP2 at 16q12.2 (HGNC:7166; NCBI Gene 4313), identified by
  homozygosity mapping to a 1.2-cM interval (PMID:11431697).
- Variant classes: nonsense (Y244X, PMID:11431697; Arg550Ter, PMID:42955438;
  a novel nonsense variant, PMID:37025869), missense in the prodomain
  (R101H), catalytic domain (E404K, G406D, G410R, Ser396Arg; PMID:15691365,
  PMID:20720557, PMID:25273674, PMID:37710205, PMID:31268248), hemopexin
  domain deletion (PMID:18985071), splice donor (c.1336+2T>G, PMID:37710205),
  frameshift (c.1294delC, PMID:33101055), and D180N/D180V
  (PMID:24637309, PMID:39540058).
- Functional effect: absent MMP2 activity in serum and fibroblasts
  (PMID:11431697); complete loss of activity on gelatin zymography for
  Torg (PMID:17059372), G406D (PMID:20720557) and G410R (PMID:25273674);
  serum MMP2 non-measurable in two brothers (PMID:31268248).
- Counts over time: 15 families with MMP2 mutations reported as of 2016
  and 13 further individuals from 11 Indian families screened in that cohort
  (PMID:26601801); 44 individuals with 22 mutations as of 2019 (PMID:31268248);
  "51 patients, hailing from 31 distinct" families cited in a 2024 review
  (PMID:39463871).
- Genotype-phenotype: no reliable correlation; marked intrafamilial
  variability with identical genotypes (PMID:31268248, PMID:37710205,
  PMID:42955438).

## 3. Mechanism

The paradox is that loss of a matrix-degrading protease produces bone loss
(PMID:17400654). Evidence assembled:

1. Loss of MMP-2 gelatinolytic activity (human: PMID:11431697,
   PMID:17059372, PMID:25273674).
2. Mmp2-/- mice reproduce an attenuated MONA picture: progressive loss of
   bone mineral density, articular cartilage destruction, abnormal long bone
   and craniofacial development, with roughly 50% fewer osteoblasts and
   osteoclasts at day 4 and bone marrow cells unable to support osteoblast
   and osteoclast growth and differentiation in culture; MMP2 knock-down
   reduces osteoblast proliferation (PMID:17400654).
3. Mmp2-/- mice show disrupted osteocytic canalicular networks with reduced
   limb and trunk bone mineral density but calvarial sclerosis with osteocyte
   death in aged mice; the authors propose osteocytic network formation as a
   determinant of remodelling and mineralization (PMID:16959767). This may
   relate to the sclerotic sutures and brachycephaly in NAO (PMID:10861675).
4. Loss of MMP-2 in osteoblasts upregulates osteopontin and bone
   sialoprotein, a feedback circuit in bone homeostasis (PMID:22917927).
5. Systemic arm: MMP-2 normally cleaves and inactivates MCP-3; deficiency is
   proposed to act through a cardiac sPLA2 endocrine axis producing a
   metabolic and inflammatory syndrome (review, PMID:27783864). Serum of
   MONA children and Mmp2-/- mice shares upregulated Eotaxin, IL-1beta,
   MIP-1alpha and MIG, and elevated bioactive cortisol; many of these are
   osteoclastogenic (PMID:33101055).
6. Redundancy: single Mmp2 knockouts are viable with no developmental
   defects other than small size in early reports (PMID:9278386,
   PMID:15756348), whereas combined Mmp2/Mmp14 loss is neonatal lethal
   (PMID:15064723), consistent with partial overlap between the MMP14 and
   MMP2 diseases.
7. Review synthesis: MMP2 supports bone cell number, the osteocytic
   canalicular network and suppresses leptin-mediated inhibition of bone
   formation (PMID:33236155).

Mechanism for nodulosis, skin and cardiac features is not established; the
cardiac association is inferred from recurrent congenital heart defects
(PMID:18985071, PMID:23900523).

## 4. Histopathology

Nodules described as fibrocollagenous palmar and plantar pads
(PMID:10861676). Iliac crest histomorphometry in one patient showed increased
trabecular bone remodelling and turnover (PMID:31268248). Joint biopsy was
uninformative in the original family (PMID:10861676).

## 5. Phenotype with frequencies

Cohort frequency data are sparse; the only per-feature counts in abstracts
come from the NAO series (n=10): all had nodulosis and distal arthropathy,
80% deformed hands, 40% painful hands, and osteopenia plus distal
undertubulation in all; osteolysis of carpal and tarsal bones; sclerotic
cranial sutures, brachycephaly and broad medial clavicles common
(PMID:10861675). Radiology (n=14): osteopenia, undertubulation, arthritic
changes, sclerotic sutures, osteolysis, contractures; squared vertebrae,
broad medial clavicles, brachycephaly; progression in more than half
(PMID:12107587).

GeneReviews baseline (PMID:27413800): progressive osteolysis (carpal and
tarsal), osteoporosis, subcutaneous palmar/plantar nodules, progressive
arthropathy (contractures, pain, swelling, stiffness); also coarse facies,
pigmented skin lesions, cardiac defects and corneal opacities; onset usually
6 months to 6 years (birth to 11 years). A 2024 review adds gum hypertrophy
(PMID:39463871).

Other recorded features:
- Facial: proptosis, narrow nasal bridge, bulbous nose, micrognathia
  (PMID:10861676, PMID:15756348).
- Hirsutism/hypertrichosis (PMID:10861676, PMID:24637309, PMID:37025869).
- Pigmented fibrous skin lesions (PMID:25273674); thickened skin
  (PMID:39540058).
- Short stature (PMID:10861676, PMID:27687687, PMID:39540058).
- Congenital heart defects: Turkish family with hemopexin-domain deletion
  (PMID:18985071); DORV, VSD and coarctation in a 5-year-old, with 6 of 24
  previously reported cases having cardiac malformations (PMID:23900523);
  cardiac surgery at 8 months (PMID:37025869).
- Corneal opacities, peripheral and deep stromal (PMID:39502084);
  progressive opacities treated by corneal transplantation (PMID:31268248).
- Cervicomedullary cord compression and lumbar dural ectasia in one adult
  (PMID:20720557).
- Endocrine (premature thelarche, PMID:24637309; non-classic CAH-like,
  PMID:42955438), hepatobiliary and optic nerve findings (PMID:42955438): single
  reports, relationship to MMP2 uncertain.
- Normal intelligence (PMID:10861676, PMID:27687687).

Misdiagnosis as juvenile idiopathic arthritis is common (PMID:23900523,
PMID:39463871, PMID:34307793).

## 6. Subtypes

None defined. Torg, NAO, MOA/Al-Aqeel Sewairi and MMP2-positive "Winchester"
are historical names for the same MMP2 disease (PMID:17059372,
PMID:15691365, PMID:16542393), not subtypes.

## 7. Diagnosis and biomarkers

- Clinical and radiographic features plus biallelic MMP2 variants or
  decreased MMP2 activity (PMID:27413800).
- Gelatin zymography of serum or fibroblast medium is the functional test
  ("the gold standard test for MMP2 function", PMID:25273674).
- Exome sequencing has been used (PMID:42955438, PMID:37710205).
- Routine haematology, chemistry and rheumatological studies are normal
  (PMID:10861676), which helps separate MONA from JIA.

## 8. Treatment, management and trials

- Supportive care: physical therapy, mobility aids, vitamin D and calcium,
  standard management of congenital heart defects and spinal deformity;
  annual joint, spine and cardiac surveillance; avoid trauma to reduce
  fracture risk (PMID:27413800).
- Bisphosphonates: pamidronate for 3 years in two siblings gave axial BMD
  gain but continued appendicular osteolysis and no clinical improvement
  (PMID:17351352). Pamidronate or zoledronate in three patients sharply
  reduced skeletal pain and raised BMD without improving range of motion
  (PMID:27687687). Zoledronic acid improved BMD in two brothers but
  established deformities persisted (PMID:42955438). An MMP2-negative
  inherited osteolysis sibship also responded (PMID:20398402; not MMP2
  disease).
- Anti-inflammatory/biologic therapy: methotrexate, etanercept and
  prednisolone did not stop bone degeneration (PMID:23900523).
- Corneal transplantation for visually significant opacities
  (PMID:31268248).
- No registered interventional trials identified.

## 9. Natural history and outcomes

Onset in infancy or early childhood with distal hand/foot involvement that
spreads proximally to large joints, with crippling contractures and
ankylosis (PMID:10861676, PMID:15756348); age of onset may extend to late
adolescence (PMID:37710205). Severe adult cases show extremely small hands
and feet (PMID:20720557). Long-term follow-up over 23 years documents
progression and intrafamilial variation (PMID:16542393).

## 10. Open questions

1. How MMP-2 loss leads to net bone loss in humans (cell-number,
   osteocyte-network and systemic cytokine hypotheses).
2. Whether cardiac defects are a core feature and their mechanism.
3. Whether early bisphosphonate treatment changes the course.

## References

- PMID:27413800
- PMID:10861675
- PMID:10861676
- PMID:11431697
- PMID:12107587
- PMID:15756348
- PMID:17059372
- PMID:15691365
- PMID:16542393
- PMID:18985071
- PMID:23900523
- PMID:20720557
- PMID:25273674
- PMID:26601801
- PMID:31268248
- PMID:37710205
- PMID:39540058
- PMID:24637309
- PMID:37025869
- PMID:39463871
- PMID:39502084
- PMID:42955438
- PMID:34307793
- PMID:17400654
- PMID:16959767
- PMID:22917927
- PMID:27783864
- PMID:33101055
- PMID:33236155
- PMID:15064723
- PMID:9278386
- PMID:17351352
- PMID:27687687
- PMID:20398402
- PMID:31218820
- PMID:36779427
- PMID:22922033

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 37 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 37 |
| On topic | 32 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

2 of 3 terms resolved to a current term; the rest could not be looked up either way.
