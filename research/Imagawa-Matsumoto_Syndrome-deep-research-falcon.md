---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-12T09:06:06.041624'
end_time: '2026-12-12T09:17:00.384616'
duration_seconds: 654.34
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Imagawa-Matsumoto Syndrome
  mondo_id: MONDO:0032916
  category: Mendelian
  causal_genes: SUZ12
  omim_id: OMIM:618786
  synonyms: IMMAS; SUZ12-related overgrowth; SUZ12-related overgrowth disorder; SUZ12-related
    overgrowth syndrome; Weaver-like syndrome
provider_config:
  trajectory_id: 94a5f703-6b9f-4d8d-b80d-cb6fcc55fd2d
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 94a5f703-6b9f-4d8d-b80d-cb6fcc55fd2d
trajectory_id: 94a5f703-6b9f-4d8d-b80d-cb6fcc55fd2d
answer_status: successful
citation_count: 58
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_variant: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 3
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 2
artifacts:
- filename: artifact-00.md
  path: Imagawa-Matsumoto_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Imagawa-Matsumoto_Syndrome-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000030 I have extracted Table 1 from page 2,
    which compares the clinical characteristics of the patient in this study (with
    a 1.4-Mb SUZ12'
- filename: image-2.png
  path: Imagawa-Matsumoto_Syndrome-deep-research-falcon_artifacts/image-2.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000065 Table 2 on page 6 shows the genetic findings
    for patients P30 and P31, who were both identified as having a homozygous SUZ12
    varian'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Imagawa-Matsumoto Syndrome
- **MONDO ID:** MONDO:0032916 (if available)
- **Causal gene(s):** SUZ12
- **OMIM:** OMIM:618786
- **Synonyms:** IMMAS; SUZ12-related overgrowth; SUZ12-related overgrowth disorder; SUZ12-related overgrowth syndrome; Weaver-like syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Imagawa-Matsumoto Syndrome** covering all of the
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

# Imagawa–Matsumoto syndrome: disease-characteristics research report

**Imagawa–Matsumoto syndrome (IMMAS) is caused by germline variants in SUZ12**, a core component of Polycomb repressive complex 2 (PRC2). The established presentation is a rare, usually heterozygous, autosomal-dominant developmental disorder with variable postnatal overgrowth, characteristic facial features, skeletal anomalies, and developmental or intellectual impairment. It is **not** synonymous with classic EZH2-related Weaver syndrome, despite the historical description “Weaver-like.” Evidence comes chiefly from small, selected clinical series and families, not a population registry; frequencies below describe *reported patients*, not population risks. (imagawa2018novelsuz12mutations pages 1-5, choufani2020dnamethylationsignature pages 1-2, yucel2024imagawamatsumotosyndromethe pages 1-2)

## 1. Disease information and identifiers

- **Disease identifier:** MONDO:0032916 (Imagawa–Matsumoto syndrome; identifier supplied for this investigation); OMIM phenotype **618786**. The causal *SUZ12* gene has OMIM gene entry **606245** and identifier HGNC:17101 (SUZ12 polycomb repressive complex 2 subunit). **Synonyms:** IMMAS, SUZ12-related overgrowth, SUZ12-related overgrowth disorder/syndrome, and SUZ12-associated Weaver-like syndrome. The 2018 investigators explicitly noted that their patients “did not fulfill the WS diagnostic criteria.” (imagawa2018novelsuz12mutations pages 1-5, yucel2024imagawamatsumotosyndromethe pages 1-2)
- **Classification and data provenance:** Mendelian chromatin-regulation disorder; the foundational 2017–2019 phenotype reflects individually examined patients subsequently summarized in disease-level publications. The 2024 Turkish report concerns one patient and is not a prevalence study. No disease-specific Orphanet number, ICD-10/ICD-11 code, or MeSH descriptor was verified in the retrieved sources; these should not be populated by analogy to Weaver syndrome. (park2022identificationofsuz12 pages 1-2, yucel2024imagawamatsumotosyndromethe pages 1-2)

The following study-level summary keeps overlapping reports separate; in particular, the 2025 tall-stature cohort re-reports an earlier SUZ12 patient. (kim2025exomesequencingof pages 3-5)

| Study/year; DOI | SUZ12 lesion and distinct cases | Quantitative phenotypes / caveat |
|---|---|---|
| Imagawa et al., 2018; [10.1111/cge.13415](https://doi.org/10.1111/cge.13415) | Two newly reported individuals: heterozygous c.1797A\>C (p.Gln599His; inheritance unresolved) and de novo c.844_845del (p.Ala282GlnfsTer7). | Both had postnatal overgrowth, increased bifrontal diameter, large ears, round face, horizontal chin crease, and skeletal anomalies; neither met classic Weaver-syndrome criteria. The previously reported p.Glu610Val case was reviewed but was not a third new case. (imagawa2018novelsuz12mutations pages 1-5, imagawa2018novelsuz12mutations pages 9-11) |
| Cyrus et al., 2019; [10.1002/ajmg.c.31748](https://doi.org/10.1002/ajmg.c.31748) | Ten additional individuals from nine families with rare heterozygous coding or splice-site variants; with three earlier cases, the contemporary total was 13. | Among the 10 new cases: generalized overgrowth 8/10, developmental delay 8/10, intellectual disability 7/9 evaluable, and cryptorchidism 4/7 evaluable males. In the combined 13, camptodactyly or clinodactyly occurred in 9/13. (park2022identificationofsuz12 pages 1-2, cyrus2024polycombrepressivecomplex pages 72-75, cyrus2024polycombrepressivecomplex pages 92-95, park2022identificationofsuz12 media 2126032f) |
| Choufani et al., 2020; [10.1016/j.ajhg.2020.03.008](https://doi.org/10.1016/j.ajhg.2020.03.008) | Two previously undiagnosed individuals identified through a PRC2-associated blood DNA-methylation signature carried de novo frameshifts: c.1878del (p.Phe626LeufsTer7) and c.1715_1716insCA (p.Leu572PhefsTer11). | Both had findings consistent with SUZ12-related overgrowth. This was a molecular-classification study, not a natural-history cohort; the shared EZH2-derived 229-CpG signature is not uniquely SUZ12-specific. (choufani2020dnamethylationsignature pages 1-2, choufani2020dnamethylationsignature pages 8-10, choufani2020dnamethylationsignature pages 3-4) |
| Park and Jang, 2023; [10.3343/alm.2023.43.3.319](https://doi.org/10.3343/alm.2023.43.3.319) | One 12-year-old boy with a de novo 1.4-Mb deletion at 17q11.2, chr17:29,935,893–31,361,994 (GRCh37), deleting SUZ12 and 13 other protein-coding genes. | Postnatal overgrowth, macrocephaly, developmental delay or intellectual disability, dysmorphism, large hands and feet, joint hypermobility, cavovarus feet, and gait impairment; brain MRI was normal. The multigene deletion limits attribution solely to SUZ12. (park2022identificationofsuz12 pages 1-2, park2022identificationofsuz12 pages 2-4) |
| Ülker et al., 2023; [10.1002/ajmg.a.63180](https://doi.org/10.1002/ajmg.a.63180) | Two affected siblings (P30 and P31) homozygous for c.1239_1241delCAA (p.Asn437del); both parents were heterozygous. | Both had infantile round face, prominent forehead, hypertelorism, epicanthal folds, micrognathia, and full cheeks. By age 7, P30 had an elongated face, beaked nose, elbow and knee contractures, and camptodactyly. This biallelic family should be analyzed separately from usual heterozygous dominant disease. (ulker2023aninvestigationof media 8867f93d, ulker2023aninvestigationof pages 11-11) |
| Gregorova et al., 2024; [10.1210/clinem/dgae067](https://doi.org/10.1210/clinem/dgae067) | Monoallelic pathogenic or likely pathogenic SUZ12 variants occurred in 2/34 children ascertained for familial tall stature. | Overall diagnostic yield was 11/34 (32.4%); no participant had reported learning disability. Accessible text did not securely resolve both SUZ12 variants and their individual segregation, so no case-specific HGVS or inheritance is asserted. (gregorova2024genetictestingof pages 2-3, gregorova2024genetictestingof pages 3-4) |
| Yücel et al., 2024; [10.29399/npa.28400](https://doi.org/10.29399/npa.28400) | One 19-year-old woman with a de novo approximately 1.5-Mb 17q11.2 deletion encompassing NF1 and SUZ12. | Intellectual disability, progressive behavioral problems, macrocephaly, dysmorphism, limb anomalies, corpus-callosum agenesis, polymicrogyria, and an ectopic rotated kidney; adult height and weight were normal. NF1 and other co-deleted genes preclude attribution solely to SUZ12. (yucel2024imagawamatsumotosyndromethe pages 2-4, yucel2024imagawamatsumotosyndromethe pages 1-2) |
| Kim et al., 2025; [10.1530/EC-25-0137](https://doi.org/10.1530/EC-25-0137) | One of 37 syndromic-tall-stature participants carried likely pathogenic c.1797A\>C (p.Gln599His); this individual had been reported previously and is not a new distinct case. | Molecular diagnoses were obtained in 11/37 (29.7%) overall. The SUZ12 individual should not be added again to phenotype denominators derived from the earlier Imagawa report. (kim2025exomesequencingof pages 3-5, kim2025exomesequencingof pages 2-3, imagawa2018novelsuz12mutations pages 1-5) |
| Xu et al., 2026; [10.1186/s12920-026-02431-5](https://doi.org/10.1186/s12920-026-02431-5) | One mother–daughter family with maternally inherited heterozygous c.1244_1248del (p.Glu415GlyfsTer5), absent from the unaffected father. | Proband: height +2.67 SD, head circumference +2.80 SD, developmental quotient 66, mental index 57, hypertrichosis, dysmorphism, and mild fifth-finger camptodactyly. Both carriers had markedly reduced PBMC H3K27me3 versus the father in three repeated blots. (xu2026identificationandfunctional pages 1-2, xu2026identificationandfunctional pages 2-4, xu2026identificationandfunctional pages 4-7, xu2026identificationandfunctional pages 7-8) |


*Table: Primary human reports of SUZ12-associated Imagawa–Matsumoto syndrome, with distinct cases, lesions, quantitative findings, and important ascertainment or co-deletion caveats. Previously reported individuals are flagged to prevent double counting.*

## 2. Etiology, risk and protection

**Established cause.** Heterozygous pathogenic or likely pathogenic *SUZ12* missense, frameshift, nonsense and splice-altering variants, or deletions encompassing *SUZ12*, impair PRC2-related developmental regulation. Both de novo and transmitted variants occur; the original p.Glu610Val case was inherited from a mosaic father. In two siblings described in 2023, a **homozygous** in-frame deletion, c.1239_1241delCAA (p.Asn437del), segregated from heterozygous parents; that unusual biallelic family must not be used to redefine the established dominant mechanism or its recurrence risks. (imagawa2018novelsuz12mutations pages 9-11, choufani2020dnamethylationsignature pages 8-10, ulker2023aninvestigationof media 8867f93d, ulker2023aninvestigationof pages 11-11)

**Risk factors** are possession of a disease-causing germline allele or a relevant genomic deletion and, for inherited variants, an affected or mosaic parent. Variant-specific penetrance has not been measured. No validated susceptibility locus, protective allele, environmental cause, toxin, diet, infection, sex-specific risk, or gene–environment interaction was identified for IMMAS. Parental mosaicism and variable expressivity complicate prediction from family history; they are not evidence that ordinary lifestyle exposures initiate the syndrome. The location of a deletion matters: a 17q11.2 deletion may also remove **NF1**, creating a distinct, clinically important multigene condition. (cyrus2024polycombrepressivecomplex pages 92-95, yucel2024imagawamatsumotosyndromethe pages 2-4, park2022identificationofsuz12 pages 2-4)

## 3. Phenotypes and functional impact

**Interpretation of frequencies.** A published comparison of the *three* original patients and *ten* additional Cyrus-series patients gives the following observations. Denominators vary where a feature was not assessed. These are small ascertainment-biased samples, and facial findings may change with age. (park2022identificationofsuz12 pages 1-2, park2022identificationofsuz12 media 2126032f, cyrus2024polycombrepressivecomplex pages 72-75)

| Phenotype; type and suggested HPO search label | Frequency in the ten-person 2019 series | Onset, severity, course and likely functional impact |
|---|---|---|
| Generalized overgrowth; physical sign — *overgrowth*, *tall stature* | **8/10**; original three **3/3** | Usually apparent during childhood/postnatally; prenatal overgrowth is not obligatory. Height may remain high into adulthood, but some molecularly affected persons are not tall. Practical issues include orthopedic assessment and diagnostic confusion with other overgrowth disorders. (park2022identificationofsuz12 pages 1-2, cyrus2024polycombrepressivecomplex pages 72-75, park2022identificationofsuz12 pages 2-4) |
| Macrocephaly; physical sign — *macrocephaly* | **6/9 assessed**; original three **2/3** | Variable and not essential: a later seven-person SUZ12-deletion family reportedly had no macrocephaly. Assess head growth and investigate neurological symptoms rather than assume uniform brain enlargement. (park2022identificationofsuz12 pages 1-2, foster2023clinicalandmolecularb pages 228-235) |
| Developmental delay; neurodevelopmental sign — *global developmental delay*, *delayed speech and language development* | **8/10**; original three **2/3** | Childhood onset and heterogeneous. Speech, learning and adaptive independence can be affected; the 2024 adult deletion case needed special education. (park2022identificationofsuz12 pages 1-2, yucel2024imagawamatsumotosyndromethe pages 2-4) |
| Intellectual disability; clinical/behavioral finding — *intellectual disability* | **7/9 assessed**; original three **1/3** | Not universal and varies in severity. Distinguish this small-series figure from the different combined-series estimate of about **54%** cited by the series investigators. Standardized syndrome-specific quality-of-life scores are unavailable. (park2022identificationofsuz12 pages 1-2, cyrus2024polycombrepressivecomplex pages 92-95) |
| Prominent forehead, round face, hypertelorism, low/broad nasal bridge, downslanting palpebral fissures; physical signs — corresponding HPO search labels | **4/10**, **5/10**, **8/10**, **9/10**, **5/10**, respectively | Variable, sometimes more recognizable with age; useful collectively for recognition, not diagnostic independently. Original three had prominent forehead **3/3** and round face **3/3**. (park2022identificationofsuz12 pages 1-2, imagawa2018novelsuz12mutations pages 1-5) |
| Advanced bone age; radiographic sign — *advanced bone age* | **3/6 assessed**; original series **2/2 assessed** | Childhood finding where radiographed; does not establish a predictable rate of skeletal progression or an endocrine cause. (park2022identificationofsuz12 pages 1-2) |
| Limb/joint anomalies; physical signs — *camptodactyly*, *clinodactyly*, *pes planus*, *joint hypermobility* | Finger camptodactyly/clinodactyly **3/10** and toe involvement **4/10**; combined 13-person account reports digit camptodactyly/clinodactyly **9/13** | Congenital or childhood-recognized; contractures, abnormal feet or gait may impair mobility and require orthopedics or rehabilitation. The studies use related but nonidentical feature groupings, so do not pool these estimates. (park2022identificationofsuz12 pages 1-2, cyrus2024polycombrepressivecomplex pages 92-95, ulker2023aninvestigationof pages 11-11) |
| Cryptorchidism; genitourinary sign — *cryptorchidism* | **4/7 assessed males** | Congenital; relevant to standard pediatric assessment. This fraction is not a population-based male risk. (park2022identificationofsuz12 pages 1-2) |
| Brain malformations; imaging sign — *abnormality of the corpus callosum*, *polymicrogyria* | Four of the ten additional patients had reported structural brain abnormalities; imaging was not necessarily uniform | Variable and potentially consequential for development. One 2024 adult with a **combined NF1/SUZ12 deletion** had corpus-callosum agenesis and polymicrogyria; another deletion patient had normal MRI. Do not attribute all co-deletion findings solely to SUZ12. (cyrus2024polycombrepressivecomplex pages 72-75, yucel2024imagawamatsumotosyndromethe pages 2-4, park2022identificationofsuz12 pages 1-2) |
| Behavioral differences, autism in selected cases; behavioral findings — *autistic behavior*, *aggressive behavior* | Autism reported in **2/10** additional patients; no reliable syndrome-wide behavioral frequency | May affect education, communication and family functioning. The adult co-deletion case developed progressively disruptive behavior, but has NF1 as a confounder. (cyrus2024polycombrepressivecomplex pages 72-75, yucel2024imagawamatsumotosyndromethe pages 2-4) |

Further individually reported features include hypertrichosis, umbilical hernia, dental or ocular findings, occasional cardiac/respiratory anomalies, and renal/genitourinary abnormalities. Their rarity, differences in ascertainment, and co-deleted genes make syndrome-wide frequencies or severity rankings unreliable. A directly examined mother–daughter family reported in 2026 illustrates heterogeneity: the daughter’s height was **+2.67 SD**, head circumference **+2.80 SD**, developmental quotient **66**, and mental index **57**; her mother was tall with similar craniofacial features but had no formal cognitive assessment. (park2022identificationofsuz12 pages 1-2, foster2023clinicalandmolecularb pages 228-235, xu2026identificationandfunctional pages 2-4, xu2026identificationandfunctional pages 4-7)

**Ontology caution.** The italicized descriptors in this section are proposed **HPO lookup labels**, *not* verified HP identifiers. No HP CURIE was supplied because its exact identifier–label pairing could not be checked in the retrieved material. (park2022identificationofsuz12 pages 1-2)

## 4. Genetic, molecular and epigenetic information

The gene to test is HGNC:17101 (SUZ12 polycomb repressive complex 2 subunit), located at **17q11.2**. Illustrative heterozygous variants with published patient evidence include **c.1797A>C/p.Gln599His** (missense), **c.844_845del/p.Ala282Glnfs*7** (frameshift), **c.1829A>T/p.Glu610Val** (missense), and the two de novo frameshifts **c.1878del/p.Phe626Leufs*7** and **c.1715_1716insCA/p.Leu572Phefs*11**. Protein annotations depend on the specified transcript; contemporary family testing used **NM_015355.4:c.1244_1248del/p.Glu415GlyfsTer5**. The latter was reported absent from gnomAD, ExAC and 1000 Genomes; this does **not** establish a numerical population frequency for other alleles. The 2025 report classified the previously known p.Gln599His as *likely pathogenic*, whereas classifications for every historical allele should not be assumed identical across laboratories. (imagawa2018novelsuz12mutations pages 1-5, imagawa2018novelsuz12mutations pages 9-11, choufani2020dnamethylationsignature pages 8-10, kim2025exomesequencingof pages 3-5, xu2026identificationandfunctional pages 4-7)

The 2026 family showed a prematurely truncated protein after **experimental overexpression** in HEK293 cells and reduced global **H3K27me3 in patient and maternal blood mononuclear cells** relative to the unaffected father. Removal of zinc-finger and C-terminal VEFS regions is structurally predicted; **impaired endogenous SUZ12–EZH2 binding and a stable endogenous truncated protein were not directly demonstrated**. The authors’ ClinVar accession for the family allele is **SCV001999392.3** (reported there as likely pathogenic), while their family-based ACMG/AMP interpretation was pathogenic; record the source, date and evidence behind any classification. Another patient’s p.Glu610Val lymphoblastoid cells reportedly showed diminished H3K27me3. (xu2026identificationandfunctional pages 1-2, xu2026identificationandfunctional pages 2-4, xu2026identificationandfunctional pages 4-7, cyrus2024polycombrepressivecomplex pages 92-95)

An important **functional epigenomic diagnostic result** is the 2020 peripheral-blood **229-CpG PRC2-associated DNA-methylation signature**: it was derived principally for EZH2/Weaver syndrome but could classify pathogenic *EED* and *SUZ12* variants. Two initially unsolved individuals with a positive signature were subsequently found to carry de novo SUZ12 frameshifts. A **mosaic SUZ12 father** had only **8.4% variant reads in blood and 27% in hair**, with a negative blood-based classification despite an affected child: a negative episignature does not exclude low-level mosaicism. The signature is **not SUZ12-specific**. No validated disease-specific proteomic, metabolomic or lipidomic signature, modifier gene, or recurrent genomic rearrangement other than relevant 17q11.2 deletions was established. (choufani2020dnamethylationsignature pages 1-2, choufani2020dnamethylationsignature pages 8-10, choufani2020dnamethylationsignature pages 3-4)

**Chromosomal boundary:** a 2023 boy’s 1.4-Mb 17q11.2 deletion was mapped to **chr17:29,935,893–31,361,994, GRCh37**, deleting 14 protein-coding genes; a 2024 woman’s approximately 1.5-Mb deletion specifically included **both NF1 and SUZ12**. For either patient, a broad deletion is not functionally equivalent to an isolated SUZ12 sequence variant. Evaluate the precise gene content and clinical implications of **NF1** loss separately. Somatic SUZ12 alterations reported in cancer do not establish that constitutional SUZ12 variants cause that cancer, nor provide an IMMAS-specific cancer-risk estimate. (park2022identificationofsuz12 pages 2-4, yucel2024imagawamatsumotosyndromethe pages 2-4, cyrus2024polycombrepressivecomplex pages 92-95)

## 5. Environmental and infectious information

IMMAS is a germline developmental disorder, not an infectious or occupational disease. No reproducible causal environmental exposure, behavioral cause, protective diet, smoking/alcohol interaction, pathogen, or preventive environmental intervention was identified. Ordinary rehabilitation and healthy living can support function but have not been shown to prevent genetically determined disease onset. Somatic cancer biology and maternal-oocyte PRC2 experiments should not be misclassified as demonstrated environmental mechanisms of constitutional SUZ12-associated IMMAS. (xu2026identificationandfunctional pages 1-2, miro2009haploinsufficiencyofthe pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain — evidence status is specified at each transition.**

1. **Germline pathogenic SUZ12 variation or SUZ12-containing deletion leads to** reduced or altered functional SUZ12 dosage and/or disruption of its C-terminal PRC2-interaction region; dosage loss is strongly supported for truncations/deletions, whereas the effect of each missense allele needs functional interpretation. (imagawa2018novelsuz12mutations pages 1-5, park2022identificationofsuz12 pages 2-4, xu2026identificationandfunctional pages 4-7)
2. **SUZ12 dysfunction leads to** reduced effective PRC2-mediated histone-H3 lysine-27 methylation; reduced global H3K27me3 was demonstrated in a 2026 affected mother–daughter pair’s blood cells, but impaired SUZ12–EZH2 binding was modeled, **not directly measured** in that family. (xu2026identificationandfunctional pages 1-2, xu2026identificationandfunctional pages 4-7)
3. **Altered H3K27 methylation leads to** changes in Polycomb-mediated developmental-gene repression and downstream DNA-methylation profiles; the shared blood episignature is measured in humans, while a precise locus-by-locus causal path in affected embryonic tissues remains **inferred**. (choufani2020dnamethylationsignature pages 1-2, choufani2020dnamethylationsignature pages 8-10, xu2025genomewidecrisprscreen pages 1-2)
4. **Branch A — altered developmental transcription and cellular timing leads to** abnormal neural fate specification, which **may result in** developmental delay and occasional brain malformations. A 2025 whole-genome CRISPR screen in *human embryonic stem-cell differentiation*, not patient-derived cells, demonstrated that SUZ12 loss accelerated PAX6-associated neural fate acquisition through altered H3K4me3/H3K27me3 balance at bivalent promoters; extrapolation to an affected human brain is **inferred**. A separate Suz12-haploinsufficient mouse study supports developmental CNS susceptibility. (xu2025genomewidecrisprscreen pages 1-2, miro2009haploinsufficiencyofthe pages 4-5, miro2009haploinsufficiencyofthe pages 1-2)
5. **Branch B — altered developmental transcription in skeletal progenitors is inferred to lead to** altered skeletal growth or differentiation, which **may result in** tall stature, advanced bone age, and skeletal anomalies. Increased osteoblast activity, BMP-pathway changes and experimentally reversible osteogenesis were shown in a **2024 EZH2-mutant Weaver mouse**, *not* in a SUZ12-IMMAS mouse; the analogous mechanism remains unproved for IMMAS. (gao2024amousemodel pages 1-2, park2022identificationofsuz12 pages 1-2)
6. **Branch C — changes in organ patterning are inferred to lead to** selected craniofacial and other congenital findings; specific links to kidney, heart, immune injury, metabolism, apoptosis or a named Wnt/MAPK/mTOR/PI3K-AKT cascade are **not demonstrated for IMMAS**. The known proximal pathway is **PRC2 → H3K27 methylation → chromatin/transcriptional control**. (choufani2020dnamethylationsignature pages 1-2, miro2009haploinsufficiencyofthe pages 1-2, gao2024amousemodel pages 1-2)

At the **subcellular level**, the principal site is nuclear chromatin; experimentally expressed wild-type and mutant SUZ12 were both predominantly nuclear. Relevant biological-process labels for **future GO verification**, rather than asserted GO CURIEs, are histone H3-K27 methylation, chromatin-mediated maintenance of transcriptional repression, developmental cell-fate determination, and neurogenesis. Candidate cell populations for **future CL verification** include neuroectodermal progenitors and osteoblast-lineage progenitors; only the former was directly manipulated in the 2025 SUZ12 human differentiation study, whereas osteoblast evidence came from the EZH2 analogue. No disease-specific single-cell atlas, spatial transcriptome, patient-tissue RNA-seq pathway, proteome, metabolome or lipidome was demonstrated in the cited clinical studies. (xu2025genomewidecrisprscreen pages 1-2, xu2026identificationandfunctional pages 4-7, gao2024amousemodel pages 1-2)

## 7. Anatomical structures and localization

**Primary documented systems:** generalized somatic and skeletal growth; brain and nervous-system development; craniofacial structures and limbs. **Variable or secondary observations** involve the kidneys/genitourinary tract, heart and airways. Brain sites described include the corpus callosum and cerebral cortex; one child with an isolated-family sequence variant had periventricular MRI signal changes without a major structural abnormality, while patients with broader deletions can have more substantial findings. Bilateral hand findings occur, but a defining unilateral/lateralized distribution has not been demonstrated. The pertinent cellular compartment is the **nucleus/chromatin**, not an identified mitochondrial, lysosomal or metabolic organelle lesion. UBERON, CL and GO cellular-component concepts can be mapped to these named structures and cells after checking an authoritative ontology release; no unverified CURIE is asserted here. (yucel2024imagawamatsumotosyndromethe pages 2-4, xu2026identificationandfunctional pages 2-4, xu2026identificationandfunctional pages 4-7)

## 8. Temporal development

The lesion is present constitutionally from conception in nonmosaic cases. **Growth excess is commonly postnatal**, although a 2026 proband had suspected fetal macrosomia and birth weight **3.98 kg, >90th percentile**, and the 2023 deletion patient’s birth weight was **2,250 g, <3rd percentile**—examples of wide prenatal variation. Developmental delay becomes apparent in infancy or childhood; dysmorphism and skeletal features can evolve. In two biallelic siblings, full cheeks and a round infantile face preceded an elongated face and beaked nose in the older child, who had contractures by age seven. This is a persistent developmental condition, not a recognized acute, relapsing or remitting illness. No validated disease stages, progression-rate distribution, critical treatment window, or longitudinal survival curve exists. (xu2026identificationandfunctional pages 2-4, park2022identificationofsuz12 pages 1-2, ulker2023aninvestigationof pages 11-11)

## 9. Inheritance and population

**Usual inheritance:** autosomal dominant, with de novo cases, vertical transmission and parental mosaicism; expressivity is variable and penetrance is **unquantified**, not demonstrably complete. If a parent has a confirmed nonmosaic heterozygous pathogenic allele, Mendelian transmission probability is **one half per pregnancy**, but phenotype cannot be predicted from that probability. The homozygous sibling pair in consanguineous-family research illustrates an additional rare **biallelic** situation, not proof that consanguinity is a general risk factor for dominant IMMAS. Parental blood-negative results cannot absolutely exclude germline mosaicism. (imagawa2018novelsuz12mutations pages 9-11, cyrus2024polycombrepressivecomplex pages 92-95, xu2026identificationandfunctional pages 1-2, ulker2023aninvestigationof pages 11-11)

**Epidemiology:** the first thirteen widely described heterozygous sequence-variant cases comprised three initial patients plus ten additional individuals; subsequent reports involve both additional and repeatedly analyzed patients. A 2024 report called its patient the “14th documented instance worldwide” in its then-selected literature accounting, whereas a 2026 paper described **fewer than 20 well-characterized individuals** using its own inclusion criteria. These are publication counts, **not** incidence or prevalence. Neither carrier frequency, founder effect, age distribution, sex ratio nor ethnicity-specific prevalence can be reliably inferred from such small international, clinically selected samples. An estimate of rare predicted SUZ12 loss-of-function alleles in adult sequence databases is **not an IMMAS carrier-frequency estimate**, because clinical pathogenicity, penetrance and database ascertainment differ. (yucel2024imagawamatsumotosyndromethe pages 1-2, xu2026identificationandfunctional pages 1-2, cyrus2024polycombrepressivecomplex pages 92-95)

## 10. Diagnosis and differential diagnosis

**Clinical trigger:** otherwise unexplained childhood overgrowth or familial tall stature—*including apparently mild cases*—plus facial, skeletal, neurodevelopmental or other congenital findings. The 2024 Czech familial-tall-stature investigation found likely disease-causing SUZ12 variants in **2/34 children**; its overall genetic-diagnosis yield was **11/34**, but that percentage is for selected tall-stature referrals, not the diagnostic sensitivity of SUZ12 testing. (gregorova2024genetictestingof pages 2-3)

**Recommended practical sequence:** (1) document growth trajectories, head circumference, development, neurological and musculoskeletal findings and pedigree; evaluate common endocrine explanations when clinically appropriate; (2) use an overgrowth/neurodevelopmental multigene panel **containing SUZ12 and its relevant differentials**, or trio exome/genome sequencing with SUZ12 sequence and copy-number analysis; (3) verify a candidate allele, inheritance and mosaicism with appropriately sensitive methods; (4) use chromosomal microarray or equivalent validated CNV detection for suspected 17q11.2 deletion and **inspect NF1 and all other deleted genes**; (5) consider peripheral-blood PRC2-related DNA-methylation profiling as *supportive functional evidence* for an unresolved variant, with caution for mosaicism. A normal karyotype does not exclude a microdeletion; standard karyotyping, FISH, mitochondrial-DNA tests and repeat-expansion tests are not first-line SUZ12-variant assays. This is a proposed evidence-based diagnostic workflow, **not a published IMMAS-specific consensus guideline**. (park2022identificationofsuz12 pages 1-2, yucel2024imagawamatsumotosyndromethe pages 2-4, choufani2020dnamethylationsignature pages 8-10, gregorova2024genetictestingof pages 2-3)

Brain MRI is warranted when examination, seizures or developmental findings suggest intracranial disease; assess bone age by radiography and renal or cardiac structures according to individual findings, rather than treat any image as a pathognomonic test. One 2024 report advocated MRI after detecting callosal agenesis and polymicrogyria, but its subject also lacked **NF1**, limiting generalization to isolated SUZ12 disease. Blood H3K27me3 reduction is a research-level functional finding, **not** a validated stand-alone clinical diagnostic cutoff; ordinary chemistry tests and histopathology have no established diagnostic signature. (yucel2024imagawamatsumotosyndromethe pages 2-4, xu2026identificationandfunctional pages 4-7, park2022identificationofsuz12 pages 1-2)

**Differential diagnosis:** EZH2-associated Weaver syndrome, EED-associated Cohen–Gibson syndrome, NSD1-associated Sotos syndrome, and other genetic generalized or mosaic overgrowth disorders, including **NF1/SUZ12 co-deletion syndrome** where the chromosomal interval demands it. PRC2-associated phenotypes and blood episignatures overlap; a gene- and allele-level molecular finding is consequently more discriminating than a “Weaver-like” face. There are no validated IMMAS-specific clinical diagnostic criteria or general-population newborn-screening program. (imagawa2018novelsuz12mutations pages 1-5, choufani2020dnamethylationsignature pages 1-2, yucel2024imagawamatsumotosyndromethe pages 2-4, gao2024amousemodel pages 1-2)

## 11. Outcomes and prognosis

**Known morbidity** varies from mild growth/dysmorphic findings to educational support needs, intellectual impairment, gait or skeletal problems and, less often, major brain abnormalities. A Korean 12-year-old deletion carrier had increasing walking difficulty from age **seven** due to cavovarus feet and Achilles tightness despite a normal brain MRI; a Turkish 19-year-old with NF1/SUZ12 co-deletion attended special education and experienced worsening behavioral difficulty. These individual courses do not establish a typical rate of decline or expected lifespan. No IMMAS-specific mortality, five-/ten-year survival, life-expectancy, validated prognostic biomarker or EQ-5D/SF-36/PROMIS estimate was found. Prognostication should reflect the individual’s actual developmental, neurological, orthopedic and—in multigene deletions—**NF1-related** findings. (park2022identificationofsuz12 pages 1-2, yucel2024imagawamatsumotosyndromethe pages 2-4, park2022identificationofsuz12 pages 2-4)

**Cancer-risk boundary:** somatic SUZ12/PRC2 abnormalities and cancer risks reported for **NF1-containing deletions** or **EZH2-related Weaver syndrome** cannot be transferred as a quantified risk for isolated germline SUZ12 IMMAS. The IMMAS-specific cancer risk remains unresolved; a 2024 case report’s suggestion of screening is not evidence for a tested SUZ12-only tumor-surveillance schedule. Apply established NF1-specific assessment if NF1 is deleted and seek genetics/oncology advice for the actual genotype. (yucel2024imagawamatsumotosyndromethe pages 2-4, park2022identificationofsuz12 pages 2-4, xu2026identificationandfunctional pages 8-9, gao2024amousemodel pages 1-2)

## 12. Treatment and current applications

**There is no demonstrated SUZ12-correcting drug, established gene/cell/RNA therapy, or IMMAS-specific pharmacogenomic regimen.** The current real-world implementation is diagnosis, individualized developmental/educational care, assessment and treatment of concrete complications, and genetic counseling. Speech-language, occupational and physical therapy; special-education supports; orthopedics for contracture/foot deformity; and evaluation of hearing, vision, behavioral concerns and organ anomalies are reasonable *needs-based interventions*, but SUZ12-specific response rates, adverse-event series and comparative effectiveness data are unavailable. In a 2023 deletion case, speech and cognitive therapies were being provided; therapies should be selected for the person’s needs, not presumed to reverse the chromatin defect. (park2022identificationofsuz12 pages 1-2, yucel2024imagawamatsumotosyndromethe pages 2-4, gao2024amousemodel pages 1-2)

The 2024 **Ezh2 p.R684C Weaver mouse** showed that KDM6A/KDM6B inhibition reversed excessive osteogenesis **in mutant mouse cells**; this is a mechanistic therapeutic hypothesis, **not** a tested IMMAS treatment or a reason to administer such inhibitors to children. Focused ClinicalTrials.gov searches returned **no verified IMMAS-specific interventional NCT identifier**; that search result does not prove no future or differently indexed trial exists. No IMMAS-specific drug, chemical intervention or NCIT clinical-intervention term identifier was verified, so neither a CHEBI nor an NCIT CURIE is assigned. (gao2024amousemodel pages 1-2)

## 13. Prevention

**Primary prevention** of a spontaneous constitutional SUZ12 lesion through diet, vaccination or exposure avoidance is not available. For an identified familial pathogenic allele, offer genetic counseling, parental testing including attention to mosaicism, and discuss reproductive options such as targeted prenatal or preimplantation genetic testing where appropriate and locally available. **Secondary prevention** means timely genomic diagnosis and early developmental/orthopedic assessment, not unestablished population newborn screening. **Tertiary prevention** addresses avoidable functional complications through individualized rehabilitation and organ-specific follow-up. Vaccines remain subject to ordinary clinical indications; there is no IMMAS-specific immunization or antimicrobial prophylaxis. If a deletion includes NF1, preventive surveillance must also follow the independently assessed NF1 phenotype. (yucel2024imagawamatsumotosyndromethe pages 2-4, park2022identificationofsuz12 pages 2-4, choufani2020dnamethylationsignature pages 8-10, gregorova2024genetictestingof pages 2-3)

## 14. Other species and naturally occurring disease

The naturally diagnosed syndrome in the cited clinical literature concerns **humans**. Mouse *Suz12* and fly *Su(z)12* demonstrate evolutionary conservation of PRC2 biology, **not** verified naturally occurring veterinary IMMAS. No affected animal breed, VBO identifier, confirmed companion-animal prevalence or cross-species transmission has been established. As a noninfectious germline disorder, **zoonosis is not applicable**. NCBITaxon and ortholog NCBI Gene numerical identifiers were not verified in the retrieved publications and are deliberately not guessed. (cyrus2024polycombrepressivecomplex pages 1-6, miro2009haploinsufficiencyofthe pages 1-2)

## 15. Model organisms and experimental platforms

**SUZ12-specific mammalian model — primary mouse evidence:** *Suz12* heterozygous knockout mice survive and reproduce but show variable brain/neural-tube defects: reduced posterior cortex, enlarged tectum/brainstem, cerebellar displacement, occasional secondary hydrocephalus, and spina bifida. Homozygous knockout is embryonically lethal around gastrulation. Mouse embryonic tissues showed altered proliferation and a proposed **Zac1/Plagl1-associated** neural pathway. This supports a developmental CNS mechanism, **not** proof that the mouse reproduces the human syndrome’s generalized tall stature or its full facial/cognitive spectrum; the source did not establish such recapitulation. (miro2009haploinsufficiencyofthe pages 1-2, miro2009haploinsufficiencyofthe pages 4-5, miro2009haploinsufficiencyofthe pages 5-5)

**Human cellular functional models:** mutant SUZ12 overexpression in HEK293 cells and paired blood samples from a mother and daughter measured protein truncation/localization and H3K27me3, respectively. The 2025 human embryonic stem-cell **genome-wide CRISPR-Cas9 knockout screen** found SUZ12 involvement in differentiation timing across neural and other lineages. Complete experimental knockout and embryonic cells are not the same exposure as a patient’s heterozygous allele throughout life. No validated patient-derived IMMAS brain organoid, spatial single-cell atlas or allele-specific therapeutic rescue was established. (xu2025genomewidecrisprscreen pages 1-2, xu2026identificationandfunctional pages 2-4, xu2026identificationandfunctional pages 4-7)

**Analogous—but different-gene—models:** Ezh2 p.R684C heterozygous mice model **EZH2/Weaver**, not SUZ12/IMMAS; their BMP/osteoblast findings help frame hypotheses, not syndrome-specific therapeutic claims. Drosophila experiments reported in the Cyrus thesis mainly functionally tested analogous **EED/EZH2** variants; those results should not be entered as proof that a human SUZ12 IMMAS allele was rescued in a fly. Relevant research resources are MGI for mouse alleles, FlyBase for fly PRC2 orthologs, and ClinVar for individual human variants; model-to-human phenotype equivalence remains incomplete. (gao2024amousemodel pages 1-2, cyrus2024polycombrepressivecomplex pages 1-6, cyrus2024polycombrepressivecomplex pages 150-155)

## Verbatim primary-source abstract excerpts and source key

- **Clinical discovery, 2018:** “Their clinical features included postnatal overgrowth, increased bifrontal diameter, large ears, round face, horizontal chin crease and skeletal anomalies, but did not fulfill the WS diagnostic criteria.” *Clinical Genetics*, published 2018; DOI [10.1111/cge.13415](https://doi.org/10.1111/cge.13415). **Evidence:** human clinical. (imagawa2018novelsuz12mutations pages 1-5)
- **Molecular diagnostics, 2020:** “We also show that the signature can accurately classify sequence variants in EED and SUZ12, which encode two other core components of PRC2.” *American Journal of Human Genetics*, **7 May 2020**; DOI [10.1016/j.ajhg.2020.03.008](https://doi.org/10.1016/j.ajhg.2020.03.008). **Evidence:** human blood epigenomics. (choufani2020dnamethylationsignature pages 1-2)
- **Biallelic clinical extension, 2023:** “this study showed, for the first time, that biallelic variants of SUZ12 caused Imagawa‐Matsumoto syndrome.” *American Journal of Medical Genetics Part A*, 2023; DOI [10.1002/ajmg.a.63180](https://doi.org/10.1002/ajmg.a.63180). **Evidence:** two human siblings; this finding is separate from the usual dominant cases. (ulker2023aninvestigationof pages 1-2, ulker2023aninvestigationof pages 11-11)
- **Human developmental mechanism, 2025:** “Genetic and pharmacological loss-of-function of Menin or SUZ12 accelerate cell fate acquisition by shifting the balance of H3K4me3 and H3K27me3 at bivalent promoters.” *Nature Cell Biology*, 2025; DOI [10.1038/s41556-025-01751-5](https://doi.org/10.1038/s41556-025-01751-5). **Evidence:** human stem-cell CRISPR experiments, not IMMAS patient tissue. (xu2025genomewidecrisprscreen pages 1-2)
- **Direct family functional study, 2026:** “peripheral blood mononuclear cells (PBMCs) from both the proband and her mother showed a substantial global reduction in H3K27me3 levels.” *BMC Medical Genomics*, 2026; DOI [10.1186/s12920-026-02431-5](https://doi.org/10.1186/s12920-026-02431-5). **Evidence:** affected human family and in-vitro protein assay. (xu2026identificationandfunctional pages 1-2)

**Citation/ontology completeness:** DOI links and dates above are verified against the retrieved papers; **PMIDs were not exposed or independently verified by the available retrieval**, so none are fabricated. The verified disease/gene ontology identifiers provided here are MONDO:0032916 (Imagawa–Matsumoto syndrome; user-supplied target) and HGNC:17101 (SUZ12 polycomb repressive complex 2 subunit). Suggested phenotype, process, cell and anatomy labels are intentionally left *without* HP, GO, CL or UBERON CURIEs until an ontology lookup verifies the exact identifier and current label. No unverified NCIT, CHEBI or NCBITaxon identifier has been inserted. (imagawa2018novelsuz12mutations pages 1-5, xu2026identificationandfunctional pages 1-2)

References

1. (imagawa2018novelsuz12mutations pages 1-5): Eri Imagawa, Edoarda V.A. Albuquerque, Bertrand Isidor, Satomi Mitsuhashi, Takeshi Mizuguchi, Satoko Miyatake, Atsushi Takata, Noriko Miyake, Margaret C.S. Boguszewski, César L. Boguszewski, Antonio M. Lerario, Mariana A. Funari, Alexander A.L. Jorge, and Naomichi Matsumoto. Novel suz12 mutations in weaver‐like syndrome. Clinical Genetics, 94:461-466, Aug 2018. URL: https://doi.org/10.1111/cge.13415, doi:10.1111/cge.13415. This article has 58 citations and is from a peer-reviewed journal.

2. (choufani2020dnamethylationsignature pages 1-2): Sanaa Choufani, William T. Gibson, Andrei L. Turinsky, Brian H.Y. Chung, Tianren Wang, Kopal Garg, Alessandro Vitriolo, Ana S.A. Cohen, Sharri Cyrus, Sarah Goodman, Eric Chater-Diehl, Jack Brzezinski, Michael Brudno, Luk Ho Ming, Susan M. White, Sally Ann Lynch, Carol Clericuzio, I. Karen Temple, Frances Flinter, Vivienne McConnell, Tom Cushing, Lynne M. Bird, Miranda Splitt, Bronwyn Kerr, Stephen W. Scherer, Jerry Machado, Eri Imagawa, Nobuhiko Okamoto, Naomichi Matsumoto, Guiseppe Testa, Maria Iascone, Romano Tenconi, Oana Caluseriu, Roberto Mendoza-Londono, David Chitayat, Cheryl Cytrynbaum, Katrina Tatton-Brown, and Rosanna Weksberg. Dna methylation signature for ezh2 functionally classifies sequence variants in three prc2 complex genes. The American Journal of Human Genetics, 106:596-610, May 2020. URL: https://doi.org/10.1016/j.ajhg.2020.03.008, doi:10.1016/j.ajhg.2020.03.008. This article has 108 citations.

3. (yucel2024imagawamatsumotosyndromethe pages 1-2): Zeliha Yücel, Emine Berrin Yüksel, and Altuğ Koç. Imagawa-matsumoto syndrome: the first case from turkey. Noro psikiyatri arsivi, 67 3:289-292, Jan 2024. URL: https://doi.org/10.29399/npa.28400, doi:10.29399/npa.28400. This article has 3 citations.

4. (park2022identificationofsuz12 pages 1-2): Soyoung Park and Mi-Ae Jang. Identification of <i>suz12</i> haploinsufficiency due to a 1.4-mb deletion at 17q11.2 in a child with overgrowth and intellectual disability syndrome. Annals of Laboratory Medicine, 43(3):319-322, Dec 2022. URL: https://doi.org/10.3343/alm.2023.43.3.319, doi:10.3343/alm.2023.43.3.319. This article has 5 citations and is from a peer-reviewed journal.

5. (kim2025exomesequencingof pages 3-5): Gabriela Jeesoo Kim, Edoarda Vasco de Albuquerque Albuquerque, Raissa C Rezende, Laurana De Polli Cellin, Ana Maria Santillan Vasconez, Ana C V Krepischi, Lucas Santana, Antônio Marcondes Lerario, Vinicius de Souza, Renata Scalco, and Alexander A L Jorge. Exome sequencing of patients with syndromic tall stature reveals four novel candidate genes. Endocrine Connections, Jun 2025. URL: https://doi.org/10.1530/ec-25-0137, doi:10.1530/ec-25-0137. This article has 2 citations and is from a peer-reviewed journal.

6. (imagawa2018novelsuz12mutations pages 9-11): Eri Imagawa, Edoarda V.A. Albuquerque, Bertrand Isidor, Satomi Mitsuhashi, Takeshi Mizuguchi, Satoko Miyatake, Atsushi Takata, Noriko Miyake, Margaret C.S. Boguszewski, César L. Boguszewski, Antonio M. Lerario, Mariana A. Funari, Alexander A.L. Jorge, and Naomichi Matsumoto. Novel suz12 mutations in weaver‐like syndrome. Clinical Genetics, 94:461-466, Aug 2018. URL: https://doi.org/10.1111/cge.13415, doi:10.1111/cge.13415. This article has 58 citations and is from a peer-reviewed journal.

7. (cyrus2024polycombrepressivecomplex pages 72-75): Sharri Sonjene Cyrus. Polycomb repressive complex 2 related syndromes : functional studies of human gene variants in drosophila. Text, Jan 2024. URL: https://doi.org/10.14288/1.0432359, doi:10.14288/1.0432359. This article has 0 citations and is from a peer-reviewed journal.

8. (cyrus2024polycombrepressivecomplex pages 92-95): Sharri Sonjene Cyrus. Polycomb repressive complex 2 related syndromes : functional studies of human gene variants in drosophila. Text, Jan 2024. URL: https://doi.org/10.14288/1.0432359, doi:10.14288/1.0432359. This article has 0 citations and is from a peer-reviewed journal.

9. (park2022identificationofsuz12 media 2126032f): Soyoung Park and Mi-Ae Jang. Identification of <i>suz12</i> haploinsufficiency due to a 1.4-mb deletion at 17q11.2 in a child with overgrowth and intellectual disability syndrome. Annals of Laboratory Medicine, 43(3):319-322, Dec 2022. URL: https://doi.org/10.3343/alm.2023.43.3.319, doi:10.3343/alm.2023.43.3.319. This article has 5 citations and is from a peer-reviewed journal.

10. (choufani2020dnamethylationsignature pages 8-10): Sanaa Choufani, William T. Gibson, Andrei L. Turinsky, Brian H.Y. Chung, Tianren Wang, Kopal Garg, Alessandro Vitriolo, Ana S.A. Cohen, Sharri Cyrus, Sarah Goodman, Eric Chater-Diehl, Jack Brzezinski, Michael Brudno, Luk Ho Ming, Susan M. White, Sally Ann Lynch, Carol Clericuzio, I. Karen Temple, Frances Flinter, Vivienne McConnell, Tom Cushing, Lynne M. Bird, Miranda Splitt, Bronwyn Kerr, Stephen W. Scherer, Jerry Machado, Eri Imagawa, Nobuhiko Okamoto, Naomichi Matsumoto, Guiseppe Testa, Maria Iascone, Romano Tenconi, Oana Caluseriu, Roberto Mendoza-Londono, David Chitayat, Cheryl Cytrynbaum, Katrina Tatton-Brown, and Rosanna Weksberg. Dna methylation signature for ezh2 functionally classifies sequence variants in three prc2 complex genes. The American Journal of Human Genetics, 106:596-610, May 2020. URL: https://doi.org/10.1016/j.ajhg.2020.03.008, doi:10.1016/j.ajhg.2020.03.008. This article has 108 citations.

11. (choufani2020dnamethylationsignature pages 3-4): Sanaa Choufani, William T. Gibson, Andrei L. Turinsky, Brian H.Y. Chung, Tianren Wang, Kopal Garg, Alessandro Vitriolo, Ana S.A. Cohen, Sharri Cyrus, Sarah Goodman, Eric Chater-Diehl, Jack Brzezinski, Michael Brudno, Luk Ho Ming, Susan M. White, Sally Ann Lynch, Carol Clericuzio, I. Karen Temple, Frances Flinter, Vivienne McConnell, Tom Cushing, Lynne M. Bird, Miranda Splitt, Bronwyn Kerr, Stephen W. Scherer, Jerry Machado, Eri Imagawa, Nobuhiko Okamoto, Naomichi Matsumoto, Guiseppe Testa, Maria Iascone, Romano Tenconi, Oana Caluseriu, Roberto Mendoza-Londono, David Chitayat, Cheryl Cytrynbaum, Katrina Tatton-Brown, and Rosanna Weksberg. Dna methylation signature for ezh2 functionally classifies sequence variants in three prc2 complex genes. The American Journal of Human Genetics, 106:596-610, May 2020. URL: https://doi.org/10.1016/j.ajhg.2020.03.008, doi:10.1016/j.ajhg.2020.03.008. This article has 108 citations.

12. (park2022identificationofsuz12 pages 2-4): Soyoung Park and Mi-Ae Jang. Identification of <i>suz12</i> haploinsufficiency due to a 1.4-mb deletion at 17q11.2 in a child with overgrowth and intellectual disability syndrome. Annals of Laboratory Medicine, 43(3):319-322, Dec 2022. URL: https://doi.org/10.3343/alm.2023.43.3.319, doi:10.3343/alm.2023.43.3.319. This article has 5 citations and is from a peer-reviewed journal.

13. (ulker2023aninvestigationof media 8867f93d): Aylin Yüksel Ülker, Dilek Uludağ Alkaya, Ahmet Okay Çağlayan, Esra Usluer, Ayça Aykut, Ayça Aslanger, Mehmet Vural, and Beyhan Tüysüz. An investigation of the etiology and follow‐up findings in 35 children with overgrowth syndromes, including biallelic suz12 variant. American Journal of Medical Genetics Part A, 191:1530-1545, Mar 2023. URL: https://doi.org/10.1002/ajmg.a.63180, doi:10.1002/ajmg.a.63180. This article has 12 citations.

14. (ulker2023aninvestigationof pages 11-11): Aylin Yüksel Ülker, Dilek Uludağ Alkaya, Ahmet Okay Çağlayan, Esra Usluer, Ayça Aykut, Ayça Aslanger, Mehmet Vural, and Beyhan Tüysüz. An investigation of the etiology and follow‐up findings in 35 children with overgrowth syndromes, including biallelic suz12 variant. American Journal of Medical Genetics Part A, 191:1530-1545, Mar 2023. URL: https://doi.org/10.1002/ajmg.a.63180, doi:10.1002/ajmg.a.63180. This article has 12 citations.

15. (gregorova2024genetictestingof pages 2-3): Katerina Gregorova, Lukas Plachy, Petra Dusatkova, Klara Maratova, Vit Neuman, Stanislava Kolouskova, Marta Snajderova, Barbora Obermannova, Lenka Drnkova, Ondrej Soucek, Jan Lebl, Zdenek Sumnik, and Stepanka Pruhova. Genetic testing of children with familial tall stature: is it worth doing? The Journal of clinical endocrinology and metabolism, Feb 2024. URL: https://doi.org/10.1210/clinem/dgae067, doi:10.1210/clinem/dgae067. This article has 7 citations.

16. (gregorova2024genetictestingof pages 3-4): Katerina Gregorova, Lukas Plachy, Petra Dusatkova, Klara Maratova, Vit Neuman, Stanislava Kolouskova, Marta Snajderova, Barbora Obermannova, Lenka Drnkova, Ondrej Soucek, Jan Lebl, Zdenek Sumnik, and Stepanka Pruhova. Genetic testing of children with familial tall stature: is it worth doing? The Journal of clinical endocrinology and metabolism, Feb 2024. URL: https://doi.org/10.1210/clinem/dgae067, doi:10.1210/clinem/dgae067. This article has 7 citations.

17. (yucel2024imagawamatsumotosyndromethe pages 2-4): Zeliha Yücel, Emine Berrin Yüksel, and Altuğ Koç. Imagawa-matsumoto syndrome: the first case from turkey. Noro psikiyatri arsivi, 67 3:289-292, Jan 2024. URL: https://doi.org/10.29399/npa.28400, doi:10.29399/npa.28400. This article has 3 citations.

18. (kim2025exomesequencingof pages 2-3): Gabriela Jeesoo Kim, Edoarda Vasco de Albuquerque Albuquerque, Raissa C Rezende, Laurana De Polli Cellin, Ana Maria Santillan Vasconez, Ana C V Krepischi, Lucas Santana, Antônio Marcondes Lerario, Vinicius de Souza, Renata Scalco, and Alexander A L Jorge. Exome sequencing of patients with syndromic tall stature reveals four novel candidate genes. Endocrine Connections, Jun 2025. URL: https://doi.org/10.1530/ec-25-0137, doi:10.1530/ec-25-0137. This article has 2 citations and is from a peer-reviewed journal.

19. (xu2026identificationandfunctional pages 1-2): Xin Xu, Hong Xu, Song-Ming Huang, Yi-Kang He, and Ling Zhang. Identification and functional characterization of a suz12 frameshift variant in a chinese family with imagawa-matsumoto syndrome. Jul 2026. URL: https://doi.org/10.1186/s12920-026-02431-5, doi:10.1186/s12920-026-02431-5. This article has 0 citations and is from a peer-reviewed journal.

20. (xu2026identificationandfunctional pages 2-4): Xin Xu, Hong Xu, Song-Ming Huang, Yi-Kang He, and Ling Zhang. Identification and functional characterization of a suz12 frameshift variant in a chinese family with imagawa-matsumoto syndrome. Jul 2026. URL: https://doi.org/10.1186/s12920-026-02431-5, doi:10.1186/s12920-026-02431-5. This article has 0 citations and is from a peer-reviewed journal.

21. (xu2026identificationandfunctional pages 4-7): Xin Xu, Hong Xu, Song-Ming Huang, Yi-Kang He, and Ling Zhang. Identification and functional characterization of a suz12 frameshift variant in a chinese family with imagawa-matsumoto syndrome. Jul 2026. URL: https://doi.org/10.1186/s12920-026-02431-5, doi:10.1186/s12920-026-02431-5. This article has 0 citations and is from a peer-reviewed journal.

22. (xu2026identificationandfunctional pages 7-8): Xin Xu, Hong Xu, Song-Ming Huang, Yi-Kang He, and Ling Zhang. Identification and functional characterization of a suz12 frameshift variant in a chinese family with imagawa-matsumoto syndrome. Jul 2026. URL: https://doi.org/10.1186/s12920-026-02431-5, doi:10.1186/s12920-026-02431-5. This article has 0 citations and is from a peer-reviewed journal.

23. (foster2023clinicalandmolecularb pages 228-235): AC Foster. Clinical and molecular investigation of rare genetic overgrowth disorders. Unknown journal, 2023.

24. (miro2009haploinsufficiencyofthe pages 1-2): Xavier Miró, Xunlei Zhou, Susann Boretius, Thomas Michaelis, Christian Kubisch, Gonzalo Alvarez-Bolado, and Peter Gruss. Haploinsufficiency of the murine polycomb gene suz12 results in diverse malformations of the brain and neural tube. Disease Models & Mechanisms, 2:412-418, Jul 2009. URL: https://doi.org/10.1242/dmm.001602, doi:10.1242/dmm.001602. This article has 60 citations and is from a domain leading peer-reviewed journal.

25. (xu2025genomewidecrisprscreen pages 1-2): Nan Xu, Hyein S. Cho, James O. S. Hackland, Silvia Benito-Kwiecinski, Nathalie Saurat, Oliver Harschnitz, Marco Vincenzo Russo, Ralph Garippa, Gabriele Ciceri, and Lorenz Studer. Genome-wide crispr screen identifies menin and suz12 as regulators of human developmental timing. Sep 2025. URL: https://doi.org/10.1038/s41556-025-01751-5, doi:10.1038/s41556-025-01751-5. This article has 17 citations and is from a highest quality peer-reviewed journal.

26. (miro2009haploinsufficiencyofthe pages 4-5): Xavier Miró, Xunlei Zhou, Susann Boretius, Thomas Michaelis, Christian Kubisch, Gonzalo Alvarez-Bolado, and Peter Gruss. Haploinsufficiency of the murine polycomb gene suz12 results in diverse malformations of the brain and neural tube. Disease Models & Mechanisms, 2:412-418, Jul 2009. URL: https://doi.org/10.1242/dmm.001602, doi:10.1242/dmm.001602. This article has 60 citations and is from a domain leading peer-reviewed journal.

27. (gao2024amousemodel pages 1-2): Christine W. Gao, WanYing Lin, Ryan C. Riddle, Priyanka Kushwaha, Leandros Boukas, Hans T. Björnsson, Kasper D. Hansen, and Jill A. Fahrner. A mouse model of weaver syndrome displays overgrowth and excess osteogenesis reversible with kdm6a/6b inhibition. JCI Insight, Jan 2024. URL: https://doi.org/10.1172/jci.insight.173392, doi:10.1172/jci.insight.173392. This article has 23 citations and is from a domain leading peer-reviewed journal.

28. (xu2026identificationandfunctional pages 8-9): Xin Xu, Hong Xu, Song-Ming Huang, Yi-Kang He, and Ling Zhang. Identification and functional characterization of a suz12 frameshift variant in a chinese family with imagawa-matsumoto syndrome. Jul 2026. URL: https://doi.org/10.1186/s12920-026-02431-5, doi:10.1186/s12920-026-02431-5. This article has 0 citations and is from a peer-reviewed journal.

29. (cyrus2024polycombrepressivecomplex pages 1-6): Sharri Sonjene Cyrus. Polycomb repressive complex 2 related syndromes : functional studies of human gene variants in drosophila. Text, Jan 2024. URL: https://doi.org/10.14288/1.0432359, doi:10.14288/1.0432359. This article has 0 citations and is from a peer-reviewed journal.

30. (miro2009haploinsufficiencyofthe pages 5-5): Xavier Miró, Xunlei Zhou, Susann Boretius, Thomas Michaelis, Christian Kubisch, Gonzalo Alvarez-Bolado, and Peter Gruss. Haploinsufficiency of the murine polycomb gene suz12 results in diverse malformations of the brain and neural tube. Disease Models & Mechanisms, 2:412-418, Jul 2009. URL: https://doi.org/10.1242/dmm.001602, doi:10.1242/dmm.001602. This article has 60 citations and is from a domain leading peer-reviewed journal.

31. (cyrus2024polycombrepressivecomplex pages 150-155): Sharri Sonjene Cyrus. Polycomb repressive complex 2 related syndromes : functional studies of human gene variants in drosophila. Text, Jan 2024. URL: https://doi.org/10.14288/1.0432359, doi:10.14288/1.0432359. This article has 0 citations and is from a peer-reviewed journal.

32. (ulker2023aninvestigationof pages 1-2): Aylin Yüksel Ülker, Dilek Uludağ Alkaya, Ahmet Okay Çağlayan, Esra Usluer, Ayça Aykut, Ayça Aslanger, Mehmet Vural, and Beyhan Tüysüz. An investigation of the etiology and follow‐up findings in 35 children with overgrowth syndromes, including biallelic suz12 variant. American Journal of Medical Genetics Part A, 191:1530-1545, Mar 2023. URL: https://doi.org/10.1002/ajmg.a.63180, doi:10.1002/ajmg.a.63180. This article has 12 citations.

## Artifacts

- [Edison artifact artifact-00](Imagawa-Matsumoto_Syndrome-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000030 I have extracted Table 1 from page 2, which compares the clinical characteristics of the patient in this study (with a 1.4-Mb SUZ12](Imagawa-Matsumoto_Syndrome-deep-research-falcon_artifacts/image-1.png)
![## Context ID: pqac-00000065 Table 2 on page 6 shows the genetic findings for patients P30 and P31, who were both identified as having a homozygous SUZ12 varian](Imagawa-Matsumoto_Syndrome-deep-research-falcon_artifacts/image-2.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 6 |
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
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0032916` (2 mentions) - the report calls it "Imagawa–Matsumoto syndrome; identifier supplied for this investigation", "Imagawa–Matsumoto syndrome; user-supplied target"; MONDO calls it **Imagawa-Matsumoto syndrome**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0032916` - called "Imagawa–Matsumoto syndrome; identifier supplied for this investigation", "Imagawa–Matsumoto syndrome; user-supplied target"

1 of 2 terms resolved to a current term; the rest could not be looked up either way.