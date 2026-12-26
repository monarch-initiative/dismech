---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-07T19:34:42.500498'
end_time: '2026-12-07T19:53:41.650889'
duration_seconds: 1139.15
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Inflammatory Rhabdomyoblastic Tumor
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: not recorded
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: claude
    skip_permissions: false
    allowed_tools:
    - WebSearch
    - WebFetch
    add_dirs: []
    timeout: 1800
    min_report_chars: 200
    extra_args: []
run_metadata:
  models_used:
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 8
  num_turns: 100
  total_cost_usd: 4.9642565
  session_id: 7083fcbd-b231-4418-be00-86a9a9fddc2e
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 99
  retrieval_calls: 98
  assistant_text_blocks: 1
citation_count: 26
reference_validation:
  total_references: 61
  verified: 59
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.033
  relevance_assessed: 59
  on_topic: 20
  unresolved_references:
  - DOI:10.1002/(sici)1096-9896(199805)185:1%3C112::aid-path54%3E3.0.co;2-u
  - DOI:10.1002/(sici
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 33
  not_found: 0
  obsolete: 0
  unverifiable: 16
  confabulation_rate: 0.0
  labels_checked: 33
  labels_matching: 0
  labels_mismatched: 30
  mislabelled_terms:
  - term_id: MONDO:0003347
    reported_labels:
    - Disease
    ontology_label: inflammatory leiomyosarcoma
  - term_id: MONDO:0002848
    reported_labels:
    - Disease (parent)
    ontology_label: skeletal muscle neoplasm
  - term_id: NCIT:C27495
    reported_labels:
    - Disease (NCIt)
    ontology_label: Inflammatory Leiomyosarcoma
  - term_id: HP:0030448
    reported_labels:
    - Clinical sign
    - Phenotype
    ontology_label: Soft tissue sarcoma
  - term_id: HP:0009728
    reported_labels:
    - Phenotype
    ontology_label: Neoplasm of striated muscle
  - term_id: HP:0100242
    reported_labels:
    - Phenotype
    ontology_label: Sarcoma
  - term_id: HP:6000840
    reported_labels:
    - Phenotype
    ontology_label: Localized soft-tissue swelling on extremity
  - term_id: HP:0001609
    reported_labels:
    - Phenotype
    ontology_label: Hoarse voice
  - term_id: HP:0002859
    reported_labels:
    - Phenotype
    ontology_label: Rhabdomyosarcoma
  - term_id: CL:0000594
    reported_labels:
    - Cell
    ontology_label: skeletal muscle satellite cell
  - term_id: GO:0046580
    reported_labels:
    - Process (lost)
    ontology_label: negative regulation of Ras protein signal transduction
  - term_id: GO:0007265
    reported_labels:
    - Process (activated)
    ontology_label: Ras protein signal transduction
  - term_id: GO:0035914
    reported_labels:
    - Process
    ontology_label: skeletal muscle cell differentiation
  - term_id: CL:0000235
    reported_labels:
    - Cell
    ontology_label: macrophage
  - term_id: CL:0000517
    reported_labels:
    - Cell
    ontology_label: macrophage derived foam cell
  - term_id: CL:0000647
    reported_labels:
    - Cell
    ontology_label: multinucleated giant cell
  - term_id: CL:0000542
    reported_labels:
    - Cell
    ontology_label: lymphocyte
  - term_id: GO:0006954
    reported_labels:
    - Process
    ontology_label: inflammatory response
  - term_id: UBERON:0001134
    reported_labels:
    - Anatomy
    ontology_label: skeletal muscle tissue
  - term_id: UBERON:0002103
    reported_labels:
    - Anatomy
    ontology_label: hindlimb
  - term_id: UBERON:0004463
    reported_labels:
    - Anatomy
    ontology_label: musculature of hindlimb stylopod
  - term_id: UBERON:0003898
    reported_labels:
    - Anatomy
    ontology_label: skeletal muscle tissue of trunk
  - term_id: UBERON:0001737
    reported_labels:
    - Anatomy
    ontology_label: larynx
  - term_id: UBERON:0002048
    reported_labels:
    - Anatomy
    ontology_label: lung
  - term_id: UBERON:0003693
    reported_labels:
    - Anatomy
    ontology_label: retroperitoneal space
  - term_id: NCIT:C36744
    reported_labels:
    - Cell morphology
    ontology_label: Rhabdomyoblast
  - term_id: NCIT:C15632
    reported_labels:
    - Intervention
    ontology_label: Chemotherapy
  - term_id: NCIT:C66939
    reported_labels:
    - Intervention (hypothetical)
    ontology_label: Selumetinib
  - term_id: MONDO:0002847
    reported_labels:
    - Disease (related)
    ontology_label: skeletal muscle cancer
  - term_id: MONDO:0005212
    reported_labels:
    - Disease (related)
    ontology_label: rhabdomyosarcoma
  labels_variant: 3
  not_configured: 1
  not_configured_terms:
  - ORPHA:64720
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Inflammatory Rhabdomyoblastic Tumor
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Inflammatory Rhabdomyoblastic Tumor** covering all of the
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

# Inflammatory Rhabdomyoblastic Tumor (IRMT) — Comprehensive Disease Characteristics Report

**Scope note / interpretation.** The template records no MONDO ID and no causal gene. This report covers **inflammatory rhabdomyoblastic tumor (IRMT)**, the entity introduced into the WHO classification of soft tissue and bone tumours (6th edition, 2026) under *skeletal muscle tumours*, and encompassing the tumours formerly called **inflammatory leiomyosarcoma (ILMS)**, **histiocyte-rich rhabdomyoblastic tumor (HRRMT)**, and **low-grade inflammatory myogenic tumor**. IRMT is a **sporadic somatic neoplasm, not a Mendelian disease**: it has **no germline causal gene in the usual sense**. Its recurrent somatic driver is **biallelic/hemizygous inactivation of *NF1* (neurofibromin 1; HGNC:7765)** on a **near-haploid genomic background**, with ***TP53*** (HGNC:11998) as the most frequent co-driver ([Arbajian et al., *Mod Pathol* 2018, PMID 28884746](https://europepmc.org/article/MED/28884746); [Odate et al., *Mod Pathol* 2024, PMID 37871654](https://doi.org/10.1016/j.modpat.2023.100359); [Silva et al., *Pathol Res Pract* 2026, PMID 42826567](https://doi.org/10.1016/j.prp.2026.156700)). A minority of patients have **constitutional (germline) *NF1*** — i.e. clinically overt neurofibromatosis type 1 — and IRMT is now argued to belong to the NF1 tumour spectrum. Where the literature is silent (e.g. quality-of-life instruments, animal models, prevention), this is stated explicitly rather than inferred.

**Retrieval limitation:** the Pathology Outlines topic page for this entity returned HTTP 429 on repeated attempts and could not be read directly; two claims below that derive only from a search-engine summary of that page are flagged as unverified.

---

## 1. Disease Information

### 1.1 Overview

IRMT is a rare mesenchymal neoplasm of **skeletal muscle lineage** that occurs as a slowly growing, deep-seated soft tissue mass, usually in the extremities of adult men. Its three defining features are (i) **skeletal muscle (rhabdomyoblastic) differentiation**, (ii) a **dense lymphohistiocytic inflammatory infiltrate** that characteristically obscures the neoplastic cells, and (iii) a highly distinctive **near-haploid genome**. It behaves as an **intermediate (rarely metastasizing)** tumour, with a small but real risk of progression to frank rhabdomyosarcoma.

The WHO 6th edition (2026) defines it as *"an intermediate (rarely metastasizing) neoplasm, characterized by skeletal muscle differentiation, a marked lymphohistiocytic infiltrate, and near-haploidization,"* noting that the category *"encompasses tumors formerly designated as inflammatory leiomyosarcoma"* and that *"malignant progression to rhabdomyosarcoma can be seen and is characterized by high mitotic activity and often necrosis"* ([Hornick JL, Bovée JVMG, Antonescu CR, et al. *Am J Surg Pathol* 2026;50(12):e48–e64, PMID 42839882, doi:10.1097/PAS.0000000000002624](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349)).

The unifying proposal came from Cloutier and colleagues, who concluded: *"We propose reclassification of ILMS and HRRMT as 'inflammatory rhabdomyoblastic tumor', a name which accurately describes the salient morphologic and immunohistochemical features of this distinctive tumor, as well as its intermediate (rarely metastasizing) clinical behavior"* ([Cloutier JM, Charville GW, Mertens F, et al. *Mod Pathol* 2021;34:758–769, PMID 33318583, doi:10.1038/s41379-020-00703-8](https://doi.org/10.1038/s41379-020-00703-8)).

Folpe's 2025 review frames its classificatory significance succinctly: IRMT is *"the only skeletal muscle tumor of borderline malignancy,"* and *"IRMT may also rarely progress to fully malignant rhabdomyosarcoma"* ([Folpe AL. *Semin Diagn Pathol* 2025, PMID 40411937, doi:10.1016/j.semdp.2025.150917](https://doi.org/10.1016/j.semdp.2025.150917)).

### 1.2 Key identifiers

| Resource | Identifier | Notes |
|---|---|---|
| MONDO | **No dedicated term for IRMT.** Nearest legacy term `MONDO:0003347` (inflammatory leiomyosarcoma); nearest broader parent `MONDO:0002848` (skeletal muscle neoplasm) | Confirmed via EBI OLS4; the Monarch curation issue states *"MONDO has no class of its own for this tumour, so the title carries no MONDO ID,"* and proposes recording `MONDO:0002848` as `skos:broadMatch` pending a new-term request ([monarch-initiative/dismech issue #19558](https://github.com/monarch-initiative/dismech/issues/19558)) |
| MONDO (legacy name) | `MONDO:0003347` (inflammatory leiomyosarcoma) — *"A morphologic variant of leiomyosarcoma characterized by the presence of an inflammatory infiltrate admixed with malignant spindle cells."* | This definition reflects the **superseded** smooth-muscle interpretation and is now biologically inaccurate |
| NCI Thesaurus | `NCIT:C27495` (Inflammatory Leiomyosarcoma) — *"A morphologic variant of leiomyosarcoma characterized by the presence of an inflammatory infiltrate admixed with malignant spindle cells."* **No NCIt concept named "Inflammatory Rhabdomyoblastic Tumor" or "Histiocyte-rich rhabdomyoblastic tumor"** was returned by the NCI EVS REST search | NCIt v26.11e via api-evsrest.nci.nih.gov |
| OMIM | **Not applicable** — not a Mendelian phenotype. (Relevant germline-predisposition entry is NF1, but no OMIM entry for IRMT was retrieved) | — |
| Orphanet | **No dedicated ORPHA code identified.** `ORPHA:64720` (Leiomyosarcoma) is the nearest retrieved entry | Not verified directly on orpha.net; based on search results |
| ICD-11 | Reported as **2B58 & XH7ED4** (leiomyosarcoma, primary site & leiomyosarcoma NOS) | ⚠️ *From a search-engine summary of the Pathology Outlines topic page only; the page itself could not be loaded (HTTP 429) and this coding is **not verified***. The 2026 WHO move of this entity out of smooth-muscle tumours means any leiomyosarcoma-based code is now legacy |
| ICD-O | Reported as **8890/3** (leiomyosarcoma, NOS) | ⚠️ Same caveat as above — unverified |
| MeSH | No dedicated descriptor. MeSH terms indexed on the defining paper (PMID 33318583) were: *Histiocytes; Leiomyosarcoma; Inflammation; Immunohistochemistry; Molecular Diagnostic Techniques; Biomarkers, Tumor; Terminology* | Via Europe PMC core record |
| Species | `NCBITaxon:9606` (Homo sapiens) | — |

### 1.3 Synonyms and alternative names

- **Inflammatory leiomyosarcoma (ILMS)** — Merchant et al. 1995 ([PMID 8838332](https://europepmc.org/article/MED/8838332))
- **Histiocyte-rich rhabdomyoblastic tumor (HRRMT / HR-RMT)** — Martinez et al. 2019 ([PMID 30287926](https://doi.org/10.1038/s41379-018-0145-0))
- **Low-grade inflammatory myogenic tumor** — Michal et al. 2020 ([PMID 32078043](https://doi.org/10.1007/s00428-020-02774-z))
- **Rhabdomyoblastic tumor of uncertain malignant potential** — proposed terminology in Martinez et al. 2019
- Historically misclassified as **"inflammatory malignant fibrous histiocytoma"** (Merchant 1995 explicitly addressed this: *"Many of these tumours were diagnosed initially as inflammatory malignant fibrous histiocytoma"*)

Michal's review captures the nomenclature trajectory: *"Inflammatory rhabdomyoblastic tumor is a recently introduced name for neoplasms currently included in the World Health Organization classification of soft tissue tumors under the rubric inflammatory leiomyosarcoma… Over the last 28 years, understanding of this entity has undergone a fascinating evolution"* ([Michal M. *Surg Pathol Clin* 2024, PMID 38278608, doi:10.1016/j.path.2023.06.008](https://doi.org/10.1016/j.path.2023.06.008)).

### 1.4 Nature of the evidence base

All information is derived from **aggregated disease-level resources**: single-institution and consultation-practice case series (largest = 22 cases) plus individual case reports. There is **no EHR-derived cohort, no population registry series, and no SEER-based analysis** of IRMT, because the entity has only existed under this name since 2021 and legacy cases are coded as leiomyosarcoma or rhabdomyosarcoma. The largest published series to date are Yang et al. 2026 (n=22), Cloutier et al. 2021 (n=13), Odate et al. 2024 (n=13), Merchant et al. 1995 (n=12, legacy ILMS), Martinez et al. 2019 (n=10), and Michal et al. 2020 (n=9).

---

## 2. Etiology

### 2.1 Disease causal factors

IRMT is a **somatic, acquired neoplasm**. The two core causal events are:

**(a) Genome-wide near-haploidization.** This is the single most characteristic lesion. Dal Cin et al. first reported it: *"Identical near-haploid karyotypes with 28, X, +5, +18, +20, +21, +22 were found in two cases of inflammatory leiomyosarcoma… This abnormality may identify these tumours as a separate entity within this group of sarcomas"* ([Dal Cin P, et al. *J Pathol* 1998;185:112, PMID 9713368](https://doi.org/10.1002/(sici)1096-9896(199805)185:1%3C112::aid-path54%3E3.0.co;2-u)). Arbajian et al. confirmed it genome-wide: *"inflammatory leiomyosarcoma has a specific genetic profile characterized by near-haploidization with or without subsequent whole-genome doubling. Consistently, both parental copies of chromosomes 5 and 22 are preserved"* ([PMID 28884746](https://europepmc.org/article/MED/28884746)).

**(b) *NF1* inactivation.** Arbajian et al.: *"Apart from recurrent mutation of the NF1 gene, additional somatic events that could serve as driver mutations were not found at either the nucleotide or the genome level. Furthermore, no fusion transcripts were identified."* Subsequent series have reproduced this: NF1 mutations in 2/4 sequenced HRRMT ([Martinez 2019, PMID 30287926](https://doi.org/10.1038/s41379-018-0145-0)), **5/8** sequenced IRMT ([Odate 2024, PMID 37871654](https://doi.org/10.1016/j.modpat.2023.100359)), **4/5** ([Silva 2026, PMID 42826567](https://doi.org/10.1016/j.prp.2026.156700)), and 4 cases in the 22-case series ([Yang 2026, PMID 42746776](https://doi.org/10.1097/pai.0000000000001351)).

A key mechanistic observation is that near-haploidy renders most of the genome **hemizygous**, so a single *NF1* hit is sufficient for complete neurofibromin loss — a point implicit in the genomic data but, as far as retrieved, **not formally demonstrated by allele-phasing in IRMT tissue**.

### 2.2 Risk factors

**Genetic risk factors**

- **Germline *NF1* (neurofibromatosis type 1)** is the only established constitutional predisposition. Odate et al.'s series of 13 included *"2 with neurofibromatosis type 1"*; Silva et al.'s 5-case series included *"two arising in patients with clinically overt NF1"* and concluded the findings *"provide additional clinicopathologic and molecular support for an association between IRMT and NF1."* Jokelainen et al. reported IRMT with pheochromocytoma and pulmonary hamartoma in an NF1 patient and concluded: *"This case report strengthens the theory that defects in the tumor suppressor NF1 play a central role in the pathogenesis of inflammatory rhabdomyoblastic tumors and that IRMT may be part of the spectrum of neurofibromatosis type 1 related tumors"* ([*Diagn Pathol* 2024, PMID 38862977](https://doi.org/10.1186/s13000-024-01503-3)).
- **Germline *MSH6* (Lynch syndrome)** — a single case. Sukhanova et al. identified an *MSH6* splice-site mutation at 67% allelic frequency, *"confirmed as germline, consistent with Lynch syndrome,"* and suggested ILMS/IRMT *"may represent part of the hereditary nonpolyposis colorectal cancer spectrum, warranting mismatch repair protein screening in future cases"* ([*Genes Chromosomes Cancer* 2022, PMID 35655404, doi:10.1002/gcc.23072](https://pmc.ncbi.nlm.nih.gov/articles/PMC9545443/)). This is **n=1** and must be treated as hypothesis-generating.
- **No susceptibility loci, GWAS signals, or modifier genes** have been reported. No GWAS Catalog / PheGenI entry for this entity was retrieved.

**Demographic risk factors**

- **Male sex** is the strongest demographic association. Arbajian et al. report *"a male predominance (9:1)"* across pooled near-haploid cases; Yang et al.'s 22-case series comprised *"20 males and 2 females"*; Martinez et al.'s 10 HRRMT occurred in *"nine males and one female."* Odate et al. is the notable exception (7 men, 6 women).
- **Young-to-middle adult age.** Median ages: 41 y (Arbajian pooled), 42 y (Yang, range 18–60), 43 y (Martinez, range 23–69), 50 y (Odate, range 23–80), 36 y mean (Michal, range 25–54). The youngest reported patient is a **5-year-old boy** ([Nadhirah et al., *Front Pediatr* 2025, PMID 40567521](https://pmc.ncbi.nlm.nih.gov/articles/PMC12187773/)).

**Environmental risk factors**

**None identified.** No retrieved source implicates radiation, occupational exposure, toxins, diet, smoking, alcohol, or any infectious agent. Searches of the IRMT/ILMS literature returned no toxicological or environmental-epidemiology data (no CTD or EPA-indexed associations for this entity were found).

### 2.3 Protective factors

**None reported** — genetic or environmental. No protective-allele, gnomAD-based, or nutritional data exist for this entity.

### 2.4 Gene–environment interactions

**No data.** No GxE studies of IRMT were retrieved.

---

## 3. Phenotypes

IRMT is a localized tumour; its "phenotype" is largely a mass lesion plus the histopathological findings. There are **no reported constitutional/paraneoplastic features** (fever, leukocytosis, weight loss) in any of the retrieved series, despite the tumour's name — the inflammation is intratumoral, not systemic, as far as the retrieved literature documents.

| Phenotype | Type | HPO suggestion | Onset | Severity | Progression | Frequency |
|---|---|---|---|---|---|---|
| Deep soft-tissue mass, slowly enlarging, usually painless | Clinical sign | `HP:0030448` (Soft tissue sarcoma); `HP:0009728` (Neoplasm of striated muscle); `HP:0100242` (Sarcoma) | Adult (median 42–50 y) | Mild–moderate; mass effect | Slowly progressive / insidious | ~100% — *"Most patients presented with a slowly growing, deeply seated soft tissue mass, with a median diameter of 6 cm (range: 3 to 23 cm)"* (Yang 2026) |
| Limb swelling / extremity mass | Physical manifestation | `HP:6000840` (Localized soft-tissue swelling on extremity) | Adult | Mild | Slow | Lower extremity in **50%** (11/22, Yang 2026) |
| Painless neck mass | Clinical sign | `HP:0030448` | Adult | Mild | Slow | Head & neck in **13.6%** (3/22, Yang 2026); *"A 67-year-old man presented with a painless mass in the left neck"* ([Shiraishi 2026, PMID 42667331](https://doi.org/10.1007/s12105-026-01960-w)) |
| Hoarseness (laryngeal site) | Symptom | `HP:0001609` (Hoarse voice) | Adolescent (single case) | Mild | 3-month history | Very rare — single reported laryngeal case |
| Pulmonary nodule (primary pulmonary variant) | Imaging finding | — | Adult (26–49 y) | Mild | *"slow-growing well-defined nodules ranging from 1.4 to 3.5 cm"* | 4 cases ([Kao 2022, PMID 35175969](https://doi.org/10.1097/pas.0000000000001804)) — note: these are now argued to be a **separate** diploid entity |
| Progression to rhabdomyosarcoma | Pathological event | `HP:0002859` (Rhabdomyosarcoma) | Adult (median 50 y at RMS diagnosis) | Severe | Rapid once established | **3/22 = 13.6%** (Yang 2026); **2/13 = 15%** (Odate 2024) |
| Lung metastases (only after RMS progression) | Clinical outcome | — (no adequate HPO term retrieved) | Follows progression | Severe | Progressive | 2/22 (Yang 2026); 5/6 of RMS-progressed cases (Dehner 2023) |

### Quality-of-life impact

**No published QoL data.** No EQ-5D, SF-36, PROMIS, or disease-specific patient-reported outcome study of IRMT was retrieved. Inference from the natural history is that conventional IRMT, treated by complete excision, carries **minimal long-term functional burden** — Michal et al. documented follow-up averaging 10.6 years (range 0.5–22) with *"None of the 5 patients with somatic soft tissue tumors (and follow-up longer than 1.5 years) had either recurrence or metastasis"* ([PMID 32078043](https://doi.org/10.1007/s00428-020-02774-z)). Morbidity, when it occurs, derives from (i) the excision itself (deep intramuscular resection of the thigh or paraspinal muscles), and (ii) metastatic disease after rhabdomyosarcomatous transformation. **These are inferences, not measured outcomes.**

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes

IRMT has **no Mendelian causal gene**. The recurrently altered somatic genes are:

| Gene | HGNC ID | Role in IRMT | Evidence |
|---|---|---|---|
| ***NF1*** | HGNC:7765 | **Principal driver**; inactivating/truncating mutations; recurrent across all sequenced series | Arbajian 2018 (PMID 28884746); Martinez 2019 2/4 (PMID 30287926); Odate 2024 5/8 (PMID 37871654); Silva 2026 4/5 (PMID 42826567); Yang 2026 n=4 (PMID 42746776) |
| ***TP53*** | HGNC:11998 | Frequent co-driver; **always co-occurring with *NF1*** in the Odate series | Odate 2024 4/8; Sukhanova 2022; Yang 2026 n=2; Shiraishi 2026 |
| ***CDKN2A*** / ***CDKN2B*** | HGNC:1787 / HGNC:1788 | **Progression-associated**: homozygous loss in RMS arising in IRMT | Dehner 2023 (PMID 36966552); Silva 2026 |
| ***KRAS*** | HGNC:6407 | Rare | Sukhanova 2022 (p.V14I); Yang 2026 (n=1) |
| ***SMARCA4*** | HGNC:11100 | Single subclonal report | Sukhanova 2022 (p.E952fs, 6% VAF) |
| ***MSH6*** | HGNC:7329 | Single **germline** report (Lynch syndrome) | Sukhanova 2022 |

### 4.2 Pathogenic variants (specific, reported)

From [Sukhanova et al. 2022, PMID 35655404](https://pmc.ncbi.nlm.nih.gov/articles/PMC9545443/):

- **Case 1:** *NF1* frameshift **p.E1210fs** (34% VAF); *TP53* missense **p.V143A** (27% VAF); *SMARCA4* frameshift **p.E952fs** (6% VAF)
- **Case 2:** *NF1* truncating **p.R192\*** (38% in low-grade component, 17% in high-grade component); *TP53* **p.R273H** (45%) and **p.R282W** (17%) — two distinct pathogenic variants; *MSH6* splice-site (67% VAF, **germline**); *KRAS* **p.V14I** (40%)

**Variant classes:** frameshift, nonsense/truncating, missense, splice-site. No gene fusions and no structural rearrangements characteristic of other myogenic tumours: *"Next-generation sequencing showed no gene fusions"* (Martinez 2019); *"no fusion transcripts were identified"* (Arbajian 2018).

**Importantly negative:** ***MYOD1*** **(HGNC:7611) is wild-type** — *"Cases were wild type for MYOD1 and no other mutations or rearrangements characteristic of a known subtype of rhabdomyoma or rhabdomyosarcoma were identified"* (Martinez 2019). A reported case was *"tested for MYOD1 (L122R) mutation… and was found to be negative"* ([Rekhi et al., *Turk Patoloji Derg* 2023, PMID 35642345](https://pmc.ncbi.nlm.nih.gov/articles/PMC10518194/)). This is the key molecular discriminator from spindle cell/sclerosing rhabdomyosarcoma.

**Variant classification and population frequency:** These variants are reported as pathogenic in the primary literature. **I did not retrieve ClinVar, COSMIC, gnomAD, or ACMG/AMP-classification records specific to IRMT in this session**, and so make no claim about their curated classification status or allele frequencies. Note that *TP53* p.R273H and p.R282W are canonical hotspot variants and *NF1* truncating variants are LoF by mechanism; this is general knowledge, not an IRMT-specific retrieved assertion.

**Somatic vs germline:** Overwhelmingly **somatic**. Germline origin documented for *MSH6* in one case (Sukhanova 2022) and constitutional *NF1* in patients with clinical NF1 (Jokelainen 2024; Odate 2024; Silva 2026).

**Functional consequence:** **Loss of function** for *NF1* (loss of the Ras-GAP neurofibromin), *TP53*, *CDKN2A/B*, *MSH6*; **gain of function** for *KRAS* (the single reported p.V14I).

### 4.3 Chromosomal abnormalities — the defining lesion

**Near-haploidization** with selective retention of specific disomies. Reported patterns:

| Study | Pattern |
|---|---|
| Dal Cin 1998 (PMID 9713368) | Karyotype **28,X,+5,+18,+20,+21,+22** in 2 cases |
| Arbajian 2018 (PMID 28884746) | *"near-haploidization with or without subsequent whole-genome doubling… both parental copies of chromosomes 5 and 22 are preserved"* |
| Cloutier 2021 (PMID 33318583) | *"revealed near-haploidization in four cases, with subsequent genome doubling in one, an identical phenotype to that seen in ILMS"* |
| Sukhanova 2022 (PMID 35655404) | CMA: *"near-haploid pattern with loss of one copy of all autosomes except for chromosomes 5, 20, 21, and 22"* |
| Odate 2024 (PMID 37871654) | *"DNA methylation-based copy number analysis conducted in 11 tumors revealed characteristic flat patterns with relative gains, including chromosomes 5, 18, 20, 21, and/or 22"* |
| Dehner 2023 (PMID 36966552) — RMS arising in IRMT | *"widespread loss of heterozygosity with retained heterozygosity of chromosomes 5 and 20"* |
| Shiraishi 2026 (PMID 42667331) | Nanopore: *"relative gains of chromosomes 5, 7, and 22"* |
| Silva 2026 (PMID 42826567) | WGS: near-haploid in conventional IRMT; malignant tumour showed *"whole-genome duplication, genome-wide loss of heterozygosity, and homozygous CDKN2A inactivation"* |

The retained **biparental disomy of chromosomes 5 and 22** is the most consistent signature and is diagnostically useful. No translocations, inversions, or recurrent fusions are described.

### 4.4 Modifier genes

**None identified.**

### 4.5 Epigenetic information

- **DNA methylation profiling defines IRMT as a distinct epigenetic group.** Odate et al.: *"Based on unsupervised DNA methylation analysis, none clustered with existing reference entities but formed a coherent group"* (PMID 37871654).
- Methylation profiling also tracks malignant progression: Shiraishi et al. reported *"DNA methylation profiling consistent with IRMT with malignant progression"* (PMID 42667331).
- **Diagnostic pitfall:** the DKFZ sarcoma methylation classifier can misassign these tumours. Shibayama et al. found that pulmonary ILMS *"was predicted to be an 'inflammatory myofibroblastic tumor' (IMT) according to the Deutsches Krebsforschungszentrum (DKFZ) classifier,"* attributing the error to *"background non-neoplastic inflammatory cells"* ([*BMC Pulm Med* 2023, PMID 37667209, doi:10.1186/s12890-023-02624-z](https://doi.org/10.1186/s12890-023-02624-z)).
- No histone-modification or chromatin-accessibility studies of IRMT were retrieved (no ENCODE/Roadmap entries for this entity).

---

## 5. Environmental Information

- **Environmental factors:** None identified. No toxin, radiation, pollution, or occupational exposure has been linked to IRMT in any retrieved source.
- **Lifestyle factors:** None identified. No smoking, diet, alcohol, or exercise association reported.
- **Infectious agents:** None. Despite the lymphohistiocytic infiltrate, no pathogen has been implicated. Notably, IRMT is **not** an EBV-driven smooth muscle tumour and is **not** ALK-rearranged inflammatory myofibroblastic tumour — the two inflammation-rich mimics with known or partly known biological triggers.

This section is genuinely empty for this disease rather than unsearched: targeted queries for ILMS/IRMT with environmental, lifestyle, and infectious terms returned no relevant primary literature.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

1. **A whole-genome mis-segregation catastrophe occurs in a myogenic precursor cell** (likely a skeletal-muscle-committed progenitor, `CL:0000594` (skeletal muscle satellite cell) — *cell of origin is inferred from the myogenic transcriptional program, not demonstrated by lineage tracing*), **leading to** near-haploidization: loss of one copy of nearly all autosomes with selective retention of biparental chromosomes **5 and 22** (and variably 18, 20, 21) (Dal Cin 1998; Arbajian 2018; Sukhanova 2022).
2. **Near-haploidy renders the genome overwhelmingly hemizygous, which results in** functional unmasking of tumour suppressor loci — most critically ***NF1*** at 17q11.2, where a **single** inactivating mutation now suffices for complete neurofibromin loss. (*This step is mechanistically inferred from the copy-number and mutation data; allele-phasing proof in IRMT tissue was not retrieved.*)
3. **Loss of neurofibromin leads to** loss of its Ras-GTPase-activating function — i.e. failure of `GO:0046580` (negative regulation of Ras protein signal transduction) — **which results in** sustained Ras-GTP accumulation and constitutive `GO:0007265` (Ras protein signal transduction) through the MAPK/ERK cascade. (*Inferred from canonical NF1 biology; direct demonstration of ERK pathway activation in IRMT tissue was not retrieved.*) A rare alternative entry point into the same node is direct **KRAS** mutation (p.V14I, Sukhanova 2022).
4. **In parallel, mutation of *TP53* leads to** loss of the p53 DNA-damage/aneuploidy checkpoint, **which permits** survival and clonal expansion of a cell carrying a catastrophically unbalanced genome. Odate et al. observed that *"All TP53 mutations co-occurred with NF1 mutations"* — i.e. p53 loss appears to be a **permissive** second event rather than an independent initiator (PMID 37871654).
5. **The transformed clone adopts a primitive, developmentally arrested skeletal-muscle program, which results in** the rhabdomyoblastic phenotype. Arbajian et al.: *"Global gene expression profiling revealed particularly prominent differential expression of genes, including ITGA7, MYF5, MYF6, MYOD1, MYOG, and PAX7, involved in muscle development and function, providing strong argument for grouping inflammatory leiomyosarcoma with myogenic sarcomas, rather than with myofibroblastic lesions"* (PMID 28884746). Relevant process: `GO:0035914` (skeletal muscle cell differentiation), aberrantly engaged but not completed — the cells express myogenic transcription factors and desmin without forming mature myofibres.
6. **The tumour cells recruit a dense myelomonocytic and lymphoid infiltrate, which produces** the entity's defining histology: sheets of CD163+/CD68+ histiocytes (`CL:0000235` macrophage), foamy macrophages (`CL:0000517` macrophage derived foam cell), Touton-type giant cells (`CL:0000647` multinucleated giant cell), and lymphoid aggregates (`CL:0000542` lymphocyte) — i.e. a florid `GO:0006954` (inflammatory response). Martinez et al. described *"Numerous foamy macrophages, multinucleated Touton-type giant cells, and sheets/fascicles of smaller, often spindled macrophages largely obscured the underlying desmin, MyoD1, and myogenin-positive rhabdomyoblastic tumor"* (PMID 30287926). **The recruitment signal is unknown and entirely uninvestigated** — no chemokine, cytokine, or single-cell study of the IRMT microenvironment was retrieved. A plausible but untested hypothesis is that massive aneuploidy triggers an innate-immune / cGAS-STING-type response; **this is speculation, flagged as such.**
7. **Low mitotic activity plus fibrous encapsulation leads to** the clinical phenotype: a well-circumscribed, slowly growing, painless deep mass with indolent behaviour (Cloutier 2021: *"few, if any, mitotic figures"*).

**Branch point — malignant progression (minority of cases):**

8a. **Whole-genome duplication of the near-haploid genome leads to** a hyperdiploid but genome-wide LOH state (Arbajian 2018; Silva 2026).
8b. **Homozygous deletion/inactivation of *CDKN2A*/*CDKN2B* results in** loss of p16^INK4a^/p15^INK4b^ restraint on CDK4/6–RB, **which permits** cell-cycle re-entry and high proliferation. Dehner et al.: *"all but one displayed additional gains and losses involving loci containing oncogenes/tumor suppressor genes, most often CDKN2A and CDKN2B"* (PMID 36966552); Silva et al.: *"Complete CDKN2A loss and whole-genome duplication warrant consideration as progression-associated findings"* (PMID 42826567).
8c. **This leads to** overgrowth of monomorphic rhabdomyoblasts with diminution of the histiocytic infiltrate, high mitotic activity and necrosis — i.e. **rhabdomyosarcoma arising in IRMT**, **which results in** local recurrence and distant (predominantly pulmonary) metastasis.

### 6.2 Upstream vs downstream summary

- **Upstream / initiating:** near-haploidization; *NF1* loss.
- **Intermediate:** Ras/MAPK activation; arrested myogenic differentiation program; *TP53* loss as permissive.
- **Downstream / effector:** rhabdomyoblastic morphology; lymphohistiocytic recruitment; mass formation.
- **Progression module (separate, later):** whole-genome duplication + *CDKN2A/B* homozygous loss.

### 6.3 Checklist coverage

- **Molecular pathways:** RAS–MAPK (via neurofibromin loss) is the only pathway with direct genetic evidence. **No Wnt, mTOR, PI3K-AKT, or Hedgehog involvement has been reported in IRMT.** No KEGG/Reactome pathway curation specific to IRMT was retrieved.
- **Cellular processes:** cell-cycle dysregulation (via *TP53*, *CDKN2A/B*); arrested myogenic differentiation; chronic inflammation; aneuploidy tolerance. Apoptosis, autophagy, and senescence have **not** been studied in IRMT.
- **Protein dysfunction:** loss of function of neurofibromin (RasGAP), p53, p16/p15; no misfolding or aggregation mechanism described.
- **Metabolic changes:** **no data.** No metabolomic or metabolic-reprogramming study of IRMT was retrieved. The presence of foam cells indicates local lipid handling by macrophages but this is a stromal, not neoplastic, phenomenon.
- **Immune system involvement:** central to the phenotype but mechanistically uncharacterized (see step 6). This is **not** autoimmunity and **not** immunodeficiency; it is tumour-associated chronic inflammation. No ImmPort/IEDB data exist for this entity.
- **Tissue damage mechanisms:** histiocytic necrosis and cholesterol clefts are described in a subset (*"Focal calcification, cholesterol clefts, and histiocytic necrosis were noted in a subset of cases"* — Yang 2026); hemosiderin deposition and calcospherites are reported features. No oxidative stress, ischemia, or fibrosis mechanism has been investigated.
- **Biochemical abnormalities:** no enzyme deficiency, receptor defect, or channelopathy. No serum biochemical abnormality is described.
- **Molecular profiling:**
  - *Transcriptomics:* Arbajian 2018 mRNA-seq (ITGA7, MYF5, MYF6, MYOD1, MYOG, PAX7 upregulation). Hofvander et al. included soft tissue tumours in a 704-tumour RNA-seq study identifying transcriptomic subgroups correlating with genomic features and metastasis-free survival ([*Clin Cancer Res* 2026, PMID 41661217, doi:10.1158/1078-0432.ccr-25-3740](https://doi.org/10.1158/1078-0432.ccr-25-3740)) — IRMT-specific results from that paper were not individually retrieved.
  - *Proteomics / metabolomics / lipidomics:* **none published** (no PRIDE, MetaboLights, or LIPID MAPS dataset for IRMT retrieved).
  - *Genomic structural features:* near-haploidy ± WGD, as above; no dbVar/DGV entries.
- **Advanced technologies:** **No single-cell, spatial transcriptomic, multi-omics integration, or CRISPR/RNAi functional screen of IRMT exists** in the retrieved literature. The most advanced technology applied is **nanopore long-read sequencing with concurrent methylation calling** in a single case (Shiraishi 2026, PMID 42667331) and pathologist-initiated whole genome + transcriptome sequencing within a broader diagnostic cohort ([Vissers et al., *Genome Med* 2025, PMID 41053870, doi:10.1186/s13073-025-01534-5](https://doi.org/10.1186/s13073-025-01534-5)).

**Suggested ontology terms for this section:** `GO:0046580` (negative regulation of Ras protein signal transduction) — lost; `GO:0007265` (Ras protein signal transduction) — constitutively active; `GO:0035914` (skeletal muscle cell differentiation) — aberrant/arrested; `GO:0006954` (inflammatory response); `CL:0000235` (macrophage); `CL:0000517` (macrophage derived foam cell); `CL:0000647` (multinucleated giant cell); `CL:0000542` (lymphocyte); `CL:0000594` (skeletal muscle satellite cell, inferred cell of origin).

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary site:** deep soft tissue, usually **intramuscular**. Site distribution from the largest series ([Yang 2026, n=22, PMID 42746776](https://doi.org/10.1097/pai.0000000000001351)):

> *"The tumors were predominantly located in the deep soft tissues of the lower extremity (n=11, 50%), followed by the trunk (n=4, 18.2%), head and neck region (n=3, 13.6%), upper extremity (n=2, 9%), and abdomen/retroperitoneum (n=2, 9%)."*

Concordant distributions: Martinez 2019 — *"deep soft tissues of the trunk (N=4), lower limbs (N=4), and neck (N=2)"*; Michal 2020 — *"predilection for intramuscular sites of the lower limbs (n=4) and back (n=2)… the remaining 3 cases affected an unspecified skeletal muscle, lung, and omentum"*; Odate 2024 — *"deep soft tissues of lower limbs, head/neck, trunk wall, and retroperitoneum/pelvis."*

**UBERON terms:** `UBERON:0001134` (skeletal muscle tissue) — the tissue of origin and most common host site; `UBERON:0002103` (hindlimb) — the lower limb, most frequent location; `UBERON:0004463` (musculature of hindlimb stylopod) — thigh musculature specifically; `UBERON:0003898` (skeletal muscle tissue of trunk); `UBERON:0001737` (larynx) — single paediatric case; `UBERON:0002048` (lung) — the contested pulmonary variant; `UBERON:0003693` (retroperitoneal space).

**Specific anatomical sites documented in case reports:** distal sartorius muscle of the thigh ([Xu 2025, PMID 40128507](https://doi.org/10.1007/s12672-025-02189-9)); left sternocleidomastoid muscle (Shiraishi 2026); skull base to C2 paraspinal soft tissue (Rekhi 2023); left paraglottic space (Nadhirah 2025); buccal mucosa (intraoral ILMS, [AlAli 2024, PMID 39070420](https://pmc.ncbi.nlm.nih.gov/articles/PMC11283852/)); omentum (Michal 2020).

**Secondary organ involvement:** the **lung** is the dominant metastatic site, and only after rhabdomyosarcomatous progression — *"2 cases with rhabdomyosarcomatous transformation developed lung metastases"* (Yang 2026); one patient in Odate's series died of lung metastases.

**Body systems:** musculoskeletal (primary); respiratory (metastatic, and the contested primary pulmonary group).

### 7.2 Tissue and cell level

- **Tissue types affected:** skeletal (striated) muscle and surrounding fibroconnective tissue; a fibrous pseudocapsule containing lymphoid aggregates is characteristic (Martinez 2019: *"well-circumscribed, nodular masses, frequently surrounded by a fibrous capsule containing lymphoid aggregates and sometimes calcifications"*).
- **Neoplastic cell population:** rhabdomyoblast-like cells, spindled to epithelioid/rhabdoid, with eosinophilic cytoplasm and prominent nucleoli (`NCIT:C36744` Rhabdomyoblast is the available NCIt concept for this cell morphology). Cloutier 2021: *"variably pleomorphic tumor cells showing spindled and epithelioid to rhabdoid morphology, eosinophilic cytoplasm, and prominent nucleoli."*
- **Non-neoplastic cell populations (the defining infiltrate):** `CL:0000235` (macrophage) — CD163+/CD68+; `CL:0000517` (macrophage derived foam cell); `CL:0000647` (multinucleated giant cell) — Touton type; `CL:0000542` (lymphocyte). Martinez 2019 emphasized these are *"non-neoplastic histiocytes."*

### 7.3 Subcellular level

No IRMT-specific subcellular pathology has been described. By inference from the proteins involved: neurofibromin functions at `GO`-annotated cytoplasmic/membrane-proximal Ras-signalling sites and p53 in the nucleus — **but no IRMT-specific subcellular localization study was retrieved**, so no GO Cellular Component term is proposed with confidence.

### 7.4 Lateralization

**Unilateral and solitary** in all retrieved reports. No multifocal, bilateral, or symmetric presentation has been described. Note the Jokelainen NF1 case had synchronous but **different** tumours (IRMT + pheochromocytoma + pulmonary hamartoma), which is a syndromic multiplicity, not IRMT multifocality.

---

## 8. Temporal Development

### 8.1 Onset

- **Age:** adult-onset in the great majority. Median ages by series: 42 y (Yang, range 18–60), 43 y (Martinez, range 23–69), 50 y (Odate, range 23–80), 50 y at RMS diagnosis (Dehner), 36 y mean (Michal, range 25–54), 41 y pooled (Arbajian). **Paediatric cases exist but are exceptional** — the youngest reported is a 5-year-old boy, and the laryngeal case was an adolescent girl (Nadhirah 2025).
- **Onset pattern:** **insidious and chronic**. The mass is typically noticed incidentally or after months. Examples: *"a 3-month history of hoarseness"* (Nadhirah 2025); a one-year history of a neck lump enlarging over six months (Rekhi 2023); approximately one year of facial swelling with acceleration over four months (AlAli 2024). Kao's pulmonary cases presented as *"slow-growing well-defined nodules."*
- **Congenital/neonatal onset:** **not reported.**

### 8.2 Progression

- **Stages:** No AJCC-specific staging system exists for IRMT; it would be staged as a soft tissue sarcoma if malignant. The biologically meaningful stages described in the literature are:
  1. **Conventional IRMT** — low mitotic activity, dense histiocytes, near-haploid.
  2. **Atypical IRMT** — *"Three exhibited atypical histology with epithelioid or plump cells and mitotically active histiocytes"* (Odate 2024); Yang 2026 included one case with increased mitotic activity.
  3. **Rhabdomyosarcoma arising in IRMT** — Dehner et al. described three morphological routes: *"(1) overgrowth of monomorphic rhabdomyoblasts with diminished histiocytes, (2) monomorphic spindle cell morphology with variably pleomorphic rhabdomyoblasts and low mitotic activity, or (3) morphologically undifferentiated spindle cell and epithelioid sarcoma"* (PMID 36966552).
- **Progression rate:** **slow** for conventional IRMT; **rapid** after transformation. Dehner's RMS-progressed cohort had follow-up of median 11 months (range 4–163) with 5/6 developing distant metastases.
- **Course pattern:** **progressive but indolent**, not episodic or relapsing-remitting.
- **Duration:** a surgically curable lesion in most cases; Michal's long-term data (mean follow-up 10.6 years) show no recurrence in resected somatic soft tissue cases.

### 8.3 Patterns

- **Remission:** **treatment-induced only** (complete surgical excision). **No spontaneous regression has been reported.** One paediatric case was managed conservatively with a residual lesion and *"No disease progression was observed over a 4-year follow-up"* (Nadhirah 2025) — notable because it suggests residual disease need not progress rapidly in children, but it is a single observation.
- **Critical periods / intervention windows:** the operative window before transformation is the clinically meaningful one. Because transformation is associated with acquired *CDKN2A/B* loss and whole-genome duplication, complete excision of conventional IRMT is the intervention that forecloses that trajectory. Shiraishi et al. explicitly warned that *"Given the small tumor size, chemotherapy and radiotherapy were not administered; careful follow-up remains warranted"* (PMID 42667331), i.e. **size does not predict transformation risk**.

---

## 9. Inheritance and Population

### 9.1 Epidemiology

**No incidence or prevalence estimate exists.** No SEER, GBD, WHO, Orphanet prevalence class, or national registry figure for IRMT was retrieved, and none can be constructed reliably because (i) the entity was named only in 2021 and formally adopted by WHO in 2026, and (ii) legacy cases are coded as leiomyosarcoma or rhabdomyosarcoma.

What can be stated: the entity is **very rare**. Cumulative published experience, from the retrieved series, is on the order of **~120 cases** across all nomenclatures: Merchant 1995 (12 ILMS), Dal Cin 1998 (2), Arbajian 2018 (10 near-haploid confirmed, pooled with prior reports), Martinez 2019 (10 HRRMT), Michal 2020 (9), Cloutier 2021 (13), Kao 2022 (4 pulmonary, now contested), Sukhanova 2022 (2), Odate 2024 (13), Dehner 2023 (6 RMS-progressed), Yang 2026 (22), Silva 2026 (5), plus scattered single case reports. **These series overlap in part (consultation practices share cases), so this is an upper bound, not a count.** Cloutier et al. characterized ILMS as *"a very rare soft tissue tumor"*; Folpe's review calls them *"rare tumors."*

### 9.2 Inheritance and genetic epidemiology

- **Inheritance pattern:** **Not inherited.** IRMT is a somatic neoplasm; there is no Mendelian transmission of IRMT itself.
- **Germline predisposition:** **autosomal dominant via *NF1*** in the subset arising in neurofibromatosis type 1 patients (2/13 in Odate 2024; 2/5 in Silva 2026; the Jokelainen case). A single case had germline *MSH6* (autosomal dominant Lynch syndrome) (Sukhanova 2022).
- **Penetrance:** For NF1 carriers, IRMT is a **very low-penetrance** complication — it is not listed among the common NF1-associated tumours and the available data are case-level. No quantitative penetrance estimate exists.
- **Expressivity:** Variable at the histological level (spindled to pleomorphic 54.5%, monomorphic spindled 32%, spindled to epithelioid 13.6% — Yang 2026), but this is tumour heterogeneity, not Mendelian expressivity.
- **Genetic anticipation:** **Not applicable.**
- **Germline mosaicism:** **Not reported** for IRMT. (Mosaic/segmental NF1 is a known phenomenon in general but no IRMT case in a mosaic NF1 patient was retrieved.)
- **Founder effects / carrier frequency / consanguinity:** **No data; not applicable** to a somatic tumour. No population-specific IRMT variant has been described.

### 9.3 Population demographics

- **Sex ratio:** strongly **male-predominant**. Arbajian 2018: *"showing a male predominance (9:1)"*. Yang 2026: 20 M : 2 F (**10:1**). Martinez 2019: 9 M : 1 F. Cloutier 2021: *"the deep soft tissues of the extremities of young to middle-aged males."* **Exceptions:** Odate 2024 (7 M : 6 F) and Michal 2020 (5 M : 4 F) show near-parity, so the true ratio is uncertain and likely between 2:1 and 10:1.
- **Age distribution:** concentrated in the third-to-sixth decades; overall reported range **5 to 80 years**.
- **Ethnic / geographic distribution:** **No ethnic predilection has been reported.** Cases have been published from North America (Mayo Clinic/Stanford series), Europe (Sweden, Czechia, Germany, Finland, Spain), East Asia (Japan, Taiwan, China), India, Saudi Arabia, and Malaysia — i.e. **worldwide distribution without identified clustering**. No geographic variant distribution exists.

---

## 10. Diagnostics

Diagnosis is **histopathological, with immunohistochemical confirmation of skeletal-muscle differentiation and, ideally, molecular demonstration of near-haploidy**. There is no screening test, no serum biomarker, and no imaging signature.

### 10.1 Biopsy and pathology findings

**Gross / architecture:** well-circumscribed, often encapsulated nodular mass, median 6 cm (range 3–23 cm). A fibrous pseudocapsule with lymphoid aggregates, calcifications/calcospherites, and cholesterol clefts are characteristic (Martinez 2019; Yang 2026).

**Microscopic:** Cloutier 2021 (verbatim): *"all were well-circumscribed, often encapsulated, and showed a striking histiocyte-rich inflammatory infiltrate admixed with variably pleomorphic tumor cells showing spindled and epithelioid to rhabdoid morphology, eosinophilic cytoplasm, and prominent nucleoli, but few, if any, mitotic figures."*

**Critical diagnostic pitfall — overdiagnosis as rhabdomyosarcoma.** Yang et al. conclude: *"Correlation of clinical manifestations and morphologic features with ancillary studies is essential to avoid overdiagnosing IRMT as a high-grade rhabdomyosarcoma."* Chen et al. reported an IRMT with extensive necrosis *"initially overdiagnosed as rhabdomyosarcoma on needle biopsy"* ([*Int J Surg Pathol* 2026, PMID 41334782, doi:10.1177/10668969251391824](https://doi.org/10.1177/10668969251391824)); Xu et al. reported a thigh case where *"Ultrasound and magnetic resonance imaging (MRI) suggested rhabdomyosarcoma… However, histopathological analysis following surgical resection confirmed HRRMT"* (PMID 40128507).

### 10.2 Immunohistochemistry (the core diagnostic panel)

| Marker | Result in IRMT | Source |
|---|---|---|
| **Desmin** (`DES`, HGNC:2770) | **Positive, diffuse and strong** — most consistent marker | Yang 2026: *"all tumors exhibited diffuse and strong desmin expression"*; Cloutier 2021; Kao 2022 (desmin+ in all pulmonary cases) |
| **MyoD1** (`MYOD1`, HGNC:7611) | Positive, **variable** | Yang 2026: *"variable MyoD1 immunoreactivity"*; Cloutier 2021; Martinez 2019 |
| **Myogenin** (`MYOG`, HGNC:7612) | Positive but **often limited/focal** | Yang 2026: *"limited myogenin staining"*; Dehner 2023 |
| **PAX7** (`PAX7`, HGNC:8621) | Positive — **100% in Odate's series** (*"All cases were desmin and PAX7 positive"*) | Odate 2024; Cloutier 2021 |
| **α-SMA** | Positive | Cloutier 2021 |
| **h-caldesmon** (`CALD1`, HGNC:1441) | **Negative** — key discriminator from true leiomyosarcoma | Cloutier 2021: *"H-caldesmon expression was absent in all cases, using the specific h-CD antibody"*; Rekhi 2023 |
| **ALK** | **Negative** — excludes inflammatory myofibroblastic tumour | Rekhi 2023; AlAli 2024 |
| **S100 / SOX10** | **Negative** — excludes MPNST and melanoma | Rekhi 2023: *"Lack of S100P and SOX10 positivity ruled out an MPNST"* |
| **SMARCB1/INI1** | **Retained** — excludes epithelioid sarcoma / rhabdoid tumour | Rekhi 2023 |
| **CD68 / CD163** (`CD163`, HGNC:1631) | Highlight the **non-neoplastic** histiocytes | Rekhi 2023; Shiraishi 2026 (*"prominent CD163-positive histiocyte infiltration"*) |
| **p53** | Aberrant pattern in a subset, correlating with *TP53* mutation | Jokelainen 2024: *"a focal aberrant p53 expression pattern"* |

### 10.3 Genetic / molecular testing

**Recommended approach (synthesized from the literature; no formal society guideline for IRMT exists):**

1. **Copy-number analysis to demonstrate near-haploidy** — the single most specific test. Methods used successfully: **SNP array / chromosomal microarray** (OncoScan SNP assay, Cloutier 2021; CMA, Sukhanova 2022), **conventional karyotyping** (Dal Cin 1998; Cloutier 2021), **DNA methylation-array-derived copy number** (Odate 2024), and **nanopore long-read sequencing** (Shiraishi 2026).
2. **Targeted NGS panel** for *NF1*, *TP53*, *CDKN2A/CDKN2B*, *KRAS* — supports the diagnosis and, where *CDKN2A* is homozygously lost with whole-genome duplication, flags progression risk (Silva 2026).
3. ***MYOD1* L122R testing** — must be **negative**; a positive result reclassifies the case as spindle cell/sclerosing rhabdomyosarcoma, which is treated far more aggressively (Rekhi 2023).
4. **Fusion testing (RNA-seq / FISH)** — expected **negative**; useful to exclude ALK-rearranged IMT and fusion-driven spindle cell RMS.
5. **Whole genome ± transcriptome sequencing** — demonstrated diagnostic utility in difficult mesenchymal tumours generally (Vissers 2025, PMID 41053870); used in IRMT by Silva 2026.
6. **Mismatch-repair IHC / germline evaluation** — proposed after the germline *MSH6* case: Sukhanova et al. recommend *"mismatch repair protein screening in future cases"* (PMID 35655404). **This is a single-case-derived recommendation, not a guideline.**
7. **Clinical NF1 assessment** — given the NF1 association (Silva 2026; Jokelainen 2024), examining the patient for café-au-lait macules/neurofibromas and considering germline *NF1* testing is reasonable.

**Not useful / contraindicated as a stand-alone:** **DNA methylation classifier alone**. Shibayama et al. documented classifier misassignment to inflammatory myofibroblastic tumour and concluded *"An integrative histological and genetic approach is required for accurate diagnosis"* (PMID 37667209).

**Not applicable:** chromosomal microarray for germline indications, mitochondrial DNA testing, repeat expansion testing, newborn/carrier screening.

### 10.4 Omics-based and cytological diagnostics

- **Cytology:** Yamaguchi et al. described the FNA appearance — *"a characteristic biphasic pattern"* with atypical myogenic cells amid inflammatory cells, confirmed by desmin and MyoD1 ([*Diagn Cytopathol* 2026, PMID 42643025, doi:10.1002/dc.70203](https://doi.org/10.1002/dc.70203)).
- **Epigenomics:** methylation profiling as above (Odate 2024; Shiraishi 2026).
- **Transcriptomics:** diagnostic contribution demonstrated (Arbajian 2018; Vissers 2025).
- **Proteomics, metabolomics, liquid biopsy:** **no published application to IRMT.** No ctDNA or circulating-biomarker study exists.

### 10.5 Laboratory tests, biomarkers, imaging, functional tests

- **Laboratory tests:** **none diagnostic.** No LOINC-codable blood or urine test contributes. No serum biomarker exists.
- **Imaging:** **non-specific.** Reported appearances are of a well-circumscribed deep soft tissue mass. AlAli et al. (intraoral ILMS): *"a well-defined, soft tissue neoplasm that was hypointense in T1 and iso to hyperintense in T2 with evidence of contrast enhancement"* (PMID 39070420). Rekhi et al.: *"5.9 cm lesion extending from skull base to C2 vertebral level, abutting occipital bone"* (PMID 35642345). Xu et al.: *"5 × 6 cm well-circumscribed, painless mass"* on ultrasound and MRI, misinterpreted as rhabdomyosarcoma (PMID 40128507). **Imaging cannot distinguish IRMT from rhabdomyosarcoma or other deep soft tissue sarcomas** — this is a central practical point. No dedicated FDG-PET series for IRMT was retrieved.
- **Functional tests and electrophysiology:** **not applicable.**

### 10.6 Clinical criteria and differential diagnosis

There are **no formal diagnostic criteria** beyond the WHO morphological/immunophenotypic/genomic definition. The differential diagnosis, as documented in the retrieved literature:

| Mimic | Distinguishing features |
|---|---|
| **Spindle cell / sclerosing rhabdomyosarcoma** | The most important differential. Distinguished by *MYOD1* **L122R** mutation (absent in IRMT), higher mitotic activity, significant nuclear atypia, and absence of the dense histiocytic infiltrate (Rekhi 2023; Folpe 2025) |
| **Pleomorphic rhabdomyosarcoma** | Dehner 2023 explicitly flags that RMS arising in IRMT *"should be distinguished from other RMSs, particularly fusion-driven spindle cell RMS and pleomorphic RMS"* |
| **Inflammatory myofibroblastic tumour (IMT)** | **ALK negativity** in IRMT; IRMT expresses MyoD1/myogenin/PAX7 whereas IMT does not. Rekhi 2023: excluded because tumour cells *"displayed multifocal myoD1 and focal myogenin positivity"* and were *"negative for ALK overexpression."* Note the methylation classifier can wrongly suggest IMT (Shibayama 2023) |
| **Conventional leiomyosarcoma** | IRMT is **h-caldesmon negative** and expresses skeletal muscle markers (Cloutier 2021); LMS lacks near-haploidy |
| **Malignant peripheral nerve sheath tumour (MPNST)** | IRMT is S100/SOX10 negative (Rekhi 2023). Relevant because both can occur in NF1 |
| **Inflammatory ("inflammatory MFH") / undifferentiated pleomorphic sarcoma** | Historical misclassification resolved by myogenic IHC (Merchant 1995) |
| **Angiomatoid fibrous histiocytoma** | Listed as a differential; distinguished by desmin pattern and *EWSR1* fusion status (Nadhirah 2025) |
| **Rhabdomyoma** | IRMT has nuclear atypia and near-haploidy; rhabdomyoma does not (Martinez 2019 framed the entity as not corresponding to either rhabdomyoma or rhabdomyosarcoma) |
| **Pulmonary "inflammatory leiomyosarcoma"** | Kao et al. argue these are a **separate entity**: *"none demonstrated myogenin, MyoD1, or PAX7 expression"* and genomes were **diploid**, concluding they represent *"a distinct entity"* for which *"the inflammatory rhabdomyoblastic tumor designation is inappropriate"* (PMID 35175969). **This remains an unresolved controversy.** |

### 10.7 Screening

**No screening exists or is indicated.** IRMT is too rare for population screening, has no precursor lesion, and no asymptomatic-detection strategy has been proposed. For NF1 patients, no IRMT-specific surveillance protocol exists.

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality

**No 5-year or 10-year survival rate has been published** (no SEER or registry data). Outcome data are entirely from case series:

| Series | n | Follow-up | Outcome |
|---|---|---|---|
| Martinez 2019 (HRRMT) | 10 (9 with follow-up) | median 9 mo, mean 23 mo, range 3–124 mo | *"all patients were alive and without disease; no local recurrences or distant metastases occurred"* |
| Michal 2020 | 9 (8 with follow-up) | **mean 10.6 years** (range 0.5–22) | *"None of the 5 patients with somatic soft tissue tumors (and follow-up longer than 1.5 years) had either recurrence or metastasis."* The omental tumour *"spread locally within the abdominal cavity, but the patient has been free of disease 7 years after treatment"* |
| Cloutier 2021 | 13 | — | *"exhibited indolent behavior"* |
| Kao 2022 (pulmonary) | 4 | — | *"favorable postoperative outcomes"* |
| Odate 2024 | 13 | **median 43 mo** | *"all 11 IRMTs without malignant progression exhibited indolent behavior"*; 2 progressed to RMS, **1 died of lung metastases** |
| Yang 2026 | 22 | median 17.5 mo (range 3–77) | 2 with rhabdomyosarcomatous transformation developed lung metastases; *"the remaining patients remained disease-free following complete surgical resection"* |
| **Dehner 2023 (RMS arising in IRMT)** | 6 | median 11 mo (range 4–163) | **1 died of disease, 4 alive with metastatic disease, 1 no evidence of disease**; *"local recurrence and distant metastases in 1 and 5 of 6 patients, respectively"* |

**Summary:** conventional IRMT has an **excellent prognosis with complete excision** — effectively no deaths attributable to non-transformed IRMT in the retrieved literature. Once rhabdomyosarcomatous progression occurs, prognosis is **poor**, with ~83% developing distant metastases in the only dedicated series.

**Life expectancy and disease-specific mortality:** no formal estimate exists; mortality is confined to transformed cases.

### 11.2 Morbidity and function

- **Disability outcomes:** no ICF-coded or disability-registry data. Morbidity derives from deep soft-tissue resection and, in transformed cases, metastatic disease and its treatment.
- **Quality-of-life measures:** **none published** (no EQ-5D, SF-36, or PROMIS study of IRMT).

### 11.3 Complications

- **Rhabdomyosarcomatous transformation** — the principal complication, occurring in **~14–15%** of series cases (3/22 Yang; 2/13 Odate).
- **Pulmonary metastasis** — follows transformation.
- **Local recurrence** — rare; 1/6 in the transformed cohort (Dehner 2023); none in Martinez, Michal, Odate (non-progressed) or Yang (non-progressed).
- **Local intra-abdominal spread** — reported once, for an omental tumour, without eventual disease (Michal 2020).

### 11.4 Prognostic factors and biomarkers

| Factor | Direction | Evidence |
|---|---|---|
| **Homozygous *CDKN2A* (± *CDKN2B*) loss** | **Adverse** — progression-associated | Dehner 2023 (*"most often CDKN2A and CDKN2B"*); Silva 2026: *"Complete CDKN2A loss and whole-genome duplication warrant consideration as progression-associated findings requiring validation in larger cohorts"* |
| **Whole-genome duplication / hyperdiploid conversion of the near-haploid genome** | **Adverse** | Silva 2026; Arbajian 2018 |
| **High mitotic activity, necrosis, loss of the histiocytic infiltrate, monomorphic rhabdomyoblast overgrowth** | **Adverse** — morphological markers of transformation | Dehner 2023; WHO 2026 (*"high mitotic activity and often necrosis"*) |
| ***TP53*** **mutation / aberrant p53 IHC** | Probably adverse; present in both conventional and transformed tumours, so **not a reliable discriminator** | Odate 2024; Shiraishi 2026; Jokelainen 2024 |
| **Small tumour size** | **Does NOT guarantee indolence** | Shiraishi 2026: *"Given the small tumor size, chemotherapy and radiotherapy were not administered; careful follow-up remains warranted"* |
| **Complete surgical resection** | **Favourable** | Yang 2026; Martinez 2019 |

**Caveat on all prognostic data:** follow-up in most series is short (median 9–43 months) relative to a tumour whose transformation can occur after many years (Dehner's range extended to 163 months). The true transformation rate is therefore **probably underestimated**.

---

## 12. Treatment

**There is no clinical practice guideline, no randomized trial, and no prospective study of IRMT.** Everything below is derived from retrospective case series. A ClinicalTrials.gov API query for "inflammatory rhabdomyoblastic tumor" returned **zero studies**; a query for "inflammatory leiomyosarcoma" as a condition returned only three non-specific records (the Sanford rare-disease registry **NCT01793168**; an EBV expanded-access protocol **NCT02822495**, no longer available; and the paediatric non-rhabdomyosarcoma soft tissue sarcoma study **NCT06239272**, in which generic leiomyosarcoma is an eligible histology). **No IRMT-specific trial exists.**

### 12.1 Surgical and interventional (the mainstay)

- **Complete surgical excision / wide local excision** — `NCIT:C94441` (Wide Local Excision). This is the definitive and usually sole treatment. Martinez 2019: *"all patients received wide excision"*; Yang 2026: patients *"remained disease-free following complete surgical resection"*; Nadhirah 2025: *"Most of the cases were treated with wide local excision alone."*
- For transformed disease, Dehner 2023 reported *"complete surgical resection (4 patients)"* within a multimodality approach.

### 12.2 Radiotherapy

- **Adjuvant radiation therapy** — `NCIT:C15313` (Radiation Therapy). Used **selectively**. Martinez 2019: *"four patients also received adjuvant radiotherapy"*; Rekhi 2023: the patient *"underwent adjuvant radiation therapy"* and was disease-free at 12 months. Nadhirah 2025 states the role *"is debatable, reserved for positive margins or malignant transformation."*

### 12.3 Chemotherapy

- `NCIT:C15632` (Chemotherapy). **Generally not given for conventional IRMT.** Martinez 2019: *"none received chemotherapy."* Xu 2025: *"The patient did not undergo postoperative radiotherapy or chemotherapy, and no recurrence was observed during six months of follow-up."* Shiraishi 2026 withheld both chemotherapy and radiotherapy.
- **For rhabdomyosarcoma arising in IRMT, multimodality therapy is used:** Dehner 2023 — *"Therapy included complete surgical resection (4 patients) and adjuvant/neoadjuvant chemo/radiotherapy (6 patients)."* **No specific agents or regimens are named in the retrieved abstracts**, and no response-rate data exist.

### 12.4 Targeted, immuno-, gene, cell, and RNA therapies

**None established; none reported in any patient.**

- **Biologically rational but entirely untested:** because the driver lesion is *NF1* loss causing Ras–MAPK activation, **MEK inhibition** (e.g. selumetinib, `NCIT:C66939`, an approved agent for NF1-associated plexiform neurofibroma) is a mechanistically coherent hypothesis. **I found no report of MEK inhibitor use, response, or trial in IRMT.** This is stated as a hypothesis, not a recommendation.
- **Gene therapy, cell therapy (CAR-T, stem cell transplant), RNA-based therapies (ASO/siRNA/mRNA), checkpoint inhibitors, monoclonal antibodies:** no reports, no rationale published for IRMT.
- **Pharmacogenomics:** no PharmGKB/CPIC guidance applicable to this entity.

### 12.5 Supportive, rehabilitative care

No IRMT-specific literature. Standard post-sarcoma-resection physiotherapy principles would apply after deep intramuscular resection; **this is an inference, not a retrieved recommendation.**

### 12.6 Treatment strategy and algorithm

Synthesized from the series (no formal algorithm exists):

1. **Core-needle biopsy** → beware overdiagnosis as high-grade RMS (Chen 2026; Yang 2026).
2. **Full IHC panel + copy-number/NGS** to establish IRMT and exclude spindle cell/sclerosing RMS (*MYOD1* L122R), IMT (ALK), MPNST (S100/SOX10), LMS (h-caldesmon).
3. **Complete surgical excision with negative margins** — definitive treatment for conventional IRMT.
4. **Consider adjuvant radiotherapy** only for positive margins or transformed disease.
5. **Withhold chemotherapy** for conventional IRMT.
6. **If rhabdomyosarcomatous transformation** (high mitotic rate, necrosis, monomorphic rhabdomyoblast overgrowth, *CDKN2A* homozygous loss, whole-genome duplication): treat as a soft tissue sarcoma with multimodality therapy.
7. **Long-term surveillance** irrespective of size — justified by transformation at up to 163 months in Dehner's series and by Shiraishi's explicit caution.
8. **Assess for NF1** clinically; consider mismatch-repair IHC per Sukhanova's suggestion.

### 12.7 Treatment outcomes and adverse events

- **Response rates:** not measurable — treatment is surgical and essentially curative for conventional IRMT.
- **Adverse events:** **no IRMT-specific FAERS or trial safety data exist.** Adverse events would be those of soft tissue sarcoma surgery and, where used, radiotherapy/chemotherapy generally.

---

## 13. Prevention

**No prevention exists for IRMT, at any level.** This section is substantively empty, and the emptiness is itself the finding.

- **Primary prevention:** none. The initiating event (near-haploidization) is a stochastic genomic catastrophe with no known modifiable exposure. No risk factor is modifiable.
- **Secondary prevention (early detection):** no screening test, no precursor lesion, no population or targeted screening programme. Early detection is incidental.
- **Tertiary prevention (preventing complications):** the only effective measure is **complete surgical excision**, which removes the substrate for rhabdomyosarcomatous transformation, plus **long-term clinical and imaging surveillance**. Shiraishi et al.: *"careful follow-up remains warranted."* No surveillance interval has been validated.
- **Immunization:** not applicable — no infectious etiology.
- **Genetic screening / counselling:** not applicable for IRMT itself (somatic). Where IRMT arises in a patient with clinical NF1, standard NF1 genetic counselling applies — but **no IRMT-specific risk figure can be given to an NF1 family**, because penetrance is unquantified. Where germline *MSH6* is found, standard Lynch syndrome counselling and cascade testing would apply (Sukhanova 2022) — this rests on a single case.
- **Prenatal/preimplantation testing, newborn screening, carrier screening:** not applicable.
- **Behavioural, public health, and environmental interventions:** no basis for any.
- **Prophylaxis:** none.

---

## 14. Other Species / Natural Disease

- **Taxonomy:** The only species in which IRMT is documented is **`NCBITaxon:9606` (Homo sapiens)**.
- **Natural disease in other species:** **No naturally occurring animal counterpart of IRMT has been reported.** Targeted searches of the veterinary literature and OMIA returned no entry for inflammatory rhabdomyoblastic tumor, histiocyte-rich rhabdomyoblastic tumor, or inflammatory leiomyosarcoma in any non-human species. Rhabdomyosarcoma in general is recognized in domestic animals, but no near-haploid, histiocyte-rich, *NF1*-driven analogue has been described.
- **Breed:** not applicable — no VBO-codable breed predisposition exists.
- **Orthologous genes:** *NF1*, *TP53*, *CDKN2A*, *KRAS*, *MYOD1*, *MYOG*, *PAX7*, *MYF5*, *MYF6*, and *DES* all have well-conserved vertebrate orthologues. **I did not retrieve specific NCBI Gene IDs for the non-human orthologues in this session and therefore do not list them.**
- **Comparative pathology:** no comparative studies exist.
- **Evolutionary conservation of mechanism:** The *NF1*–Ras–MAPK axis and the MyoD/Myf5/MyoG/Pax7 myogenic regulatory network are deeply conserved across vertebrates, so the *mechanistic components* are conserved even though the *disease* is not described outside humans. **Near-haploidization as a tumour mechanism has not been described in animal neoplasia in any source retrieved here.**
- **Zoonotic potential / cross-species transmission:** **not applicable** — this is a sporadic somatic neoplasm, not transmissible.

---

## 15. Model Organisms

**There is no model system for IRMT.** This is a genuine and important gap.

- **Mammalian models:** **None.** No knockout, knock-in, conditional, transgenic, or humanized mouse model of IRMT exists. No MGI/IMPC/KOMP IRMT model was retrieved. Note that *Nf1* conditional-knockout mice exist for NF1 research broadly, but **no published mouse recapitulates IRMT**, and the near-haploid genome — the entity's defining feature — has no obvious engineering strategy.
- **Invertebrate models (Drosophila, C. elegans), zebrafish, yeast:** **None.**
- **Cell lines, organoids, iPSCs, xenografts:** **None identified.** A targeted search for IRMT with "cell line," "xenograft," "mouse model," or "organoid" returned only a conference abstract compilation (33rd European Congress of Pathology, PMID 34448894) with no IRMT model. **No Cellosaurus or ATCC IRMT line was retrieved.**
- **Induced models (drug, surgical, environmental):** **None**, and none plausible given the unknown initiating mechanism.
- **Consequence for the field:** every mechanistic statement in Section 6 downstream of the genomic data is **inferential**. There is no system in which to test whether MEK inhibition, CDK4/6 inhibition, or macrophage-targeting would work, and no platform for studying how near-haploidization arises or why chromosomes 5 and 22 are retained. **Establishing a near-haploid, NF1-null myogenic model is the single highest-value unmet research need for this entity.**
- **Model databases:** MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, MMRRC — **no IRMT entries retrieved from any.**

---

## Appendix A — Consolidated Ontology Term Suggestions

| Domain | CURIE | Label | Applicability |
|---|---|---|---|
| Disease | `MONDO:0003347` | inflammatory leiomyosarcoma | Legacy/superseded mapping; definition is biologically outdated |
| Disease (parent) | `MONDO:0002848` | skeletal muscle neoplasm | Proposed `skos:broadMatch` pending a new MONDO term |
| Disease (related) | `MONDO:0002847` | skeletal muscle cancer | For transformed cases |
| Disease (related) | `MONDO:0005212` | rhabdomyosarcoma | For RMS arising in IRMT |
| Disease (NCIt) | `NCIT:C27495` | Inflammatory Leiomyosarcoma | Legacy; no IRMT concept exists in NCIt |
| Phenotype | `HP:0030448` | Soft tissue sarcoma | Core presentation |
| Phenotype | `HP:0009728` | Neoplasm of striated muscle | Lineage-appropriate |
| Phenotype | `HP:0100242` | Sarcoma | Broad |
| Phenotype | `HP:0002859` | Rhabdomyosarcoma | Progression event |
| Phenotype | `HP:6000840` | Localized soft-tissue swelling on extremity | Commonest presentation |
| Phenotype | `HP:0001609` | Hoarse voice | Laryngeal case |
| Process (lost) | `GO:0046580` | negative regulation of Ras protein signal transduction | Lost with neurofibromin |
| Process (activated) | `GO:0007265` | Ras protein signal transduction | Constitutive (inferred) |
| Process | `GO:0035914` | skeletal muscle cell differentiation | Aberrant/arrested program |
| Process | `GO:0006954` | inflammatory response | The defining infiltrate |
| Cell | `CL:0000235` | macrophage | CD68+/CD163+ infiltrate |
| Cell | `CL:0000517` | macrophage derived foam cell | Foamy macrophages |
| Cell | `CL:0000647` | multinucleated giant cell | Touton-type giant cells |
| Cell | `CL:0000542` | lymphocyte | Lymphoid aggregates |
| Cell | `CL:0000594` | skeletal muscle satellite cell | Hypothesized cell of origin (inferred) |
| Anatomy | `UBERON:0001134` | skeletal muscle tissue | Tissue of origin / host |
| Anatomy | `UBERON:0002103` | hindlimb | Lower limb — 50% of cases |
| Anatomy | `UBERON:0004463` | musculature of hindlimb stylopod | Thigh musculature |
| Anatomy | `UBERON:0003898` | skeletal muscle tissue of trunk | 18.2% of cases |
| Anatomy | `UBERON:0001737` | larynx | Single paediatric case |
| Anatomy | `UBERON:0002048` | lung | Metastatic site; contested primary variant |
| Anatomy | `UBERON:0003693` | retroperitoneal space | Minority site |
| Gene | `HGNC:7765` | NF1 | Principal driver |
| Gene | `HGNC:11998` | TP53 | Co-driver |
| Gene | `HGNC:1787` / `HGNC:1788` | CDKN2A / CDKN2B | Progression |
| Gene | `HGNC:6407` | KRAS | Rare alternative |
| Gene | `HGNC:11100` | SMARCA4 | Single subclonal report |
| Gene | `HGNC:7329` | MSH6 | Single germline report |
| Gene (diagnostic IHC) | `HGNC:2770` (DES), `HGNC:7611` (MYOD1), `HGNC:7612` (MYOG), `HGNC:8621` (PAX7), `HGNC:1441` (CALD1), `HGNC:1631` (CD163) | — | Immunophenotype panel |
| Gene (expression signature) | `HGNC:6143` (ITGA7), `HGNC:7565` (MYF5), `HGNC:7566` (MYF6) | — | Arbajian 2018 signature |
| Intervention | `NCIT:C94441` | Wide Local Excision | Mainstay |
| Intervention | `NCIT:C15313` | Radiation Therapy | Selective adjuvant |
| Intervention | `NCIT:C15632` | Chemotherapy | Transformed disease only |
| Intervention (hypothetical) | `NCIT:C66939` | Selumetinib | Mechanistic rationale only; **no clinical evidence in IRMT** |
| Species | `NCBITaxon:9606` | Homo sapiens | Only affected species |
| Cell morphology | `NCIT:C36744` | Rhabdomyoblast | Neoplastic cell type |

---

## Appendix B — Key References

1. **Hornick JL, Bovée JVMG, Antonescu CR, et al.** The 2026 World Health Organization Classification of Tumors of Soft Tissue and Bone: 6th Edition. *Am J Surg Pathol.* 2026;50(12):e48–e64. **PMID 42839882**, doi:10.1097/PAS.0000000000002624. https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349
2. **Cloutier JM, Charville GW, Mertens F, Sukov W, Fritchie K, Perry KD, Edgar M, Rowsey RA, Folpe AL.** "Inflammatory Leiomyosarcoma" and "Histiocyte-rich Rhabdomyoblastic Tumor": a clinicopathological, immunohistochemical and genetic study of 13 cases, with a proposal for reclassification as "Inflammatory Rhabdomyoblastic Tumor." *Mod Pathol.* 2021;34:758–769. **PMID 33318583**, doi:10.1038/s41379-020-00703-8
3. **Arbajian E, Köster J, Vult von Steyern F, Mertens F.** Inflammatory leiomyosarcoma is a distinct tumor characterized by near-haploidization, few somatic mutations, and a primitive myogenic gene expression signature. *Mod Pathol.* 2018;31:93–100. **PMID 28884746**, doi:10.1038/modpathol.2017.113
4. **Martinez AP, Fritchie KJ, Weiss SW, Agaimy A, Haller F, Huang HY, Lee S, Bahrami A, Folpe AL.** Histiocyte-rich rhabdomyoblastic tumor: rhabdomyoma, rhabdomyosarcoma, or rhabdomyoblastic tumor of uncertain malignant potential? *Mod Pathol.* 2019;32:446–457. **PMID 30287926**, doi:10.1038/s41379-018-0145-0
5. **Michal M, Rubin BP, Kazakov DV, et al.** Inflammatory leiomyosarcoma shows frequent co-expression of smooth and skeletal muscle markers supporting a primitive myogenic phenotype: a report of 9 cases with a proposal for reclassification as low-grade inflammatory myogenic tumor. *Virchows Arch.* 2020. **PMID 32078043**, doi:10.1007/s00428-020-02774-z
6. **Dehner CA, Geiersbach K, Rowsey R, Murugan P, Broski SM, Meis JM, Rosenberg AE, Folpe AL.** Rhabdomyosarcoma Arising in Inflammatory Rhabdomyoblastic Tumor: A Genetically Distinctive Subtype of Rhabdomyosarcoma. *Mod Pathol.* 2023;36:100131. **PMID 36966552**, doi:10.1016/j.modpat.2023.100131
7. **Odate T, Satomi K, Kubo T, et al. (Yoshida A, senior author).** Inflammatory Rhabdomyoblastic Tumor: Clinicopathologic and Molecular Analysis of 13 Cases. *Mod Pathol.* 2024;37:100359. **PMID 37871654**, doi:10.1016/j.modpat.2023.100359
8. **Yang Y, Yuan J, Zhu P, Wang J.** Inflammatory Rhabdomyoblastic Tumor: A Clinicopathological and Immunohistochemical Study of 22 Cases. *Appl Immunohistochem Mol Morphol.* 2026. **PMID 42746776**, doi:10.1097/pai.0000000000001351
9. **Silva TM, Sesé M, Magallón-Lorenz M, et al.** Inflammatory rhabdomyoblastic tumor: Clinicopathologic and genomic features, association with neurofibromatosis type 1, and progression to rhabdomyosarcoma. *Pathol Res Pract.* 2026;156700. **PMID 42826567**, doi:10.1016/j.prp.2026.156700
10. **Folpe AL.** Inflammatory rhabdomyoblastic tumor: A review and update. *Semin Diagn Pathol.* 2025;150917. **PMID 40411937**, doi:10.1016/j.semdp.2025.150917
11. **Michal M.** Inflammatory Rhabdomyoblastic Tumor: From a Nebulous Smooth Muscle Neoplasm to a Novel Skeletal Muscle Tumor Subtype. *Surg Pathol Clin.* 2024. **PMID 38278608**, doi:10.1016/j.path.2023.06.008
12. **Sukhanova M, et al.** Inflammatory leiomyosarcoma/rhabdomyoblastic tumor: A report of two cases with novel genetic findings. *Genes Chromosomes Cancer.* 2022;61:634–640. **PMID 35655404**, doi:10.1002/gcc.23072. https://pmc.ncbi.nlm.nih.gov/articles/PMC9545443/
13. **Kao YC, Kuo CT, Kuo PY, Huang HY, Lu TP, Hsieh TH, Fletcher CDM, Lee JC.** Pulmonary "Inflammatory Leiomyosarcomas" Are Indolent Tumors With Diploid Genomes and No Convincing Rhabdomyoblastic Differentiation. *Am J Surg Pathol.* 2022;46(3):424–433. **PMID 35175969**, doi:10.1097/PAS.0000000000001804
14. **Dal Cin P, Sciot R, Fletcher CD, et al.** Inflammatory leiomyosarcoma may be characterized by specific near-haploid chromosome changes. *J Pathol.* 1998;185(1):112–115. **PMID 9713368**
15. **Merchant W, Calonje E, Fletcher CD.** Inflammatory leiomyosarcoma: a morphological subgroup within the heterogeneous family of so-called inflammatory malignant fibrous histiocytoma. *Histopathology.* 1995;27(6):525–532. **PMID 8838332**, doi:10.1111/j.1365-2559.1995.tb00323.x
16. **Jokelainen O, Myllykangas H, Rajala K, Marttila J, Sironen R.** Inflammatory rhabdomyoblastic tumor, pheochromocytoma, and pulmonary hamartoma in a patient with neurofibromatosis type 1: a case report. *Diagn Pathol.* 2024;19:81. **PMID 38862977**, doi:10.1186/s13000-024-01503-3
17. **Shibayama T, et al.** Pulmonary inflammatory leiomyosarcoma represents a potential diagnostic pitfall of DNA methylation-based classification of sarcomas: a case report. *BMC Pulm Med.* 2023. **PMID 37667209**, doi:10.1186/s12890-023-02624-z
18. **Shiraishi K, et al.** Inflammatory Rhabdomyoblastic Tumor with Malignant Progression of the Neck: Unique Copy Number Profile Identified by Nanopore Sequencing. *Head Neck Pathol.* 2026. **PMID 42667331**, doi:10.1007/s12105-026-01960-w
19. **Rekhi B, et al.** A Rare Case of A Low-Grade Inflammatory Leiomyosarcoma/Histiocyte-Rich Rhabdomyoblastic Tumor in the Neck of An Adolescent Male. *Turk Patoloji Derg.* 2023. **PMID 35642345**, doi:10.5146/tjpath.2022.01577. https://pmc.ncbi.nlm.nih.gov/articles/PMC10518194/
20. **Nadhirah MS, et al.** First case of a pediatric laryngeal inflammatory rhabdomyoblastic tumor. *Front Pediatr.* 2025. **PMID 40567521**, doi:10.3389/fped.2025.1489754. https://pmc.ncbi.nlm.nih.gov/articles/PMC12187773/
21. **Xu T, et al.** Histiocyte-rich rhabdomyoblastic tumor easily misdiagnosed as rhabdomyosarcoma: a case report. *Discov Oncol.* 2025. **PMID 40128507**, doi:10.1007/s12672-025-02189-9
22. **Chen M, et al.** Inflammatory Rhabdomyoblastic Tumor With Extensive Necrosis and Overdiagnosis in Biopsy Specimens. *Int J Surg Pathol.* 2026. **PMID 41334782**, doi:10.1177/10668969251391824
23. **Yamaguchi Y, et al.** Cytologic Features of Inflammatory Rhabdomyoblastic Tumor Using Conventional and Liquid-Based Cytology Preparations. *Diagn Cytopathol.* 2026. **PMID 42643025**, doi:10.1002/dc.70203
24. **AlAli MM, et al.** Intraoral Inflammatory Leiomyosarcoma: A Case Report and Literature Review. *Cureus.* 2024. **PMID 39070420**, doi:10.7759/cureus.63399. https://pmc.ncbi.nlm.nih.gov/articles/PMC11283852/
25. **Vissers JHA, et al.** Pathologist-initiated whole genome and transcriptome sequencing demonstrates diagnostic utility in resolving difficult-to-diagnose tumors. *Genome Med.* 2025. **PMID 41053870**, doi:10.1186/s13073-025-01534-5
26. **Hofvander J, et al.** Transcriptomic Subgroups in Soft Tissue Tumors Correlate with Morphologic Subtype, Genomic Features, and Outcome. *Clin Cancer Res.* 2026. **PMID 41661217**, doi:10.1158/1078-0432.CCR-25-3740
27. **Monarch Initiative / dismech issue #19558** — "Curate inflammatory rhabdomyoblastic tumor (no MONDO term)." https://github.com/monarch-initiative/dismech/issues/19558

---

## Appendix C — Explicit Evidence Gaps

For knowledge-base curation, the following are **confirmed absent** from the retrieved literature rather than merely unsearched:

| Gap | Status |
|---|---|
| Dedicated MONDO term | Absent; curation issue open |
| Dedicated NCIt concept for IRMT | Absent (NCIt v26.11e) |
| Verified ICD-10/ICD-11/ICD-O code for IRMT specifically | Not verified; legacy leiomyosarcoma codes reported but unconfirmed |
| Incidence / prevalence figures | None published |
| 5-year or 10-year survival rates | None published |
| Quality-of-life / PRO data | None published |
| Serum or circulating biomarkers | None exist |
| Disease-specific imaging signature | None; imaging is non-discriminating |
| Prospective trials, treatment guidelines | None; ClinicalTrials.gov returns zero IRMT studies |
| Targeted therapy evidence (incl. MEK inhibition) | None; rationale only |
| Proteomics, metabolomics, lipidomics | None |
| Single-cell, spatial, CRISPR/RNAi functional data | None |
| Any animal model, cell line, organoid, or xenograft | None |
| Natural disease in non-human species | None reported |
| Environmental, lifestyle, infectious etiology | None identified |
| Protective factors, gene–environment interactions | None identified |
| Prevention or screening strategy | None exists |
| ClinVar/COSMIC/gnomAD records specific to IRMT variants | Not retrieved in this session |

**Evidence-type distribution across this report:** all clinical, phenotypic, prognostic, and treatment content is **human clinical** (retrospective case series and case reports, evidence level IV). All genomic content is **human tumour tissue** (karyotype, SNP array, methylation array, targeted NGS, WGS, nanopore). Mechanistic steps 2, 3, and 6 of the causal chain are **inferential/computational extrapolation from canonical gene function**, with no model-organism or in vitro corroboration available for this entity.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 61 |
| Resolved | 59 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| References weighed for topical relevance | 59 |
| On topic | 20 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/(sici)1096-9896(199805)185:1%3C112::aid-path54%3E3.0.co;2-u` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/(sici` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 16 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 33 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 30 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0003347` (3 mentions) - the report calls it "Disease"; MONDO calls it **inflammatory leiomyosarcoma**
- `MONDO:0002848` (3 mentions) - the report calls it "Disease (parent)"; MONDO calls it **skeletal muscle neoplasm**
- `NCIT:C27495` (2 mentions) - the report calls it "Disease (NCIt)"; NCIT calls it **Inflammatory Leiomyosarcoma**
- `HP:0030448` (3 mentions) - the report calls it "Clinical sign", "Phenotype"; HP calls it **Soft tissue sarcoma**
- `HP:0009728` (2 mentions) - the report calls it "Phenotype"; HP calls it **Neoplasm of striated muscle**
- `HP:0100242` (2 mentions) - the report calls it "Phenotype"; HP calls it **Sarcoma**
- `HP:6000840` (2 mentions) - the report calls it "Phenotype"; HP calls it **Localized soft-tissue swelling on extremity**
- `HP:0001609` (2 mentions) - the report calls it "Phenotype"; HP calls it **Hoarse voice**
- `HP:0002859` (2 mentions) - the report calls it "Phenotype"; HP calls it **Rhabdomyosarcoma**
- `CL:0000594` (3 mentions) - the report calls it "Cell"; CL calls it **skeletal muscle satellite cell**
- `GO:0046580` (3 mentions) - the report calls it "Process (lost)"; GO calls it **negative regulation of Ras protein signal transduction**
- `GO:0007265` (3 mentions) - the report calls it "Process (activated)"; GO calls it **Ras protein signal transduction**
- `GO:0035914` (3 mentions) - the report calls it "Process"; GO calls it **skeletal muscle cell differentiation**
- `CL:0000235` (4 mentions) - the report calls it "Cell"; CL calls it **macrophage**
- `CL:0000517` (4 mentions) - the report calls it "Cell"; CL calls it **macrophage derived foam cell**
- `CL:0000647` (4 mentions) - the report calls it "Cell"; CL calls it **multinucleated giant cell**
- `CL:0000542` (4 mentions) - the report calls it "Cell"; CL calls it **lymphocyte**
- `GO:0006954` (3 mentions) - the report calls it "Process"; GO calls it **inflammatory response**
- `UBERON:0001134` (2 mentions) - the report calls it "Anatomy"; UBERON calls it **skeletal muscle tissue**
- `UBERON:0002103` (2 mentions) - the report calls it "Anatomy"; UBERON calls it **hindlimb**
- `UBERON:0004463` (2 mentions) - the report calls it "Anatomy"; UBERON calls it **musculature of hindlimb stylopod**
- `UBERON:0003898` (2 mentions) - the report calls it "Anatomy"; UBERON calls it **skeletal muscle tissue of trunk**
- `UBERON:0001737` (2 mentions) - the report calls it "Anatomy"; UBERON calls it **larynx**
- `UBERON:0002048` (2 mentions) - the report calls it "Anatomy"; UBERON calls it **lung**
- `UBERON:0003693` (2 mentions) - the report calls it "Anatomy"; UBERON calls it **retroperitoneal space**
- `NCIT:C36744` (2 mentions) - the report calls it "Cell morphology"; NCIT calls it **Rhabdomyoblast**
- `NCIT:C15632` (2 mentions) - the report calls it "Intervention"; NCIT calls it **Chemotherapy**
- `NCIT:C66939` (2 mentions) - the report calls it "Intervention (hypothetical)"; NCIT calls it **Selumetinib**
- `MONDO:0002847` (1 mention) - the report calls it "Disease (related)"; MONDO calls it **skeletal muscle cancer**
- `MONDO:0005212` (1 mention) - the report calls it "Disease (related)"; MONDO calls it **rhabdomyosarcoma**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:9606` (3 mentions) - the report calls it "Species"; NCBITaxon calls it **Homo sapiens**
- `NCIT:C94441` (2 mentions) - the report calls it "Intervention"; NCIT calls it **Wide Local Excision**, and lists "Wide Resection" among its other names
- `NCIT:C15313` (2 mentions) - the report calls it "Intervention"; NCIT calls it **Radiation Therapy**, and lists "Irradiation" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:7765` - called "NF1", "Gene"
- `HGNC:11998` - called "TP53", "Gene"
- `HP:0030448` - called "Clinical sign", "Phenotype"
- `HGNC:6407` - called "KRAS", "Gene"
- `HGNC:11100` - called "SMARCA4", "Gene"
- `HGNC:7329` - called "MSH6", "Gene"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:64720` (1 mention)