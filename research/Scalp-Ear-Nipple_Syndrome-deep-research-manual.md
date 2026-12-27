---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-22T16:40:47Z'
end_time: '2026-12-22T17:04:52Z'
duration_seconds: 1445.0
citation_count: 26
notes: >
  No automated deep-research provider was available in this environment, so
  this review was compiled by direct PubMed literature search. Seven
  E-utilities queries covering the disease name, the eponym, KCTD1, KCTD15 in
  neural crest and aplasia cutis, and aplasia cutis with nipple or ear findings
  returned 153 unique records. All titles were screened and about 40 abstracts
  judged in scope were read. Open-access full text was read, in the sections
  relevant to this review, for PMID:23541344, PMID:38113115, PMID:32553120,
  PMID:41075928, PMID:39023472, PMID:24660003, PMID:31324836 and
  PMID:33883917. The other papers were read as abstracts, including the 2026
  neural crest rescue study (PMID:42285336) and the eye and kidney study
  (PMID:36579937). Several early clinical reports, including the 1994 report of
  the largest family (PMID:8042668), have no abstract in PubMed and could not be
  read. A 2026 review (PMID:42810978) states that it was written with artificial
  intelligence methods and is not used as evidence. GeneReviews searches for the
  disease and gene found no chapter. ClinicalTrials.gov could not be reached from
  this environment, and OMIM and Orphanet were not searched.
---

## Question

Provide a disease-level review of scalp-ear-nipple syndrome (Finlay-Marks
syndrome; MONDO:0008404; OMIM 181270) suitable for dismech curation: disease
framing and lump/split, genetics, mechanism, phenotypes with frequencies,
diagnosis, epidemiology, treatment, natural history and open questions.

## Output

# Scalp-ear-nipple syndrome

## 1. Disease framing, nomenclature and lump/split

Scalp-ear-nipple syndrome was first described by Finlay and Marks in 1978. Its
core features are aplasia cutis congenita of the scalp, minor malformations of
the outer ears, and small or absent nipples or breasts [PMID:23541344]. All ten
families tested in the gene discovery study had a KCTD1 variant, and the
clinical picture did not differ between variants [PMID:23541344]. One entry
without subtypes is therefore appropriate.

The name in use is specific to one disease. No gene-related name for it was
found in the papers reviewed, so the established name is kept and the eponym is
a synonym.

Other KCTD1 conditions are kept separate. Two families with C-terminal variants
(p.Arg241Gln and p.Pro243Ser) had isolated dental anomalies, including
taurodontism, without the features of the syndrome [PMID:38791218]. Variants in
the related gene KCTD15 cause an overlapping disorder with a fatty frontonasal
malformation, loss of smell and heart disease [PMID:38296633].

## 2. Genetics

Inheritance is autosomal dominant. Penetrance appears high and severity varies
within families [PMID:23541344]. New variants occur [PMID:34456244;
PMID:39424163; PMID:42825318].

The discovery study found ten missense variants at p.Pro20, p.Ala30, p.Pro31,
p.His33, p.Gly62, p.Asp69 and p.His74, all in or just before the BTB domain
[PMID:23541344]. A 2021 report added the first in-frame insertion and counted it
as the 13th variant [PMID:34456244]. p.Gly62Asp has been reported at least twice
[PMID:42825318]. A father and two children with absent breasts carried
c.196A>T (p.Ile66Phe on NM_001258221), which the paper mainly calls c.2020A>T
(p.Ile674Phe on the longer transcript NM_001142730). The authors class it as a
variant of uncertain significance under the ACMG guidelines, although their
abstract calls it the cause, and no scalp defect was described
[PMID:33883917]. No truncating variant has been described as a cause.

The ClinGen table held in the repository lists KCTD1 as Definitive for this
disease (Syndromic Disorders panel, 2025-06-04).

Recessive inheritance has been proposed from three reports with affected
siblings or related parents [PMID:22639454; PMID:17351354; PMID:24660003]. None
includes KCTD1 testing, and one of them names germline mosaicism as an
alternative [PMID:24660003]. Two children in one report also had severe
hypotonia and developmental delay [PMID:17351354].

## 3. Mechanism

KCTD1 represses the AP-2 family of transcription factors through its BTB domain
[PMID:19115315]. Disease variants no longer bind or repress AP-2alpha
[PMID:31324836; PMID:33000225]. Purified variant proteins are less stable to heat
[PMID:31324836], but four of five variants tested in cultured cells were more
abundant than normal KCTD1 [PMID:41086914]. The protein forms a ring of five subunits, and
p.Pro20Ser lies in an extension of the BTB domain that supports both the ring
and AP-2alpha binding [PMID:39191250; PMID:39111466].

KCTD1 and KCTD15 form mixed complexes and compensate for each other. Altered
KCTD1 traps the normal copies of both, which is a dominant-negative effect
[PMID:38113115].

Three tissue branches follow:

- **Scalp and face.** Mice lacking both genes in neural crest cells have aplasia
  cutis over abnormal midline sutures, missing incisors and small nasal bones.
  Mice lacking both genes in keratinocytes do not have scalp defects
  [PMID:38113115]. Lowering the dose of AP-2alpha and AP-2beta markedly rescues
  the neural crest defects [PMID:42285336]. The authors propose that the
  abnormal suture supplies fewer growth signals to the skin above it
  [PMID:38113115; PMID:39023472].
- **Hair and glands.** Loss of both genes in keratinocytes reduces sweat and
  sebaceous glands and causes sparse hair. Lowering AP-2 dose rescues these
  defects. Abnormal whiskers were not rescued [PMID:41075928].
- **Kidney.** KCTD1 is needed for the final maturation of the distal convoluted
  tubule, where KCTD15 cannot replace it [PMID:32553120; PMID:38113115]. Mice
  without it lose salt, magnesium and calcium [PMID:32553120; PMID:33440155].
  Later, beta-catenin activity rises and the kidney scars. Lowering beta-catenin
  dose reduces the scarring [PMID:32553120].

No study reviewed here explains the breast, nipple or ear defects.

Two points call for caution. A mouse with a heterozygous BTB-domain change
(p.Ile27Asn) had kidney dysfunction but none of the outward features
[PMID:28818080]. Exome sequencing found a second variant in the strain, Dsg1b
p.Gly993Asp. After the two were separated by breeding, raised plasma urea stayed
with the Kctd1 variant and was absent with the Dsg1b variant alone
[PMID:28818080]. Later authors suggested that the strain may carry other
variants, because mice with one missing copy of Kctd1 had normal kidneys at 12
months [PMID:32553120]. That comparison does not test a dominant-negative
variant. The first report that KCTD1 directly promotes
beta-catenin breakdown (PMID:24736394) was retracted in 2022 (PMID:35550646) and
is not used. Cell studies also link KCTD1 to Wnt, Hedgehog, Notch and cAMP
signaling, with unknown relevance to patients [PMID:41086914].

## 4. Phenotypes and frequencies

Table 1 of the gene discovery paper lists 29 affected people. Fourteen belong to
one family and four were not tested themselves [PMID:23541344].

| Finding | Present / with data |
| --- | --- |
| Scalp aplasia cutis | 29 / 29 |
| Ear anomaly | 25 / 27 |
| Absent or small nipples or breast | 22 / 27 |

These people were recognized because they had the syndrome, so the figures are
likely to be higher than in all carriers.

Other findings:

- Sparse or absent armpit and pubic hair, syndactyly, nail dystrophy, telecanthus,
  a broad flat nasal bridge and frontal bossing [PMID:23541344].
- Sparse hair, absent incisors and anhidrosis [PMID:38113115]; dry skin
  [PMID:41075928].
- Short fingers and sparse pubic hair in the family with the variant of uncertain
  significance [PMID:33883917].
- Small cupped ears, overfolded helices and 2-3 toe syndactyly in a child with an
  insertion [PMID:34456244].
- Microtia as the presenting sign in one patient [PMID:39424163].
- Marked hypertelorism, short palpebral fissures, small nasal bones, multicystic
  dysplastic kidney and myopia in one boy [PMID:42825318].
- Kidney cysts in 5 of 15 people, and mild myopic astigmatism in 5 of 6 examined.
  One kidney biopsy showed a thin glomerular basement membrane
  [PMID:36579937].

## 5. Diagnosis

There are no published diagnostic criteria among the papers reviewed. The core
triad suggests the diagnosis and KCTD1 sequencing confirms it. Testing is helpful
when a single feature such as microtia dominates [PMID:39424163].

The main alternatives are branchiooculofacial, ulnar-mammary and
ectrodactyly-ectodermal dysplasia-clefting syndromes [PMID:23541344],
Adams-Oliver syndrome [PMID:39023472] and KCTD15 disease [PMID:38296633].

## 6. Epidemiology

No population prevalence was found. Fewer than 15 independent cases had been
reported by 2013 [PMID:23541344].

## 7. Treatment

No disease-specific treatment or guideline was found. Breast and nipple
reconstruction gave good results in two siblings, although the nipples of one
became smaller. Their KCTD1 variant is of uncertain significance
[PMID:33883917]. No study has tested a schedule for kidney
follow-up.

## 8. Natural history

The scalp, ear and breast findings are present from birth. In the large
p.Ala30Glu family, chronic kidney disease with fibrosis and hypertension began in
the twenties or thirties, and some members progressed to kidney failure. Relatives
without the variant had normal kidneys [PMID:32553120].

## 9. Open questions

- What causes the breast, nipple and ear defects?
- How common is kidney disease with variants other than p.Ala30Glu?
- Is there a recessive form or a second gene?
- Are the thin glomerular basement membrane and myopic astigmatism part of the
  syndrome, or chance findings [PMID:36579937]?
- Do pathways other than AP-2 contribute in patients [PMID:41086914]?

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 26 |
| On topic | 18 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |

Every term resolved, and every label the report gave matched.
