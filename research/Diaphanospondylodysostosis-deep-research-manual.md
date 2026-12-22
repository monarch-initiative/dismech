---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-17T13:09:10Z'
end_time: '2026-12-17T13:32:44Z'
duration_seconds: 1414.0
citation_count: 30
notes: >
  No automated deep-research provider was available in this environment (no
  provider API keys were configured and the claude CLI was not signed in, so
  the claude_code provider could not run). This review was compiled by direct
  PubMed literature search (PubMed E-utilities search and metadata retrieval,
  NCBI Bookshelf search for a GeneReviews chapter, NCBI Gene for the gene
  record, plus full text from PMC where open access) and reading of the
  retrieved abstracts and full texts. ClinicalTrials.gov was not searched; no
  trial for this disease is mentioned in any retrieved paper. Every PMID cited
  below was retrieved during this session.
---

## Question

Provide a disease-level review of diaphanospondylodysostosis (DSD;
MONDO:0011946; OMIM:608022; Orphanet:66637) suitable for dismech curation:
disease framing and lump/split (in particular the relation to ischiospinal
dysostosis), etiology and genetics, mechanism, histopathology, phenotypes with
frequencies, subtypes, diagnosis and biomarkers, epidemiology, treatments and
trials, natural history and outcomes.

## Search strategy

- PubMed: `diaphanospondylodysostosis[tiab] OR (BMPER[tiab] AND
  (dysostosis[tiab] OR skeletal[tiab]))` (21 hits; 18 relevant, 3 off-topic:
  chicken adipogenesis, craniosynostosis enhancers, B3GALT6), plus searches
  for ischiospinal / ischiovertebral dysostosis and for the mouse
  Crossveinless-2 (Cv2/Bmper) literature.
- NCBI Bookshelf: `diaphanospondylodysostosis`, `BMPER AND gene reviews[book]`
  and `ischiospinal dysostosis AND gene reviews[book]`. No GeneReviews chapter
  covers DSD or BMPER; DSD appears only in a kidney differential-diagnosis
  table of the 17q12 Recurrent Deletion Syndrome chapter (NBK401562), which is
  not about this disease.
- NCBI Gene: BMPER, Gene ID 168667, HGNC:24154, 7p14.3, aliases CV2, CRIM3.
- MONDO (EBI OLS): MONDO:0011946 diaphanospondylodysostosis (xrefs
  OMIM:608022, Orphanet:66637); MONDO:0019413 "ischio-vertebral syndrome"
  (synonyms ischio-spinal dysostosis, ischio-vertebral dysplasia; Orphanet:85200),
  a separate, clinically defined term with no gene.

## 1. Disease framing and lump/split

DSD was named by Gonzales et al. in 2005 for four perinatally lethal patients
from three families with absent (or severely delayed) ossification of the
vertebral bodies and sacrum, lamellar angulated pedicles, ribbon-like ribs
reduced in number, a narrow pelvis with an unusual tilt of the ischiopubic
rami, and a normal appendicular skeleton; inconstant anomalies were
myelomeningocele, cystic kidneys with nephrogenic rests and cleft palate [4].
The same entity had been reported in 2003 as "a newly recognized autosomal
recessive syndrome" in three sibs with absent intrauterine ossification of an
apparently normal cartilaginous spine, rib gaps, thoracic hypoplasia and
intralobar nephrogenic rests [3]. The name refers to the diaphanous
(radiolucent) vertebral bodies [21].

Ischiospinal dysostosis (ISD) was described in 1999 as ischial hypoplasia
with multiple segmental spinal defects, rib anomalies and lumbosacral
hypoplasia in five mostly sporadic patients; the authors noted it "may
represent a heterogeneous group of disorders" [1]. A 2001 newborn with rib
gaps, vertebral ossification defects, hypoplastic ischia and
nephroblastomatosis linked ISD to the renal phenotype [2]. A spine-surgery
series of 30 patients with "ischiovertebral dysplasia" describes sporadic and
autosomal dominant inheritance [16].

Biallelic BMPER variants were found in two ISD patients without renal
anomalies (2016), and the authors concluded that "this dysostosis family
encompasses phenotypes from mild ISD to lethal DSD" [14]. A 2015 sib series
with congenital scoliosis, rib and vertebral malformations, delayed pedicle
ossification, no renal anomalies and long survival was called "attenuated
DSD" [13] and was later reclassified as ISD [14]. Later reports argue for a
single BMPER-related disorder with variable expression [20][24][30].

Curation implication: MONDO keeps DSD (MONDO:0011946, gene-defined via
BMPER) and ischio-vertebral syndrome (MONDO:0019413, clinically defined,
poorly defined, no gene) as separate classes, and the clinical ISD label
covers patients with dominant or sporadic inheritance [1][16] who have not
been shown to carry BMPER variants. A dismech entry bound to MONDO:0011946
should therefore stay on DSD and describe the BMPER-positive ISD patients as
the mild end of the same allelic spectrum, without claiming MONDO:0019413.
The literature umbrella "BMPER-related skeletal dysplasia" [14][20] names the
whole spectrum and is broader than DSD.

## 2. Genetics

- Gene: BMPER (bone morphogenetic protein-binding endothelial regulator),
  7p14.3, orthologue of Drosophila crossveinless 2 [5][7].
- Discovery: ancestral autozygosity mapping and targeted sequencing found a
  homozygous null BMPER variant in one DSD case and variants in three more
  [5].
- Founder allele: c.310C>T p.Gln104* in East Jerusalem Arab-Muslim families,
  shared 440-SNP haplotype, estimated population frequency <1:123 [6].
- Variant spectrum: mostly nonsense, frameshift and splice variants, plus
  missense variants (p.Pro370Leu, p.Cys84Phe, p.Thr139Arg, p.Val137Asp);
  homozygous or compound heterozygous [5][13][14][17][21]. 18 variants listed
  by 2021 [21]; later novel variants c.576+2dupT [22], c.1750delT p.Cys584fs
  [23], and one in a 14-year-old with severe scoliosis [24].
- Inheritance: autosomal recessive; consanguinity and affected sibs with
  unaffected parents [3][4][8]; heterozygous carriers are asymptomatic [21].
- Genotype-phenotype: no clear correlation; p.Gln309* gave DSD while the
  nearby p.Trp314* gave ISD [14][21]. Missense alleles were suggested to
  explain milder disease [6][14].
- Excluded candidates: PAX1 and MEOX1 sequencing negative in DSD [8].
- ClinGen: no gene-disease validity record for BMPER found in the repository
  cache.

## 3. Mechanism

- BMPER is a secreted chordin-family protein with five N-terminal
  cysteine-rich von Willebrand factor type C (VWC) domains, a von Willebrand
  D domain and a trypsin-inhibitor-like domain; it binds BMP2, BMP4 and BMP6
  and in overexpression antagonizes BMP4-dependent Smad5 activation [7].
- Pro- vs anti-BMP activity: the N-terminal VWC1 domain blocks all receptor
  binding sites of BMP2, while the pro-BMP activity is structurally separate
  [9]. Bmper switches from activator to inhibitor as its concentration
  exceeds BMP4, through an endocytic trap-and-sink mechanism [10]. An
  internal acid-catalysed cleavage releases a diffusible N-terminal fragment;
  the patient variant p.Pro370Leu blocks this cleavage and leaves the
  protein susceptible to extracellular proteolysis [11].
- In vivo, loss is pro-BMP loss: Cv2 (Bmper) null mice have skeletal defects
  in Cv2-expressing tissues, reduced Bmp4-induced cartilage differentiation,
  vertebral and eye defects enhanced by Bmp4 heterozygosity, and kidney
  hypoplasia with fewer nephrons [12]. Smad1 phosphorylation falls in the
  intervertebral region; Cv2 concentrates Tsg/BMP4 complexes in the
  vertebral body cartilage, and Twisted gastrulation (Tsg) loss is epistatic
  to all Cv2 phenotypes [25]. Cv2 is required for the relocalization of
  Chordin/BMP from the intervertebral disc to the vertebral body; without it
  Smad1/5/8 phosphorylation falls in the vertebral bodies [26]. Tsg deletion
  rescues lumbar vertebral arch, rib and tracheal cartilage defects [27].
- Kidney: in Cv2-null mice the cap condensates (nephron progenitors) are
  reduced and less aggregated with low pSmad1, worse with Bmp7
  heterozygosity and rescued by Tsg loss [18]. The human finding of
  nephroblastomatosis (persistent nephrogenic rests) rather than hypoplasia
  is not explained by the mouse; the discrepancy is noted in [21].
- Bone formation: in human marrow stromal cells BMPER is induced by BMP2 and
  its knockdown reduces BMP2-induced osteogenic differentiation [28].
- Human histology: incomplete ossification of ribs, vertebral bodies and
  sacrum and incomplete intervertebral disc formation; posterior ribs of bone
  and cartilage interrupted by dense fibrous tissue and muscle fascicles,
  suggesting abnormal paraxial mesoderm differentiation [8].
- Interpretation used for curation: biallelic loss of BMPER removes a local
  pro-BMP enhancer in sclerotome-derived vertebral body cartilage and nephron
  progenitors, reducing BMP-Smad1/5/8 signalling there; vertebral body and
  posterior rib ossification fail, the thorax is small, and respiratory
  insufficiency follows; in the kidney nephrogenic rests persist and can
  progress to Wilms tumor.

## 4. Phenotypes (with frequencies where given)

- Absent or severely deficient ossification of vertebral bodies and sacrum:
  defining, all reported DSD cases [3][4][8][21].
- Rib anomalies: posterior rib gaps, missing ribs, ribbon-like ribs [3][4][8].
- Short, bell-shaped or narrow thorax; short neck; protuberant abdomen
  [4][8][17].
- Respiratory insufficiency / thoracic insufficiency: leading cause of
  perinatal death [4][17][21]; tracheomalacia in a long-term survivor [17];
  absent cartilage in the large bronchi at autopsy [21].
- Renal: dysplasia, cysts, nephrogenic rests or nephroblastomatosis, a
  "consistent feature of all described DSD cases" in one review [17]; in the
  largest series 8 of 11 evaluated patients had intralobar or perilobar
  nephroblastomatosis (cited in [19]); absent in ISD-range patients [13][14].
- Wilms tumor (nephroblastoma) in survivors: bilateral nephroblastomatosis
  evolving to anaplastic Wilms tumor [19]; nephroblastoma at about 20 months
  [17].
- Face: hypertelorism, short nose, depressed nasal bridge, low-set ears [8].
- Prenatal: increased nuchal translucency and lack of thoraco-lumbar spine
  ossification on first-trimester ultrasound [3][15]; absent nasal bone,
  reduced skull ossification, horseshoe kidney [15][29].
- Inconstant: myelomeningocele, cleft palate [4]; polymicrogyria at autopsy
  (cited in [21]).
- Survivors and the ISD end: short stature, congenital scoliosis,
  hypotonia, developmental delay, hearing loss, neurogenic bladder [13][14][17][21].

## 5. Diagnosis

Radiographic: vertebral body and sacral ossification defects with a normal
appendicular skeleton [4][8]. Prenatal ultrasound in the first trimester
(increased nuchal translucency, unossified thoraco-lumbar spine) [3];
midtrimester missing lower-spine ossification, short ribs with posterior
gaps [29]. Molecular: BMPER sequencing, exome or trio exome; prenatal
exome confirmed DSD in three fetuses [15][21]. BMPER is not on many
laboratory skeletal dysplasia panels [21]. Differentials: spondylocostal and
spondylothoracic dysostoses (excluded by mapping in [6]), ISD (same gene,
milder), ischiovertebral dysplasia of other causes [16].

## 6. Epidemiology

Ultra-rare; fewer than 20 patients by 2012 [19]; 20 patients from 13
families across DSD and ISD by 2022 [20]; worldwide distribution of
ethnicities [21]. No population prevalence. Founder allele in Arab
populations [6].

## 7. Treatment and management

No disease-specific therapy or trial. Supportive: tracheostomy and home
mechanical ventilation and VEPTR (vertical expandable prosthetic titanium
rib) for thoracic insufficiency [17][19]; expandable titanium rods for
scoliosis in ISD-range sibs [13]; non-invasive nocturnal ventilation,
lung volume recruitment and assisted cough in an adolescent [23]; serial
renal ultrasound or MRI surveillance for nephroblastomatosis, with
vincristine/dactinomycin for hyperplastic nephroblastomatosis and
nephrectomy, radiotherapy and chemotherapy for Wilms tumor [19]. Authors
recommend serial monitoring for nephroblastomatosis and call DSD a Wilms
tumor predisposition syndrome [19].

## 8. Natural history

Most fetuses die in utero or perinatally of respiratory insufficiency
[4][5][6]; survivors to 15 months [6], 22 months [21], 4 years 10 months
(death from relapsed anaplastic Wilms tumor) [19], 9 years [30], and to 19 years at the ISD end [14][20]. Leading causes of death are respiratory insufficiency and
Wilms tumor [21].

## Gaps and open questions

- Why biallelic BMPER loss gives nephroblastomatosis in humans but nephron
  hypoplasia in mice [21].
- Whether residual BMPER function separates ISD from DSD [14][21].
- Whether clinically defined ischiovertebral dysplasia without BMPER
  variants is a different disease [1][16].

## Citations

1. PMID:10201042 Nishimura 1999, ischio-spinal dysostosis.
2. PMID:11152142 Spranger 2001, ISD with rib gaps and nephroblastomatosis.
3. PMID:12838560 Prefumo 2003, AR syndrome with nephrogenic rests.
4. PMID:15988748 Gonzales 2005, naming of DSD.
5. PMID:20869035 Funari 2010, BMPER discovery.
6. PMID:21990102 Ben-Neriah 2011, founder Q104X.
7. PMID:12897139 Moser 2003, BMPER cloning.
8. PMID:17764081 Vatanavicharn 2007, six cases, histology, PAX1/MEOX1 excluded.
9. PMID:18477456 Zhang 2008, CV-2 VWC1-BMP2 structure.
10. PMID:19221194 Kelley 2009, endocytic trap-and-sink.
11. PMID:30125619 Lockhart-Cairns 2019, cleavage and P370L.
12. PMID:17035289 Ikeya 2006, Cv2-null mouse organogenesis.
13. PMID:26467725 Zong 2015, attenuated DSD.
14. PMID:26728142 Kuchinskaya 2016, BMPER in ISD.
15. PMID:30006055 Greenbaum 2019, prenatal diagnosis.
16. PMID:24503682 Auregan 2014, ischiovertebral dysplasia spine series.
17. PMID:22581610 Scottoline 2012, long-term survival.
18. PMID:19914233 Ikeya 2010, Cv2 in nephron precursors.
19. PMID:22469945 Tasian 2012, anaplastic Wilms tumor in DSD.
20. PMID:35240322 Batey 2022, attenuated phenotype, literature review.
21. PMID:34288564 Braun 2021, mutational spectrum and disease process.
22. PMID:34877902 Arredondo Montero 2022, autopsy case.
23. PMID:35328179 Park 2022, respiratory insufficiency management.
24. PMID:38355094 Dasar 2024, severe scoliosis.
25. PMID:18789316 Zakin 2008, vertebral morphogenetic field.
26. PMID:20807528 Zakin 2010, Chordin relocalization.
27. PMID:18644438 Ikeya 2008, Tsg suppresses Cv2 skeletal defects.
28. PMID:29518774 Xiao 2018, BMPER in osteogenesis (background).
29. PMID:29445489 Hofstaetter 2018, prenatal diagnosis case.
30. PMID:28815954 Legare 2017, 9-year survivor, DSD-ISD spectrum.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 30 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 30 |
| On topic | 16 |
| Off topic | 3 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:12897139` (1 mention) - BMPER, a novel endothelial cell precursor-derived protein, antagonizes bone morphogenetic protein signaling and endothelial cell differentiation.
  - shared terms: bmper
- `PMID:18477456` (1 mention) - Crystal structure analysis reveals how the Chordin family member crossveinless 2 blocks BMP-2 receptor binding.
  - shared terms: none
- `PMID:19914233` (1 mention) - Cv2, functioning as a pro-BMP factor via twisted gastrulation, is required for early development of nephron precursors.
  - shared terms: phenotype, defect

Weighed against this report's own most characteristic terms: `dsd`, `isd`, `bmper`, `nephroblastomatosis`, `dysplasia`, `vertebral`, `disease`, `rib`, `tumor`, `wilm`, `insufficiency`, `gaps`, `phenotype`, `ischiovertebral`, `scoliosis`, `skeletal`, `ossification`, `patient`, `variant`, `defect`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 6 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:608022` (2 mentions)
- `Orphanet:66637` (2 mentions)
- `Orphanet:85200` (1 mention)

2 of 6 terms resolved to a current term; the rest could not be looked up either way.
