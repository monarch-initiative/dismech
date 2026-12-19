---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T13:54:47.672224'
end_time: '2026-12-14T14:04:04.408284'
duration_seconds: 556.74
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Abdominal Obesity-Metabolic Syndrome 3
  mondo_id: MONDO:0014352
  category: Mendelian
  causal_genes: DYRK1B
  omim_id: OMIM:615812
  synonyms: DYRK1B metabolic syndrome; abdominal obesity-metabolic syndrome type 3;
    metabolic syndrome caused by mutation in DYRK1B
provider_config:
  trajectory_id: 3a891d7d-b72b-4793-891a-bd6ed5acd3a8
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 3a891d7d-b72b-4793-891a-bd6ed5acd3a8
trajectory_id: 3a891d7d-b72b-4793-891a-bd6ed5acd3a8
answer_status: successful
citation_count: 52
reference_validation:
  total_references: 17
  verified: 16
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.059
  relevance_assessed: 16
  on_topic: 4
  unresolved_references:
  - DOI:10.23750/abm.v90i10-s.8766
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  not_configured: 2
  not_configured_terms:
  - OMIM:615812
  - OMIM:604556
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Abdominal_Obesity-Metabolic_Syndrome_3-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Abdominal_Obesity-Metabolic_Syndrome_3-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000015 Figure 1 displays the pedigrees of the
    three original Iranian families (Family 1, 2, and 3) affected by the DYRK1B R102C
    mutation. '
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Abdominal Obesity-Metabolic Syndrome 3
- **MONDO ID:** MONDO:0014352 (if available)
- **Causal gene(s):** DYRK1B
- **OMIM:** OMIM:615812
- **Synonyms:** DYRK1B metabolic syndrome; abdominal obesity-metabolic syndrome type 3; metabolic syndrome caused by mutation in DYRK1B
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Abdominal Obesity-Metabolic Syndrome 3** covering all of the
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

# Abdominal obesity–metabolic syndrome 3: disease-characteristics report

**Abdominal obesity–metabolic syndrome 3 (AOMS3) is a rare, usually autosomal-dominant metabolic disorder associated with germline variants in the causal gene DYRK1B.** Its defining reported combination is central obesity, insulin resistance or type 2 diabetes, hypertension, and, in the originally described families, premature coronary artery disease. The evidence now supports a spectrum of DYRK1B-associated metabolic phenotypes rather than assuming that every rare DYRK1B variant causes the complete original syndrome. This report concerns **DYRK1B**, not the similarly named DYRK1A or another numbered metabolic-syndrome condition. (keramati2014aformof pages 1-2, folon2024pathogenictotallossoffunction pages 10-14, folon2024pathogenictotallossoffunction pages 14-18)

**Evidence convention.** “Human” denotes family or cohort observations; “cell” and “animal” denote experimental mechanisms that have not necessarily been demonstrated in affected people. The retrieved literature did not consistently supply PubMed identifiers, so verified publication DOIs and dates are provided instead of guessed PMIDs. Phenotype percentages below retain their original, often very small denominators. (keramati2014aformof pages 1-2, folon2024pathogenictotallossoffunction pages 10-14)

## 1. Disease information and identifiers

The supplied disease identifier is **MONDO:0014352**; its exact ontology label and cross-references were not independently verified in the retrieved documents, so it is not presented as a validated MONDO term-label pair. The phenotype is **OMIM:615812**, and the DYRK1B gene is listed as **OMIM:604556**. DYRK1B encodes dual-specificity tyrosine-phosphorylation-regulated kinase 1B, also called MIRK. Synonyms include *DYRK1B metabolic syndrome*, *abdominal obesity–metabolic syndrome type 3*, and *AOMS3*. No **AOMS3-specific** Orphanet numerical identifier, ICD-10/ICD-11 code, or MeSH descriptor was verified; generic obesity or metabolic-syndrome codes should not be substituted for a specific Mendelian-disease identifier. (mendozacaamal2021twonovelvariants pages 1-2, paolacci2019mendeliannonsyndromicobesity pages 1-2, detrodassen2024functionalcharacterizationof pages 1-3)

The clinical evidence derives from individually examined families, genotyped case–control participants, and one later case report—not from a validated AOMS3-wide electronic-health-record registry. OMIM/MONDO-style entries instead summarize disease-level information. An Egyptian study comparing 50 people with ordinary metabolic syndrome and 50 controls found higher DYRK1B expression in the syndrome group, but did **not** establish that those participants had genetically confirmed AOMS3. (keramati2014aformof pages 1-2, mendozacaamal2021twonovelvariants pages 1-2, folon2024pathogenictotallossoffunction pages 10-14, li2024hepaticdyrk1bimpairs pages 1-2)

The primary-study comparison is useful because disease-associated **cellular effects, intrinsic kinase activity, and clinical penetrance are not interchangeable measurements**. (folon2024pathogenictotallossoffunction pages 14-18, detrodassen2024functionalcharacterizationof pages 1-3)

| Source / date / DOI | Evidence / sample | DYRK1B variants | Main phenotype or functional effect | Crucial caveat |
|---|---|---|---|---|
| Keramati et al., *NEJM*, 15 May 2014; [10.1056/NEJMoa1301824](https://doi.org/10.1056/NEJMoa1301824) | Three Iranian founder families: 25 affected and 12 unaffected relatives; genotype–trait comparison included 16 affected carriers and 5 noncarriers | c.304C>T (p.Arg102Cys); p.His90Pro in five unrelated patients and one segregating family | p.Arg102Cys cosegregated with disease; affected members developed coronary disease or MI at mean ages 44.8 years in men and 44.2 years in women. Carriers versus noncarriers: BMI 33.0 vs 23.6 kg/m², fasting glucose 175.8 vs 94.6 mg/dL, and BP 175.3/99.5 vs 110.0/78.0 mmHg. In cells, p.Arg102Cys enhanced adipogenesis, Wnt inhibition, and kinase-independent G6PC induction. (keramati2014aformof pages 5-6, keramati2014aformof pages 6-8, keramati2014aformof pages 8-10, keramati2014aformof pages 4-5) | The original gain-of-function designation concerned cellular metabolic effects; a later intrinsic-kinase assay found reduced activity for p.Arg102Cys, so biochemical and pathway-level function are not equivalent. (ashford2016identificationofdyrk1b pages 14-15) |
| Mendoza-Caamal et al., *Orphanet J Rare Dis*, 30 June 2021; [10.1186/s13023-021-01924-z](https://doi.org/10.1186/s13023-021-01924-z) | 968 Mexican Mestizo adults: 509 with type 2 diabetes and 459 controls; followed by two pedigrees with 26 traceable relatives and 9 carriers | c.755G>A (p.Arg252His), c.202A>C (p.Lys68Gln) | Reported autosomal-dominant cosegregation and full, age-dependent penetrance. Childhood obesity and insulin resistance preceded morbid obesity, hypertriglyceridemia, diabetes at a mean diagnosis age of 34 years, and later hypertension; an 11-year-old p.Arg252His carrier had BMI 30 kg/m² and HOMA-IR 5.44. (mendozacaamal2021twonovelvariants pages 2-3, mendozacaamal2021twonovelvariants pages 1-2, mendozacaamal2021twonovelvariants pages 3-5) | Small family series; pathogenicity relied substantially on segregation and computational modeling rather than direct functional validation. |
| Folon et al., *Diabetes Care*, January 2024; [10.2337/dc23-1851](https://doi.org/10.2337/dc23-1851) | RaDiO case-control study: 9,353 participants; 65 rare heterozygous variants functionally tested; meta-analysis incorporated 52K and TOPMed | 20 P/LP variants; fully inhibitory variants: p.Gly120Val, p.His179Leu, p.Asp259Asn, p.Pro282Leu, p.Arg349Trp, and p.Arg358Ter | P/LP-null carriers had BMI 36 vs 27 kg/m² and obesity in 4/5 (80%) vs 35%; OR 7.9 (95% CI 1.2–155). Diabetes occurred in 4/6 (67%) vs 34%; OR 4.8 (95% CI 0.85–37). Meta-analysis: diabetes OR 2.9 (95% CI 1.4–6.0; P=0.0040). (folon2024pathogenictotallossoffunction pages 10-14) | Strongest evidence supports total loss of function, but carrier numbers were small and confidence intervals wide; cardiac status was unavailable. This does not prove that every earlier AOMS3 missense variant is pathogenic through the same mechanism. (folon2024pathogenictotallossoffunction pages 14-18) |
| Detro-Dassen et al., *Orphanet J Rare Dis*, June 2024; [10.1186/s13023-024-03183-0](https://doi.org/10.1186/s13023-024-03183-0) | HEK-cell biochemical, substrate-phosphorylation, stability, binding, and localization assays | p.Lys68Gln, p.Arg252His | Neither substitution abolished nor enhanced tested catalytic activity; p.Lys68Gln reduced nuclear localization from approximately 80% for wild type to approximately 60%. (detrodassen2024functionalcharacterizationof pages 3-4, detrodassen2024functionalcharacterizationof pages 1-3) | Interpretation remains discordant: p.Lys68Gln segregated with disease in 2021, but Folon et al. classified it as functionally neutral and observed a nonoverweight, nondiabetic 45-year-old carrier. Reduced nuclear import may represent a noncatalytic mechanism, whereas p.Arg252His still lacks a clearly demonstrated molecular defect. (folon2024pathogenictotallossoffunction pages 14-18, detrodassen2024functionalcharacterizationof pages 3-4) |


*Table: Comparison of the principal human AOMS3 genetic and functional studies, emphasizing quantitative findings and conflicts between pathway effects, intrinsic kinase activity, localization, and loss-of-function burden evidence.*

## 2. Etiology, risk, protection, and gene–environment interaction

**Established genetic cause and risk.** The original three Iranian families shared a chromosome-19q13 founder haplotype and a DYRK1B p.Arg102Cys substitution that segregated with the clustered phenotype. A separate p.His90Pro substitution occurred in five unrelated selected patients, with segregation investigated in one family. Subsequently reported heterozygous p.Arg252His and p.Lys68Gln variants segregated with metabolic phenotypes in two Mexican families; a 2024 case–control study provided stronger *class-level* evidence that functionally severe DYRK1B variants predispose to obesity and diabetes. A family history of early, clustered metabolic abnormalities increases suspicion but does not establish molecular causation by itself. (keramati2014aformof pages 4-5, keramati2014aformof pages 6-8, mendozacaamal2021twonovelvariants pages 1-2, folon2024pathogenictotallossoffunction pages 10-14)

**Environmental contribution.** Diet and age plausibly influence expression of metabolic phenotypes; in an experimental study, a high-fat/high-sucrose diet increased mouse hepatic Dyrk1b, whereas two young Mexican carriers developed metabolic abnormalities despite reportedly strict diets. Neither observation quantifies a DYRK1B-specific human diet-by-genotype interaction. No disease-specific toxin, occupational exposure, radiation exposure, infection, sex-specific susceptibility, or established environmental trigger was demonstrated. (mendozacaamal2021twonovelvariants pages 2-3, bhat2022dyrk1bpromoteshepatic pages 3-4)

**Protective factors.** A 2014 phenome-wide report associated DYRK1B p.Leu28Pro with *lower* diabetes odds, adjusted odds ratio **0.30**, 95% CI **0.12–0.71**, but that finding does not establish a clinically validated protective allele for AOMS3. Five p.Leu28Pro carriers in the later Mexican sample had neither diabetes nor AOMS3 findings. Mouse hepatic Dyrk1b knockdown protected against diet-induced steatosis; this is an experimental intervention, **not** evidence that a particular human diet or DYRK1B inhibition prevents inherited AOMS3. General diet and activity interventions remain reasonable cardiometabolic risk reduction, without demonstrated genotype-specific preventive efficacy. (mirshahi2014themetabolicsyndrome pages 6-6, mendozacaamal2021twonovelvariants pages 2-3, bhat2022dyrk1bpromoteshepatic pages 1-3)

## 3. Phenotypes and clinical impact

The following are **phenotype concepts to map to HPO**, rather than asserted HPO accessions: central/abdominal obesity; obesity; insulin resistance; impaired glucose tolerance; type 2 diabetes; hyperglycemia; hypertriglyceridemia; hypertension; premature coronary artery disease or myocardial infarction; and, where documented, hepatic steatosis. No HP identifier was independently retrieved, so an HP number or label is intentionally not guessed. (keramati2014aformof pages 1-2, mendozacaamal2021twonovelvariants pages 1-2, bhat2022dyrk1bpromoteshepatic pages 1-3)

| Phenotype and type | Observed onset, course, and frequency **within studied samples** | Function and well-being |
|---|---|---|
| Abdominal obesity: physical sign | Juvenile onset was reported in the original families; an 11-year-old p.Arg252His carrier had BMI **30 kg/m²**. In the 2024 RaDiO adult subset, obesity occurred in **4/5** carriers of fully inhibitory variants, versus **35%** of noncarriers. Severity ranged from overweight to morbid obesity. | May increase physical and cardiometabolic burden; no AOMS3-specific quality-of-life score was reported. (keramati2014aformof pages 2-4, mendozacaamal2021twonovelvariants pages 3-5, folon2024pathogenictotallossoffunction pages 10-14) |
| Insulin resistance and dysglycemia: laboratory/clinical findings | Insulin resistance was present in young Mexican carriers, including a normoglycemic child; diabetes was diagnosed at a **mean age of 34 years** among characterized carriers. Fully inhibitory-variant carriers in RaDiO had mean fasting glucose **9.4 versus 6.2 mmol/L** in noncarriers. | Diabetes can require sustained monitoring and treatment; no validated syndrome-specific function scale was available. (mendozacaamal2021twonovelvariants pages 2-3, folon2024pathogenictotallossoffunction pages 10-14) |
| Hypertriglyceridemia: laboratory abnormality | Mexican family carriers had mean triglycerides **315.9 mg/dL** while most adults received lipid-lowering treatment; one untreated carrier had **650 mg/dL**. This was not established as a universal DYRK1B-variant finding. | Adds a treatable metabolic risk; individual quality-of-life effect was not measured. (mendozacaamal2021twonovelvariants pages 2-3) |
| Hypertension: clinical sign | Reported after earlier obesity/insulin resistance; **4/5** Mexican carriers older than 40 had hypertension, with mean diagnosis age **47 years**. | Requires ongoing cardiovascular management; no quantified AOMS3-specific disability measure. (mendozacaamal2021twonovelvariants pages 2-3) |
| Coronary artery disease or infarction: clinical complication | All **25 affected relatives selected for clinical characterization** in the original three families had early coronary disease or infarction; mean coronary-event age was **44.8 ± 2.6 years in men** and **44.2 ± 1.8 years in women**. These ascertainment-based numbers are **not** a lifetime risk estimate for all DYRK1B carriers. | Potentially serious morbidity and premature mortality, but no disease-specific survival estimate. (keramati2014aformof pages 4-5, folon2024pathogenictotallossoffunction pages 14-18) |
| Hepatic steatosis/NASH: possible organ complication | DYRK1B was higher in human NASH tissue and experimentally promoted steatohepatitis in mice; prevalence among *genetically confirmed AOMS3 patients* has not been established. | Liver consequences cannot be quantified for AOMS3 from these experiments. (bhat2022dyrk1bpromoteshepatic pages 1-3) |

The Mexican study also reported increased pulse-wave velocity in its characterized carriers, including people without diagnosed hypertension, and greater urinary albumin/creatinine ratio in p.Lys68Gln than p.Arg252His carriers. These are small-study observations, not validated universal diagnostic criteria. No characteristic behavioral or psychiatric syndrome was established for classic AOMS3. (mendozacaamal2021twonovelvariants pages 2-3)

## 4. Genetic and molecular information

**Gene and variants.** DYRK1B lies in the original chromosome-19q13 linkage interval; the 2014 peak linkage score was **6.34** after including unaffected relatives. The original missense substitution is p.Arg102Cys, reported as **c.304C>T**; the later Mexican variants are **c.755G>A, p.Arg252His**, and **c.202A>C, p.Lys68Gln**. They were described as heterozygous familial variants. The 2024 study used DYRK1B transcript **NM_004714.3**, examined **65** rare heterozygous variants in **9,353** participants, and classified **20** as pathogenic/likely pathogenic under its functional-plus-ACMG approach. The six “fully inhibitory” variants were **p.Gly120Val, p.His179Leu, p.Asp259Asn, p.Pro282Leu, p.Arg349Trp, and p.Arg358Ter**. The final designation applies to the **study’s assay and classification framework**; independent, patient-specific clinical classification still matters. (keramati2014aformof pages 2-4, mendozacaamal2021twonovelvariants pages 2-3, folon2024pathogenictotallossoffunction pages 6-10, folon2024pathogenictotallossoffunction pages 10-14)

**Population data and interpretation conflict.** In the Mexican report, p.Arg252His and p.Lys68Gln were absent from 1000 Genomes; reported Latino-population frequencies were approximately **0.00008677** and **0.00005783**, respectively. These are not estimates of AOMS3 prevalence. Although the original p.Arg102Cys cell phenotype appeared stronger than wild type, a subsequent direct biochemical assay found **reduced intrinsic kinase activity**. Direct 2024 assays found **neither increased nor abolished tested catalytic activity** for p.Lys68Gln or p.Arg252His; p.Lys68Gln nevertheless showed reduced nuclear localization. Importantly, the 2024 cohort investigators called p.Lys68Gln **neutral** in their assay and described a **45-year-old, nonoverweight, nondiabetic** carrier. A 2026 case report explicitly treated p.Arg252His as a **variant of uncertain significance**. Thus, neither rarity nor a reported family association warrants indiscriminate assignment of “pathogenic gain-of-function” to every DYRK1B missense allele. (mendozacaamal2021twonovelvariants pages 5-6, ashford2016identificationofdyrk1b pages 14-15, detrodassen2024functionalcharacterizationof pages 3-4, folon2024pathogenictotallossoffunction pages 14-18, giri2026araremonogenic pages 4-5)

A previously reported **c.520+1G>A** splice-site variant in a father and two daughters was described as likely loss-of-function with metabolic syndrome and variable cognitive involvement. A separate list of null splice, nonsense, and frameshift alleles appears in supplemental population analyses; their presence in sequencing resources does not mean each has been individually established as causing the full AOMS3 phenotype. The evidence reviewed concerns inherited/constitutional variants, not a somatic cancer mutation as the cause of AOMS3. No validated AOMS3 modifier gene, disease-specific methylation signature, recurrent large chromosomal rearrangement, or founder effect outside the original Iranian haplotype was demonstrated. (folon2024pathogenictotallossoffunction pages 6-10, folon2024pathogenictotallossoffunctiona pages 4-11, keramati2014aformof pages 4-5)

## 5. Environmental information

An energy-rich diet is an experimentally demonstrated modifier of **Dyrk1b expression and metabolic disease in mice**; this does not establish the magnitude of its effect among human mutation carriers. Dietary pattern, physical activity, alcohol, and smoking are clinically relevant to ordinary obesity, diabetes, and coronary risk but were not isolated as causal or protective factors *specific to AOMS3*. No infectious agent or transmissible mechanism has been identified; antimicrobial or vaccine approaches do not target this Mendelian cause. (mendozacaamal2021twonovelvariants pages 2-3, bhat2022dyrk1bpromoteshepatic pages 3-4)

## 6. Mechanism and pathophysiology

**Ordered causal chain, with evidence level at each branch:**

1. An inherited DYRK1B alteration **leads to** altered DYRK1B molecular behavior; **which behavior depends on the allele**: p.Arg102Cys enhanced selected cellular readouts, p.Lys68Gln impaired nuclear import in cells, and several 2024 variants strongly inhibited an experimental functional readout. No single universal gain- or loss-of-function rule has been demonstrated. **Human genetics plus cell assays.** (keramati2014aformof pages 6-8, folon2024pathogenictotallossoffunction pages 10-14, detrodassen2024functionalcharacterizationof pages 3-4)
2. **Adipose branch:** expression of DYRK1B, particularly p.Arg102Cys in 3T3-L1 cells, **leads to** reduced SHH/Gli and Wnt signaling and increased C/EBPα/PPARγ-associated adipogenic differentiation; this **may lead to** greater abdominal adiposity in carriers. The last human tissue-to-symptom link is **inferred**, not directly demonstrated in a patient biopsy. (keramati2014aformof pages 5-6, keramati2014aformof pages 6-8)
3. **Hepatic lipid branch:** higher liver Dyrk1b **leads to** kinase-independent mTORC2 activation and increased lipogenic programs, fatty-acid uptake, and triglyceride secretion in mice; this **leads to** steatosis, inflammation/fibrosis, and hyperlipidemia in the models. Whether the same entire chain operates in each AOMS3 genotype is **inferred**. (bhat2022dyrk1bpromoteshepatic pages 1-3, bhat2022dyrk1bpromoteshepatic pages 6-8)
4. **Hepatic insulin-resistance branch:** increased membrane diacylglycerol downstream of hepatic lipogenesis **leads to** PKCε recruitment and inhibitory insulin-receptor-kinase Thr1150 phosphorylation; this **results in** impaired insulin signaling and reduced glycogen storage in mice, potentially contributing to human dysglycemia **by inference**. (bhat2022dyrk1bpromoteshepatic pages 1-3, bhat2022dyrk1bpromoteshepatic pages 13-15)
5. **Parallel hepatic glucose branch:** DYRK1B-associated G6PC expression in HepG2 cells, and DYRK1B-driven WBP2 degradation or FOXO1 nuclear retention in later mouse/cell experiments, **lead to** greater modeled hepatic glucose output or impaired glucose homeostasis; the exact combination of branches operating in variant-positive humans remains **unproven**. (keramati2014aformof pages 6-8, li2024hepaticdyrk1bimpairs pages 1-2, li2025dyrk1bphosphorylatesfoxo1 pages 1-2)
6. Central adiposity plus glucose and lipid abnormalities **may lead to** hypertension and premature coronary disease. Their coexistence is **observed in the original families**, but a complete molecular path from DYRK1B to human atherosclerotic lesions has **not** been demonstrated. (keramati2014aformof pages 1-2, keramati2014aformof pages 4-5, folon2024pathogenictotallossoffunction pages 14-18)

**Mechanistic qualifications.** The original 2014 HepG2 experiment found that p.Arg102Cys strengthened glucose-6-phosphatase expression and that a kinase-defective control also retained the wild-type protein’s G6PC-inducing effect: this is a **kinase-independent G6PC readout**, not proof of globally increased enzyme activity. The 2022 liver study likewise reported a **kinase-independent mTORC2/lipogenesis branch**, but the 2024 study linked hepatic insulin-signaling impairment to **kinase-dependent WBP2 ubiquitination and proteasomal depletion**. A 2025 study described DYRK1B phosphorylation of **FOXO1 Thr467/Ser468**, reduced AKT-dependent FOXO1 Thr24/Ser256 phosphorylation, FOXO1 nuclear retention, and increased gluconeogenic gene expression. These experiments assess **different pathways and model systems**, rather than refuting one another outright. (keramati2014aformof pages 6-8, bhat2022dyrk1bpromoteshepatic pages 1-3, li2024hepaticdyrk1bimpairs pages 1-2, li2025dyrk1bphosphorylatesfoxo1 pages 1-2)

**Tissues, omics, and confidence.** Human NASH biopsies (**27** cases and **20** controls) showed higher DYRK1B protein; this is human tissue association, not evidence that these patients carried AOMS3 variants. Mouse and cell work measured lipogenic transcripts/proteins, membrane diacylglycerol, and, in 2024, quantitative proteomic reduction of WBP2. No replicated, *variant-positive AOMS3*-specific single-cell atlas, spatial-transcriptomic profile, metabolomic/lipidomic diagnostic signature, or disease-specific epigenetic mechanism was found. Relevant biological-process concepts for subsequent GO mapping are adipocyte differentiation, gluconeogenesis, fatty-acid synthesis, insulin-receptor signaling, and protein phosphorylation; relevant cellular-process hypotheses include muscle autophagy. **GO identifiers were not independently verified.** (bhat2022dyrk1bpromoteshepatic pages 1-3, li2024hepaticdyrk1bimpairs pages 1-2, bhat2022dyrk1bpromotesautophagy pages 1-3)

## 7. Anatomical structures affected

The strongest observed sites are **abdominal adipose tissue** (central fat accumulation), the **endocrine/metabolic axis involving liver and glucose homeostasis**, and the **coronary arteries/heart** in the original affected families. Hepatocytes and adipocyte precursors were directly studied in experimental work; vascular disease is a human clinical finding, not proof of direct DYRK1B injury in vascular cells. Skeletal-muscle myoblast studies provide a plausible additional tissue pathway, but muscle abnormalities are not a required defining sign of AOMS3. DYRK1B was measured in nuclear and cytoplasmic fractions in liver experiments; p.Lys68Gln reduced nuclear import in transfected cells. Lateralization is not a characteristic reported feature. Cell concepts for CL mapping are adipocyte precursor, adipocyte, hepatocyte, and myoblast; nuclear/cytoplasmic compartments are candidates for GO cellular-component mapping. **No exact CL, UBERON, or GO cellular-component identifier was verified.** (keramati2014aformof pages 1-2, bhat2022dyrk1bpromoteshepatic pages 1-3, detrodassen2024functionalcharacterizationof pages 3-4, bhat2022dyrk1bpromotesautophagy pages 1-3)

## 8. Temporal development

The best-documented pattern is **insidious, chronic, and age-dependent**: childhood central obesity/insulin resistance, subsequent diabetes and dyslipidemia, and later hypertension or coronary events. Two especially young Mexican carriers were **11** and **18** years old; the 11-year-old already had obesity and insulin resistance. Among characterized Mexican carriers, mean diabetes-diagnosis age was **34 years**, and mean hypertension-diagnosis age was **47 years**; the original families’ selected coronary cases had mean onset in the mid-40s. These ages cannot be turned into a universal sequence or penetrance curve. No validated AOMS3 stages, standardized progression rate, spontaneous remission rate, critical intervention window, or lifelong survival trajectory has been reported. Metabolic components can improve under treatment without reversing an inherited genotype. (mendozacaamal2021twonovelvariants pages 3-5, mendozacaamal2021twonovelvariants pages 2-3, keramati2014aformof pages 4-5)

## 9. Inheritance and population

The original and Mexican pedigrees were interpreted as **autosomal dominant**; the Mexican authors reported complete penetrance *in their studied families*, with **nine carriers among 26 traceable relatives** and age-dependent variable expressivity. A later unaffected p.Lys68Gln adult carrier and a mildly affected p.Arg252His mother caution against treating this as proven, age-independent **100% penetrance for every allele**. The original three Iranian pedigrees shared a **6.1-Mbp** haplotype consistent with a founder effect. No population-based AOMS3 prevalence, annual incidence, carrier frequency for all pathogenic alleles, reliable male:female ratio, genetic anticipation, or germline-mosaicism frequency was identified. Neither the selected Iranian families nor the Mexican and French samples justify extrapolating a geographic population prevalence. Consanguinity is not required by the documented heterozygous inheritance. (mendozacaamal2021twonovelvariants pages 1-2, keramati2014aformof pages 4-5, folon2024pathogenictotallossoffunction pages 14-18, giri2026araremonogenic pages 1-2)

In the 2024 RaDiO study, the **unstratified group of 65 rare heterozygous variants was not associated** with obesity or diabetes. After functional stratification, **4/5 adult carriers of fully inhibitory variants** had obesity, compared with **35%** of noncarriers: odds ratio **7.9**, 95% CI **1.2–155**. Diabetes in the same study was **4/6 versus 34%**, odds ratio **4.8**, 95% CI **0.85–37**, a **nominal, not conventionally significant**, cohort result; the three-study meta-analysis estimated odds ratio **2.9**, 95% CI **1.4–6.0**, **P=0.0040**. Wide intervals and small variant-carrier denominators are material limitations. (folon2024pathogenictotallossoffunction pages 10-14)

## 10. Diagnostics

**Clinical assessment:** document waist distribution/BMI, blood pressure, fasting glucose and HbA1c, fasting lipid profile, and family history of childhood obesity, difficult-to-control diabetes, and premature coronary disease. Insulin-resistance indices and oral glucose-tolerance measurements may further characterize a family; evaluate coronary symptoms and standard cardiovascular risks as clinically indicated. Liver assessment is appropriate when steatotic-liver disease is suspected, but biopsy or imaging is **not** an AOMS3-specific confirmatory test. Neither ECG, cardiac stress testing, biopsy, nor any omics assay has a validated *syndrome-specific* diagnostic signature. Common metabolic-syndrome criteria characterize the phenotype; they do not determine its DYRK1B etiology. (keramati2014aformof pages 1-2, mendozacaamal2021twonovelvariants pages 2-3, folon2024pathogenictotallossoffunction pages 10-14, bhat2022dyrk1bpromoteshepatic pages 1-3)

**Molecular approach:** for convincing multigenerational early-onset clustering, consider a rare-obesity/metabolic-syndrome sequencing panel **that actually includes DYRK1B**, exome sequencing, or, where an identified family variant exists, targeted testing with segregation analysis. The founding study used linkage plus **whole-exome sequencing**, and the 2024 cohort sequenced coding DYRK1B and functionally investigated candidates. Whole-genome sequencing could interrogate noncoding or structural candidates when clinically justified, but incremental diagnostic yield in AOMS3 is **not established**. Interpret each allele against current ACMG/AMP criteria, ancestry-aware frequencies, phenotype, segregation, and functional tests; a computational damaging prediction alone is insufficient. Confirmed DYRK1B familial variants can guide cascade evaluation. No AOMS3-specific indication was found for karyotyping, FISH, chromosomal microarray as a primary test, mitochondrial DNA sequencing, repeat-expansion testing, or liquid biopsy. Broader testing can still be clinically warranted by another differential diagnosis. (keramati2014aformof pages 2-4, folon2024pathogenictotallossoffunction pages 6-10, mendozacaamal2021twonovelvariants pages 2-3, folon2024pathogenictotallossoffunction pages 14-18)

The differential includes much more common **polygenic/environmental metabolic syndrome**, other inherited obesity or lipodystrophy disorders, and alternative causes of dysglycemia and premature coronary disease. A young patient can resemble polycystic ovarian syndrome: a 2026 patient originally given that diagnosis carried DYRK1B p.Arg252His, although the variant was explicitly a VUS. Distinguishing evidence is the full family pattern together with carefully classified genotype, not diabetes or obesity alone. (giri2026araremonogenic pages 1-2, giri2026araremonogenic pages 4-5)

## 11. Outcome and prognosis

Premature coronary disease, diabetes, hypertension, severe obesity, and possible steatotic liver disease are the principal potential morbidity domains. The **25 original selected affected family members with early coronary disease** do not define a population mortality rate or survival probability. No reliable AOMS3-specific 5-/10-year survival, life expectancy, cause-specific death rate, disability-adjusted burden, EQ-5D, SF-36, or validated molecular prognostic biomarker was found. Earlier onset or greater severity plausibly raises clinical concern, but no validated genotype-specific prognostic model exists; in particular, the 2024 functional-variant cohort lacked coronary-status information. Treatment may improve measured risk factors, but full syndrome reversal has not been quantified. (keramati2014aformof pages 4-5, folon2024pathogenictotallossoffunction pages 14-18, giri2026araremonogenic pages 1-2)

## 12. Treatment and real-world implementation

**Current practice is component-directed**, rather than an approved DYRK1B-genotype-specific regimen: provide individualized weight-management support; treat diabetes, dyslipidemia, and hypertension according to applicable clinical practice; and assess/treat established coronary disease. The Mexican families’ adults largely received pharmacological treatment for dyslipidemia, yet mean triglycerides remained elevated. No validated AOMS3-specific drug selection, dosing rule, pharmacogenomic response marker, weight-loss surgery outcome, or treatment-response percentage was found. Ontology concepts for later NCIT mapping include lifestyle intervention, lipid-lowering treatment, antihypertensive treatment, antidiabetic treatment, and genetic counseling; **exact NCIT intervention IDs were not independently verified**. (mendozacaamal2021twonovelvariants pages 2-3)

A **single 2026 human case**, included here as subsequent context rather than evidence for 2023–2024 efficacy, reported improved HbA1c **9.1% to 7.7%** over six months after adding the SGLT2 inhibitor **dapagliflozin** in a 21-year-old p.Arg252His carrier. Other treatments and diet changed as well; this is **not** a controlled DYRK1B-specific treatment effect, and that variant was classified as a VUS in the report. (giri2026araremonogenic pages 1-2, giri2026araremonogenic pages 4-5, giri2026araremonogenic pages 5-6)

**Experimental targeting:** hepatic inhibition with **AZ191** improved glucose homeostasis in mice in the 2024 and 2025 experiments. A 2025 study reported that the investigational DYRK1B inhibitor **KS-40070** reduced adipogenesis in cultured cells and improved obesity-associated measures in diet-induced obese mice. These were **preclinical** findings, not established AOMS3 treatment: some human disease-associated variants show loss-of-function or noncatalytic mechanisms, so indiscriminate kinase inhibition cannot be assumed beneficial for every genotype. No AOMS3-specific registered interventional trial, approved DYRK1B-targeted treatment, gene/cell/RNA therapy, or immunotherapy was identified in the retrieved material. Chemical terms for subsequent CHEBI curation include glucose, triglycerides, diacylglycerol, AZ191, and dapagliflozin where applicable; **CHEBI IDs were not verified**. (li2024hepaticdyrk1bimpairs pages 1-2, li2025dyrk1bphosphorylatesfoxo1 pages 1-2, kang2025discoveryofa pages 1-2, folon2024pathogenictotallossoffunction pages 14-18)

## 13. Prevention

**Primary prevention of the inherited genotype is not feasible through lifestyle modification.** General healthy-lifestyle measures may lower conventional cardiometabolic risk, but a genotype-specific risk reduction has not been measured. **Secondary prevention** consists of appropriate familial genetic counseling and targeted evaluation of relatives when a convincingly classified familial variant is known, together with early monitoring of weight distribution, glycemia, lipids, and blood pressure. **Tertiary prevention** targets diabetes and cardiovascular complications, including indicated coronary risk management. No universal newborn screen, population AOMS3 genetic-screening program, preventive vaccine, environmental decontamination strategy, or validated disease-specific drug prophylaxis was identified. Reproductive counseling may discuss autosomal-dominant transmission when familial pathogenicity is established; options such as prenatal or preimplantation testing require variant-specific counseling rather than automatic application to a VUS. (mendozacaamal2021twonovelvariants pages 1-2, folon2024pathogenictotallossoffunction pages 10-14, folon2024pathogenictotallossoffunction pages 14-18, giri2026araremonogenic pages 4-5)

## 14. Other species and natural disease

A **naturally occurring bovine DYRK1B-associated phenotype** was described in a Holstein heifer with epilepsy, focal-to-generalized seizures, and brainstem axonal degeneration/gliosis. Whole-genome sequencing found the heterozygous bovine splice-site variant **NM_001081515.1:c.-101-1G>A**, considered likely to cause haploinsufficiency. **This is not a documented case of bovine AOMS3**: its dominant observed phenotype was neurological, and causality is supported by one animal and predicted splice consequences rather than a replicated cattle series. No established AOMS3-like spontaneous disease or breed-specific metabolic-syndrome prevalence was found in other species. There is no zoonotic transmission because the condition under study is inherited, not infectious. Exact NCBITaxon, animal gene-ID, and VBO breed-term identifiers were not independently retrieved. (jacinto2023dyrk1bhaploinsufficiencyin pages 1-2, jacinto2023dyrk1bhaploinsufficiencyin pages 2-3)

## 15. Model organisms and experimental systems

**Mouse liver models** included high-fat/high-sucrose feeding, AAV-driven wild-type or kinase-defective hepatic Dyrk1b expression, hepatic knockdown, and mTORC2-pathway genetic disruption. They reproduce aspects of steatosis, lipids, insulin resistance, and diet dependence, and mTORC2 disruption rescued Dyrk1b-driven NASH in this context. Importantly, the 2022 JCI evidence largely manipulated **gene expression**; it should **not** be described as proof that an R102C knock-in mouse recapitulates all human clinical features. Later mouse liver-specific Dyrk1b ablation protected against diet-induced hyperglycemia. (bhat2022dyrk1bpromoteshepatic pages 1-3, bhat2022dyrk1bpromoteshepatic pages 13-15, bhat2022dyrk1bpromoteshepatic pages 3-4, li2025dyrk1bphosphorylatesfoxo1 pages 1-2)

**Cell models** included 3T3-L1 preadipocytes for p.Arg102Cys adipogenesis, HepG2 cells for G6PC expression, HEK293/related cells for Wnt reporters, cyclin-D1 or SF3B1 phosphorylation and nuclear localization, and C2C12 myoblasts for differentiation/autophagy. **Zebrafish CRISPR Dyrk1b knockout** caused poor myotome development, reduced myosin-heavy-chain expression, and embryonic lethality, showing a conserved developmental function—not faithful reproduction of adult human AOMS3. Models can dissect pathway or therapeutic hypotheses but have not validated human penetrance, coronary-event risk, or clinical inhibitor efficacy. No disease-specific iPSC/organoid or replicated single-cell/spatial AOMS3 model was identified. (keramati2014aformof pages 6-8, folon2024pathogenictotallossoffunction pages 6-10, detrodassen2024functionalcharacterizationof pages 3-4, bhat2022dyrk1bpromotesautophagy pages 1-3)

## Selected exact abstract statements and primary-source links

- **Original human genetics — 15 May 2014:** “The R102C allele showed gain-of-function activities by potentiating these effects.” This refers to the reported cellular adipogenesis and glucose-6-phosphatase effects, **not** a direct demonstration of increased intrinsic kinase activity. Keramati *et al.*, *N Engl J Med* **370:**1909–1919. https://doi.org/10.1056/NEJMoa1301824. (keramati2014aformof pages 1-2, ashford2016identificationofdyrk1b pages 14-15)
- **Mexican families — 30 June 2021:** “For the first time, we describe age-dependent variable expressivity of this entity, with central obesity and insulin resistance apparent in childhood”. Mendoza-Caamal *et al.*, *Orphanet J Rare Dis* **16:**291. https://doi.org/10.1186/s13023-021-01924-z. (mendozacaamal2021twonovelvariants pages 1-2)
- **Functional cohort — 2024:** “P/LP, total loss-of-function DYRK1B variants cause monogenic obesity associated with type 2 diabetes.” Folon *et al.*, *Diabetes Care* **47:**444–451. https://doi.org/10.2337/dc23-1851. (folon2024pathogenictotallossoffunction pages 1-6, folon2024pathogenictotallossoffunction pages 10-14)
- **Variant reassessment — June 2024:** “The pathogenicity of DYRK1B variants does not necessarily correlate with the gain or loss of catalytic activity, but can be due to altered non-enzymatic characteristics such as subcellular localization.” Detro-Dassen *et al.*, *Orphanet J Rare Dis* **19:**233. https://doi.org/10.1186/s13023-024-03183-0. (detrodassen2024functionalcharacterizationof pages 1-3)
- **Hepatic experimental mechanism — February 2022:** “Dyrk1b increased DNL by activating mTORC2 in a kinase-independent fashion.” Bhat *et al.*, *J Clin Invest* **132:**e153724. https://doi.org/10.1172/JCI153724. (bhat2022dyrk1bpromoteshepatic pages 1-3)
- **Newer glucose mechanism — April 2025:** “Liver-specific Dyrk1b conditional knockout mice were protected from diet-induced hyperglycemia.” Li *et al.*, *Nucleic Acids Res* **53**. https://doi.org/10.1093/nar/gkaf319. This is **animal-model** evidence, not a human treatment trial. (li2025dyrk1bphosphorylatesfoxo1 pages 1-2)

**Ontology-curation note.** The user-supplied **MONDO:0014352** remains a candidate cross-reference requiring direct MONDO-label verification. The reviewed sources established the **concepts** for phenotype, mechanism, cell, anatomy, drug, and intervention annotation, but did not securely expose corresponding **HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, or HGNC IDs with their exact labels**. Consequently, this report intentionally leaves those CURIEs blank rather than assigning plausible-looking but unchecked identifiers. Disease-specific PMID values and unverified Orphanet/ICD/MeSH cross-references likewise require direct registry validation before knowledge-base ingestion. (paolacci2019mendeliannonsyndromicobesity pages 1-2, folon2024pathogenictotallossoffunctiona pages 4-11, mendozacaamal2021twonovelvariants pages 1-2)

References

1. (keramati2014aformof pages 1-2): Ali R. Keramati, Mohsen Fathzadeh, Gwang-Woong Go, Rajvir Singh, Murim Choi, Saeed Faramarzi, Shrikant Mane, Mohammad Kasaei, Kazem Sarajzadeh-Fard, John Hwa, Kenneth K. Kidd, Mohammad A. Babaee Bigi, Reza Malekzadeh, Adallat Hosseinian, Masoud Babaei, Richard P. Lifton, and Arya Mani. A form of the metabolic syndrome associated with mutations in<i>dyrk1b</i>. New England Journal of Medicine, 370:1909-1919, May 2014. URL: https://doi.org/10.1056/nejmoa1301824, doi:10.1056/nejmoa1301824. This article has 168 citations and is from a highest quality peer-reviewed journal.

2. (folon2024pathogenictotallossoffunction pages 10-14): Lise Folon, Morgane Baron, Victoria Scherrer, Bénédicte Toussaint, Emmanuel Vaillant, Hélène Loiselle, Aurélie Dechaume, Frédérique De Pooter, Raphaël Boutry, Mathilde Boissel, Aboubacar Diallo, Lijiao Ning, Beverley Balkau, Guillaume Charpentier, Sylvia Franc, Michel Marre, Mehdi Derhourhi, Philippe Froguel, and Amélie Bonnefond. Pathogenic, total loss-of-function dyrk1b variants cause monogenic obesity associated with type 2 diabetes. Diabetes care, Jan 2024. URL: https://doi.org/10.2337/dc23-1851, doi:10.2337/dc23-1851. This article has 16 citations and is from a highest quality peer-reviewed journal.

3. (folon2024pathogenictotallossoffunction pages 14-18): Lise Folon, Morgane Baron, Victoria Scherrer, Bénédicte Toussaint, Emmanuel Vaillant, Hélène Loiselle, Aurélie Dechaume, Frédérique De Pooter, Raphaël Boutry, Mathilde Boissel, Aboubacar Diallo, Lijiao Ning, Beverley Balkau, Guillaume Charpentier, Sylvia Franc, Michel Marre, Mehdi Derhourhi, Philippe Froguel, and Amélie Bonnefond. Pathogenic, total loss-of-function dyrk1b variants cause monogenic obesity associated with type 2 diabetes. Diabetes care, Jan 2024. URL: https://doi.org/10.2337/dc23-1851, doi:10.2337/dc23-1851. This article has 16 citations and is from a highest quality peer-reviewed journal.

4. (mendozacaamal2021twonovelvariants pages 1-2): Elvia C. Mendoza-Caamal, Francisco Barajas-Olmos, Elaheh Mirzaeicheshmeh, Ian Ilizaliturri-Flores, Carlos A. Aguilar-Salinas, Donaji V. Gómez-Velasco, Isabel Cicerón-Arellano, Adriana Reséndiz-Rodríguez, Angélica Martínez-Hernández, Cecilia Contreras-Cubas, Sergio Islas-Andrade, Carlos Zerrweck, Humberto García-Ortiz, and Lorena Orozco. Two novel variants in dyrk1b causative of aoms3: expanding the clinical spectrum. Orphanet Journal of Rare Diseases, Jun 2021. URL: https://doi.org/10.1186/s13023-021-01924-z, doi:10.1186/s13023-021-01924-z. This article has 15 citations and is from a peer-reviewed journal.

5. (paolacci2019mendeliannonsyndromicobesity pages 1-2): S. Paolacci, G. Pompucci, B. Paolini, Irene Del Ciondolo, G. Miggiano, B. Aquilanti, A. Scaramuzza, V. Velluti, G. Matera, L. Gagliardi, and M. Bertelli. Mendelian non-syndromic obesity. Acta Bio Medica : Atenei Parmensis, 90:87-89, Sep 2019. URL: https://doi.org/10.23750/abm.v90i10-s.8766, doi:10.23750/abm.v90i10-s.8766. This article has 24 citations.

6. (detrodassen2024functionalcharacterizationof pages 1-3): Silvia Detro-Dassen, Anna Sternberg, Sonja Maria Lehmann, Katharina Schwandt, Stefan Düsterhöft, and Walter Becker. Functional characterization of two dyrk1b variants causative of aoms3. Orphanet Journal of Rare Diseases, Jun 2024. URL: https://doi.org/10.1186/s13023-024-03183-0, doi:10.1186/s13023-024-03183-0. This article has 3 citations and is from a peer-reviewed journal.

7. (li2024hepaticdyrk1bimpairs pages 1-2): Lianju Li, Yaoyu Zou, Chongrong Shen, Na Chen, Muye Tong, Ruixin Liu, Jiqiu Wang, and Guang Ning. Hepatic dyrk1b impairs systemic glucose homeostasis by modulating wbp2 expression in a kinase activity-dependent manner. Sep 2024. URL: https://doi.org/10.1016/j.heliyon.2024.e36726, doi:10.1016/j.heliyon.2024.e36726. This article has 4 citations.

8. (keramati2014aformof pages 5-6): Ali R. Keramati, Mohsen Fathzadeh, Gwang-Woong Go, Rajvir Singh, Murim Choi, Saeed Faramarzi, Shrikant Mane, Mohammad Kasaei, Kazem Sarajzadeh-Fard, John Hwa, Kenneth K. Kidd, Mohammad A. Babaee Bigi, Reza Malekzadeh, Adallat Hosseinian, Masoud Babaei, Richard P. Lifton, and Arya Mani. A form of the metabolic syndrome associated with mutations in<i>dyrk1b</i>. New England Journal of Medicine, 370:1909-1919, May 2014. URL: https://doi.org/10.1056/nejmoa1301824, doi:10.1056/nejmoa1301824. This article has 168 citations and is from a highest quality peer-reviewed journal.

9. (keramati2014aformof pages 6-8): Ali R. Keramati, Mohsen Fathzadeh, Gwang-Woong Go, Rajvir Singh, Murim Choi, Saeed Faramarzi, Shrikant Mane, Mohammad Kasaei, Kazem Sarajzadeh-Fard, John Hwa, Kenneth K. Kidd, Mohammad A. Babaee Bigi, Reza Malekzadeh, Adallat Hosseinian, Masoud Babaei, Richard P. Lifton, and Arya Mani. A form of the metabolic syndrome associated with mutations in<i>dyrk1b</i>. New England Journal of Medicine, 370:1909-1919, May 2014. URL: https://doi.org/10.1056/nejmoa1301824, doi:10.1056/nejmoa1301824. This article has 168 citations and is from a highest quality peer-reviewed journal.

10. (keramati2014aformof pages 8-10): Ali R. Keramati, Mohsen Fathzadeh, Gwang-Woong Go, Rajvir Singh, Murim Choi, Saeed Faramarzi, Shrikant Mane, Mohammad Kasaei, Kazem Sarajzadeh-Fard, John Hwa, Kenneth K. Kidd, Mohammad A. Babaee Bigi, Reza Malekzadeh, Adallat Hosseinian, Masoud Babaei, Richard P. Lifton, and Arya Mani. A form of the metabolic syndrome associated with mutations in<i>dyrk1b</i>. New England Journal of Medicine, 370:1909-1919, May 2014. URL: https://doi.org/10.1056/nejmoa1301824, doi:10.1056/nejmoa1301824. This article has 168 citations and is from a highest quality peer-reviewed journal.

11. (keramati2014aformof pages 4-5): Ali R. Keramati, Mohsen Fathzadeh, Gwang-Woong Go, Rajvir Singh, Murim Choi, Saeed Faramarzi, Shrikant Mane, Mohammad Kasaei, Kazem Sarajzadeh-Fard, John Hwa, Kenneth K. Kidd, Mohammad A. Babaee Bigi, Reza Malekzadeh, Adallat Hosseinian, Masoud Babaei, Richard P. Lifton, and Arya Mani. A form of the metabolic syndrome associated with mutations in<i>dyrk1b</i>. New England Journal of Medicine, 370:1909-1919, May 2014. URL: https://doi.org/10.1056/nejmoa1301824, doi:10.1056/nejmoa1301824. This article has 168 citations and is from a highest quality peer-reviewed journal.

12. (ashford2016identificationofdyrk1b pages 14-15): Anne L. Ashford, Tom P. J. Dunkley, Mark Cockerill, Rachel A. Rowlinson, Lisa M. Baak, Raffaella Gallo, Kathryn Balmanno, Louise M. Goodwin, Richard A. Ward, Pamela A. Lochhead, Sylvie Guichard, Kevin Hudson, and Simon J. Cook. Identification of dyrk1b as a substrate of erk1/2 and characterisation of the kinase activity of dyrk1b mutants from cancer and metabolic syndrome. Cellular and Molecular Life Sciences: CMLS, 73:883-900, Sep 2015. URL: https://doi.org/10.1007/s00018-015-2032-x, doi:10.1007/s00018-015-2032-x. This article has 40 citations.

13. (mendozacaamal2021twonovelvariants pages 2-3): Elvia C. Mendoza-Caamal, Francisco Barajas-Olmos, Elaheh Mirzaeicheshmeh, Ian Ilizaliturri-Flores, Carlos A. Aguilar-Salinas, Donaji V. Gómez-Velasco, Isabel Cicerón-Arellano, Adriana Reséndiz-Rodríguez, Angélica Martínez-Hernández, Cecilia Contreras-Cubas, Sergio Islas-Andrade, Carlos Zerrweck, Humberto García-Ortiz, and Lorena Orozco. Two novel variants in dyrk1b causative of aoms3: expanding the clinical spectrum. Orphanet Journal of Rare Diseases, Jun 2021. URL: https://doi.org/10.1186/s13023-021-01924-z, doi:10.1186/s13023-021-01924-z. This article has 15 citations and is from a peer-reviewed journal.

14. (mendozacaamal2021twonovelvariants pages 3-5): Elvia C. Mendoza-Caamal, Francisco Barajas-Olmos, Elaheh Mirzaeicheshmeh, Ian Ilizaliturri-Flores, Carlos A. Aguilar-Salinas, Donaji V. Gómez-Velasco, Isabel Cicerón-Arellano, Adriana Reséndiz-Rodríguez, Angélica Martínez-Hernández, Cecilia Contreras-Cubas, Sergio Islas-Andrade, Carlos Zerrweck, Humberto García-Ortiz, and Lorena Orozco. Two novel variants in dyrk1b causative of aoms3: expanding the clinical spectrum. Orphanet Journal of Rare Diseases, Jun 2021. URL: https://doi.org/10.1186/s13023-021-01924-z, doi:10.1186/s13023-021-01924-z. This article has 15 citations and is from a peer-reviewed journal.

15. (detrodassen2024functionalcharacterizationof pages 3-4): Silvia Detro-Dassen, Anna Sternberg, Sonja Maria Lehmann, Katharina Schwandt, Stefan Düsterhöft, and Walter Becker. Functional characterization of two dyrk1b variants causative of aoms3. Orphanet Journal of Rare Diseases, Jun 2024. URL: https://doi.org/10.1186/s13023-024-03183-0, doi:10.1186/s13023-024-03183-0. This article has 3 citations and is from a peer-reviewed journal.

16. (bhat2022dyrk1bpromoteshepatic pages 3-4): Neha Bhat, Anand Narayanan, Mohsen Fathzadeh, Mario Kahn, Dongyan Zhang, Leigh Goedeke, Arpita Neogi, Rebecca L. Cardone, Richard G. Kibbey, Carlos Fernandez-Hernando, Henry N. Ginsberg, Dhanpat Jain, Gerald I. Shulman, and Arya Mani. Dyrk1b promotes hepatic lipogenesis by bypassing canonical insulin signaling and directly activating mtorc2 in mice. Journal of Clinical Investigation, Feb 2022. URL: https://doi.org/10.1172/jci153724, doi:10.1172/jci153724. This article has 45 citations and is from a highest quality peer-reviewed journal.

17. (mirshahi2014themetabolicsyndrome pages 6-6): T. Mirshahi, M. Murray, and D. Carey. The metabolic syndrome and dyrk1b. The New England journal of medicine, 371 8:785, Aug 2014. URL: https://doi.org/10.1056/nejmc1408235, doi:10.1056/nejmc1408235. This article has 9 citations and is from a highest quality peer-reviewed journal.

18. (bhat2022dyrk1bpromoteshepatic pages 1-3): Neha Bhat, Anand Narayanan, Mohsen Fathzadeh, Mario Kahn, Dongyan Zhang, Leigh Goedeke, Arpita Neogi, Rebecca L. Cardone, Richard G. Kibbey, Carlos Fernandez-Hernando, Henry N. Ginsberg, Dhanpat Jain, Gerald I. Shulman, and Arya Mani. Dyrk1b promotes hepatic lipogenesis by bypassing canonical insulin signaling and directly activating mtorc2 in mice. Journal of Clinical Investigation, Feb 2022. URL: https://doi.org/10.1172/jci153724, doi:10.1172/jci153724. This article has 45 citations and is from a highest quality peer-reviewed journal.

19. (keramati2014aformof pages 2-4): Ali R. Keramati, Mohsen Fathzadeh, Gwang-Woong Go, Rajvir Singh, Murim Choi, Saeed Faramarzi, Shrikant Mane, Mohammad Kasaei, Kazem Sarajzadeh-Fard, John Hwa, Kenneth K. Kidd, Mohammad A. Babaee Bigi, Reza Malekzadeh, Adallat Hosseinian, Masoud Babaei, Richard P. Lifton, and Arya Mani. A form of the metabolic syndrome associated with mutations in<i>dyrk1b</i>. New England Journal of Medicine, 370:1909-1919, May 2014. URL: https://doi.org/10.1056/nejmoa1301824, doi:10.1056/nejmoa1301824. This article has 168 citations and is from a highest quality peer-reviewed journal.

20. (folon2024pathogenictotallossoffunction pages 6-10): Lise Folon, Morgane Baron, Victoria Scherrer, Bénédicte Toussaint, Emmanuel Vaillant, Hélène Loiselle, Aurélie Dechaume, Frédérique De Pooter, Raphaël Boutry, Mathilde Boissel, Aboubacar Diallo, Lijiao Ning, Beverley Balkau, Guillaume Charpentier, Sylvia Franc, Michel Marre, Mehdi Derhourhi, Philippe Froguel, and Amélie Bonnefond. Pathogenic, total loss-of-function dyrk1b variants cause monogenic obesity associated with type 2 diabetes. Diabetes care, Jan 2024. URL: https://doi.org/10.2337/dc23-1851, doi:10.2337/dc23-1851. This article has 16 citations and is from a highest quality peer-reviewed journal.

21. (mendozacaamal2021twonovelvariants pages 5-6): Elvia C. Mendoza-Caamal, Francisco Barajas-Olmos, Elaheh Mirzaeicheshmeh, Ian Ilizaliturri-Flores, Carlos A. Aguilar-Salinas, Donaji V. Gómez-Velasco, Isabel Cicerón-Arellano, Adriana Reséndiz-Rodríguez, Angélica Martínez-Hernández, Cecilia Contreras-Cubas, Sergio Islas-Andrade, Carlos Zerrweck, Humberto García-Ortiz, and Lorena Orozco. Two novel variants in dyrk1b causative of aoms3: expanding the clinical spectrum. Orphanet Journal of Rare Diseases, Jun 2021. URL: https://doi.org/10.1186/s13023-021-01924-z, doi:10.1186/s13023-021-01924-z. This article has 15 citations and is from a peer-reviewed journal.

22. (giri2026araremonogenic pages 4-5): Somdatta Giri, Ayan Roy, Atanu Kumar Dutta, Shinjan Patra, and Shaik Mohammad Tahaseen. A rare monogenic metabolic syndrome from a dyrk1b variant: management challenges and insights. AACE Endocrinology and Diabetes, 13:579-585, Jul 2026. URL: https://doi.org/10.1016/j.aed.2026.02.018, doi:10.1016/j.aed.2026.02.018. This article has 0 citations.

23. (folon2024pathogenictotallossoffunctiona pages 4-11): Lise Folon, Morgane Baron, Victoria Scherrer, Bénédicte Toussaint, Emmanuel Vaillant, Hélène Loiselle, Aurélie Dechaume, Frédérique De Pooter, Raphaël Boutry, Mathilde Boissel, Aboubacar Diallo, Lijiao Ning, Beverley Balkau, Guillaume Charpentier, Sylvia Franc, Michel Marre, Mehdi Derhourhi, Philippe Froguel, and Amélie Bonnefond. Pathogenic, total loss-of-function dyrk1b variants cause monogenic obesity associated with type 2 diabetes. Unknown journal, Jan 2024. URL: https://doi.org/10.2337/figshare.24840426, doi:10.2337/figshare.24840426.

24. (bhat2022dyrk1bpromoteshepatic pages 6-8): Neha Bhat, Anand Narayanan, Mohsen Fathzadeh, Mario Kahn, Dongyan Zhang, Leigh Goedeke, Arpita Neogi, Rebecca L. Cardone, Richard G. Kibbey, Carlos Fernandez-Hernando, Henry N. Ginsberg, Dhanpat Jain, Gerald I. Shulman, and Arya Mani. Dyrk1b promotes hepatic lipogenesis by bypassing canonical insulin signaling and directly activating mtorc2 in mice. Journal of Clinical Investigation, Feb 2022. URL: https://doi.org/10.1172/jci153724, doi:10.1172/jci153724. This article has 45 citations and is from a highest quality peer-reviewed journal.

25. (bhat2022dyrk1bpromoteshepatic pages 13-15): Neha Bhat, Anand Narayanan, Mohsen Fathzadeh, Mario Kahn, Dongyan Zhang, Leigh Goedeke, Arpita Neogi, Rebecca L. Cardone, Richard G. Kibbey, Carlos Fernandez-Hernando, Henry N. Ginsberg, Dhanpat Jain, Gerald I. Shulman, and Arya Mani. Dyrk1b promotes hepatic lipogenesis by bypassing canonical insulin signaling and directly activating mtorc2 in mice. Journal of Clinical Investigation, Feb 2022. URL: https://doi.org/10.1172/jci153724, doi:10.1172/jci153724. This article has 45 citations and is from a highest quality peer-reviewed journal.

26. (li2025dyrk1bphosphorylatesfoxo1 pages 1-2): Shanshan Li, Kai Huang, Chu Xu, Hong Zhang, Xiao Wang, Rong Zhang, Yan Lu, Man Mohan, and Cheng Hu. Dyrk1b phosphorylates foxo1 to promote hepatic gluconeogenesis. Nucleic Acids Research, Apr 2025. URL: https://doi.org/10.1093/nar/gkaf319, doi:10.1093/nar/gkaf319. This article has 12 citations and is from a highest quality peer-reviewed journal.

27. (bhat2022dyrk1bpromotesautophagy pages 1-3): Neha Bhat, Anand Narayanan, Mohsen Fathzadeh, Kanan Shah, Mehdi Dianatpour, Maen D. Abou Ziki, and Arya Mani. Dyrk1b promotes autophagy during skeletal muscle differentiation by upregulating 4e-bp1. Feb 2022. URL: https://doi.org/10.1016/j.cellsig.2021.110186, doi:10.1016/j.cellsig.2021.110186. This article has 11 citations and is from a peer-reviewed journal.

28. (giri2026araremonogenic pages 1-2): Somdatta Giri, Ayan Roy, Atanu Kumar Dutta, Shinjan Patra, and Shaik Mohammad Tahaseen. A rare monogenic metabolic syndrome from a dyrk1b variant: management challenges and insights. AACE Endocrinology and Diabetes, 13:579-585, Jul 2026. URL: https://doi.org/10.1016/j.aed.2026.02.018, doi:10.1016/j.aed.2026.02.018. This article has 0 citations.

29. (giri2026araremonogenic pages 5-6): Somdatta Giri, Ayan Roy, Atanu Kumar Dutta, Shinjan Patra, and Shaik Mohammad Tahaseen. A rare monogenic metabolic syndrome from a dyrk1b variant: management challenges and insights. AACE Endocrinology and Diabetes, 13:579-585, Jul 2026. URL: https://doi.org/10.1016/j.aed.2026.02.018, doi:10.1016/j.aed.2026.02.018. This article has 0 citations.

30. (kang2025discoveryofa pages 1-2): Sein Kang, Yoon-Ju Na, Kyoung Jin Choi, Won Hoon Jung, Areum Park, Jeonghui Im, Sung Bum Park, Byumseok Koh, Joo-Youn Lee, Kwang-Lae Hoe, Heung Jae Kim, Sang Joon Shin, Hyuk Lee, and Ki Young Kim. Discovery of a selective dual-specificity tyrosine phosphorylation-regulated kinase 1b inhibitor with anti-adipogenic and anti-diabetic activities. Frontiers in Pharmacology, Jul 2025. URL: https://doi.org/10.3389/fphar.2025.1645033, doi:10.3389/fphar.2025.1645033. This article has 1 citations.

31. (jacinto2023dyrk1bhaploinsufficiencyin pages 1-2): Joana G. P. Jacinto, Marilena Bolcato, Irene M. Häfliger, Anna Oevermann, Arcangelo Gentile, and Cord Drögemüller. Dyrk1b haploinsufficiency in a holstein cattle with epilepsy. Animal genetics, 54:623-627, Aug 2023. URL: https://doi.org/10.1111/age.13348, doi:10.1111/age.13348. This article has 5 citations and is from a domain leading peer-reviewed journal.

32. (jacinto2023dyrk1bhaploinsufficiencyin pages 2-3): Joana G. P. Jacinto, Marilena Bolcato, Irene M. Häfliger, Anna Oevermann, Arcangelo Gentile, and Cord Drögemüller. Dyrk1b haploinsufficiency in a holstein cattle with epilepsy. Animal genetics, 54:623-627, Aug 2023. URL: https://doi.org/10.1111/age.13348, doi:10.1111/age.13348. This article has 5 citations and is from a domain leading peer-reviewed journal.

33. (folon2024pathogenictotallossoffunction pages 1-6): Lise Folon, Morgane Baron, Victoria Scherrer, Bénédicte Toussaint, Emmanuel Vaillant, Hélène Loiselle, Aurélie Dechaume, Frédérique De Pooter, Raphaël Boutry, Mathilde Boissel, Aboubacar Diallo, Lijiao Ning, Beverley Balkau, Guillaume Charpentier, Sylvia Franc, Michel Marre, Mehdi Derhourhi, Philippe Froguel, and Amélie Bonnefond. Pathogenic, total loss-of-function dyrk1b variants cause monogenic obesity associated with type 2 diabetes. Diabetes care, Jan 2024. URL: https://doi.org/10.2337/dc23-1851, doi:10.2337/dc23-1851. This article has 16 citations and is from a highest quality peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Abdominal_Obesity-Metabolic_Syndrome_3-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000015 Figure 1 displays the pedigrees of the three original Iranian families (Family 1, 2, and 3) affected by the DYRK1B R102C mutation. ](Abdominal_Obesity-Metabolic_Syndrome_3-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 16 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.23750/abm.v90i10-s.8766` (3 mentions) - Identifier did not resolve to a record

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

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:615812` (1 mention)
- `OMIM:604556` (1 mention)

1 of 3 terms resolved to a current term; the rest could not be looked up either way.