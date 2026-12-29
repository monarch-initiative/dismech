# PLAN — Glutathione Synthetase Deficiency (GSSD) research review

## Interpretation
The target is **glutathione synthetase deficiency** (MONDO:0017909), the autosomal recessive inborn error of the
gamma-glutamyl cycle caused by biallelic pathogenic variants in **GSS** (glutathione synthetase, chromosome 20q11.22).
MONDO:0017909 is a grouping term covering the clinical spectrum: the mild form (isolated hemolytic anemia; OMIM 231900,
"hemolytic anemia due to glutathione synthetase deficiency") and the moderate/severe forms with 5-oxoprolinuria and
metabolic acidosis (OMIM 266130, "glutathione synthetase deficiency"). The template says "OMIM: not recorded"; we will
report both OMIM entries as they relate to the GSS gene (OMIM gene 601002). Acquired (non-genetic) 5-oxoprolinuria
(e.g. paracetamol/acetaminophen-associated pyroglutamic acidosis) shares the "pyroglutamic aciduria" synonym but is a
different entity; it is covered only as a differential diagnosis and as a gene-environment topic (drug triggers).
The report follows the 15-section template from the research question.

## Sub-questions and likely sources
1. **Identity, identifiers, classification** — What is GSSD; OMIM 266130/231900/601002, Orphanet ORPHA:32, ICD-10 (E72.8?) / ICD-11, MeSH, MONDO; synonyms; mild/moderate/severe classification. *Sources:* OMIM, Orphanet, MedlinePlus Genetics, GeneReviews-like reviews, Ristoff & Larsson reviews (Orphanet J Rare Dis 2007).
2. **GSS gene, protein and pathogenic variants** — gene structure, HGNC:4624, protein structure (homodimer, ATP-grasp), variant spectrum (missense, splice, frameshift), ClinVar classifications, gnomAD frequencies, functional studies, genotype–phenotype correlation. *Sources:* Shi 1996 (Nat Genet), Dahl 1997, Njålsson 2003/2005, Polekhina 1999 crystal structure, ClinVar, gnomAD, recent case reports 2015–2024.
3. **Clinical phenotype and frequencies** — metabolic acidosis, hemolytic anemia, 5-oxoprolinuria, neurological (intellectual disability, seizures, spasticity, ataxia), recurrent bacterial infections, retinal dystrophy; onset, severity, frequency. *Sources:* Ristoff 2001 (J Pediatr) long-term follow-up of 28 patients, Njålsson 2005 (41 patients), case series, HPO annotations.
4. **Mechanism / pathophysiology** — gamma-glutamyl cycle; loss of GSH → loss of feedback inhibition of glutamate–cysteine ligase → gamma-glutamylcysteine → 5-oxoproline via gamma-glutamyl cyclotransferase; oxidative stress in erythrocytes, neutrophil dysfunction, CNS damage; GO/CL terms. *Sources:* Meister reviews, Ristoff & Larsson reviews, neutrophil studies (Spielberg 1979), brain MRS/neuro studies.
5. **Diagnostics and differential diagnosis** — urine organic acids (5-oxoproline), GSH in erythrocytes, GSS enzyme activity in erythrocytes/fibroblasts, molecular testing (single gene, panels, exome), prenatal diagnosis (amniotic fluid 5-oxoproline, CVS enzyme), newborn screening; differential with 5-oxoprolinase deficiency, GCL deficiency, acquired 5-oxoprolinuria, other organic acidemias. *Sources:* diagnostic reviews, prenatal diagnosis papers (Erasmus? Manning?), ACMG/NBS literature.
6. **Treatment and treatment outcomes** — bicarbonate/citrate correction of acidosis, vitamin C and E, N-acetylcysteine, avoidance of oxidant drugs, transfusion, early treatment outcome, glutathione esters, experimental therapies, clinical trials. *Sources:* Ristoff 2001, Jain 1994 (antioxidants), case reports, ClinicalTrials.gov.
7. **Prognosis and natural history** — mortality (neonatal death), survival, long-term neurological outcome, prognostic factors (early diagnosis, vitamin treatment, genotype), quality of life. *Sources:* Ristoff 2001; Njålsson 2005; recent long-term follow-ups.
8. **Epidemiology, inheritance and population genetics** — prevalence (<1/1,000,000; >70 patients reported), AR inheritance, consanguinity, founder variants, carrier frequency, geographic distribution, sex ratio. *Sources:* Orphanet, reviews, population case series (e.g. Middle East/Pakistan), gnomAD.
9. **Environmental factors, triggers and gene–environment interaction** — drugs (paracetamol, antibiotics like flucloxacillin), infection, fasting, prematurity, nutrition as precipitants of acidosis/hemolysis; acquired 5-oxoprolinuria as phenocopy; heterozygote susceptibility. *Sources:* case reports, reviews of acquired pyroglutamic acidosis, CTD.
10. **Animal models, other species and orthologs** — Gss knockout mouse (embryonic lethality), conditional models, yeast GSH2, Arabidopsis GSH2, C. elegans gss-1, Drosophila, zebrafish; naturally occurring disease in animals (OMIA); conservation. *Sources:* MGI, Winkler et al. 2011, yeast/plant GSH2 literature, OMIA.
11. **Prevention, screening and genetic counseling** — carrier testing, prenatal/preimplantation diagnosis, newborn screening inclusion, tertiary prevention (avoid oxidant drugs, antioxidant supplements). *Sources:* reviews, prenatal diagnosis case reports, NBS programs.

## Workflow
- Retrieval run: one retriever per sub-question; evidence files + findings cards in /mnt/session/outputs/citations/.
- Optional gap-filling run.
- Writing run: ~5 writers, sections in /mnt/session/outputs/sections/.
- Assembly: REPORT.md with introduction, sections, Open Questions, scripted References; citation check script.
