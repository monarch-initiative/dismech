---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-30T16:55:04.222554'
end_time: '2026-12-30T17:09:31.796495'
duration_seconds: 867.57
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Severe Congenital Neutropenia 10, Autosomal Recessive
  mondo_id: MONDO:0957809
  category: Mendelian
  causal_genes: SRP68
  omim_id: OMIM:620534
  synonyms: SCN10; SRP68 deficiency; SRP68-related severe congenital neutropenia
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
  - claude-haiku-5-5
  - claude-opus-4-8
  - claude-opus-5-6
  web_search_requests: 11
  num_turns: 30
  total_cost_usd: 3.0902921350000003
  session_id: 396d4d02-0c8c-47dc-8356-8629a7f014f0
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Write
  tool_calls: 207
  retrieval_calls: 204
  assistant_text_blocks: 5
citation_count: 40
reference_validation:
  total_references: 39
  verified: 35
  not_found: 3
  unverifiable: 1
  confabulation_rate: 0.079
  quotes_checked: 23
  quotes_valid: 19
  quotes_unsupported: 4
  unsupported_quote_references:
  - DOI:10.1126/science.1249094
  - DOI:10.1182/blood-2017-12-820308
  - PMID:37008163
  - DOI:10.1097/HS9.0000000000000872
  quotes_not_checkable: 12
  relevance_assessed: 35
  on_topic: 17
  unresolved_references:
  - PMID:16179612
  - DOI:10.1182/blood.2020008115
  - DOI:10.1242/jcs.02578
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 91
  verified: 73
  not_found: 0
  obsolete: 0
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 50
  labels_matching: 47
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0957809
    reported_labels:
    - neutropenia, severe congenital, 10, autosomal recessive
    - MONDO
    - OLS4
    ontology_label: neutropenia, severe congenital, 10, autosomal recessive
  labels_variant: 2
  not_configured: 10
  not_configured_terms:
  - GARD:0026875
  - MGI:1917447
  - OMIM:620534
  - MEDGEN:1851433
  - UMLS:C5882756
  - ORPHA:42738
  - RGD:1305376
  - MGI:5428553
  - MGI:7306814
  - MGI:1333795
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Severe Congenital Neutropenia 10, Autosomal Recessive
- **MONDO ID:** MONDO:0957809 (if available)
- **Causal gene(s):** SRP68
- **OMIM:** OMIM:620534
- **Synonyms:** SCN10; SRP68 deficiency; SRP68-related severe congenital neutropenia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Severe Congenital Neutropenia 10, Autosomal Recessive** covering all of the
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

Direct network access from the shell is blocked, so I'll read the pages through the web-fetch tool.

I've finished gathering sources and am now writing the report.

# Severe Congenital Neutropenia 10, Autosomal Recessive (SCN10; SRP68 deficiency)

**Scope.** This report covers MONDO:0957809 (neutropenia, severe congenital, 10, autosomal recessive), OMIM 620534. The causal gene is **SRP68**, HGNC:11302 (SRP68), OMIM gene 604858, at 17q25.1.

**Read this first**
- **One patient.** SCN10 rests on one published patient (Schmaltz-Panneau et al., *Haematologica* 2021;106:1216-1219, [PMID 32273475](https://haematologica.org/article/view/9714)). A PubMed search for "SRP68 AND neutropenia" returned only [that paper](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmax=80&term=SRP68+AND+neutropenia&retmode=json), and a web search for later families found none.
- **Frequencies.** Every phenotype frequency is therefore 1/1 and says little about the true spectrum.
- **Borrowed evidence.** Statements from other neutropenias are labelled **[SCN-general]** or **[SRP-pathway]**. They are not SCN10 observations.
- **Quotes.** The index paper is a case report with no abstract, so its quotes come from the article text.

**Sources I could not read**
- The OMIM entry and the Orphanet page
- gnomAD directly
- The 2011 Donadieu management review
- The 2026 SRP review beyond its abstract

---

## 1. Disease information

**Overview.** SCN10 is an inherited failure of neutrophil production caused by biallelic loss-of-function variants in *SRP68*. This gene encodes a subunit of the signal recognition particle (SRP). The authors describe "a novel genetic entity of CN affecting another protein of the SRP complex" ([PMID 32273475](https://haematologica.org/article/view/9714)). MedGen, using OMIM text, summarises it as infantile-onset neutropenia, possibly with bacterial infections including skin abscesses, and sometimes transient anemia and thrombocytopenia ([MedGen 1851433](https://ncbi.nlm.nih.gov/medgen/1851433)).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0957809 (neutropenia, severe congenital, 10, autosomal recessive) | [OLS](https://www.ebi.ac.uk/ols4/api/terms?iri=http://purl.obolibrary.org/obo/MONDO_0957809) |
| Mondo ancestor | MONDO:0018542 (severe congenital neutropenia) | [OLS](https://www.ebi.ac.uk/ols4/api/search?q=severe%20congenital%20neutropenia&ontology=mondo) |
| OMIM phenotype / gene | 620534 / 604858 | [UniProt Q9UHB9](https://rest.uniprot.org/uniprotkb/Q9UHB9.txt) |
| MedGen / UMLS / GARD | 1851433 / C5882756 / GARD:0026875 | [OLS](https://www.ebi.ac.uk/ols4/api/terms?iri=http://purl.obolibrary.org/obo/MONDO_0957809) |
| Orphanet (parent group) | 42738 | [MGI](https://www.informatics.jax.org/marker/MGI:1917447) |
| ICD-10-CM (parent group) | D70 | [MGI](https://www.informatics.jax.org/marker/MGI:1917447) |
| ICD-11, MeSH | Not retrieved | n/a |

- **Synonyms:** SCN10; SRP68 deficiency; SRP68-related severe congenital neutropenia.
- **Information source:** an individual patient enrolled in the French severe chronic neutropenia registry ([supplement](https://haematologica.org/article/view/9714/73218)). Disease-level databases derive from this same case.

**Strength of the gene–disease link**
- GenCC submissions rate it **Moderate** (PanelApp Australia) and **Limited** (Ambry Genetics) ([GeneBe](https://genebe.net/gene/hg38/SRP68)).
- ClinGen "has not yet published curations for SRP68" ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:11302)).

---

## 2. Etiology

- **Cause:** germline biallelic partial loss of function of *SRP68* (human clinical and ex vivo evidence, [PMID 32273475](https://haematologica.org/article/view/9714)).
- **Genetic risk factor:** inheriting a pathogenic *SRP68* allele from each parent. No susceptibility loci or modifier genes are reported.
- **Family history:** "There was no familial medical history" ([PMID 32273475](https://haematologica.org/article/view/9714)). Consanguinity is not stated.
- **Environmental risk factors, protective factors and gene–environment interactions:** none reported.
- **Possible intrinsic protection (hypothesis):** residual normal splicing from the c.184+2T>C allele. The authors speculate that "null SRP68 variants would be lethal" ([PMID 32273475](https://haematologica.org/article/view/9714)).

---

## 3. Phenotypes

All frequencies are 1/1 in the [HPO annotation for OMIM:620534](https://ontology.jax.org/api/network/annotation/OMIM:620534), which cites PMID 32273475. Clinical values are from the [case report](https://haematologica.org/article/view/9714).

| Phenotype | HPO term | Type | Details |
|---|---|---|---|
| Neutropenia | HP:0001875 (Decreased total neutrophil count) | Laboratory | 0.2×10⁹/L at referral; 0.200×10⁹/L (range 0–1.800) over 41 counts. Severe and persistent |
| Promyelocytic arrest | HP:0033607 (Bone marrow arrest at the promyelocytic stage) | Marrow | "maturation arrest at the promyelocytic stage" |
| Dysgranulopoiesis | HP:0012136 (Dysplastic granulopoesis) | Marrow | Condensed granules, abnormal nuclei, clumped chromatin; remaining neutrophils highly dystrophic |
| Anal abscess | HP:0033150 (Anorectal abscess) | Clinical sign | Presenting feature at 6 weeks |
| Monocytosis | HP:0012311 (Increased total monocyte count) | Laboratory | 1.7×10⁹/L at referral |
| Anemia | HP:0001903 (Anemia) | Laboratory | 7.5 g/dL at referral, with iron deficiency noted; 8.7 g/dL (5.5–11.3) in year 1, then recovered |
| Thrombocytopenia | HP:0001873 (Thrombocytopenia) | Laboratory | 149×10⁹/L at referral; 132×10⁹/L (43–318) in year 1, then recovered |
| Onset | HP:0003593 (Infantile onset) | Course | 6 weeks |

**Points for curation**
- **Severe infection is not established.** On prophylaxis and G-CSF, "the patient has not presented severe bacterial infections" ([PMID 32273475](https://haematologica.org/article/view/9714)). UniProt's description mentions early-onset severe bacterial infections, which reads as generic SCN wording ([UniProt](https://rest.uniprot.org/uniprotkb/Q9UHB9.txt)).
- **Extra-hematological features are unreported, not excluded.** The main text says nothing about pancreas, neurodevelopment, growth or skeleton.
- **[SRP-pathway] SRP54 comparison.** Among 23 SRP54-mutated cases, neurodevelopmental delay occurred in 5 and exocrine pancreatic insufficiency in 3 ([PMID 29914977](https://doi.org/10.1182/blood-2017-12-820308)). It seems reasonable to check SCN10 patients for HP:0012758 (Neurodevelopmental delay) and HP:0001738 (Exocrine pancreatic insufficiency).

**Quality of life.** There are no SCN10 data. **[SCN-general]** In ELANE neutropenia, "Infections had permanent consequences in 33% of patients, most frequently edentulism" ([PMID 34340247](https://doi.org/10.1111/bjh.17695)).

---

## 4. Genetic and molecular information

### Gene and protein
- *SRP68* encodes a 627-amino-acid protein. The MANE transcript is NM_014230.4 / ENST00000307877.7 ([UniProt](https://rest.uniprot.org/uniprotkb/Q9UHB9.txt); [HGNC](https://rest.genenames.org/fetch/symbol/SRP68)).
- GO terms: GO:0008312 (7S RNA binding); GO:0005047 (signal recognition particle binding); GO:0005786 (signal recognition particle, endoplasmic reticulum targeting); GO:0006614 (SRP-dependent cotranslational protein targeting to membrane). These are my suggestions from the protein's function, not retrieved annotations.

### Pathogenic variants (both germline)

| Feature | Allele 1 (maternal) | Allele 2 (paternal) |
|---|---|---|
| Variant | c.184+2T>C, intron 1 splice donor | Deletion of exon 1 |
| GRCh38 | chr17:76,072,306; rs2509675736 | NC_000017.11:g.(76070445_76072307)_(76072518_?)del |
| ClinVar | [VCV002582671](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=2582671&retmode=json), Pathogenic | [VCV002582672](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=2582672&retmode=json), Pathogenic |
| Review status | No assertion criteria provided | No assertion criteria provided |
| Consequence | Cryptic donor 37 bp upstream; p.Ala50Phefs*52, plus residual normal transcript | Loss of exon 1; breakpoints not defined |

- **Population frequency.** [Ensembl VEP](https://rest.ensembl.org/vep/human/hgvs/ENST00000307877:c.184+2T%3EC?content-type=application/json) returned no gnomAD frequency for c.184+2T>C.
- **ACMG/AMP.** I found no formal classification for either variant.

### "Homozygous" versus "compound heterozygous"
The paper uses both terms, and the supplement resolves the difference.
- In exome data the child showed 0 reference and 57 alternate reads at c.184+2. The mother was heterozygous (33/31) and the father had only reference reads (45/0) ([Table S1](https://haematologica.org/article/view/9714/73218)).
- The child therefore *appears* homozygous because the paternal exon 1 is deleted. The true genotype is **compound heterozygous**.
- The child is heterozygous at c.251+12A>T (82/58 reads). My inference is that the deletion does not reach that intron 2 position.
- The supplement cites two different accessions for *SRP68* (NM_003136.3 and NM_014260.3), and neither matches the MANE transcript. Use NM_014230.4 for curation.

### Constraint and other variants
- gnomAD v2.1.1 lists 10 observed versus 37.5 expected loss-of-function variants (o/e 0.27), with no homozygotes ([GeneBe](https://genebe.net/gene/hg38/SRP68)). ClinGen shows pLI 1 and LOEUF 0.34 for v4.0 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:11302)).
- This suggests intolerance to loss of function. The parents' clinical status was not described beyond the absence of family history.
- GeneBe's ClinVar summary lists 85 variants of uncertain significance in *SRP68* ([GeneBe](https://genebe.net/gene/hg38/SRP68)).
- Large 17q25 gains that include *SRP68* also appear in ClinVar as pathogenic. They span dozens of genes and are **not** evidence for SCN10.

**Modifier genes, epigenetic changes and chromosomal abnormalities:** none reported. The marrow karyotype is not stated.

---

## 5. Environmental information

No toxin, lifestyle or infectious cause is reported. Bacteria are a **complication**, not a cause. The organism in the index abscess was not reported in the text I reviewed.

---

## 6. Mechanism and pathophysiology

### Causal chain
1. **Biallelic *SRP68* variants** (c.184+2T>C plus exon 1 deletion) **lead to** aberrant splicing from one allele and loss of exon 1 from the other. *Demonstrated* (RT-PCR, qPCR).
2. This **results in** "a drastic decrease of SRP68 protein expression" with some residual protein. *Demonstrated in fibroblasts.*
3. SRP68 loss **leads to** a defective SRP68/72 module and impaired SRP assembly. *Inferred* from structural and biochemical work; not tested in the patient.
4. Impaired SRP **leads to** faulty targeting of secretory, membrane and granule proteins to the endoplasmic reticulum (ER). *Inferred.*
5. Mistargeting **leads to** ER stress. Increased spliced XBP1 is *demonstrated*; its link to mistargeting is *inferred*. The response branches:
   - **5a. IRE1–XBP1 arm:** activated in immature and mature granulocytic cells.
   - **5b. PERK arm:** no ATF4 or CHOP increase, which differs from SRP54 disease.
6. ER stress **leads to** p53 pathway activation. Higher BAX, NOXA1, P21 and MDM2 are *demonstrated*; the causal order is *inferred*.
7. p53 activation **results in** cell-cycle arrest and apoptosis of granulocytic cells. *Inferred*, because no direct apoptosis assay is described.
8. This **results in** reduced granulocytic proliferation ("nearly six-times less") and promyelocytic arrest. *Demonstrated.*
9. Arrest **leads to** profound neutropenia, which **leads to** susceptibility to bacterial infection such as the anal abscess. *Observed clinically.*
10. **Side branch:** transient anemia and thrombocytopenia. *Mechanism unknown;* erythroid and megakaryocytic progenitors were not studied.

Steps 1, 2 and 5–8 are from [PMID 32273475](https://haematologica.org/article/view/9714).

### Key experimental data (human, ex vivo)

| Assay | Result | Replication |
|---|---|---|
| *SRP68* mRNA, immature CD33+CD15+CD11b− cells | 68% of control | n=1, in triplicate |
| *SRP68* mRNA, mature CD33+CD15+CD11b+ cells | 39% of control | n=1, in triplicate |
| Granulocytic proliferation from CD34+ cells, 12 days | About 6-fold lower | n=2 |
| Spliced XBP1 | Increased in both populations | n=1, in triplicate |
| ATF4, CHOP | Not increased | n=1, in triplicate |
| BAX, NOXA1, P21, MDM2 | Increased, more in mature cells | n=1, in triplicate |

**Limits.** This is one patient with minimal replication and no reported rescue experiment. The authors state "we could not definitively exclude P53-independent pathways" ([PMID 32273475](https://haematologica.org/article/view/9714)).

### Protein dysfunction
- "SRP68 functions only as a heterodimeric structure with the SRP72 protein" ([PMID 32273475](https://haematologica.org/article/view/9714)).
- Cryo-EM: "SRP68/72 depend on each other for stability and form an extended dimerization domain" ([Zhong 2024, PMID 38366771](https://doi.org/10.1093/nar/gkae107)). Loss of SRP68 might therefore destabilise SRP72, but patient SRP72 levels were not reported.
- Crystal structure: the SRP68 RNA-binding domain "binds to a RNA three-way junction, bends the RNA" ([Grotwinkel 2014, PMID 24700861](https://doi.org/10.1126/science.1249094)).
- SRP72 "binds an extended linear motif of SRP68 with high affinity" ([Becker 2017, PMID 27899666](https://doi.org/10.1093/nar/gkw1124)).

### [SRP-pathway] Supporting evidence
- **SRP54, human cells:** mutation or knockdown "led to a drastically reduced proliferation of granulocytic cells associated with an enhanced P53-dependent apoptosis," with ER stress and autophagy ([PMID 29914977](https://doi.org/10.1182/blood-2017-12-820308)). Autophagy results were not reported for SRP68.
- **SRP19 and SRPRA:** defects in these genes also cause SCN. "SRP-dependent protein processing, intracellular trafficking, and homeostasis are critically important for the differentiation of neutrophil granulocytes" ([Linder 2023, PMID 36223592](https://doi.org/10.1182/blood.2022016783)).
- **2026 review:** "Germline mutations in SRP subunits, the SRP receptor, and SEC61 define a group of severe congenital neutropenia" ([PMID 42951711](https://doi.org/10.1053/j.seminhematol.2026.09.007)).
- **A possible difference:** *srp54*-mutant fish and human cells "show impaired unconventional splicing" ([PMID 33227812](https://doi.org/10.1182/blood.2020008115)). Unconventional splicing is the process that activates XBP1, whereas the SRP68 patient's cells showed *more* spliced XBP1. My excerpt stopped before naming the affected transcript, so check the full text.

### Suggested terms
- **GO processes:** GO:0030851 (granulocyte differentiation); GO:0030223 (neutrophil differentiation); GO:0034976 (response to endoplasmic reticulum stress); GO:0036498 (IRE1-mediated unfolded protein response); GO:0072332 (intrinsic apoptotic signaling pathway by p53 class mediator); GO:0045047 (protein targeting to ER)
- **Cell types:** CL:0000836 (promyelocyte); CL:0000775 (neutrophil); CL:0000557 (granulocyte monocyte progenitor cell); CL:0002193 (myelocyte)

**Not available for SCN10:** metabolic changes; epigenomic, proteomic, metabolomic, lipidomic, single-cell or spatial data; functional genomic screens.

---

## 7. Anatomical structures affected

| Level | Structure | Basis |
|---|---|---|
| Primary organ | UBERON:0002371 (bone marrow) | Promyelocytic arrest |
| Blood | UBERON:0000178 (blood) | Neutropenia; transient cytopenias |
| Infection site | UBERON:8410050 (anorectum); UBERON:0012336 (perianal skin) | Anal abscess; the perianal skin term is my suggestion |
| Affected cells | CL:0000836 (promyelocyte); CL:0000775 (neutrophil) | Marrow and culture |
| Possibly affected cells | CL:0000038 (erythroid progenitor cell); CL:0000556 (megakaryocyte) | Inferred from cytopenias |
| Subcellular | GO:0005783 (endoplasmic reticulum); GO:0005829 (cytosol); GO:0005730 (nucleolus) | [UniProt](https://rest.uniprot.org/uniprotkb/Q9UHB9.txt) lists cytoplasm, nucleus/nucleolus and ER |

Clinical findings are from [PMID 32273475](https://haematologica.org/article/view/9714). Lateralization does not apply.

---

## 8. Temporal development

- **Onset:** infancy, recognised at 6 weeks through an infection.
- **Course:** neutropenia was persistent to last follow-up at 5 years. Anemia and thrombocytopenia were limited to the first year.
- **Stages, remission and adult course:** unknown. No spontaneous neutrophil recovery was described.
- **Critical period (inferred):** early infancy, before diagnosis and prophylaxis.

Source: [PMID 32273475](https://haematologica.org/article/view/9714).

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance), supported by one trio.
- **Penetrance, expressivity, founder effects and carrier frequency:** cannot be estimated. Anticipation is not expected for this variant type, and mosaicism is not reported.
- **Demographics:** one Caucasian boy in France. No sex ratio or geographic pattern can be inferred.
- **SCN10 prevalence:** unknown.

**[SCN-general] context**
- All congenital neutropenia in France: birth incidence 2.6×10⁻⁵ (95% CI 2.04–2.8×10⁻⁵), about 23 new cases a year. No cause was identified in 25% of cases ([ASH 2020 abstract 1735](https://ash.confex.com/ash/2020/webprogram/Paper135912.html)).
- SCN: about 1 in 200,000 individuals ([MedlinePlus](https://medlineplus.gov/genetics/condition/severe-congenital-neutropenia/), updated May 2022).

---

## 10. Diagnostics

No SCN10-specific criteria exist. The following comes from the European guidelines ([Fioredda 2023, PMID 37008163](https://doi.org/10.1097/HS9.0000000000000872)) unless stated.

**Clinical tests**
- **Neutropenia thresholds:** below 1.0×10⁹/L from 14 days to 1 year, and below 1.5×10⁹/L from 1 year to adulthood. *Severe* means below 0.5×10⁹/L.
- **First-line tests:** blood count and smear, liver and kidney function, immunoglobulins, CRP, B12 and folate, lymphocyte subsets, viral screening, anti-neutrophil antibodies and thyroid tests.
- **Second-line tests:** blood counts in family members, and counts twice weekly for 6 weeks to exclude cyclic neutropenia.
- **Bone marrow:** morphology, cytogenetics and myeloid gene sequencing before any G-CSF treatment. NCIT:C15644 (Bone Marrow Aspiration).
- **Biomarkers:** no validated SCN10 biomarker. Spliced XBP1 and p53 targets are research findings only.

**Genetic testing**
- The guideline supports a multigene panel (more than 30 genes), ideally with parental samples. Exome sequencing follows if negative, then genome and RNA sequencing. Terms: NCIT:C198412 (Multi-gene Panel Sequencing); NCIT:C101295 (Whole Exome Sequencing); NCIT:C101294 (Whole Genome Sequencing).
- **Check that the panel contains *SRP68*.** The guideline's gene table lists *SRP54* but not *SRP68*.
- **Lessons from the index case** ([PMID 32273475](https://haematologica.org/article/view/9714)):
  - Panel testing of the classical genes was negative; trio exome sequencing found the cause.
  - Copy-number analysis is essential, because the second allele was an exon deletion.
  - An apparently homozygous variant carried by only one parent should prompt a search for a deletion.
  - RNA analysis demonstrated the splicing effect.
- **Karyotype, FISH and microarray:** not reported as useful for this diagnosis. Mitochondrial and repeat-expansion testing have no role in confirming SCN10.

**Differential diagnosis**

| Condition | Gene and inheritance | Distinguishing features |
|---|---|---|
| ELANE neutropenia | HGNC:3309 (ELANE), AD | Maturation arrest; about 45% of severe congenital neutropenia |
| MONDO:0008090 (cyclic neutropenia) | *ELANE*, AD | Intermittent; shown by serial counts |
| Kostmann disease | HGNC:16915 (HAX1), AR | Maturation arrest; seizures, intellectual disability |
| SRP54 disease | HGNC:11301 (SRP54), AD | Closest mimic; neurodevelopmental and pancreatic features |
| MONDO:0009833 (Shwachman-Diamond syndrome) | HGNC:19440 (SBDS), *EFL1*, *DNAJC21*, AR | Mild neutropenia, pancreatic deficiency, skeletal dysplasia |
| JAGN1 deficiency | *JAGN1*, AR | Bone and tooth abnormalities |
| SRP19 / SRPRA defects | HGNC:11300 (SRP19), HGNC:11307 (SRPRA) | Same pathway; from [PMID 36223592](https://doi.org/10.1182/blood.2022016783) |
| Autoimmune neutropenia of infancy | Acquired | Antibodies present; benign, usually self-resolving |

*SRP72*, HGNC:11303 (SRP72), instead causes autosomal dominant aplastic anemia or myelodysplasia ([Kirwan 2012, PMID 22541560](https://doi.org/10.1016/j.ajhg.2012.03.020)).

**Screening:** family members can be tested once both variants are known. I found no newborn screening program for SCN10.

---

## 11. Outcome and prognosis

**SCN10.** The one patient was followed to age 5 without severe bacterial infection. Survival, life expectancy and leukemia risk are unknown, and the paper does not report evolution to myelodysplastic syndrome (MDS) or acute myeloid leukemia (AML).

**[SCN-general] context (not SCN10-specific)**

| Outcome | Figure | Source |
|---|---|---|
| Sepsis mortality on G-CSF | 0.9% per year; 8% at 10 years | [Rosenberg 2006, PMID 16497969](https://doi.org/10.1182/blood-2005-11-4370) |
| MDS/AML on G-CSF | 21% at 10 years | [Rosenberg 2006, PMID 16497969](https://doi.org/10.1182/blood-2005-11-4370) |
| MDS/AML on G-CSF | 22% (95% CI 17–28%) at 15 years; 2.3% per year after 10 years | [Rosenberg 2010, PMID 20456363](https://doi.org/10.1111/j.1365-2141.2010.08216.x) |
| MDS/acute leukemia, French registry (n=231) | 2.7% at 10 years; 8.1% at 20 years | [Donadieu 2005, PMID 15642668](https://pubmed.ncbi.nlm.nih.gov/15642668/) |
| Decreased bone density | About 40% | [MedlinePlus](https://medlineplus.gov/genetics/condition/severe-congenital-neutropenia/) |

The registries differ widely on leukemia risk, probably partly because their populations differ.

**Prognostic markers [SCN-general]:** trisomy 21, monosomy 7, and somatic *CSF3R*, *RUNX1* and *ASXL1* mutations predict transformation ([PMID 37008163](https://doi.org/10.1097/HS9.0000000000000872)). Terms: MONDO:0018881 (myelodysplastic syndrome); MONDO:0018874 (acute myeloid leukemia).

---

## 12. Treatment

No treatment has been tested specifically in SCN10.

**Index patient.** He received prophylactic antibiotics (drug not named) and G-CSF. Neutropenia persisted, but there were no severe bacterial infections ([PMID 32273475](https://haematologica.org/article/view/9714)). The contribution of each treatment cannot be separated.

> **Dose caution:** the online article prints the G-CSF dose as "5 to 10 mg/kg/day". This is almost certainly a typographical error for **micrograms**/kg/day. The pivotal trial used 3.45–11.50 µg/kg/day ([PMID 8490166](https://doi.org/10.1182/blood.v81.10.2496.2496)). Do not copy the printed unit.

| Treatment | NCIT term | Evidence |
|---|---|---|
| G-CSF (filgrastim) | NCIT:C1474 (Filgrastim); NCIT:C1287 (Recombinant Granulocyte Colony-Stimulating Factor) | **[SCN-general]** Phase III trial in severe chronic neutropenia: "approximately 50% reduction in the incidence and duration of infection-related events" ([PMID 8490166](https://doi.org/10.1182/blood.v81.10.2496.2496)) |
| Antibiotic prophylaxis | NCIT:C51993 (Antibiotic Prophylaxis) | Used in the index patient |
| Stem cell transplant | NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation) | **[SCN-general]** 136 patients: 3-year survival 82%, transplant-related mortality 17%, graft failure 10% ([Fioredda 2015, PMID 26185129](https://doi.org/10.1182/blood-2015-02-628859)). None reported in SCN10 |

**G-CSF response [SRP-pathway].** SRP54 patients "required long-term granulocyte colony-stimulating factor therapy with a poor response" ([PMID 29914977](https://doi.org/10.1182/blood-2017-12-820308)). Together with the persistent neutropenia in the index case, this suggests a limited response is possible in SCN10.

**Suggested strategy (extrapolated)**
1. Treat infections urgently.
2. Examine the marrow, then start G-CSF.
3. Consider antibiotic prophylaxis.
4. Discuss transplant with a specialist centre if G-CSF response is poor or clonal evolution appears. I did not retrieve formal transplant criteria.
5. Genetically test related donors; the guideline says unaffected related donors "should always undergo genetic screening" ([PMID 37008163](https://doi.org/10.1097/HS9.0000000000000872)).

**Experimental**
- I found no SRP68-specific trial. Mavorixafor has been studied in broader congenital and acquired neutropenia: NCT04154488 (completed) and NCT06056297 (listed as recruiting) ([ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.cond=severe+congenital+neutropenia&fields=NCTId,BriefTitle,OverallStatus,InterventionName&pageSize=50)).
- I found no gene, RNA-based or targeted therapy for SCN10.

**Pharmacogenomics, surgery and rehabilitation:** no SCN10 evidence found.

---

## 13. Prevention

- **Primary prevention:** no environmental or behavioral measure is known. Reproductive options depend on knowing both family variants.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Under standard recessive inheritance, carrier parents face a 25% risk per pregnancy (Mendelian principle, not measured in SCN10). Any prenatal or preimplantation test must detect **both** the splice variant and the exon deletion.
- **Secondary prevention:** early testing of siblings, including a blood count.
- **Tertiary prevention [SCN-general]** ([PMID 37008163](https://doi.org/10.1097/HS9.0000000000000872)):
  - Blood counts every 3–4 months
  - Annual marrow with cytogenetics and myeloid gene sequencing
  - Prompt repeat marrow if counts change
- **Dental care:** sensible given tooth loss in ELANE neutropenia ([PMID 34340247](https://doi.org/10.1111/bjh.17695)).
- **Immunization:** I did not retrieve SCN-specific vaccine guidance.
- **Public health measures:** not applicable.

---

## 14. Other species and natural disease

- **Natural disease:** OMIA lists no *SRP68* animal phenotype ([OMIA search](https://omia.org/results?gb_serial=&omia_id=&search_type=advanced&gene_symbol=SRP68)). No breed association or zoonotic relevance applies.

| Species | Gene | NCBI Gene ID |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | *Srp68* | 217337 |
| NCBITaxon:10116 (Rattus norvegicus) | *Srp68* | 363707 |
| NCBITaxon:9615 (Canis lupus familiaris) | *SRP68* | 403952 |
| NCBITaxon:7955 (Danio rerio) | *srp68* | 446119 |
| NCBITaxon:7227 (Drosophila melanogaster) | *Srp68* | 39028 |
| NCBITaxon:4932 (Saccharomyces cerevisiae) | *SRP68* | 855833 |

Source: [NCBI Gene](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=217337,363707,855833,39028,446119,403952,6730&retmode=json).

- **Conservation:** genes named *SRP68* from yeast to humans indicate a conserved cellular function. In trypanosomes, "The depletion of SRP72 and SRP68 induced sudden death" ([Lustig 2005, PMID 16179612](https://doi.org/10.1242/jcs.02578)).

---

## 15. Model organisms

**I found no animal model of SCN10.** The only disease-relevant system is the patient's own fibroblasts and cultured CD34+ cells.

| Model | Gene | Findings | Relevance |
|---|---|---|---|
| Patient CD34+ culture | *SRP68* | Reduced proliferation, XBP1 splicing, p53 targets ([PMID 32273475](https://haematologica.org/article/view/9714)) | Direct; n=1–2 |
| Mouse alleles | *Srp68* | 15 alleles listed ([MGI](https://www.informatics.jax.org/marker/MGI:1917447)); IMPC shows 0 of 24 systems tested ([IMPC](https://www.mousephenotype.org/data/genes/MGI:1917447)) | Resource only; no phenotype found |
| Mouse | *Srp72* | Heterozygotes "not associated with major changes in hematopoiesis" ([D'Altri 2019, PMID 31254415](https://doi.org/10.1111/ejh.13286)). A search result reports homozygous preweaning lethality at IMPC, but I could not confirm it on the page | Indirect |
| Zebrafish | *srp54* | Heterozygotes "are viable, fertile, and show only mild neutropenia"; mutant SRP54 overexpression induces neutropenia ([PMID 33227812](https://doi.org/10.1182/blood.2020008115)) | Pathway model |
| Zebrafish knockdown | *srp54* | Reproduced neutrophil and pancreatic defects ([Carapito 2017, PMID 28972538](https://doi.org/10.1172/JCI92876)) | Pathway model |
| iPSC and zebrafish | SRP deficiency (SRP19/SRPRA study) | Impaired neutrophil development ([PMID 36223592](https://doi.org/10.1182/blood.2

I have thorough sourcing. I'll write the report now.

I have enough sourced material. Writing the report now.

The report is complete. Presenting it inline below.

---

# Research Report: Severe Congenital Neutropenia 10, Autosomal Recessive (SCN10)

**Target disease:** Severe Congenital Neutropenia 10, Autosomal Recessive (SCN10)
**MONDO ID:** `MONDO:0957809` (neutropenia, severe congenital, 10, autosomal recessive) — verified in OLS4/MONDO
**Causal gene:** **SRP68** (signal recognition particle 68; `HGNC:11302`; NCBI Gene 6730; OMIM gene 604858; UniProt Q9UHB9)
**Phenotype MIM:** OMIM:620534 · **Chromosome:** 17q25.1

---

## Interpretation note and overall evidence caveat

This report concerns the autosomal recessive severe congenital neutropenia caused by biallelic variants in **SRP68**, the gene encoding the **68-kDa subunit of the signal recognition particle (SRP)**. This is distinct from other numbered SCN subtypes (e.g., SCN1/*ELANE*, SCN3/Kostmann/*HAX1*, SCN4/*G6PC3*, SCN9/*CSF3R*, and the related but separately classified SRP54 neutropenia). The identifiers above were used to anchor the research.

**Critical caveat:** The entire gene–disease relationship for SCN10 rests on **a single sporadic (one-patient) case report** — Schmaltz-Panneau B, Pagnier A, Clauin S, et al., "Identification of biallelic germline variants of SRP68 in a sporadic case with severe congenital neutropenia," *Haematologica* 2021;106(4):1216–1219 (**PMID 32273475; DOI 10.3324/haematol.2020.247825**; online 2020-04-09). Despite extensive searching (PubMed, Europe PMC, ClinVar, OMIM/MedGen; December 2026), **no second family or confirmatory cohort was found**. ClinGen has published **no** gene–disease validity curation for SRP68; GenCC classifications are **"Limited"** (Ambry) and **"Moderate"** (PanelApp Australia), both AR (GeneBe aggregation, https://genebe.net/gene/hg38/SRP68). Nearly all detail below derives from that one paper and should be read as a **preliminary single-case association**. Broader SRP-pathway literature (SRP54, SRP19, SRPRA, SRP72) is flagged as analogy/context, not direct SCN10 evidence.

---

## 1. Disease Information

**Overview.** SCN10 is an autosomal recessive severe congenital neutropenia defined by infantile-onset, persistent, profound neutropenia with a bone marrow maturation arrest at the promyelocyte stage, caused by biallelic loss-of-function variants in *SRP68*. It belongs to the "SRP-pathway" congenital neutropenias, in which defects in signal recognition particle components or its receptor impair cotranslational targeting of secretory/membrane proteins and block granulocytic maturation (PMID 32273475; context PMID 36223592).

UniProt (Q9UHB9) summarizes the phenotype as "a severe congenital neutropenia form with maturation arrest at the promyelocyte level, absolute neutrophil count below 0.5 × 10⁹/l, and early-onset severe bacterial infections" (evidence PMID 32273475). MedGen's OMIM-derived definition: "infantile-onset neutropenia... possibly with bacterial infections including skin abscesses. Anemia and thrombocytopenia may be transiently present... results from impaired development of granulocyte precursors and neutrophils" (MedGen C5882756 / UID 1851433).

**Key identifiers (verified):**

| Resource | Identifier |
|---|---|
| OMIM (phenotype) | 620534 |
| OMIM (gene) | 604858 |
| MONDO | MONDO:0957809 |
| MedGen / UMLS | C5882756 (UID 1851433) |
| GARD | GARD:0026875 |
| HGNC | HGNC:11302 (SRP68) |
| NCBI Gene / Ensembl | 6730 / ENSG00000167881 |
| UniProt | Q9UHB9 |
| ICD-10 | D70 (generic neutropenia; from JAX disease model) |

MONDO xrefs: GARD:0026875, MEDGEN:1851433, OMIM:620534, UMLS:C5882756. **No SCN10-specific Orphanet code** was retrievable (Orphanet served a bot-challenge); generic severe congenital neutropenia ≈ ORPHA:42738 (via JAX mapping, not confirmed at source). No SCN10-specific MeSH term; MeSH "Neutropenia"/"Congenital Bone Marrow Failure Syndromes" are the relevant descriptors.

**Synonyms:** SCN10; SRP68 deficiency; SRP68-related severe congenital neutropenia; severe congenital neutropenia type 10. (The original paper's conclusion contains a typo "SRP58" = SRP68.)

**MONDO placement (OLS4 ancestors):** MONDO:0957809 → MONDO:0018542 (severe congenital neutropenia) → MONDO:0015134 (constitutional neutropenia) → MONDO:0001475 (neutropenia) → MONDO:0003785 (leukopenia); also under MONDO:0009332 (congenital hematological disorder).

**Source type.** Individual-patient data (one case in the French Severe Chronic Neutropenia Registry), aggregated into OMIM/MedGen/UniProt. No EHR-scale or cohort data for SCN10.

---

## 2. Etiology

**Primary cause.** Biallelic (compound heterozygous) germline loss-of-function *SRP68* variants. In the index case, after a negative targeted CN gene panel, trio WES identified:
- **c.184+2T>C** (intron 1 splice-donor, NM_014230.4), **maternal** (het in mother, absent in father).
- A **deletion of SRP68 exon 1** on the other allele, **paternal**, confirmed by SYBR-Green qPCR.

Supplementary Table S1 shows the child's c.184+2T>C allele fraction = 1.00 (57/57 reads) due to hemizygosity over the paternal deletion; the WES filter therefore mislabeled it "homozygous," but the resolved genotype is **compound heterozygous**.

**Splice consequence.** RT-PCR of patient and maternal fibroblasts showed, besides the normal 213 bp transcript, a shorter **176 bp** product using a **cryptic donor 37 bp upstream (c.147)**, predicting frameshift **p.(Ala50Phefs*52)**. Because GT>GC donor changes permit partial correct splicing, residual wild-type SRP68 persists (authors: residual expression "could be explained by the specific post-transcriptional splicing mechanism" of GT>GC variants). Net effect = **loss of function** with reduced (not absent) protein. VEP: most-severe consequence **splice_donor_variant (HIGH)**; colocated **rs2509675736**, ClinVar pathogenic.

**Risk factors.**
- *Genetic:* only biallelic *SRP68* LoF. gnomAD constraint shows strong LoF intolerance — LoF o/e **0.27** (LOEUF ≈0.34), LoF z 4.16, pLI 1; missense z 2.03; **15 heterozygous LoF, 0 homozygous LoF** alleles — consistent with probable lethality of complete nullizygosity.
- *Consanguinity:* not reported (compound heterozygous).
- *Environmental/lifestyle/age/sex:* none; monogenic.

**Protective factors / gene-environment interactions:** none identified/applicable.

---

## 3. Phenotypes

All data are from the single case (PMID 32273475), annotated to OMIM:620534 in HPO/JAX (each term cites PMID 32273475; frequency "1/1" = present in the one patient — **not generalizable**).

| HPO term | ID | Type | Notes |
|---|---|---|---|
| Decreased total neutrophil count | HP:0001875 | Lab | ANC 0.2 ×10⁹/L (0–1.8), n=41 counts |
| Bone marrow arrest at the promyelocytic stage | HP:0033607 | Pathology | + dysgranulopoiesis |
| Dysplastic granulopoiesis | HP:0012136 | Pathology | — |
| Anemia | HP:0001903 | Lab | Transient, profound 1st yr (Hb nadir 5.5) |
| Thrombocytopenia | HP:0001873 | Lab | Transient (platelet nadir 43 ×10⁹/L) |
| Increased total monocyte count | HP:0012311 | Lab | Monocytes 1.7 ×10⁹/L at presentation |
| Anorectal abscess | HP:0033150 | Sign | Anal abscess at 6 weeks = presenting feature |
| Infantile onset | HP:0003593 | Course | — |
| Autosomal recessive inheritance | HP:0000007 | Inheritance | — |

**Additional relevant HPO:** Recurrent bacterial infections `HP:0002718`; Iron deficiency anemia `HP:0001891` (Hb 7.5 g/dL with documented iron deficiency at presentation); congenital agranulocytosis `HP:0005541`. ("Severe neutropenia" has no exact HPO label.)

**Characteristics:** onset neonatal/early-infantile (abscess at 6 weeks); neutropenia **severe, persistent, stable**; anemia + thrombocytopenia **transient/episodic**, resolved after year 1. Frequencies not estimable (n=1).

**Quality of life:** not assessed for SCN10. Context only (SCN generally): *ELANE* data — "infections had permanent consequences in 33% of patients, most frequently edentulism" (Rotulo GA, *Br J Haematol* 2021;194:908, PMID 34340247). The index patient "**has not presented severe bacterial infections**" on prophylaxis + G-CSF.

---

## 4. Genetic / Molecular Information

**Causal gene.** *SRP68* (HGNC:11302; NCBI 6730; OMIM 604858; 17q25.1; MANE NM_014230.4 / ENST00000307877.7; protein Q9UHB9, 627 aa).

**Pathogenic variants (ClinVar):**

| Variant | ClinVar | Type | Classification |
|---|---|---|---|
| NM_014230.4(SRP68):c.184+2T>C; rs2509675736; GRCh38 chr17:76072306 A>G | VCV002582671 | SNV, splice donor → p.(Ala50Phefs*52) | **Pathogenic** (no criteria; 2023-10-04); OMIM 620534 |
| SRP68 exon 1 deletion, g.(76070445_76072307)_(76072518_?)del | VCV002582672 | single-exon deletion | **Pathogenic** (2023-10-04); OMIM 620534 |

- **Allele frequency:** c.184+2T>C **absent from gnomAD** (no recorded frequency) — a private pathogenic allele.
- **Origin:** germline (trio-confirmed). No somatic role.
- **Functional consequence:** loss of function with **residual** protein — "drastic decrease of SRP68 protein" on patient fibroblast western blot; granulocytic SRP68 mRNA **68%** (immature CD33⁺CD15⁺CD11b⁻) and **39%** (mature CD11b⁺) of control.

**Broader ClinVar:** SRP68 has ~91–128 records, overwhelmingly VUS (≈1 pathogenic SNV, 85 VUS, 5 likely benign). Several pathogenic 17q25 copy-gains spanning SRP68 among ~70–100 genes are **contiguous-gene CNVs, not SCN10**.

**Modifier genes:** none established. **SRP72** is the obligate partner ("SRP68 functions only as a heterodimeric structure with the SRP72 protein"; SRP68/72 "depend on each other for stability" — Zhong Y, *Nucleic Acids Res* 2024;52:5285, PMID 38366771).

**Epigenetics / chromosomal abnormalities:** none specific (the disease lesion includes a submicroscopic exon-1 deletion requiring qPCR/MLPA/array, not karyotype).

**Protein resources:** AlphaFold Q9UHB9; PDB 4P3E/4P3F/5M72/5M73/5WRV/7NFX/7QWQ/8QVW/8QVX; Pfam PF16969; InterPro IPR026258; Reactome R-HSA-1799339; ComplexPortal CPX-2652.

---

## 5. Environmental Information

**Not applicable.** Monogenic germline disorder with no known environmental, toxic, radiation, occupational, lifestyle, or infectious cause. Infections (presenting anal abscess; typical bacterial/fungal organisms) are **consequences** of neutropenia, not etiology.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic SRP68 LoF** (maternal splice c.184+2T>C → p.Ala50Phefs*52 via cryptic donor; paternal exon-1 deletion) **leads to** markedly reduced SRP68, with residual expression from partial correct splicing. *(Demonstrated: RT-PCR, western, qPCR.)*
2. Reduced SRP68 **results in** a destabilized/hypofunctional SRP core (SRP68–SRP72 are mutually stabilizing; SRP68 remodels SRP RNA to enable function). *(Inferred for patient; biochemistry demonstrated — Grotwinkel, *Science* 2014, PMID 24700861 "SRP RNA remodeling by SRP68 explains its role in protein translocation"; Zhong 2024.)*
3. Impaired SRP **leads to** defective **SRP-dependent cotranslational targeting of secretory/membrane proteins to the ER** (GO:0006614). *(Inferred for SRP68; demonstrated for pathway via SRP54/SRP19/SRPRA — PMID 36223592.)*
4. In protein-synthesis-demanding **granulocytic differentiation**, this **results in ER stress with IRE1 activation** — patient granulocytic cells showed "a significant increase in spliced XBP1" in immature and mature cells, **without** PERK activation (no ATF4/CHOP induction). *(Demonstrated: qRT-PCR.)* **Branch/contrast:** *SRP54*-neutropenia activates ER stress **and autophagy** (Bellanné-Chantelot, *Blood* 2018, PMID 29914977); autophagy was **not** examined in the SRP68 patient.
5. ER stress **leads to P53-dependent pro-apoptotic signaling** — higher P53 targets **BAX, NOXA1, P21(CDKN1A), MDM2**, more marked in mature cells. *(Demonstrated by expression; apoptosis inferred, not measured by annexin V; authors "could not definitively exclude P53-independent pathways.")* Parallels SRP54, where mutation "led to a drastically reduced proliferation of granulocytic cells associated with an enhanced P53-dependent apoptosis" (PMID 29914977).
6. Apoptosis + proliferation defect **result in** failed granulopoiesis — "nearly six-times less granulocytic cell proliferation," **maturation arrest at the promyelocyte stage**, dysgranulopoiesis. *(Demonstrated: CD34⁺ culture, marrow cytology.)*
7. Maturation arrest **leads to** profound **neutropenia** → impaired antibacterial/antifungal defense → **recurrent/invasive infection** (clinically the anal abscess; here mitigated by G-CSF + antibiotic prophylaxis). *(Clinical.)*

**Upstream:** SRP68 loss → SRP dysfunction → defective ER targeting. **Downstream:** ER/UPR stress → P53 apoptosis + reduced proliferation → promyelocytic arrest → neutropenia → infection.

**GO terms (verified):** SRP-dependent cotranslational protein targeting to membrane `GO:0006614`; SRP, ER targeting `GO:0005786`; protein targeting to ER `GO:0045047`; 7S RNA binding `GO:0008312`; SRP binding `GO:0005047`; response to ER stress `GO:0034976`; IRE1-mediated UPR `GO:0036498`; intrinsic apoptotic signaling by p53 class mediator `GO:0072332`; apoptotic process `GO:0006915`; neutrophil differentiation `GO:0030223`; granulocyte differentiation `GO:0030851`; neutrophil homeostasis `GO:0001780`.

**Cell types (CL):** neutrophil `CL:0000775`; promyelocyte `CL:0000836`; myelocyte `CL:0002193`; granulocyte monocyte progenitor `CL:0001012`; hematopoietic stem cell `CL:0000037`; fibroblast `CL:0000057` (used for splicing/western studies).

**Molecular profiling done:** targeted qRT-PCR (SRP68; ATF4/CHOP/spliced-XBP1; BAX/NOXA1/MDM2/P21), western blot, CD34⁺ proliferation. No transcriptome-wide, proteomic, metabolomic, single-cell, spatial, or CRISPR-screen data for SCN10. (Pathway: Linder 2023 did proteomics on SRP19/SRPRA neutrophils.)

---

## 7. Anatomical Structures Affected

- **Primary:** **bone marrow** `UBERON:0002371` — myeloid system; site of promyelocytic arrest. **Blood** `UBERON:0000178` (neutropenia, transient anemia/thrombocytopenia, monocytosis).
- **Secondary (complication):** **skin/perianal region** — presenting anorectal abscess: skin of body `UBERON:0002097`, perianal skin `UBERON:0012336`, anorectum `UBERON:8410050`. SCN infections also involve oral mucosa (periodontitis/gingivitis), respiratory tract, perirectal tissue.
- **Target cells:** neutrophil lineage (promyelocyte→myelocyte→neutrophil, blocked at promyelocyte).
- **Subcellular (GO CC):** endoplasmic reticulum `GO:0005783`; cytosol `GO:0005829`; nucleus/nucleolus `GO:0005730` (UniProt: SRP68 in cytoplasm, nucleus/nucleolus, ER).
- **Lateralization:** not applicable (systemic).

---

## 8. Temporal Development

- **Onset:** congenital/early-infantile; neutropenia from infancy, first event (anal abscess) at **6 weeks** (`HP:0003593`). Pattern chronic/persistent.
- **Progression:** neutropenia **persistent, stable, profound**; anemia/thrombocytopenia **transient**, profound in year 1 then resolved.
- **Course/duration:** chronic, lifelong.
- **Remission:** no spontaneous neutropenia remission; infection control via G-CSF + prophylaxis.
- **Intervention window:** early diagnosis + G-CSF/prophylaxis to prevent infantile sepsis; lifelong leukemia surveillance (by SCN analogy).
- **Reported follow-up:** to **age 5**; no MDS/AML reported in that window (paper does not comment).

---

## 9. Inheritance and Population

**Inheritance:** **autosomal recessive** `HP:0000007`; biallelic (compound heterozygous) *SRP68* LoF; trio-confirmed.

**Penetrance/expressivity/anticipation/mosaicism/founder:** unknown (n=1). No anticipation (not a repeat disorder). gnomAD: **0 homozygous LoF**, 15 heterozygous LoF — consistent with rarity and probable lethality of complete nullizygosity. Consanguinity not reported.

**Epidemiology:**
- SCN10 is **ultra-rare — a single reported case worldwide**; no subtype prevalence/incidence exists.
- Context (all SCN): MedlinePlus ≈ **1 in 200,000**. French registry population estimate (all CN subtypes): incidence at birth **2.6 ×10⁻⁵** (95% CI 2.04–2.8 ×10⁻⁵; ~23 new cases/yr; prevalence ~174 per 10M) (Donadieu, ASH 2020 abstract, *Blood* 2020;136 suppl:135912). Older minimal prevalence ~**6 per million** (Donadieu, *Orphanet J Rare Dis* 2011;6:26, PMID 21595885).
- **Sex/ethnicity/geography:** not determinable (single "Caucasian boy," France).

---

## 10. Diagnostics

**Clinical/lab (index + standard SCN workup):**
- **CBC/differential:** severe neutropenia (ANC <0.5; patient 0.2 ×10⁹/L). Presentation: WBC 6.1, neutrophils 0.2, monocytes 1.7, Hb 7.5 (iron deficiency), platelets 149 ×10⁹/L. Serial counts (twice-weekly ×6 weeks) exclude cyclic neutropenia.
- **Bone marrow aspirate** `NCIT:C15644`: promyelocytic maturation arrest + dysgranulopoiesis. Guideline: diagnostic BM with cytogenetics **before** G-CSF, to exclude MDS and as baseline (Fioredda 2023, PMID 37008163).
- **Antineutrophil antibody (GIFT)** to exclude autoimmune neutropenia.
- No specific biomarker/imaging/electrophysiology defines SCN10.

**Genetic testing (definitive):**
- Guideline strategy: negative first-level work-up → single-gene Sanger (*ELANE* first, ~45% of severe CN) or **multigene NGS panel** (>30 CN genes); if negative with high suspicion, **WGS + RNA-seq** (`NCIT:C101294`; Fioredda 2023 Box 6).
- In the index case a **targeted CN panel was negative**; **trio WES** `NCIT:C101295` found the *SRP68* variants — showing SRP68 is **often off legacy panels** and that **trio WES/WGS + RNA-seq/RT-PCR** are needed for intronic-splice and single-exon CNV alleles.
- The exon-1 deletion required **dosage analysis (qPCR/MLPA/array)**; the splice effect required **RT-PCR**. Analyze SRP68 with **both sequence and copy-number** methods. ClinVar lists both alleles Pathogenic (the paper gives no formal ACMG class).

**Differential diagnosis:** other congenital neutropenias with promyelocytic arrest — *ELANE*, *HAX1* (Kostmann), *G6PC3*, *JAGN1*, *CSF3R*, *GFI1*, *WAS*; other SRP-pathway neutropenias — **SRP54** (AD, with neurodevelopmental delay + exocrine pancreatic insufficiency; PMID 28972538, 29914977), **SRP19**/**SRPRA** (PMID 36223592); Shwachman-Diamond (*SBDS*). Exclude autoimmune/drug-induced neutropenia. **SRP68 distinguished** by AR inheritance and (in the single case) a purely hematologic phenotype with transient anemia/thrombocytopenia.

**Screening:** no newborn/carrier program for SCN10; cascade and carrier testing feasible once variants known.

---

## 11. Outcome / Prognosis

**SCN10-specific:** the single patient was alive and infection-free at **age 5** on G-CSF (printed "5–10 mg/kg/day" — an evident unit typo for µg/kg/day) + antibiotic prophylaxis, "**has not presented severe bacterial infections**" despite persistent severe neutropenia. No mortality, transformation, or organ-failure data (n=1, short follow-up).

**Context (SCN generally — not SCN10):**
- **Sepsis mortality** ~0.9%/yr; cumulative ~8% at 10 yr, ~10% at 15 yr (Rosenberg, *Blood* 2006, PMID 16497969; 15-yr update).
- **MDS/AML:** cumulative **~21% at 10 yr, ~22% at 15 yr** on long-term G-CSF; annual risk plateaus **~2.3%/yr after 10 yr** (Rosenberg 2006; *Br J Haematol* 2010, PMID 20456363). French registry: 2.7% at 10 yr, 8.1% at 20 yr (Donadieu, *Haematologica* 2005, PMID 15642668). MedlinePlus: ~20% develop MDS/leukemia.
- **Osteopenia/osteoporosis:** ~40% (MedlinePlus).
- **Prognostic factors:** poor G-CSF response / high dose requirement; somatic *CSF3R*, *RUNX1* mutations and monosomy 7 as transformation markers (Fioredda 2023). **Applicability to SRP68 unknown.**

---

## 12. Treatment

No SCN10-specific trials; management follows general SCN practice (Fioredda 2023, PMID 37008163; Donadieu 2011, PMID 21595885), as applied in the index case.

**Pharmacotherapy — mainstay:**
- **Recombinant G-CSF (filgrastim/lenograstim)** `NCIT:C1474` / `NCIT:C1287` — first-line to raise ANC and prevent infection. Index patient: G-CSF 5–10 µg/kg/day chronically to age 5; dose titrated to ANC >0.5–1.0 ×10⁹/L. Pivotal evidence: filgrastim 3.45–11.5 µg/kg/day gave "approximately 50% reduction in the incidence and duration of infection-related events" (Dale, *Blood* 1993;81:2496, PMID 8490166). **Caveat:** long-term high-dose G-CSF associated with dose-dependent MDS/AML risk (§11).
- **Antibiotic prophylaxis** `NCIT:C51993`, e.g. trimethoprim-sulfamethoxazole `NCIT:C909` (`CHEBI:9332` sulfamethoxazole + `CHEBI:45924` trimethoprim) — index patient on prophylaxis. Antifungal prophylaxis as indicated.

**Pharmacogenomics:** none established.

**Advanced therapeutics:**
- **Allogeneic HSCT** `NCIT:C46089` — curative; for G-CSF-refractory disease, very high G-CSF need, or MDS/AML. SCN EBMT outcomes (not SCN10): 3-yr OS 82%, TRM 17%, graft failure 10%, acute GVHD grade 2–4 21%, no secondary malignancies at median 4.6 yr (Fioredda, *Blood* 2015;126:1885, PMID 26185129).
- Gene/cell/RNA/targeted/immunotherapy: **none** for SCN10 (no SRP68-specific ClinicalTrials.gov entry).

**Surgical/supportive:** abscess incision/drainage; aggressive febrile-neutropenia management; meticulous oral/dental care; iron repletion; routine vaccination.

**Strategy:** G-CSF ± prophylaxis baseline → HSCT for refractoriness/transformation; lifelong annual marrow + cytogenetics/NGS surveillance (Fioredda 2023 Box 8).

---

## 13. Prevention

- **Primary:** disease itself not preventable; **infection prevention** is actionable — G-CSF, antibiotic (± antifungal) prophylaxis, oral hygiene, vaccination `NCIT:C15346`.
- **Secondary:** early genetic work-up in neutropenic infants; **leukemia surveillance** — annual marrow + cytogenetics + myeloid NGS (Fioredda 2023 Box 4/8).
- **Tertiary:** ANC/G-CSF-dose monitoring; timely HSCT.
- **Genetic counseling** `NCIT:C15240`: AR → 25% recurrence risk; carrier/cascade testing; **prenatal diagnosis and preimplantation genetic testing** feasible once both familial variants known.
- **Public-health/environmental:** not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologs (verified):** mouse *Srp68* (NCBI 217337; MGI:1917447); rat *Srp68* (363707; RGD:1305376); zebrafish *srp68* (446119); dog *SRP68* (403952); fly *Srp68* (39028, CG5064); yeast *SRP68* (855833, YPL243W). Taxa: *H. sapiens* `NCBITaxon:9606`, *M. musculus* `NCBITaxon:10090`, *R. norvegicus* `NCBITaxon:10116`, *D. rerio* `NCBITaxon:7955`, *C. lupus familiaris* `NCBITaxon:9615`, *D. melanogaster* `NCBITaxon:7227`, *S. cerevisiae* `NCBITaxon:4932`.
- **Natural disease in other species:** **none** — OMIA returned "No phene records found" for SRP68.
- **Comparative biology:** SRP/SRP68 cotranslational-targeting role conserved yeast→human; yeast SRP68 disruption destabilizes the whole SRP complex. This conservation supports mechanistic plausibility.
- **Zoonosis:** not applicable.

---

## 15. Model Organisms

- **No SRP68-specific SCN10 model has been published** (no mouse, zebrafish, or cellular model engineered to recapitulate SCN10, unlike SRP54/SRP19/SRPRA).
- **Mouse *Srp68* (MGI:1917447):** 15 alleles incl. KOMP conditional-ready null (*Srp68^tm1a(KOMP)Wtsi*, MGI:5428553; germline transmission "Unknown") and CRISPR null (*Srp68^em12Gpt*, MGI:7306814, del4977). **IMPC reports no phenotype and no viability call** (numFound 0) — homozygous-null viability **not experimentally established** publicly. Authors **speculate** null SRP68 is embryonic-lethal, extrapolating from *Srp72^−/−* mice.
- **Partner-gene context:** *Srp72* heterozygous loss in mice gave **no major hematopoietic disorder** (D'Altri, *Eur J Haematol* 2019;103:319, PMID 31254415); IMPC *Srp72* (MGI:1333795) records homozygous preweaning lethality/significant phenotypes.
- **Pathway models that DO recapitulate SRP-neutropenia (analogous, not SRP68):** *SRP54*-knockdown **zebrafish** → neutropenia + small exocrine pancreas; *srp54^+/−* viable/fertile with mild neutropenia (Carapito, PMID 28972538; Schürch, *Blood* 2021, PMID 33227812). *SRP19*/*SRPRA* modeled in **human iPSC differentiation + zebrafish** — "SRP-dependent protein processing... critically important for the differentiation of neutrophil granulocytes" (Linder, *Blood* 2023, PMID 36223592).
- **Applications:** the SCN10 "model" was patient primary fibroblasts and CD34⁺-derived granulocytic cultures. iPSC/zebrafish *srp68* models are a **suggested but unmet** research need.
- **Limitations:** no in-vivo SRP68 neutropenia model; complete loss may be lethal → needs hypomorphic/conditional strategies.
- **Resources:** MGI/IMPC (MGI:1917447), ZFIN (*srp68*), RGD (RGD:1305376), SGD (YPL243W), FlyBase (CG5064).

---

## Key references (verified)

1. **Schmaltz-Panneau B, et al. *Haematologica* 2021;106(4):1216–1219. PMID 32273475.** — Defining SCN10 case report; all primary data.
2. Linder MI, et al. *Blood* 2023;141(6):645–658. PMID 36223592. — SRP19/SRPRA neutropenia.
3. Carapito R, et al. *J Clin Invest* 2017. PMID 28972538. — SRP54 SCN, zebrafish.
4. Bellanné-Chantelot C, et al. *Blood* 2018;132(12):1318–1331. PMID 29914977. — SRP54 mechanism (ER stress/autophagy/P53).
5. Schürch C, et al. *Blood* 2021;137(10):1340–1352. PMID 33227812. — srp54 zebrafish.
6. Grotwinkel JT, et al. *Science* 2014;344:101–104. PMID 24700861. — SRP68 remodels SRP RNA.
7. Zhong Y, et al. *Nucleic Acids Res* 2024;52:5285–5300. PMID 38366771. — Cryo-EM SRP68/72.
8. Fioredda F, et al. *HemaSphere* 2023;7(4):e872. PMID 37008163. — European neutropenia guidelines.
9. Donadieu J, et al. *Orphanet J Rare Dis* 2011;6:26. PMID 21595885. — CN review/management.
10. Rosenberg PS, et al. *Blood* 2006;107:4628 (PMID 16497969); *Br J Haematol* 2010;150:196 (PMID 20456363). — Leukemia/sepsis risk.
11. Dale DC, et al. *Blood* 1993;81:2496. PMID 8490166. — Filgrastim trial.
12. Fioredda F, et al. *Blood* 2015;126:1885. PMID 26185129. — HSCT in SCN.
13. Donadieu J, et al. *Haematologica* 2005;90:45. PMID 15642668. — French registry MDS/AL.
14. D'Altri T, et al. *Eur J Haematol* 2019;103:319. PMID 31254415. — Srp72 mouse.
15. Bruner SD, et al. *Semin Hematol* 2026 (in press). PMID 42951711. — SRP-pathway hematopoietic disorders review.

**Database pages (no PMID):** OMIM 620534/604858; MedGen C5882756; MONDO:0957809 (OLS4); UniProt Q9UHB9; HGNC:11302; ClinVar VCV002582671/VCV002582672; gnomAD/GeneBe & ClinGen constraint; MedlinePlus "Severe congenital neutropenia"; Donadieu ASH 2020 (*Blood* 2020;136 suppl); MGI MGI:1917447/IMPC; OMIA (no SRP68 record); Ensembl VEP (rs2509675736).

**Data gaps:** OMIM/Orphanet full text bot-blocked (sourced via MedGen/UniProt/JAX); exact G-CSF ANC response in the index case; formal ACMG class in the original paper; SRP68 DepMap essentiality (not retrieved); any second patient/cohort; natural-history, QoL, transformation, penetrance, and SCN10-specific epidemiology — nonexistent given n=1.

---

**Bottom line:** SCN10 (SRP68) is a single-case, autosomal-recessive SRP-pathway congenital neutropenia. The mechanism — biallelic SRP68 loss → SRP dysfunction → defective ER protein targeting → IRE1/XBP1 ER stress → P53-dependent apoptosis + reduced proliferation → promyelocytic maturation arrest → neutropenia — is demonstrated in one patient's cells and strongly corroborated by the parallel SRP54/SRP19/SRPRA literature, but the gene–disease association remains **preliminary (GenCC Limited–Moderate; ClinGen uncurated)** pending additional families.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 39 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 1 |
| Quoted claims checked | 23 |
| Quoted claims found in source | 19 |
| Quoted claims **not** found in source | 4 |
| Quoted claims with nothing to check against | 12 |
| References weighed for topical relevance | 35 |
| On topic | 17 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:16179612` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1182/blood.2020008115` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.1242/jcs.02578` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `DOI:10.1126/science.1249094` *(abstract only)*: "binds to a RNA three-way junction, bends the RNA"
  - closest text in source: "The 7SL RNA is remodeled by the SRP68-RBD, which bends one domain of the RNA and remodels a loop, exposing two nucleotides, which allow direct interaction with the ribosome"
- `DOI:10.1182/blood-2017-12-820308` *(abstract only)*: "required long-term granulocyte colony-stimulating factor therapy with a poor response"
  - Text part not found as substring: 'required long-term granulocyte colony-stimulating factor therapy with a poor response' (note: only abstract available for DOI:10.1182/blood-2017-12-820308, full text may contain this excerpt)
- `PMID:37008163` *(abstract only)*: "should always undergo genetic screening"
  - Text part not found as substring: 'should always undergo genetic screening' (note: only abstract available for PMID:37008163, full text may contain this excerpt)
- `DOI:10.1097/HS9.0000000000000872` *(abstract only)*: "should always undergo genetic screening"
  - Text part not found as substring: 'should always undergo genetic screening' (note: only abstract available for DOI:10.1097/HS9.0000000000000872, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:32273475`: "a novel genetic entity of CN affecting another protein of the SRP complex"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:32273475`: "There was no familial medical history"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:32273475`: "null SRP68 variants would be lethal"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:32273475`: "the patient has not presented severe bacterial infections"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:32273475`: "we could not definitively exclude P53-independent pathways"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:32273475`: "SRP68 functions only as a heterodimeric structure with the SRP72 protein"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1093/nar/gkw1124`: "binds an extended linear motif of SRP68 with high affinity"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1053/j.seminhematol.2026.09.007`: "Germline mutations in SRP subunits, the SRP receptor, and SEC61 define a group of severe congenital neutropenia"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1182/blood.2020008115`: "show impaired unconventional splicing"
  - Reference did not resolve, so the quote could not be checked
- `PMID:16179612`: "The depletion of SRP72 and SRP68 induced sudden death"
  - Reference did not resolve, so the quote could not be checked
- `DOI:10.1242/jcs.02578`: "The depletion of SRP72 and SRP68 induced sudden death"
  - Reference did not resolve, so the quote could not be checked
- `PMID:32273475`: "a severe congenital neutropenia form with maturation arrest at the promyelocyte level, absolute neutrophil count below 0.5 × 10⁹/l, and early-onset severe bacterial infections"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 91 |
| Resolved | 73 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 8 |
| Not in the configured ontologies | 10 |
| Terms whose name was checked | 50 |
| Terms named correctly | 47 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0957809` (9 mentions) - the report calls it "neutropenia, severe congenital, 10, autosomal recessive", "MONDO", "OLS4"; MONDO calls it **neutropenia, severe congenital, 10, autosomal recessive**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0012136` (2 mentions) - the report calls it "Dysplastic granulopoesis", "Dysplastic granulopoiesis"; HP calls it **Dysplastic granulopoesis**
- `GO:0006614` (3 mentions) - the report calls it "SRP-dependent cotranslational protein targeting to membrane", "SRP-dependent cotranslational targeting of secretory/membrane proteins to the ER"; GO calls it **SRP-dependent cotranslational protein targeting to membrane**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0957809` - called "neutropenia, severe congenital, 10, autosomal recessive", "MONDO", "OLS4"
- `MGI:1917447` - called "Srp68", "Mouse *Srp68", "Resources:** MGI/IMPC"
- `HP:0012136` - called "Dysplastic granulopoesis", "Dysplastic granulopoiesis"
- `GO:0006614` - called "SRP-dependent cotranslational protein targeting to membrane", "SRP-dependent cotranslational targeting of secretory/membrane proteins to the ER"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `GARD:0026875` (3 mentions), reported as "GARD"
- `MGI:1917447` (10 mentions), reported as "Srp68", "Mouse *Srp68", "Resources:** MGI/IMPC"
- `OMIM:620534` (6 mentions)
- `MEDGEN:1851433` (1 mention)
- `UMLS:C5882756` (1 mention)
- `ORPHA:42738` (1 mention)
- `RGD:1305376` (2 mentions)
- `MGI:5428553` (1 mention)
- `MGI:7306814` (1 mention)
- `MGI:1333795` (1 mention), reported as "Srp72"