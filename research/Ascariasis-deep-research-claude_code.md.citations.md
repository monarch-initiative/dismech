# Citations for Research Query

**Query:** # Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ascariasis
- **MONDO ID:** MONDO:0005654 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Ascaris lumbricoides disease or disorder; Ascaris lumbricoides infectious disease; Ascaris lumbricoides caused disease or disorder
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ascariasis** covering all of the
disease characteristics listed below. This report will be used to populate a disease knowledge
base entry. Be thorough and cite primary literature (PMID preferred) for all claims.

For each section, **suggested databases/resources** are listed. These are the first places
you should search for information on each topic.

---

### 1. Disease Information
> **Search first:** OMIM, Orphanet, ICD-10/ICD-11, MeSH, PubMed

- What is the disease? Provide a concise overview.
- What are the key identifiers? (OMIM, Orphanet, ICD-10/ICD-11, MeSH, Mondo)
- What are the common synonyms and alternative names?
- Is the information derived from individual patients (e.g., EHR) or aggregated disease-level resources?

### 2. Etiology

- **Disease Causal Factors**: What are the primary causes? (genetic, environmental, infectious, mechanistic)
- **Risk Factors**:
  > **Search first:** PubMed, Cochrane Library, UpToDate, clinical guidelines, ClinVar, ClinGen, GWAS Catalog, PheGenI, CTD, CDC, WHO, epidemiological databases
  - Genetic risk factors (causal variants, susceptibility loci, modifier genes)
  - Environmental risk factors (toxins, lifestyle, occupational exposures, age, sex, family history)
- **Protective Factors**:
  > **Search first:** PubMed, Cochrane Library, clinical trial databases, GWAS Catalog, gnomAD, WHO, CDC, nutrition databases
  - Genetic protective factors (protective variants, modifier alleles)
  - Environmental protective factors (diet, lifestyle, exposures that reduce risk)
- **Gene-Environment Interactions**: How do genetic and environmental factors interact to influence disease?
  > **Search first:** CTD, PubMed, PheGenI, GxE databases

### 3. Phenotypes
> **Search first:** HPO (Human Phenotype Ontology), OMIM, Orphanet, PubMed, clinicaltrials.gov, MedDRA, SNOMED CT, DECIPHER, LOINC

For each phenotype, provide:
- **Phenotype type**: symptoms, clinical signs, physical manifestations, behavioral changes, or laboratory abnormalities
  > For symptoms/signs: HPO, OMIM, Orphanet, PubMed
  > For behavioral changes: HPO, DSM, RDoC (Research Domain Criteria), PubMed
  > For laboratory abnormalities: LOINC, SNOMED CT, LabTests Online, PubMed
- **Phenotype characteristics**:
  > **Search first:** OMIM, Orphanet, HPO, PubMed
  - Age of symptom onset (neonatal, childhood, adult-onset, late-onset)
  - Symptom severity (mild, moderate, severe, variable)
  - Symptom progression (stable, progressive, episodic, fluctuating)
  - Frequency among affected individuals (percentage or qualitative)
- **Quality of life impact**: Effects on daily functioning and well-being (per-phenotype when possible)
  > **Search first:** EQ-5D database, SF-36, WHO QOL databases, PubMed
- Suggest HPO (Human Phenotype Ontology) terms for each phenotype

### 4. Genetic/Molecular Information

- **Causal Genes**: Gene mutations or chromosomal abnormalities responsible for disease (gene symbols, OMIM IDs)
  > **Search first:** OMIM, ClinVar, HGMD, Ensembl, NCBI Gene
- **Pathogenic Variants**:
  - Affected genes (gene symbols, HGNC IDs)
    > **Search first:** OMIM, NCBI Gene, Ensembl, HGNC, UniProt, GeneCards
  - Variant classification (pathogenic, likely pathogenic, VUS per ACMG/AMP guidelines)
    > **Search first:** ClinVar, ClinGen, ACMG/AMP guidelines, VarSome
  - Variant type/class (missense, frameshift, nonsense, splice-site, structural)
  - Allele frequency in population databases
    > **Search first:** gnomAD, 1000 Genomes, ExAC, TOPMed, dbSNP
  - Somatic vs germline origin
    > **Search first:** COSMIC (somatic), ClinVar, ICGC, TCGA
  - Functional consequences (loss of function, gain of function, dominant negative)
- **Modifier Genes**: Genes that modify disease severity or expression
- **Epigenetic Information**: DNA methylation, histone modifications, chromatin changes affecting disease
  > **Search first:** ENCODE, Roadmap Epigenomics, MethBase, DiseaseMeth
- **Chromosomal Abnormalities**: Large-scale genetic changes (aneuploidy, translocations, inversions)
  > **Search first:** DECIPHER, ClinVar, ECARUCA, UCSC Genome Browser

### 5. Environmental Information

- **Environmental Factors**: Non-genetic contributing factors (toxins, radiation, pollution, occupational exposure)
  > **Search first:** CTD (Comparative Toxicogenomics Database), TOXNET, PubMed, EPA databases
- **Lifestyle Factors**: Behavioral factors (smoking, diet, exercise, alcohol consumption)
  > **Search first:** CDC databases, WHO, PubMed, NHANES
- **Infectious Agents**: If applicable, pathogens causing or triggering disease (bacteria, viruses, fungi, parasites)
  > **Search first:** NCBI Taxonomy, ViPR, BV-BRC, MicrobeDB, GIDEON

### 6. Mechanism / Pathophysiology

**Present this section as an ordered causal chain first, then the detail below.**
Open with a numbered sequence of mechanistic steps running from the initiating
lesion (mutation, exposure, infection) to the clinical manifestation, one step per
line, each naming what it causes next. State the causal verb explicitly ("leads
to", "results in") and say where a step is inferred rather than demonstrated.
Where the mechanism branches, show the branch. The categories below are a
checklist of what to cover within those steps, not the organizing structure —
a step may draw on several of them, and a category may contribute to several
steps.

- **Molecular Pathways**: Specific signaling cascades or biochemical pathways involved (Wnt, MAPK, mTOR, PI3K-AKT, etc.)
  > **Search first:** KEGG, Reactome, WikiPathways, PathBank, BioCyc
- **Cellular Processes**: Cell-level mechanisms (apoptosis, autophagy, cell cycle dysregulation, inflammation, etc.)
  > **Search first:** Gene Ontology (GO), Reactome, KEGG, PubMed
- **Protein Dysfunction**: How protein structure or function is altered (misfolding, aggregation, loss of function, gain of function)
  > **Search first:** UniProt, PDB (Protein Data Bank), InterPro, Pfam, AlphaFold
- **Metabolic Changes**: Alterations in metabolic processes (energy metabolism, lipid metabolism, amino acid metabolism)
  > **Search first:** KEGG, BioCyc, HMDB (Human Metabolome Database), BRENDA
- **Immune System Involvement**: Role of immune response (autoimmunity, immunodeficiency, chronic inflammation)
  > **Search first:** ImmPort, Immunome Database, IEDB, Gene Ontology
- **Tissue Damage Mechanisms**: How tissues/ are injured (oxidative stress, ischemia, fibrosis, necrosis)
  > **Search first:** PubMed, Gene Ontology, Reactome
- **Biochemical Abnormalities**: Specific molecular defects (enzyme deficiencies, receptor dysfunction, ion channel defects)
  > **Search first:** BRENDA, UniProt, KEGG, OMIM, PubMed
- **Epigenetic Changes**: DNA methylation, histone modifications affecting gene expression in disease
  > **Search first:** ENCODE, Roadmap Epigenomics, MethBase, DiseaseMeth
- **Molecular Profiling** (if available):
  - Transcriptomics/gene expression changes
    > **Search first:** GEO (Gene Expression Omnibus), ArrayExpress, GTEx, Human Cell Atlas, SRA
  - Proteomics findings
    > **Search first:** PRIDE, ProteomeXchange, Human Protein Atlas, STRING, BioGRID
  - Metabolomics signatures
    > **Search first:** MetaboLights, Metabolomics Workbench, HMDB, METLIN
  - Lipidomics alterations
    > **Search first:** LIPID MAPS, SwissLipids, LipidHome, Metabolomics Workbench
  - Genomic structural features
    > **Search first:** UCSC Genome Browser, Ensembl, NCBI, dbVar, DGV
- **Advanced Technologies** (if applicable):
  - Single-cell analysis findings (cell-type specific mechanisms, cellular heterogeneity)
    > **Search first:** Human Cell Atlas, Single Cell Portal, GEO, CELLxGENE
  - Spatial transcriptomics findings
    > **Search first:** GEO, Spatial Research, Vizgen, 10x Genomics data
  - Multi-omics integration results
    > **Search first:** TCGA, ICGC, cBioPortal, LinkedOmics, PubMed
  - Functional genomics screens (CRISPR, RNAi)
    > **Search first:** DepMap, GenomeRNAi, PubMed, BioGRID ORCS

For each mechanism, describe:
- The causal chain from initial trigger to clinical manifestation
- Which mechanisms are upstream vs downstream
- What cell types and biological processes are involved
- Suggest GO terms for biological processes and CL terms for cell types

### 7. Anatomical Structures Affected

- **Organ Level**:
  - Primary organs directly affected
  - Secondary organ involvement (complications, secondary effects)
  - Body systems involved (cardiovascular, nervous, digestive, respiratory, endocrine, etc.)
  > **Search first:** Uberon, FMA (Foundational Model of Anatomy), OMIM, HPO, ICD-11, MeSH, SNOMED CT
- **Tissue and Cell Level**:
  - Specific tissue types affected (epithelial, connective, muscle, nervous)
  - Specific cell populations targeted (with Cell Ontology terms)
  > **Search first:** Uberon, Human Protein Atlas, Cell Ontology, Human Cell Atlas, CellMarker, PanglaoDB
- **Subcellular Level**:
  - Cellular compartments involved (mitochondria, nucleus, ER, lysosomes) (with GO Cellular Component terms)
  > **Search first:** Gene Ontology (Cellular Component), UniProt, Human Protein Atlas
- **Localization**:
  - Specific anatomical sites (with UBERON terms)
    > **Search first:** FMA, Uberon, NeuroNames (for brain), SNOMED CT
  - Lateralization (unilateral, bilateral, asymmetric)
    > **Search first:** HPO, clinical literature, imaging databases

### 8. Temporal Development

- **Onset**:
  - Typical age of onset (congenital, pediatric, adult, geriatric)
  - Onset pattern (acute, subacute, chronic, insidious)
  > **Search first:** OMIM, Orphanet, HPO, PubMed
- **Progression**:
  - Disease stages (early, intermediate, advanced, end-stage)
    > **Search first:** Cancer Staging Manual (AJCC), WHO classifications, PubMed
  - Progression rate (rapid, slow, variable)
  - Disease course pattern (episodic, relapsing-remitting, progressive, stable)
  - Disease duration (self-limited, chronic lifelong)
  > **Search first:** Disease registries, longitudinal cohort databases, natural history studies, PubMed, Orphanet, OMIM
- **Patterns**:
  - Remission patterns (spontaneous, treatment-induced)
    > **Search first:** Clinical trial databases, disease registries, PubMed
  - Critical periods (time windows of vulnerability or opportunity for intervention)
    > **Search first:** PubMed, developmental biology databases, clinical guidelines

### 9. Inheritance and Population

- **Epidemiology**:
  - Prevalence (cases per 100,000 at given time)
  - Incidence (new cases per 100,000 per year)
  > **Search first:** Orphanet, CDC, WHO, GBD (Global Burden of Disease), national registries, SEER, disease registries
- **For Genetic Etiology**:
  - Inheritance pattern (AD, AR, X-linked, mitochondrial, multifactorial, polygenic)
    > **Search first:** OMIM, Orphanet, ClinVar, GTR (Genetic Testing Registry)
  - Penetrance (complete, incomplete, age-dependent)
    > **Search first:** ClinVar, OMIM, PubMed, ClinGen
  - Expressivity (variable, consistent)
    > **Search first:** OMIM, ClinVar, PubMed
  - Genetic anticipation (increasing severity in successive generations)
    > **Search first:** OMIM, PubMed (especially for repeat expansion disorders)
  - Germline mosaicism
    > **Search first:** ClinVar, OMIM, genetic counseling literature, PubMed
  - Founder effects (population-specific mutations)
    > **Search first:** gnomAD, population genetics databases, PubMed
  - Consanguinity role
    > **Search first:** OMIM, population studies, genetic counseling resources
  - Carrier frequency
    > **Search first:** gnomAD, carrier screening databases, GeneReviews, GTR
- **Population Demographics**:
  - Affected populations (ethnic or demographic groups with higher prevalence)
    > **Search first:** gnomAD, 1000 Genomes, PAGE Study, PubMed, population registries
  - Geographic distribution (endemic areas, regional variation)
    > **Search first:** WHO, CDC, GBD, Orphanet, geographic epidemiology databases
  - Geographic distribution of specific variants
  - Sex ratio (male:female)
    > **Search first:** Disease registries, OMIM, PubMed, epidemiological databases
  - Age distribution of affected individuals
    > **Search first:** CDC, disease registries, SEER, Orphanet

### 10. Diagnostics

- **Clinical Tests**:
  - Laboratory tests (blood, urine, tissue chemistry, specific enzyme assays)
    > **Search first:** LOINC, LabTests Online, PubMed
  - Biomarkers (proteins, metabolites, genetic markers, circulating biomarkers)
    > **Search first:** FDA Biomarker List, BEST (Biomarkers, EndpointS, and other Tools), PubMed
  - Imaging studies (X-ray, CT, MRI, PET, ultrasound)
    > **Search first:** RadLex, DICOM, Radiopaedia, imaging databases
  - Functional tests (pulmonary function, cardiac stress tests)
    > **Search first:** LOINC, clinical guidelines, PubMed
  - Electrophysiology (EEG, EMG, ECG, nerve conduction studies)
    > **Search first:** LOINC, clinical neurophysiology databases, PubMed
  - Biopsy findings (histopathology, immunohistochemistry)
    > **Search first:** SNOMED CT, College of American Pathologists resources, PubMed
  - Pathology findings (microscopic examination)
    > **Search first:** SNOMED CT, Digital Pathology databases, PubMed
- **Genetic Testing**:
  > **Search first:** GTR (Genetic Testing Registry), GeneReviews, ClinGen
  - Overview of recommended genetic testing approach
  - Whole genome sequencing (WGS) utility
    > **Search first:** GTR, ClinVar, GEL (Genomics England), gnomAD
  - Whole exome sequencing (WES) utility
    > **Search first:** GTR, ClinVar, OMIM, GeneMatcher
  - Gene panels (which panels, which genes)
    > **Search first:** GTR, ClinVar, laboratory-specific databases
  - Single gene testing
    > **Search first:** GTR, ClinVar, OMIM, GeneReviews
  - Chromosomal microarray (CMA)
    > **Search first:** DECIPHER, ClinVar, dbVar, ECARUCA
  - Karyotyping
    > **Search first:** Chromosome Abnormality Database, ClinVar, cytogenetics resources
  - FISH
    > **Search first:** ClinVar, cytogenetics databases, PubMed
  - Mitochondrial DNA testing
    > **Search first:** MITOMAP, MSeqDR, ClinVar, GTR
  - Repeat expansion testing
    > **Search first:** GTR, ClinVar, repeat expansion databases, PubMed
- **Omics-Based Diagnostics** (if applicable):
  - RNA sequencing / transcriptomics
    > **Search first:** GEO, ArrayExpress, GTEx, RNA-seq databases
  - Proteomics
    > **Search first:** PRIDE, ProteomeXchange, FDA Biomarker database
  - Metabolomics
    > **Search first:** MetaboLights, Metabolomics Workbench, HMDB
  - Epigenomics
    > **Search first:** GEO, ENCODE, Roadmap Epigenomics, MethBase
  - Liquid biopsy
    > **Search first:** COSMIC, ClinVar, liquid biopsy databases, PubMed
- **Clinical Criteria**:
  - Standardized diagnostic criteria (DSM, ICD, society guidelines)
    > **Search first:** DSM-5, ICD-11, clinical society guidelines, UpToDate
  - Differential diagnosis (other conditions to rule out, with distinguishing features)
    > **Search first:** DynaMed, UpToDate, clinical decision support systems
- **Screening**:
  - Screening methods for asymptomatic individuals (newborn screening, carrier screening, cascade screening)
    > **Search first:** ACMG recommendations, CDC newborn screening, GTR

### 11. Outcome/Prognosis

- **Survival and Mortality**:
  - Survival rate (5-year, 10-year, overall)
    > **Search first:** SEER, cancer registries, disease-specific registries, PubMed
  - Life expectancy (with and without treatment if applicable)
    > **Search first:** Orphanet, disease registries, actuarial databases, PubMed
  - Mortality rate
    > **Search first:** CDC, WHO, GBD, national mortality databases
  - Disease-specific mortality (deaths directly attributable to disease)
    > **Search first:** Disease registries, CDC Wonder, GBD, PubMed
- **Morbidity and Function**:
  - Morbidity (disease-related disability and health impacts)
    > **Search first:** GBD, WHO, disability databases, PubMed
  - Disability outcomes (long-term functional impairments)
    > **Search first:** ICF (International Classification of Functioning), disability registries
  - Quality of life measures (EQ-5D, SF-36, PROMIS, disease-specific tools)
    > **Search first:** EQ-5D database, SF-36, PROMIS, PubMed
- **Disease Course**:
  - Complications (secondary problems: infections, organ failure, etc.)
    > **Search first:** ICD codes, disease registries, clinical databases, PubMed
  - Recovery potential (likelihood and extent of recovery, with vs without treatment)
    > **Search first:** Natural history studies, rehabilitation databases, PubMed
- **Prediction**:
  - Prognostic factors (age, disease severity, biomarkers, treatment response)
    > **Search first:** Prognostic models databases, clinical calculators, PubMed
  - Prognostic biomarkers (molecular markers predicting disease course)
    > **Search first:** FDA Biomarker database, PubMed, cancer prognostic databases

### 12. Treatment

- **Pharmacotherapy**:
  - Pharmacological treatments (drug names, drug classes, mechanisms of action)
    > **Search first:** DrugBank, RxNorm, ATC classification, DailyMed, FDA databases
  - Pharmacogenomics (how genetic variants affect drug metabolism, efficacy, toxicity)
    > **Search first:** PharmGKB, CPIC (Clinical Pharmacogenetics), FDA Table of PGx Biomarkers
- **Advanced Therapeutics**:
  - Gene therapy (viral vectors, CRISPR, gene replacement, gene editing)
    > **Search first:** ClinicalTrials.gov, FDA gene therapy database, ASGCT resources
  - Cell therapy (stem cell transplant, CAR-T, cellular therapeutics)
    > **Search first:** ClinicalTrials.gov, FDA cell therapy database, FACT standards
  - RNA-based therapies (ASOs, siRNA, mRNA therapies)
    > **Search first:** ClinicalTrials.gov, FDA approvals, PubMed
  - Targeted therapies (treatments directed at specific molecular targets)
    > **Search first:** My Cancer Genome, OncoKB, ClinicalTrials.gov, FDA approvals
  - Immunotherapies (checkpoint inhibitors, monoclonal antibodies)
    > **Search first:** Cancer Immunotherapy Database, FDA approvals, ClinicalTrials.gov
- **Surgical and Interventional**:
  - Surgical interventions (types of surgery, timing, outcomes)
    > **Search first:** CPT codes, surgical registries, clinical guidelines, PubMed
- **Supportive and Rehabilitative**:
  - Supportive care (symptom management, pain control, nutrition)
    > **Search first:** Clinical guidelines, Cochrane Library, PubMed
  - Rehabilitation (physical therapy, occupational therapy, speech therapy)
    > **Search first:** Rehabilitation medicine databases, clinical guidelines, PubMed
- **Experimental**:
  - Experimental treatments in clinical trials (with NCT identifiers if available)
    > **Search first:** ClinicalTrials.gov, EU Clinical Trials Register, WHO ICTRP
- **Treatment Outcomes**:
  - Treatment response rates
    > **Search first:** Clinical trial databases, FDA reviews, systematic reviews, PubMed
  - Side effects and adverse events
    > **Search first:** FDA Adverse Event Reporting System (FAERS), MedWatch, PubMed
- **Treatment Strategy**:
  - Treatment algorithms (clinical pathways, decision trees)
    > **Search first:** Clinical practice guidelines, NCCN Guidelines, UpToDate
  - Combination therapies
    > **Search first:** ClinicalTrials.gov, treatment guidelines, PubMed
  - Personalized medicine approaches (genotype-guided treatment)
    > **Search first:** My Cancer Genome, CIViC, PharmGKB, precision medicine databases

For each treatment, suggest NCIT (NCI Thesaurus) clinical-intervention terms where applicable.

### 13. Prevention

- **Prevention Levels**:
  - Primary prevention (preventing disease occurrence: vaccination, risk factor modification)
    > **Search first:** CDC, WHO, USPSTF recommendations, Cochrane Library
  - Secondary prevention (early detection and treatment: screening programs, early intervention)
    > **Search first:** USPSTF, CDC screening guidelines, WHO
  - Tertiary prevention (preventing complications in those with disease)
    > **Search first:** Clinical guidelines, disease management protocols, PubMed
- **Immunization**: Vaccine strategies (if applicable)
  > **Search first:** CDC vaccine schedules, WHO immunization, FDA vaccine database
- **Screening and Early Detection**:
  - Screening programs (population-based: newborn screening, cancer screening)
    > **Search first:** CDC screening programs, USPSTF, cancer screening databases
  - Genetic screening (carrier screening, preimplantation genetic diagnosis, prenatal testing)
    > **Search first:** ACMG recommendations, ACOG guidelines, GTR
  - Risk stratification (identifying high-risk individuals for targeted prevention)
    > **Search first:** Risk prediction models, clinical calculators, PubMed
- **Behavioral Interventions**: Lifestyle modifications to reduce risk
  > **Search first:** CDC, WHO, behavioral intervention databases, Cochrane Library
- **Counseling**: Genetic counseling (risk assessment, family planning guidance)
  > **Search first:** NSGC resources, ACMG guidelines, GeneReviews
- **Public Health**:
  - Public health interventions (sanitation, vector control, health education)
    > **Search first:** CDC, WHO, public health databases, PubMed
  - Environmental interventions (reducing environmental risk factors)
    > **Search first:** EPA databases, WHO environmental health, PubMed
- **Prophylaxis**: Preventive medications or procedures
  > **Search first:** Clinical guidelines, FDA approvals, PubMed

### 14. Other Species / Natural Disease

- **Taxonomy**: Species affected (with NCBI Taxon identifiers)
  > **Search first:** NCBI Taxonomy
- **Breed**: Specific breeds affected (with VBO identifiers if applicable)
  > **Search first:** VBO (Vertebrate Breed Ontology)
- **Gene**: Orthologous genes in other species (with NCBI Gene IDs)
  > **Search first:** NCBI Gene
- **Natural Disease**:
  - Naturally occurring disease in other species (companion animals, wildlife)
    > **Search first:** OMIA (Online Mendelian Inheritance in Animals), VetCompass, PubMed
  - Veterinary relevance and importance in animal health
    > **Search first:** OMIA, veterinary databases, PubMed
- **Comparative Biology**:
  - Comparative pathology (similarities and differences across species)
    > **Search first:** OMIA, comparative pathology databases, PubMed
  - Evolutionary conservation of disease mechanisms
    > **Search first:** HomoloGene, OrthoMCL, Alliance of Genome Resources
- **Transmission** (if applicable):
  - Zoonotic potential
    > **Search first:** CDC zoonotic diseases, WHO zoonoses, GIDEON
  - Cross-species susceptibility
    > **Search first:** NCBI Taxonomy, veterinary databases, PubMed

### 15. Model Organisms

- **Model Types**:
  - Model organism type (mammalian, invertebrate, cellular, in vitro)
    > **Search first:** Alliance of Genome Resources, model organism databases
  - Specific model systems (mouse, rat, zebrafish, Drosophila, C. elegans, yeast, cell lines, organoids, iPSCs)
    > **Search first:** MGI, RGD, ZFIN, FlyBase, WormBase, SGD, ATCC, Cellosaurus
  - Induced models (drug treatment, surgical intervention, environmental manipulation)
    > **Search first:** MGI, model organism databases, PubMed
- **Genetic Models**:
  - Types available (knockout, knock-in, transgenic, conditional, humanized)
    > **Search first:** MGI, IMPC, KOMP, EuMMCR, IMSR
- **Model Characteristics**:
  - Phenotype recapitulation (how well model reproduces human disease features)
    > **Search first:** Model organism databases, comparative studies, PubMed
  - Model limitations (aspects of human disease not captured)
    > **Search first:** Model organism databases, PubMed, review articles
- **Applications**:
  - Research applications (what aspects of disease can be studied)
    > **Search first:** Model organism databases, PubMed
- **Resources**:
  - Model databases
    > **Search first:** MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, MMRRC

---

## Citation Requirements

- Cite primary literature (PMID preferred) for all mechanistic and clinical claims
- Prioritize recent reviews and landmark papers
- Include direct quotes from abstracts where possible to support key statements
- Distinguish evidence source types: human clinical, model organism, in vitro, computational

## Output Format

Structure your response as a comprehensive narrative organized by the sections above.
For each section, provide:
- Factual content with specific details (numbers, percentages, gene names, variant nomenclature)
- Ontology term suggestions (HPO, GO, CL, UBERON, CHEBI, NCIT, MONDO) where applicable
- Evidence citations with PMIDs
- Direct quotes from abstracts to support key claims
- Clear indication when information is not available or not applicable for this disease

This report will be used to populate a disease knowledge base entry with:
- Pathophysiology descriptions with causal chains
- Gene/protein annotations (HGNC, GO terms)
- Phenotype associations (HP terms) with frequencies
- Cell type involvement (CL terms)
- Anatomical locations (UBERON terms)
- Chemical entities (CHEBI terms)
- Treatment annotations (NCIT terms)
- Evidence items with PMIDs and exact abstract quotes
- Epidemiology, prognosis, diagnostic, and prevention information
- Animal model descriptions with phenotype recapitulation details

**Provider:** claude_code
**Generated:** 2026-12-02T20:44:23.952433

1. https://www.ebi.ac.uk/ols4/api/search?q=<label
2. https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?short_form=MONDO_0005654
3. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1038/s41572-020-0171-3%22&resultType=core&format=json
4. http://id.who.int/icd/entity/17842540`
5. https://icdlist.com/icd-10/B77
6. https://www.aapc.com/codes/icd-10-codes/B77
7. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2850184/
8. https://www.cdc.gov/dpdx/ascariasis/index.html
9. https://www.who.int/news-room/fact-sheets/detail/soil-transmitted-helminth-infections
10. https://www.msdmanuals.com/professional/multimedia/image/ascaris-lumbricoides-life-cycle
11. https://www.canada.ca/en/public-health/services/laboratory-biosafety-biosecurity/pathogen-safety-data-sheets-risk-assessment/ascaris-pathogen-safety-data-sheet.html
12. https://sitios.iingen.unam.mx/HEAD/aboutHelminths.html
13. https://researchonline.jcu.edu.au/83225/1/kines-et-al-2021-inactivating-effects-of-common-laboratory-disinfectants-fixatives-and-temperatures-on-the-eggs-of-soil.pdf
14. https://pmc.ncbi.nlm.nih.gov/articles/PMC122804
15. https://dx.doi.org/10.1371/journal.pntd.0001047
16. https://pmc.ncbi.nlm.nih.gov/articles/PMC3082514
17. https://link.springer.com/article/10.1007/BF00181840
18. https://pmc.ncbi.nlm.nih.gov/articles/PMC5043414
19. https://link.springer.com/article/10.1007/s13244-015-0428-7
20. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3965411/
21. https://pmc.ncbi.nlm.nih.gov/articles/PMC10241531
22. https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2026.1788681/full
23. https://www.merckmanuals.com/professional/pulmonary-disorders/interstitial-lung-diseases/l%C3%B6ffler-syndrome
24. https://scilit.com/publications/81f4875e1d00e3908be2c7bc6a290764
25. https://wikidoc.org/index.php/Ascariasis_natural_history
26. https://pmc.ncbi.nlm.nih.gov/articles/PMC3409899
27. https://link.springer.com/doi/10.1007/s00383-009-2486-8
28. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2702965/
29. https://redi.cedia.edu.ec/document/263792
30. https://pmc.ncbi.nlm.nih.gov/articles/PMC4139537
31. https://www.doi.org/10.1038/nature10553
32. https://www.genomeweb.com/node/256141
33. https://elifesciences.org/articles/61562
34. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7647404/
35. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6797262/
36. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12266506/
37. https://pmc.ncbi.nlm.nih.gov/articles/PMC8496844
38. https://pmc.ncbi.nlm.nih.gov/articles/PMC9143322
39. https://pmc.ncbi.nlm.nih.gov/articles/PMC10258144
40. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9374697/
41. https://theses.gla.ac.uk/75608/1/13833412.pdf
42. https://www.chem.gla.ac.uk/staff/alanc/Xia-etal2000.pdf
43. https://pmc.ncbi.nlm.nih.gov/articles/PMC3079579
44. https://www.thermofisher.com/phadia/us/en/resources/allergen-encyclopedia/p1.html
45. https://rest.uniprot.org/taxonomy/search?query=%22Ascaris%20lumbricoides%22&format=json
46. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11116563/
47. https://www.merckvetmanual.com/en-ca/digestive-system/gastrointestinal-parasites-of-pigs/ascaris-suum-in-pigs
48. https://vetmed.iastate.edu/node/7705
49. https://cambridge.org/core/journals/parasitology/article/genetic-influence-on-the-kinetics-and-associated-pathology-of-the-early-stage-intestinalhepatic-migration-of-ascaris-suum-in-mice/30D7980D47180F2E0F5100A4CD430FFB
50. https://pmc.ncbi.nlm.nih.gov/articles/pmid/38942904
51. https://www.cambridge.org/core/journals/parasitology/article/contributions-of-ascariasis-to-poor-nutritional-status-in-children-from-chiriqui-province-republic-of-panama/211D7EFC235D690DE65339DD6F135E5F
52. https://bmcpediatr.biomedcentral.com/track/pdf/10.1186/s12887-018-0984-3
53. https://pmc.ncbi.nlm.nih.gov/articles/PMC3605247
54. https://www.mdpi.com/2076-0817/14/11/1114
55. https://researchonline.lshtm.ac.uk/1229391
56. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11460046/
57. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7202662/
58. https://edoc.unibas.ch/91175/1/20221208104320_6391b1b8e4e09.pdf
59. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4729172/
60. https://pmc.ncbi.nlm.nih.gov/articles/5703569
61. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5445470/
62. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11835329/
63. https://pubmed.ncbi.nlm.nih.gov/41777021/
64. https://core.ac.uk/download/326711674.pdf
65. https://www.wikipedia.org/wiki/Ascariasis
66. https://pmc.ncbi.nlm.nih.gov/articles/PMC6737502
67. https://www.cochrane.org/evidence/CD000371_deworming-school-children-low-and-middle-income-countries
68. https://pmc.ncbi.nlm.nih.gov/articles/PMC7156140
69. https://cochranelibrary.com/es/cdsr/doi/10.1002/14651858.CD010599.pub2
70. https://www.cochrane.org/evidence/CD010599_comparing-effect-medications-treating-ascaris-infection
71. https://pmc.ncbi.nlm.nih.gov/articles/PMC5611648
72. https://pubmed.ncbi.nlm.nih.gov/34856181/
73. https://pubmed.ncbi.nlm.nih.gov/39805305/
74. https://clinicaltrials.gov/study/NCT03527732
75. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5529013/
76. https://pmc.ncbi.nlm.nih.gov/articles/PMC187325
77. https://pmc.ncbi.nlm.nih.gov/articles/PMC7017989
78. https://repositorio.ufmg.br/bitstream/1843/54592/2/ASCVac-1%2c%20a%20multi-peptide%20chimeric%20vaccine%2c%20protects%20mice%20against%20Ascaris%20suum%20infection.pdf
79. https://www.frontiersin.org/articles/10.3389/fimmu.2021.788185/full
80. https://www.eurekalert.org/news-releases/989453
81. https://www.unibas.ch/en/News-Events/News/Uni-Research/New-treatment-for-human-parasitic-worm-infections.html
82. https://www.swisstph.ch/fr/news-detail/news/new-study-confirms-efficacy-of-emodepside-against-parasitic-worm-infections
83. https://ctv.veeva.com/study/efficacy-and-safety-of-emodepside-in-participants-with-soil-transmitted-helminth-infections
84. https://www.frontiersin.org/journals/tropical-diseases/articles/10.3389/fitd.2023.1282725/pdf
85. https://pmc.ncbi.nlm.nih.gov/articles/5008633
86. https://www.who.int/data/gho/data/themes/topics/soil-transmitted-helminthiases
87. https://researchonline.lshtm.ac.uk/id/eprint/4677145/1/Ajjampur-etal-2025-Feasibility-of-interrupting-the-transmission.pdf
88. https://www.redalyc.org/pdf/3978/397841537019.pdf
89. https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2022.911561/pdf
90. https://www.ansc.purdue.edu/pork-archive/pubs/ParasitesSwine.htm
91. https://air.unimi.it/retrieve/e918198d-9cff-4339-9ec2-07f7ccdc5049/1-s2.0-S0167587725001382-main.pdf
92. https://www.cambridge.org/core/journals/parasitology/article/development-of-a-mouse-model-to-explore-resistance-and-susceptibility-to-early-ascaris-suum-infection/D207E45994D404C3F8499796EFFABA29
93. https://www.cambridge.org/core/journals/parasitology/article/abs/migration-of-ascaris-suum-larvae-and-the-associated-pulmonary-inflammatory-response-in-susceptible-c57bl6j-and-resistant-cbaca-mice/180303533380F24356C2C0FA073144CA
94. https://www.ebi.ac.uk/ols4/api/search
95. https://pubmed.ncbi.nlm.nih.gov/32467581/
96. https://www.doi.org/10.1038/S41572-020-0171-3
97. https://pubmed.ncbi.nlm.nih.gov/16679166/
98. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9673379/
99. https://link.springer.com/content/pdf/10.1186/s40249-022-01038-z.pdf
100. https://zendy.io/pdf-viewer/10.1086/524060
101. https://www.jci.org/references/scholar/25779/B42
102. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Genetic%20analysis%20of%20susceptibility%20to%20infection%20with%20Ascaris%20lumbricoides%22&resultType=core&format=json
103. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Ascaris%22%20AND%20TITLE%3A%22heritability%22&resultType=core&format=json
104. https://resolve.cambridge.org/core/journals/parasitology/article/abs/predisposition-to-ascariasis-patterns-mechanisms-and-implications/30A4F32A509626B4645B1AB3E961147F
105. https://www.gov.uk/research-for-development-outputs/water-sanitation-hygiene-and-soil-transmitted-helminth-infection-a-systematic-review-and-meta-analysis
106. https://pubmed.ncbi.nlm.nih.gov/18430913/
107. https://archive.lstmed.ac.uk/12426/1/Taylor-Robinson_et_al-2019-Cochrane_Database_of_Systematic_Reviews.pdf
108. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7673551/
109. https://sciencedaily.com/releases/2011/10/111026143725.htm
110. https://elifesciences.org/articles/61562.pdf
111. https://nottingham-repository.worktribe.com/preview/1016673/Lewis%20R%20et%20al%202007%20Parasitology%20134%201301%20A.suum%20histology.pdf
112. https://pmc.ncbi.nlm.nih.gov/articles/PMC9981566
113. https://pubmed.ncbi.nlm.nih.gov/11293175/
114. https://pubmed.ncbi.nlm.nih.gov/17568166/
115. https://pmc.ncbi.nlm.nih.gov/articles/PMC4602685
116. https://litfl.com/loeffler-syndrome/
117. https://www.pubmed.gov/16778161/
118. https://pmc.ncbi.nlm.nih.gov/articles/PMC6563446
119. https://pubmed.ncbi.nlm.nih.gov/12379682/
120. https://pubmed.ncbi.nlm.nih.gov/2335378/
121. https://resolve.cambridge.org/core/journals/parasitology/article/contribution-of-ascaris-lumbricoides-to-malnutrition-in-children/63C0FEACBD00C54D17654F54B445824E
122. https://pmc.ncbi.nlm.nih.gov/articles/PMC93329
123. https://www.msdvetmanual.com/digestive-system/gastrointestinal-parasites-of-pigs/ascaris-suum-ascarid-or-roundworm-in-pigs
124. https://www.ncbi.nlm.nih.gov/books/NBK430796/
125. https://rest.uniprot.org/taxonomy/search?query=%22Ascaris%20suum%22&format=json
126. https://gesund.bund.de/en/icd-code-suche/b77