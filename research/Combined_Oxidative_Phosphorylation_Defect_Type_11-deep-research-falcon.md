---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-12T09:03:08.354514'
end_time: '2026-12-12T09:11:50.591319'
duration_seconds: 522.24
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Oxidative Phosphorylation Defect Type 11
  mondo_id: MONDO:0013969
  category: Mendelian
  causal_genes: RMND1
  omim_id: OMIM:614922
  synonyms: COXPD11; RMND1 combined oxidative phosphorylation deficiency; combined
    oxidative phosphorylation deficiency caused by mutation in RMND1; combined oxidative
    phosphorylation deficiency type 11
provider_config:
  trajectory_id: 19f92f30-96c0-499c-b344-3a60eeff5c0c
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 19f92f30-96c0-499c-b344-3a60eeff5c0c
trajectory_id: 19f92f30-96c0-499c-b344-3a60eeff5c0c
answer_status: successful
citation_count: 47
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 1
  not_configured_terms:
  - OMIM:614922
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 3
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 2
artifacts:
- filename: artifact-00.md
  path: Combined_Oxidative_Phosphorylation_Defect_Type_11-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Combined_Oxidative_Phosphorylation_Defect_Type_11-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000022 Table 2, showing the frequency of clinical
    features associated with RMND1 mutation, has been extracted from page 3 of the
    document.'
- filename: image-2.png
  path: Combined_Oxidative_Phosphorylation_Defect_Type_11-deep-research-falcon_artifacts/image-2.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000045 I have extracted Table 2, which details
    the frequency of clinical features associated with RMND1 mutations (n=32), including
    the pe'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Oxidative Phosphorylation Defect Type 11
- **MONDO ID:** MONDO:0013969 (if available)
- **Causal gene(s):** RMND1
- **OMIM:** OMIM:614922
- **Synonyms:** COXPD11; RMND1 combined oxidative phosphorylation deficiency; combined oxidative phosphorylation deficiency caused by mutation in RMND1; combined oxidative phosphorylation deficiency type 11
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Oxidative Phosphorylation Defect Type 11** covering all of the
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


## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

# Combined oxidative phosphorylation defect type 11: disease-characteristics report

**Combined oxidative phosphorylation defect type 11 (COXPD11) is a Mendelian disorder caused by biallelic germline variants in the nuclear gene *RMND1*.** Its defining molecular lesion impairs mitochondrial protein synthesis and, consequently, several oxidative-phosphorylation complexes. Severe cases present in infancy with neurologic, auditory, renal, and sometimes cardiac disease; later-onset presentations can resemble Perrault syndrome, with hearing loss, ovarian insufficiency, and kidney disease. The disease identifier is MONDO:0013969 (combined oxidative phosphorylation defect type 11); the phenotype identifier supplied for this entry is OMIM:614922. These two identifiers should not be confused with identifiers for the *RMND1* gene itself or with other numbered COXPD disorders. (OpenTargets Search: combined oxidative phosphorylation deficiency 11-RMND1, bayrak2024rmnd1mutationcase pages 2-3, janer2012anrmnd1mutation pages 1-2, oziebło2020twonovelpathogenic pages 1-3)

**Scope and evidence standard.** This is an aggregated disease-level account of published patients, families, functional studies, and model organisms—not an individual electronic health record. The 2016 series analyzed **32 patients from 21 pedigrees**, including 14 newly described patients; its abstract’s reference to 32 previously published cases should not be interpreted as 46 independently analyzed patients. The 2024 synthesis reviewed **49 reported cases**, substantially overlapping earlier reports. Consequently, its percentages describe reported, evaluable cases, not population prevalence. Identifiers in the requested ontologies are given only when independently verified here; phenotype and anatomy labels without verified identifiers are left as plain-language annotation suggestions. (ng2016theclinicalbiochemical pages 1-1, ng2016theclinicalbiochemical pages 2-3, bayrak2024rmnd1mutationcase pages 3-4, OpenTargets Search: combined oxidative phosphorylation deficiency 11-RMND1)

## 1. Disease information

**Definition and names.** COXPD11, RMND1-related mitochondrial disease, RMND1-related combined oxidative phosphorylation deficiency, and RMND1-associated mitochondrial translation defect refer to this disease spectrum. “Perrault-like syndrome with renal involvement” describes one presentation, not a second established cause of the molecular defect. Verified disease CURIE: **MONDO:0013969 (combined oxidative phosphorylation defect type 11)**. The supplied OMIM disease number is **614922**. A disease-specific Orphanet number, ICD-10/ICD-11 code, and MeSH descriptor were not verified and should not be assigned by inference from generic mitochondrial-disease codes. (OpenTargets Search: combined oxidative phosphorylation deficiency 11-RMND1, bayrak2024rmnd1mutationcase pages 2-3, oziebło2020twonovelpathogenic pages 1-3, shayota2019characterizationofthe pages 1-2)

**Evidence types.** Clinical frequencies derive primarily from retrospective human case aggregation; causality of the mitochondrial-translation defect is supported by patient fibroblasts, *RMND1* knockdown, and rescue with wild-type *RMND1*. A subsequently developed knock-in mouse supplies independent **in vivo** evidence, but cannot establish human phenotype frequencies. (ng2016theclinicalbiochemical pages 2-3, bayrak2024rmnd1mutationcase pages 3-4, janer2012anrmnd1mutation pages 1-2, pesini2026rmnd1dysfunctioncauses pages 1-2)

## 2. Etiology, risks, protection, and gene–environment interactions

**Cause and inheritance.** Homozygous or compound-heterozygous pathogenic *RMND1* variants produce an autosomal-recessive mitochondrial translation disorder. Familial segregation, consanguineous pedigrees, altered patient-cell translation, knockdown phenocopy, and wild-type-cDNA rescue jointly support causality. Missense, splice-donor, nonsense, frameshift, and stop-loss/extension alleles have been reported; neither infection nor toxin exposure is an established initiating cause of COXPD11. A family history of affected siblings or two carrier parents increases recurrence risk, whereas one carrier allele alone is not established to cause COXPD11. (janer2012anrmnd1mutation pages 1-2, garciadiaz2012infantileencephaloneuromyopathyand pages 1-2, ng2016theclinicalbiochemical pages 4-5, oziebło2020twonovelpathogenic pages 3-5, bayrak2024rmnd1mutationcase pages 3-4)

**Population-associated alleles, not environmental causes.** The recurrent c.1349G>C, p.(*450Serext*32) allele was identified in South Asian families; a shared haplotype in consanguineous Pakistani families supports a founder effect. In the 2016 series, c.713A>G, p.(Asn238Ser) had been observed in ten families described as Caucasian. These observations describe ascertainment and variant distribution, **not** ethnicity-based diagnostic rules or an estimate of ethnic disease risk. In the 2024 review, consanguinity was reported in 21/43 families or cases with available information; the article reports 21/43, approximately 49%. (taylor2014useofwholeexome pages 4-6, ng2016theclinicalbiochemical pages 5-6, bayrak2024rmnd1mutationcase pages 3-4)

**Protection and interactions.** No validated protective *RMND1* allele, modifier locus, protective diet, or exposure shown to prevent genetically determined disease was established in the retrieved literature. Clinical severity varies even among individuals with the same allele, but specific genetic modifiers and causal gene–environment interactions have not been demonstrated. Illness, dehydration, and renal deterioration may complicate care; an association should not be relabeled as an established environmental cause or quantified interaction. (ng2016theclinicalbiochemical pages 6-7, komhoff2023hyporeninemichypoaldosteronismin pages 2-4, rioux2023theeverwider pages 4-6)

## 3. Phenotypes and their functional impact

The following table summarizes the **2024 literature review’s feature-specific evaluable denominators**. It incorporates previously published patients and should not be combined arithmetically with the 2016 series. The original review’s phenotype table was also examined as visual evidence. (bayrak2024rmnd1mutationcase pages 2-3, bayrak2024rmnd1mutationcase media c9484835, bayrak2024rmnd1mutationcase pages 3-4)

| Evidence type | Finding | Reported/evaluable | Frequency | Interpretation |
|---|---|---:|---:|---|
| Clinical phenotype | Sensorineural hearing loss | 39/42 | 93% | Most frequently reported phenotype |
| Clinical phenotype | Global developmental delay | 37/41 | 90% | Common but not universal, especially in milder adult disease |
| Clinical phenotype | Failure to thrive | 29/33 | 88% | Predominantly associated with early-onset disease |
| Laboratory abnormality | Elevated lactate | 36/43 | 84% | Supportive of mitochondrial dysfunction; not disease-specific |
| Organ involvement | Renal involvement | 39/48 | 81% | Includes chronic kidney disease, renal tubular acidosis, and structural abnormalities |
| Clinical phenotype | Hypotonia | 37/48 | 77% | Usually infantile and often accompanies motor delay |
| Clinical sign | Hypertension | 24/33 | 73% | Commonly associated with renal involvement |
| Organ involvement | Cardiac findings | 18/34 | 53% | Includes hypertrophy/cardiomyopathy and rhythm abnormalities |
| Clinical phenotype | Seizures | 20/44 | 46% | Less frequent than renal involvement or hearing loss |
| Outcome | Reported death | 23/49 | 46% | Crude literature-case mortality, not an actuarial survival rate |
| Ascertainment note | Denominators vary because features were not assessed or reported in every case | — | — | Percentages use feature-specific evaluable denominators and should not be interpreted as population prevalence |
| Cohort-overlap note | The 49-case review incorporates previously published cases, including individuals represented in the 2016 RMND1 cohort | — | — | These are overlapping literature syntheses, not independent cohorts; counts should not be combined (ng2016theclinicalbiochemical pages 1-1, bayrak2024rmnd1mutationcase pages 3-4) |


*Table: Core findings from the 49-case RMND1/COXPD11 literature review by Bayrak et al., published May 2024 (DOI: https://doi.org/10.1159/000538930). Variable denominators reflect incomplete or inconsistent ascertainment across historical reports (bayrak2024rmnd1mutationcase pages 2-3, bayrak2024rmnd1mutationcase media c9484835, bayrak2024rmnd1mutationcase pages 3-4).*

For comparison, the **2016, 32-patient** analysis reported hypotonia and developmental delay in **24/32 each (75%)**, sensorineural hearing loss in **23/32 (72%)**, renal involvement in **21/32 (66%)**, seizures in **14/32 (44%)**, and microcephaly in **13/32 (41%)**. Its original frequency table was separately inspected; differences between syntheses reflect different cases, follow-up, and missing-data denominators rather than a documented change in biological incidence. (ng2016theclinicalbiochemical pages 2-3, ng2016theclinicalbiochemical media 97b5f182)

**Clinical annotation suggestions, by phenotype type and course:**

- **Auditory sign/disability:** Congenital or early-childhood bilateral sensorineural hearing loss is often severe and may progress. It limits speech acquisition and communication; hearing aids or cochlear implants have improved communication in reported patients. Bilaterality is common, but a 2023 adult report documents initially slightly asymmetric loss that later became symmetric. Suggested annotation: sensorineural hearing impairment, with onset and laterality recorded per patient. (ng2016theclinicalbiochemical pages 6-7, oziebło2020twonovelpathogenic pages 1-3, rioux2023theeverwider pages 2-4)
- **Neurologic signs and developmental manifestations:** Central hypotonia, motor and global developmental delay, variable intellectual impairment, microcephaly, seizures, and subsequent spasticity can require feeding, mobility, educational, and seizure-related support. Five patients initially hypotonic later developed peripheral hypertonia/spasticity in the 2016 report. Severe early encephalopathy and relatively preserved adult cognition occur within the same gene-associated spectrum; developmental delay must not be assumed in every adult case. Suggested annotations: hypotonia, global developmental delay, seizure, spasticity, microcephaly, and white-matter abnormality when actually documented. (ng2016theclinicalbiochemical pages 6-7, ng2016theclinicalbiochemical pages 2-3, oziebło2020twonovelpathogenic pages 1-3)
- **Renal signs, laboratory abnormalities, and disability:** Kidney disease includes progressive chronic kidney disease, sometimes dysplastic/hypoplastic or cystic kidneys, hypertension, and hyponatremia, hyperkalemia, and metabolic acidosis. In the 2016 cohort, **17** had chronic kidney disease, **15** hypertension, **13** persistent hyponatremia plus hyperkalemia, and **8** dysplastic/hypoplastic kidneys; **12** progressed to end-stage renal failure. This can impose lifelong electrolyte monitoring, dialysis, or transplantation. Suggested annotations: chronic kidney disease, renal dysplasia, hypertension, hyponatremia, hyperkalemia, and metabolic acidosis. (ng2016theclinicalbiochemical pages 1-2, ng2016theclinicalbiochemical pages 2-3, ng2016theclinicalbiochemical pages 5-6)
- **Other clinical and laboratory findings:** Failure to thrive and feeding difficulty, elevated blood lactate, cardiomyopathy or rhythm disturbance, and, in surviving females, ovarian insufficiency have been described. Nine of the 2016 patients homozygous for c.1349G>C were evaluated for the cardiac finding reported there; **7/9** had clinically significant bradycardia/heart block and **2** required emergency pacing. Among two adult sisters with a milder presentation, hearing loss, ovarian dysfunction, and stage G3 chronic kidney disease occurred without neurologic or intellectual impairment. Suggested annotations: failure to thrive, elevated blood lactate, cardiomyopathy, bradycardia, and primary ovarian insufficiency when applicable. (ng2016theclinicalbiochemical pages 2-3, oziebło2020twonovelpathogenic pages 1-3, oziebło2020twonovelpathogenic pages 3-5)

No disease-specific EQ-5D, SF-36, or comparable quantitative quality-of-life series was verified. Clinical-function statements above are consequences evident in individual reports, **not** measured cohort-average quality-of-life effects. (ng2016theclinicalbiochemical pages 6-7, oziebło2020twonovelpathogenic pages 1-3)

## 4. Genetics and molecular information

**Gene and variant classes.** *RMND1* encodes a nuclear-encoded, mitochondrial inner-membrane-associated protein involved in expression of mitochondrial DNA-encoded respiratory-chain components. The 2016 report identified six newly reported variants: **c.533C>A, p.(Thr178Lys); c.565C>T, p.(Gln189*); c.631G>A, p.(Val211Met); c.1303C>T, p.(Leu435Phe); c.830+1G>A; and c.1317+1G>T**. Other studied alleles include homozygous missense **c.1250G>A, p.(Arg417Gln)**; splice-donor **c.504+1G>A**; recurrent **c.713A>G, p.(Asn238Ser)**; and stop-loss **c.1349G>C, p.(*450Serext*32)**. HGVS protein descriptions of the stop extension differ between published passages; laboratories should normalize them against a specified transcript before database entry. A genomic coordinate, HGNC CURIE, and comprehensive current ClinVar classification were not independently verified here. (ng2016theclinicalbiochemical pages 1-1, ng2016theclinicalbiochemical pages 4-5, janer2012anrmnd1mutation pages 1-2, garciadiaz2012infantileencephaloneuromyopathyand pages 1-2, bayrak2024rmnd1mutationcase pages 3-4)

**Classification and population frequency.** Two adult sisters were compound heterozygous for **c.583G>A, p.(Gly195Arg)** and **c.818A>C, p.(Tyr273Ser)**, classified **likely pathogenic by the investigators** using segregation, rarity, and computational evidence; those observations do not imply that every database submission has the same classification. A 2024 dual-diagnosis report classified homozygous c.713A>G as likely pathogenic and noted conflicting ClinVar submissions at that time. A separate 2023 adult report stated a **maximum general-population allele frequency of 0.04%** for c.713A>G; this is an author-reported database observation, not a COXPD11 prevalence or carrier-frequency estimate. Contemporary allele-specific gnomAD frequencies for all variants were not verified. (oziebło2020twonovelpathogenic pages 3-5, du2024rmnd1andpln pages 2-4, rioux2023theeverwider pages 4-6)

**Mechanistic interpretation and alternatives.** Functional evidence supports reduced *RMND1* activity/mitochondrial translation rather than an established gain-of-function or dominant-negative mechanism. In c.504+1G>A cells, aberrant splice products and residual wild-type transcript were demonstrated. The pathogenic variants described here are inherited **germline** alleles; a somatic-mutation disease mechanism has not been established. No proven COXPD11 modifier gene, disease-specific epigenetic signature, recurrent pathogenic chromosomal rearrangement, or repeat-expansion mechanism was found. Importantly, in a patient with both homozygous *RMND1* c.713A>G and a de novo pathogenic *PLN* frameshift, the authors attributed the **Perrault-like features to *RMND1* and cardiomyopathy to *PLN***: *PLN* is a second diagnosis, not an established *RMND1* severity modifier. (garciadiaz2012infantileencephaloneuromyopathyand pages 1-2, janer2012anrmnd1mutation pages 4-6, du2024rmnd1andpln pages 1-2, du2024rmnd1andpln pages 2-4)

## 5. Environmental, lifestyle, and infectious information

No causative infectious agent, occupational exposure, radiation exposure, smoking or alcohol exposure, or protective lifestyle intervention specific to this recessive disease was demonstrated. The diagnosis should remain genetically defined even if environmental insults alter general clinical stability. Some brain-imaging abnormalities can mimic congenital cytomegalovirus infection; that resemblance does **not** make cytomegalovirus a cause of *RMND1*-related COXPD11. Infection testing may therefore be useful in the differential diagnosis, not as confirmation of this genetic disorder. (ng2016theclinicalbiochemical pages 6-7, shayota2019characterizationofthe pages 2-4)

## 6. Mechanism and pathophysiology

**Ordered causal chain—demonstrated steps distinguished from inference:**

1. **Biallelic pathogenic *RMND1* alleles lead to** impaired functional RMND1 protein or complex formation at the mitochondrion; splice-disruption, deficient protein/complex abundance, and patient-cell rescue demonstrate this for studied alleles. (janer2012anrmnd1mutation pages 1-2, garciadiaz2012infantileencephaloneuromyopathyand pages 1-2, janer2015rmnd1deficiencyassociated pages 4-6)
2. **Impaired RMND1 function leads to** reduced synthesis of mitochondrially encoded polypeptides. Patient-cell assays, knockdown phenocopy, and wild-type-cDNA rescue support this causal link. **Branch—proposed, not conclusively demonstrated:** loss of RMND1-dependent positioning or stabilization of mitoribosomes adjacent to mitochondrial RNA-processing granules may lead to inefficient translation. (janer2012anrmnd1mutation pages 1-2, janer2015rmnd1deficiencyassociated pages 1-2, janer2012anrmnd1mutation pages 4-6)
3. **Reduced mitochondrial translation leads to** defective accumulation or assembly of respiratory-chain complexes containing mtDNA-encoded subunits, particularly complexes I, III, IV, and V, and consequently results in combined respiratory-chain dysfunction. Complex II, whose subunits are nuclear encoded, can serve as a useful comparator; biochemical patterns vary by sampled tissue. (janer2012anrmnd1mutation pages 1-2, garciadiaz2012infantileencephaloneuromyopathyand pages 1-2, ng2016theclinicalbiochemical pages 4-5, janer2015rmnd1deficiencyassociated pages 4-6)
4. **Combined respiratory-chain dysfunction results in** impaired aerobic energy metabolism and often elevated lactate; reduced energy availability **is inferred to contribute to** injury in metabolically demanding kidney, auditory, neural, muscle, and cardiac tissues. The precise cell-to-cell explanation for tissue selectivity has **not** been established. (ng2016theclinicalbiochemical pages 1-2, shayota2019characterizationofthe pages 1-2, pesini2026rmnd1dysfunctioncauses pages 2-3)
5. **Renal-tissue disease branches into** progressive tubulointerstitial injury and kidney failure **and**, in a studied three-patient series, low renin **leads to** low aldosterone, which **leads to** sodium loss/hyponatremia, reduced potassium and acid excretion, hyperkalemia, and acidosis. The cellular cause of suppressed renin release remains **unknown**; the low-renin pathway should not be asserted for every patient without testing. (komhoff2023hyporeninemichypoaldosteronismin pages 1-2, komhoff2023hyporeninemichypoaldosteronismin pages 2-4, komhoff2023hyporeninemichypoaldosteronismin pages 4-5, shayota2019characterizationofthe pages 1-2)
6. **Tissue dysfunction results in** the observed encephalopathy/developmental impairment, sensorineural deafness, nephropathy, and variably myopathy, heart disease, or ovarian insufficiency. The branch leading specifically from a given *RMND1* allele to each phenotype remains incompletely established. (ng2016theclinicalbiochemical pages 2-3, oziebło2020twonovelpathogenic pages 1-3, pesini2026rmnd1dysfunctioncauses pages 2-3)

**Cellular and biochemical detail.** RMND1 forms an approximately **240-kDa** complex in experimental cells. One patient’s p.(Arg417Gln) allele impaired complex assembly despite preserved steady-state RMND1 abundance. In a separate study, RMND1 was observed in mitochondrial foci adjacent to RNA granules; the proposed ribosome-anchoring function is an interpretation of localization and translation assays, **not** proof of a specific direct physical tether. The 2026 knock-in mouse study found altered mitoribosomal protein abundance but **no gross redistribution of small-subunit, large-subunit, or intact 55S mitoribosomes** on sucrose gradients. This refines, rather than negates, the established translation defect. A necessary Wnt, MAPK, mTOR, PI3K–AKT, autoimmune, or DNA-methylation cascade has not been established for COXPD11. (janer2012anrmnd1mutation pages 1-2, janer2015rmnd1deficiencyassociated pages 1-2, pesini2026rmnd1dysfunctioncauses pages 1-2)

**Molecular profiling: evidence and boundaries.** A single-family plasma LC–MS metabolomics study found altered metabolites, including elevated ceramide, in a proband homozygous for c.631G>A, p.(Val211Met); its proposed ceramide-to-kidney-necrosis mechanism is **hypothesis-generating**, not a validated COXPD11 biomarker or proof of apoptosis in kidney cells. In the newer mouse model, heart proteomics showed metabolic remodeling and changes in mitoribosomal proteins; elevated GDF15 and reduced IGF1 were associated with impaired growth, but their causal relationship was not established. No disease-specific single-cell atlas, spatial transcriptomic mechanism, validated lipidomic classifier, or treatment-directed functional-genomics screen was established by the retrieved evidence. Suggested process/cell-type annotation labels, **without unverified CURIEs**, are mitochondrial translation, respiratory-chain-complex assembly, renal tubular epithelial cell, auditory sensory cell, neuron, skeletal-muscle cell, and cardiac-muscle cell; the last four are anatomical/physiologic candidates, not all experimentally proven primary cell targets. (gaboon2020exomesequencingand pages 1-2, gaboon2020exomesequencingand pages 3-4, pesini2026rmnd1dysfunctioncauses pages 1-2, pesini2026rmnd1dysfunctioncauses pages 12-13)

## 7. Anatomical structures affected

**Organs and systems.** Primary documented involvement is **kidney, auditory system, brain/nervous system, and skeletal muscle**; cardiac and female gonadal involvement are variable. Kidney biopsy can show tubular atrophy, interstitial fibrosis/inflammation, and morphologically abnormal mitochondria in tubular epithelial cells. A reported autopsy additionally found abnormal mitochondria in podocytes and distal tubules. Brain MRI may show white-matter abnormalities or temporal-lobe cysts, whereas some affected individuals have normal MRI. Disease is generally multisystemic; no fixed organ lateralization applies, although imaging lesions and initially asymmetric hearing loss have been reported in individual patients. (shayota2019characterizationofthe pages 1-2, shayota2019characterizationofthe pages 2-4, komhoff2023hyporeninemichypoaldosteronismin pages 1-2, ng2016theclinicalbiochemical pages 1-2, rioux2023theeverwider pages 2-4)

**Subcellular site.** The experimentally supported location is the mitochondrion, particularly an inner-membrane-associated RMND1 complex adjacent to matrix-side translation/RNA-processing machinery. Suggested anatomical/cellular labels for future verified-ontology mapping are kidney, renal tubule, inner ear, brain white matter, skeletal muscle, myocardium, ovarian tissue, mitochondrial inner membrane, and mitochondrial ribosome. UBERON, CL, and GO cellular-component CURIEs were not independently looked up and are intentionally not guessed. (janer2012anrmnd1mutation pages 1-2, janer2015rmnd1deficiencyassociated pages 1-2, shayota2019characterizationofthe pages 2-4)

## 8. Temporal development and natural history

**Onset.** In the 2016 patient analysis, **median onset was 29 days**, with a range from birth to **1.5 years** among the analyzed patients. In the 49-case 2024 synthesis, onset was neonatal in **19/49**, age 1–12 months in **21/49**, and after 1 year in **9/49**. These categories describe reported clinical onset, not age at genetic diagnosis. (ng2016theclinicalbiochemical pages 5-5, bayrak2024rmnd1mutationcase pages 3-4)

**Course.** Severe neonatal disease may progress rapidly to refractory seizures, respiratory failure, multisystem disease, and early death. Kidney-predominant disease can progress over years to dialysis or transplantation, while some hearing-loss/ovarian/kidney phenotypes develop slowly over decades. A woman diagnosed at **61** was still active in daily life; her hearing impairment began in childhood and renal function declined over more than 40 years. Thus, neither inevitable infant death nor a uniform adult course is justified. There is no validated disease-specific staging system, recognized relapsing–remitting pattern, established spontaneous remission, or quantified critical therapeutic window. Early recognition of treatable electrolyte disturbance and progressive kidney disease is clinically important. (janer2012anrmnd1mutation pages 1-2, shayota2019characterizationofthe pages 1-2, rioux2023theeverwider pages 2-4, rioux2023theeverwider pages 4-6, komhoff2023hyporeninemichypoaldosteronismin pages 1-2)

## 9. Inheritance and population characteristics

**Autosomal recessive** inheritance is established by affected siblings, homozygous variants in consanguineous families, and variants in trans in unrelated carrier parents. For two confirmed heterozygous carrier parents, the Mendelian risk for a child to inherit both familial disease alleles is **25% per pregnancy**, subject to accurate molecular interpretation. Clinical expressivity is markedly variable; numerical penetrance, genotype-specific carrier frequency, population incidence or prevalence per 100,000, and anticipation have **not** been established for COXPD11. No demonstrated disease-specific germline mosaicism frequency is available. (garciadiaz2012infantileencephaloneuromyopathyand pages 1-2, oziebło2020twonovelpathogenic pages 1-3, du2024rmnd1andpln pages 2-4, rioux2023theeverwider pages 4-6)

The 2016 cohort recorded **12 males and 20 females**; the 2024 review recorded **15 males, 31 females, and three of unknown sex**. These small, differently ascertained series do **not** establish a true sex ratio or sex-specific incidence, especially because ovarian dysfunction is recognizable only in surviving females. Disease has been described in diverse families; there is no verified endemic region. Founder evidence for c.1349G>C should not be extrapolated to all *RMND1* alleles. (ng2016theclinicalbiochemical pages 2-3, bayrak2024rmnd1mutationcase pages 3-4, taylor2014useofwholeexome pages 4-6)

## 10. Diagnostics and differential diagnosis

**Clinical assessment.** Suspect *RMND1* disease when early sensorineural deafness co-occurs with kidney dysfunction, hypotonia/developmental findings, or unexplained lactate elevation; also consider it in adults with hearing loss plus ovarian insufficiency and CKD. Evaluate serum electrolytes, bicarbonate, creatinine/eGFR, blood pressure, blood lactate, urinalysis, and hearing. In hyponatremia–hyperkalemia–acidosis, **measure age-appropriate renin and aldosterone before assuming aldosterone resistance**: three studied patients had low values and responded biochemically to mineralocorticoid therapy. Additional assessments guided by presentation include renal ultrasonography, brain MRI, ECG/echocardiography, audiometry/auditory brainstem response, and ovarian hormone assessment in affected females. These tests establish organ involvement but are not singly diagnostic. (ng2016theclinicalbiochemical pages 1-1, komhoff2023hyporeninemichypoaldosteronismin pages 1-2, komhoff2023hyporeninemichypoaldosteronismin pages 2-4, oziebło2020twonovelpathogenic pages 1-3, du2024rmnd1andpln pages 1-2)

**Molecular confirmation.** Identify **two pathogenic or likely pathogenic *RMND1* alleles in trans**, using a mitochondrial-disease, hearing-loss/Perrault, or renal-disease gene panel; whole-exome sequencing or genome sequencing is appropriate when the presentation is broad or the first panel is unrevealing. Confirm candidate variants, phase them by parental testing where possible, and assess transcript effects or patient-cell function for uncertain findings. A 2023 adult was diagnosed using a **225-gene renal panel**; a 2020 study used a **237-gene hearing-loss panel**; early seminal cases used exome sequencing and functional rescue. Sequencing mitochondrial DNA can aid the broader differential but **cannot substitute for testing the nuclear *RMND1* gene**. Conventional karyotyping, FISH, routine chromosomal microarray, repeat-expansion testing, and liquid biopsy are not established first-line tests for a suspected sequence-level *RMND1* disorder; genome-wide testing may be considered for unresolved cases rather than assumed to be disease-specific. (rioux2023theeverwider pages 2-4, oziebło2020twonovelpathogenic pages 1-3, oziebło2020twonovelpathogenic pages 3-5, janer2012anrmnd1mutation pages 1-2, du2024rmnd1andpln pages 2-4)

**Functional/pathology evidence.** Muscle respiratory-chain assays can show multiple complex deficiencies and cytochrome-c-oxidase-deficient fibers. Among **17** muscle samples in the 2016 series, **7** had complex I/III/IV deficiencies, **5** complex I/IV deficiencies, and **5** isolated complex IV deficiency. In contrast, fibroblast respiratory-chain activity can be normal, so a normal skin-cell assay does **not** exclude *RMND1* disease. Renal biopsy, when clinically justified, may show tubulointerstitial injury and abnormal mitochondrial morphology. Fibroblast translation studies, immunoblotting, and complex assembly assays can resolve uncertain genotypes but are specialized, not universal diagnostic requirements. (ng2016theclinicalbiochemical pages 4-5, ng2016theclinicalbiochemical pages 6-7, shayota2019characterizationofthe pages 1-2, janer2015rmnd1deficiencyassociated pages 4-6)

**Differential diagnosis and screening.** Differentiate other genetic causes of mitochondrial translation defects and combined OXPHOS deficiency; renal disease with deafness from other causes; and congenital cytomegalovirus when imaging resembles infection. Type 4 renal tubular acidosis and cystic/hypoplastic kidneys can be useful clues, not formal pathognomonic criteria. No verified universal newborn-screening assay or disease-specific diagnostic score was identified. Newborn hearing screening may reveal the earliest manifestation; molecular cascade testing is appropriate after a familial genotype is established. (ng2016theclinicalbiochemical pages 6-7, shayota2019characterizationofthe pages 2-4, ng2016theclinicalbiochemical pages 2-3)

## 11. Outcome and prognosis

**Survival is heterogeneous.** Among 32 patients evaluated in 2016, **20 deaths** were reported, **nine before age one year**. Median survival was **6 years with renal involvement versus 8 months without renal involvement** (*p*=0.009). This is an observational association—not proof that kidney disease protects a patient—and may reflect different underlying phenotypic severity or case selection. The 2024 literature review reported **23/49 deaths (46%)**, a crude proportion rather than an actuarial five- or ten-year mortality estimate. The woman diagnosed at 61 establishes that prolonged survival is possible. No reliable population life expectancy, disease-specific annual mortality rate, or validated prognostic biomarker was identified. (ng2016theclinicalbiochemical pages 5-5, ng2016theclinicalbiochemical pages 6-7, bayrak2024rmnd1mutationcase pages 3-4, rioux2023theeverwider pages 4-6)

**Genotype and organ involvement.** In the 2024 review, **5/25** individuals carrying c.713A>G died versus **18/24** without that allele (*p*<0.001), while **9/11** individuals homozygous for c.1349G>C died versus **14/38** others (*p*=0.008). Cardiac involvement was associated with higher reported mortality (**11/18 vs 4/16**, *p*=0.034). These small, overlapping, retrospective and potentially confounded groups should **not** be used as individual risk predictions; the same c.713A>G allele occurred in a comparatively active 61-year-old and in severe pediatric disease. Kidney failure, developmental disability, hearing impairment, and cardiomyopathy are major potential sources of morbidity. No disease-specific validated patient-reported quality-of-life instrument or prospective prognostic model was found. (bayrak2024rmnd1mutationcase pages 4-5, rioux2023theeverwider pages 4-6, shayota2019characterizationofthe pages 1-2)

## 12. Treatment and real-world implementation

**No established disease-correcting *RMND1* treatment** emerged from the retrieved clinical evidence; present care is multidisciplinary and organ-directed. No RMND1-specific interventional NCT identifier was retrieved in searches of the available trial records. Suggested intervention concepts below are descriptive **labels only**—NCIT CURIEs were not independently verified. (bayrak2024rmnd1mutationcase pages 2-3, shayota2019characterizationofthe pages 1-2, komhoff2023hyporeninemichypoaldosteronismin pages 1-2)

1. **Electrolyte replacement/mineralocorticoid therapy:** In the three-patient report of low-renin/low-aldosterone disease, sodium supplementation, bicarbonate, and **fludrocortisone** were used according to clinical chemistry. In one patient, adding fludrocortisone changed potassium from **6.6 to 4.4 mEq/L** and bicarbonate from **15.3 to 24.2 mEq/L** after sodium supplementation alone; another achieved normokalemia with bicarbonate plus fludrocortisone. This is a small observational series, not a controlled efficacy estimate, and kidney function still declined. Suggested intervention labels: mineralocorticoid replacement and management of metabolic acidosis. (komhoff2023hyporeninemichypoaldosteronismin pages 2-4, komhoff2023hyporeninemichypoaldosteronismin pages 1-2)
2. **Renal replacement and kidney transplantation:** Dialysis and transplantation are used for end-stage kidney disease. Four transplant recipients in the 2016 cohort reportedly remained well without major progression of existing neurologic deficits at follow-up. A systematic review published online in **November 2025** found **10 RMND1 transplant recipients**; **9/10** had death-censored graft survival and **9/10** patient survival over reported follow-up. All ten carried c.713A>G in homozygous or compound-heterozygous form, restricting generalization to other genotypes. One patient had T-cell-mediated rejection, and a separately reported transplant was lost to renal-artery thrombosis. Transplantation replaces kidney function, **not** the systemic genetic defect; cardiac and neurologic status require individual assessment. Suggested intervention labels: dialysis and kidney transplantation. (ng2016theclinicalbiochemical pages 5-6, wong2026kidneytransplantationin pages 5-7, wong2026kidneytransplantationin pages 1-2, komhoff2023hyporeninemichypoaldosteronismin pages 1-2, garciadiaz2012infantileencephaloneuromyopathyand pages 1-2)
3. **Audiologic, neurologic, cardiac, and endocrine support:** Hearing aids/cochlear implants, developmental and communication therapies, nutritional support, antiseizure treatment when indicated, and monitoring/management of cardiomyopathy or heart block are applied to manifestations. Two adult sisters received hormone replacement for ovarian insufficiency and antihypertensive therapy for kidney-related hypertension. The severe c.1349G>C-associated bradycardia cases included emergency cardiac pacing. Suggested intervention labels: cochlear implantation, hearing rehabilitation, rehabilitation therapy, hormone replacement, and cardiac pacing. Device or drug response rates have **not** been established for COXPD11. (ng2016theclinicalbiochemical pages 6-7, oziebło2020twonovelpathogenic pages 1-3, ng2016theclinicalbiochemical pages 2-3)
4. **Supplements and experimental strategies:** One 2024 infant received thiamine, biotin, and carnitine, but the report supplies no controlled evidence that this combination corrects *RMND1* disease. Patient-cell wild-type-*RMND1* expression is a **laboratory rescue experiment**, not clinical gene therapy. No validated *RMND1*-specific gene editing, antisense/RNA therapy, cell therapy, immune therapy, pharmacogenomic prescribing rule, or targeted drug was established in the retrieved human reports. Suggested intervention labels: nutritional supplementation and experimental gene replacement, **explicitly not** established disease treatments. (bayrak2024rmnd1mutationcase pages 1-2, janer2012anrmnd1mutation pages 1-2, janer2015rmnd1deficiencyassociated pages 4-6)

## 13. Prevention and genetic counseling

**Primary prevention is reproductive, not exposure avoidance.** Once familial pathogenic alleles are verified and phased, counseling can offer carrier testing of relatives and discuss prenatal or preimplantation genetic testing according to family preferences and local clinical practice. No vaccine or avoidance of a particular infection or environmental exposure prevents the inherited molecular condition. **Secondary prevention** consists of early recognition in at-risk relatives or newborns, hearing assessment, genetic testing when indicated, and surveillance for renal/electrolyte, cardiac, developmental, and endocrine complications. **Tertiary prevention** addresses progressive kidney failure, hypertensive complications, severe hyperkalemia/acidosis, and impaired communication or mobility. These are practice implications of the described case series, not outcomes of an RMND1-specific prevention trial. (garciadiaz2012infantileencephaloneuromyopathyand pages 1-2, oziebło2020twonovelpathogenic pages 1-3, komhoff2023hyporeninemichypoaldosteronismin pages 1-2, ng2016theclinicalbiochemical pages 6-7, shayota2019characterizationofthe pages 1-2)

## 14. Other species and naturally occurring disease

*RMND1* is evolutionarily conserved: early experiments localized the corresponding protein in both mammalian and yeast systems. However, conservation or a yeast phenotype is **not** evidence that a companion animal naturally develops human-equivalent COXPD11. No independently verified natural veterinary case, susceptible breed, zoonotic transmission, VBO identifier, or other-species disease incidence was found. Human disease is noninfectious and has **no zoonotic transmission mechanism**. Species and ortholog numerical CURIEs should be added only after verification in the relevant taxonomy/gene records. (garciadiaz2012infantileencephaloneuromyopathyand pages 1-2, janer2012anrmnd1mutation pages 1-2)

## 15. Model organisms and research applications

**Human cellular models.** Patient-derived fibroblasts reproduce impaired mitochondrial translation or respiratory-complex assembly for some variants; *RMND1* RNAi/shRNA depletion recreates relevant biochemical defects, whereas expressing wild-type *RMND1* restores translation and/or OXPHOS measures. They provide strong evidence of gene–defect causality but do **not** reproduce every organ phenotype, and normal fibroblast respiratory activity can occur despite muscle disease. Applications include variant functional interpretation and mechanism discovery, not estimation of patient survival. (janer2012anrmnd1mutation pages 1-2, garciadiaz2012infantileencephaloneuromyopathyand pages 1-2, ng2016theclinicalbiochemical pages 4-5, janer2015rmnd1deficiencyassociated pages 4-6)

**Mouse model—2026 update, beyond the requested 2023–2024 emphasis.** The first reported **in vivo** model carries a knock-in of recurrent **p.(Asn238Ser)**. Homozygous *Rmnd1* mutant mice showed growth impairment, premature mortality, bradycardia and reduced cardiac output, limb-muscle weakness, elevated blood urea nitrogen, and liver-enzyme changes; OXPHOS assembly/activity defects varied by tissue. Heart proteomics identified altered mitoribosomal proteins and metabolic remodeling, while bulk sedimentation did not show a major redistribution of assembled mitoribosomes. The model permits study of tissue vulnerability and candidate mechanisms, but one mouse allele cannot capture the full human variant spectrum or independently validate human treatment responses. The reported proteomics dataset is **PRIDE PXD080678**. No RMND1-specific zebrafish, fly, organoid, or induced-pluripotent-stem-cell disease phenotype was independently verified here. (pesini2026rmnd1dysfunctioncauses pages 2-3, pesini2026rmnd1dysfunctioncauses pages 1-2, pesini2026rmnd1dysfunctioncauses pages 17-18)

### Selected primary evidence and exact abstract quotations

- **Janer et al., published 5 October 2012**, *American Journal of Human Genetics*. DOI: https://doi.org/10.1016/j.ajhg.2012.08.020. Abstract: “Retroviral expression of the wild-type RMND1 cDNA rescued the biochemical phenotype in subject cells, and siRNA-mediated knockdown of the protein recapitulated the defect.” **Evidence:** human patient cells and in-vitro perturbation. (janer2012anrmnd1mutation pages 1-2)
- **Garcia-Diaz et al., published 5 October 2012**, *American Journal of Human Genetics*. DOI: https://doi.org/10.1016/j.ajhg.2012.08.019. Abstract: “Knockdown of RMND1 via shRNA recapitulated the biochemical defect of the mutant fibroblasts, further supporting a loss-of-function pathomechanism in this disease.” **Evidence:** pedigree, patient cells, in-vitro rescue/knockdown. (garciadiaz2012infantileencephaloneuromyopathyand pages 1-2)
- **Janer et al., published online January 2015**, *European Journal of Human Genetics*. DOI: https://doi.org/10.1038/ejhg.2014.293. The authors reported patient-cell translation defects and RMND1 foci near mitochondrial RNA granules; ribosome anchoring remained a proposed explanation. **Evidence:** human clinical and cellular. (janer2015rmnd1deficiencyassociated pages 1-2, janer2015rmnd1deficiencyassociated pages 4-6)
- **Ng et al., published online 13 July 2016**, *Journal of Medical Genetics*. DOI: https://doi.org/10.1136/jmedgenet-2016-103910. Abstract: “Renal involvement is more prevalent than seizures (66% vs 44%).” **Evidence:** 32-patient human analysis and literature-based follow-up. (ng2016theclinicalbiochemical pages 1-1, ng2016theclinicalbiochemical pages 2-3)
- **Shayota et al., 2019**, *Molecular Genetics & Genomic Medicine*. DOI: https://doi.org/10.1002/mgg3.973. Abstract: “Histological evaluation of renal biopsy specimens revealed generalized tubular atrophy and on electron microscopy, abundant mitochondria with pleomorphism and abnormal cristae.” **Evidence:** four molecularly confirmed human cases. (shayota2019characterizationofthe pages 1-2)
- **Oziębło et al., published 8 September 2020**, *Genes*. DOI: https://doi.org/10.3390/genes11091060. Abstract: “The patients have no neurological or intellectual impairment, and nephrological evaluation predicts a benign course of kidney disease.” **Evidence:** two affected adult sisters; prediction is the authors’ clinical judgment. (oziebło2020twonovelpathogenic pages 1-3)
- **Kömhoff et al., published online 14 July 2023; print 2024**, *Pediatric Nephrology*. DOI: https://doi.org/10.1007/s00467-023-06079-6. Abstract: “The electrolyte disbalance was not due to aldosterone insensitivity but to low plasma aldosterone concentration, a consequence of low plasma renin activity.” **Evidence:** three human patients. (komhoff2023hyporeninemichypoaldosteronismin pages 1-2)
- **Rioux et al., published online 16 August 2023**, *Journal of Molecular Medicine*. DOI: https://doi.org/10.1007/s00109-023-02356-x. Abstract describes “a white female who was 61 at the time of diagnosis but was still active in her everyday life.” **Evidence:** single adult patient; near-normal population life expectancy remains unproven. (rioux2023theeverwider pages 1-2)
- **Bayrak et al., published online May 2024**, *Molecular Syndromology*. DOI: https://doi.org/10.1159/000538930. Abstract: “We analyzed the epidemiological, clinical, laboratory, and genetic data of a total of 49 patients (98 alleles) in the literature, including our patient.” **Evidence:** new case plus overlapping literature review. (bayrak2024rmnd1mutationcase pages 1-2, bayrak2024rmnd1mutationcase pages 3-4)
- **Du et al., 2024**, *Clinical Case Reports*. DOI: https://doi.org/10.1002/ccr3.9537. Abstract: “a female patient with Perrault syndrome and cardiomyopathy, resulting from variants in RMND1 and PLN, respectively.” **Evidence:** one human dual-diagnosis case; cardiac disease must not automatically be attributed to *RMND1*. (du2024rmnd1andpln pages 1-2, du2024rmnd1andpln pages 2-4)
- **Pesini et al., October 2026**, *EMBO Molecular Medicine*. DOI: https://doi.org/10.1038/s44321-026-00534-1. Abstract reports “the first in vivo model of RMND1-related disease” carrying p.(Asn238Ser). **Evidence:** mouse knock-in, organ proteomics, and human cell comparisons. This is a subsequent update rather than a 2023–2024 source. (pesini2026rmnd1dysfunctioncauses pages 1-2)

**Evidence and ontology gaps for database ingestion.** PMID numbers for these individual publications, HGNC gene CURIE, HPO/GO/CL/UBERON/CHEBI/NCIT numerical identifiers, a disease-specific Orphanet number, and exact current ClinVar assertions were **not independently verified by the available retrieval**; DOI links above identify the papers without fabricating PMIDs. Preserve the verified **MONDO:0013969 (combined oxidative phosphorylation defect type 11)** and the supplied **OMIM:614922**, but perform direct ontology and PubMed record lookups before assigning further CURIEs or PMIDs. Equally, do not convert pooled case-report frequencies, experimental ceramide changes, or mouse endocrine observations into population prevalence, validated prognostic biomarkers, or proven treatment effects. (OpenTargets Search: combined oxidative phosphorylation deficiency 11-RMND1, gaboon2020exomesequencingand pages 1-2, bayrak2024rmnd1mutationcase pages 3-4, pesini2026rmnd1dysfunctioncauses pages 12-13)

References

1. (OpenTargets Search: combined oxidative phosphorylation deficiency 11-RMND1): Open Targets Query (combined oxidative phosphorylation deficiency 11-RMND1, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (bayrak2024rmnd1mutationcase pages 2-3): Harun Bayrak, Abdullah Sezer, and Mustafa Kılıç. Rmnd1 mutation case report and literature review. Molecular Syndromology, 15:487-494, May 2024. URL: https://doi.org/10.1159/000538930, doi:10.1159/000538930. This article has 3 citations and is from a peer-reviewed journal.

3. (janer2012anrmnd1mutation pages 1-2): Alexandre Janer, Hana Antonicka, Emilie Lalonde, Tamiko Nishimura, Florin Sasarman, Garry K. Brown, Ruth M. Brown, Jacek Majewski, and Eric A. Shoubridge. An rmnd1 mutation causes encephalopathy associated with multiple oxidative phosphorylation complex deficiencies and a mitochondrial translation defect. American journal of human genetics, 91 4:737-43, Oct 2012. URL: https://doi.org/10.1016/j.ajhg.2012.08.020, doi:10.1016/j.ajhg.2012.08.020. This article has 89 citations and is from a highest quality peer-reviewed journal.

4. (oziebło2020twonovelpathogenic pages 1-3): Dominika Oziębło, Joanna Pazik, Iwona Stępniak, Henryk Skarżyński, and Monika Ołdak. Two novel pathogenic variants confirm rmnd1 causative role in perrault syndrome with renal involvement. Genes, 11:1060, Sep 2020. URL: https://doi.org/10.3390/genes11091060, doi:10.3390/genes11091060. This article has 35 citations.

5. (ng2016theclinicalbiochemical pages 1-1): Yi Shiau Ng, Charlotte L Alston, Daria Diodato, Andrew A Morris, Nicole Ulrick, Stanislav Kmoch, Josef Houštěk, Diego Martinelli, Alireza Haghighi, Mehnaz Atiq, Montserrat Anton Gamero, Elena Garcia-Martinez, Hana Kratochvílová, Saikat Santra, Ruth M Brown, Garry K Brown, Nicola Ragge, Ahmad Monavari, Karen Pysden, Kirstine Ravn, Jillian P Casey, Arif Khan, Anupam Chakrapani, Grace Vassallo, Cas Simons, Karl McKeever, Siobhan O'Sullivan, Anne-Marie Childs, Elsebet Østergaard, Adeline Vanderver, Amy Goldstein, Julie Vogt, Robert W Taylor, and Robert McFarland. The clinical, biochemical and genetic features associated with rmnd1-related mitochondrial disease. Journal of Medical Genetics, 53:768-775, Jul 2016. URL: https://doi.org/10.1136/jmedgenet-2016-103910, doi:10.1136/jmedgenet-2016-103910. This article has 58 citations and is from a domain leading peer-reviewed journal.

6. (ng2016theclinicalbiochemical pages 2-3): Yi Shiau Ng, Charlotte L Alston, Daria Diodato, Andrew A Morris, Nicole Ulrick, Stanislav Kmoch, Josef Houštěk, Diego Martinelli, Alireza Haghighi, Mehnaz Atiq, Montserrat Anton Gamero, Elena Garcia-Martinez, Hana Kratochvílová, Saikat Santra, Ruth M Brown, Garry K Brown, Nicola Ragge, Ahmad Monavari, Karen Pysden, Kirstine Ravn, Jillian P Casey, Arif Khan, Anupam Chakrapani, Grace Vassallo, Cas Simons, Karl McKeever, Siobhan O'Sullivan, Anne-Marie Childs, Elsebet Østergaard, Adeline Vanderver, Amy Goldstein, Julie Vogt, Robert W Taylor, and Robert McFarland. The clinical, biochemical and genetic features associated with rmnd1-related mitochondrial disease. Journal of Medical Genetics, 53:768-775, Jul 2016. URL: https://doi.org/10.1136/jmedgenet-2016-103910, doi:10.1136/jmedgenet-2016-103910. This article has 58 citations and is from a domain leading peer-reviewed journal.

7. (bayrak2024rmnd1mutationcase pages 3-4): Harun Bayrak, Abdullah Sezer, and Mustafa Kılıç. Rmnd1 mutation case report and literature review. Molecular Syndromology, 15:487-494, May 2024. URL: https://doi.org/10.1159/000538930, doi:10.1159/000538930. This article has 3 citations and is from a peer-reviewed journal.

8. (shayota2019characterizationofthe pages 1-2): Brian J. Shayota, Nhon T. Le, Nasim Bekheirnia, Jill A. Rosenfeld, Amy C. Goldstein, Michael Moritz, Dennis W. Bartholomew, Matthew T. Pastore, Fan Xia, Christine Eng, Yaping Yang, Dolores J. Lamb, Fernando Scaglia, Michael C. Braun, and Mir Reza Bekheirnia. Characterization of the renal phenotype in rmnd1‐related mitochondrial disease. Molecular Genetics & Genomic Medicine, Sep 2019. URL: https://doi.org/10.1002/mgg3.973, doi:10.1002/mgg3.973. This article has 24 citations and is from a peer-reviewed journal.

9. (pesini2026rmnd1dysfunctioncauses pages 1-2): Alba Pesini, Maria J Sanchez-Quintero, Carlos Lopez-Gomez, Eliana Barriocanal-Casado, Agustin Hidalgo-Gutierrez, Eva Nyvltova, Joanna Rorbach, Giulio Kleiner, May T Ting, Christian Garcia, Lucia Dec-Prat, Kurenai Tanji, Christopher B Damoci, Robert McFarland, Robert W Taylor, Michal Minczuk, Antoni Barrientos, and Catarina M Quinzii. Rmnd1 dysfunction causes oxphos deficiency and alters mitoribosomal protein homeostasis in vivo. EMBO Molecular Medicine, 18:5002-5026, Oct 2026. URL: https://doi.org/10.1038/s44321-026-00534-1, doi:10.1038/s44321-026-00534-1. This article has 0 citations and is from a highest quality peer-reviewed journal.

10. (garciadiaz2012infantileencephaloneuromyopathyand pages 1-2): Beatriz Garcia-Diaz, Mario H. Barros, Simone Sanna-Cherchi, Valentina Emmanuele, Hasan O. Akman, Claudia C. Ferreiro-Barros, Rita Horvath, Saba Tadesse, Nader El Gharaby, Salvatore DiMauro, Darryl C. De Vivo, Aly Shokr, Michio Hirano, and Catarina M. Quinzii. Infantile encephaloneuromyopathy and defective mitochondrial translation are due to a homozygous rmnd1 mutation. American journal of human genetics, 91 4:729-36, Oct 2012. URL: https://doi.org/10.1016/j.ajhg.2012.08.019, doi:10.1016/j.ajhg.2012.08.019. This article has 51 citations and is from a highest quality peer-reviewed journal.

11. (ng2016theclinicalbiochemical pages 4-5): Yi Shiau Ng, Charlotte L Alston, Daria Diodato, Andrew A Morris, Nicole Ulrick, Stanislav Kmoch, Josef Houštěk, Diego Martinelli, Alireza Haghighi, Mehnaz Atiq, Montserrat Anton Gamero, Elena Garcia-Martinez, Hana Kratochvílová, Saikat Santra, Ruth M Brown, Garry K Brown, Nicola Ragge, Ahmad Monavari, Karen Pysden, Kirstine Ravn, Jillian P Casey, Arif Khan, Anupam Chakrapani, Grace Vassallo, Cas Simons, Karl McKeever, Siobhan O'Sullivan, Anne-Marie Childs, Elsebet Østergaard, Adeline Vanderver, Amy Goldstein, Julie Vogt, Robert W Taylor, and Robert McFarland. The clinical, biochemical and genetic features associated with rmnd1-related mitochondrial disease. Journal of Medical Genetics, 53:768-775, Jul 2016. URL: https://doi.org/10.1136/jmedgenet-2016-103910, doi:10.1136/jmedgenet-2016-103910. This article has 58 citations and is from a domain leading peer-reviewed journal.

12. (oziebło2020twonovelpathogenic pages 3-5): Dominika Oziębło, Joanna Pazik, Iwona Stępniak, Henryk Skarżyński, and Monika Ołdak. Two novel pathogenic variants confirm rmnd1 causative role in perrault syndrome with renal involvement. Genes, 11:1060, Sep 2020. URL: https://doi.org/10.3390/genes11091060, doi:10.3390/genes11091060. This article has 35 citations.

13. (taylor2014useofwholeexome pages 4-6): Robert W. Taylor, Angela Pyle, Helen Griffin, Emma L. Blakely, Jennifer Duff, Langping He, Tania Smertenko, Charlotte L. Alston, Vivienne C. Neeve, Andrew Best, John W. Yarham, Janbernd Kirschner, Ulrike Schara, Beril Talim, Haluk Topaloglu, Ivo Baric, Elke Holinski-Feder, Angela Abicht, Birgit Czermin, Stephanie Kleinle, Andrew A. M. Morris, Grace Vassallo, Grainne S. Gorman, Venkateswaran Ramesh, Douglass M. Turnbull, Mauro Santibanez-Koref, Robert McFarland, Rita Horvath, and Patrick F. Chinnery. Use of whole-exome sequencing to determine the genetic basis of multiple mitochondrial respiratory chain complex deficiencies. JAMA, 312 1:68-77, Jul 2014. URL: https://doi.org/10.1001/jama.2014.7184, doi:10.1001/jama.2014.7184. This article has 459 citations.

14. (ng2016theclinicalbiochemical pages 5-6): Yi Shiau Ng, Charlotte L Alston, Daria Diodato, Andrew A Morris, Nicole Ulrick, Stanislav Kmoch, Josef Houštěk, Diego Martinelli, Alireza Haghighi, Mehnaz Atiq, Montserrat Anton Gamero, Elena Garcia-Martinez, Hana Kratochvílová, Saikat Santra, Ruth M Brown, Garry K Brown, Nicola Ragge, Ahmad Monavari, Karen Pysden, Kirstine Ravn, Jillian P Casey, Arif Khan, Anupam Chakrapani, Grace Vassallo, Cas Simons, Karl McKeever, Siobhan O'Sullivan, Anne-Marie Childs, Elsebet Østergaard, Adeline Vanderver, Amy Goldstein, Julie Vogt, Robert W Taylor, and Robert McFarland. The clinical, biochemical and genetic features associated with rmnd1-related mitochondrial disease. Journal of Medical Genetics, 53:768-775, Jul 2016. URL: https://doi.org/10.1136/jmedgenet-2016-103910, doi:10.1136/jmedgenet-2016-103910. This article has 58 citations and is from a domain leading peer-reviewed journal.

15. (ng2016theclinicalbiochemical pages 6-7): Yi Shiau Ng, Charlotte L Alston, Daria Diodato, Andrew A Morris, Nicole Ulrick, Stanislav Kmoch, Josef Houštěk, Diego Martinelli, Alireza Haghighi, Mehnaz Atiq, Montserrat Anton Gamero, Elena Garcia-Martinez, Hana Kratochvílová, Saikat Santra, Ruth M Brown, Garry K Brown, Nicola Ragge, Ahmad Monavari, Karen Pysden, Kirstine Ravn, Jillian P Casey, Arif Khan, Anupam Chakrapani, Grace Vassallo, Cas Simons, Karl McKeever, Siobhan O'Sullivan, Anne-Marie Childs, Elsebet Østergaard, Adeline Vanderver, Amy Goldstein, Julie Vogt, Robert W Taylor, and Robert McFarland. The clinical, biochemical and genetic features associated with rmnd1-related mitochondrial disease. Journal of Medical Genetics, 53:768-775, Jul 2016. URL: https://doi.org/10.1136/jmedgenet-2016-103910, doi:10.1136/jmedgenet-2016-103910. This article has 58 citations and is from a domain leading peer-reviewed journal.

16. (komhoff2023hyporeninemichypoaldosteronismin pages 2-4): Martin Kömhoff, Valentina Gracchi, Henry Dijkman, Bodo B. Beck, and Leo Monnens. Hyporeninemic hypoaldosteronism in rmnd1-related mitochondrial disease. Pediatric Nephrology (Berlin, Germany), 39:125-129, Jul 2023. URL: https://doi.org/10.1007/s00467-023-06079-6, doi:10.1007/s00467-023-06079-6. This article has 8 citations.

17. (rioux2023theeverwider pages 4-6): Alexis V. Rioux, Nicolas AD. Bergeron, Julie Riopel, Nicolas Marcoux, Catherine Thériault, Peter V. Gould, Alexandre P. Garneau, and Paul Isenring. The ever wider clinical spectrum of rmnd1-related disorders and limitedness of phenotype-based classifications. Journal of Molecular Medicine (Berlin, Germany), 101:1229-1236, Aug 2023. URL: https://doi.org/10.1007/s00109-023-02356-x, doi:10.1007/s00109-023-02356-x. This article has 8 citations.

18. (bayrak2024rmnd1mutationcase media c9484835): Harun Bayrak, Abdullah Sezer, and Mustafa Kılıç. Rmnd1 mutation case report and literature review. Molecular Syndromology, 15:487-494, May 2024. URL: https://doi.org/10.1159/000538930, doi:10.1159/000538930. This article has 3 citations and is from a peer-reviewed journal.

19. (ng2016theclinicalbiochemical media 97b5f182): Yi Shiau Ng, Charlotte L Alston, Daria Diodato, Andrew A Morris, Nicole Ulrick, Stanislav Kmoch, Josef Houštěk, Diego Martinelli, Alireza Haghighi, Mehnaz Atiq, Montserrat Anton Gamero, Elena Garcia-Martinez, Hana Kratochvílová, Saikat Santra, Ruth M Brown, Garry K Brown, Nicola Ragge, Ahmad Monavari, Karen Pysden, Kirstine Ravn, Jillian P Casey, Arif Khan, Anupam Chakrapani, Grace Vassallo, Cas Simons, Karl McKeever, Siobhan O'Sullivan, Anne-Marie Childs, Elsebet Østergaard, Adeline Vanderver, Amy Goldstein, Julie Vogt, Robert W Taylor, and Robert McFarland. The clinical, biochemical and genetic features associated with rmnd1-related mitochondrial disease. Journal of Medical Genetics, 53:768-775, Jul 2016. URL: https://doi.org/10.1136/jmedgenet-2016-103910, doi:10.1136/jmedgenet-2016-103910. This article has 58 citations and is from a domain leading peer-reviewed journal.

20. (rioux2023theeverwider pages 2-4): Alexis V. Rioux, Nicolas AD. Bergeron, Julie Riopel, Nicolas Marcoux, Catherine Thériault, Peter V. Gould, Alexandre P. Garneau, and Paul Isenring. The ever wider clinical spectrum of rmnd1-related disorders and limitedness of phenotype-based classifications. Journal of Molecular Medicine (Berlin, Germany), 101:1229-1236, Aug 2023. URL: https://doi.org/10.1007/s00109-023-02356-x, doi:10.1007/s00109-023-02356-x. This article has 8 citations.

21. (ng2016theclinicalbiochemical pages 1-2): Yi Shiau Ng, Charlotte L Alston, Daria Diodato, Andrew A Morris, Nicole Ulrick, Stanislav Kmoch, Josef Houštěk, Diego Martinelli, Alireza Haghighi, Mehnaz Atiq, Montserrat Anton Gamero, Elena Garcia-Martinez, Hana Kratochvílová, Saikat Santra, Ruth M Brown, Garry K Brown, Nicola Ragge, Ahmad Monavari, Karen Pysden, Kirstine Ravn, Jillian P Casey, Arif Khan, Anupam Chakrapani, Grace Vassallo, Cas Simons, Karl McKeever, Siobhan O'Sullivan, Anne-Marie Childs, Elsebet Østergaard, Adeline Vanderver, Amy Goldstein, Julie Vogt, Robert W Taylor, and Robert McFarland. The clinical, biochemical and genetic features associated with rmnd1-related mitochondrial disease. Journal of Medical Genetics, 53:768-775, Jul 2016. URL: https://doi.org/10.1136/jmedgenet-2016-103910, doi:10.1136/jmedgenet-2016-103910. This article has 58 citations and is from a domain leading peer-reviewed journal.

22. (du2024rmnd1andpln pages 2-4): Xiaoli Du, Cara L. Barnett, Kimberly M. Widmeyer, Xinjian Wang, Diana S. Brightman, Carolee W. Noonan, Kathryn N. Weaver, Robert J. Hopkin, and Yaning Wu. Rmnd1 and pln variants are the underlying cause of perrault‐like syndrome and cardiac anomalies in a patient. Clinical Case Reports, Oct 2024. URL: https://doi.org/10.1002/ccr3.9537, doi:10.1002/ccr3.9537. This article has 8 citations.

23. (janer2012anrmnd1mutation pages 4-6): Alexandre Janer, Hana Antonicka, Emilie Lalonde, Tamiko Nishimura, Florin Sasarman, Garry K. Brown, Ruth M. Brown, Jacek Majewski, and Eric A. Shoubridge. An rmnd1 mutation causes encephalopathy associated with multiple oxidative phosphorylation complex deficiencies and a mitochondrial translation defect. American journal of human genetics, 91 4:737-43, Oct 2012. URL: https://doi.org/10.1016/j.ajhg.2012.08.020, doi:10.1016/j.ajhg.2012.08.020. This article has 89 citations and is from a highest quality peer-reviewed journal.

24. (du2024rmnd1andpln pages 1-2): Xiaoli Du, Cara L. Barnett, Kimberly M. Widmeyer, Xinjian Wang, Diana S. Brightman, Carolee W. Noonan, Kathryn N. Weaver, Robert J. Hopkin, and Yaning Wu. Rmnd1 and pln variants are the underlying cause of perrault‐like syndrome and cardiac anomalies in a patient. Clinical Case Reports, Oct 2024. URL: https://doi.org/10.1002/ccr3.9537, doi:10.1002/ccr3.9537. This article has 8 citations.

25. (shayota2019characterizationofthe pages 2-4): Brian J. Shayota, Nhon T. Le, Nasim Bekheirnia, Jill A. Rosenfeld, Amy C. Goldstein, Michael Moritz, Dennis W. Bartholomew, Matthew T. Pastore, Fan Xia, Christine Eng, Yaping Yang, Dolores J. Lamb, Fernando Scaglia, Michael C. Braun, and Mir Reza Bekheirnia. Characterization of the renal phenotype in rmnd1‐related mitochondrial disease. Molecular Genetics & Genomic Medicine, Sep 2019. URL: https://doi.org/10.1002/mgg3.973, doi:10.1002/mgg3.973. This article has 24 citations and is from a peer-reviewed journal.

26. (janer2015rmnd1deficiencyassociated pages 4-6): Alexandre Janer, Clara DM van Karnebeek, Florin Sasarman, Hana Antonicka, Malak Al Ghamdi, Casper Shyr, Mary Dunbar, Sylvia Stockler-Ispiroglu, Colin J Ross, Hilary Vallance, Janis Dionne, Wyeth W Wasserman, and Eric A Shoubridge. Rmnd1 deficiency associated with neonatal lactic acidosis, infantile onset renal failure, deafness, and multiorgan involvement. European Journal of Human Genetics, 23:1301-1307, Jan 2015. URL: https://doi.org/10.1038/ejhg.2014.293, doi:10.1038/ejhg.2014.293. This article has 56 citations and is from a domain leading peer-reviewed journal.

27. (janer2015rmnd1deficiencyassociated pages 1-2): Alexandre Janer, Clara DM van Karnebeek, Florin Sasarman, Hana Antonicka, Malak Al Ghamdi, Casper Shyr, Mary Dunbar, Sylvia Stockler-Ispiroglu, Colin J Ross, Hilary Vallance, Janis Dionne, Wyeth W Wasserman, and Eric A Shoubridge. Rmnd1 deficiency associated with neonatal lactic acidosis, infantile onset renal failure, deafness, and multiorgan involvement. European Journal of Human Genetics, 23:1301-1307, Jan 2015. URL: https://doi.org/10.1038/ejhg.2014.293, doi:10.1038/ejhg.2014.293. This article has 56 citations and is from a domain leading peer-reviewed journal.

28. (pesini2026rmnd1dysfunctioncauses pages 2-3): Alba Pesini, Maria J Sanchez-Quintero, Carlos Lopez-Gomez, Eliana Barriocanal-Casado, Agustin Hidalgo-Gutierrez, Eva Nyvltova, Joanna Rorbach, Giulio Kleiner, May T Ting, Christian Garcia, Lucia Dec-Prat, Kurenai Tanji, Christopher B Damoci, Robert McFarland, Robert W Taylor, Michal Minczuk, Antoni Barrientos, and Catarina M Quinzii. Rmnd1 dysfunction causes oxphos deficiency and alters mitoribosomal protein homeostasis in vivo. EMBO Molecular Medicine, 18:5002-5026, Oct 2026. URL: https://doi.org/10.1038/s44321-026-00534-1, doi:10.1038/s44321-026-00534-1. This article has 0 citations and is from a highest quality peer-reviewed journal.

29. (komhoff2023hyporeninemichypoaldosteronismin pages 1-2): Martin Kömhoff, Valentina Gracchi, Henry Dijkman, Bodo B. Beck, and Leo Monnens. Hyporeninemic hypoaldosteronism in rmnd1-related mitochondrial disease. Pediatric Nephrology (Berlin, Germany), 39:125-129, Jul 2023. URL: https://doi.org/10.1007/s00467-023-06079-6, doi:10.1007/s00467-023-06079-6. This article has 8 citations.

30. (komhoff2023hyporeninemichypoaldosteronismin pages 4-5): Martin Kömhoff, Valentina Gracchi, Henry Dijkman, Bodo B. Beck, and Leo Monnens. Hyporeninemic hypoaldosteronism in rmnd1-related mitochondrial disease. Pediatric Nephrology (Berlin, Germany), 39:125-129, Jul 2023. URL: https://doi.org/10.1007/s00467-023-06079-6, doi:10.1007/s00467-023-06079-6. This article has 8 citations.

31. (gaboon2020exomesequencingand pages 1-2): Nagwa E.A. Gaboon, Babajan Banaganapalli, Khalidah Nasser, Mohammed Razeeth, Mosab S. Alsaedi, Omran M. Rashidi, Lereen S. Abdelwehab, Turki Saad Alahmadi, Osama Y. Safdar, Jilani Shaik, Hani M.Z. Choudhry, Huda Husain Al-numan, Mohammad Imran Khan, Jumana Y. Al-Aama, Ramu Elango, and Noor A. Shaik. Exome sequencing and metabolomic analysis of a chronic kidney disease and hearing loss patient family revealed rmnd1 mutation induced sphingolipid metabolism defects. Saudi Journal of Biological Sciences, 27:324-334, Jan 2020. URL: https://doi.org/10.1016/j.sjbs.2019.10.001, doi:10.1016/j.sjbs.2019.10.001. This article has 25 citations and is from a peer-reviewed journal.

32. (gaboon2020exomesequencingand pages 3-4): Nagwa E.A. Gaboon, Babajan Banaganapalli, Khalidah Nasser, Mohammed Razeeth, Mosab S. Alsaedi, Omran M. Rashidi, Lereen S. Abdelwehab, Turki Saad Alahmadi, Osama Y. Safdar, Jilani Shaik, Hani M.Z. Choudhry, Huda Husain Al-numan, Mohammad Imran Khan, Jumana Y. Al-Aama, Ramu Elango, and Noor A. Shaik. Exome sequencing and metabolomic analysis of a chronic kidney disease and hearing loss patient family revealed rmnd1 mutation induced sphingolipid metabolism defects. Saudi Journal of Biological Sciences, 27:324-334, Jan 2020. URL: https://doi.org/10.1016/j.sjbs.2019.10.001, doi:10.1016/j.sjbs.2019.10.001. This article has 25 citations and is from a peer-reviewed journal.

33. (pesini2026rmnd1dysfunctioncauses pages 12-13): Alba Pesini, Maria J Sanchez-Quintero, Carlos Lopez-Gomez, Eliana Barriocanal-Casado, Agustin Hidalgo-Gutierrez, Eva Nyvltova, Joanna Rorbach, Giulio Kleiner, May T Ting, Christian Garcia, Lucia Dec-Prat, Kurenai Tanji, Christopher B Damoci, Robert McFarland, Robert W Taylor, Michal Minczuk, Antoni Barrientos, and Catarina M Quinzii. Rmnd1 dysfunction causes oxphos deficiency and alters mitoribosomal protein homeostasis in vivo. EMBO Molecular Medicine, 18:5002-5026, Oct 2026. URL: https://doi.org/10.1038/s44321-026-00534-1, doi:10.1038/s44321-026-00534-1. This article has 0 citations and is from a highest quality peer-reviewed journal.

34. (ng2016theclinicalbiochemical pages 5-5): Yi Shiau Ng, Charlotte L Alston, Daria Diodato, Andrew A Morris, Nicole Ulrick, Stanislav Kmoch, Josef Houštěk, Diego Martinelli, Alireza Haghighi, Mehnaz Atiq, Montserrat Anton Gamero, Elena Garcia-Martinez, Hana Kratochvílová, Saikat Santra, Ruth M Brown, Garry K Brown, Nicola Ragge, Ahmad Monavari, Karen Pysden, Kirstine Ravn, Jillian P Casey, Arif Khan, Anupam Chakrapani, Grace Vassallo, Cas Simons, Karl McKeever, Siobhan O'Sullivan, Anne-Marie Childs, Elsebet Østergaard, Adeline Vanderver, Amy Goldstein, Julie Vogt, Robert W Taylor, and Robert McFarland. The clinical, biochemical and genetic features associated with rmnd1-related mitochondrial disease. Journal of Medical Genetics, 53:768-775, Jul 2016. URL: https://doi.org/10.1136/jmedgenet-2016-103910, doi:10.1136/jmedgenet-2016-103910. This article has 58 citations and is from a domain leading peer-reviewed journal.

35. (bayrak2024rmnd1mutationcase pages 4-5): Harun Bayrak, Abdullah Sezer, and Mustafa Kılıç. Rmnd1 mutation case report and literature review. Molecular Syndromology, 15:487-494, May 2024. URL: https://doi.org/10.1159/000538930, doi:10.1159/000538930. This article has 3 citations and is from a peer-reviewed journal.

36. (wong2026kidneytransplantationin pages 5-7): Sze Wa Wong, Cheuk Wing Fung, Fred Tomlin, and Jelena Stojanovic. Kidney transplantation in mitochondrial diseases: a systematic review. Pediatric Nephrology, 41:2443-2455, Nov 2025. URL: https://doi.org/10.1007/s00467-025-07034-3, doi:10.1007/s00467-025-07034-3. This article has 3 citations and is from a domain leading peer-reviewed journal.

37. (wong2026kidneytransplantationin pages 1-2): Sze Wa Wong, Cheuk Wing Fung, Fred Tomlin, and Jelena Stojanovic. Kidney transplantation in mitochondrial diseases: a systematic review. Pediatric Nephrology, 41:2443-2455, Nov 2025. URL: https://doi.org/10.1007/s00467-025-07034-3, doi:10.1007/s00467-025-07034-3. This article has 3 citations and is from a domain leading peer-reviewed journal.

38. (bayrak2024rmnd1mutationcase pages 1-2): Harun Bayrak, Abdullah Sezer, and Mustafa Kılıç. Rmnd1 mutation case report and literature review. Molecular Syndromology, 15:487-494, May 2024. URL: https://doi.org/10.1159/000538930, doi:10.1159/000538930. This article has 3 citations and is from a peer-reviewed journal.

39. (pesini2026rmnd1dysfunctioncauses pages 17-18): Alba Pesini, Maria J Sanchez-Quintero, Carlos Lopez-Gomez, Eliana Barriocanal-Casado, Agustin Hidalgo-Gutierrez, Eva Nyvltova, Joanna Rorbach, Giulio Kleiner, May T Ting, Christian Garcia, Lucia Dec-Prat, Kurenai Tanji, Christopher B Damoci, Robert McFarland, Robert W Taylor, Michal Minczuk, Antoni Barrientos, and Catarina M Quinzii. Rmnd1 dysfunction causes oxphos deficiency and alters mitoribosomal protein homeostasis in vivo. EMBO Molecular Medicine, 18:5002-5026, Oct 2026. URL: https://doi.org/10.1038/s44321-026-00534-1, doi:10.1038/s44321-026-00534-1. This article has 0 citations and is from a highest quality peer-reviewed journal.

40. (rioux2023theeverwider pages 1-2): Alexis V. Rioux, Nicolas AD. Bergeron, Julie Riopel, Nicolas Marcoux, Catherine Thériault, Peter V. Gould, Alexandre P. Garneau, and Paul Isenring. The ever wider clinical spectrum of rmnd1-related disorders and limitedness of phenotype-based classifications. Journal of Molecular Medicine (Berlin, Germany), 101:1229-1236, Aug 2023. URL: https://doi.org/10.1007/s00109-023-02356-x, doi:10.1007/s00109-023-02356-x. This article has 8 citations.

## Artifacts

- [Edison artifact artifact-00](Combined_Oxidative_Phosphorylation_Defect_Type_11-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000022 Table 2, showing the frequency of clinical features associated with RMND1 mutation, has been extracted from page 3 of the document.](Combined_Oxidative_Phosphorylation_Defect_Type_11-deep-research-falcon_artifacts/image-1.png)
![## Context ID: pqac-00000045 I have extracted Table 2, which details the frequency of clinical features associated with RMND1 mutations (n=32), including the pe](Combined_Oxidative_Phosphorylation_Defect_Type_11-deep-research-falcon_artifacts/image-2.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 7 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614922` (2 mentions)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.