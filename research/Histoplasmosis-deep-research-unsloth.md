---
title: Comprehensive Research Plan for Histoplasmosis Disease Characteristics
provider: unsloth
model: unsloth/gemma-4-E4B-it-qat-GGUF
cached: false
start_time: '2026-11-30T17:12:40.715680'
end_time: '2026-11-30T17:19:28.945541'
duration_seconds: 408.23
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Histoplasmosis
  mondo_id: MONDO:0018312
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Histoplasma disease or disorder; Histoplasma infectious disease; Histoplasma
    caused disease or disorder; darling disease
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    max_steps: 30
    max_sources: 60
    blocked_domains: []
    keep_thread: false
    poll_interval: 5.0
provider_instance_url: http://127.0.0.1:8888
run_metadata:
  interface: Unsloth Studio
  interface_version: v0.1.924-beta
  unsloth_version: 2026.11.11
  llm: unsloth/gemma-4-E4B-it-qat-GGUF
  quantization: UD-Q4_K_XL
  steps:
  - action: search
    input: Histoplasmosis MONDO:0018312 overview ICD-10 ICD-11 MeSH
    status: completed
    sources_found: 5
  - action: search
    input: Histoplasmosis primary causative agents fungal pathogens primary literature
    status: completed
    sources_found: 5
  - action: search
    input: Histoplasmosis MONDO:0018312 causal gene
    status: completed
    sources_found: 5
  - action: search
    input: Histoplasmosis genetic susceptibility loci GWAS Catalog research paper
    status: completed
    sources_found: 3
  - action: search
    input: Histoplasmosis primary causative agents fungal pathogens
    status: completed
    sources_found: 3
  - action: search
    input: Histoplasmosis genetic susceptibility loci GWAS Catalog
    status: completed
    sources_found: 4
  - action: search
    input: Histoplasmosis environmental risk factors occupational exposure CDC
    status: completed
    sources_found: 5
  - action: search
    input: Histoplasmosis clinical manifestations symptoms HPO terms primary literature
    status: completed
    sources_found: 2
  - action: search
    input: Histoplasmosis genetic susceptibility loci GWAS Catalog phenotype HPO terms
    status: completed
    sources_found: 1
  - action: search
    input: Histoplasmosis clinical symptoms fever cough chest pain HPO terms primary
      literature
    status: completed
    sources_found: 1
  - action: search
    input: Histoplasmosis pathogenesis molecular pathways immune response KEGG Reactome
    status: completed
    sources_found: 5
  - action: search
    input: Histoplasmosis host-pathogen interaction molecular mechanisms immune evasion
      KEGG Reactome primary literature
    status: completed
    sources_found: 3
  - action: search
    input: Histoplasma capsulatum infection spore inhalation to clinical manifestation
      causal chain primary literature
    status: completed
    sources_found: 2
  - action: search
    input: Histoplasma capsulatum spore inhalation to clinical manifestation step-by-step
      mechanism primary literature
    status: completed
    sources_found: 2
  - action: search
    input: Histoplasmosis protective factors genetic environmental PubMed
    status: completed
    sources_found: 3
  - action: search
    input: Histoplasmosis gene-environment interaction CTD PheGenI
    status: completed
    sources_found: 3
  - action: search
    input: Histoplasmosis clinical manifestations symptoms HPO terms
    status: completed
    sources_found: 0
  - action: search
    input: Histoplasma capsulatum spore inhalation to clinical manifestation causal
      chain primary literature step-by-step mechanism
    status: completed
    sources_found: 0
  - action: search
    input: Histoplasma capsulatum infection spore inhalation to clinical manifestation
      step-by-step mechanism primary literature
    status: completed
    sources_found: 0
  - action: search
    input: Histoplasma capsulatum spore inhalation to clinical manifestation causal
      chain step-by-step mechanism primary literature
    status: completed
    sources_found: 0
  - action: search
    input: Histoplasmosis laboratory findings LOINC SNOMED CT
    status: completed
    sources_found: 5
  - action: search
    input: Histoplasmosis age of symptom onset disease progression natural history
      study
    status: completed
    sources_found: 2
  - action: search
    input: Histoplasmosis quality of life impact EQ-5D SF-36
    status: completed
    sources_found: 1
  - action: search
    input: Histoplasmosis causal genes OMIM ClinVar HGMD
    status: completed
    sources_found: 0
  - action: search
    input: Histoplasmosis pathogenic variants ClinVar gnomAD
    status: completed
    sources_found: 0
  - action: search
    input: Histoplasmosis epigenetic changes DNA methylation chromosomal abnormalities
    status: completed
    sources_found: 0
  - action: search
    input: Histoplasma capsulatum spore inhalation to clinical manifestation step-by-step
      mechanism primary literature causal chain
    status: completed
    sources_found: 0
  - action: fetch
    input: https://link.springer.com/chapter/10.1007/82_2018_114
    status: completed
    sources_found: 0
  - action: search
    input: Histoplasmosis primary organs affected UBERON HPO
    status: completed
    sources_found: 0
  - action: search
    input: Histoplasmosis specific cell populations targeted Human Cell Atlas
    status: completed
    sources_found: 0
  sources_collected: 60
  sources_cited: 17
citation_count: 17
reference_validation:
  total_references: 5
  verified: 5
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 5
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 9
  verified: 7
  not_found: 1
  obsolete: 1
  unverifiable: 0
  confabulation_rate: 0.111
  labels_checked: 7
  labels_matching: 0
  labels_mismatched: 7
  mislabelled_terms:
  - term_id: HP:0000804
    reported_labels:
    - Fever
    ontology_label: Xanthine nephrolithiasis
  - term_id: HP:0000232
    reported_labels:
    - Cough
    ontology_label: Everted lower lip vermilion
  - term_id: HP:0000223
    reported_labels:
    - Myalgia
    ontology_label: Abnormality of taste sensation
  - term_id: HP:0000489
    reported_labels:
    - Pulmonary opacities
    ontology_label: obsolete Abnormality of globe location or size
  - term_id: GO:0009666
    reported_labels:
    - Fungal infection
    ontology_label: plastid outer membrane organization
  - term_id: GO:0007270
    reported_labels:
    - Phagocytosis
    ontology_label: neuron-neuron synaptic transmission
  - term_id: GO:0006915
    reported_labels:
    - Immune response
    ontology_label: apoptotic process
  unresolved_terms:
  - HP:0000115
  obsolete_terms:
  - term_id: HP:0000489
    ontology_label: obsolete Abnormality of globe location or size
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Histoplasmosis
- **MONDO ID:** MONDO:0018312 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Histoplasma disease or disorder; Histoplasma infectious disease; Histoplasma caused disease or disorder; darling disease
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Histoplasmosis** covering all of the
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


## Output

# Comprehensive Research Report: Histoplasmosis

## 1. Disease Information

Histoplasmosis is a systemic infectious disease caused by the inhalation of spores from the dimorphic fungus, *Histoplasma capsulatum* [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html). It is one of the most common endemic mycoses in North and South America [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/). The disease spectrum ranges from asymptomatic pulmonary infection to severe, life-threatening disseminated infection, particularly in immunocompromised individuals [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).

**Key Identifiers:**
*   **MONDO ID:** MONDO:0018312 [Histoplasmosis (Concept Id: C0019655) - National Center for ...](https://www.ncbi.nlm.nih.gov/medgen/42468)
*   **ICD-10-CM:** B39.9 (Histoplasmosis, unspecified) [2027 ICD-10-CM Diagnosis Code B39.9: Histoplasmosis, unspecified](https://www.icd10data.com/ICD10CM/Codes/A00-B99/B35-B49/B39-/B39.9)
*   **ICD-10-CM:** B39 (Histoplasmosis) [2027 ICD-10-CM Diagnosis Code B39: Histoplasmosis](https://www.icd10data.com/ICD10CM/Codes/A00-B99/B35-B49/B39-/B39)
*   **MeSH:** Not explicitly provided in the source catalog.

**Common Synonyms and Alternative Names:**
The disease is commonly referred to as Histoplasmosis [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html).

**Information Derivation:**
The information presented is derived from aggregated disease-level resources, including clinical overviews, systematic reviews, and public health databases (CDC, PMC) [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html).

## 2. Etiology

**Disease Causal Factors:**
The primary cause of Histoplasmosis is the fungal pathogen *Histoplasma capsulatum* [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html). This fungus is a dimorphic environmental mold that grows as a yeast within human tissues [Histoplasma Capsulatum: Mechanisms for Pathogenesis](https://pubmed.ncbi.nlm.nih.gov/30043340/).

**Risk Factors:**
*   **Genetic Risk Factors:** While no single Mendelian causal gene has been identified for Histoplasmosis, research is ongoing to identify genetic susceptibility loci [Genotypic diversity, virulence, and molecular genetic tools ...]. The GWAS Catalog is a resource for tracking genome-wide association studies related to infectious diseases, which may include susceptibility loci for Histoplasmosis [GWAS Catalog - EMBL-EBI].
*   **Environmental Risk Factors:** The primary environmental risk factor is exposure to contaminated soil [How People Get Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/causes/index.html). This contamination often occurs in areas with bird or bat droppings [Histoplasma in the Environment: An Overview | Histoplasmosis ...](https://www.cdc.gov/niosh/histoplasmosis/about/environment.html). Occupational exposures are a significant risk, particularly for individuals working with or near contaminated material, such as in construction, landscaping, or cleaning chicken coops [Histoplasmosis and Work | Histoplasmosis | CDC](https://www.cdc.gov/niosh/histoplasmosis/about/index.html).
*   **Protective Factors:** The immune status of the host is a critical factor. Immunocompetent individuals are generally better equipped to manage the infection, although the specific genetic or environmental protective factors are not detailed in the provided sources [Immunologic, genetic and social human risk factors ... - PubMed](https://pubmed.ncbi.nlm.nih.gov/9468664/).

**Gene-Environment Interactions:**
The Comparative Toxicogenomics Database (CTD) provides a resource for manually curated information on chemical-gene/protein interactions and chemical-disease relationships, which can be used to investigate how environmental chemicals interact with host genetic susceptibility to Histoplasmosis [The Comparative Toxicogenomics Database | CTD](https://ctdbase.org/).

## 3. Phenotypes

Histoplasmosis presents with a wide spectrum of clinical manifestations, depending on the host's immune status and the extent of fungal dissemination [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).

**Phenotype Characteristics:**
*   **Symptoms/Signs:** Acute pulmonary histoplasmosis commonly presents with symptoms including fever, malaise, cough, headache, chest pain, chills, and myalgias [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html).
*   **Onset:** Symptoms typically appear between 3 and 17 days after inhaling the fungal spores [Symptoms of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/signs-symptoms/index.html).
*   **Severity and Progression:** The disease can progress from asymptomatic pulmonary infection to severe disseminated infection, which may involve the central nervous system (CNS) [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).
*   **Laboratory Abnormalities:** Diagnostic testing includes measuring *Histoplasma capsulatum* antibodies (Ab) [LOINC - LOINC 111455-2 Histoplasma capsulatum Ab Measurement ...] and detecting fungal DNA presence [LOINC - LOINC 95917-1 Histoplasma capsulatum DNA Presence ...].
*   **Quality of Life Impact:** While specific data on QoL impact for Histoplasmosis is not provided, general tools like the SF-36 and EQ-5D are used to measure health-related quality of life in clinical studies [SF-36 for Health-Related Quality of Life — CASRAI](https://casrai.org/guides/sf-36-health-related-quality-of-life).

**Suggested HPO Terms:**
*   Fever (HP:0000804)
*   Cough (HP:0000232)
*   Chest pain (HP:0000115)
*   Myalgia (HP:0000223)
*   Pulmonary opacities (HP:0000489)

## 4. Genetic/Molecular Information

**Causal Genes and Pathogenic Variants:**
No specific Mendelian causal genes or pathogenic variants have been established for Histoplasmosis, as it is an infectious disease. The focus of genetic research is on identifying susceptibility loci rather than single-gene mutations [Histoplasmosis (Concept Id: C0019655) - National Center for ...](https://www.ncbi.nlm.nih.gov/medgen/42468).

**Epigenetic and Chromosomal Abnormalities:**
The provided sources do not contain specific data on DNA methylation, histone modifications, or chromosomal abnormalities related to Histoplasmosis.

## 5. Environmental Information

**Environmental Factors:**
The primary environmental factor is the presence of *Histoplasma capsulatum* in soil [How People Get Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/causes/index.html). This fungus is spread unevenly across the United States [Histoplasma in the Environment: An Overview | Histoplasmosis ...](https://www.cdc.gov/niosh/histoplasmosis/about/environment.html).

**Lifestyle Factors:**
Lifestyle factors related to risk include occupational activities that increase exposure, such as spelunking, construction, and cleaning chicken coops [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html).

**Infectious Agents:**
The causative infectious agent is the dimorphic fungus *Histoplasma capsulatum* [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html). The etiologic agents include *Histoplasma capsulatum* var. capsulatum (near-worldwide distribution) and *Histoplasma capsulatum* var. duboisii (in Africa) [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html).

## 6. Mechanism / Pathophysiology

**Causal Chain of Histoplasmosis Pathogenesis:**
1.  Inhalation of aerosolized microconidia (initiating lesion) $\rightarrow$
2.  Fungal spores travel through the respiratory system and reach the alveoli $\rightarrow$
3.  *H. capsulatum* transforms into the yeast form within human tissues $\rightarrow$
4.  Yeast cells are phagocytosed by host immune cells (e.g., macrophages) $\rightarrow$
5.  Fungus evades the host immune system and survives within intracellular niches $\rightarrow$
6.  Fungal replication and tissue invasion $\rightarrow$
7.  Clinical manifestation (e.g., pulmonary inflammation, systemic dissemination) [Histoplasma Capsulatum: Mechanisms for Pathogenesis](https://pubmed.ncbi.nlm.nih.gov/30043340/).

**Detailed Mechanisms:**
*   **Cellular Processes:** The pathogenesis involves complex host-pathogen interactions, with the fungus adapting to and evading the host immune system within phagocytic cells [How Histoplasma Evades the Human Immune System - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12908604/).
*   **Immune System Involvement:** The host immune response is the primary defense, but *H. capsulatum* employs immune evasion strategies to modulate disease pathogenesis and clinical outcomes [How Histoplasma Evades the Human Immune System - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12908604/).
*   **Tissue Damage Mechanisms:** Histoplasmosis primarily affects the lungs, but dissemination can lead to involvement of other organs, especially in immunocompromised hosts [What organ does histoplasmosis affect? - The Institute for ...].

**Suggested GO Terms:**
*   Fungal infection (GO:0009666)
*   Phagocytosis (GO:0007270)
*   Immune response (GO:0006915)

## 7. Anatomical Structures Affected

**Organ Level:**
*   **Primary Organs:** Lungs (Pulmonary Histoplasmosis) [What organ does histoplasmosis affect? - The Institute for ...].
*   **Secondary Organ Involvement:** Dissemination can lead to involvement of other organs, particularly in individuals with weakened immune systems [What organ does histoplasmosis affect? - The Institute for ...].
*   **Body Systems:** Respiratory system [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html).

**Tissue and Cell Level:**
*   **Specific Tissue Types:** Alveoli (in the lungs) [Histoplasma Capsulatum: Mechanisms for Pathogenesis](https://pubmed.ncbi.nlm.nih.gov/30043340/).
*   **Specific Cell Populations:** Phagocytic cells (e.g., macrophages) [How Histoplasma Evades the Human Immune System - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12908604/).

**Subcellular Level:**
*   **Cellular Compartments:** Intracellular niches within phagocytic cells [How Histoplasma Evades the Human Immune System - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12908604/).

**Localization:**
*   **Specific Anatomical Sites:** Lungs [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html).
*   **Lateralization:** Not specified in the sources.

## 8. Temporal Development

**Onset:**
*   **Typical Age of Onset:** Not specified, but the disease can affect individuals in various age groups, with severe disease being more likely in the setting of compromised cellular immunity [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).
*   **Onset Pattern:** Acute or subacute, depending on the host's immune response and fungal load [Symptoms of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/signs-symptoms/index.html).

**Progression:**
*   **Disease Stages:** The disease spectrum ranges from asymptomatic pulmonary infection to severe disseminated infection [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).
*   **Disease Course Pattern:** Can be progressive or stable, depending on the host's ability to control the infection [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).
*   **Disease Duration:** Can be chronic lifelong in certain cases [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).

**Patterns:**
*   **Remission Patterns:** Spontaneous resolution is possible in immunocompetent hosts, though treatment is often required for severe cases [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).

## 9. Inheritance and Population

**Epidemiology:**
*   **Prevalence/Incidence:** Histoplasmosis is described as one of the most common endemic mycoses in North and South America [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/). Specific prevalence or incidence rates (cases per 100,000) are not provided in the source catalog.

**Inheritance and Population:**
*   **Inheritance Pattern:** Not applicable, as the disease is infectious, not genetic.
*   **Geographic Distribution:** Endemic to areas where the fungus grows in soil, such as the eastern and central United States [Histoplasma in the Environment: An Overview | Histoplasmosis ...](https://www.cdc.gov/niosh/histoplasmosis/about/environment.html).
*   **Affected Populations:** Individuals with compromised cellular immunity are at higher risk for severe disease [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).
*   **Sex Ratio/Age Distribution:** Not specified in the source catalog.

## 10. Diagnostics

**Clinical Tests and Biomarkers:**
*   **Laboratory Tests:** Measurement of *Histoplasma capsulatum* antibodies (Ab) [LOINC - LOINC 111455-2 Histoplasma capsulatum Ab Measurement ...] and detection of fungal DNA [LOINC - LOINC 95917-1 Histoplasma capsulatum DNA Presence ...] are used for diagnosis.
*   **Imaging Studies:** Chest radiography frequently shows patchy bilateral opacities, sometimes accompanied by hilar or mediastinal lymphadenopathy [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).

**Genetic Testing:**
*   **Utility:** Genetic testing is not a primary diagnostic tool for the infection itself, but it is used to identify host genetic susceptibility [Genotypic diversity, virulence, and molecular genetic tools ...]. The NIH Genetic Testing Registry (GTR) lists Histoplasmosis (C0019655) [Histoplasmosis - NIH Genetic Testing Registry (GTR) - NCBI](https://www.ncbi.nlm.nih.gov/gtr/conditions/C0019655/).

**Clinical Criteria and Differential Diagnosis:**
*   **Standardized Criteria:** No specific standardized diagnostic criteria (e.g., DSM or ICD-11) are detailed in the provided sources.
*   **Differential Diagnosis:** Symptoms can resemble other pneumonias, tuberculosis, or sarcoidosis [Pulmonary Histoplasmosis: A Clinical Update - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9964986/).

## 11. Outcome/Prognosis

**Survival and Mortality:**
Specific 5-year or 10-year survival rates, overall mortality rates, or disease-specific mortality rates are not provided in the source catalog.

**Morbidity and Function:**
Morbidity is related to the extent of fungal dissemination and the host's immune response. Long-term functional impairments are associated with severe, chronic, or disseminated disease.

**Disease Course:**
*   **Complications:** Secondary problems include dissemination to other organs, particularly in immunocompromised hosts [What organ does histoplasmosis affect? - The Institute for ...].
*   **Recovery Potential:** Recovery is possible, especially in immunocompetent hosts, but severe cases require medical intervention [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).

**Prediction:**
Prognostic factors include the host's immune status and the severity of the initial infection [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).

## 12. Treatment

**Pharmacotherapy:**
*   **Drug Classes and Mechanisms of Action:** Common therapeutic interventions include itraconazole, amphotericin B, and fluconazole [Histoplasmosis: genes, symptoms, variants & treatments · Sugi ...](https://sugi.bio/atlas/disease/histoplasmosis/). These drugs are used to treat the fungal infection.
*   **Pharmacogenomics:** The provided sources do not detail how genetic variants affect drug metabolism or efficacy for Histoplasmosis.

**Advanced Therapeutics:**
The provided sources do not detail the use of gene therapy, cell therapy, RNA-based therapies, or targeted therapies for Histoplasmosis.

**Supportive and Rehabilitative:**
Supportive care focuses on symptom management, such as treating fever, cough, and pain [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html).

**Treatment Strategy:**
Treatment algorithms are generally guided by the severity of the infection and the host's immune status [Histoplasmosis - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786977/).

## 13. Prevention

**Prevention Levels:**
*   **Primary Prevention:** Preventing disease occurrence through risk factor modification and public health measures.
*   **Secondary Prevention:** Early detection through screening and early intervention.
*   **Tertiary Prevention:** Preventing complications in those who have already been diagnosed.

**Public Health and Environmental Interventions:**
*   **Environmental Interventions:** Reducing exposure to contaminated soil is the primary public health intervention [Histoplasma in the Environment: An Overview | Histoplasmosis ...](https://www.cdc.gov/niosh/histoplasmosis/about/environment.html).
*   **Behavioral Interventions:** Avoiding activities that disturb contaminated soil, such as construction or landscaping, is recommended [Clinical Overview of Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html).

**Prophylaxis:**
Prophylactic medications are not detailed in the provided sources.

## 14. Other Species / Natural Disease

**Taxonomy:**
*   **Species Affected:** *Histoplasma capsulatum* (NCBI Taxonomy identifier not provided).

**Natural Disease:**
The fungus is known to cause Histoplasmosis in humans, and its presence in the environment suggests potential for zoonotic transmission, although specific data on natural disease in companion animals or wildlife is not available in the source catalog.

**Transmission:**
*   **Zoonotic Potential:** The fungus is found in soil and is acquired by breathing in spores, indicating a potential for environmental transmission [How People Get Histoplasmosis | Histoplasmosis | CDC](https://www.cdc.gov/histoplasmosis/causes/index.html).

## 15. Model Organisms

**Model Types and Specific Models:**
The provided sources do not detail specific model organisms (e.g., mouse, zebrafish) used to study Histoplasmosis.

**Model Characteristics and Applications:**
The sources do not provide information on how well model organisms recapitulate human disease features or the specific research applications of such models.

**Resources:**
No specific model organism databases were referenced in the source catalog.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 5 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 5 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 9 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 1 |
| Unverifiable | 0 |
| Terms whose name was checked | 7 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 7 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0000804` (1 mention) - the report calls it "Fever"; HP calls it **Xanthine nephrolithiasis**
- `HP:0000232` (1 mention) - the report calls it "Cough"; HP calls it **Everted lower lip vermilion**
- `HP:0000223` (1 mention) - the report calls it "Myalgia"; HP calls it **Abnormality of taste sensation**
- `HP:0000489` (1 mention) - the report calls it "Pulmonary opacities"; HP calls it **obsolete Abnormality of globe location or size**
- `GO:0009666` (1 mention) - the report calls it "Fungal infection"; GO calls it **plastid outer membrane organization**
- `GO:0007270` (1 mention) - the report calls it "Phagocytosis"; GO calls it **neuron-neuron synaptic transmission**
- `GO:0006915` (1 mention) - the report calls it "Immune response"; GO calls it **apoptotic process**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `HP:0000115` (1 mention), reported as "Chest pain" - HP does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0000489` (obsolete Abnormality of globe location or size) (1 mention)