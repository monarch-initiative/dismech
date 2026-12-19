---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-07T16:57:42.447969'
end_time: '2026-12-07T17:10:50.749360'
duration_seconds: 788.3
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Focal Facial Dermal Dysplasia Type I
  mondo_id: MONDO:0007627
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:136500
  synonyms: Brauer syndrome; FFDD type I; FFDD1; bitemporal aplasia cutis congenita;
    focal facial dermal dysplasia 1, Brauer type; focal facial dermal dysplasia type
    1
provider_config:
  trajectory_id: c43c2d95-7948-4881-8211-2c6c83048a21
  timeout: 7200
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: c43c2d95-7948-4881-8211-2c6c83048a21
trajectory_id: c43c2d95-7948-4881-8211-2c6c83048a21
answer_status: successful
citation_count: 35
reference_validation:
  total_references: 10
  verified: 8
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.2
  relevance_assessed: 8
  on_topic: 1
  unresolved_references:
  - DOI:10.1016/j.ajhg.2010.07.009
  - DOI:10.1002/9781119142812.ch134
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:136500
  - OMIM:227260
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Focal_Facial_Dermal_Dysplasia_Type_I-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Focal_Facial_Dermal_Dysplasia_Type_I-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: "## Context ID: pqac-00000034 Figure 1 presents a pedigree of a large\
    \ German family exhibiting focal facial dermal dysplasia (FFDD), also known as\
    \ Brauer\u2013Setleis"
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Focal Facial Dermal Dysplasia Type I
- **MONDO ID:** MONDO:0007627 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:136500
- **Synonyms:** Brauer syndrome; FFDD type I; FFDD1; bitemporal aplasia cutis congenita; focal facial dermal dysplasia 1, Brauer type; focal facial dermal dysplasia type 1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Focal Facial Dermal Dysplasia Type I** covering all of the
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

# Focal facial dermal dysplasia type I: disease-characteristics report

**The causal gene for focal facial dermal dysplasia type I (FFDD1, Brauer syndrome) is not known.** The disease specified by **MONDO:0007627 (focal facial dermal dysplasia type I)** and **OMIM:136500** is a congenital disorder chiefly recognized by depressed, scar-like skin lesions at the temples. Familial cases support autosomal-dominant inheritance. **TWIST2**, implicated in FFDD type III, and **CYP26C1**, implicated in FFDD type IV, must not be assigned as causal genes for this type-I entry. A 2025 subtype review still describes the genetic basis of types I and II as unknown; the disease-specific Open Targets query returns no associated targets. (OpenTargets Search: focal facial dermal dysplasia type 1, tukel2010homozygousnonsensemutations pages 1-3, oconnor2019ectodermaldysplasias pages 17-18, gnesotto2025focalfacialdermal pages 2-4)

**Evidence scope.** This is an *aggregated disease-level assessment* of published families, individual case reports, and classification resources, not an analysis of an individual’s electronic health record. Older publications sometimes combine Brauer and Setleis phenotypes under “focal facial dermal dysplasia” or “Brauer–Setleis syndrome,” and their labels are not always interchangeable with a present-day molecular subtype. That distinction limits how confidently additional findings can be attributed specifically to FFDD1. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, tukel2010homozygousnonsensemutations pages 1-3, gu2024sonographyoffocal pages 2-2)

The following table summarizes the most consequential evidence and subtype boundaries.

| Finding | Data and interpretation | Key study and URL |
|---|---|---|
| Core lesion | Congenital, usually bilateral temporal atrophic or scar-like depressions resembling forceps marks; type I generally lacks the marked facial dysmorphism of Setleis syndrome. (tukel2010homozygousnonsensemutations pages 1-3, gu2024sonographyoffocal pages 2-2) | Tukel et al., 2010, [DOI: 10.1016/j.ajhg.2010.07.009](https://doi.org/10.1016/j.ajhg.2010.07.009); Gu & Sebaratnam, 2024, [DOI: 10.1002/sono.12410](https://doi.org/10.1002/sono.12410) |
| Laterality | Lesions are usually bitemporal but can be unilateral; unilateral disease therefore does not exclude FFDD1. (tay1996focalfacialdermal pages 1-2, oconnor2019ectodermaldysplasias pages 17-18) | Tay et al., 1996, [DOI: 10.1046/j.1365-2133.1996.d01-1050.x](https://doi.org/10.1046/j.1365-2133.1996.d01-1050.x); O’Connor et al., 2019, [DOI: 10.1002/9781119142812.ch134](https://doi.org/10.1002/9781119142812.ch134) |
| Original Brauer kindred | Brauer’s 1929 Dutch-German pedigree reportedly contained 38 affected people among 155 relatives. This is a pedigree proportion, **not** a population prevalence estimate. (tay1996focalfacialdermal pages 1-2) | Brauer, 1929, summarized by Tay et al., 1996, [DOI: 10.1046/j.1365-2133.1996.d01-1050.x](https://doi.org/10.1046/j.1365-2133.1996.d01-1050.x) |
| Inheritance | Familial FFDD1 is predominantly autosomal dominant, with variable expressivity and incomplete penetrance reported in some kindreds. (graul‐neumann2009autosomaldominantinheritance pages 3-5, tukel2010homozygousnonsensemutations pages 1-3) | Graul-Neumann et al., 2009, [DOI: 10.1002/ajmg.a.32728](https://doi.org/10.1002/ajmg.a.32728); Tukel et al., 2010, [DOI: 10.1016/j.ajhg.2010.07.009](https://doi.org/10.1016/j.ajhg.2010.07.009) |
| 2009 family and nystagmus | Four affected relatives were clinically documented; 3/4 had congenital horizontal nystagmus, but without visual disturbance or fundus abnormality. This small-family fraction is not a generalizable disease frequency. The paper’s Figure 1 shows vertical transmission across five generations. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance media b75ab659) | Graul-Neumann et al., 2009, [DOI: 10.1002/ajmg.a.32728](https://doi.org/10.1002/ajmg.a.32728) |
| Histopathology | Reported lesions show epidermal and dermal thinning, absent adnexal structures, markedly reduced or absent subcutaneous tissue, and skeletal muscle lying unusually close to the epidermis. These findings support a congenital localized dermal-development defect. (tay1996focalfacialdermal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3) | Tay et al., 1996, [DOI: 10.1046/j.1365-2133.1996.d01-1050.x](https://doi.org/10.1046/j.1365-2133.1996.d01-1050.x); Tukel et al., 2010, [DOI: 10.1016/j.ajhg.2010.07.009](https://doi.org/10.1016/j.ajhg.2010.07.009) |
| Causal gene | No causal gene is established for FFDD1/Brauer syndrome; contemporary disease-target evidence likewise contains no associated target for MONDO:0007627. (OpenTargets Search: focal facial dermal dysplasia type 1, oconnor2019ectodermaldysplasias pages 17-18, gnesotto2025focalfacialdermal pages 2-4) | O’Connor et al., 2019, [DOI: 10.1002/9781119142812.ch134](https://doi.org/10.1002/9781119142812.ch134); Gnesotto et al., 2025, [DOI: 10.4081/dr.2025.10199](https://doi.org/10.4081/dr.2025.10199) |
| **TWIST2** is not an FFDD1 gene | Homozygous loss-of-function **TWIST2** variants were demonstrated in autosomal-recessive FFDD3/Setleis syndrome, not FFDD1. Assigning **TWIST2** to MONDO:0007627 would conflate distinct subtypes. (tukel2010homozygousnonsensemutations pages 1-3) | Tukel et al., 2010, [DOI: 10.1016/j.ajhg.2010.07.009](https://doi.org/10.1016/j.ajhg.2010.07.009) |
| **CYP26C1** is not an FFDD1 gene | Recessive **CYP26C1** loss-of-function variants cause FFDD4, whose lesions are preauricular rather than the characteristic temporal lesions of FFDD1. (slavotinek2013focalfacialdermal pages 1-2) | Slavotinek et al., 2013, [DOI: 10.1093/hmg/dds477](https://doi.org/10.1093/hmg/dds477) |
| 2024 sonography study | The first reported sonographic assessment of FFDD examined two siblings with **FFDD4**, not FFDD1. Its hyperechoic/hypoechoic dermal findings therefore cannot yet be treated as validated FFDD1 imaging characteristics. (gu2024sonographyoffocal pages 1-2, gu2024sonographyoffocal pages 2-2) | Gu & Sebaratnam, 2024, [DOI: 10.1002/sono.12410](https://doi.org/10.1002/sono.12410) |


*Table: Evidence table for MONDO:0007627 and OMIM 136500, emphasizing established FFDD1 findings and safeguards against conflating it with molecularly defined FFDD3 or FFDD4.*

## 1. Disease information and identifiers

**Definition and names.** FFDD1 is a rare, congenital focal facial developmental disorder. Its hallmark is one or more round or oval, smooth or wrinkled, sometimes discolored atrophic depressions over the temples—usually bilateral, occasionally unilateral. “Forceps marks” describes their appearance, not a demonstrated obstetric cause. Names used for this entry include **Brauer syndrome**, **Brauer type**, **FFDD1**, **bitemporal aplasia cutis congenita**, and **hereditary symmetrical aplastic naevi of the temples**. The 2019 pediatric-dermatology classification explicitly associates these names with OMIM:136500. (tay1996focalfacialdermal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3, oconnor2019ectodermaldysplasias pages 17-18)

**Database status.** MONDO:0007627 was resolved by the disease-specific Open Targets search. The supplied OMIM:136500 identifier agrees with the 2010 genetic paper and 2019 classification; **OMIM:227260** appearing in older, broader FFDD/Setleis literature should not replace the requested FFDD1 identifier. An FFDD1-specific Orphanet, ICD-10, ICD-11, or MeSH identifier was **not independently verified** in the retrieved evidence and is therefore not supplied. (OpenTargets Search: focal facial dermal dysplasia type 1, graul‐neumann2009autosomaldominantinheritance pages 1-3, tukel2010homozygousnonsensemutations pages 1-3, oconnor2019ectodermaldysplasias pages 17-18)

## 2. Etiology, risks, protective factors and environment

The strongest etiologic evidence is **familial transmission consistent with autosomal dominance**, rather than a specified variant or established molecular pathway. Brauer’s original kindred was reported to have 38 affected people among 155 relatives; the fraction describes that *selected family*, not population prevalence or penetrance. A later multigenerational family provided further evidence of vertical transmission. Sporadic presentations have also been described. Family history is therefore informative but its absence does not rule out the phenotype. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, tay1996focalfacialdermal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3)

**Genetic risks:** neither a pathogenic FFDD1 variant, a validated susceptibility locus, nor a modifier gene has been established. Some reported families have variable expression and incomplete penetrance, without a reliable numerical penetrance estimate. There are no validated protective alleles, founder variants, carrier frequencies, or consanguinity-associated risks *for FFDD1*. Puerto Rican consanguineous families carrying recessive **TWIST2** variants concern Setleis syndrome/FFDD3 instead. (graul‐neumann2009autosomaldominantinheritance pages 3-5, tukel2010homozygousnonsensemutations pages 1-3, gnesotto2025focalfacialdermal pages 2-4)

**Nongenetic factors:** no reproducible FFDD1-specific toxin, diet, smoking, alcohol, occupational exposure, infectious agent, protective behavior, or gene–environment interaction has been identified in the retrieved disease literature. Lesions have been described after uneventful pregnancies and without instrumental delivery, arguing against automatically treating a forceps-like *appearance* as evidence of forceps injury. An intrauterine insult remains a clinical differential for a congenital facial scar, not a demonstrated FFDD1 cause. No preventive effect should be inferred from the absence of an established exposure. (graul‐neumann2009autosomaldominantinheritance pages 1-3, tay1996focalfacialdermal pages 1-2, wells2001casereportfocal pages 1-2, gu2024sonographyoffocal pages 2-2)

## 3. Phenotypes and effects on functioning

The table separates **type-I-defining observations** from findings reported in larger, incompletely molecularly classified FFDD families. All frequencies other than the cited family counts are qualitative: published case series cannot supply population-level phenotype percentages. No specific HP identifier was independently verified; phenotype names below are suggested **HPO mapping targets**, not asserted CURIE assignments. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, tukel2010homozygousnonsensemutations pages 1-3, oconnor2019ectodermaldysplasias pages 17-18)

| Clinical feature and phenotype type | Onset, course, frequency and functional relevance |
|---|---|
| **Temporal atrophic/scar-like skin depressions** — defining physical sign | Present at birth; typically bilateral but sometimes unilateral, with variable size, number, pigmentation and smooth or wrinkled surface. Defects are described as fixed rather than episodic. Cosmetic visibility may matter, but FFDD1-specific quality-of-life scores are unavailable. Suggested HPO search concepts: bitemporal skin atrophy, aplasia cutis congenita, facial skin depression. (graul‐neumann2009autosomaldominantinheritance pages 3-5, tay1996focalfacialdermal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3, oconnor2019ectodermaldysplasias pages 17-18) |
| **Sparse lateral eyebrows and abnormal eyelashes** — hair/ocular-adnexal signs | Variable, congenital findings across broader FFDD pedigrees; reported examples include multiple upper-lid lash rows, absent lower lashes, inward-growing lashes and mild lower-lid ectropion. Inward-growing lashes scratched one affected man’s cornea and required removal. Suggested HPO concepts: sparse eyebrows, distichiasis, sparse or absent eyelashes, ectropion. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, oconnor2019ectodermaldysplasias pages 17-18) |
| **Localized reduced sweating and absent glands** — local functional/pathology findings | A classification describes scarce-to-absent sweat glands, localized hypohidrosis, and absent sebaceous glands in temporal defects; this is not evidence of generalized anhidrosis. Suggested HPO concept: focal hypohidrosis. (oconnor2019ectodermaldysplasias pages 17-18) |
| **Other facial or auricular changes** — variable signs, *not defining for isolated FFDD1* | A 2009 Brauer–Setleis-labeled family had upward-slanting/laterally sparse eyebrows, chin-region grooves, and low-set dysplastic ears with missing lobules; the authors described the ear finding as previously unreported. Pronounced periorbital or nasal dysmorphism favors considering types II/III rather than automatically extending the FFDD1 phenotype. Suggested HPO search concepts: low-set ear, abnormal ear morphology, chin cleft/groove. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, gu2024sonographyoffocal pages 2-2) |
| **Horizontal nystagmus** — possible, non-core ocular sign | Congenital in **3 of 4** examined affected people in *one* 2009 FFDD family; no visual disturbance or fundus abnormality was found in those examined. This is **not** an FFDD1 population frequency. Suggested HPO concept: horizontal nystagmus. (graul‐neumann2009autosomaldominantinheritance pages 1-3) |
| **Other organ anomalies** — rare, uncertain association | A 1996 **sporadic, ungenotyped FFDD** case had tetralogy of Fallot and an atrial septal defect. Its authors suspected a coincidental association; it must not be entered as a proven type-I cardiac manifestation. Nails were normal in that patient and nails and teeth are described as normal in an FFDD1 classification. (tay1996focalfacialdermal pages 1-2, oconnor2019ectodermaldysplasias pages 17-18) |

There is no identified FFDD1 behavioral or psychiatric syndrome, specific laboratory abnormality, or validated EQ-5D, SF-36, or other disease-specific quality-of-life dataset in the retrieved literature. Normal psychomotor development or intelligence was reported in examined members of one family; this does not establish a quantified prognosis for all affected individuals. (graul‐neumann2009autosomaldominantinheritance pages 1-3, tay1996focalfacialdermal pages 1-2)

## 4. Genetic and molecular information

**Causal gene/variants:** unknown. Consequently no FFDD1 **HGNC gene identifier**, pathogenic/likely pathogenic sequence variant, ACMG/AMP classification, gnomAD allele frequency, confirmed gain- or loss-of-function mechanism, or germline-versus-somatic assignment can responsibly be entered. A normal 46,XX conventional karyotype was documented in one affected girl; it does not exclude single-gene disease or submicroscopic variants. No specific FFDD1 structural abnormality, epigenetic signature or modifier has been demonstrated. (OpenTargets Search: focal facial dermal dysplasia type 1, graul‐neumann2009autosomaldominantinheritance pages 1-3, oconnor2019ectodermaldysplasias pages 17-18, gnesotto2025focalfacialdermal pages 2-4)

**Important exclusions, not FFDD1 annotations.** Tukel and colleagues demonstrated homozygous **TWIST2** nonsense variants **c.324C>T** and **c.486C>T**, producing truncated, unstable proteins in **FFDD3/Setleis syndrome**. Slavotinek and colleagues identified recessive **CYP26C1** variants—including **c.844_851dupCCATGCA** and **c.1433G>A**, reported to predict **p.Glu284fsX128** and **p.Arg478His**—in **preauricular FFDD4**. A **3.36-Mb 1p36.22–p36.21 duplication**, inherited from an unaffected father in a reported **FFDD3** case, illustrates copy-number heterogeneity and nonpenetrance *in that different subtype*. None establishes an FFDD1 causal variant. (slavotinek2013focalfacialdermal pages 1-2, lee2015setleissyndromedue pages 2-3, lee2015setleissyndromedue pages 1-2, tukel2010homozygousnonsensemutations pages 1-3)

**Evidence types:** the FFDD1 inheritance observations are **human clinical/pedigree evidence**; FFDD3 TWIST2 protein studies included **in-vitro** assays and an FFDD3-relevant **mouse** comparison; FFDD4 CYP26C1 studies included **human exome/genotype**, **in-vitro function** and **mouse expression** evidence. These mechanistic results cannot be transferred to FFDD1 merely because the diseases share facial lesions. (graul‐neumann2009autosomaldominantinheritance pages 1-3, slavotinek2013focalfacialdermal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3)

## 5. Environmental information

A congenital facial fusion-line defect is a developmental explanation proposed for the FFDD group; it is **not** evidence that any environmental agent caused FFDD1. No FFDD1-specific exposure, infection, toxicologic dose, lifestyle association or protective intervention was verified. Obtain pregnancy, delivery, trauma and family histories to evaluate alternatives, but do not infer causation solely from a forceps-mark-like lesion. (tay1996focalfacialdermal pages 1-2, wells2001casereportfocal pages 1-2, gu2024sonographyoffocal pages 2-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain — evidence-labeled:**

1. **An unidentified inherited developmental determinant** in some FFDD1 families **leads to** susceptibility to congenital focal facial lesions; the *mode of transmission is supported by pedigrees*, but the initiating gene, protein and molecular lesion remain **unknown**. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, gnesotto2025focalfacialdermal pages 2-4)
2. **Susceptibility during embryonic formation of the temporal facial region** is **inferred to lead to** localized abnormal development near the frontonasal–maxillary prominence junction. The fusion-line localization is a proposed FFDD-group model, **not a demonstrated FFDD1-specific cellular experiment**. (slavotinek2013focalfacialdermal pages 1-2, gu2024sonographyoffocal pages 2-2)
3. **Abnormal local skin development leads to** reduced dermal and epidermal tissue and skin appendages; histologic descriptions report thinning or loose connective tissue, loss of adnexa and little or no subcutaneous tissue. A neural-crest-migration explanation has been suggested but remains **inferred**, not proven for FFDD1. (slavotinek2013focalfacialdermal pages 1-2, tay1996focalfacialdermal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3)
4. **These focal tissue deficits result in** congenital atrophic, scar-like temporal depressions; **branch:** missing or sparse sweat and sebaceous glands **may result in** localized hypohidrosis and gland loss, while variable periocular/adnexal development **may result in** eyebrow and eyelash changes. The last two branches are phenotype-level associations, not mapped molecular pathways. (graul‐neumann2009autosomaldominantinheritance pages 1-3, tukel2010homozygousnonsensemutations pages 1-3, oconnor2019ectodermaldysplasias pages 17-18)

**Upstream versus downstream.** The unknown inherited determinant and embryonic patterning event are upstream hypotheses; observed tissue hypoplasia and congenital skin defects are downstream findings. There is **no validated FFDD1-specific Wnt, MAPK, mTOR, PI3K–AKT, retinoic-acid, metabolic, inflammatory, immune, apoptotic, epigenetic or biochemical causal pathway** in the retrieved evidence. In particular, **CYP26C1-dependent retinoic-acid metabolism belongs to FFDD4**, and TWIST2 transcription-factor dysfunction to FFDD3. Neither should be described as established type-I pathophysiology. (slavotinek2013focalfacialdermal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3, gnesotto2025focalfacialdermal pages 2-4)

**Candidate tissue/cell annotations, not demonstrated cellular targets:** facial epidermal keratinocytes, dermal fibroblasts, adnexal epithelial cells and subcutaneous adipose-lineage cells could be investigated because those structures are diminished histologically. Their disease-specific cell-type involvement has **not** been experimentally established; no CL or GO identifier is supplied without a verified lookup. FFDD1-specific transcriptomics, proteomics, metabolomics, lipidomics, single-cell or spatial analysis, multi-omics integration and CRISPR/RNAi screens were not identified. (slavotinek2013focalfacialdermal pages 1-2, tay1996focalfacialdermal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3)

## 7. Anatomical structures affected

The **primary site** is skin and underlying superficial tissue of one or both **temples**, sometimes extending toward the lateral eyebrow or below the eye. Relevant observed compartments include epidermis, dermis, skin appendages and subcutaneous tissue; in descriptions of bitemporal FFDD, markedly reduced fat can leave underlying muscle close to the epidermis. The eyes, eyelids and external ears may show additional findings in broader FFDD families. Systemic cardiovascular involvement is **not established for FFDD1** on the basis of one ungenotyped case. These are anatomical descriptions; specific UBERON, CL and GO cellular-component CURIEs were not independently verified and are not guessed. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, tay1996focalfacialdermal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3, oconnor2019ectodermaldysplasias pages 17-18)

## 8. Temporal development

**Onset is congenital:** the characteristic marks were noticed at or shortly after birth in documented cases. They can remain evident from infancy into adulthood, as illustrated by several generations examined in 2009. A 2024 report called FFDD skin lesions fixed, but its patients had **type IV**, so that statement is corroborative context rather than a type-I longitudinal study. No formal FFDD1 stages, rate of progression, remission rate, critical intervention window or prospective natural-history cohort was found. The biologically relevant vulnerability period is inferred to be embryonic facial development. (graul‐neumann2009autosomaldominantinheritance pages 1-3, gu2024sonographyoffocal pages 1-2, tay1996focalfacialdermal pages 1-2, wells2001casereportfocal pages 1-2, gu2024sonographyoffocal pages 2-2)

## 9. Inheritance and population

Familial FFDD1 is **usually described as autosomal dominant**, with variable expressivity and reports of incomplete penetrance; **sporadic** patients occur. The 2009 study clinically documented four affected relatives, three with nystagmus, in a larger pedigree. Its Figure 1 depicts multigenerational transmission; no penetrance percentage can be calculated from it because genotypes of phenotypically unaffected relatives are unknown. The historical **38/155** count is likewise a family observation, **not** an incidence or prevalence estimate. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, tay1996focalfacialdermal pages 1-2, graul‐neumann2009autosomaldominantinheritance media b75ab659)

No verified FFDD1 population incidence, prevalence per 100,000, sex ratio, age distribution beyond congenital onset, ethnicity-specific rate, geographic variant distribution, genetic anticipation, germline-mosaicism rate, founder effect, carrier frequency or reproductive-risk estimate adjusted for penetrance is available. Evidence for a founder effect in Puerto Rican *Setleis/FFDD3* families must not be reassigned to FFDD1. (graul‐neumann2009autosomaldominantinheritance pages 3-5, tukel2010homozygousnonsensemutations pages 1-3)

## 10. Diagnostics and differential diagnosis

**Clinical assessment is primary:** document congenital onset; location, number, laterality and morphology of temporal lesions; family photographs/pedigree; eyebrows, eyelashes, eyelids, ears and other dysmorphism; and examination for findings requiring ophthalmic assessment. In the 2009 family, examination identified horizontal nystagmus in three of four affected people, and inward-growing lashes caused corneal irritation in one. Lesions alone usually distinguish a typical isolated Brauer phenotype more readily than laboratory chemistry. No validated FFDD1-specific blood, urine, enzyme, serum biomarker, functional test, electrophysiology test or formal diagnostic scoring system was identified. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, tukel2010homozygousnonsensemutations pages 1-3, gu2024sonographyoffocal pages 2-2)

**Biopsy, if diagnostic uncertainty warrants it,** may document epidermal/dermal thinning and loss of adnexal structures; histology is supportive rather than a molecularly specific test. **Differentials** include aplasia cutis congenita, congenital morphea, sebaceous nevus, preauricular pits/tags and congenital/intrauterine scarring. **FFDD4** favors preauricular rather than temporal lesions; the more extensive facial changes of **FFDD3/Setleis** warrant a distinct molecular evaluation. The reported 2024 noninvasive sonography found focal dermal abnormalities in two **FFDD4** siblings; its diagnostic performance for FFDD1 remains **unvalidated**. (krathen2008focalpreauriculardermal pages 1-2, tay1996focalfacialdermal pages 1-2, gu2024sonographyoffocal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3, gu2024sonographyoffocal pages 2-2)

**Genetic testing:** no established type-I gene permits confirmatory single-gene testing, a validated FFDD1 variant assay, or molecular cascade testing. Referral for clinical genetics and consideration of a broader phenotype-directed panel, exome or genome sequencing may be reasonable **when marked additional abnormalities, an atypical family history or a different syndromic diagnosis is suspected**; this is a proposed diagnostic approach, not proven test yield for FFDD1. Test **TWIST2** when the differential genuinely includes Setleis/FFDD3, or **CYP26C1** when it includes preauricular FFDD4—not as stand-alone molecular confirmation of OMIM:136500. Chromosomal microarray may be considered for additional anomalies suggestive of a copy-number syndrome; the reported 1p36 duplication was **FFDD3**, and a normal routine karyotype in one FFDD patient did not identify an FFDD1 cause. No FFDD1 indication for FISH, mitochondrial testing, repeat-expansion testing, RNA sequencing, liquid biopsy or newborn population screening was found. (graul‐neumann2009autosomaldominantinheritance pages 1-3, lee2015setleissyndromedue pages 2-3, lee2015setleissyndromedue pages 1-2, tukel2010homozygousnonsensemutations pages 1-3, gnesotto2025focalfacialdermal pages 2-4)

## 11. Outcomes and prognosis

Most descriptions emphasize cutaneous/facial findings, with normal psychomotor development reported in the documented 2009 family and normal development after cardiac treatment in the separate 1996 ungenotyped case. Visible lesions can be persistent; aberrant lashes may injure the cornea and warrant treatment. A single patient’s surgically corrected heart defect **cannot establish** a disease-specific mortality or cardiac risk: the reporting authors suspected coincidence. No robust FFDD1-specific survival, life-expectancy, mortality, disability, quality-of-life, recovery-rate or prognostic-biomarker estimate was found. Do not infer these statistics from clinically different FFDD subtypes. (graul‐neumann2009autosomaldominantinheritance pages 1-3, tay1996focalfacialdermal pages 1-2)

## 12. Treatment and real-world care

**There is no established molecular cure or FFDD1-specific drug.** Practical care is individualized: clinical diagnosis and reassurance when lesions are isolated; evaluation of ocular symptoms; and **removal of inward-growing eyelashes when they scratch the cornea**, as reported in the 2009 family. Cosmetic dermatologic/plastic-surgical consultation may be discussed if appearance causes distress, but a type-I-specific procedure, success rate, timing or adverse-event profile was not established by the reviewed studies. The 1996 child’s shunt and later repair treated his *individual congenital heart defects*, **not FFDD1 itself**. (graul‐neumann2009autosomaldominantinheritance pages 1-3, tay1996focalfacialdermal pages 1-2, gnesotto2025focalfacialdermal pages 2-4)

No FFDD1-directed gene, cell, RNA, targeted, immunologic, combination or pharmacogenomic therapy; controlled treatment response rate; or relevant registered interventional trial was identified by the searches. The 2024 family offered counseling and declined genetic testing because it would not change care, but that example belongs to **FFDD4**. No NCIT intervention CURIE is assigned without an independently verified term lookup. (gu2024sonographyoffocal pages 1-2, gu2024sonographyoffocal pages 2-2, gnesotto2025focalfacialdermal pages 2-4)

## 13. Prevention and counseling

**Primary prevention:** without a confirmed gene or modifiable cause, there is no evidence-based FFDD1-specific vaccine, prophylactic medicine, diet or exposure restriction. **Secondary/tertiary prevention:** early recognition helps direct the differential diagnosis and examination for ocular problems; treating problematic eyelashes can prevent continuing corneal irritation. In familial presentations, offer genetic counseling about the observed autosomal-dominant pattern, variable expression and uncertain penetrance, emphasizing that recurrence probabilities cannot be refined by a known FFDD1 genotype. There is no validated general-population newborn, carrier or prenatal screening program for this entity. A family-specific prenatal or preimplantation molecular assay cannot currently be based on a known FFDD1 causal variant. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, tukel2010homozygousnonsensemutations pages 1-3, gnesotto2025focalfacialdermal pages 2-4)

## 14. Naturally occurring disease in other species

No verified spontaneous nonhuman occurrence of **FFDD1 itself**, veterinary breed association, naturally occurring orthologous FFDD1 variant, cross-species transmission or zoonotic potential was found. The disorder is characterized as an inherited *human developmental* condition, not an infection. With no causal FFDD1 gene, an FFDD1 ortholog cannot be annotated. The human evidence concerns people; no nonhuman NCBITaxon or breed-ontology identifier is asserted without verification. (graul‐neumann2009autosomaldominantinheritance pages 1-3, tukel2010homozygousnonsensemutations pages 1-3, gnesotto2025focalfacialdermal pages 2-4)

## 15. Model organisms and advanced research

**No validated genetic animal, cellular, organoid or induced model of FFDD1** was identified. A relevant but *different-disease* comparison is the **Twist2-knockout mouse** reported alongside patients with recessive **FFDD3/Setleis syndrome**: the investigators described bitemporal/eye-region changes and decreased eyelash follicles or absent Meibomian glands, supporting conserved TWIST2 function in *that subtype*. It does **not** reproduce a demonstrated FFDD1 genotype or validate TWIST2 as an FFDD1 gene. Mouse **Cyp26c1** expression along facial fusion lines was investigated for **FFDD4** and likewise is not an FFDD1 model. No FFDD1-specific knockout, knock-in, humanized line, iPSC model, single-cell atlas or functional-genomics screen was identified. (slavotinek2013focalfacialdermal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3, gnesotto2025focalfacialdermal pages 2-4)

## Recent research and evidence excerpts

**2023–2024 appraisal.** The pertinent **2024** Gu–Sebaratnam case series was the **first reported sonographic characterization of any FFDD**, but explicitly enrolled **two siblings diagnosed with type IV**, not type I. Its four-month-old boy had hyperechoic dermal lesions and its four-year-old girl had hypoechoic lesions; neither finding can currently be cataloged as an FFDD1 biomarker. The **2025** type-IV series reiterates that the genes for FFDD types I and II remain unknown. No retrieved 2023–2024 primary study established an FFDD1 causal gene, prospective natural history or validated treatment. (gu2024sonographyoffocal pages 1-2, gu2024sonographyoffocal pages 2-2, gnesotto2025focalfacialdermal pages 2-4)

**Exact excerpts from accessible primary-study abstracts/summaries** illustrate the level of support:

* Graul-Neumann *et al.* (2009; **human family**) write: “**No gene defects or gene loci for FFDD are known to date**,” and describe “**a large multi-generational German family**.” This is a statement from **2009**, not proof that all FFDD subtypes remain unexplained today. [DOI: 10.1002/ajmg.a.32728](https://doi.org/10.1002/ajmg.a.32728). (graul‐neumann2009autosomaldominantinheritance pages 1-3)
* Tukel *et al.* (2010; **human genetics/in-vitro/mouse comparison**) state: “**Homozygous TWIST2 nonsense mutations, c.324C>T and c.486C>T, were identified**”; their study explicitly addresses **autosomal-recessive Setleis syndrome, type III**. [DOI: 10.1016/j.ajhg.2010.07.009](https://doi.org/10.1016/j.ajhg.2010.07.009). (tukel2010homozygousnonsensemutations pages 1-3)
* Tay *et al.* (1996; **human case**) report a patient with “**bitemporal defects, laterally deficient eyebrows, absent lower eyelashes**” and tetralogy of Fallot, while noting in their discussion that they suspected the heart association was coincidental. [DOI: 10.1046/j.1365-2133.1996.d01-1050.x](https://doi.org/10.1046/j.1365-2133.1996.d01-1050.x). (tay1996focalfacialdermal pages 1-2)
* Slavotinek *et al.* (2013; **human exome/in-vitro/mouse-expression study**) conclude: “**FFDD Type IV results from the loss of function mutations in CYP26C1**.” This is a subtype-specific result, **not** FFDD1 evidence. [DOI: 10.1093/hmg/dds477](https://doi.org/10.1093/hmg/dds477). (slavotinek2013focalfacialdermal pages 1-2)

**Reference/annotation policy.** Linked DOIs above provide primary-article URLs and publication years; exact PMIDs were **not available or verified** in the retrieved records and have intentionally not been invented. The verified disease ontology assignment is **MONDO:0007627 (focal facial dermal dysplasia type I)**. HPO, GO, CL, UBERON, CHEBI, NCIT, HGNC and NCBITaxon numerical CURIEs were not independently retrievable here; the report therefore gives human-readable mapping concepts where informative rather than risking incorrect ontology labels or identifiers. (OpenTargets Search: focal facial dermal dysplasia type 1, graul‐neumann2009autosomaldominantinheritance pages 1-3, slavotinek2013focalfacialdermal pages 1-2, tukel2010homozygousnonsensemutations pages 1-3, oconnor2019ectodermaldysplasias pages 17-18)

References

1. (OpenTargets Search: focal facial dermal dysplasia type 1): Open Targets Query (focal facial dermal dysplasia type 1, 0 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (tukel2010homozygousnonsensemutations pages 1-3): Turgut Tukel, Dražen Šošić, Lihadh I. Al-Gazali, Mónica Erazo, Jose Casasnovas, Hector L. Franco, James A. Richardson, Eric N. Olson, Carmen L. Cadilla, and Robert J. Desnick. Homozygous nonsense mutations in twist2 cause setleis syndrome. American journal of human genetics, 87 2:289-96, Aug 2010. URL: https://doi.org/10.1016/j.ajhg.2010.07.009, doi:10.1016/j.ajhg.2010.07.009. This article has 83 citations and is from a highest quality peer-reviewed journal.

3. (oconnor2019ectodermaldysplasias pages 17-18): Cathal O'Connor, Yuka Asai, and Alan D. Irvine. Ectodermal dysplasias. Harper's Textbook of Pediatric Dermatology, pages 1629-1705, Nov 2019. URL: https://doi.org/10.1002/9781119142812.ch134, doi:10.1002/9781119142812.ch134. This article has 0 citations.

4. (gnesotto2025focalfacialdermal pages 2-4): Laura Gnesotto, Mario Cutrone, Giuseppe Ruggiero, Carla Morando, Anna Belloni Fortina, Annalisa Patrizi, Luigi Naldi, and Andrea Sechi. Focal facial dermal dysplasia type iv: a case series. Dermatology reports, Apr 2025. URL: https://doi.org/10.4081/dr.2025.10199, doi:10.4081/dr.2025.10199. This article has 0 citations.

5. (graul‐neumann2009autosomaldominantinheritance pages 1-3): Luitgard M. Graul‐Neumann, Karola M. Stieler, Ulrike Blume‐Peytavi, and Andreas Tzschach. Autosomal dominant inheritance in a large family with focal facial dermal dysplasia (brauer–setleis syndrome). American Journal of Medical Genetics Part A, 149A:746-750, Apr 2009. URL: https://doi.org/10.1002/ajmg.a.32728, doi:10.1002/ajmg.a.32728. This article has 18 citations.

6. (graul‐neumann2009autosomaldominantinheritance pages 3-5): Luitgard M. Graul‐Neumann, Karola M. Stieler, Ulrike Blume‐Peytavi, and Andreas Tzschach. Autosomal dominant inheritance in a large family with focal facial dermal dysplasia (brauer–setleis syndrome). American Journal of Medical Genetics Part A, 149A:746-750, Apr 2009. URL: https://doi.org/10.1002/ajmg.a.32728, doi:10.1002/ajmg.a.32728. This article has 18 citations.

7. (gu2024sonographyoffocal pages 2-2): Yaron Gu and Deshan Frank Sebaratnam. Sonography of focal facial dermal dysplasia. Sonography, 11:375-377, Feb 2024. URL: https://doi.org/10.1002/sono.12410, doi:10.1002/sono.12410. This article has 1 citations.

8. (tay1996focalfacialdermal pages 1-2): Y.-K. TAY, J.G. MORELLI, and W.L. WESTON. Focal facial dermal dysplasia: report of a case with associated cardiac defects. British Journal of Dermatology, 135:607-608, Oct 1996. URL: https://doi.org/10.1046/j.1365-2133.1996.d01-1050.x, doi:10.1046/j.1365-2133.1996.d01-1050.x. This article has 9 citations and is from a highest quality peer-reviewed journal.

9. (graul‐neumann2009autosomaldominantinheritance media b75ab659): Luitgard M. Graul‐Neumann, Karola M. Stieler, Ulrike Blume‐Peytavi, and Andreas Tzschach. Autosomal dominant inheritance in a large family with focal facial dermal dysplasia (brauer–setleis syndrome). American Journal of Medical Genetics Part A, 149A:746-750, Apr 2009. URL: https://doi.org/10.1002/ajmg.a.32728, doi:10.1002/ajmg.a.32728. This article has 18 citations.

10. (slavotinek2013focalfacialdermal pages 1-2): A. Slavotinek, P. Mehrotra, I. Nazarenko, P. Tang, Richard Lao, D. Cameron, Ben C Li, Catherine J. Chu, Christopher M. Chou, A. Marqueling, Mani Yahyavi, K. Cordoro, I. Frieden, T. Glaser, T. Prescott, M. Morren, K. Devriendt, P. Kwok, M. Petkovich, and R. Desnick. Focal facial dermal dysplasia, type iv, is caused by mutations in cyp26c1. Human molecular genetics, 22 4:696-703, Feb 2013. URL: https://doi.org/10.1093/hmg/dds477, doi:10.1093/hmg/dds477. This article has 48 citations and is from a domain leading peer-reviewed journal.

11. (gu2024sonographyoffocal pages 1-2): Yaron Gu and Deshan Frank Sebaratnam. Sonography of focal facial dermal dysplasia. Sonography, 11:375-377, Feb 2024. URL: https://doi.org/10.1002/sono.12410, doi:10.1002/sono.12410. This article has 1 citations.

12. (wells2001casereportfocal pages 1-2): Jennifer M Wells and David Weedon. Case report focal facial dermal dysplasia or aplasia cutis congenita: a case with a hair collar. Australasian Journal of Dermatology, 42:129-131, May 2001. URL: https://doi.org/10.1046/j.1440-0960.2001.00496.x, doi:10.1046/j.1440-0960.2001.00496.x. This article has 21 citations and is from a peer-reviewed journal.

13. (lee2015setleissyndromedue pages 2-3): Beom Hee Lee, Christos Kasparis, Brenden Chen, Hui Mei, Lisa Edelmann, Celia Moss, David D Weaver, and Robert J Desnick. Setleis syndrome due to inheritance of the 1p36.22p36.21 duplication: evidence for lack of penetrance. Journal of Human Genetics, 60(11):717-722, Aug 2015. URL: https://doi.org/10.1038/jhg.2015.103, doi:10.1038/jhg.2015.103. This article has 14 citations and is from a peer-reviewed journal.

14. (lee2015setleissyndromedue pages 1-2): Beom Hee Lee, Christos Kasparis, Brenden Chen, Hui Mei, Lisa Edelmann, Celia Moss, David D Weaver, and Robert J Desnick. Setleis syndrome due to inheritance of the 1p36.22p36.21 duplication: evidence for lack of penetrance. Journal of Human Genetics, 60(11):717-722, Aug 2015. URL: https://doi.org/10.1038/jhg.2015.103, doi:10.1038/jhg.2015.103. This article has 14 citations and is from a peer-reviewed journal.

15. (krathen2008focalpreauriculardermal pages 1-2): Michael S. Krathen, Misha Rosenbach, Albert C. Yan, and Glen H. Crawford. Focal preauricular dermal dysplasia: report of two cases and a review of literature. Pediatric Dermatology, 25:344-348, May 2008. URL: https://doi.org/10.1111/j.1525-1470.2008.00679.x, doi:10.1111/j.1525-1470.2008.00679.x. This article has 11 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Focal_Facial_Dermal_Dysplasia_Type_I-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000034 Figure 1 presents a pedigree of a large German family exhibiting focal facial dermal dysplasia (FFDD), also known as Brauer–Setleis](Focal_Facial_Dermal_Dysplasia_Type_I-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| References weighed for topical relevance | 8 |
| On topic | 1 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2010.07.009` (15 mentions) - Identifier did not resolve to a record
- `DOI:10.1002/9781119142812.ch134` (9 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:136500` (4 mentions)
- `OMIM:227260` (1 mention)

1 of 3 terms resolved to a current term; the rest could not be looked up either way.