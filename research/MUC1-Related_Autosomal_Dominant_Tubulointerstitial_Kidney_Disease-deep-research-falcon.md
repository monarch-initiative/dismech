---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-16T18:48:05.299716'
end_time: '2026-12-16T18:57:42.139042'
duration_seconds: 576.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: MUC1-Related Autosomal Dominant Tubulointerstitial Kidney Disease
  mondo_id: MONDO:0020726
  category: Mendelian
  causal_genes: MUC1
  omim_id: OMIM:174000
  synonyms: ADTKD-MUC1; MCKD1; MUC1-related autosomal dominant medullary cystic kidney
    disease; MUCI-related ADTKD; autosomal dominant medullary cystic kidney disease
    without hyperuricemia; autosomal dominant tubulointerstitial kidney disease due
    to mutations in MUC1; medullary cystic kidney disease 1; medullary cystic kidney
    disease type 1
provider_config:
  trajectory_id: 3837af5a-7d65-4963-a616-5d6fe69a9674
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 3837af5a-7d65-4963-a616-5d6fe69a9674
trajectory_id: 3837af5a-7d65-4963-a616-5d6fe69a9674
answer_status: successful
citation_count: 26
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 18
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - OMIM:174000
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: MUC1-Related_Autosomal_Dominant_Tubulointerstitial_Kidney_Disease-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: MUC1-Related_Autosomal_Dominant_Tubulointerstitial_Kidney_Disease-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000061 I have extracted the requested panels
    from Figure 1, which illustrate the localization of MUC1 wild-type versus MUC1-fs
    in human ki'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** MUC1-Related Autosomal Dominant Tubulointerstitial Kidney Disease
- **MONDO ID:** MONDO:0020726 (if available)
- **Causal gene(s):** MUC1
- **OMIM:** OMIM:174000
- **Synonyms:** ADTKD-MUC1; MCKD1; MUC1-related autosomal dominant medullary cystic kidney disease; MUCI-related ADTKD; autosomal dominant medullary cystic kidney disease without hyperuricemia; autosomal dominant tubulointerstitial kidney disease due to mutations in MUC1; medullary cystic kidney disease 1; medullary cystic kidney disease type 1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **MUC1-Related Autosomal Dominant Tubulointerstitial Kidney Disease** covering all of the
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

# MUC1-related autosomal dominant tubulointerstitial kidney disease: disease-characteristics report

**MUC1 is the causal gene** for MUC1-related autosomal dominant tubulointerstitial kidney disease (ADTKD-MUC1), a Mendelian disorder in which heterozygous pathogenic frameshift variants produce an abnormal mucin-1 protein and progressively damage kidney tubules and interstitium. This entry concerns **MONDO:0020726 (MUC1-related autosomal dominant tubulointerstitial kidney disease)** and **OMIM:174000**, not similarly named disease caused by *UMOD*. The defining clinical pattern is insidious chronic kidney disease (CKD), usually little proteinuria or hematuria, variable age at kidney failure, and often—but not invariably—a dominant family history. (granhøj2025muc1associatedautosomaldominant pages 1-4, kidd2024eightfoldincreasedcovid19 pages 1-2, olinger2020clinicalandgenetic pages 7-11)

**Evidence conventions and identifiers.** Findings below distinguish human cohorts, laboratory experiments, animal models, and clinical-trial registration. The cited literature identifies the condition as ADTKD-MUC1, MUC1 kidney disease, medullary cystic kidney disease type 1 (MCKD1), and the historical MUC1-related medullary cystic kidney disease. OMIM:174000 is confirmed in the clinical literature; the MONDO identifier is supplied in the question rather than independently verified here. Specific Orphanet, ICD-10/11, and MeSH identifiers were **not verified**; neither were HPO, GO, CL, UBERON, CHEBI, NCIT, HGNC, or animal taxon identifier–label pairs. They should not be populated with guessed codes. This report uses aggregated publication and registry data, **not access to individual EHRs**. (granhøj2025muc1associatedautosomaldominant pages 1-4, kidd2024eightfoldincreasedcovid19 pages 1-2)

## 1. Disease information and recent evidence

The older term *medullary cystic kidney disease* is potentially misleading: cysts are neither required nor necessarily medullary. Kidney biopsy typically shows tubular atrophy and interstitial fibrosis rather than a pathognomonic cystic lesion. The 2013 discovery study found an extra cytosine within the exceptionally GC-rich coding *MUC1* variable-number tandem repeat (VNTR) in **six families**, with the insertion arising in different repeat copies. Its abstract states that the lesion lay in sequence “markedly under-represented in massively parallel sequencing data.” This remains the principal explanation for missed diagnoses on routine exome analysis. [Kirby et al., *Nature Genetics*, February 2013, https://doi.org/10.1038/ng.2543.] (granhøj2025muc1associatedautosomaldominant pages 1-4, dvelalevitt2019smallmoleculetargets pages 4-5)

The following primary-study estimates are particularly useful for a knowledge-base entry; each denominator reflects a **selected** cohort, not population prevalence.

| Study | Cohort / denominator | Key ADTKD-MUC1 estimates | Selection and interpretation limits | DOI / source |
|---|---:|---|---|---|
| Olinger et al., 2020 | International ADTKD cohort: 726 people from 585 families; MUC1 variants in 72/205 UMOD-negative families (83 people) | ESKD in 58%; median age at ESKD among affected participants reaching ESKD: 36 years (IQR 30–46); Kaplan–Meier median kidney survival: 46 years (95% CI 39.3–52.7); gout: 26%; 27dupC in 87/93 molecularly resolved MUC1 families (93.5%) (olinger2020clinicalandgenetic pages 2-7, olinger2020clinicalandgenetic pages 7-11) | Retrospective specialist registries enriched for suspected familial ADTKD; incomplete and nonuniform testing, especially specialized MUC1 analysis. These are referral-cohort proportions—not population prevalence or incidence. | [10.1016/j.kint.2020.04.038](https://doi.org/10.1016/j.kint.2020.04.038) |
| Fages et al., 2024 | Clinical series: 19 ADTKD-MUC1 patients; technical validation: 27 samples | Median ESKD age: 37.5 years (IQR 35–50.5); all had proteinuria <0.3 g/day; renal cysts in more than half; Mutation Counter testing showed 100% concordance with the reference method across 27 positive and negative samples (fages2024descriptionofa pages 3-4, fages2024descriptionofa pages 1-2) | Small, clinically selected referral cohort; technical validation sample was only 27 and does not establish performance in an unselected population. | [10.1016/j.ekir.2024.01.058](https://doi.org/10.1016/j.ekir.2024.01.058) |
| Bensouna et al., online 2024; print 2025 | 63 molecularly confirmed cases among 4,653 selected CKD/ADTKD referrals; detailed phenotypes for 24 index cases | Median kidney-failure age: approximately 50 years; bilateral multiple cysts: 38%; hypertension: 58%; early gout: 8%; family nephropathy history: 88%. SharkVNTyper proof-of-concept sensitivity 32/33 (97%) and specificity 54/54 (100%) (bensouna2025systematicscreeningof pages 1-4, bensouna2025systematicscreeningof pages 7-10) | Mixed proof-of-concept, retrospective unknown-nephropathy, and prospective CKD cohorts; only 24/63 had detailed phenotyping. The 63/4,653 proportion is a selected-cohort detection rate, not population prevalence. Positive calls require orthogonal confirmation. | [10.1681/ASN.0000000503](https://doi.org/10.1681/ASN.0000000503) |
| Granhøj et al., 2024 | 123 tested patients selected for kidney failure of undetermined cause at ≤50 years | ADTKD-MUC1 identified in 7/123 (6%): five common cytosine duplications plus two additional frameshift variants; all seven met ADTKD criteria and had a family history of kidney failure (granhøj2025muc1associatedautosomaldominant pages 1-4) | Deliberately enriched for early kidney failure of unknown cause; 49/172 recruited patients were not tested. The 6% estimate applies only to this selected Danish cohort and is not general-population prevalence. | [10.1093/ckj/sfae355](https://doi.org/10.1093/ckj/sfae355) |
| Kidd et al., 2024 | Longitudinal registry: 360 ADTKD-MUC1 and 478 ADTKD-UMOD individuals | COVID-19 deaths: 19/360 (5%) with MUC1 versus 3/478 (0.6%) with UMOD; adjusted OR for COVID-19 death associated with ADTKD-MUC1: 8.4 (95% CI 2.9–29.5). Survey-reported infection: 19/83 versus 14/125 (kidd2024eightfoldincreasedcovid19 pages 1-2) | Observational registry and survey comparison, susceptible to response, ascertainment, calendar-period, vaccination, transplant, and residual-confounding effects. Association does not prove that mucin-1 haploinsufficiency caused excess mortality. | [10.1186/s12882-024-03896-1](https://doi.org/10.1186/s12882-024-03896-1) |
| Nagano et al., 2025 | 209 suspected ADTKD cases with long-read reference results, including 19 confirmed ADTKD-MUC1 cases; additional screening in 976 non-ADTKD hereditary-kidney-disease referrals | VNtyper-Kestrel initially detected 16/19 confirmed cases; all three initial misses became positive after reanalysis using an adequately covered ADTKD-specific panel (19/19). Twelve low-confidence calls across the broader cohorts were false positives by long-read confirmation (nagano2025clinicaluseof pages 1-3) | Retrospective, referral-based validation; sensitivity depended strongly on VNTR coverage. Low-confidence positives require long-read confirmation, and results should not be interpreted as population frequency. | [10.1007/s10157-025-02675-y](https://doi.org/10.1007/s10157-025-02675-y) |


*Table: Selected primary studies quantify ADTKD-MUC1 clinical outcomes and diagnostic performance. All proportions derive from enriched referral cohorts or registries and should not be interpreted as population incidence or prevalence.*

Publication-date caution: Bensouna and colleagues’ article circulated online/deposited in **2024** but appears in *Journal of the American Society of Nephrology* **36:256–263 (2025)**. Granhøj and colleagues appeared online **18 November 2024** and in *Clinical Kidney Journal* volume **18 (2025)**. Fages and colleagues appeared online **3 February 2024**. (bensouna2025systematicscreeningof pages 1-4, granhøj2025muc1associatedautosomaldominant pages 1-4, fages2024descriptionofa pages 1-2)

## 2. Etiology, risk, protection, and environment

**Established cause.** A constitutional, heterozygous *MUC1* variant that shifts translation into the pathogenic MUC1-fs reading frame causes the renal disorder. The common insertion converts a run of seven cytosines to eight within one VNTR unit; rarer frameshifting insertions and indels also occur. There is **no established infectious, dietary, toxic, or occupational primary cause** of ADTKD-MUC1. An affected parent confers approximately **50% transmission probability per pregnancy**, independently of how severe that parent’s kidney disease is. A negative family history does not categorically exclude the diagnosis. (granhøj2025muc1associatedautosomaldominant pages 1-4, bleyer2017autosomaldominanttubulointerstitial pages 1-2, bensouna2025systematicscreeningof pages 7-10, olinger2020clinicalandgenetic pages 7-11)

**Factors affecting expression or progression.** Age is a major determinant of whether impairment is evident; progression differs substantially even among affected relatives. No independently validated protective allele or modifier gene, pharmacogenomic marker, exposure-specific gene–environment interaction, or ADTKD-MUC1-specific protective diet was established by the retrieved studies. Nephrotoxins, infection, inflammation, and aging-related proteostasis decline have been **proposed** as additional tubular stresses, but evidence that any of these changes the natural history specifically in human ADTKD-MUC1 is insufficient. Avoiding kidney insults and managing cardiovascular risk is prudent general CKD care, **not primary prevention of a germline disorder**. (granhøj2025muc1associatedautosomaldominant pages 1-4, dvelalevitt2019smallmoleculetargets pages 12-14)

**Separate infection association.** In a 2024 observational registry, COVID-19 deaths were **19/360 (5%)** among ADTKD-MUC1 individuals versus **3/478 (0.6%)** among ADTKD-UMOD individuals; the reported adjusted odds ratio was **8.4 (95% CI 2.9–29.5)**. This suggests a possible respiratory consequence of reduced normal mucin-1, not that SARS-CoV-2 causes the inherited kidney disorder or that mucin deficiency has been proven to explain the association. The investigators’ abstract appropriately says, “Haplo-insufficient production of mucin-1 **may** be responsible.” Survey response, transplant status, and other confounding limit causal inference. [Kidd et al., *BMC Nephrology*, December 2024, https://doi.org/10.1186/s12882-024-03896-1.] (kidd2024eightfoldincreasedcovid19 pages 1-2)

## 3. Phenotypes and functional impact

**Progressive reduction in kidney function** is the central laboratory/clinical phenotype. It may be silent early, then eventually produce the functional, treatment, and quality-of-life burdens of advanced CKD and dialysis or transplantation. No disease-specific EQ-5D, SF-36, PROMIS score, or defensible phenotype-specific quality-of-life percentage was identified. Reported ages below describe different endpoints and ascertainment schemes, **not contradictory estimates of one universal onset age**. (fages2024descriptionofa pages 3-4, granhøj2025muc1associatedautosomaldominant pages 1-4, olinger2020clinicalandgenetic pages 7-11)

* **CKD and kidney failure:** chronic, progressive, markedly variable within families. In the 2020 international specialist-registry comparison, **58%** of clinically assessed MUC1 participants had already reached end-stage kidney disease (ESKD); among those reaching ESKD, median event age was **36 years** (IQR 30–46), whereas time-to-event analysis gave median **kidney survival of 46 years**. A 2024 French series reported median ESKD age **37.5 years** (IQR 35–50.5) among its 19 cases; a separate 24-person clinically described French cohort reported approximately **50 years**. These are cohort-dependent, not incidence or penetrance estimates. (fages2024descriptionofa pages 3-4, bensouna2025systematicscreeningof pages 7-10, olinger2020clinicalandgenetic pages 7-11)
* **Bland urine/minimal proteinuria:** characteristic early laboratory findings, although atypical or coincident glomerular disease can change them. In Fages’s **19-person** MUC1 series, **all** had proteinuria **<0.3 g/day**. Do not assign a general-population frequency from this selected series. (fages2024descriptionofa pages 3-4, bensouna2025systematicscreeningof pages 7-10)
* **Kidney cysts:** variable imaging finding, **not required**. Bilateral multiple cysts appeared in **38% of 24** clinically described patients in Bensouna’s cohort; more than half of Fages’s 19 cases had mainly small bilateral cysts. Conversely, an earlier described series found no medullary cysts on ultrasound in 35 examined individuals. The old disease name must not be interpreted as universal cystic disease. (fages2024descriptionofa pages 3-4, bensouna2025systematicscreeningof pages 7-10)
* **Hypertension:** an associated clinical sign, reported in **58% of 24** Bensouna index cases; its temporal direction relative to CKD is not established by that proportion. (bensouna2025systematicscreeningof pages 7-10)
* **Hyperuricemia/gout:** possible, but early gout is much less characteristic than in *UMOD*-related ADTKD. Gout affected **26%** of MUC1 versus **79%** of UMOD cases in Olinger’s comparison; **8% of 24** in Bensouna’s series had *early-onset* gout. These measure **different definitions**, and their percentages should not be combined. (bensouna2025systematicscreeningof pages 7-10, olinger2020clinicalandgenetic pages 7-11)
* **Family history:** common diagnostic clue, not a required manifestation: **88% of 24** Bensouna index cases had familial nephropathy; **all seven** Danish screen-positive cases had a family history of kidney failure. These are referral-dependent observations, not measurements of penetrance. No reproducible characteristic behavioral or psychiatric syndrome has been established. (granhøj2025muc1associatedautosomaldominant pages 1-4, bensouna2025systematicscreeningof pages 7-10)

**Ontology-entry recommendation:** encode the above as concepts of CKD, kidney failure, low-grade/absent proteinuria, renal cysts, hypertension, gout, and tubulointerstitial fibrosis, retaining the exact cohort denominator and definition with every frequency. **No HP CURIE is assigned** because its identifier and label were not independently verified. (fages2024descriptionofa pages 3-4, bensouna2025systematicscreeningof pages 7-10, olinger2020clinicalandgenetic pages 7-11)

## 4. Genetic and molecular information

*MUC1* encodes mucin-1, normally an apical epithelial transmembrane glycoprotein. Its long coding VNTR consists of approximately **60-base-pair units** with very high GC content; unit counts and internal sequences vary among people. The frameshift preserves the N-terminal signal sequence but alters downstream repeats and yields an early stop, losing the normal membrane-spanning and intracellular regions. The resulting **MUC1-fs neoprotein**, not an established enzyme deficiency or ordinary MUC1-null allele, is the experimentally supported driver of renal injury. The wild-type allele can still produce normal mucin-1. [Dvela-Levitt et al., *Cell*, **25 July 2019**, **PMID:31348885**, https://doi.org/10.1016/j.cell.2019.07.002.] (NCT07903909 chunk 3, dvelalevitt2019smallmoleculetargets pages 4-5, olinger2020clinicalandgenetic pages 7-11)

**Variant nomenclature is reference-dependent.** Olinger’s 2020 paper names mutations **by position within a canonical 60-nucleotide repeat**, identifying **27dupC in 87/93 molecularly characterized MUC1 families (93.5%)**, followed by **28dupA in 3/93**, **26_27insG in 2/93**, and **23delinsAT in 1/93**. Other publications describe the recurrent cytosine duplication as **59dupC**, reflecting a different repeat/sequence nomenclature. These notations should **not be declared identical at the allele level without the laboratory’s transcript, reference repeat, genomic sequence, and report**: multiple repeat units and variant-normalization conventions complicate an unqualified conversion. Novel insertions were reported in additional Danish and French families. (fages2024descriptionofa pages 3-4, vrbacka2026singlemoleculerealtimesequencing pages 1-4, olinger2020clinicalandgenetic pages 7-11)

Pathogenic interpretation therefore requires an appropriate frameshifting sequence, segregation and/or specialist assay confirmation, and clinical concordance; **an arbitrary *MUC1* missense variant or VUS is not sufficient**. These are inherited germline variants, not somatic cancer mutations. Standard short-read population databases cannot furnish a trustworthy general-population carrier frequency for poorly resolved VNTR lesions. A **2025 preprint**, subsequently represented in a later journal report, associated mutant and wild-type VNTR architecture with progression, but its model explained only approximately **6% of variation**; this is preliminary prognostic association, **not a validated modifier allele or clinical prediction test**. Disease-causing epigenetic changes, a recurring large chromosomal abnormality, and a required co-mutation have not been established. Coexisting *PKD1* or *COL4A3* diagnoses in individual families can, however, complicate phenotype attribution. (vrbacka2025longreadsequencingof pages 15-19, vrbacka2026singlemoleculerealtimesequencing pages 1-4, bensouna2025systematicscreeningof pages 7-10)

## 5. Environmental information

No pathogen, toxin, pollutant, occupation, radiation exposure, smoking pattern, alcohol intake, or dietary factor has been established as the initiating lesion for this Mendelian disorder. Ordinary CKD-relevant exposures can plausibly add injury to vulnerable kidneys, but the **specific interaction and its effect size remain unmeasured**. COVID-19 is a reported **associated complication**, not the cause of the ADTKD-MUC1 genotype. (kidd2024eightfoldincreasedcovid19 pages 1-2, dvelalevitt2019smallmoleculetargets pages 12-14)

## 6. Mechanism and pathophysiology

**Ordered causal chain—established experimental steps versus inference:**

1. A heterozygous pathogenic *MUC1* VNTR frameshift **leads to** translation of MUC1-fs with an altered repeat peptide and premature termination. (granhøj2025muc1associatedautosomaldominant pages 1-4, dvelalevitt2019smallmoleculetargets pages 4-5)
2. Altered MUC1-fs processing **leads to** intracellular retention in renal tubular epithelium rather than normal apical localization; association with TMED9-positive early-secretory vesicles **leads to** impaired normal clearance. Demonstrated in patient tissue and experimental models. (dvelalevitt2019smallmoleculetargets pages 4-5, dvelalevitt2019smallmoleculetargets pages 12-14)
3. Intracellular accumulation **leads to** activation of an initially **protective ATF6 unfolded-protein response**. Experimental inhibition of ATF6 **results in** greater mutant-cell apoptosis; accumulation alone did **not** immediately cause caspase-positive death in the cell assay. (dvelalevitt2019smallmoleculetargets pages 5-7)
4. **Branch under additional stress:** experimentally induced ER stress **leads to** PERK/ATF4/CHOP and IRE1 signaling and greater susceptibility to tubular-cell apoptosis; aged knock-in mice show CHOP and TUNEL-positive cells. That the same added-stress sequence explains each patient’s progression is **inferred**, not proven longitudinally. (dvelalevitt2019smallmoleculetargets pages 5-7, dvelalevitt2019smallmoleculetargets pages 12-14)
5. Repeated epithelial injury and nephron loss **lead to** tubular dilation/atrophy and interstitial fibrosis in human biopsy and knock-in mice; their causal linkage to progressive human eGFR loss is biologically strong but the individual intermediate steps are **not quantitatively established in patients**. (granhøj2025muc1associatedautosomaldominant pages 1-4, dvelalevitt2019smallmoleculetargets pages 4-5)
6. Progressive tubulointerstitial scarring **results in** insidious CKD, then variable-age kidney failure; declining kidney function **can lead to** hypertension and later gout. A separate **possible** branch—less normal respiratory mucin-1 **may lead to** greater SARS-CoV-2 vulnerability—remains an observational hypothesis. (kidd2024eightfoldincreasedcovid19 pages 1-2, bensouna2025systematicscreeningof pages 7-10, olinger2020clinicalandgenetic pages 7-11)

**Experimental detail.** The *Cell* study detected intracellular MUC1-fs and apical wild-type MUC1 in patient kidney, patient-derived tubular cells, induced-pluripotent-stem-cell kidney organoids, and human-allele knock-in mice; it identified TMED9 by trafficking/chemical-target experiments and used targeted TMED9 deletion to reproduce mutant-protein clearance. Its abstract says, “Intracellular MUC1-fs accumulation activated the ATF6 unfolded protein response (UPR) branch.” RNA-seq and protein assays implicated ATF6 early; neither Wnt, mTOR, MAPK, nor PI3K–AKT has been demonstrated here as a defining initiating cascade. The exact route by which protein accumulation produces every human CKD manifestation remains incompletely resolved. [PMID:31348885.] (dvelalevitt2019smallmoleculetargets pages 1-4, dvelalevitt2019smallmoleculetargets pages 4-5, dvelalevitt2019smallmoleculetargets pages 5-7, dvelalevitt2019smallmoleculetargets pages 12-14)

**Molecular profiling.** A 2025 study, published online **14 November 2025** and assigned to *Kidney360* **2026** volume 7, profiled **49 ADTKD-MUC1 patients, 51 ADTKD-UMOD patients, and 40 controls**. Its abstract reports that the two genetic groups were **“metabolically indistinguishable across stages.”** Increased kynurenine:tryptophan ratio, pseudouridine, indoxyl sulfate, amino-acid derivatives, and acylcarnitines tracked more advanced CKD; **121 metabolites** differed between stage 4 cases and controls. These findings describe disease-stage associations, **not validated MUC1-specific causes, clinical diagnostic tests, or therapies**. Single-cell and spatial maps specific to patient ADTKD-MUC1, validated epigenetic drivers, and established causal lipidomic signatures were not identified. [Mušálková et al., https://doi.org/10.34067/KID.0000001029.] (musalkova2025plasmametabolitesassociated pages 1-2)

**Ontology-entry recommendation:** cellular processes include abnormal protein trafficking, unfolded-protein response, lysosomal degradation, epithelial apoptosis, and renal fibrosis; involved cells include distal-nephron tubular epithelium, with additional signal in some proximal-tubule experimental samples. Suggested GO and CL **concepts only**, because exact term IDs and labels have not been verified. (dvelalevitt2019smallmoleculetargets pages 4-5, dvelalevitt2019smallmoleculetargets pages 5-7, dvelalevitt2019smallmoleculetargets pages 12-14)

## 7. Anatomical structures affected

**Primary organ:** both kidneys, particularly tubular epithelium of the distal convoluted tubule and collecting duct and adjacent interstitium; the knock-in model showed prominent outer-medullary injury. Healthy MUC1 localizes apically, while mutant protein stains intracellularly. The ER, ER–Golgi intermediate compartment/early secretory vesicles, TMED9-positive structures, and—during experimentally enhanced disposal—endosomes and lysosomes are relevant compartments. A patient biopsy and knock-in sections show this contrasting localization and progressive tubular dilation in the **cropped Figure 1 panels**. (dvelalevitt2019smallmoleculetargets media b8df17a8, dvelalevitt2019smallmoleculetargets pages 4-5, dvelalevitt2019smallmoleculetargets pages 12-14)

**Secondary consequences:** systemic effects of advanced CKD and hypertension; respiratory epithelium is relevant to the **separate, still unproven** COVID-risk mechanism. No characteristic unilateral or lateralized lesion is reported. Although mucin-1 occurs in other epithelia, a consistent primary skin, digestive, neurologic, or cancer syndrome should not be assigned to ADTKD-MUC1. Exact UBERON, CL, and GO cellular-component identifiers remain unverified. (kidd2024eightfoldincreasedcovid19 pages 1-2, dvelalevitt2019smallmoleculetargets pages 4-5)

## 8. Temporal development

The mutation is present from conception, but kidney disease is commonly detected **insidiously in adolescence or adulthood**, sometimes after an apparently normal early-adult creatinine. A useful clinical staging description is: **genetically affected but clinically silent → low-proteinuric CKD → declining eGFR with tubular/interstitial injury → kidney failure requiring replacement therapy**. The course is generally lifelong and progressive rather than episodic or spontaneously remitting; age at failure varies substantially even within a family. The distinct **36-year median among observed ESKD events**, **46-year time-to-event median**, and approximately **50-year median in a later selected series** should be retained with their own study definitions. There is no established narrow developmental critical period or demonstrated spontaneous renal remission. (fages2024descriptionofa pages 3-4, granhøj2025muc1associatedautosomaldominant pages 1-4, bleyer2017autosomaldominanttubulointerstitial pages 1-2, bensouna2025systematicscreeningof pages 7-10, olinger2020clinicalandgenetic pages 7-11)

## 9. Inheritance and population

Transmission is **autosomal dominant** with age-dependent clinical expression and marked variable expressivity. The documented family-history percentages do **not** measure molecular penetrance; a validated age-specific penetrance curve, sex ratio for the population, anticipation phenomenon, germline-mosaicism frequency, and consanguinity effect are unavailable. The 2024 French 24-person phenotype subgroup had equal numbers of males and females, which **cannot** establish a population sex ratio. The original six-family discovery indicated analogous cytosine insertions in different repeat units rather than one universal ancestral insertion. A 2026 Cyprus trial record mentions a regional estimate of about **1 in 580** for the cytosine insertion in Pafos; because this is **registry background, not a population-sampling study verified here**, do not use it as a global prevalence estimate or proof of a founder effect. (NCT07903909 chunk 1, bleyer2017autosomaldominanttubulointerstitial pages 6-8, bensouna2025systematicscreeningof pages 7-10)

The **7/123 (6%)** result in selected young Danish patients with kidney failure of unknown cause and **63/4,653 (1.4%)** in mixed selected French CKD/ADTKD testing cohorts are **detection fractions**, not cases per 100,000 residents. Population-wide incidence, prevalence, carrier frequency, and ancestry-specific risk estimates are not securely established; underdetection in the repetitive locus compounds this uncertainty. (bensouna2025systematicscreeningof pages 1-4, granhøj2025muc1associatedautosomaldominant pages 1-4, olinger2020clinicalandgenetic pages 2-7)

## 10. Diagnostics and differential diagnosis

**Recognize the phenotype:** unexplained progressive CKD, low-grade or absent proteinuria, bland sediment, possible normal-sized kidneys or small cysts, and relevant family history. Measure creatinine/eGFR, blood pressure, urine albumin/protein and sediment; image the kidneys where indicated. Biopsy may show tubular atrophy, tubular dilation, and interstitial fibrosis, but is **nonspecific**; targeted immunostaining for MUC1-fs is informative in specialist settings. Neither medullary cysts nor gout is necessary for diagnosis. Serum/urinary uromodulin and the Olinger clinical score helped **prioritize UMOD-versus-MUC1 testing**, not replace molecular confirmation of MUC1. (fages2024descriptionofa pages 3-4, granhøj2025muc1associatedautosomaldominant pages 1-4, olinger2020clinicalandgenetic pages 2-7, dvelalevitt2019smallmoleculetargets pages 4-5)

**Molecular workflow:** offer a kidney-disease panel or exome as appropriate for the differential, explicitly establishing whether its laboratory validated **the *MUC1* VNTR itself**. Routine WES, standard short-read WGS, and a panel merely listing *MUC1* can miss pathogenic frameshifts. When suspicion persists, request a dedicated cytosine-insertion assay, validated VNTR-aware analysis of adequately covered short reads, and/or specialist long-read sequencing, with independent confirmation and segregation as appropriate. A negative assay restricted to the common insertion does **not** exclude another pathogenic MUC1 frameshift. Chromosomal microarray, karyotype, FISH, mitochondrial sequencing, and classic pathogenic *repeat-expansion* testing are **not routine first-line tests for this intragenic frameshift condition**. RNA-seq, metabolomics, and liquid biopsy are not established confirmatory alternatives. (bensouna2025systematicscreeningof pages 1-4, nagano2025clinicaluseof pages 1-3, fages2024descriptionofa pages 3-4, vrbacka2026singlemoleculerealtimesequencing pages 1-4, fages2024descriptionofa pages 1-2)

**Recent real-world implementations:** Fages’s *Mutation Counter* was concordant with reference testing for **27/27** validation samples, but the small series does not guarantee universal sensitivity. Bensouna’s SharkVNTyper found **32/33** known positives and **54/54** negatives in proof of concept, processing exome samples in approximately **5–10 minutes**, and identified additional previously missed cases; some screen positives did not confirm. In Japan, VNtyper-Kestrel initially identified **16/19** long-read-confirmed cases; all three initially missed became positive after sufficient ADTKD-panel coverage, while **12 low-confidence** calls in other samples were false on long-read assessment. These illustrate why **coverage, assay scope, and orthogonal confirmation matter**. [Fages et al., February 2024, https://doi.org/10.1016/j.ekir.2024.01.058; Bensouna et al., online 2024/print 2025, https://doi.org/10.1681/ASN.0000000503; Nagano et al., 2025, https://doi.org/10.1007/s10157-025-02675-y.] (bensouna2025systematicscreeningof pages 1-4, nagano2025clinicaluseof pages 1-3, fages2024descriptionofa pages 3-4, bensouna2025systematicscreeningof pages 7-10, fages2024descriptionofa pages 1-2)

**Differential:** ADTKD-UMOD—particularly early hyperuricemia/gout; ADTKD-REN—sometimes childhood anemia, hyperkalemia or hypotension; ADTKD caused by other genes; autosomal dominant polycystic kidney disease—usually a different cystic pattern; nephronophthisis; hereditary collagen-IV disease/Alport syndrome—especially hematuria or hearing findings; and acquired chronic interstitial injury. Dual genetic diagnoses are possible: the Bensouna cohort describes co-occurring *MUC1* with *PKD1* or *COL4A3*, so atypical manifestations should not simply be attributed to MUC1. (fages2024descriptionofa pages 3-4, olinger2020clinicalandgenetic pages 2-7, bensouna2025systematicscreeningof pages 7-10)

## 11. Outcomes and prognosis

The chief morbidity is progressive loss of kidney function and eventual need for dialysis or transplant. Median kidney survival was **46 years** in the MUC1 group of Olinger’s specialist-registry time-to-event analysis versus **54 years** in UMOD; this is **not life expectancy** or general-population survival. Stage- and selection-dependent event ages and the small 2024 series should not be combined into a single prognostic estimate. A validated five-year survival probability, cause-specific mortality rate, standardized disability score, disease-specific eGFR prediction model, and validated molecular prognosis biomarker were not established. Under standard management, transplantation supplies functioning donor renal tissue and the inherited lesion does **not recur in the unaffected donor kidney**, although recipients still face ordinary transplant risks. (fages2024descriptionofa pages 3-4, olinger2020clinicalandgenetic pages 2-7, devuyst2019autosomaldominanttubulointerstitial pages 14-15, kidd2024eightfoldincreasedcovid19 pages 1-2, musalkova2025plasmametabolitesassociated pages 1-2)

## 12. Treatment and current applications

**Current clinical strategy:** establish genotype; monitor eGFR, urine findings, blood pressure, and CKD complications; treat hypertension and complications according to general CKD practice; and plan dialysis or preferably evaluation for kidney transplantation when appropriate. This is **supportive care**: there is no proven *MUC1*-specific disease-modifying drug or genotype-specific pharmacogenomic dosing rule. ACE inhibitors/ARBs or SGLT2 inhibitors should **not** be assigned an ADTKD-MUC1-specific response rate from trials in other CKD populations. Treat gout if present according to usual indications; urate-lowering agents have **not** been shown here to arrest MUC1-associated renal decline. Transplantation is an established intervention; genetically test at-risk relatives before considering living kidney donation. NCIT clinical-intervention codes for these options have not been independently verified. (fages2024descriptionofa pages 3-4, wenzel2026autosomaldominanttubulointerstitial pages 2-3, devuyst2019autosomaldominanttubulointerstitial pages 14-15, bleyer2017autosomaldominanttubulointerstitial pages 1-2)

**Investigational proteostasis therapy:** BRD4780 engaged TMED9 and promoted lysosomal removal of MUC1-fs in patient cells, human kidney organoids, and knock-in mouse kidney; targeted TMED9 deletion phenocopied the effect. This is a **preclinical lead, not an approved treatment or demonstrated human improvement in eGFR**. The *Cell* abstract states that it “clears MUC1-fs from patient cells, from kidneys of knockin mice and from patient kidney organoids.” A later patient-derived-cell preprint raises possible selectivity concerns; translational efficacy and toxicity require study. [Dvela-Levitt et al., 2019, PMID:31348885, https://doi.org/10.1016/j.cell.2019.07.002.] (knaup2026characterizationofthe pages 1-4, NCT07903909 chunk 3, dvelalevitt2019smallmoleculetargets pages 1-4, dvelalevitt2019smallmoleculetargets pages 12-14)

**Registered human experiment, not established therapy:** [NCT07903909](https://clinicaltrials.gov/study/NCT07903909) is a University of Cyprus **open-label, single-arm** study registered **29 October 2026**, status listed **completed**. It enrolled **75 total participants**—the registry describes **46 genetically affected participants and 29 controls**—and tested one **200,000-IU oral cholecalciferol** dose, principally measuring wild-type and frameshift MUC1 peptides in urinary extracellular vesicles, **not kidney-failure prevention**. Start and first primary-completion dates in the record are **2019-09-06** and **2021-02-28**; the late posting and lack of verified outcome results mean effectiveness and safety for this indication **cannot be concluded**. Vitamin D as routine treatment for a proven deficiency is a different question from treating ADTKD-MUC1. No validated gene-editing, antisense, cell, immunotherapy, or targeted-therapy clinical result for this disease was identified. (NCT07903909 chunk 1, NCT07903909 chunk 2, NCT07903909 chunk 3)

## 13. Prevention and counseling

**Primary:** there is no intervention that prevents acquisition of a germline pathogenic allele after conception. Offer genetic counseling, explain **50% transmission risk**, and discuss reproductive options where locally available; no population-wide newborn or general-population screening program was identified. **Secondary:** cascade identification and appropriate kidney-function surveillance in at-risk relatives can resolve apparently silent disease, inform life planning, and prevent an affected relative being accepted unknowingly as a living kidney donor. A decision to test an asymptomatic child should be individualized in light of the lack of a proven early disease-specific intervention. **Tertiary:** standard CKD risk management, avoidance of unnecessary kidney-toxic exposures, timely kidney-replacement planning, and indicated vaccination/infection-risk reduction are reasonable; none reverses the inherited mutation. The observed COVID-19 association warrants clinical awareness, not an unproven disease-specific immunization claim. (wenzel2026autosomaldominanttubulointerstitial pages 2-3, morais2023theroleof pages 29-31, bleyer2017autosomaldominanttubulointerstitial pages 1-2, kidd2024eightfoldincreasedcovid19 pages 1-2)

## 14. Other species and natural disease

The disease-defining human lesion has **not** been established here as a naturally occurring veterinary disease in a specific species or breed. Accordingly, there is **no supported animal breed, breed-ontology entry, cross-species incidence, or zoonotic transmission claim**. A humanized experimental mouse is **not** evidence of naturally occurring MUC1-frameshift disease in wild or domestic mice. Ortholog and NCBI Taxon identifier mappings require independent database verification before entering them in the knowledge base. (dvelalevitt2019smallmoleculetargets pages 4-5)

## 15. Model organisms and experimental systems

**Human-allele heterozygous knock-in mouse:** investigators replaced one mouse allele with human wild-type or human frameshift *MUC1*. Only frameshift-bearing animals developed progressive tubular dilation and some interstitial fibrosis: histologic changes were apparent around **eight months in females** and **12 months in males**, with only **mild later creatinine elevation in females** in the reported experiment. These models recapitulate mutant intracellular localization and delayed renal pathology, but do **not** establish that mouse sex effects or the mild mouse functional phenotype quantitatively predict human disease. MUC1-null mice lacking an evident comparable renal phenotype provide supporting, not definitive, evidence against simple loss of function as the main renal mechanism. (NCT07903909 chunk 2, dvelalevitt2019smallmoleculetargets media b8df17a8, dvelalevitt2019smallmoleculetargets pages 4-5)

**Human cellular systems:** patient-derived immortalized tubular epithelial cells, patient iPSC-derived kidney organoids from **three patients** with unaffected-sibling controls, and patient tissue enable comparison of normal apical MUC1 against intracellular MUC1-fs. The organoids reproduce a key localization feature but are not lifelong mature human kidneys. RNA-seq, chemical stress, targeted TMED9 deletion, immunostaining, and protein-trafficking assays establish experimentally accessible mechanisms and allow compound screening; they do **not** themselves establish clinical efficacy. The source’s cropped human-biopsy and mouse **Figure 1** panels visually document the localization and histology comparison. [Dvela-Levitt et al., *Cell*, 2019, PMID:31348885, https://doi.org/10.1016/j.cell.2019.07.002.] (dvelalevitt2019smallmoleculetargets pages 1-4, dvelalevitt2019smallmoleculetargets media b8df17a8, dvelalevitt2019smallmoleculetargets pages 4-5, dvelalevitt2019smallmoleculetargets pages 5-7, dvelalevitt2019smallmoleculetargets pages 12-14)

**Knowledge-base interpretation:** the high-confidence causal statement is **germline pathogenic *MUC1* frameshift → intracellular MUC1-fs proteostasis defect → tubular/interstitial kidney disease**. Record experimental ATF6/TMED9 and mouse results with their evidence type; keep exposure triggers, COVID mechanism, candidate biomarkers, and proposed drugs explicitly **hypothetical or investigational**. Populate only independently validated ontology CURIEs and retain study-specific denominators with phenotype frequencies. (dvelalevitt2019smallmoleculetargets pages 1-4, granhøj2025muc1associatedautosomaldominant pages 1-4, kidd2024eightfoldincreasedcovid19 pages 1-2, musalkova2025plasmametabolitesassociated pages 1-2)

References

1. (granhøj2025muc1associatedautosomaldominant pages 1-4): Jeff Granhøj, Dorte L Lildballe, Katja V Pedersen, Birgitte G Tougaard, Martin Sokol, Mads M Aagaard, Annabeth H Petersen, Tilde Kristensen, Malene Djursby, Henrik Birn, and Maria Rasmussen. <i>muc1</i>-associated autosomal dominant tubulointerstitial kidney disease: prevalence in kidney failure of undetermined aetiology and clinical insights from danish families. Clinical Kidney Journal, Nov 2024. URL: https://doi.org/10.1093/ckj/sfae355, doi:10.1093/ckj/sfae355. This article has 6 citations and is from a peer-reviewed journal.

2. (kidd2024eightfoldincreasedcovid19 pages 1-2): Kendrah O. Kidd, Adrienne H. Williams, Abbigail Taylor, Lauren Martin, Victoria Robins, John A. Sayer, Eric Olinger, Holly R. Mabillard, Gregory Papagregoriou, Constantinos Deltas, Christoforos Stavrou, Peter J. Conlon, Richard Edmund Hogan, Elhussein A.E. Elhassan, Drahomíra Springer, Tomáš Zima, Claudia Izzi, Alena Vrbacká, Lenka Piherová, Michal Pohludka, Martin Radina, Petr Vylet’al, Katerina Hodanova, Martina Zivna, Stanislav Kmoch, and Anthony J. Bleyer. Eight-fold increased covid-19 mortality in autosomal dominant tubulointerstitial kidney disease due to muc1 mutations: an observational study. BMC Nephrology, Dec 2024. URL: https://doi.org/10.1186/s12882-024-03896-1, doi:10.1186/s12882-024-03896-1. This article has 1 citations and is from a peer-reviewed journal.

3. (olinger2020clinicalandgenetic pages 7-11): E. Olinger, Patrick Hofmann, K. Kidd, I. Dufour, Hendrica Belge, C. Schaeffer, Anne Kipp, O. Bonny, C. Deltas, N. Demoulin, T. Fehr, D. Fuster, D. Gale, É. Goffin, K. Hodaňová, U. Huynh-Do, A. Kistler, J. Morelle, Gregory Papagregoriou, Y. Pirson, R. Sandford, J. Sayer, R. Torra, Christina Venzin, R. Venzin, B. Vogt, Martina Živná, A. Greka, K. Dahan, L. Rampoldi, S. Kmoch, A. Bleyer, and O. Devuyst. Clinical and genetic spectra of autosomal dominant tubulointerstitial kidney disease due to mutations in umod and muc1. Kidney international, May 2020. URL: https://doi.org/10.1016/j.kint.2020.04.038, doi:10.1016/j.kint.2020.04.038. This article has 190 citations and is from a highest quality peer-reviewed journal.

4. (dvelalevitt2019smallmoleculetargets pages 4-5): Moran Dvela-Levitt, Maria Kost-Alimova, Maheswarareddy Emani, Eva Kohnert, Rebecca Thompson, Eriene-Heidi Sidhom, Ana Rivadeneira, Nareh Sahakian, Julie Roignot, Gregory Papagregoriou, Monica S. Montesinos, Abbe R. Clark, David McKinney, Juan Gutierrez, Mark Roth, Lucienne Ronco, Esther Elonga, Todd A. Carter, Andreas Gnirke, Michelle Melanson, Kate Hartland, Nicolas Wieder, Jane C.-H. Hsu, Constantinos Deltas, Rebecca Hughey, Anthony J. Bleyer, Stanislav Kmoch, Martina Živná, Veronika Barešova, Savithri Kota, Johannes Schlondorff, Myriam Heiman, Seth L. Alper, Florence Wagner, Astrid Weins, Todd R. Golub, Eric S. Lander, and Anna Greka. Small molecule targets tmed9 and promotes lysosomal degradation to reverse proteinopathy. Cell, 178:521-535.e23, Jul 2019. URL: https://doi.org/10.1016/j.cell.2019.07.002, doi:10.1016/j.cell.2019.07.002. This article has 255 citations and is from a highest quality peer-reviewed journal.

5. (olinger2020clinicalandgenetic pages 2-7): E. Olinger, Patrick Hofmann, K. Kidd, I. Dufour, Hendrica Belge, C. Schaeffer, Anne Kipp, O. Bonny, C. Deltas, N. Demoulin, T. Fehr, D. Fuster, D. Gale, É. Goffin, K. Hodaňová, U. Huynh-Do, A. Kistler, J. Morelle, Gregory Papagregoriou, Y. Pirson, R. Sandford, J. Sayer, R. Torra, Christina Venzin, R. Venzin, B. Vogt, Martina Živná, A. Greka, K. Dahan, L. Rampoldi, S. Kmoch, A. Bleyer, and O. Devuyst. Clinical and genetic spectra of autosomal dominant tubulointerstitial kidney disease due to mutations in umod and muc1. Kidney international, May 2020. URL: https://doi.org/10.1016/j.kint.2020.04.038, doi:10.1016/j.kint.2020.04.038. This article has 190 citations and is from a highest quality peer-reviewed journal.

6. (fages2024descriptionofa pages 3-4): Victor Fages, Florentin Bourre, Romain Larrue, Andrea Wenzel, Jean-Baptiste Gibier, Fabrice Bonte, Claire-Marie Dhaenens, Kendrah Kidd, Stanislav Kmoch, Anthony Bleyer, François Glowacki, and Olivier Grunewald. Description of a new simple and cost-effective molecular testing that could simplify muc1 variant detection. Kidney International Reports, 9:1451-1457, May 2024. URL: https://doi.org/10.1016/j.ekir.2024.01.058, doi:10.1016/j.ekir.2024.01.058. This article has 19 citations and is from a peer-reviewed journal.

7. (fages2024descriptionofa pages 1-2): Victor Fages, Florentin Bourre, Romain Larrue, Andrea Wenzel, Jean-Baptiste Gibier, Fabrice Bonte, Claire-Marie Dhaenens, Kendrah Kidd, Stanislav Kmoch, Anthony Bleyer, François Glowacki, and Olivier Grunewald. Description of a new simple and cost-effective molecular testing that could simplify muc1 variant detection. Kidney International Reports, 9:1451-1457, May 2024. URL: https://doi.org/10.1016/j.ekir.2024.01.058, doi:10.1016/j.ekir.2024.01.058. This article has 19 citations and is from a peer-reviewed journal.

8. (bensouna2025systematicscreeningof pages 1-4): Ilias Bensouna, Thomas Robert, Xavier Vanhoye, Marine Dancer, Laure Raymond, Pierre Delaugère, Pascale Hilbert, Hugues Richard, and Laurent Mesnard. Systematic screening of autosomal dominant tubulointerstitial kidney disease–muc1 27dupc pathogenic variant through exome sequencing. Journal of the American Society of Nephrology, 36:256-263, Sep 2024. URL: https://doi.org/10.1681/asn.0000000503, doi:10.1681/asn.0000000503. This article has 15 citations and is from a highest quality peer-reviewed journal.

9. (bensouna2025systematicscreeningof pages 7-10): Ilias Bensouna, Thomas Robert, Xavier Vanhoye, Marine Dancer, Laure Raymond, Pierre Delaugère, Pascale Hilbert, Hugues Richard, and Laurent Mesnard. Systematic screening of autosomal dominant tubulointerstitial kidney disease–muc1 27dupc pathogenic variant through exome sequencing. Journal of the American Society of Nephrology, 36:256-263, Sep 2024. URL: https://doi.org/10.1681/asn.0000000503, doi:10.1681/asn.0000000503. This article has 15 citations and is from a highest quality peer-reviewed journal.

10. (nagano2025clinicaluseof pages 1-3): China Nagano, Naoya Morisada, Yuta Inoki, Yu Tanaka, Yuta Ichikawa, Chika Ueda, Hideaki Kitakado, Yuya Aoto, Nana Sakakibara, Tomoko Horinouchi, Tomohiko Yamamura, Shingo Ishimori, and Kandai Nozu. Clinical use of the vntyper-kestrel pipeline for muc1 variant detection in autosomal-dominant tubulointerstitial kidney disease. Clinical and experimental nephrology, Apr 2025. URL: https://doi.org/10.1007/s10157-025-02675-y, doi:10.1007/s10157-025-02675-y. This article has 3 citations and is from a peer-reviewed journal.

11. (bleyer2017autosomaldominanttubulointerstitial pages 1-2): Anthony J. Bleyer, Kendrah Kidd, Martina Živná, and Stanislav Kmoch. Autosomal dominant tubulointerstitial kidney disease. Advances in chronic kidney disease, 24 2:86-93, Mar 2017. URL: https://doi.org/10.1053/j.ackd.2016.11.012, doi:10.1053/j.ackd.2016.11.012. This article has 109 citations and is from a peer-reviewed journal.

12. (dvelalevitt2019smallmoleculetargets pages 12-14): Moran Dvela-Levitt, Maria Kost-Alimova, Maheswarareddy Emani, Eva Kohnert, Rebecca Thompson, Eriene-Heidi Sidhom, Ana Rivadeneira, Nareh Sahakian, Julie Roignot, Gregory Papagregoriou, Monica S. Montesinos, Abbe R. Clark, David McKinney, Juan Gutierrez, Mark Roth, Lucienne Ronco, Esther Elonga, Todd A. Carter, Andreas Gnirke, Michelle Melanson, Kate Hartland, Nicolas Wieder, Jane C.-H. Hsu, Constantinos Deltas, Rebecca Hughey, Anthony J. Bleyer, Stanislav Kmoch, Martina Živná, Veronika Barešova, Savithri Kota, Johannes Schlondorff, Myriam Heiman, Seth L. Alper, Florence Wagner, Astrid Weins, Todd R. Golub, Eric S. Lander, and Anna Greka. Small molecule targets tmed9 and promotes lysosomal degradation to reverse proteinopathy. Cell, 178:521-535.e23, Jul 2019. URL: https://doi.org/10.1016/j.cell.2019.07.002, doi:10.1016/j.cell.2019.07.002. This article has 255 citations and is from a highest quality peer-reviewed journal.

13. (NCT07903909 chunk 3): Gregory Papagregoriou. Effect of Cholecalciferol on Mucin-1 Levels in Urinary Extracelllular Vesicles in Individuals With Autosomal Dominant Tubulo-Interstitial Kidney Disease Due to MUC1 Mutations (ADTKD-MUC1). Gregory Papagregoriou. 2019. ClinicalTrials.gov Identifier: NCT07903909

14. (vrbacka2026singlemoleculerealtimesequencing pages 1-4): Alena Vrbacká, Anna Přistoupilová, Kendrah O. Kidd, Václav Janoušek, Martin Radina, Petr Vylet'al, Ibrahim Bitar, Viktor Stránecký, Lenka Steiner-Mrázová, Helena Trešlová, Jana Sovová, Kateřina Hodaňová, Hana Hartmannová, Dita Mušálková, Klára Svojšová, Tereza Kmochová, Veronika Barešová, Heidi Bleyer, Abby Taylor, Lauren Martin, Antonio Sanchez, Romana Ryšavá, Innet Lajtmanová, Silvie Rajnochová-Bloudíčková, Ondřej Viklický, Gregory Papagregoriou, Constantinos Deltas, Christoforos Stavrou, Sofia Jorge, José António Lopes, Márcia Rodrigues, Elhussein Elhassan, Michelle Clince, Colm Rowan, Peter Conlon, Omri Teltsh, Gianpiero L. Cavalleri, Brendan Blumenstiel, Diana Toledo, Marina DiStefano, Matthew DeFelice, Martina Živná, Anthony J. Bleyer, and Stanislav Kmoch. Single-molecule real-time sequencing for muc1 variable number of tandem repeat variation to improve autosomal dominant tubulointerstitial kidney disease diagnosis. Journal of the American Society of Nephrology, 37(10):2248-2261, Apr 2026. URL: https://doi.org/10.1681/asn.0000001103, doi:10.1681/asn.0000001103. This article has 9 citations and is from a highest quality peer-reviewed journal.

15. (vrbacka2025longreadsequencingof pages 15-19): Alena Vrbacká, Anna Přistoupilová, Kendrah O Kidd, Václav Janoušek, Martin Radina, Petr Vyleťal, Ibrahim Bitar, Viktor Stránecký, Lenka Steiner-Mrázová, Helena Trešlová, Jana Sovová, Kateřina Hodaňová, Hana Hartmannová, Dita Mušálková, Klára Svojšová, Tereza Kmochová, Veronika Barešová, Abby Taylor, Lauren Martin, Antonio Sanchez, Romana Ryšavá, Innet Lajtmanová, Silvie Rajnochová-Bloudíčková, Ondřej Viklický, Gregorius Papagregorius, Constantinos Deltas, Christoforos Stavrou, Sofia Jorge, José António Lopes, Márcia Rodrigues, Elhussein Elhassan, Michelle Clince, Colm Rowan, Peter Conlon, Omri Teltsh, Gianpiero L. Cavalleri, Brendan Blumenstiel, Diana Toledo, Marina DiStefano, Matthew DeFelice, Martina Živná, Anthony J Bleyer, and Stanislav Kmoch. Long-read sequencing of the muc1 vntr: genomic variation, mutational landscape, and its impact on adtkd diagnosis and progression. bioRxiv, 37:2248-2261, Sep 2025. URL: https://doi.org/10.1101/2025.09.06.673538, doi:10.1101/2025.09.06.673538. This article has 6 citations.

16. (dvelalevitt2019smallmoleculetargets pages 5-7): Moran Dvela-Levitt, Maria Kost-Alimova, Maheswarareddy Emani, Eva Kohnert, Rebecca Thompson, Eriene-Heidi Sidhom, Ana Rivadeneira, Nareh Sahakian, Julie Roignot, Gregory Papagregoriou, Monica S. Montesinos, Abbe R. Clark, David McKinney, Juan Gutierrez, Mark Roth, Lucienne Ronco, Esther Elonga, Todd A. Carter, Andreas Gnirke, Michelle Melanson, Kate Hartland, Nicolas Wieder, Jane C.-H. Hsu, Constantinos Deltas, Rebecca Hughey, Anthony J. Bleyer, Stanislav Kmoch, Martina Živná, Veronika Barešova, Savithri Kota, Johannes Schlondorff, Myriam Heiman, Seth L. Alper, Florence Wagner, Astrid Weins, Todd R. Golub, Eric S. Lander, and Anna Greka. Small molecule targets tmed9 and promotes lysosomal degradation to reverse proteinopathy. Cell, 178:521-535.e23, Jul 2019. URL: https://doi.org/10.1016/j.cell.2019.07.002, doi:10.1016/j.cell.2019.07.002. This article has 255 citations and is from a highest quality peer-reviewed journal.

17. (dvelalevitt2019smallmoleculetargets pages 1-4): Moran Dvela-Levitt, Maria Kost-Alimova, Maheswarareddy Emani, Eva Kohnert, Rebecca Thompson, Eriene-Heidi Sidhom, Ana Rivadeneira, Nareh Sahakian, Julie Roignot, Gregory Papagregoriou, Monica S. Montesinos, Abbe R. Clark, David McKinney, Juan Gutierrez, Mark Roth, Lucienne Ronco, Esther Elonga, Todd A. Carter, Andreas Gnirke, Michelle Melanson, Kate Hartland, Nicolas Wieder, Jane C.-H. Hsu, Constantinos Deltas, Rebecca Hughey, Anthony J. Bleyer, Stanislav Kmoch, Martina Živná, Veronika Barešova, Savithri Kota, Johannes Schlondorff, Myriam Heiman, Seth L. Alper, Florence Wagner, Astrid Weins, Todd R. Golub, Eric S. Lander, and Anna Greka. Small molecule targets tmed9 and promotes lysosomal degradation to reverse proteinopathy. Cell, 178:521-535.e23, Jul 2019. URL: https://doi.org/10.1016/j.cell.2019.07.002, doi:10.1016/j.cell.2019.07.002. This article has 255 citations and is from a highest quality peer-reviewed journal.

18. (musalkova2025plasmametabolitesassociated pages 1-2): Dita Mušálková, Martin Radina, Kendrah Kidd, Hana Hartmannová, Helena Trešlová, Kateřina Hodaňová, Petr Vyleťal, Alena Vrbacká, Miroslav Votruba, Antonio Sanchez, Lauren Martin, Abbigail Taylor, Alice Kim, Lucie Rudl Kulhavá, Jiří Hricko, Tomáš Čajka, Martina Živná, Anthony J. Bleyer, and Stanislav Kmoch. Plasma metabolites associated with ckd stage in autosomal dominant tubulointerstitial kidney disease. Kidney360, 7(2):321-334, Nov 2025. URL: https://doi.org/10.34067/kid.0000001029, doi:10.34067/kid.0000001029. This article has 1 citations and is from a peer-reviewed journal.

19. (dvelalevitt2019smallmoleculetargets media b8df17a8): Moran Dvela-Levitt, Maria Kost-Alimova, Maheswarareddy Emani, Eva Kohnert, Rebecca Thompson, Eriene-Heidi Sidhom, Ana Rivadeneira, Nareh Sahakian, Julie Roignot, Gregory Papagregoriou, Monica S. Montesinos, Abbe R. Clark, David McKinney, Juan Gutierrez, Mark Roth, Lucienne Ronco, Esther Elonga, Todd A. Carter, Andreas Gnirke, Michelle Melanson, Kate Hartland, Nicolas Wieder, Jane C.-H. Hsu, Constantinos Deltas, Rebecca Hughey, Anthony J. Bleyer, Stanislav Kmoch, Martina Živná, Veronika Barešova, Savithri Kota, Johannes Schlondorff, Myriam Heiman, Seth L. Alper, Florence Wagner, Astrid Weins, Todd R. Golub, Eric S. Lander, and Anna Greka. Small molecule targets tmed9 and promotes lysosomal degradation to reverse proteinopathy. Cell, 178:521-535.e23, Jul 2019. URL: https://doi.org/10.1016/j.cell.2019.07.002, doi:10.1016/j.cell.2019.07.002. This article has 255 citations and is from a highest quality peer-reviewed journal.

20. (NCT07903909 chunk 1): Gregory Papagregoriou. Effect of Cholecalciferol on Mucin-1 Levels in Urinary Extracelllular Vesicles in Individuals With Autosomal Dominant Tubulo-Interstitial Kidney Disease Due to MUC1 Mutations (ADTKD-MUC1). Gregory Papagregoriou. 2019. ClinicalTrials.gov Identifier: NCT07903909

21. (bleyer2017autosomaldominanttubulointerstitial pages 6-8): Anthony J. Bleyer, Kendrah Kidd, Martina Živná, and Stanislav Kmoch. Autosomal dominant tubulointerstitial kidney disease. Advances in chronic kidney disease, 24 2:86-93, Mar 2017. URL: https://doi.org/10.1053/j.ackd.2016.11.012, doi:10.1053/j.ackd.2016.11.012. This article has 109 citations and is from a peer-reviewed journal.

22. (devuyst2019autosomaldominanttubulointerstitial pages 14-15): Olivier Devuyst, Eric Olinger, Stefanie Weber, Kai-Uwe Eckardt, Stanislav Kmoch, Luca Rampoldi, and Anthony J. Bleyer. Autosomal dominant tubulointerstitial kidney disease. Nature Reviews Disease Primers, 5:1-20, Sep 2019. URL: https://doi.org/10.1038/s41572-019-0109-9, doi:10.1038/s41572-019-0109-9. This article has 316 citations.

23. (wenzel2026autosomaldominanttubulointerstitial pages 2-3): Andrea Wenzel, Roman U. Müller, Florian Erger, and Bodo B. Beck. Autosomal dominant tubulointerstitial kidney disease – from a diagnostic desert to a more nuanced landscape of roses and thorns. Medizinische Genetik, 38(1):11-19, Feb 2026. URL: https://doi.org/10.1515/medgen-2026-2004, doi:10.1515/medgen-2026-2004. This article has 0 citations.

24. (knaup2026characterizationofthe pages 1-4): Karl X. Knaup, Karen Schneider, Hannah Schwarz, René Krüger, Andrea Wenzel, Florian Erger, Charlotte Sachse, Ursula Schlötzer-Schrehardt, Maike Büttner-Herold, Sonja Rehrl, Mario Schiffer, Bruno Hüttel, Bodo Beck, Kathrin Skoczynski, Bjoern Buchholz, Francesca Pasutto, Johannes Schödel, and Michael S. Wiesener. Characterization of the neoprotein muc1-fs in patient-derived cells with adtkd- <i>muc1</i>. Sep 2026. URL: https://doi.org/10.64898/2026.09.16.26363125, doi:10.64898/2026.09.16.26363125.

25. (NCT07903909 chunk 2): Gregory Papagregoriou. Effect of Cholecalciferol on Mucin-1 Levels in Urinary Extracelllular Vesicles in Individuals With Autosomal Dominant Tubulo-Interstitial Kidney Disease Due to MUC1 Mutations (ADTKD-MUC1). Gregory Papagregoriou. 2019. ClinicalTrials.gov Identifier: NCT07903909

26. (morais2023theroleof pages 29-31): ISA Morais. The role of genetic testing in the diagnosis and management of chronic kidney disease: pathway to tailored nephrology. Unknown journal, 2023.

## Artifacts

- [Edison artifact artifact-00](MUC1-Related_Autosomal_Dominant_Tubulointerstitial_Kidney_Disease-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000061 I have extracted the requested panels from Figure 1, which illustrate the localization of MUC1 wild-type versus MUC1-fs in human ki](MUC1-Related_Autosomal_Dominant_Tubulointerstitial_Kidney_Disease-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 18 |
| On topic | 11 |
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
| Terms named correctly | 0 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0020726` (1 mention) - the report calls it "MUC1-related autosomal dominant tubulointerstitial kidney disease"; MONDO calls it **tubulointerstitial kidney disease, autosomal dominant, 2**, and lists "MUC1-related autosomal dominant medullary cystic kidney disease" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:174000` (2 mentions)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.