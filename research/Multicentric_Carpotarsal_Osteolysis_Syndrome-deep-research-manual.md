---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-22T16:00:59Z'
end_time: '2026-12-22T16:20:06Z'
duration_seconds: 1147.0
citation_count: 41
notes: >
  No automated deep-research provider was available in this environment, so this
  review was compiled by direct PubMed literature search. The combined
  E-utilities query for carpotarsal, carpo-tarsal and idiopathic multicentric
  osteolysis, or MAFB with osteolysis, returned 109 records; every title and
  the available abstracts were screened. Further queries covered MafB in
  podocytes, in RANKL-driven osteoclast formation, and with GSK3
  phosphorylation. The two patient reviews (PMID:35956038, PMID:34722426), the
  2014 cohort (PMID:24989131) and the editorial (PMID:42475402) were read in
  open-access full text. The two mouse papers (PMID:30369533, PMID:41842942),
  the zebrafish paper (PMID:33806930), the denosumab reports (PMID:37197321,
  PMID:33506078), the gene discovery paper (PMID:22387013) and the 2022 review
  (PMID:36477366) were read in part, through the full-text passages that bear
  on the claims cited here. Most other papers were read as abstracts.
  GeneReviews has no chapter for this disease. ClinicalTrials.gov, Embase and
  conference abstracts were not searched.
---

## Question

Provide a disease-level review of multicentric carpotarsal osteolysis syndrome
(MCTO; MONDO:0008152; OMIM 166300; Orphanet 2774) suitable for dismech
curation: disease framing and naming, genetics, mechanism, phenotypes with
frequencies, diagnosis, epidemiology, treatment, natural history and open
questions.

## Output

# Multicentric carpotarsal osteolysis syndrome

## 1. Disease framing, nomenclature and lump/split

MCTO is a progressive loss of the carpal and tarsal bones that starts in early
childhood and is often followed by kidney disease. Older reports used the names
idiopathic multicentric osteolysis and idiopathic carpotarsal osteolysis and
separated a dominant form from a sporadic form with nephropathy. A
mother-daughter pair with kidney involvement had already put that split in
doubt in 1978 [PMID:712480]. Finding MAFB variants in simplex and dominant
families [PMID:22387013], and in all eight patients of a second series
[PMID:23956186], supports a single disease. Kidney disease varies among people
with the same variant, so "with or without nephropathy" does not mark subtypes.

MCTO is distinct from the recessive collagen-remodelling osteolysis syndromes.
MMP2 was sequenced and normal in three boys with osteolysis and nephropathy
[PMID:17563705]. It is also distinct from the other MAFB disease, Duane
retraction syndrome 3, which has no osteolysis [PMID:36477366].

## 2. Genetics

- **Gene.** MAFB (hgnc:6408), a single-exon gene.
- **Variant class.** Heterozygous missense variants only. In 54 patients all lay
  between amino acids 54 and 71 of the transactivation domain [PMID:35956038].
  About 20 different variants were known by 2022 [PMID:36477366].
- **Commonest variant.** c.206C>T (p.Ser69Leu), found in four of eight probands
  of one cohort [PMID:24989131].
- **Inheritance.** Autosomal dominant. Of 22 cases with parental testing, 13
  were de novo and 9 inherited [PMID:35956038].
- **Penetrance.** Usually complete, but three healthy relatives carried
  p.Ser56Phe in one family [PMID:23670161]. A father with mosaicism had kidney
  failure from FSGS and no osteolysis [PMID:33988298].
- **Genotype and phenotype.** No clear correlation [PMID:34722426;
  PMID:36477366].
- **Gene-disease validity.** No ClinGen record for MAFB is cached in the
  repository.

## 3. Mechanism

### 3.1 Protein stability

The variants change GSK3 phosphorylation sites or residues next to them
[PMID:36477366]. In wild-type MAFB these sites overlap motifs that the FBXW7
ubiquitin ligase uses to mark the protein for breakdown [PMID:42648647].
p.Ser69Leu made MAFB more stable and more active on a reporter gene
[PMID:37197321]. p.Pro59Leu slowed breakdown in transfected cells, and mice
homozygous for it accumulate MAFB protein with unchanged mRNA
[PMID:41842942].

### 3.2 Kidney

Mice homozygous for p.Pro59Leu have albuminuria from four weeks of age, FSGS
and podocyte foot process effacement [PMID:30369533]. Mice with one mutant
allele, over a null or a wild-type allele, had no albuminuria. The abstract says
that the mice with a null allele also had no histologic abnormalities, but the
Results section reports glomerulosclerosis, foot process effacement and
fibrosis roughly intermediate between wild-type and homozygous mice, with
intermediate MAFB staining. Lowering the dose therefore protected the kidney
only in part, which still fits harm from excess MAFB. One patient biopsy
stained for MAFB showed no obvious decrease; accumulation in patients has not
been shown [PMID:41842942]. IGF-1
and PI3K/AKT signalling were raised in glomeruli, and imatinib lowered
albuminuria [PMID:41842942]. An editorial notes that imatinib improved but did
not normalise the kidney and that its effect on bone is unknown
[PMID:42475402]. MafB-null mice also have abnormal podocytes [PMID:16847325],
so both too little and too much of the protein are harmful.

Limits: heterozygous mutant mice had intermediate lesions but no albuminuria in
the 2026 study [PMID:41842942], and only a trend towards albuminuria at 38 weeks
in the first report [PMID:30369533], whereas patients are heterozygous.

### 3.3 Bone

Three proposals compete.

1. **Osteoclast excess.** MAFB restrains RANKL-driven osteoclast formation
   [PMID:17158225]. Zebrafish without mafbb have more osteoclasts, and
   MCTO-mutant human MAFB does not correct this [PMID:33806930]. One patient had
   high bone turnover and high serum RANKL [PMID:33506078]. The 2023 denosumab
   paper mentions preliminary, unpublished data (credited to Takahashi) that
   p.Pro59Leu mice have reduced bone density and more osteoclast activity, and
   that their marrow cells form more osteoclasts [PMID:37197321].
2. **Faulty bone formation.** The affected sites share a subarticular type of
   endochondral ossification in normal mice [PMID:28675805]. Early radiographs
   of one child fit this view [PMID:37576926]. A review cites a preliminary
   report of impaired osteoblast and chondrocyte development in patient-derived
   stem cells [PMID:36477366].
3. **Dominant-negative effect.** Inferred from the absence of truncating
   variants [PMID:24989131]; not tested directly.

The first proposal sits uneasily with the finding that MAFB accumulates, since
more MAFB should mean fewer osteoclasts. That premise is disputed: bone mass was
increased in mice in which Mafb was disrupted, as cited in PMID:37197321. Drugs
that block resorption have not reliably stopped the disease.

### 3.4 Immune findings

Macrophages from patients are skewed in their polarization [PMID:28093525]. A
study of three Tunisian siblings with p.Pro63Ser found more non-classical and
intermediate monocytes and raised inflammatory gene expression
[PMID:41235225]. The sample is small and the link to joint disease is unproven.

## 4. Phenotypes with frequencies

Main source: 54 genetically confirmed patients, 42 from the literature and 12
new [PMID:35956038].

| Feature | Count | Source |
|---|---|---|
| Bone disease | 53/54 | [PMID:35956038] |
| Lower limb involvement | about 70% | [PMID:35956038] |
| Scoliosis | one-third; 4/51 in another review | [PMID:35956038; PMID:34722426] |
| Kidney involvement | 38/54; 32/48 in another review | [PMID:35956038; PMID:34722426] |
| Proteinuria | 30/54 | [PMID:35956038] |
| Nephrotic range proteinuria | 4/30 | [PMID:35956038] |
| FSGS on biopsy | 9/11 | [PMID:35956038] |
| Kidney failure | 17/54 | [PMID:35956038] |
| Facial differences | 31% | [PMID:35956038] |
| Eye problems | 15%; corneal clouding in 3 of 9 in one cohort | [PMID:35956038; PMID:24989131] |
| Intellectual or neurological problems | 4/54 | [PMID:35956038] |
| Conductive hearing loss | 2/54 | [PMID:35956038] |

The two reviews share most of their patients and must not be added together.
Other features seen in small series are wrist and elbow deformity
[PMID:22763050], pes cavus before osteolysis [PMID:41658793], severe scoliosis
[PMID:31770198], proptosis [PMID:37088798], corneal opacity in an adult
[PMID:39137441], wormian bones [PMID:36900016], and a triangular face with
protruding eyes and micrognathia [PMID:3591830].

## 5. Diagnosis

Most children are first thought to have juvenile idiopathic arthritis
[PMID:15290262; PMID:35717242; PMID:41288813]. Radiographs can be normal at the
start, and MRI may show changes earlier [PMID:17618432]. A MAFB variant confirms
the diagnosis [PMID:36789404]. Median age was 2 years at first symptoms and 9.7
years at diagnosis [PMID:35956038].

## 6. Epidemiology

No incidence or prevalence estimate exists. Fewer than 60 patients had been
described with MAFB variants by 2022 [PMID:36477366], and a 2026 report gives a
similar figure [PMID:42477196].

## 7. Treatment

- **Kidney.** Renin-angiotensin system inhibitors gave partial or complete
  remission of proteinuria in two-thirds of those treated. Cyclosporine helped
  single patients [PMID:35956038; PMID:17900466]. FSGS has not recurred after
  transplantation [PMID:35956038].
- **Denosumab.** One boy had less pain and stable osteolysis [PMID:33506078];
  another progressed over 47 months and had hypercalcemia after stopping
  [PMID:37197321]. A third boy had less joint pain and swelling and slower joint
  destruction after three doses over about four months [PMID:34722426]. Another
  report describes no deterioration [PMID:38481224].
- **Bisphosphonates.** Not shown to stop the bone loss [PMID:36477366].
- **Antirheumatic drugs.** Relief of symptoms in some children without control
  of bone loss [PMID:37576926; PMID:41400902].
- **Surgery and rehabilitation.** Used for pain, alignment and function
  [PMID:22763050; PMID:38124110].
- **Imatinib.** Mouse data only [PMID:41842942].

## 8. Natural history

Bone disease comes first and kidney disease follows by a median of 5 years.
Kidney failure occurred at a median age of 17 years in those affected, and
kidney survival was around 40% at long-term follow-up [PMID:35956038]. Data on
lifespan are sparse [PMID:38551204].

## 9. Open questions

1. Do MCTO variants raise, lower or change MAFB function in human osteoclast
   precursors and in cartilage?
2. Does the p.Pro59Leu mouse have carpal and tarsal disease? The full
   papers describe the kidney; the bone findings are preliminary and
   unpublished.
3. Why do mice need two mutant alleles?
4. Is joint inflammation a cause or a result of the bone loss?
5. What decides whether a carrier develops kidney disease?

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 41 |
| Resolved | 41 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 41 |
| On topic | 30 |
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
