---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-12T22:18:38Z'
end_time: '2026-12-12T22:52:00Z'
duration_seconds: 2002.0
citation_count: 32
notes: >
  No automated deep-research provider was available in this environment (no
  provider API keys were configured and the claude CLI was not signed in, so
  `just research-disorder claude_code` could not run). This review was compiled
  by direct PubMed literature search (PubMed E-utilities searches for KDM2B,
  KDM2B plus neurodevelopmental/episignature/autism/variant terms, 12q24.31
  microdeletion, Kdm2b/Fbxl10 mouse and stem-cell mechanism papers, and
  paunch calf syndrome), reading abstracts and, where open access, the full
  texts of the clinical cohorts. Every PMID below was retrieved in that search.
  ClinicalTrials.gov could not be queried from this environment (host blocked
  by the network proxy); PubMed returned no clinical trial publications for
  KDM2B. No GeneReviews chapter covers KDM2B or 12q24.31.
---

## Question

Provide a mechanistically focused disease-level review of KDM2B-related neurodevelopmental disorder (MONDO:0700363) suitable for dismech curation, covering disease framing and lump/split decisions, etiology and genetics (variant classes, penetrance, modifiers, inheritance), molecular and cellular mechanism, pathology, phenotypes with frequencies, subtypes with MONDO/OMIM identifiers, diagnosis and biomarkers, epidemiology, treatment and management, clinical trials, animal models, and natural history.

## Output

# KDM2B-Related Neurodevelopmental Disorder: Mechanistic Review

## Disease framing and lumping/splitting

KDM2B-related neurodevelopmental disorder (KDM2B-NDD) is a recently delineated autosomal dominant Mendelian disorder of the epigenetic machinery (MDEM). It was defined in 2023 from an international cohort of 27 individuals with heterozygous KDM2B variants, of whom 21 carried (likely) pathogenic variants, and was anchored by a KDM2B-specific DNA methylation episignature in peripheral blood (PMID:36322151). Affected individuals have developmental delay and/or intellectual disability, autism, attention deficit hyperactivity disorder, congenital organ anomalies mainly of the heart, eyes and urogenital system, and subtle facial dysmorphism (PMID:36322151). A 2026 synthesis of all reported individuals (n = 68) classified 37 variants in 47 individuals as pathogenic or likely pathogenic and uses the name "KDM2B-associated neurodevelopmental disorder" (PMID:41954311).

The disorder is best curated as one entry with genotype-defined subtypes. All pathogenic classes converge on loss of KDM2B-directed targeting of the non-canonical Polycomb complex PRC1.1 to CpG islands and share the core episignature (PMID:36322151; PMID:41954311). However, two classes differ in mechanism and organ involvement. CxxC-domain missense variants and in-frame deletions are de novo, carry a more strongly hypermethylated sub-episignature, impair DNA binding without loss of protein, and cause a highly penetrant syndrome with congenital heart defects, single kidney and structural eye anomalies (PMID:40420380; PMID:41954311). OMIM gives this CxxC-domain disorder its own phenotype number, 621474, cited as "a distinct NDD with congenital cardiac defects and variable renal and ocular abnormalities" (PMID:41954311). MONDO currently has a single class for the gene-level disorder (MONDO:0700363) and no class for the CxxC subtype. Putative loss-of-function (pLOF) and JmjC-domain missense variants behave as haploinsufficiency alleles with variable expressivity and incomplete penetrance (PMID:41954311).

The 12q24.31 microdeletion syndrome should not be lumped into this entry. Deletions of 360 kb to 1.7 Mb produce DD, ID, autism, anxiety, epilepsy and craniofacial anomalies (PMID:41954311; PMID:25428890; PMID:27106595), and KDM2B is a strong contributor, but SETD1B and HNF1A also contribute, making it a contiguous gene syndrome (PMID:41954311). Earlier deletion mapping proposed KDM2B and SETD1B as the two most plausible candidate genes for intellectual disability and autism in the region (PMID:27106595), and SETD1B alone causes a separate epilepsy-predominant NDD with its own hypermethylation episignature (PMID:29322246; PMID:31685013). The paralog KDM2A causes a distinct syndromic NDD with feeding difficulties, growth restriction and microcephaly (PMID:41468891; PMID:38060137), which should likewise remain a separate entry.

## Etiology and genetics

**Gene and protein.** KDM2B (also FBXL10, NDY1, JHDM1B; OMIM 609078) encodes a 1336-amino-acid protein with an N-terminal JmjC histone demethylase domain, a CxxC zinc finger that binds unmethylated CpG dinucleotides, a PHD finger, an F-box and leucine-rich repeats (PMID:40420380; PMID:27252784). A short isoform lacking the JmjC domain retains all other domains (PMID:27252784).

**Variant classes.** Pathogenic variants are heterozygous and fall into four groups: missense variants and in-frame deletions in the CxxC domain, missense variants in the JmjC domain, pLOF (frameshift, nonsense, intragenic deletion), and whole-gene deletion within 12q24.31 (PMID:41954311). The CxxC domain is a mutational hotspot, treated as an established hotspot for ACMG criterion PM1 (PMID:36322151). Pathogenic missense variants cluster in the JmjC and CxxC domains, the regions most depleted of population missense variation (0.06% of gnomAD missense variants fall in the CxxC domain, which is 3.44% of the protein) (PMID:41954311). A novel intragenic deletion produces a shortened KDM2B lacking the entire CxxC domain (PMID:41954311). Missense variants outside JmjC and CxxC have all tested episignature-negative (7/7) and remain of uncertain significance (PMID:41954311); this includes p.(Ala725Thr) in the PHD domain, reported in a Japanese family with minor malformations, intellectual disability and schizophrenia (PMID:33402700). KDM2B first emerged as a novel candidate disease gene from exome sequencing of mostly consanguineous Arab families with neurologic disease (PMID:27435318).

**Constraint.** KDM2B is intolerant of pLOF variants (pLI = 1, o/e 0.19) and of missense variation (PMID:41954311; PMID:36322151). Most population pLOF alleles lie in exon 1, where nonsense-mediated decay is inefficient and an alternative downstream start codon may rescue expression, which complicates interpretation of exon 1 truncations (PMID:41954311).

**Inheritance and penetrance.** Most variants arise de novo; 17 were confirmed de novo in the defining cohort and 4 were inherited (PMID:36322151). All CxxC variants are de novo (PMID:40420380). Inherited variants are pLOF or JmjC variants transmitted almost exclusively from mildly affected or unaffected fathers to more severely affected daughters, and a female predominance is also seen among 12q24.31 deletions, raising the possibility of a sex effect on penetrance (PMID:41954311). JmjC and pLOF variants show incomplete penetrance, with DD/ID in about half of carriers, whereas CxxC variants are highly penetrant (PMID:41954311). One adult male carrier of a 12q24.31 deletion had a positive KDM2B episignature without clinical features (PMID:36322151). Proposed modifiers include other genetic variants, epigenetic state, mosaicism, environment and sex, but none has been demonstrated (PMID:41954311). The episignature has also been detected alongside a second molecular diagnosis (for example Phelan-McDermid or Noonan syndrome), so dual diagnoses must be considered (PMID:36322151).

## Molecular mechanism

**Normal function.** KDM2B recognises non-methylated DNA at CpG islands through its CxxC domain and recruits PRC1, contributing to H2AK119ub1 and gene repression; KDM2B-PRC1 samples CpG islands genome-wide (PMID:23256043). In embryonic stem cells KDM2B associates with a variant PRC1 containing RING1B, PCGF1, BCOR/BCORL1, RYBP/YAF2 and SKP1 (PRC1.1) (PMID:23256043; PMID:26687479). Kdm2b depletion derepresses lineage-specific genes and induces differentiation, a function that depends on the CxxC domain (PMID:23502314), and Fbxl10/Kdm2b loss reduces RING1B binding and H2AK119ub1 at Polycomb targets (PMID:23395003; PMID:23548929). Variant PRC1-dependent H2AK119ub1 in turn recruits PRC2, so KDM2B sits upstream of Polycomb domain formation (PMID:24856970). KDM2B-PRC1.1 also governs cell-fate transitions in reprogramming (PMID:29166607), and specific CxxC residues (R585, K608, K616 in mouse) are required for binding non-methylated CpG DNA and repressing the Ink4a-Arf-Ink4b locus (PMID:32270414).

**Protection from DNA methylation.** Complete inactivation of Fbxl10/Kdm2b causes dense de novo methylation of promoters co-occupied by KDM2B and Polycomb complexes, pervasive developmental defects and midgestation lethality; KDM2B is the first factor whose loss produces a gain of genomic methylation (PMID:25848754). This explains why the patient episignature is dominated by hypermethylated CpGs (PMID:36322151).

**Haploinsufficiency class.** pLOF variants and 12q24.31 deletions reduce KDM2B dosage. JmjC missense variants are grouped with pLOF because the homologous JmjC variants in KDM2A reduce protein stability (PMID:41954311; PMID:41468891).

**CxxC class.** Patient CxxC variants are predicted to disrupt zinc coordination or DNA contact. Mutant proteins are expressed normally in HEK293T cells, but electrophoretic mobility shift assays show that all tested variants reduce DNA binding to under 30% (PMID:40420380). The authors propose a dominant-negative mechanism in which DNA-binding-deficient KDM2B still assembles PRC1.1 and competes with wild-type protein, consistent with the stronger sub-episignature and the broader phenotype; this has not been directly demonstrated (PMID:40420380).

**Neural consequences in mice.** A heterozygous deletion of the CxxC domain in neural progenitors (Nestin-Cre) roughly halves KDM2B chromatin occupancy, reduces RING1B at derepressed promoters including Cdkn2a/Cdkn2b, impairs neural stem cell self-renewal with senescence and apoptosis, depletes stem cells in the subventricular zone and dentate gyrus, and causes ASD/ID-like memory and social deficits (PMID:35128353). An independent study removing the CxxC domain in dorsal telencephalic progenitors (Emx1-Cre) found a drastically smaller, disorganised hippocampus and dentate gyrus, impaired migration and differentiation of hippocampal progenitors, and deficits in spatial memory, motor learning and fear conditioning; mechanistically, Wnt signalling genes were derepressed because of reduced Polycomb repressive marks, and ectopic Wnt activation phenocopied KDM2B loss (PMID:37838801). Kdm2b and its divergent lncRNA LncKdm2b are also required for differentiation and migration of cortical projection neurons (PMID:31317506). Homozygous Fbxl10 loss causes exencephaly, retinal coloboma and increased neuroepithelial apoptosis via p19Arf (PMID:21220025), and loss of the short isoform causes craniofacial anomalies, neural tube defects and sex-biased lethality with Xist dysregulation (PMID:27252784), a possible lead for the sex bias in human penetrance.

**Convergence with PRC1.1 partner disorders.** BCOR, a core PRC1.1 subunit, causes X-linked oculofaciocardiodental syndrome with microphthalmia, cataract and cardiac septal defects (PMID:15957158), an organ pattern overlapping the KDM2B CxxC phenotype (eye, heart), which supports a shared PRC1.1 developmental pathway; this is an inference from overlap, not a demonstrated link.

## Pathology

No human neuropathology or organ histopathology has been published. Brain imaging is abnormal in about half of imaged individuals with CxxC variants, with intracranial (arachnoid or posterior fossa) cysts and/or ventriculomegaly in 3/10, one requiring surgery (PMID:40420380). Mouse pathology shows hippocampal and dentate gyrus hypoplasia (PMID:37838801) and stem cell depletion (PMID:35128353).

## Phenotypes with frequencies

Defining cohort (15 individuals with a single KDM2B diagnosis): all had speech delay, DD, learning difficulties and/or ID; behavioural concerns (ASD, ADHD) in 9/15; congenital heart defects 7/15; unilateral kidney agenesis 4/15; ophthalmological anomalies 6/14; cryptorchidism 2/15; epilepsy 2/15 (PMID:36322151). Unilateral kidney agenesis and eye anomalies occurred only with CxxC variants (PMID:36322151).

CxxC cohort (18 individuals) (PMID:40420380): speech delay 18/18 (100%); motor delay 15/18 (83%); ID/learning difficulty 10/13 (77%); behavioural challenges 8/18 (44%); autism/autistic features 6/18 (33%); ADHD 3/16 (19%); microcephaly 4/15 (27%); macrocephaly 2/15 (13%); height at or below -1 SD 6/18; congenital heart defects 14/18 (78%), including atrial septal defect 11/18 (61%), patent foramen ovale 5/18 (28%), ventricular septal defect 4/18 (22%), pulmonary stenosis 4/18 (22%), patent ductus arteriosus 4/18 (22%); urogenital anomalies 8/18 (44%); single kidney 5/18 (28%); ophthalmological anomalies 10/18 (56%), including myopia 4/18 (22%) and nasolacrimal duct stenosis 3/18 (17%); abnormal brain imaging 5/10, intracranial cysts 3/10, ventriculomegaly 3/10; facial dysmorphism 17/18 (94%); skeletal and limb anomalies 12/18 (67%), including pes planovalgus 5/18 (28%); hypotonia 7/16 (44%); feeding difficulties 6/11 (55%); seizures 2/18 (11%). Recurrent facial features are downslanted palpebral fissures, a bulbous nasal tip, a prominent cupid's bow, full cheeks and dysplastic ears (PMID:40420380), and GestaltMatcher confirms a consistent CxxC gestalt (PMID:41954311).

Combined 2026 analysis by genotype (PMID:41954311): ID/learning difficulties pLOF 4/5, JmjC 4/8, CxxC 10/13; seizures pLOF 1/5, JmjC 2/8, CxxC 2/18 versus 7/14 in 12q24.31 deletions; congenital heart defects pLOF 3/5, JmjC 0/8, CxxC 14/18; strabismus JmjC 1/7, CxxC 2/18; hypoglycaemia 2/18 in CxxC; macroglossia mainly in 12q24.31 deletions (8/13). New findings included bilateral iridocorneal adhesions, tibial bowing, craniosynostosis and splenic cysts.

Eye: a screen of 706 families with developmental eye disorders found two CxxC variants (p.Arg614Pro, p.Cys627Ser), both episignature-positive, with complex structural eye defects (iris hypoplasia, corectopia, coloboma) and variable cardiac and renal anomalies (PMID:41946911). Case series: three children with CxxC variants had myopic astigmatism, hemangiomas, hypertrichosis or atopic dermatitis, solitary kidney, septal defects and feeding difficulties (PMID:41457890).

## Subtypes and identifiers

| Subtype | Variant class | Identifier | Key features |
|---|---|---|---|
| KDM2B CxxC-domain syndrome | De novo CxxC missense/in-frame deletion, intragenic CxxC deletion | OMIM 621474 (PMID:41954311); no MONDO class | Highly penetrant; CHD 78%, single kidney, eye anomalies, CxxC sub-episignature (PMID:40420380) |
| KDM2B haploinsufficiency | pLOF, JmjC missense | Within MONDO:0700363 | Variable expressivity, incomplete penetrance, inherited from fathers (PMID:41954311) |
| 12q24.31 microdeletion (out of scope) | Contiguous gene deletion incl. KDM2B, SETD1B, HNF1A | Not curated here | Epilepsy 50%, macroglossia, anxiety (PMID:41954311) |

## Diagnosis and biomarkers

Diagnosis is molecular: most variants were found by clinical or research exome sequencing and deletions by chromosomal microarray (PMID:36322151). The KDM2B episignature on genome-wide methylation arrays (EpiSign) is a sensitive and specific blood biomarker that supports reclassification of variants of uncertain significance and detects KDM2B disease within dual diagnoses; across the combined cohort 23 variants tested positive and 8 missense and 1 splice variant negative (PMID:36322151; PMID:41954311). A negative result does not exclude a functional effect (PMID:36322151). Episignature testing in general resolves a meaningful fraction of unsolved NDD and epilepsy cases (PMID:38751117; PMID:39107278). Targeted methylation testing also confirmed two of three CxxC cases in a case series (PMID:41457890). Testing KDM2B and its episignature is recommended in structural eye disorders, especially with cardiac or renal anomalies (PMID:41946911).

## Epidemiology

No population prevalence or incidence has been published. KDM2B-NDD is ultra-rare: 68 individuals with KDM2B variants had been reported by 2026, 47 of them with pathogenic or likely pathogenic variants (PMID:41954311). In a developmental eye disorder cohort, KDM2B-CxxC variants explained 2 of 706 families (PMID:41946911).

## Treatment and management

There is no disease-specific or disease-modifying treatment, and no drug trial. PubMed returned no clinical trial publications for KDM2B, and ClinicalTrials.gov could not be queried from this environment. Management is surveillance and supportive care. For CxxC-variant carriers, a baseline cardiac and renal ultrasound is recommended, ophthalmological examination and brain imaging should be considered, and early developmental support should focus on speech, behaviour and motor development (PMID:40420380). Reported children received speech, occupational and behavioural therapy (PMID:40420380). Cardiac septal defects have needed surgical closure, nasolacrimal duct absence surgery, and one cyst/hydrocephalus neurosurgery (PMID:40420380). Genetic counselling must account for incomplete penetrance of inherited pLOF/JmjC variants (PMID:41954311). KDM2B CxxC structural work has been framed as a route to domain-specific inhibitors for cancer, not for this disorder (PMID:32270414).

## Natural history and outcomes

Data are cross-sectional. Speech delay often persists into school age, cognitive outcome ranges from below-average IQ to severe ID with absent speech, and growth trends below average (PMID:40420380). Adults have been reported both as mildly affected transmitting parents and as an unaffected deletion carrier (PMID:36322151; PMID:41954311). No mortality data or longitudinal cohort exists.

## Animal models

Mouse: heterozygous neural CxxC-domain deletion (PMID:35128353); dorsal telencephalic CxxC deletion with hippocampal hypoplasia and Wnt derepression (PMID:37838801); Fbxl10/Kdm2b null and short-isoform null embryos (PMID:25848754; PMID:21220025; PMID:27252784). Cattle: a recessive KDM2B missense variant (c.2503G>A, p.D835N) causes paunch calf syndrome, a lethal multi-organ developmental dysplasia with facial deformities, abdominal effusion and hepatic fibrosis in Romagnola and Marchigiana cattle (PMID:24792452; PMID:32515858); this is a recessive, biallelic model and its relevance to the human dominant disorder is limited.

## Gaps and open questions

Whether the blood episignature reflects hypermethylation of PRC1.1 targets in the developing brain and organs; whether CxxC variants are truly dominant-negative; the basis of the paternal-transmission/female-severity pattern; the pathogenicity of non-domain missense variants; and longitudinal outcomes (PMID:36322151; PMID:40420380; PMID:41954311).

## References

- PMID:36322151
- PMID:40420380
- PMID:41954311
- PMID:41946911
- PMID:41457890
- PMID:33402700
- PMID:27435318
- PMID:27106595
- PMID:25428890
- PMID:29322246
- PMID:31685013
- PMID:41468891
- PMID:38060137
- PMID:23256043
- PMID:23502314
- PMID:23395003
- PMID:23548929
- PMID:24856970
- PMID:26687479
- PMID:29166607
- PMID:32270414
- PMID:25848754
- PMID:35128353
- PMID:37838801
- PMID:31317506
- PMID:21220025
- PMID:27252784
- PMID:15957158
- PMID:38751117
- PMID:39107278
- PMID:24792452
- PMID:32515858
