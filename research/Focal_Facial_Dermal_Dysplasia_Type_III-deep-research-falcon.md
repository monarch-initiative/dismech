---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-07T16:57:42.727469'
end_time: '2026-12-07T17:11:50.098777'
duration_seconds: 847.37
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Focal Facial Dermal Dysplasia Type III
  mondo_id: MONDO:0009203
  category: Mendelian
  causal_genes: TWIST2
  omim_id: OMIM:227260
  synonyms: FFDD type III; FFDD3; Setleis syndrome; focal facial dermal dysplasia
    3, Setleis type
provider_config:
  trajectory_id: 619dc910-b0ef-4567-a450-129e9643c47e
  timeout: 7200
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 619dc910-b0ef-4567-a450-129e9643c47e
trajectory_id: 619dc910-b0ef-4567-a450-129e9643c47e
answer_status: successful
citation_count: 46
reference_validation:
  total_references: 11
  verified: 10
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.091
  quotes_checked: 1
  quotes_valid: 1
  quotes_not_checkable: 2
  relevance_assessed: 10
  on_topic: 3
  unresolved_references:
  - DOI:10.1093/hmg/dds477
  needs_review: true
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
  path: Focal_Facial_Dermal_Dysplasia_Type_III-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Focal_Facial_Dermal_Dysplasia_Type_III-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000033 I have extracted Table 1, titled ''Phenotypic
    Similarities of Setleis Syndrome Patients and Twist2 Knockout Mice'', from page
    6 of th'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Focal Facial Dermal Dysplasia Type III
- **MONDO ID:** MONDO:0009203 (if available)
- **Causal gene(s):** TWIST2
- **OMIM:** OMIM:227260
- **Synonyms:** FFDD type III; FFDD3; Setleis syndrome; focal facial dermal dysplasia 3, Setleis type
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Focal Facial Dermal Dysplasia Type III** covering all of the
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

# Disease-characteristics report: focal facial dermal dysplasia type III

**Focal facial dermal dysplasia type III (FFDD3), or Setleis syndrome, is principally a congenital disorder caused by biallelic pathogenic variants in *TWIST2*.** Its defining manifestations are bilateral, scar-like temporal depressions and characteristic eyelash, eyebrow, and facial abnormalities. The matched identifiers are **MONDO:0009203 (focal facial dermal dysplasia type III)** and **OMIM:227260**. Importantly, a similar FFDD3 phenotype also occurs with certain chromosome 1p36 duplications or triplications *without* an identified TWIST2 coding variant; these are a distinct, incompletely explained genetic mechanism. The information below derives from published families, individual case reports, laboratory studies, and aggregated disease–gene resources—not a patient-level electronic-health-record dataset. (OpenTargets Search: Setleis syndrome-TWIST2, tukel2010homozygousnonsensemutations pages 1-3, crespo2021expressionprofilingidentifies pages 1-2)

**Scope and evidence quality.** The original gene-discovery paper appeared on **13 August 2010** ([Tukel et al., DOI:10.1016/j.ajhg.2010.07.009; PMID:20691403](https://pubmed.ncbi.nlm.nih.gov/20691403/)); the most directly relevant recent mechanistic experiment appeared on **30 August 2023** ([Casasnovas-Nieves et al., DOI:10.3390/genes14091733](https://doi.org/10.3390/genes14091733)). A **2024** sonography report studied **FFDD type IV**, not TWIST2-associated FFDD3, and its imaging findings must not be reassigned to this disease. The evidence hierarchy and its limitations are summarized below. (OpenTargets Search: Setleis syndrome-TWIST2, tukel2010homozygousnonsensemutations pages 1-3, casasnovasnieves2023mechanismsofregulation pages 1-2, gu2024sonographyoffocal pages 1-2, slavotinek2013focalfacialdermal pages 1-2)

| Evidence category | Validated finding | Limits |
|---|---|---|
| Human genotype–phenotype: biallelic **TWIST2** (2010) | Homozygous truncating variants p.Gln65Ter and p.Gln119Ter segregated with autosomal-recessive FFDD3 in consanguineous Arab and Puerto Rican families, respectively. Mutant transcripts/proteins were reduced or unstable, and DNA binding was lost or impaired. [Tukel et al., 13 Aug 2010](https://doi.org/10.1016/j.ajhg.2010.07.009) (tukel2010homozygousnonsensemutations pages 1-3, tukel2010homozygousnonsensemutations pages 3-6, tukel2010homozygousnonsensemutations pages 6-7) | Nucleotide numbering differs among transcript references: the original paper reported c.324C>T and c.486C>T, whereas later literature used c.193C>T and c.355C>T for the same protein stops. Five additional FFDD/Setleis cases lacked causal **TWIST2** variants, demonstrating heterogeneity; penetrance was reported as complete only within the two mapped families. |
| Human structural-variant etiology: chromosome 1p36 | FFDD3 can also accompany duplication/triplication of 1p36.22–p36.21. A 2015 patient had a 3.36-Mb duplication inherited from an unaffected father, establishing incomplete penetrance for that CNV mechanism. A 2025 infant had a 3.04-Mb 1p36.23–p36.22 triplication with classic facial findings plus hearing and cardiac abnormalities. [Lee et al., 27 Aug 2015](https://doi.org/10.1038/jhg.2015.103); [Ardila Castillo et al., Apr 2025](https://doi.org/10.7241/ourd.20252.20) (crespo2021expressionprofilingidentifies pages 1-2, crespo2021expressionprofilingidentifies pages 3-4, castillo2025focalfacialdermal pages 1-2, castillo2025focalfacialdermal pages 2-2) | The causal dosage-sensitive gene remains unresolved; **DRAXIN** interference with WNT/neural-crest biology is a hypothesis. CNV-associated developmental or cardiac findings must not be assumed for biallelic-**TWIST2** disease. The 2025 evidence is a single case. |
| Patient fibroblasts and promoter assays: **POSTN** (2011) | **POSTN** expression was decreased in Q119X patient fibroblasts. Wild-type TWIST2 activated the POSTN promoter and was associated with promoter histone H3 acetylation; Q119X still localized to the nucleus, dimerized and bound DNA but did not significantly transactivate POSTN. [Franco et al., Oct 2011](https://doi.org/10.1016/j.biocel.2011.07.003) (franco2011nonsensemutationsof pages 1-2, franco2011nonsensemutationsof pages 2-4, franco2011nonsensemutationsof pages 4-5) | Patient-cell and in-vitro mechanistic evidence—not proof that reduced periostin alone causes the human lesions. The proposed effects on extracellular-matrix organization and soft tissues remain contributory rather than fully causal. |
| Patient fibroblasts and reporter/EMSA assays: **CHRDL1–BMP** model (2023) | **CHRDL1**, encoding a BMP2/4 antagonist, was reported as 74-fold upregulated in Q119X patient dermal fibroblasts. Wild-type TWIST2 competed with ADD1/SREBP1c and blocked CHRDL1 reporter activation; Q119X did not, while its overexpression increased reporter activity. [Casasnovas-Nieves et al., 30 Aug 2023](https://doi.org/10.3390/genes14091733) (casasnovasnieves2023mechanismsofregulation pages 1-2, casasnovasnieves2023mechanismsofregulation pages 2-3, casasnovasnieves2023mechanismsofregulation pages 25-26) | The downstream chain—excess CHRDL1 → reduced BMP4–SMAD signaling → altered craniofacial cell migration/differentiation—is a biologically plausible model, not demonstrated in affected human embryonic tissue. Reporter assays and cultured fibroblasts may not reproduce developmental dosage or cell context. |
| Model organism: **Twist2**-null mouse (2010) | Mixed 129/C57 knockout mice phenocopied major human findings: bilateral alopecic/dermal lesions, sparse or absent eyelashes, absent or hypoplastic Meibomian glands, thin hypoplastic dermis, loss of appendages/subcutaneous fat, abnormal snout and chin. On a 129 background, knockout mice developed inflammatory cachexia and died within days after birth. [Tukel et al., 13 Aug 2010](https://doi.org/10.1016/j.ajhg.2010.07.009) (tukel2010homozygousnonsensemutations pages 3-6, tukel2010homozygousnonsensemutations pages 6-7, tukel2010homozygousnonsensemutations media ea67503d) | Phenotype and survival are strongly background-dependent. Neonatal inflammatory mortality has not been established as part of human FFDD3. Neural-crest-specific deletion did not reproduce the lesions, supporting—but not conclusively proving—a cranial dermal-mesenchyme mechanism. |
| Exclusion guardrail: 2024 sonography report | The 2024 sonographic case series examined congenital **preauricular** FFDD type IV lesions, not bitemporal TWIST2-associated FFDD3. [Gu and Sebaratnam, 2024](https://doi.org/10.1002/sono.12410) (gu2024sonographyoffocal pages 1-2, gu2024sonographyoffocal pages 2-3) | Its ultrasound findings and reported case counts must not be assigned to FFDD3. FFDD IV is generally associated with **CYP26C1** and anatomically distinct maxillary–mandibular fusion-line lesions. (slavotinek2013focalfacialdermal pages 1-2) |


*Table: Evidence supporting TWIST2-associated FFDD3 and its alternative 1p36 copy-number mechanism, with explicit distinctions between human, cellular, and mouse findings. The final row prevents misattribution of recent FFDD type IV sonography data to FFDD3.*

## 1. Disease information

**Definition and names.** Setleis syndrome, FFDD type III, FFDD3, and “focal facial dermal dysplasia 3, Setleis type” refer to the clinically recognizable bitemporal-lesion syndrome. The original report calls the lesions “bitemporal scar-like lesions that resemble forceps marks”; that descriptive appearance does **not** imply obstetric-forceps injury. FFDD type IV instead involves **preauricular** lesions and is associated with *CYP26C1*; TWIST1-related craniosynostosis and dominant *TWIST2*-related ablepharon–macrostomia/Barber–Say syndromes are also separate diagnoses. (tukel2010homozygousnonsensemutations pages 1-3, casasnovasnieves2023mechanismsofregulation pages 1-2, slavotinek2013focalfacialdermal pages 1-2, kim2017localizedtwist1and pages 1-2)

**Identifiers and data provenance.** The supplied MONDO identifier was corroborated by an Open Targets disease–target record linking MONDO_0009203 to *TWIST2*; the original clinical and molecular literature identifies OMIM **227260**. A disease-specific Orphanet number, distinct ICD-10/ICD-11 or MeSH identifier, and validated HGNC identifier were **not verified** from the accessible evidence; no such codes are assigned here. Open Targets lists five association-evidence records, which are database records, **not five affected patients**. (OpenTargets Search: Setleis syndrome-TWIST2, tukel2010homozygousnonsensemutations pages 1-3)

## 2. Etiology and risk/protective factors

**Established cause.** Homozygous *TWIST2* nonsense variants segregated with disease in consanguineous Puerto Rican and Arab families. *TWIST2* encodes a basic helix–loop–helix transcription factor required for normal facial dermal development. Separately, overlapping chromosome **1p36.22–p36.21** duplications/triplications have been reported in clinically diagnosed FFDD3. These findings establish genetic heterogeneity: a person with the phenotype need not have a detectable *TWIST2* coding variant. (tukel2010homozygousnonsensemutations pages 1-3, tukel2010homozygousnonsensemutations pages 3-6, crespo2021expressionprofilingidentifies pages 1-2)

**Risk context.** Family history of an affected sibling and parental consanguinity increase the chance of identifying a biallelic variant; consanguinity is not required for every FFDD3 phenotype. A 2015 report described a **3.36-Mb** 1p36 duplication transmitted by an unaffected father, demonstrating that penetrance can differ markedly for the copy-number mechanism. No disease-specific environmental toxin, infection, nutritional exposure, sex-related susceptibility, protective allele, protective diet, or demonstrated gene–environment interaction was identified. Mouse strain strongly modifies the consequences of *Twist2* knockout, but that observation does not identify a corresponding human modifier. (tukel2010homozygousnonsensemutations pages 1-3, tukel2010homozygousnonsensemutations pages 3-6, crespo2021expressionprofilingidentifies pages 1-2, casasnovasnieves2023mechanismsofregulation pages 2-3)

## 3. Phenotypes

The following are **clinical signs**, except where explicitly noted. Reports describe congenital lesions and dysmorphism, but do not establish population-representative percentages, validated severity scales, or reliable per-feature frequencies. The descriptors “defining,” “reported,” and “occasional” should **not** be converted to numeric HPO frequencies. Definitive HPO CURIEs could not be checked in the accessible sources; proposed ontology concepts are named without fabricated identifiers. (tukel2010homozygousnonsensemutations pages 1-3, crespo2021expressionprofilingidentifies pages 1-2, casasnovasnieves2023mechanismsofregulation pages 1-2)

| Phenotype and proposed HPO concept to verify | Onset, course, frequency and functional relevance |
|---|---|
| **Bilateral temporal scar-like depressions/atrophic plaques**; temporal skin aplasia or atrophy | Congenital, defining clinical feature; generally a fixed developmental lesion, not an acquired progressive scar. Histologic loss of dermal/subcutaneous structures is documented. Cosmetic and psychosocial burden is plausible but unmeasured in disease-specific quality-of-life studies. (tukel2010homozygousnonsensemutations pages 1-3, tukel2010homozygousnonsensemutations pages 6-7, crespo2021expressionprofilingidentifies pages 1-2) |
| **Sparse or absent lower eyelashes; multiple upper-eyelash rows (distichiasis); deficient Meibomian glands**; eyelash abnormality, distichiasis, Meibomian-gland aplasia | Congenital, characteristic but not quantified across an unbiased cohort. The anatomy warrants ophthalmic assessment; a particular rate of ocular-surface disease is not established. (tukel2010homozygousnonsensemutations pages 1-3, tukel2010homozygousnonsensemutations pages 6-7, crespo2021expressionprofilingidentifies pages 1-2) |
| **Sparse, upward-slanting lateral eyebrows; low frontal hairline; unusual hair whorls or sparse hair**; eyebrow abnormality, low anterior hairline, sparse hair | Congenital/early childhood clinical signs; variable expression, no dependable percentages. (tukel2010homozygousnonsensemutations pages 6-7, crespo2021expressionprofilingidentifies pages 1-2) |
| **Loose or wrinkled facial skin, periorbital puffiness, flattened bridge/bulbous nasal tip, prominent lips, chin cleft/groove and sometimes cheek dimples**; abnormal facial skin, bulbous nose, prominent lip, cleft chin | Congenital dysmorphic features with variable expression; facial appearance can be described as “aged” or “leonine.” No standardized severity or quality-of-life dataset was identified. (tukel2010homozygousnonsensemutations pages 1-3, crespo2021expressionprofilingidentifies pages 1-2, casasnovasnieves2023mechanismsofregulation pages 1-2) |
| **Developmental delay or intellectual disability**; global developmental delay/intellectual disability | Not established as universal for biallelic *TWIST2* disease. Three earlier patients with 1p36 gains had developmental delay or intellectual disability, whereas a subsequent duplication carrier had normal intelligence. Some classic cases are described as having mild psychomotor delay; stratify any knowledge-base frequency by genetic mechanism. (crespo2021expressionprofilingidentifies pages 1-2, casasnovasnieves2023mechanismsofregulation pages 1-2) |
| **Hearing or cardiac findings**; hearing impairment, cardiac malformation | Reported in an individual **2025 1p36-triplication** case, which also had congenital hypothyroidism; these single-case observations cannot be generalized to TWIST2-associated disease. (castillo2025focalfacialdermal pages 1-2) |

The original histopathologic description is a **mesodermal dysplasia**, with near-absence of subcutaneous fat and muscle approaching the epidermis. In mouse lesions, the dermis is hypoplastic and appendages are missing. These are tissue-level observations, not routine biochemical diagnostic biomarkers. (tukel2010homozygousnonsensemutations pages 1-3, tukel2010homozygousnonsensemutations pages 6-7)

## 4. Genetic and molecular information

**Variant evidence.** The 2010 authors reported homozygous *TWIST2* **c.324C>T, p.Q65X**, in the Arab family and **c.486C>T, p.Q119X**, in the Puerto Rican family; affected-family segregation was consistent with autosomal recessivity. Later literature describes the same protein truncations as **p.Gln65Ter** and **p.Gln119Ter**, but gives different coding-DNA positions, **c.193C>T** and **c.355C>T**. These c.-level notations should **not** be merged into a supposedly universal HGVS identifier without checking the reference-transcript accession/version: the sources examined do not resolve their numbering difference. Other reported biallelic alleles include **c.168delC/p.S57AfsX45**, **c.91delC/p.R31GfsX71**, and missense **c.326T>C/p.Leu109Pro**; the abbreviated historical protein notations require transcript-level normalization before use in ClinVar or a variant registry. (tukel2010homozygousnonsensemutations pages 3-6, crespo2021expressionprofilingidentifies pages 1-2, casasnovasnieves2023mechanismsofregulation pages 1-2, franco2011nonsensemutationsof pages 1-2)

**Consequences and classification.** The discovery families provide strong human-segregation and experimental evidence for disease-causing truncating variants: mutant fibroblast transcript amounts were approximately **three- to fourfold lower** than wild type, the proteins were unstable, and DNA binding was abolished or impaired. p.Q65X removes the bHLH domain; p.Q119X retains some DNA-binding and dimerization capabilities but loses a C-terminal regulatory region. These data support substantially impaired function; they do **not** establish that every *TWIST2* missense variant is pathogenic, or supply contemporary per-variant ACMG/AMP classifications and gnomAD frequencies. The pathogenic mechanism may vary by allele rather than being pure null activity in every case. (tukel2010homozygousnonsensemutations pages 3-6, tukel2010homozygousnonsensemutations pages 6-7, franco2011nonsensemutationsof pages 1-2)

**Other genomic mechanisms and differential variant interpretation.** The father-to-son transmission of the 1p36 gain establishes incomplete penetrance for at least that structural variant; the relevant dosage-sensitive gene has not been conclusively identified. A **2025** report described a **3.04-Mb 1p36.23–p36.22 triplication** involving approximately **60 genes** in one five-month-old with an FFDD3 phenotype. Proposed *DRAXIN*/WNT–neural-crest involvement remains conjectural. By contrast, heterozygous *TWIST2* basic-domain substitutions around **Glu75** have been associated with dominant ablepharon–macrostomia or Barber–Say syndromes; those patients should not be counted as recessive Setleis cases. No validated FFDD3-specific human modifier gene, germline mosaicism rate, causal DNA-methylation signature, population variant frequency, or defining balanced translocation was established in the retrieved primary evidence. (crespo2021expressionprofilingidentifies pages 1-2, casasnovasnieves2023mechanismsofregulation pages 1-2, castillo2025focalfacialdermal pages 1-2, kim2017localizedtwist1and pages 1-2)

## 5. Environmental information

FFDD3 is an inherited developmental disorder, **not** a documented infection, occupational exposure, radiation injury, or consequence of smoking, diet, exercise, or alcohol use. “Forceps marks” describes the lesions’ appearance rather than a proven mechanical cause. There is no evidence-supported disease-specific protective exposure, toxin-avoidance intervention, antimicrobial measure, or vaccine. This is an **absence of demonstrated associations**, not proof that prenatal environmental influences can never modify an individual phenotype. (tukel2010homozygousnonsensemutations pages 1-3, casasnovasnieves2023mechanismsofregulation pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain—established observations distinguished from hypotheses:**

1. **Biallelic pathogenic *TWIST2* variants lead to** truncated or otherwise dysfunctional TWIST2 in the established recessive families; independently, some **1p36 gains lead to** a similar clinical phenotype through an **unresolved** dosage mechanism. (tukel2010homozygousnonsensemutations pages 3-6, crespo2021expressionprofilingidentifies pages 1-2)
2. **Reduced or altered TWIST2 transcript/protein leads to** disrupted bHLH dimer-dependent E-box transcription: Q65X loses essential DNA-binding machinery, whereas Q119X retains some nuclear localization and partner binding but lacks normal transcriptional activity. (tukel2010homozygousnonsensemutations pages 3-6, tukel2010homozygousnonsensemutations pages 6-7, franco2011nonsensemutationsof pages 1-2)
3. **Altered transcription leads to** at least two observed downstream branches in patient-derived fibroblasts: **(a)** decreased *POSTN*/periostin expression, and **(b)** increased *CHRDL1* expression, reported as approximately **74-fold** for the latter in the Q119X setting. These measurements do **not** establish that either branch alone causes a human lesion. (franco2011nonsensemutationsof pages 1-2, casasnovasnieves2023mechanismsofregulation pages 2-3)
4. **Branch (a): reduced periostin is inferred to impair** connective-tissue cell–matrix interactions and dermal organization. A precise causal intermediate from periostin loss to human temporal lesions has **not** been demonstrated. (franco2011nonsensemutationsof pages 1-2)
5. **Branch (b): excess CHRDL1 is hypothesized to antagonize** BMP2/BMP4 and thereby alter BMP–SMAD developmental signaling, facial-cell differentiation or migration. The CHRDL1 expression and promoter-assay results are experimental; the proposed embryonic signaling sequence remains **inferred**, not measured in affected human facial tissue. (casasnovasnieves2023mechanismsofregulation pages 1-2, casasnovasnieves2023mechanismsofregulation pages 2-3, casasnovasnieves2023mechanismsofregulation pages 25-26)
6. **Disrupted cranial dermal-mesenchyme development leads to** a thin, appendage-poor dermis with reduced subcutaneous fat and altered eyelash/Meibomian-gland development; **these tissue defects result in** congenital bilateral temporal depressions and the characteristic periocular/facial appearance. The intermediate cell-to-cell signals remain incompletely defined. (tukel2010homozygousnonsensemutations pages 1-3, tukel2010homozygousnonsensemutations pages 6-7, tukel2010homozygousnonsensemutations media ea67503d)

**Mechanistic detail and evidence type.** In **human fibroblasts and in-vitro reporter/chromatin assays**, wild-type TWIST2 activates the *POSTN* promoter; Q119X can still bind the promoter but fails to significantly activate it. Wild-type, but not Q119X, is associated with increased promoter **histone H3 acetylation**, a locus-specific observation rather than an established disease-wide methylation or epigenomic signature. The 2023 study found that ADD1/SREBP1c raised a *CHRDL1* reporter signal **2.6-fold** above baseline, wild-type TWIST2 blocked this activation, and Q119X did not. These experiments directly address transcription-factor competition, not an effective treatment target. (franco2011nonsensemutationsof pages 1-2, casasnovasnieves2023mechanismsofregulation pages 1-2)

A **2021 patient-cell microarray study** reported, in its abstract, **983** differentially regulated fibroblast genes but separately **479 down-regulated plus 509 up-regulated**, which sums to **988**, and **1,248 down-regulated plus 73 up-regulated** lymphoblastoid genes. Because the fibroblast total is internally inconsistent in the accessible abstract, neither figure should be entered as a verified exact total without checking the underlying dataset. These findings provide cell-culture transcriptomic evidence, not validated diagnostic RNA-sequencing thresholds. No disease-specific proteomic, metabolomic, lipidomic, single-cell, spatial-transcriptomic, multi-omics, or CRISPR-screen signature was verified. (casasnovasnieves2023mechanismsofregulation pages 2-3, drozdz2024understandingablepharonmacrostomiasyndrome pages 21-25)

**Other pathways.** Mouse *Twist2* deficiency can cause elevated inflammatory cytokines and cachexia on certain backgrounds, but systemic inflammatory disease, metabolic failure, or immunodeficiency has **not** been established as the human syndrome mechanism. A 2025 CNV case suggests a *DRAXIN*/WNT developmental hypothesis, **not** demonstrated WNT dysregulation in biallelic-*TWIST2* patients. The core molecular abnormality is transcription-factor dysfunction, not an established enzyme deficiency or ion-channel defect. Candidate ontology concepts for subsequent verification are transcriptional regulation, extracellular-matrix organization, skin development, BMP signaling, dermal fibroblast, mesenchymal cell, keratocyte, nucleus and extracellular matrix; no unverified GO or CL identifiers are asserted. (tukel2010homozygousnonsensemutations pages 6-7, casasnovasnieves2023mechanismsofregulation pages 2-3, castillo2025focalfacialdermal pages 1-2)

## 7. Anatomical structures affected

The **primary sites** are the **bilateral temporal facial skin**, particularly dermis, hypodermis, hair follicles and other cutaneous appendages, plus **eyelid margins/eyelashes and Meibomian glands**. The overlying epidermis and underlying facial soft tissues are implicated developmentally. The characteristic lesions are **bilateral**, although individual facial features can vary. TWIST2 is a nuclear transcription factor; periostin is secreted extracellularly, whereas CHRDL1 is a secreted signaling antagonist. These are suitable concepts for subsequent UBERON, CL and GO-cellular-component mapping, but exact CURIEs were not verified. (tukel2010homozygousnonsensemutations pages 1-3, tukel2010homozygousnonsensemutations pages 6-7, franco2011nonsensemutationsof pages 1-2, casasnovasnieves2023mechanismsofregulation pages 2-3)

The mouse work is an important anatomical qualification: *Twist2* expression was reported in **dermis rather than epidermis**, and neural-crest-specific deletion did **not** reproduce the principal facial skin/eyelid phenotype in the experiment. Consequently, an intrinsic defect of **cranial dermal mesenchyme**, with indirect effects on the epidermis and appendages, has stronger experimental support than a claim that intrinsic neural-crest failure has already been established. Corneal thinning is discussed in model work and later mechanistic interpretation, but its frequency and clinical significance in human FFDD3 are unquantified. (tukel2010homozygousnonsensemutations pages 6-7, casasnovasnieves2023mechanismsofregulation pages 2-3, casasnovasnieves2023mechanismsofregulation pages 25-26)

## 8. Temporal development

Facial lesions and dysmorphism are **congenital**: they reflect prenatal developmental patterning, rather than acute-onset or relapsing disease. A child in the foundational study was examined at age **five**, a 2015 CNV carrier was described as an adult with the characteristic phenotype, and a 2025 triplication case was evaluated at **five months**. Collectively, these demonstrate persistence beyond birth, but do **not** establish standardized stages, a progression rate, spontaneous remission, or lifelong trajectories for each manifestation. The relevant developmental window is embryonic facial/eyelid formation; any proposed prenatal therapeutic window is hypothetical. (tukel2010homozygousnonsensemutations pages 1-3, crespo2021expressionprofilingidentifies pages 1-2, castillo2025focalfacialdermal pages 1-2)

## 9. Inheritance and population

**Inheritance:** classic genetically confirmed *TWIST2*-associated FFDD3 is **autosomal recessive**. The discovery authors reported full penetrance **within the two mapped families**, not a population-wide penetrance estimate. Partial facial expression has been reported among heterozygous relatives in a Mexican-Nahua frameshift family, so carrier appearance is not an absolute exclusion test. **1p36 copy-number-associated FFDD3** may arise de novo or be inherited with incomplete penetrance, and therefore requires a different counseling framework. No evidence supports anticipation or a repeat-expansion mechanism. (tukel2010homozygousnonsensemutations pages 3-6, crespo2021expressionprofilingidentifies pages 1-2, casasnovasnieves2023mechanismsofregulation pages 1-2)

The disorder has been reported in several ancestries and locations, including Puerto Rican and Arab families; occurrence in a particular population does **not** establish a quantified founder frequency. Available family and case reports cannot yield defensible prevalence/incidence per 100,000, carrier frequency, male:female ratio, geographic rates, or an age distribution. In particular, a **2024 figure of 30 patients from 23 families applies to FFDD IV**, and must not be used for type III. An apparent “425 families” in the extracted 2015 text is likely a lost citation-marker formatting artifact and is **not** treated as an epidemiological statistic. (tukel2010homozygousnonsensemutations pages 1-3, crespo2021expressionprofilingidentifies pages 1-2, gu2024sonographyoffocal pages 1-2)

## 10. Diagnosis

**Clinical approach.** Recognize congenital **symmetric bitemporal** depressions together with eyelash, eyebrow and facial findings; document pedigree and examine the eyelids/ocular surface. Assess development and other organs according to the individual’s findings, particularly if a large 1p36 gain is suspected. The lesions can be examined clinically; biopsy, if performed for diagnostic uncertainty, may demonstrate deficient dermis, fat and appendages. There is no validated blood enzyme, circulating protein, urine metabolite, EEG, ECG, MRI or functional-test signature specific to FFDD3. (tukel2010homozygousnonsensemutations pages 1-3, tukel2010homozygousnonsensemutations pages 6-7, crespo2021expressionprofilingidentifies pages 1-2, castillo2025focalfacialdermal pages 1-2)

**Genetic confirmation:** targeted *TWIST2* sequencing with deletion/duplication-aware analysis, or an appropriately designed congenital skin/craniofacial-disorder panel, is reasonable when the phenotype is typical. Exome or genome sequencing is useful when the presentation is atypical or initial testing is unrevealing, with careful assessment of biallelic inheritance and transcript-specific variant nomenclature. **Chromosomal microarray or other validated copy-number analysis is particularly important if *TWIST2* testing is negative or developmental/multisystem findings suggest a 1p36 gain**; the unaffected parent of a CNV-positive patient should also be tested when possible. The 2015 CNV was detected by array comparative genomic hybridization. These are evidence-informed testing suggestions, **not** a formally validated FFDD3 diagnostic guideline. Routine karyotype, FISH, mitochondrial sequencing, repeat-expansion assays, or omics biomarkers have no established first-line disease-specific role. (tukel2010homozygousnonsensemutations pages 3-6, crespo2021expressionprofilingidentifies pages 1-2, crespo2021expressionprofilingidentifies pages 3-4, castillo2025focalfacialdermal pages 1-2)

**Differential:** FFDD I/II share temporal lesions but may lack the characteristic fuller Setleis phenotype; FFDD IV generally has **preauricular** lesions and *CYP26C1* involvement. Consider other causes of congenital skin absence or scars on their own merits. Dominant *TWIST2* Glu75 syndromes and *TWIST1*-associated craniosynostosis require separate genotype–phenotype interpretation. No externally validated score or diagnostic sensitivity/specificity was identified. (tukel2010homozygousnonsensemutations pages 1-3, slavotinek2013focalfacialdermal pages 1-2, kim2017localizedtwist1and pages 1-2)

## 11. Outcomes and prognosis

Available clinical reports support a **persistent congenital facial phenotype**, with severity and associated disabilities varying by genotype. A 1p36 duplication carrier had **normal intelligence**, in contrast with developmental impairment in three earlier CNV-associated patients. The background-dependent neonatal death of some **knockout mice cannot be used to infer human life expectancy**. There are no reliable FFDD3-specific survival curves, mortality rates, validated quality-of-life instruments, disability-rate estimates, prognostic biomarkers, or treatment-response predictors. Ocular, developmental, hearing and cardiac issues warrant individual assessment rather than assumption that every patient develops them. (tukel2010homozygousnonsensemutations pages 3-6, crespo2021expressionprofilingidentifies pages 1-2, casasnovasnieves2023mechanismsofregulation pages 2-3, castillo2025focalfacialdermal pages 1-2)

## 12. Treatment and real-world care

**No disease-modifying pharmacotherapy, gene/cell/RNA therapy, established precision-medicine intervention, or validated drug-response rate was identified for FFDD3.** Appropriate care is **phenotype-directed**: clinical-genetics evaluation and counseling; dermatologic assessment of the congenital lesions; ophthalmic assessment of abnormal lashes, lids and Meibomian glands, with management tailored to any demonstrated ocular-surface problem; and developmental, hearing or cardiac evaluation where indicated, particularly for a patient with a chromosome 1p36 gain. These are clinically reasonable applications of the documented anatomy and case findings, **not** interventions shown in a Setleis-specific comparative trial to change prognosis. Any cosmetic lesion procedure or eyelid intervention requires individualized specialist assessment; Setleis-specific surgical outcome rates and adverse-event data were not established. Published eye surgeries for **ablepharon–macrostomia syndrome** should not be attributed to Setleis syndrome. No verified FFDD3-specific NCIT intervention CURIE or relevant therapeutic NCT trial identifier was available. (tukel2010homozygousnonsensemutations pages 1-3, crespo2021expressionprofilingidentifies pages 1-2, castillo2025focalfacialdermal pages 1-2, drozdz2024understandingablepharonmacrostomiasyndrome pages 21-25)

## 13. Prevention and counseling

There is **no demonstrated lifestyle, vaccine, antimicrobial, dietary or environmental intervention that prevents a genetically determined FFDD3 phenotype**. The principal preventive application is informed **reproductive counseling and early recognition**: confirm the familial molecular lesion before discussing carrier testing, prenatal diagnosis or preimplantation testing; consider the conventional **25% recurrence probability per pregnancy** when *both parents* carry pathogenic alleles at the same autosomal-recessive locus, subject to confirmation of the actual familial genotype. A 1p36 gain has a **different** recurrence/penetrance problem; parental testing matters because an apparently healthy parent can carry the gain. After diagnosis, targeted ophthalmic and developmental assessments aim to identify actionable complications rather than reverse the congenital lesions. Population newborn screening and prophylactic medication are not established for this disorder. (tukel2010homozygousnonsensemutations pages 3-6, crespo2021expressionprofilingidentifies pages 1-2)

## 14. Other species and naturally occurring disease

The primary **natural disease is human FFDD3**. *Twist2* is strongly conserved between humans and mice; the discovery study reported identical human and murine TWIST2 protein sequences. This supports comparative developmental biology, **not** a claim of naturally occurring Setleis syndrome in pets or livestock. No independently verified spontaneous nonhuman FFDD3 syndrome, veterinary prevalence, breed/VBO identifier or zoonotic potential was identified. NCBI Taxon identifiers were not independently verified and therefore are omitted rather than guessed. (tukel2010homozygousnonsensemutations pages 6-7)

## 15. Model organisms and experimental systems

**Mouse:** mixed-background **Twist2-knockout** mice reproduce bilateral alopecic/hypoplastic facial skin, eyelash and Meibomian-gland abnormalities; the original paper’s patient-versus-mouse comparison is directly illustrated in **Table 1**. The model supports investigation of dermal mesenchyme, epithelial appendage induction and eyelid formation. Its principal limitation is genetic-background dependence: knockout animals on a 129 background can develop severe inflammatory cachexia and die soon after birth, whereas some mixed-background animals survive into adulthood. The neural-crest-specific deletion result further cautions against assigning every feature to a cell-autonomous neural-crest defect. (tukel2010homozygousnonsensemutations pages 3-6, tukel2010homozygousnonsensemutations pages 6-7, tukel2010homozygousnonsensemutations media ea67503d)

**Patient cells and in-vitro models:** primary patient fibroblasts, lymphoblastoid cells, HeLa-expression assays and promoter/chromatin experiments have been used to examine mutant TWIST2, periostin and CHRDL1. A **2017 *Caenorhabditis elegans* hlh-8 allelic series** modeled disease-associated basic-domain substitutions in TWIST-family proteins, chiefly illuminating **dominant** substitution effects; it does not reproduce the full recessive Setleis skin phenotype. Disease-specific organoids, patient iPSC facial-dermis models, validated humanized rescue experiments or therapeutic CRISPR screens were not verified. (franco2011nonsensemutationsof pages 1-2, franco2011nonsensemutationsof pages 2-4, kim2017localizedtwist1and pages 1-2, casasnovasnieves2023mechanismsofregulation pages 1-2)

### Selected exact abstract statements and source URLs

* **Human genetic discovery, 2010:** “Homozygous TWIST2 nonsense mutations, c.324C>T and c.486C>T, were identified in the affected members of the Arab and PR families, respectively.” [Tukel et al., 13 August 2010, DOI:10.1016/j.ajhg.2010.07.009; PMID:20691403](https://pubmed.ncbi.nlm.nih.gov/20691403/). (tukel2010homozygousnonsensemutations pages 1-3)
* **Patient-cell/epigenetic experiments, 2011:** “periostin ... is down-regulated in Setleis Syndrome patient fibroblast cells” and “only wild-type TWIST2 is associated with higher levels of histone acetylation” across its regulatory region. [Franco et al., October 2011, DOI:10.1016/j.biocel.2011.07.003](https://doi.org/10.1016/j.biocel.2011.07.003). (franco2011nonsensemutationsof pages 1-2)
* **Human structural variant, 2015:** “his duplication was inherited from his father who did not have any FFDD3 manifestations, indicating lack of penetrance” of that microduplication. [Lee et al., online 27 August 2015, DOI:10.1038/jhg.2015.103](https://doi.org/10.1038/jhg.2015.103). (crespo2021expressionprofilingidentifies pages 1-2)
* **Recent mechanism, 2023:** “TWIST2, but not the TWIST2-Q119X mutant, blocked activation by ADD1/SREBP1c.” This is a promoter-assay result, **not proof of clinical benefit from BMP-pathway treatment**. [Casasnovas-Nieves et al., 30 August 2023, DOI:10.3390/genes14091733](https://doi.org/10.3390/genes14091733). (casasnovasnieves2023mechanismsofregulation pages 1-2)
* **Recent clinical extension, 2025:** a five-month-old with FFDD3 features had a **3.04-Mb 1p36.23–p36.22 triplication**; the authors explicitly state that its “exact contribution to the syndrome’s etiology and pathogenesis is not fully understood.” [Ardila Castillo et al., April 2025, DOI:10.7241/ourd.20252.20](https://doi.org/10.7241/ourd.20252.20). (castillo2025focalfacialdermal pages 1-2, castillo2025focalfacialdermal pages 2-2)

**Ontology-entry caution.** The only requested ontology CURIE independently corroborated here is **MONDO:0009203 (focal facial dermal dysplasia type III)**. Names above provide useful *candidate concepts* for subsequent HPO, GO, CL, UBERON, HGNC and NCIT lookup; their identifiers and exact ontology labels must be verified against those resources before entry. This report does not invent unverified CURIEs, phenotype frequencies, population statistics or intervention codes. (OpenTargets Search: Setleis syndrome-TWIST2)

References

1. (OpenTargets Search: Setleis syndrome-TWIST2): Open Targets Query (Setleis syndrome-TWIST2, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (tukel2010homozygousnonsensemutations pages 1-3): Turgut Tukel, Dražen Šošić, Lihadh I. Al-Gazali, Mónica Erazo, Jose Casasnovas, Hector L. Franco, James A. Richardson, Eric N. Olson, Carmen L. Cadilla, and Robert J. Desnick. Homozygous nonsense mutations in twist2 cause setleis syndrome. American journal of human genetics, 87 2:289-96, Aug 2010. URL: https://doi.org/10.1016/j.ajhg.2010.07.009, doi:10.1016/j.ajhg.2010.07.009. This article has 83 citations and is from a highest quality peer-reviewed journal.

3. (crespo2021expressionprofilingidentifies pages 1-2): Noe E. Crespo, Alexandra Torres-Bracero, Jessicca Y. Renta, Robert J. Desnick, and Carmen L. Cadilla. Expression profiling identifies twist2 target genes in setleis syndrome patient fibroblast and lymphoblast cells. International Journal of Environmental Research and Public Health, 18:1997, Feb 2021. URL: https://doi.org/10.3390/ijerph18041997, doi:10.3390/ijerph18041997. This article has 8 citations.

4. (casasnovasnieves2023mechanismsofregulation pages 1-2): José J. Casasnovas-Nieves, Yacidzohara Rodríguez, Hector L. Franco, and Carmen L. Cadilla. Mechanisms of regulation of the chrdl1 gene by the twist2 and add1/srebp1c transcription factors. Genes, 14:1733, Aug 2023. URL: https://doi.org/10.3390/genes14091733, doi:10.3390/genes14091733. This article has 1 citations.

5. (gu2024sonographyoffocal pages 1-2): Yaron Gu and Deshan Frank Sebaratnam. Sonography of focal facial dermal dysplasia. Sonography, 11:375-377, Feb 2024. URL: https://doi.org/10.1002/sono.12410, doi:10.1002/sono.12410. This article has 1 citations.

6. (slavotinek2013focalfacialdermal pages 1-2): A. Slavotinek, P. Mehrotra, I. Nazarenko, P. Tang, Richard Lao, D. Cameron, Ben C Li, Catherine J. Chu, Christopher M. Chou, A. Marqueling, Mani Yahyavi, K. Cordoro, I. Frieden, T. Glaser, T. Prescott, M. Morren, K. Devriendt, P. Kwok, M. Petkovich, and R. Desnick. Focal facial dermal dysplasia, type iv, is caused by mutations in cyp26c1. Human molecular genetics, 22 4:696-703, Feb 2013. URL: https://doi.org/10.1093/hmg/dds477, doi:10.1093/hmg/dds477. This article has 48 citations and is from a domain leading peer-reviewed journal.

7. (tukel2010homozygousnonsensemutations pages 3-6): Turgut Tukel, Dražen Šošić, Lihadh I. Al-Gazali, Mónica Erazo, Jose Casasnovas, Hector L. Franco, James A. Richardson, Eric N. Olson, Carmen L. Cadilla, and Robert J. Desnick. Homozygous nonsense mutations in twist2 cause setleis syndrome. American journal of human genetics, 87 2:289-96, Aug 2010. URL: https://doi.org/10.1016/j.ajhg.2010.07.009, doi:10.1016/j.ajhg.2010.07.009. This article has 83 citations and is from a highest quality peer-reviewed journal.

8. (tukel2010homozygousnonsensemutations pages 6-7): Turgut Tukel, Dražen Šošić, Lihadh I. Al-Gazali, Mónica Erazo, Jose Casasnovas, Hector L. Franco, James A. Richardson, Eric N. Olson, Carmen L. Cadilla, and Robert J. Desnick. Homozygous nonsense mutations in twist2 cause setleis syndrome. American journal of human genetics, 87 2:289-96, Aug 2010. URL: https://doi.org/10.1016/j.ajhg.2010.07.009, doi:10.1016/j.ajhg.2010.07.009. This article has 83 citations and is from a highest quality peer-reviewed journal.

9. (crespo2021expressionprofilingidentifies pages 3-4): Noe E. Crespo, Alexandra Torres-Bracero, Jessicca Y. Renta, Robert J. Desnick, and Carmen L. Cadilla. Expression profiling identifies twist2 target genes in setleis syndrome patient fibroblast and lymphoblast cells. International Journal of Environmental Research and Public Health, 18:1997, Feb 2021. URL: https://doi.org/10.3390/ijerph18041997, doi:10.3390/ijerph18041997. This article has 8 citations.

10. (castillo2025focalfacialdermal pages 1-2): William Ardila Castillo, Carlos Torres Suárez, Karla Cifuentes Uribe, Mirna E. Toledo Bahena, Herbey Rodrigo Moreno Salgado, and Tania Barragan Arevalo. Focal facial dermal dysplasia (ffdd) type iii due to triplication in the chromosomal region 1p36.23-p36.22. Our Dermatology Online, Apr 2025. URL: https://doi.org/10.7241/ourd.20252.20, doi:10.7241/ourd.20252.20. This article has 0 citations.

11. (castillo2025focalfacialdermal pages 2-2): William Ardila Castillo, Carlos Torres Suárez, Karla Cifuentes Uribe, Mirna E. Toledo Bahena, Herbey Rodrigo Moreno Salgado, and Tania Barragan Arevalo. Focal facial dermal dysplasia (ffdd) type iii due to triplication in the chromosomal region 1p36.23-p36.22. Our Dermatology Online, Apr 2025. URL: https://doi.org/10.7241/ourd.20252.20, doi:10.7241/ourd.20252.20. This article has 0 citations.

12. (franco2011nonsensemutationsof pages 1-2): Hector L. Franco, Jose J. Casasnovas, Ruth G. Leon, Robert Friesel, Yongchao Ge, Robert J. Desnick, and Carmen L. Cadilla. Nonsense mutations of the bhlh transcription factor twist2 found in setleis syndrome patients cause dysregulation of periostin. The international journal of biochemistry & cell biology, 43 10:1523-31, Oct 2011. URL: https://doi.org/10.1016/j.biocel.2011.07.003, doi:10.1016/j.biocel.2011.07.003. This article has 23 citations.

13. (franco2011nonsensemutationsof pages 2-4): Hector L. Franco, Jose J. Casasnovas, Ruth G. Leon, Robert Friesel, Yongchao Ge, Robert J. Desnick, and Carmen L. Cadilla. Nonsense mutations of the bhlh transcription factor twist2 found in setleis syndrome patients cause dysregulation of periostin. The international journal of biochemistry & cell biology, 43 10:1523-31, Oct 2011. URL: https://doi.org/10.1016/j.biocel.2011.07.003, doi:10.1016/j.biocel.2011.07.003. This article has 23 citations.

14. (franco2011nonsensemutationsof pages 4-5): Hector L. Franco, Jose J. Casasnovas, Ruth G. Leon, Robert Friesel, Yongchao Ge, Robert J. Desnick, and Carmen L. Cadilla. Nonsense mutations of the bhlh transcription factor twist2 found in setleis syndrome patients cause dysregulation of periostin. The international journal of biochemistry & cell biology, 43 10:1523-31, Oct 2011. URL: https://doi.org/10.1016/j.biocel.2011.07.003, doi:10.1016/j.biocel.2011.07.003. This article has 23 citations.

15. (casasnovasnieves2023mechanismsofregulation pages 2-3): José J. Casasnovas-Nieves, Yacidzohara Rodríguez, Hector L. Franco, and Carmen L. Cadilla. Mechanisms of regulation of the chrdl1 gene by the twist2 and add1/srebp1c transcription factors. Genes, 14:1733, Aug 2023. URL: https://doi.org/10.3390/genes14091733, doi:10.3390/genes14091733. This article has 1 citations.

16. (casasnovasnieves2023mechanismsofregulation pages 25-26): José J. Casasnovas-Nieves, Yacidzohara Rodríguez, Hector L. Franco, and Carmen L. Cadilla. Mechanisms of regulation of the chrdl1 gene by the twist2 and add1/srebp1c transcription factors. Genes, 14:1733, Aug 2023. URL: https://doi.org/10.3390/genes14091733, doi:10.3390/genes14091733. This article has 1 citations.

17. (tukel2010homozygousnonsensemutations media ea67503d): Turgut Tukel, Dražen Šošić, Lihadh I. Al-Gazali, Mónica Erazo, Jose Casasnovas, Hector L. Franco, James A. Richardson, Eric N. Olson, Carmen L. Cadilla, and Robert J. Desnick. Homozygous nonsense mutations in twist2 cause setleis syndrome. American journal of human genetics, 87 2:289-96, Aug 2010. URL: https://doi.org/10.1016/j.ajhg.2010.07.009, doi:10.1016/j.ajhg.2010.07.009. This article has 83 citations and is from a highest quality peer-reviewed journal.

18. (gu2024sonographyoffocal pages 2-3): Yaron Gu and Deshan Frank Sebaratnam. Sonography of focal facial dermal dysplasia. Sonography, 11:375-377, Feb 2024. URL: https://doi.org/10.1002/sono.12410, doi:10.1002/sono.12410. This article has 1 citations.

19. (kim2017localizedtwist1and pages 1-2): Sharon Kim, Stephen R.F. Twigg, Victoria A. Scanlon, Aditi Chandra, Tyler J. Hansen, Arwa Alsubait, Aimee L. Fenwick, Simon J. McGowan, Helen Lord, Tracy Lester, Elizabeth Sweeney, Astrid Weber, Helen Cox, Andrew O.M. Wilkie, Andy Golden, and Ann K. Corsi. Localized twist1 and twist2 basic domain substitutions cause four distinct human diseases that can be modeled in caenorhabditis elegans. Human Molecular Genetics, 26:2118–2132, Jun 2017. URL: https://doi.org/10.1093/hmg/ddx107, doi:10.1093/hmg/ddx107. This article has 34 citations and is from a domain leading peer-reviewed journal.

20. (drozdz2024understandingablepharonmacrostomiasyndrome pages 21-25): Olgierd Dróżdż, Bartosz Wilczyński, Joanna Bober, Julia Szymonik, Marcin Dołęga, Piotr Gacka, and Michalina Grzelka. Understanding ablepharon-macrostomia syndrome: from genetics to multidisciplinary care. Health Problems of Civilization, Jan 2024. URL: https://doi.org/10.5114/hpc.2024.142411, doi:10.5114/hpc.2024.142411. This article has 0 citations.

## Artifacts

- [Edison artifact artifact-00](Focal_Facial_Dermal_Dysplasia_Type_III-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000033 I have extracted Table 1, titled 'Phenotypic Similarities of Setleis Syndrome Patients and Twist2 Knockout Mice', from page 6 of th](Focal_Facial_Dermal_Dysplasia_Type_III-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 10 |
| On topic | 3 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1093/hmg/dds477` (3 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1016/j.ajhg.2010.07.009`: "Homozygous TWIST2 nonsense mutations, c.324C>T and c.486C>T, were identified in the affected members of the Arab and PR families, respectively."
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.7241/ourd.20252.20`: "exact contribution to the syndrome’s etiology and pathogenesis is not fully understood."
  - Reference resolved but exposes no abstract or full text to search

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

- `OMIM:227260` (1 mention)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.