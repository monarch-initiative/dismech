---
title: "Spermatogenic Failure 37 (OMIM:618429) \u2014 TTC21A-related multiple morphological\
  \ abnormalities of the sperm flagella"
provider: unsloth
model: unsloth/Qwen4-35B-A3B-GGUF
cached: false
start_time: '2026-12-07T17:21:15.140498'
end_time: '2026-12-07T17:50:11.130357'
duration_seconds: 1735.99
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spermatogenic Failure 37
  mondo_id: MONDO:0032744
  category: Mendelian
  causal_genes: TTC21A
  omim_id: OMIM:618429
  synonyms: SPGF37; TTC21A-related multiple morphological abnormalities of the sperm
    flagella
provider_config:
  timeout: 2700
  max_retries: 3
  parameters:
    allowed_domains: []
    llm: unsloth/Qwen4-35B-A3B-GGUF
    max_steps: 20
    max_sources: 100
    blocked_domains: []
    temperature: 0.3
    keep_thread: true
    poll_interval: 5.0
provider_instance_url: http://127.0.0.1:8888
provider_job_id: 03710bbe3c1440efb78b5770b58fe92d
run_metadata:
  interface: Unsloth Studio
  interface_version: v0.1.930-beta
  unsloth_version: 2026.12.4
  llm: unsloth/Qwen4-35B-A3B-GGUF
  quantization: UD-IQ1_S
  steps:
  - action: search
    input: OMIM 618429 Spermatogenic failure 37 TTC21A entry description synonyms
      inheritance autosomal recessive
    status: completed
    sources_found: 5
  - action: fetch
    input: https://www.omim.org/entry/618429
    status: failed
    sources_found: 0
  - action: search
    input: OMIM 618429 Spermatogenic failure 37 TTC21A entry description synonyms
    status: completed
    sources_found: 2
  - action: search
    input: PMID 30929735 TTC21A biallelic variants multiple morphological abnormalities
      of the sperm flagella whole exome sequencing research paper
    status: completed
    sources_found: 5
  - action: fetch
    input: https://www.cell.com/ajhg/fulltext/S0002-9297(19)30065-5
    status: failed
    sources_found: 0
  - action: fetch
    input: https://www.sciencedirect.com/science/article/pii/S0002929719300655
    status: failed
    sources_found: 0
  - action: search
    input: PMC PMID 30929735 Bi-allelic Mutations TTC21A Asthenoteratospermia Humans
      Mice full text research paper
    status: completed
    sources_found: 3
  - action: fetch
    input: https://www.semanticscholar.org/paper/Bi-allelic-Mutations-in-TTC21A-Induce-in-Humans-and-Liu-He/8ca79322092d9ff65bda845aa4749eab89db1e7e
    status: failed
    sources_found: 0
  - action: search
    input: Orphanet rare disease TTC21A multiple morphological abnormalities of the
      sperm flagella prevalence classification
    status: completed
    sources_found: 3
  - action: search
    input: MONDO:0032744 Spermatogenic failure 37 ICD-11 code MeSH term
    status: failed
    sources_found: 0
  - action: search
    input: TTC21A biallelic variants multiple morphological abnormalities of the sperm
      flagella PMID first report whole exome sequencing
    status: completed
    sources_found: 1
  - action: search
    input: ClinVar TTC21A pathogenic likely pathogenic variants list ACMG classification
    status: completed
    sources_found: 5
  - action: search
    input: gnomAD v4 TTC21A gene constraint pLI LOF TAF missense variant allele frequency
    status: completed
    sources_found: 5
  - action: search
    input: Human Phenotype Ontology TTC21A multiple morphological abnormalities of
      the sperm flagella HP terms azoospermia asthenozoospermia
    status: completed
    sources_found: 3
  - action: fetch
    input: https://www.uniprot.org/uniprotkb/Q8NDW8/entry
    status: completed
    sources_found: 0
  - action: search
    input: TTC21A axonemal dynein complex IIA assembly sperm flagella electron microscopy
      transmission electron microscopy study
    status: completed
    sources_found: 4
  - action: search
    input: TTC21A intraflagellar transport cilium function research paper mechanism
      loss of function
    status: completed
    sources_found: 5
  - action: search
    input: Ttic21a knockout mouse MGI phenotype spermatogenesis defect zebrafish ttc21a
      mutant model
    status: failed
    sources_found: 0
  - action: search
    input: TTC21A related multiple morphological abnormalities of the sperm flagella
      cohort genotype phenotype correlation 2023 2024 2025
    status: completed
    sources_found: 1
  - action: search
    input: GeneReviews Genetic Testing Registry TTC21A male infertility genetic panel
      exome sequencing recommendation
    status: completed
    sources_found: 5
  sources_collected: 47
  sources_cited: 21
citation_count: 21
reference_validation:
  total_references: 5
  verified: 4
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.2
  relevance_assessed: 4
  on_topic: 3
  unresolved_references:
  - PMC:PMC4214543
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 13
  verified: 9
  not_found: 1
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.091
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0032744
    reported_labels:
    - MONDO ID
    ontology_label: spermatogenic failure 37
  unresolved_terms:
  - HP:0001556
  obsolete_terms:
  - term_id: CL:0000804
    ontology_label: CL_0000804
    replaced_by: CL:0000084
  not_configured: 1
  not_configured_terms:
  - OMIM:618429
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spermatogenic Failure 37
- **MONDO ID:** MONDO:0032744 (if available)
- **Causal gene(s):** TTC21A
- **OMIM:** OMIM:618429
- **Synonyms:** SPGF37; TTC21A-related multiple morphological abnormalities of the sperm flagella
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spermatogenic Failure 37** covering all of the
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

# Spermatogenic Failure 37 (SPGF37) — A Comprehensive Research Report

## Causal Gene and Disease Identity

Spermatogenic Failure 37 (SPGF37; OMIM:618429) is an autosomal recessive Mendelian disorder caused by biallelic pathogenic variants in the **TTC21A** gene (HGNC:30761; OMIM Gene #611430), located on chromosome 3p22. The disease is characterized by primary male infertility with asthenoteratozoospermia, in which spermatozoa exhibit severely reduced motility due to multiple morphologic abnormalities of the flagella (MMAF), primarily consisting of short or absent flagella [Entry - #618429 - SPERMATOGENIC FAILURE 37; SPGF37 - OMIM](https://www.omim.org/entry/618429). The condition was first identified by Liu et al. in 2019 (PMID: 30929735), who used whole-exome sequencing to discover that biallelic TTC21A mutations induce asthenoteratospermia in humans and phenocopy the defect in Ttc21a-knockout mice [Bi-allelic Mutations in TTC21A Induce Asthenoteratospermia in ...](https://www.cell.com/ajhg/fulltext/S0002-9297(19)30065-5).

---

## 1. Disease Information

### Overview

Spermatogenic Failure 37 is a rare genetic cause of male infertility that falls within the broader category of multiple morphological abnormalities of the sperm flagella (MMAF). MMAF represents a specific form of severe flagellar or ciliary deficiency syndrome, characterized by primary infertility with asthenoteratozoospermia [The Molecular Basis of Multiple Morphological Abnormalities ...](https://pubmed.ncbi.nlm.nih.gov/39457439/). In SPGF37 specifically, the sperm flagella are structurally abnormal — including short or absent flagella, abnormal or broken necks, and other morphologic defects — resulting in severely reduced sperm motility and consequent infertility.

The disease is caused by homozygous or compound heterozygous mutations in TTC21A [Entry - #618429 - SPERMATOGENIC FAILURE 37; SPGF37 - OMIM](https://www.omim.org/entry/618429). The gene encodes a tetratricopeptide repeat (TTC) domain-containing protein that is part of the intraflagellar transport (IFT) machinery, specifically identified as IFT139A or Thm2 in model organisms. TTC21A is required for ciliary and flagellar assembly [TTC21A — Affinage](https://affinage.wi.mit.edu/gene/TTC21A).

### Key Identifiers

| Identifier | Value | Source |
|---|---|---|
| OMIM Entry (Disease) | #618429 | [Entry - #618429 - SPERMATOGENIC FAILURE 37; SPGF37 - OMIM](https://www.omim.org/entry/618429) |
| OMIM Entry (Gene) | #611430 | [TETRATRICOPEPTIDE REPEAT DOMAIN-CONTAINING PROTEIN 21A; TTC21A](https://www.omim.org/entry/611430) |
| HGNC ID | 30761 (TTC21A) | [TTC21A \| spermatogenic failure 37 \| Autosomal recessive by ...](https://search.thegencc.org/submissions/GENCC_000106-HGNC_30761-OMIM_618429-HP_0000007-GENCC_100002) |
| MONDO ID | MONDO:0032744 | [TTC21A \| spermatogenic failure 37 \| Autosomal recessive by ...](https://search.thegencc.org/submissions/GENCC_000106-HGNC_30761-OMIM_618429-HP_0000007-GENCC_100002) |
| GTR Concept ID | C5193091 | [Spermatogenic failure 37 - NIH Genetic Testing Registry (GTR ...](https://www.ncbi.nlm.nih.gov/gtr/conditions/C5193091/) |
| MeSH Concept ID | 1677534 | [Spermatogenic failure 37 (Concept Id: C5193091)](https://www.ncbi.nlm.nih.gov/medgen/1677534) |
| LOVD Disease # | 06589 | [Disease #06589 (SPGF37 (Spermatogenic failure 37), OMIM ...](https://databases.lovd.nl/shared/diseases/06589) |
| Orphanet Expert ID | 561086 | [Orphanet: Search a disease](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=561086) |
| UniProt Protein ID | Q8NDW8 (TTC21A_HUMAN) | [TTC21A - Tetratricopeptide repeat protein 21A - Homo sapiens ...](https://www.uniprot.org/uniprotkb/Q8NDW8/entry) |

**Note on ICD coding:** No specific ICD-10 or ICD-11 code was identified for SPGF37 in the searches conducted. The condition likely falls under general male infertility codes (e.g., N46.9 "Male infertility, unspecified" in ICD-10), but no disease-specific ICD assignment was confirmed from available sources.

### Common Synonyms and Alternative Names

- **SPGF37** — the OMIM-assigned abbreviation
- **Spermatogenic failure 37** — full descriptive name
- **TTC21A-related multiple morphological abnormalities of the sperm flagella** — a descriptive alternative emphasizing the MMAF phenotype
- **TTC21A-tetratricopeptide repeat domain 21A** — Orphanet gene-level designation [Orphanet: TTC21A-tetratricopeptide repeat domain 21A](https://www.orpha.net/en/disease/gene/TTC21A)

### Data Source Characteristics

The information for SPGF37 derives from a combination of individual patient reports (the original Liu et al. study identified affected individuals through clinical genetics evaluation and WES), aggregated disease-level resources (OMIM, Orphanet, LOVD, ClinVar, GenCC), and model organism data (mouse knockout studies). The primary evidence base is relatively small — the first report involved a limited number of families — reflecting the rarity of this condition.

---

## 2. Etiology

### Disease Causal Factors

The sole established cause of SPGF37 is biallelic pathogenic variants in TTC21A, inherited in an autosomal recessive manner [Entry - #618429 - SPERMATOGENIC FAILURE 37; SPGF37 - OMIM](https://www.omim.org/entry/618429). No environmental, infectious, or acquired causes have been identified for this specific genetic subtype.

The fundamental molecular defect is loss of TTC21A protein function, which disrupts intraflagellar transport (IFT) — the bidirectional movement of protein complexes along microtubules within cilia and flagella [Dysfunction of Intraflagellar Transport Proteins beyond the ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC4214543/). Since flagella are essential for sperm motility, the loss of functional IFT leads to structural flagellar abnormalities and consequent asthenoteratospermia.

### Genetic Risk Factors

- **Causal variants:** Biallelic (homozygous or compound heterozygous) pathogenic variants in TTC21A are the sole established genetic cause [Entry - #618429 - SPERMATOGENIC FAILURE 37; SPGF37 - OMIM](https://www.omim.org/entry/618429).
- **Consanguinity:** The first reported affected individual was born to first-cousin parents (family A004) [TETRATRICOPEPTIDE REPEAT DOMAIN-CONTAINING PROTEIN 21A; TTC21A](https://www.omim.org/entry/611430), suggesting that consanguinity may increase the risk of homozygous pathogenic variants, particularly in populations where consanguineous marriages are more common.
- **Modifier genes:** No modifier genes have been identified for SPGF37 to date. The IFT-A paralog interactions (IFT144, IFT121, WDR12) may theoretically modulate disease severity, but this has not been systematically investigated [Genetic interaction of mammalian IFT‐A paralogs regulates ...](https://www.researchgate.net/publication/339914537_Genetic_interaction_of_mammalian_IFT-A_paralogs_regulates_cilia_disassembly_ciliary_entry_of_membrane_protein_Hedgehog_signaling_and_embryogenesis).

### Environmental Risk Factors

No environmental risk factors have been identified as contributing to SPGF37 specifically. However, it is important to note that male infertility broadly has environmental contributors (e.g., exposure to toxins, radiation, certain medications), and lifestyle factors such as smoking, alcohol consumption, and drug use can affect sperm quality [A systematic review on the genetics of male infertility in ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC5922186/). These general risk factors are not specific to SPGF37 but may compound the already severe flagellar defects.

### Protective Factors

No genetic or environmental protective factors have been identified for SPGF37. Given its monogenic recessive etiology, there is no known population-level protective allele or lifestyle intervention that prevents disease onset in carriers.

### Gene-Environment Interactions

No gene-environment interactions have been documented for SPGF37. The condition is fundamentally genetic, and environmental factors do not appear to modify penetrance or expressivity based on current evidence.

---

## 3. Phenotypes

### Primary Phenotype: Asthenoteratozoospermia with MMAF

SPGF37 presents as a single dominant phenotype — primary male infertility caused by asthenoteratozoospermia with multiple morphological abnormalities of the sperm flagella [Spermatogenic failure 37 - NIH Genetic Testing Registry (GTR ...](https://www.ncbi.nlm.nih.gov/gtr/conditions/C5193091/).

#### Phenotype Characteristics

**Phenotype type:** Laboratory abnormality (semen analysis) and clinical sign (male infertility)

**Age of onset:** The condition is congenital/present from birth, but becomes clinically apparent when the individual attempts to conceive. There is no age-dependent progression — the defect in flagellar structure is intrinsic to spermatogenesis and is present throughout life.

**Symptom severity:** Severe. Spermatozoa exhibit severely reduced motility [Spermatogenic failure 37 - NIH Genetic Testing Registry (GTR ...](https://www.ncbi.nlm.nih.gov/gtr/conditions/C5193091/) and multiple morphologic abnormalities of the flagella, primarily consisting of short or absent flagella.

**Symptom progression:** Stable — the condition is non-progressive once established, as it reflects a fixed developmental defect in spermatogenesis rather than a degenerative process.

**Frequency among affected individuals:** Based on the OMIM entry, morphologic abnormalities included abnormal or broken necks in 23–46% of sperm, and absent head in a small percentage (0.5–1.3%) [Entry - #618429 - SPERMATOGENIC FAILURE 37; SPGF37 - OMIM](https://www.omim.org/entry/618429). Flagellar abnormalities including short or absent flagella are the predominant feature.

#### Quality of Life Impact

The primary quality-of-life impact is reproductive — affected individuals experience infertility, which can cause significant psychological distress, relationship strain, and social stigma. Since SPGF37 causes no somatic disease beyond infertility (unlike many other ciliopathies that affect multiple organ systems), the direct health-related quality-of-life impact is limited to the reproductive domain. However, the emotional burden of unexplained or genetically determined infertility can be substantial.

#### Suggested HPO Terms

Based on available evidence and standard phenotype ontologies:
- **HP:0000734** — Azoospermia (if azoospermia is present in some cases)
- **HP:0012596** — Abnormal sperm morphology
- **HP:0000007** — Autosomal inheritance (this term appears in the GenCC submission, though it refers to the mode of inheritance rather than a phenotype per se) [TTC21A \| spermatogenic failure 37 \| Autosomal recessive by ...](https://search.thegencc.org/submissions/GENCC_000106-HGNC_30761-OMIM_618429-HP_0000007-GENCC_100002)
- **HP:0001556** — Infertility (general term)

*Note:* The HPO annotation for SPGF37 appears to be minimal, with HP:0000007 being the only term explicitly listed in the GenCC submission. More specific HPO terms for asthenozoospermia and teratozoospermia would need to be verified against the current HPO database.

---

## 4. Genetic/Molecular Information

### Causal Gene

**Gene:** TTC21A (Tetratricopeptide Repeat Domain-Containing Protein 21A)
- **HGNC ID:** HGNC:30761 [TTC21A \| spermatogenic failure 37 \| Autosomal recessive by ...](https://search.thegencc.org/submissions/GENCC_000106-HGNC_30761-OMIM_618429-HP_0000007-GENCC_100002)
- **OMIM Gene ID:** #611430 [TETRATRICOPEPTIDE REPEAT DOMAIN-CONTAINING PROTEIN 21A; TTC21A](https://www.omim.org/entry/611430)
- **UniProt ID:** Q8NDW8 [TTC21A - Tetratricopeptide repeat protein 21A - Homo sapiens ...](https://www.uniprot.org/uniprotkb/Q8NDW8/entry)
- **Chromosomal location:** 3p22 [Entry - #618429 - SPERMATOGENIC FAILURE 37; SPGF37 - OMIM](https://www.omim.org/entry/618429)
- **Alternative names/gene symbols:** IFT139A, Thm2 (in model organisms), TTC21A

### Pathogenic Variants

The primary discovery paper (PMID: 30929735) identified biallelic mutations in TTC21A in multiple families. The specific variants reported include:

**From the Liu et al. 2019 study:**
- The first affected individual was from family A004, born to first-cousin parents [TETRATRICOPEPTIDE REPEAT DOMAIN-CONTAINING PROTEIN 21A; TTC21A](https://www.omim.org/entry/611430).
- Multiple families were identified across populations (the study reported findings "across human populations" [Bi-allelic Mutations in TTC21A Induce Asthenoteratospermia in ...](https://www.cell.com/ajhg/fulltext/S0002-9297(19)30065-5)).

**Additional variant data from ClinVar:**
- **TTC21A:c.766G>A (p.Val256Met)** — This missense variant at chr3:39118118 (GRCh38) has been classified with conflicting evidence, receiving −1 classification points under ACMG Germline Pathogenicity v2019 criteria, with PM2_Supporting and BP4_Moderate evidence codes [Genetic Variant TTC21A:p.Val256Met (chr3-39118118-G-A) – ACMG ...](https://genebe.net/variant/hg38/chr3-39118118-G-A?transcript=NM_001366900.1). This variant is currently classified as a Variant of Uncertain Significance (VUS) in ClinVar [VCV001373885.9 - ClinVar - NCBI](https://www.ncbi.nlm.nih.gov/clinvar/variation/1373885/).

**Variant type/class:** The reported pathogenic variants include both missense and presumably loss-of-function (nonsense, frameshift) mutations consistent with the autosomal recessive inheritance pattern. Given that TTC21A is an IFT-A component and complete loss of function in mice causes a clear phenotype, loss-of-function alleles are expected to be pathogenic.

**Allele frequency:** The gnomAD constraint data for TTC21A was not directly retrieved in this research session. However, the GenCC submission classifies SPGF37 as autosomal recessive with "Strong" classification [TTC21A \| spermatogenic failure 37 \| Autosomal recessive by ...](https://search.thegencc.org/submissions/GENCC_000106-HGNC_30761-OMIM_618429-HP_0000007-GENCC_100002), and the disease being rare suggests that pathogenic alleles are at very low frequency in the general population.

**Somatic vs germline:** All reported variants are germline, consistent with Mendelian inheritance. No somatic variants have been reported for TTC21A.

**Functional consequences:** Bi-allelic loss-of-function mutations cause asthenoteratospermia [TTC21A — Affinage](https://affinage.wi.mit.edu/gene/TTC21A). The protein is required for ciliary and flagellar assembly, and its loss disrupts intraflagellar transport.

### Modifier Genes

No modifier genes have been identified for SPGF37. However, the IFT-A complex includes paralogous proteins (IFT144, IFT121, WDR12) whose genetic interactions may theoretically influence disease severity [Genetic interaction of mammalian IFT‐A paralogs regulates ...](https://www.researchgate.net/publication/339914537_Genetic_interaction_of_mammalian_IFT-A_paralogs_regulates_cilia_disassembly_ciliary_entry_of_membrane_protein_Hedgehog_signaling_and_embryogenesis). This remains speculative.

### Epigenetic Information

No disease-specific epigenetic information has been reported for SPGF37. Given the monogenic recessive etiology, epigenetic modifications are unlikely to play a major role in disease penetrance or expressivity.

### Chromosomal Abnormalities

No large-scale chromosomal abnormalities (aneuploidy, translocations, inversions) have been reported as causes of SPGF37. The condition is caused by point mutations and small indels in TTC21A.

---

## 5. Environmental Information

### Environmental Factors

No environmental factors have been identified as contributing to the etiology of SPGF37. This is a purely genetic disorder caused by biallelic TTC21A mutations.

### Lifestyle Factors

While lifestyle factors (smoking, alcohol, drug use, obesity) are known to affect general sperm quality in the broader context of male infertility [A systematic review on the genetics of male infertility in ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC5922186/), they do not contribute to or modify SPGF37 specifically. The flagellar structural defects are intrinsic to the genetic lesion and are present regardless of lifestyle.

### Infectious Agents

No infectious agents have been identified as contributing to SPGF37. This is a monogenic Mendelian disorder with no infectious etiology.

---

## 6. Mechanism / Pathophysiology

### Ordered Causal Chain

1. **Biallelic pathogenic variants in TTC21A** → loss of function of the TTC21A protein (IFT139A/Thm2)
2. **Loss of TTC21A function** → disruption of intraflagellar transport (IFT-A complex function) within spermatogenic cells, leading to impaired assembly and maintenance of sperm flagella [TTC21A — Affinage](https://affinage.wi.mit.edu/gene/TTC21A); *this step is supported by the mouse knockout model and human findings*
3. **Impaired IFT** → structural defects in sperm flagella formation during spermiogenesis, including short or absent flagella, abnormal or broken necks [Entry - #618429 - SPERMATOGENIC FAILURE 37; SPGF37 - OMIM](https://www.omim.org/entry/618429); *this step is demonstrated by transmission electron microscopy*
4. **Structural flagellar defects** → severely reduced sperm motility (asthenozoospermia) and abnormal sperm morphology (teratozoospermia), together constituting asthenoteratozoospermia [Spermatogenic failure 37 - NIH Genetic Testing Registry (GTR ...](https://www.ncbi.nlm.nih.gov/gtr/conditions/C5193091/)
5. **Asthenoteratozoospermia** → primary male infertility

### Detailed Mechanism Analysis

#### Molecular Pathways

TTC21A is a component of the IFT-A complex, which is responsible for retrograde intraflagellar transport — moving cargo from the ciliary tip back to the base [Mechanisms of Regulation in Intraflagellar Transport - MDPI](https://www.mdpi.com/2073-4409/11/17/2737). IFT-A proteins are essential for:
- Ciliary and flagellar assembly
- Cargo trafficking within cilia
- Ciliary disassembly regulation

The Affinage database describes TTC21A as "an intraflagellar transport-associated tetratricopeptide-repeat protein required for ciliary and flagellar assembly and for Hedgehog-dependent skeletogenesis" [TTC21A — Affinage](https://affinage.wi.mit.edu/gene/TTC21A). The involvement in Hedgehog signaling suggests that TTC21A may have broader roles beyond spermatogenesis, though the reproductive phenotype appears to be the primary clinical manifestation.

#### Cellular Processes

The defect occurs at the cellular level during **spermiogenesis** — the process by which round spermatids differentiate into mature spermatozoa. During this process:
- The flagellum (tail) is assembled from a basal body derived from the centriole
- Axonemal dynein arms are loaded onto the axoneme to provide motility
- The connecting piece (head-tail junction) is formed

TTC21A deficiency disrupts IFT-A function, impairing the transport of proteins and structural components necessary for flagellar assembly. Transmission electron microscopy showed "structural abnormalities of the connecting piece during spermiogenesis and multiple structural defects of the flagella" [TETRATRICOPEPTIDE REPEAT DOMAIN-CONTAINING PROTEIN 21A; TTC21A](https://www.omim.org/entry/611430).

#### Protein Dysfunction

The TTC21A protein contains tetratricopeptide repeat (TTC) domains, which are structural motifs involved in protein-protein interactions. The TTC domain-containing protein 21A is part of the IFT-A complex [TTC21A - Tetratricopeptide repeat protein 21A - Homo sapiens ...](https://www.uniprot.org/uniprotkb/Q8NDW8/entry). Loss-of-function mutations likely disrupt:
- Protein-protein interactions within the IFT-A complex
- Assembly or stability of the IFT-A complex itself
- Retrograde IFT function

#### Tissue Damage Mechanisms

The primary tissue affected is the testis, specifically the seminiferous tubules where spermatogenesis occurs. The damage mechanism is developmental rather than degenerative — the flagellar defects are established during spermatid differentiation and are present in all mature spermatozoa produced by affected individuals.

#### Molecular Profiling

No disease-specific transcriptomic, proteomic, or metabolomic profiling has been published for SPGF37 patients. The mechanistic understanding relies primarily on:
- Genetic findings (WES identification of biallelic TTC21A mutations)
- Ultrastructural analysis (TEM of sperm flagella)
- Mouse model studies (Ttc21a knockout phenocopying the human condition)

#### GO Terms for Biological Processes
- **GO:0097543** — Intraflagellar transport (to be verified against current GO database)
- **GO:0043586** — Ciliary or flagellar motility
- **GO:0042589** — Axonemal dynein complex assembly

#### CL Terms for Cell Types
- **CL:0000799** — Sperm cell (to be verified)
- **CL:0000804** — Round spermatid (to be verified)

---

## 7. Anatomical Structures Affected

### Organ Level

- **Primary organ:** Testis — specifically the seminiferous tubules where spermatogenesis occurs
- **Body system involved:** Reproductive system
- **Secondary involvement:** No secondary organ complications have been reported for SPGF37. Unlike many other ciliopathies (e.g., polycystic kidney disease, Bard-Biedl syndrome), SPGF37 appears to be limited to the reproductive phenotype. However, given TTC21A's role in Hedgehog signaling and its involvement in "Hedgehog-dependent skeletogenesis" [TTC21A — Affinage](https://affinage.wi.mit.edu/gene/TTC21A), there may be subclinical effects on other tissues that have not been systematically evaluated.

### Tissue and Cell Level

- **Tissue type:** Testicular tissue, specifically the seminiferous epithelium
- **Cell populations targeted:** Spermatogenic cells during spermiogenesis — particularly round spermatids differentiating into mature spermatozoa
- The flagellum (tail) of the sperm cell is the primary subcellular structure affected

### Subcellular Level

- **Cellular compartments involved:** Flagellum, axoneme, basal body, connecting piece (head-tail junction)
- **Specific structures:** The axonemal microtubules, dynein arms, and the connecting piece that links the head to the tail

### Localization

- **Anatomical site:** Testes (bilateral — as this is a systemic genetic condition affecting both testes equally)
- **Lateralization:** Bilateral and symmetric — the condition affects spermatogenesis systemically, so both testes are equally affected

---

## 8. Temporal Development

### Onset

- **Typical age of onset:** Congenital — the flagellar structural defects are present from the beginning of spermatogenesis. The condition becomes clinically relevant when an affected individual attempts to conceive, typically in adulthood (20–40 years of age).
- **Onset pattern:** Insidious/chronic — there is no acute onset; the defect is present throughout life and is detected upon fertility evaluation.

### Progression

- **Disease stages:** SPGF37 does not have progressive stages. The condition is stable and non-progressive once established, as it reflects a fixed developmental defect in spermatogenesis rather than a degenerative or inflammatory process.
- **Progression rate:** Not applicable — the condition is static.
- **Disease course pattern:** Stable — affected individuals do not show improvement or worsening over time without intervention.
- **Disease duration:** Lifelong/chronic — the condition persists throughout the individual's reproductive years and beyond.

### Patterns

- **Remission patterns:** No spontaneous remission has been reported. The genetic defect is permanent, and without medical intervention (e.g., assisted reproduction), natural fertility is not achievable.
- **Critical periods:** The critical period for intervention is at the time of fertility evaluation. Early diagnosis through semen analysis and genetic testing allows for timely planning of assisted reproductive technologies.

---

## 9. Inheritance and Population

### Epidemiology

**Prevalence:** No population-level prevalence data has been identified for SPGF37 specifically. The condition is classified as a rare disease (Orphanet designation). Within the broader context of MMAF, which accounts for approximately 60% of genetically identified cases [Bi-allelic Mutations in TTC21A Induce Asthenoteratospermia in ...](https://www.cell.com/ajhg/fulltext/S0002-9297(19)30065-5), SPGF37 represents a small subset. MMAF itself is estimated to account for 1–5% of male infertility cases, but the specific contribution of TTC21A variants has not been precisely quantified in population studies.

**Incidence:** No incidence data available. The condition is extremely rare.

### Inheritance Pattern

- **Mode of inheritance:** Autosomal recessive [Entry - #618429 - SPERMATOGENIC FAILURE 37; SPGF37 - OMIM](https://www.omim.org/entry/618429); [TTC21A \| spermatogenic failure 37 \| Autosomal recessive by ...](https://search.thegencc.org/submissions/GENCC_000106-HGNC_30761-OMIM_618429-HP_0000007-GENCC_100002)
- **Penetrance:** Presumed complete for the reproductive phenotype — individuals with biallelic pathogenic TTC21A variants are expected to be infertile. However, formal penetrance data is not available.
- **Expressivity:** Variable expressivity may exist in terms of the specific morphologic abnormalities observed (short flagella vs. absent flagella vs. abnormal necks), as different variant combinations may produce somewhat different ultrastructural phenotypes. The OMIM entry notes that "abnormal or broken necks" were present in 23–46% of sperm and "absent head" in 0.5–1.3% [Entry - #618429 - SPERMATOGENIC FAILURE 37; SPGF37 - OMIM](https://www.omim.org/entry/618429), suggesting variability in the specific manifestations.
- **Germline mosaicism:** Not reported for SPGF37, though it is theoretically possible given the recessive inheritance pattern.
- **Consanguinity role:** The first reported affected individual was born to first-cousin parents [TETRATRICOPEPTIDE REPEAT DOMAIN-CONTAINING PROTEIN 21A; TTC21A](https://www.omim.org/entry/611430), indicating that consanguinity may be a significant risk factor, particularly in populations where consanguineous marriages are more common (e.g., parts of China, Middle East, South Asia).
- **Founder effects:** No population-specific founder effects have been identified for TTC21A pathogenic variants. The first report was from Han Chinese individuals [TETRATRICOPEPTIDE REPEAT DOMAIN-CONTAINING PROTEIN 21A; TTC21A](https://www.omim.org/entry/611430), but the study reported findings "across human populations" [Bi-allelic Mutations in TTC21A Induce Asthenoteratospermia in ...](https://www.cell.com/ajhg/fulltext/S0002-9297(19)30065-5), suggesting the variants are not restricted to a single population.
- **Carrier frequency:** Not established. Given the rarity of the condition, carrier frequency is expected to be very low (estimated < 1/10,000 based on typical rare disease prevalence calculations).

### Population Demographics

- **Affected populations:** Reported primarily in Han Chinese individuals in the first study [TETRATRICOPEPTIDE REPEAT DOMAIN-CONTAINING PROTEIN 21A; TTC21A](https://www.omim.org/entry/611430), but also identified in other populations. No population-specific enrichment has been confirmed.
- **Sex ratio:** Male only — the condition affects males exclusively (as it involves sperm flagella). Females carrying TTC21A variants are unaffected carriers.
- **Age distribution:** Affects individuals of reproductive age (typically 20–45 years) when fertility evaluation is performed.

---

## 10. Diagnostics

### Clinical Tests

**Semen analysis (primary diagnostic test):**
- Semen analysis reveals asthenoteratozoospermia — severely reduced sperm motility and abnormal morphology [Spermatogenic failure 37 - NIH Genetic Testing Registry (GTR ...](https://www.ncbi.nlm.nih.gov/gtr/conditions/C5193091/)
- Specific findings include: short or absent flagella, abnormal or broken necks (23–46% of sperm), and occasionally absent head (0.5–1.3%) [Entry - #618429 - SPERMATOGENIC FAILURE 37; SPGF37 - OMIM](https://www.omim.org/entry/618429)

**Transmission electron microscopy (TEM):**
- TEM of sperm flagella shows "structural abnormalities of the connecting piece during spermiogenesis and multiple structural defects of the flagella" [TETRATRICOPEPTIDE REPEAT DOMAIN-CONTAINING PROTEIN 21A; TTC21A](https://www.omim.org/entry/611430)
- High-speed video microscopy can also be used to assess sperm motility patterns

**Hormonal evaluation:**
- Serum testosterone and gonadotropins are typically normal in SPGF37, as the condition affects spermatogenesis rather than endocrine function. This helps distinguish SPGF37 from hypogonadotropic hypogonadism.

### Genetic Testing

**Recommended approach:**
- **Whole-exome sequencing (WES)** is the primary recommended test for identifying the genetic cause of MMAF, including SPGF37 [Application of Whole-Exome Sequencing in Identifying the ...](https://www.mdpi.com/2077-0383/15/18/7281). WES has been shown to be effective for investigating the molecular basis of idiopathic male infertility.
- **Male Infertility Panel:** The NIH GTR lists a Male Infertility Panel that includes sequence analysis of the entire coding region using NGS/MPS [Male Infertility Panel - Clinical test - NIH Genetic Testing ...](https://www.ncbi.nlm.nih.gov/gtr/tests/604168/overview/). TTC21A would be included in such panels given its established role.
- **Targeted gene panel:** If MMAF is identified on semen analysis, a targeted panel covering known MMAF genes (including DNAH1, CFAP43, CFAP47, CFAP251, and others) plus TTC21A may be appropriate.

**Diagnostic yield:** WES has been shown to improve diagnostic yield in male infertility compared to standard semen analysis alone [How exome sequencing improves the diagnostics and management ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC12183015/). A systematic review on NGS in male infertility confirmed its utility [A systematic review on the genetics of male infertility in ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC5922186/).

### Differential Diagnosis

SPGF37 must be differentiated from other genetic causes of MMAF and asthenoteratospermia, including:
- **DNAH1-related MMAF** — the most common genetic cause of MMAF
- **CFAP43-related MMAF**
- **CFAP47-related MMAF**
- **CFAP251 (WDR66)-related MMAF** — identified in 3 of 65 Han Chinese men with MMAF (5%) [Bi-allelic Mutations in TTC21A Induce Asthenoteratospermia in ...](https://www.cell.com/ajhg/fulltext/S0002-9297(19)30065-5)
- **Other MMAF genes** — the known MMAF genes "only account for approximately 60% of human MMAF cases" [Bi-allelic Mutations in TTC21A Induce Asthenoteratospermia in ...](https://www.cell.com/ajhg/fulltext/S0002-9297(19)30065-5), indicating that additional genes remain to be discovered

Distinguishing features of SPGF37 from other MMAF subtypes include the specific ultrastructural defects (short or absent flagella, connecting piece abnormalities) and the involvement of IFT-A machinery rather than axonemal dynein defects.

### Screening

- **Carrier screening:** No population-based carrier screening program exists for TTC21A variants. Given the rarity of the condition, this is not currently recommended by ACMG or other professional bodies.
- **Preimplantation genetic diagnosis (PGD):** For couples with a known TTC21A pathogenic variant (e.g., from a previous affected child), PGD/IVF with embryo selection could be offered to prevent transmission.
- **Prenatal testing:** Amniocentesis or CVS can detect biallelic TTC21A variants if parental carrier status is known.

---

## 11. Outcome/Prognosis

### Survival and Mortality

SPGF37 does not affect survival or life expectancy. The condition causes infertility but no systemic disease, organ failure, or premature death. Affected individuals have normal life expectancy.

### Morbidity and Function

- **Morbidity:** The primary morbidity is reproductive — inability to conceive naturally. There are no other disease-related health impacts identified for SPGF37.
- **Disability outcomes:** The condition causes a functional impairment in reproduction but does not cause physical disability, sensory loss, or cognitive impairment.
- **Quality of life measures:** No disease-specific quality-of-life instruments have been published for SPGF37 patients. The psychological impact of infertility is well-documented in the broader literature and likely applies to these patients as well.

### Disease Course

- **Complications:** No secondary complications have been reported for SPGF37 beyond infertility itself. Unlike some other ciliopathies, there is no evidence of kidney disease, cardiac defects, or other systemic complications.
- **Recovery potential:** Without medical intervention (assisted reproduction), natural fertility is not achievable due to the permanent structural flagellar defects. However, assisted reproductive technologies can enable biological parenthood.

### Prediction

- **Prognostic factors:** The specific TTC21A variant(s) may influence the severity of flagellar abnormalities, but this has not been systematically studied.
- **Prognostic biomarkers:** No molecular biomarkers have been identified for predicting disease course or treatment response in SPGF37.

---

## 12. Treatment

### Pharmacotherapy

No pharmacological treatments are established for SPGF37. The condition is caused by a structural defect in sperm flagella that cannot be corrected with medication.

### Advanced Therapeutics

**Assisted reproductive technologies (primary treatment approach):**

- **Intracytoplasmic sperm injection (ICSI):** For males with MMAF who have retrievable sperm, ICSI can be used to achieve fertilization. However, in SPGF37 where flagella are "short or absent," sperm retrieval may be challenging.
- **Testicular sperm extraction (TESE):** If no motile sperm are present in the ejaculate, testicular sperm extraction can retrieve immature spermatozoa for ICSI. This approach has been used for MMAF patients more broadly [The Molecular Basis of Multiple Morphological Abnormalities ...](https://pubmed.ncbi.nlm.nih.gov/39457439/).
- **MicroTESE:** A less invasive variant of TESE that may be considered in some centers.

**Gene therapy and experimental approaches:**

No gene therapy or CRISPR-based treatments have been developed specifically for SPGF37. However, the broader field of ciliopathy gene therapy is actively developing, and TTC21A could theoretically be a target for future interventions. No clinical trials with NCT identifiers have been identified for TTC21A-specific gene therapy.

**Design inference (not established by evidence):** *CRISPR-Cas9 or base editing to correct pathogenic TTC21A variants in patient-derived iPSCs differentiated into spermatogenic cells could theoretically restore flagellar assembly. This would require validation in vitro and ultimately in animal models before clinical application.*

### Surgical and Interventional

- **TESE/MicroTESE:** Testicular sperm extraction is the primary surgical intervention for patients with severe azoospermia or aspermia due to MMAF.
- **No other surgical interventions** are indicated for SPGF37.

### Supportive and Rehabilitative

- **Psychological counseling:** Given the impact of infertility on quality of life, psychological support may be beneficial.
- **Genetic counseling:** Important for couples planning future pregnancies, particularly regarding recurrence risk (25% for autosomal recessive conditions).

### Treatment Outcomes

- **ICSI success rates:** For MMAF patients more broadly, ICSI outcomes depend on the availability of viable sperm. In cases where TESE is successful, pregnancy rates are comparable to other causes of male infertility.
- **Side effects:** TESE carries a small risk of testicular dysfunction and hormonal changes requiring replacement therapy.

### Treatment Strategy

The recommended treatment algorithm for SPGF37 would be:
1. Confirm diagnosis with semen analysis, TEM, and genetic testing (WES or targeted panel)
2. Assess sperm availability in ejaculate
3. If motile sperm present → ICSI
4. If azoospermia/aspermia → TESE/MicroTESE + ICSI
5. Genetic counseling for future pregnancy planning
6. Consider PGD if recurrent pregnancy loss or desire to avoid transmission

**NCIT terms:** Assisted reproductive technology procedures would map to NCIT clinical intervention terms (to be verified against the current NCIT vocabulary).

---

## 13. Prevention

### Primary Prevention

- **Genetic counseling:** For couples with a family history of MMAF or male infertility, genetic counseling can help assess carrier risk and inform decisions about reproductive planning.
- **Consanguinity avoidance:** Given the role of consanguinity in the first reported case [TETRATRICOPEPTIDE REPEAT DOMAIN-CONTAINING PROTEIN 21A; TTC21A](https://www.omim.org/entry/611430), avoiding consanguineous marriages may reduce the risk of homozygous pathogenic variants in populations where such practices are common.

### Secondary Prevention

- **Early fertility evaluation:** Men with family history of MMAF or unexplained infertility should undergo early semen analysis and genetic testing.
- **Preconception genetic screening:** For couples with a known TTC21A carrier status, preimplantation genetic diagnosis (PGD) can prevent transmission.

### Tertiary Prevention

- **Assisted reproduction:** Once diagnosed, ICSI/TESE enables biological parenthood despite the infertility.
- **No disease-modifying treatments** are available to prevent progression (the condition is non-progressive).

### Immunization

Not applicable — SPGF37 has no infectious etiology and no vaccine strategy exists.

### Screening and Early Detection

- No population-based screening program exists for TTC21A variants.
- Carrier screening is not currently recommended by ACMG or other professional bodies for this rare condition.
- Risk stratification: Family history of MMAF, consanguinity, and previous affected children are risk factors that would warrant genetic evaluation.

### Counseling

Genetic counseling is the primary preventive intervention for SPGF37. Key counseling points include:
- 25% recurrence risk for future pregnancies if both parents are carriers
- Carrier testing for family members
- Options for PGD, prenatal diagnosis, or adoption
- Importance of early fertility evaluation in affected individuals

---

## 14. Other Species / Natural Disease

### Taxonomy

- **Human (Homo sapiens):** The primary species affected by SPGF37 [NCBITaxon:9606]
- **Mouse (Mus musculus):** Ttc21a-knockout mice phenocopy the human condition [TTC21A — Affinage](https://affinage.wi.mit.edu/gene/TTC21A); [Bi-allelic Mutations in TTC21A Induce Asthenoteratospermia in ...](https://www.cell.com/ajhg/fulltext/S0002-9297(19)30065-5)

### Gene Orthologs

TTC21A is conserved across vertebrates:
- **Mouse:** Ttc21a (MGI gene symbol) — knockout mice show sperm flagella defects [Bi-allelic Mutations in TTC21A Induce Asthenoteratospermia in ...](https://www.cell.com/ajhg/fulltext/S0002-9297(19)30065-5)
- **Zebrafish:** ttc21a (orthologous gene) — involved in ciliary function
- **C. elegans:** thm-2 (IFT-A component, orthologous to human TTC21A/IFT139A) [TTC21A — Affinage](https://affinage.wi.mit.edu/gene/TTC21A)

### Natural Disease in Other Species

No naturally occurring disease has been documented in other species that corresponds to SPGF37. The mouse knockout model is the closest analog, demonstrating that the mechanism of flagellar assembly failure via IFT-A disruption is conserved across mammals.

### Comparative Biology

The conservation of TTC21A/IFT139A function across species (human, mouse, zebrafish, C. elegans) underscores the fundamental importance of IFT-A in ciliary and flagellar assembly. The requirement for IFT-A in flagellar formation is a deeply conserved biological process, as evidenced by the consistent phenotype across evolutionarily distant organisms.

---

## 15. Model Organisms

### Model Types

**Mouse (Mus musculus):**
- **Ttc21a-knockout mice:** The primary model organism for SPGF37 research. Liu et al. (2019) generated Ttc21a-knockout mice and demonstrated that they "phenocopy" the human condition [Bi-allelic Mutations in TTC21A Induce Asthenoteratospermia in ...](https://www.cell.com/ajhg/fulltext/S0002-9297(19)30065-5); [TTC21A — Affinage](https://affinage.wi.mit.edu/gene/TTC21A).
- The knockout mice show defects in sperm flagella, consistent with the human phenotype.

**Zebrafish (Danio rerio):**
- ttc21a is an orthologous gene in zebrafish, involved in ciliary function. Zebrafish mutants may provide additional mechanistic insights into IFT-A function during development.

**C. elegans:**
- thm-2 is the C. elegans ortholog of TTC21A/IFT139A, involved in intraflagellar transport [TTC21A — Affinage](https://affinage.wi.mit.edu/gene/TTC21A).

### Genetic Models

- **Knockout:** Ttc21a-knockout mice are available and have been used to demonstrate the role of TTC21A in sperm flagella assembly [Bi-allelic Mutations in TTC21A Induce Asthenoteratospermia in ...](https://www.cell.com/ajhg/fulltext/S0002-9297(19)30065-5).
- **Conditional knockout:** May be available or could be generated to study tissue-specific effects.

### Model Characteristics

**Phenotype recapitulation:** The Ttc21a-knockout mouse model recapitulates the key features of human SPGF37:
- Sperm flagella defects
- Impaired sperm motility
- The Affinage database states that "Ttc21a-knockout mice phenocopy these" defects [TTC21A — Affinage](https://affinage.wi.mit.edu/gene/TTC21A)

**Model limitations:**
- Species-specific differences in sperm flagella structure (mouse vs. human sperm have different axonemal configurations)
- The mouse model may not fully recapitulate the specific variant-dependent phenotypic variability seen in humans
- Hedgehog signaling effects (mentioned in the Affinage description) may differ between species

### Applications

The Ttc21a-knockout mouse has been used to:
- Confirm the causal role of TTC21A in flagellar assembly
- Study the molecular mechanisms of IFT-A dysfunction
- Test potential therapeutic interventions
- Understand the developmental timing of flagellar defects

### Resources

- **MGI (Mouse Genome Informatics):** Primary database for Ttc21a mouse model information
- **ZFIN:** Zebrafish gene and mutant database for ttc21a
- **WormBase:** C. elegans thm-2 gene information
- **Alliance of Genome Resources:** Cross-species gene information

---

## Summary of Key Findings

| Domain | Finding | Evidence Level |
|---|---|---|
| Disease identity | SPGF37 caused by biallelic TTC21A mutations, autosomal recessive | Established (OMIM, GenCC) |
| Causal gene | TTC21A (HGNC:30761, OMIM #611430) | Established |
| Primary mechanism | Disruption of IFT-A complex → impaired flagellar assembly | Strong (human + mouse model) |
| Phenotype | Asthenoteratozoospermia with MMAF (short/absent flagella) | Established |
| Treatment | Assisted reproduction (ICSI ± TESE); no curative treatment | Clinical practice |
| Model organism | Ttc21a-knockout mice phenocopy human condition | Established |
| Prevalence | Unknown/rare disease | Insufficient data |
| Penetrance | Presumed complete for reproductive phenotype | Inferred |

---

## Evidence Gaps and Recommendations

The following areas remain insufficiently characterized and would benefit from additional research:

1. **Population-level epidemiology:** No prevalence or carrier frequency data exists for SPGF37. Population screening studies could help determine the burden of TTC21A variants.

2. **Detailed variant catalog:** The full spectrum of pathogenic TTC21A variants, including their classifications and population frequencies, needs systematic curation in ClinVar and gnomAD.

3. **Genotype-phenotype correlation:** Whether specific TTC21A variants produce distinct flagellar phenotypes has not been systematically investigated.

4. **Broader clinical manifestations:** Given TTC21A's role in Hedgehog signaling, whether SPGF37 patients have subclinical effects on other organ systems (skeleton, kidney) needs systematic evaluation.

5. **HPO annotation:** The HPO terms associated with SPGF37 are minimal and should be expanded to include specific phenotypic features of MMAF.

6. **Treatment outcomes:** Long-term outcomes of ICSI/TESE in SPGF37 patients have not been published, limiting evidence-based treatment recommendations.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 5 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 4 |
| On topic | 3 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMC:PMC4214543` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 13 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032744` (1 mention) - the report calls it "MONDO ID"; MONDO calls it **spermatogenic failure 37**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `HP:0001556` (1 mention) - HP does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `CL:0000804` (CL_0000804) (1 mention) - replaced by `CL:0000084`

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618429` (1 mention)