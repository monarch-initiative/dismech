---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-17T11:10:46Z'
end_time: '2026-12-17T11:16:30Z'
duration_seconds: 344.0
citation_count: 27
notes: >
  No automated deep-research provider was available in this environment (no
  provider API keys were configured and the claude CLI was not signed in, so
  the claude_code provider could not run). This review was compiled by direct
  PubMed literature search (PubMed E-utilities esearch and esummary; queries
  "GRACILE syndrome" (38 records), "Bcs1l AND (mouse OR mice)" (21) and
  "GRACILE AND (iron OR ferritin)" (33), plus earlier-session gene and
  author-name searches), reading of the abstracts cached with
  just fetch-reference, and open PMC full text where the cache holds it
  (PMID:34662929, PMID:42035262, PMID:28424480, PMID:30530468,
  PMID:31949167, PMID:22829922). No GeneReviews chapter exists for this
  disease. ClinicalTrials.gov was not searched; no trial registration was
  found in the literature. Every PMID cited below was retrieved during this
  session.
---

## Question

Provide a disease-level review of GRACILE syndrome (growth restriction,
aminoaciduria, cholestasis, iron overload, lactic acidosis and early death;
MONDO:0011308; OMIM 603358) suitable for dismech curation: disease framing and
lump/split against the other BCS1L disorders, genetics, mechanism,
histopathology, phenotypes with frequencies, diagnosis and biomarkers,
epidemiology, treatments, animal models and natural history.

## Output

# GRACILE Syndrome

## 1. Disease framing, nomenclature and lump/split

GRACILE syndrome was delineated in 1998 by Fellman and colleagues from 17
growth-restricted Finnish newborns of 12 families who developed severe lactic
acidosis, aminoaciduria and liver haemosiderosis and all died by four months
of age [1]. They proposed diagnostic criteria (fetal growth retardation,
severe lactic acidosis, aminoaciduria, and iron overload with liver
haemosiderosis, raised ferritin, hypotransferrinaemia and raised transferrin
saturation) and judged the disorder distinct from other lactic acidoses,
neonatal haemochromatosis and hepatitis [1]. The acronym (Growth Retardation,
Aminoaciduria, Cholestasis, Iron overload, Lactacidosis, Early death) was
proposed from the autopsy series [3]; "Fellman syndrome" is an alternative
name [5]. The disorder belongs to the Finnish disease heritage [5,13].

GRACILE sits at the severe end of the BCS1L spectrum. BCS1L variants also
cause Bjornstad syndrome (pili torti and sensorineural hearing loss) and a
heterogeneous "complex III deficiency" with tubulopathy, hepatopathy and
encephalopathy [17,18]. A structural review proposed the umbrella "BCS1L
Mitopathies" for the intermediate phenotypes while keeping GRACILE and
Bjornstad as the named ends [17]. A 33-patient multicentre cohort found 13
patients meeting classical GRACILE criteria and argued that BCS1L disease is a
continuum in which onset within the first month and the c.232A>G allele
predict poor survival [18]. Reports of non-Finnish infants are labelled
"GRACILE" [14,16] or "GRACILE-like" [19] by their authors with different
genotypes, so the boundary with neonatal-onset complex III deficiency
(MC3DN1) is clinical rather than genotypic. A neonate with GRACILE features
plus a Bjornstad-like hair phenotype has been reported [15]. MONDO keeps
GRACILE syndrome (MONDO:0011308) separate from MC3DN1 (MONDO:0007415) and
from Bjornstad syndrome; dismech already curates the latter two as separate
entries, so GRACILE is curated as its own disease defined by the classical
clinical picture with biallelic BCS1L variants, prototypically homozygous
c.232A>G (p.Ser78Gly).

## 2. Genetics

- **Inheritance**: autosomal recessive, inferred from genealogy of the
  Finnish families [1] and confirmed by homozygosity mapping [2].
- **Locus and gene**: linkage disequilibrium mapping in the Finnish isolate
  placed the locus at 2q33-37 near D2S2250 [2]. ABCB6, a positional and
  functional candidate in iron homeostasis, was excluded by sequencing and
  haplotype analysis [6]. The causal variant is a homozygous BCS1L missense
  change, c.232A>G (p.Ser78Gly), found in the Finnish patients; five other
  BCS1L variants were found in three British infants in the same study [4].
- **Founder effect and genotype constancy**: screening 21 Finnish infants with
  severe neonatal disease suggestive of mitochondrial cause found three new
  homozygous c.232A>G cases, all with the primary GRACILE features; all eight
  GRACILE infants carried the founder allele and no other BCS1L variants were
  found in the Finnish series [9].
- **Non-founder genotypes**: a Chinese boy with classical GRACILE was compound
  heterozygous for c.245C>T (p.Ser82Leu) and c.231_232delCA
  (p.Ser78Cysfs*9) and died at five months [16]. A Turkish infant homozygous
  for c.296C>T (p.Pro99Leu) was reported as GRACILE [14], whereas a growth-
  restricted Turkish newborn with the same genotype, lactic acidosis,
  tubulopathy, cholestasis and ferritin 2819 ng/ml was reported as
  "GRACILE-like" [19]; earlier p.Pro99Leu patients had tubulopathy,
  encephalopathy and liver failure [19].
- **Genotype and survival**: in the multicentre cohort all nine c.232A>G
  homozygotes presented at birth, and their median survival was 4 days (range
  1 day to 3 months) against 2 years for other BCS1L genotypes [18].

## 3. Mechanism

- **BCS1L function**: BCS1L is a mitochondrial inner-membrane chaperone
  (AAA ATPase) needed for the assembly of respiratory chain complex III; it
  translocates and inserts the folded Rieske iron-sulfur protein (RISP,
  UQCRFS1) into pre-complex III [4,11,23].
- **Effect of p.Ser78Gly**: pulse-chase in COS-1 cells showed instability of
  the mutant polypeptide, and yeast complementation showed a functional
  defect [4].
- **Complex III deficiency, tissue-specific**: the original report found
  complex III activity within the normal range in the Finnish patients
  (the diagnostic workup included respiratory-chain studies in isolated
  muscle mitochondria [1]), and proposed a second,
  iron-related function of BCS1L [4,5]. Later work in patient liver, kidney
  and heart found reduced BCS1L and Rieske protein and reduced amount and
  activity of complex III, with BCS1L localized to inner mitochondrial
  membranes in fibroblasts [7]. The disease is therefore a tissue-restricted
  complex III assembly defect with the liver and kidney most affected [7].
- **Iron overload**: four infants had hepatic haemosiderosis with liver iron
  2.8-5.5 mg/g dry weight, ferritin 1260-2700 microg/L, transferrin
  saturation 61-100% and low transferrin [1]; patients also had
  bleomycin-detectable (free) plasma iron [8]. Hepatocytic iron is highest in
  the first month and falls with age [3]. Whether iron accumulation is primary
  or secondary to liver dysfunction is unresolved [5]; only ferritin among
  iron-related proteins was high in patient tissue, and placental
  upregulation of the ferroxidases ceruloplasmin and hephaestin suggested a
  link between iron overload and placental dysfunction [7]. An affected fetus
  already had raised liver iron (5000 microg/g) with Kupffer-cell iron at
  termination [10].
- **Mouse model**: homozygous Bcs1l c.232A>G knock-in mice are normal at
  birth, then from about three weeks develop growth failure, hepatic glycogen
  depletion, steatosis, fibrosis and cirrhosis, tubulopathy, complex III
  deficiency, lactacidosis and short lifespan; complex III activity falls to
  20% (liver) and 40% (heart, kidney) of control [11]. RISP incorporation is
  normal in young mice and diminished in symptomatic ones [11]. Liver
  metabolomics show an early Krebs-cycle signature, then impaired glucose
  turnover and beta-oxidation, a starvation-like state and late oxidative
  stress [20]. The mice have hypoglycemia and lipodystrophy with a chronic
  starvation-like hepatic programme but largely intact fasting responses
  [21]. Survival differs fivefold between congenic backgrounds because of a
  spontaneous mtDNA cytochrome b variant (mt-Cyb p.Asp254Asn) that lowers
  complex III activity further [23]. Severe complex III deficiency in these
  mice causes nuclear DNA damage, illicit c-MYC-driven proliferation and
  senescence resembling a juvenile progeroid syndrome [24].

## 4. Histopathology

Autopsy of the 17 index infants [3]: severe liver pathology with cholestasis
in all livers; extensive hepatocyte iron in 9 of 17 autopsies and two
biopsies; moderate to abundant Kupffer-cell iron in all livers; medullary
calcified concrements in 13 of 16 kidneys; interstitial fibrosis and exocrine
atrophy of the pancreas in 13 of 14; occasional renal tubular dysgenesis,
paucity of bile ducts and iron in splenic and alveolar macrophages. Later
patients had liver cirrhosis with iron deposition and kidney pathology [7].

## 5. Phenotypes (frequencies where stated)

| Feature | Frequency / detail | Source |
|---|---|---|
| Fetal growth restriction | 17/17; birthweight 1690 g, -3.8 SD at 37.8 weeks | [1] |
| Lactic acidosis | 17/17 cohort; pH 7.00, lactate 12.2 mmol/L at 24 h | [1] |
| Aminoaciduria (Fanconi type) | 17/17 | [1,3] |
| Failure to thrive | 17/17 | [1] |
| Cholestasis | all 17 autopsy livers | [3] |
| Hepatocyte iron (haemosiderosis) | 9/17 autopsies; Kupffer iron in all | [3] |
| Raised ferritin, raised transferrin saturation, low transferrin | 4/4 tested | [1] |
| Renal medullary calcification | 13/16 kidneys | [3] |
| Pancreatic fibrosis, exocrine atrophy | 13/14 | [3] |
| Hypoglycemia, conjugated hyperbilirubinemia | reported as typical | [13] |
| Neonatal death | 9/17 (day 2-12) | [1] |
| Death in infancy | 8/17 (1-4 months) | [1] |
| Absence of dysmorphism and neurological signs | stated as characteristic | [15] |

## 6. Diagnosis and biomarkers

The clinical criteria of Fellman [1] remain the definition. In Finland the
diagnosis rests on c.232A>G [13]; BCS1L testing is advised in infants with
the GRACILE picture or with complex III dysfunction or Rieske deficiency [9].
Exome sequencing identified non-founder genotypes [16]. Prenatal diagnosis by
haplotype analysis of chorionic villus DNA was performed before the gene was
known [10]. A neonatal mitochondrial hepatopathy with growth restriction,
lactacidosis, hypoglycemia, coagulopathy and cholestasis, especially with
renal tubulopathy, should prompt respiratory chain studies [12]. Enzymology
was normal in the first Finnish patients [4] while liver and kidney are
deficient [7].

## 7. Epidemiology

25 infants in 18 families had been diagnosed in Finland by 2002, with an
incidence of at least 1 in 47,000 [5].

## 8. Treatments

No specific treatment is available, and care is supportive [12,13]. Two
infants received intravenous apotransferrin followed by exchange transfusion
to remove free iron; transferrin saturation and free iron improved but both
died at 8 and 10 weeks [8]. Three treated infants showed improved iron
biochemistry without clear clinical benefit [5]. Preclinical work in the
knock-in mouse: a ketogenic diet attenuated hepatopathy and improved
complex III assembly in liver [25]; nicotinamide riboside had no effect on
hepatopathy or survival [26]; transgenic alternative oxidase prevented lethal
cardiomyopathy and extended median survival from 210 to 590 days but did not
prevent liver disease or growth restriction [22]; liver-directed AAV
gene replacement restored hepatic complex III, alleviated hypoglycemia,
improved growth and nearly doubled survival [27].

## 9. Natural history

Death is in the neonatal period or early infancy [1,3]; in the multicentre
cohort the median survival of c.232A>G homozygotes was 4 days [18].

## Gaps

- The mechanism of iron overload and of fetal growth restriction is unknown
  [5,7].
- The discrepancy between normal complex III activity in the first patients [4] and reduced activity in liver, kidney and heart
  [7] is explained by tissue selectivity only in part.

## References

1. PMID:9482441
2. PMID:9792866
3. PMID:11942535
4. PMID:12215968
5. PMID:12547234
6. PMID:11977179
7. PMID:20580947
8. PMID:10654962
9. PMID:18386115
10. PMID:12027811
11. PMID:21274865
12. PMID:21680270
13. PMID:22970607
14. PMID:24655110
15. PMID:30226971
16. PMID:35960161
17. PMID:30582773
18. PMID:34662929
19. PMID:29090881
20. PMID:22829922
21. PMID:31672551
22. PMID:30530468
23. PMID:31949167
24. PMID:37095097
25. PMID:28424480
26. PMID:29782205
27. PMID:42035262

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 27 |
| On topic | 25 |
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
