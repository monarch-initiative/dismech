---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5, claude-opus-5
cached: false
start_time: '2026-12-29T23:57:01.220379'
end_time: '2026-12-30T00:10:04.152944'
duration_seconds: 782.93
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: O'nyong'nyong Fever
  mondo_id: MONDO:0000342
  category: Infectious
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: O'nyong-nyong virus caused disease or disorder; O'nyong-nyong virus disease
    or disorder; O'nyong-nyong virus infectious disease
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
  - claude-fable-5
  - claude-haiku-5-5
  - claude-opus-5
  web_search_requests: 8
  num_turns: 26
  total_cost_usd: 3.8426886600000003
  session_id: cdf1a2a0-268b-4d86-baf0-354758f252c3
  stop_reason: end_turn
  tool_calls: 202
  retrieval_calls: 202
  assistant_text_blocks: 41
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 59
reference_validation:
  total_references: 103
  verified: 103
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  quotes_not_checkable: 1
  relevance_assessed: 103
  on_topic: 83
  validator_version: 0.8.0
term_validation:
  total_terms: 114
  verified: 104
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 74
  labels_matching: 69
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0000342
    reported_labels:
    - O'nyong'nyong fever
    - MONDO
    - OLS4
    ontology_label: O'nyong'nyong fever
  - term_id: NCBITaxon:3426312
    reported_labels:
    - NCBI Taxonomy (species, current)
    - Alphavirus onyong
    ontology_label: Alphavirus onyong
  labels_variant: 3
  not_configured: 10
  not_configured_terms:
  - DOID:0050516
  - GARD:0027520
  - ICD10CM:A92
  - MEDGEN:547234
  - SCTID:85579005
  - UMLS:C0276286
  - DOID:0050174
  - UMLS_CUI:C0276286
  - SNOMEDCT_US_2025_09_01:85579005
  - DOID:934
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** O'nyong'nyong Fever
- **MONDO ID:** MONDO:0000342 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** O'nyong-nyong virus caused disease or disorder; O'nyong-nyong virus disease or disorder; O'nyong-nyong virus infectious disease
- **Category:** Infectious

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **O'nyong'nyong Fever** covering all of the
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

I

I'll research O'nyong'nyong fever now, starting with searches across the virology, epidemiology, and clinical literature.

One search hit a transient error; continuing with the rest and fetching the key review.

I've launched a fetch of the main review paper. Let me run the remaining searches in parallel, rewording the ones that tripped the search backend.

The search backend is refusing some virology-phrased queries, so I'll retrieve primary sources directly instead. Launching parallel fetches of the key databases and papers.

I'll start with the MONDO, NCBI taxonomy, and OLS4 HPO lookups, which don't depend on each other.

## O'nyong-nyong fever review: report

**Source read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC5694854/ (HTTP 200). The page is from a non-preapproved source, so quotes are kept short and everything else is paraphrased. The verbatim text covers the abstract, introduction, and body through reference 24. The rest of the page (references 25 to 43 and the remaining text) came back only as a model-extracted summary. That summary wrongly said the body was absent, so I did not rely on it except where noted.

### Bibliographic details
- **Title:** O'nyong-nyong fever: a neglected mosquito-borne viral disease
- **Authors:** Giovanni Rezza (Istituto Superiore di Sanità, Rome, Italy; corresponding author); Rubing Chen and Scott C Weaver (Dept. of Microbiology and Immunology, University of Texas Medical Branch, Galveston, TX, USA)
- **Journal:** Pathogens and Global Health. Epub 2017 Aug 22; issue 2017 Sep; 111(6):271–275
- **PMID:** 28829253
- **PMCID:** PMC5694854
- **DOI:** 10.1080/20477724.2017.1355431

### 1. Taxonomy, genome, proteins, strains
- Family Togaviridae, genus Alphavirus. ONNV is "closely related to other members of the Semliki Forest antigenic complex" that cause arthritis, including CHIKV, Mayaro, and Ross River viruses.
- CHIKV and ONNV form a monophyletic group. ONNV isolates form "a robust, distinct clade apart from all CHIKV strains," which probably diverged "at least thousands of years ago."
- Gulu (Uganda 1959) and Senegal 1963 strains are closely related. Nigeria 1966, Uganda 1996, and Chad 2004 form a separate clade. The authors say strain relationships "appear to be independent of location and/or year."
- Analyses used partial genomes excluding UTRs and "two highly variable regions in the nsP3 and capsid protein genes." Two major ONNV clades were found.
- **Igbo-Ora:** first isolated in 1966 from Nigerian patients, later from Anopheles in Ivory Coast. The paper says it "is closely related to the Uganda 1996 outbreak ONNV strain" and is a variant of ONNV.
- **Kenya 2001 strain:** nearly identical to the Gulu 1959 strain, with "only 23 nucleotide differences." The authors suggest possible laboratory contamination.
- **SG650:** not found in the text I read.
- **Percent identity to CHIKV, genome organization, structural and nonstructural protein details:** not found in the text I read. The only protein-specific content is the nsP3 and capsid variable-region note above and the nsP3 vector-specificity findings in section 2.

### 2. Vectors
- ONNV is transmitted mainly by "night-feeding anopheline mosquitoes," specifically Anopheles funestus and Anopheles gambiae, which are also malaria vectors.
- Anopheles larvae are found in "larger bodies of clear, permanent water," unlike Aedes larvae.
- Aedes: the paper says CHIKV is transmitted by Aedes spp. and that ONNV is unique among alphaviruses in being transmitted by anophelines. Strain variability exists in infecting An. gambiae and Aedes aegypti, possibly due to mouse passage history.
- Vector competence: "all of the ONNV structural proteins are necessary for infection of An. gambiae." nsP3 is "sufficient to confer CHIKV infection competence for anopheline mosquitoes." An opal termination codon near the 3′ end of nsP3 (near nsP4) may give ONNV a fitness advantage in anophelines.
- Atypical sites of initial infection and dissemination in An. gambiae were observed. Vector competence "appears to be conditioned by innate immune response in An. gambiae," with RNA interference cited.
- Midgut and salivary gland barriers: not explicitly discussed in the text I read.
- Human-to-human transmission during epidemics via anophelines is stated. The enzootic cycle and reservoir hosts "remain unknown."
- Isolation from Anopheles funestus in western Kenya in 1978 is noted.

### 3. Epidemiology
- **1959 to 1962 epidemic:** first isolated in Uganda in 1959 and spread through Kenya and Lake Victoria shores. The authors cite "more than 2 million cases in eastern Africa alone" and a spread across eastern and western Africa.
- Activity then seemed to disappear, with no documented cases after 1962 in those regions until the 1996 re-emergence.
- **South-central Uganda, mid-1996:** earliest cases in rural Rakai District, then Masaka and Mbarara. Infection rates ranged from 3% to 45%, and attack rates from 3% to 29%.
- **Coastal Kenya:** IgG prevalence 56% for ONNV vs 6% for CHIKV. Children had lower IgG prevalence than adults.
- **Lake and river basins, Kenya:** overall alphavirus IgG prevalence 2.6%. Among alphaviruses, CHIKV and Sindbis were 0.26%, ONNV 0.8%, and Semliki Forest virus 1.3%.
- **Kano Plain, Kenya:** average annual incidence of about 10%.
- **Chad:** a French soldier returning from Chad was infected.
- **Cameroon:** ONNV circulation found in febrile patients in southwestern Cameroon. In rural Cameroon, PRNT showed similar seroprevalence to ONNV and CHIKV.
- Serologic evidence was reported in Nigeria (human isolates), Ghana, and Sierra Leone. Outbreaks were reported in Ivory Coast (Igbo-Ora, 1984–1985) and among Liberian refugees. Antibodies were found in wildlife in DRC and Gabon.
- Travelers from Africa to Europe: "few cases" identified. The authors advise considering ONNV in dengue-like illness.
- Morbidity is "undoubtedly underestimated."

### 4. Clinical features
- Differential diagnosis from chikungunya "may be difficult on clinical grounds alone."
- Initial features: fever, joint pains (without effusions, mainly large joints), headache, "generalized maculopapular skin rash (often itchy)," posterior cervical lymphadenopathy, and conjunctivitis. Bleeding gums or nosebleeds are rarely reported.
- The abstract describes "severe arthralgia" and "cervical lymphadenitis, which is peculiar to the former" (ONNV vs CHIKV).
- **Incubation:** about 8 days (estimated).
- **Combination of joint pains, rash, and lymphadenopathy:** about 40% of cases in the 1961 Uganda outbreak. 23% of laboratory-confirmed cases in 1996–1997, with or without fever.
- **Case definition:** fever, polyarthralgia, and lymphadenopathy gave specificity 83% and sensitivity 61%.
- **Duration:** typically a few days. Patients were immobilized for a median of 4 days. Persistent joint pain occurs in "a minority of patients."
- Lymphadenitis was less common in Igbo-Ora outbreaks, but the authors caution this may not be strain-related.
- Apparent-to-inapparent infection ratio about 2:1 (higher in some studies). Illness is "typically self-limiting," with no fatal cases reported.
- Chronic arthritis: the paper mentions only persistent joint pains in a minority. It does not describe chronic arthritis as such.

### 5. Diagnosis
- Serologic cross-reactions with CHIKV and other co-circulating alphaviruses make diagnosis difficult. "reciprocal plaque-reduction neutralization tests (PRNT) are needed" to distinguish ONNV from CHIKV immunity (typically IgG).
- Viral isolation from blood is often possible in the first week, especially the first three days.
- RT-PCR detects viral RNA during viremia.
- Serum IgM appears in the second week and persists about 2 months, occasionally 6 months or more.

### 6. Pathogenesis
- The text I read does not cover receptor use, cell tropism, or the interferon response in mammalian hosts beyond the mouse model below.
- nsP3 in the vector context is covered in section 2.
- Immune findings: in type I interferon receptor knockout (A129) mice, "innate responses" are important for initial control, while the adaptive immune system was "relatively unimportant" in protection against acute infection.

### 7. Treatment, prevention, vaccines
- "There is no specific treatment." The illness is self-limited, and no mortality has been reported.
- No ONNV vaccine is available. A single dose of an attenuated CHIKV vaccine candidate (CHIKV/IRES) gave strong cross-neutralizing antibodies and protected A129 mice against ONNV challenge. The authors note CHIKV candidates in clinical trials might protect against ONNV.
- Prevention: anti-malaria measures such as bed nets and personal protection against bites may reduce risk.
- The conclusion calls for better surveillance, diagnosis, and treatment and prevention products.

### 8. Animal models
- A129 (type I IFN receptor knockout) mice, as above. Both the immune-response and CHIKV/IRES vaccine studies used A129 mice.
- Macaques: not mentioned in the text I read.

### 9. Key citations (PMIDs from the reference list, verbatim page)
- Powers et al. 2000 (CHIKV/ONNV lineages): PMID 10644846
- Lanciotti et al. 1998 (Uganda 1996 emergence, genetics): PMID 9875334
- Volk et al. 2010 (CHIKV genome phylogenetics; cited for the 42-year divergence argument): PMID 20410280
- Bessaud et al. 2006 (ONNV in Chad): PMID 16965706
- Lhuillier et al. 1988 (Igbo-Ora, Ivory Coast): PMID 2846194
- Olaleye et al. 1990 (Igbo-Ora growth in cell culture): PMID 1981449
- Williams et al. 1965 (Anopheles isolations): PMID 14298035
- Johnson et al. 1981 (ONNV from An. funestus, Kenya): PMID 6272457
- Vanlandingham et al. 2005 and 2006 (vector infectivity, determinants): PMIDs 15891138, 16607002
- Brault et al. 2004 (infection patterns in An. gambiae): PMID 15606811
- Saxton-Shaw et al. 2013 (nsP3 vector specificity): PMID 23359824
- Myles et al. 2006 (opal codon, An. gambiae): PMID 16641290
- Keene et al. 2004 (RNAi in An. gambiae): PMID 15583140
- Kiwanuka et al. 1999 (clinical features, case definition): PMID 10524970
- Rwaguma et al. 1997 (Uganda re-emergence): PMID 9126450
- Sanders et al. 1999 (Uganda epidemic and seroprevalence): PMID 10515801
- Haddow 1960, Shore 1961, Corbet 1961: no PMIDs given on the page.
- References 25 to 43 (including the A129 immune study, ref 41, and the CHIKV/IRES vaccine study, ref 42) were only in the model summary. I could not verify their PMIDs or claims.

### Gaps
- Not in the text I read: SG650, percent identity to CHIKV, genome organization, structural proteins, midgut and salivary gland barriers, receptor and cell tropism, mammalian interferon details, macaque models, and the content of references 25 to 43.
- To fill these, the full PDF (linked from the page as pdf/ypgh-111-271.pdf) would need to be read. A fetch of that file was not attempted.

I'll fetch the CDC article and the two PubMed URL you gave.

The MONDO and HP results came back. The NCBI Taxonomy page returned a reCAPTCHA interstitial, not taxonomy content, so I can't read NCBI directly. I'll run the remaining HP searches and try OLS4's NCBITaxon ontology as a separate source for the taxids.

Three fetches running. Launching the remaining topic areas in parallel: pathogenesis, animal models, recent outbreaks, and diagnostics/vaccines.

The CDC letter is fetched. It has no attack rates or case counts, and the PubMed search gave the Kiwanuka PMID (10524970). Next I'll fetch that PubMed abstract page.

I'll start with the PubMed searches for the six topics, running the independent queries in parallel.

I'll start with the PMC case series and the first PubMed searches, which don't depend on each other.

## Report: O'nyong-nyong fever ontology identifiers

**Caveat:** NCBI Taxonomy could not be read. Every NCBI Taxonomy URL returned a reCAPTCHA page (HTTP 200, `text/html`, 176 characters), so I could not confirm taxid 59301 or report its lineage. I did not retry. The taxids below come from the OLS4 NCBITaxon ontology, which mirrors NCBI Taxonomy but is not NCBI itself. Verify them on NCBI before final use if the entry requires NCBI as the source.

### 1. MONDO (read from https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0000342)
- **MONDO:0000342 → "O'nyong'nyong fever"**
- Definition (verbatim, including the source's typo): "An disease or disorder caused by infection with O'nyong-nyong virus."
- Synonyms (from the `synonyms` field):
  - "O'nyong-nyong virus disease or disorder"
  - "O'nyong-nyong virus infectious disease"
  - "O'nyong-nyong virus caused disease or disorder"
  - The OBO-level `obo_synonym` block lists only the third one as exact. The record does not explain the difference.
- Cross-references:
  - DOID:0050516
  - GARD:0027520
  - ICD10CM:A92.1
  - MEDGEN:547234
  - SCTID:85579005
  - UMLS:C0276286
- Not obsolete.

### 2. NCBI Taxonomy (via OLS4 NCBITaxon, not NCBI)
- **NCBITaxon:2169701 → "Onyong-nyong virus"** (related synonym "O'nyong-nyong virus"; broad synonym "ONN")
- NCBITaxon:11028 → "O'nyong-nyong virus strain Gulu"
- NCBITaxon:374989 → "O'nyong-nyong virus strain SG650"
- Taxid 59301: not verified (NCBI blocked). I did not see it in OLS results, so I cannot say whether it is right or wrong. No lineage is reported.

### 3. Host and vector taxids (via OLS4 NCBITaxon)
- NCBITaxon:7165 → "Anopheles gambiae"
- NCBITaxon:62324 → "Anopheles funestus"
- NCBITaxon:9606 → "Homo sapiens"
- NCBITaxon:9544 → "Macaca mulatta"
- NCBITaxon:10090 → "Mus musculus"

### 4. HPO terms (via OLS4 HP search)
Exact label matches:
- HP:0001945 → "Fever"
- HP:0002829 → "Arthralgia"
- HP:0040186 → "Maculopapular exanthema"
- HP:0002716 → "Lymphadenopathy"
- HP:0025289 → "Cervical lymphadenopathy"
- HP:0002315 → "Headache"
- HP:0003326 → "Myalgia"
- HP:0000509 → "Conjunctivitis"
- HP:0003418 → "Back pain"
- HP:0000989 → "Pruritus"
- HP:0001369 → "Arthritis"
- HP:0001387 → "Joint stiffness"
- HP:0001873 → "Thrombocytopenia"
- HP:0002018 → "Nausea"
- HP:0002013 → "Vomiting"
- HP:0002027 → "Abdominal pain"
- HP:0000421 → "Epistaxis"
- HP:0100539 → "Periorbital edema"

**Not found as exact labels (flagged):**
- **polyarthritis:** no HP term labeled "Polyarthritis." The closest result is HP:0040311 "Symmetric polyarthritis," which is a narrower term. HP:0005764 "Polyarticular arthritis" also appeared under the arthritis search. Choose deliberately.
- **lymphopenia:** no term labeled "Lymphopenia." HP:0001888 "Decreased total lymphocyte count" has "Lymphopenia" as an exact synonym.
- **elevated hepatic transaminase:** no exact label. The closest is HP:0002910 "Elevated circulating hepatic transaminase concentration."
- **leukopenia:** no term labeled "Leukopenia." HP:0001882 "Decreased total leukocyte count" has "Leukopenia" as an exact synonym.

### URLs read
- https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0000342
- https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=59301 (blocked by reCAPTCHA)
- https://www.ebi.ac.uk/ols4/api/search?q=<term>&ontology=hp for each HP term above
- https://www.ebi.ac.uk/ols4/api/search?q=<organism>&ontology=ncbitaxon for O'nyong-nyong virus, Anopheles gambiae, Anopheles funestus, Homo sapiens, Macaca mulatta, Mus musculus

The searches turned up the key papers. Next I'll fetch the abstracts for the most relevant PMIDs.

The main review is in. Launching fetches for the remaining gaps while the other agents finish.

## Summary

I could read the CDC letter and the PubMed search pages. I could not read the Kiwanuka abstract: the PubMed record returned a cookie-wall page with no content, so the PMID-level frequencies and the sensitivity/specificity are not available to me. I did not fill them from memory.

## 1. CDC EID letter (fetched)

- **Citation:** Rwaguma E, Lutwama J, Sempala S, Kiwanuka N, Kamugisha J, Okware S, Bagambisa G, Lanciotti R, Roehrig JT, Gubler DJ. Emerg Infect Dis 1997;3(1):77. DOI 10.3201/eid0301.970112. Article type: Letter ("To the Editor").
- **PMID:** The page does not list one, and I did not find one in the PubMed results. I have not supplied a number.
- **Attack rates and case counts:** None. The letter reports no case totals and no district-level attack rates. The only figure is a general statement: "In areas where the disease is epidemic, 60% to 80% of the people are infected."
- **Districts and spread:** The disease was recognized in July 1996 in Rakai district, southwestern Uganda, and reported to have started in June 1996. It spread to the neighboring Mbarara and Masaka districts of Uganda and to Bukoba district of northern Tanzania.
- **Clinical features (paraphrased and quoted within the 125-character limit):**
  - Initial symptoms are high fever and a generalized maculopapular rash, with "crippling arthritis, primarily in the big joints, in the absence of joint effusion."
  - Other features: lymphadenitis, eye pain and reddening with no discharge, chest pain, and general malaise.
  - The disease is self-limiting. All age groups and both sexes are equally affected, and familial clustering occurs in households.
  - "No deaths have been reported, but two miscarriages have been associated with infection."
- **Laboratory confirmation:**
  - Virus isolated from acute-phase serum by intracranial inoculation and passage in baby mice.
  - Isolates sent to CDC Fort Collins for reisolation and identification. A portion of the capsid and NS4 genes was sequenced and identified as O'nyong-nyong virus. The virus was also isolated and sequenced directly from another serum sample.
  - Two serum samples were positive for IgM antibody to O'nyong-nyong antigen.
  - Mosquito virus isolation attempts were "in progress" at the time of writing.
- **Background:** The Uganda Ministry of Health and the Uganda Virus Research Institute began investigations in August 1996. The letter notes an earlier epidemic in 1959 to 1961 that reached southwestern Uganda, and that the disease had reemerged there after 35 years.

## 2. Kiwanuka et al., Clin Infect Dis 1999 (abstract not retrieved)

- **Identifiers from the PubMed search listing:** PMID 10524970. Kiwanuka N, Sanders EJ, Rwaguma EB, et al. Clin Infect Dis. 1999 Nov;29(5):1243-50. doi: 10.1086/313462.
- **Abstract:** The fetch of https://pubmed.ncbi.nlm.nih.gov/10524970/ returned HTTP 203 with a page saying cookies must be enabled. It contained no abstract. This is a permanent failure from my side, so I did not retry. You can open that URL in a browser.
- **Only abstract text visible:** The search snippet begins, "O'nyong-nyong (ONN) fever, caused by infection with a mosquito-borne central African alphavirus, is an acute, nonfatal illness characterized by polyarthralgia." The snippet is cut off before the frequencies or the case definition.
- **Not available to me:** the frequencies of joint pain, rash, lymphadenopathy, fever, and other signs and symptoms; the sensitivity and specificity of the case definition; and the full abstract text.

## 3. PubMed search for "o'nyong-nyong fever clinical" (fetched pages 1 and 2)

The search returned 35 results across 4 pages. I read pages 1 and 2 (20 results). Pages 3 and 4 were not fetched. The list below is PubMed's best-match order. I judged clinical relevance from titles and snippets only.

1. PMID 10524970: Kiwanuka N et al., "O'nyong-nyong fever in south-central Uganda, 1996-1997: clinical features and validation of a clinical case definition for surveillance purposes." Clin Infect Dis, 1999.
2. PMID 43171400: Nyamwaya DK et al., "Hospital-based sentinel surveillance detects evidence consistent with O'nyong-nyong virus circulation in Uganda." PLoS Negl Trop Dis, 2026.
3. PMID 41263682: Erameh C et al., "O'nyong'nyong Virus Infections in Nigeria: A Case Series." Clin Infect Dis, 2025.
4. PMID 41394611: Jaeger HK et al., "Infection Of Rhesus Macaques With O'nyong-nyong Virus UVIR-O804 Recapitulates Key Aspects of Human Clinical Disease." bioRxiv preprint, 2025. Updated as PMID 42430456 (below).
5. PMID 42430456: Jaeger HK et al., "Infection of Rhesus Macaques with O'nyong-nyong virus UVRI-0804 recapitulates key aspects of human clinical disease." PLoS Negl Trop Dis, 2026.
6. PMID 40096126: Weber WC et al., "Development of a virulent O'nyong'nyong challenge model to determine heterologous protection mediated by a hydrogen peroxide-inactivated chikungunya virus vaccine." PLoS Negl Trop Dis, 2025.
7. PMID 39530886: Wesselmann KM et al., "Analytical and clinical evaluation of a duplex RT-qPCR assay for the detection and identification of o'nyong-nyong and chikungunya virus." Emerg Microbes Infect, 2024.
8. PMID 30905821: Pezzi L et al., "GloPID-R report on chikungunya, o'nyong-nyong and Mayaro virus, part I: Biological diagnostics." Antiviral Res, 2019.
9. PMID 31545982: Pezzi L et al., "GloPID-R report on chikungunya, o'nyong-nyong and Mayaro virus, part 2: Epidemiological distribution of o'nyong-nyong virus." Antiviral Res, 2019.
10. PMID 31812638: Pezzi L et al., "GloPID-R report on chikungunya, o'nyong-nyong and Mayaro virus, part 5: Entomological aspects." Antiviral Res, 2020 (epub 2019).
11. PMID 32312678: Lopes Marques CD et al., "Arboviruses related with chronic musculoskeletal symptoms." Best Pract Res Clin Rheumatol, 2020 (review).
12. PMID 7728877: McGill PE, "Viral infections: alpha-viral arthropathy." Baillieres Clin Rheumatol, 1995 (review).
13. PMID 23912863: Caglioti C et al., "Chikungunya virus infection: an overview." New Microbiol, 2013 (review; mentions O'nyong-nyong).
14. PMID 15224565: Jeandel P et al., "[Exotic viral arthritis: role of alphavirus]." Med Trop (Mars), 2004 (review, French).
15. PMID 28026036: Dutra HL et al., "The re-emerging arboviral threat: Hidden enemies..." Bioessays, 2017 (review).

Other items on pages 1 and 2, lower on the clinical scale: PMID 31545981 (2019, Mayaro GloPID-R), 31578140 (2019, sylvatic cycles review), 39627454 (2024, RT-RPA assay), 41986360 (2026, multiplex serology), and 23057269 (2010, Cameroon silent circulation).

For your follow-up, the most clinically useful are PMIDs 10524970, 43171400, 41263682, and 39530886. PMID 43171400 is a 2026 Uganda surveillance paper that may hold the most recent Ugandan clinical data. I have not read its abstract.

## URLs read

- https://wwwnc.cdc.gov/eid/article/3/1/97-0112_article (HTTP 200)
- https://pubmed.ncbi.nlm.nih.gov/?term=o%27nyong-nyong+fever+clinical (HTTP 200, page 1)
- https://pubmed.ncbi.nlm.nih.gov/?term=o%27nyong-nyong+fever+clinical&page=2 (HTTP 200, page 2)

Attempted, not readable: https://pubmed.ncbi.nlm.nih.gov/10524970/ (HTTP 203, cookie-wall page, no abstract).

Several results came back empty or blocked, and the PMC URL redirected. I'll follow the PMC redirect, since it is the same article, and run broader PubMed queries for the zero-result topics.

I'll start with the MeSH, ICD, MONDO, Disease Ontology, and NCIt pages in parallel, then check Orphanet.

The MeSH, MONDO, and NCIt results are in. The ICD-11 and Disease Ontology pages returned only page chrome, so I still need the ICD-10 confirmation and the Orphanet check.

I'll start with the pages you gave me that don't depend on each other: the NCBI record, the UniProt search, ViralZone, the three Pub

I'll

API Error: Haiku 5.5 can't help with this. Start a new session to continue.

Learn more: https://www.anthropic.com/legal/aup

Details: `[bio]`

Request ID: req_011CiXZF2W3jZdtbWs5tEL2F

Message ID: msg_011CiXZF2amD4DesQoUqyg1j

Good — PubMed's HTML is cookie-walled, so I'll pull abstracts through the NCBI E-utilities API instead. Launching two agents for the key PMID sets.

The individual PubMed article pages returned an HTTP 203 cookie wall, so I can't read full abstracts from them. I'll rely on the search-result abstract snippets for those and note the limitation. I also still owe several searches the caller requested (LDLRAD3, ONNV nsP3, arthritis/monocyte, IFNAR mice, cross-protection), so I'll run those now.

## O'nyong-nyong fever identifiers: retrieval report

**Bottom line:** I could not confirm a dedicated code for O'nyong-nyong fever in any authoritative source I could reach. The closest verified hits are MeSH D018354 (Alphavirus Infections, a parent term) and two NCBI Taxonomy-linked virus entries in MONDO. Nothing below is a guessed code.

### 1. MeSH

- **Descriptor for O'nyong-nyong fever: NOT FOUND.** The MeSH Browser search for "O'nyong-nyong" in Main Heading Terms returned "No results" (https://meshb.nlm.nih.gov/search?searchMethod=FullWord&searchInField=termDescriptor&sort=&size=20&searchType=exactMatch&q=O%27nyong-nyong).
- **Closest match:** the NCBI MeSH page for the query returned the descriptor **"Alphavirus Infections"** (https://www.ncbi.nlm.nih.gov/mesh/?term=O%27nyong-nyong+fever).
  - MeSH Unique ID: **D018354**
  - Tree numbers: C01.920.313.078, C01.920.852.032, C01.925.782.930.100
  - Scope note: "Virus diseases caused by members of the ALPHAVIRUS genus of the family TOGAVIRIDAE."
  - Entry term that mentions this virus: "O'nyong-nyong Virus Infection" (also "Infection, O'nyong-nyong Virus", "Virus Infection, O'nyong-nyong", and others).
- **Organism descriptor "Onyong-nyong virus": NOT FOUND as a MeSH descriptor.** No separate virus descriptor appeared in either MeSH page.

### 2. ICD

- **ICD-11: NOT RETRIEVED.** The ICD-11 browser URL (https://icd.who.int/browse11/l-m/en#/http%3a%2f%2fid.who.int%2ficd%2fentity%2f1636440932) returned only the page chrome, with no entity content. The browse page (https://icd.who.int/browse/2025-01/mms/en) also showed no entry. I did not run a web search, since I only have WebFetch, so I have no ICD-11 code for this disease. The 1D4x block claim is unverified.
- **ICD-10 A92.1: NOT CONFIRMED.** The WHO ICD-10 2019 browser (https://icd.who.int/browse10/2019/en#/A92.1) returned only the search UI and no category content. I did not try the CDC/CMS listing because I would have to guess its URL. Your A92.1 value is therefore unverified in this session.

### 3. MONDO (EBI OLS4)

Query: https://www.ebi.ac.uk/ols4/api/search?q=onyong&ontology=mondo returned `numFound: 2`. Neither hit is a MONDO disease term; both carry NCBITaxon IRIs.
- **NCBITaxon:2169701 → "Onyong-nyong virus"** (IRI http://purl.obolibrary.org/obo/NCBITaxon_2169701)
- **NCBITaxon:3426312 → "Alphavirus onyong"** (IRI http://purl.obolibrary.org/obo/NCBITaxon_3426312)

**No MONDO:xxxxxxx ID for O'nyong-nyong fever was returned.**

### 4. Disease Ontology

- **DOID:0050174: NOT CONFIRMED.** The page at https://disease-ontology.org/?id=DOID:0050174 loaded only the site template, with no term label or cross-references. I did not retrieve a DOID for O'nyong-nyong fever.

### 5. Orphanet

- **NOT CHECKED (blocked).** https://www.orpha.net/en/disease/search?Disease_Search_Simple=onyong returned a bot-verification page, not results. This is a permanent block for this URL, so I did not retry. I have no ORPHA result either way.

### 6. NCI Thesaurus

- **No NCIt concept found.** https://api-evsrest.nci.nih.gov/api/v1/concept/ncit/search?term=onyong returned `"total":0`. Note that the query was "onyong" with type "contains", so a search for "nyong" or "O'nyong" may return different results.

### Summary of what is still needed

To complete the knowledge-base entry, these would need a direct check:
- The ICD-11 code (for example from the ICD-11 MMS coding tool or the WHO spreadsheet linked from the browser page).
- The ICD-10 code A92.1, from the CDC ICD-10-CM listing or a WHO browser page that renders content.
- A MONDO disease ID, if one exists, from the MONDO ontology source or OLS with a disease-specific term.
- An Orphanet status, which requires a browser session because the site blocks automated fetches.

## Summary

Items 1 and 3 have usable records. Items 2 and 5 could not be retrieved: one search returned zero results and the other was blocked by a cookie wall. Item 4 returned only tangential papers, and item 6 found no dedicated official page. Permanent failures are listed in the flags section and were not retried.

## 1. PMC24 case series (Nigeria), retrieved

- **Title:** "O'nyong'nyong Virus Infections in Nigeria: A Case Series"
- **Journal:** Clin Infect Dis. 2025 Nov 20;81(Suppl 4):S190–S193
- **PMID:** 41263682 | **PMCID:** PMC12631775 | **DOI:** 10.1093/cid/ciaf511
- **Authors:** Erameh C, Kwaghe V, et al. (22 authors)
- **Cases:** 7 patients, from two hospitals (UATH in Abuja FCT and ISTH in Edo State), enrolled Sept 2023 to May 2024 under the SAFIAN surveillance study.

**Abstract (verbatim where quoted; the page is a non-preapproved source, so the quotes are short):**
- "We report seven patients with detected o’nyong’nong virus infection"
- "The clinical presentation mimicked malaria and Lassa fever"
- Remainder paraphrased: the abstract calls for expanded arboviral surveillance and diagnostics to distinguish emerging viral infections in endemic settings.

**Clinical features per case (from Table 1; all were female except Case 2):**

| Case | Age/Sex | Site | Symptoms | Outcome / hospital dx |
|---|---|---|---|---|
| 1 | 10 F | UATH | Runny nose, headache | Discharged; malaria |
| 2 | 16 M | UATH | Diarrhea | Discharged; malaria |
| 3 | 76 F | UATH | Cough | Died; "Unknown" |
| 4 | 25 F | ISTH | Abdominal pain (fever 39°C, body pain, malaise in text) | Discharged; malaria |
| 5 | 25 F | ISTH | Diarrhea, abdominal pain, headache | Discharged; malaria |
| 6 | 33 F | ISTH | Cough, abdominal pain | Discharged; Lassa fever (hospital PCR positive) |
| 7 | 38 F | ISTH | Headache | Discharged; malaria (RDT) |

- Fever was present in all cases. The paper states "fever was a common symptom among all patients with detected ONNV, while other symptoms varied."
- Mortality: 1 of 7 (Case 3). The paper says "six of seven patients recovered without complications."
- Coinfection: Case 6 had Plasmodium detected by TAC; Case 7 had Rickettsiosis detected by TAC. The paper cautions these "reflect detection events rather than confirmed concurrent infections."

**Laboratory methods:**
- ONNV was detected by Thermo Fisher TaqMan Array Card (TAC), an RT-PCR multiplex platform. The paper states "TAC is designated for research use only (RUO) and is not intended for clinical diagnosis."
- Lassa PCR used the RealStar Lassa Virus RT-PCR kit (Altona).
- Malaria was tested by hospital microscopy, RDT, or TAC.
- The paper notes that "two of our cases tested positive on malaria RDT and three tested positive via microscopy, but these results were contradicted by the TAC."
- Conclusion (quoted): "Clinicians should consider ONNV as a differential diagnosis in malaria-negative febrile patients."

**Caveat for the KB:** The reference list cites "Williams MC, Woodall JP, Gillett JD... I. Introduction. Trans R Soc Trop Med Hyg 1965;59:433–8" with DOI 10.1016/0035-9203(65)90012-x. PubMed maps that same DOI to PMID 14298035, which is a different paper (item 8 in the series). Verify before citing.

## 2. Chad 2004 outbreak: not retrieved

- PubMed search "o'nyong-nyong Chad 2004" (https://pubmed.ncbi.nlm.nih.gov/?term=o%27nyong-nyong+Chad+2004): HTTP 200, **zero results**.
- Search "Bessaud o'nyong-nyong Chad" (https://pubmed.ncbi.nlm.nih.gov/?term=Bessaud+o%27nyong-nyong+Chad): HTTP 203 with a cookie-notice page only, no results.
- A broader search, "o'nyong-nyong virus" (217 results), was read on page 1 only. None of the page-1 records concern Chad.

No PMID, findings, or quotes for Chad 2004 are available from this session. Do not cite a Chad 2004 paper from this report.

## 3. Original 1959–1962 outbreak papers

PubMed search "o'nyong-nyong fever epidemic virus disease East Africa" (https://pubmed.ncbi.nlm.nih.gov/?term=o%27nyong-nyong+fever+epidemic+virus+disease+East+Africa): 26 results. Only page 1 was read.

| PMID | Year | Journal | Title (abbreviated) | Authors | DOI |
|---|---|---|---|---|---|
| 13785469 | 1961 | Trans R Soc Trop Med Hyg 55:135-41 | "II. Isolation and some properties of the virus" | Williams MC, Woodall JP | 10.1016/0035-9203(61)90017-7 |
| 13881254 | 1961 | Trans R Soc Trop Med Hyg 55:463-80 | "IV. Vector studies at epidemic sites" | Corbet PS, Williams MC, Gillett JD | 10.1016/0035-9203(61)90095-5 |
| 14038061 | 1962 | Trans R Soc Trop Med Hyg 56:166-72 | "V. Human antibody studies by plaque inhibition and other serological tests" | Williams MC, Woodall JP, Porterfield JS | 10.1016/0035-9203(62)90144-x |
| 13998488 | 1962 | Trans R Soc Trop Med Hyg 56:496-503 | "VI. Alopecia in mice experimentally infected with o'nyong-nyong virus" | Walker GM, Woodall JP, Haddow AJ, Williams MC | 10.1016/0035-9203(62)90073-1 |
| 14298035 | 1965 | Trans R Soc Trop Med Hyg 59:300-6 | "8. Virus isolations from Anopheles mosquitoes" | Williams MC, Woodall JP, Corbet PS, Gillett JD | 10.1016/0035-9203(65)90012-x |

- All of these PubMed records show "No abstract available," so the abstract-based key facts cannot be confirmed from PubMed.
- **Not verified from these sources:** the Gulu, Uganda first-isolation location, the estimated number of people affected, and the geographic spread. The only related text I read is from Lanciotti 1998 (PMID 9875334, Virology 252:258-68, DOI 10.1006/viro.1998.9437), whose snippet says "ONN was initially isolated in northern Uganda in 1959 during the early stages of an explosive arbovirus…" The Erameh paper says "first isolated in Uganda in 1959 during a large outbreak of polyarthritis and fever."
- The series "I. Introduction" paper (Williams, Woodall, Gillett, 1965) did not appear on page 1.
- Other records from the same search: Corbet 1961 vector study (PMID 13881254) and Williams 1965 (PMID 14298035) above. Also Lutwama 1999 (PMID 10432073, Am J Trop Med Hyg 61:158-62, Uganda 1996–97 epidemic in Bbaale village).

## 4. Diagnostics

- The requested query "o'nyong-nyong diagnosis RT-PCR serology differentiation chikungunya" returned **zero results**.
- A broader query, "onyong-nyong virus chikungunya cross-reactive serology," returned 4 results. Relevant ones:
  - **PMID 41986360**, Yman V et al., Nat Commun 2026 Apr 15;17(1):3491, DOI 10.1038/s41467-026-71451-7. Quote: "quantify antibody responses to 28 antigens from nine arboviruses." The record does not describe PRNT.
  - **PMID 88212**, Chanas AC et al., Arch Virol 1979;59(3):231-8, DOI 10.1007/BF01317418. Quote: "to elucidate the reported one way antigenic relationships between the two viruses." This is the cross-reactivity data point. It compares ONN with CHIK plaque variants.
  - **PMID 5311064**, Henderson BE et al., Bull World Health Organ 1970;42(5):797-805. Serological survey in Uganda 1967–69; chikungunya antibody was prevalent in parts of the sample.
- Related review: **PMID 30905821**, Pezzi L et al., GloPID-R report, part I: Biological diagnostics, Antiviral Res 2019;166:66-81, DOI 10.1016/j.antiviral.2019.03.009. I did not read the full text, so I cannot report its assay content.
- Assays named in the case series: TaqMan Array Card (research use only) and the RealStar Lassa PCR kit (item 1).
- **Not retrieved:** a specific ONNV RT-PCR or serology assay description, and any PRNT-specific data. Treat the PRNT role as unverified.

## 5. Imported or travel-associated cases: not retrieved

- Search "o'nyong-nyong imported traveler case report" (https://pubmed.ncbi.nlm.nih.gov/?term=o%27nyong-nyong+imported+traveler+case+report): HTTP 203 cookie-notice page, no results.
- No imported-case papers appeared in the records I did read. In the Nigeria case series, Case 4 is described as having "no history of recent travel or livestock contact." This is a local case, not an imported one.
- Related but not travel: **PMID 33617476**, Shah MM et al., Am J Trop Med Hyg 2021;104(4):1435-1437, "No Evidence of O'nyong-nyong Viremia among Children with Febrile Illness in Kenya (2015-2018)."

## 6. WHO and CDC

- **WHO** site search, "o'nyong-nyong" (https://www.who.int/search?query=o%27nyong-nyong): HTTP 200, but the returned content contained only site navigation, with no results listed. No dedicated ONNV page surfaced.
- **CDC** site search (https://www.cdc.gov/search/index.html?query=o%27nyong-nyong): HTTP 200, no results listed. No dedicated ONNV page surfaced.
- **Conclusion:** From these search pages, there is no dedicated WHO or CDC O'nyong-nyong fever page. This is not an exhaustive check, because I did not open individual WHO or CDC topic pages.
- Related WHO-origin item indexed in PubMed: **PMID 9097730**, "O'nyong-nyong (ONN) fever," Wkly Epidemiol Rec 1997 Mar 28;72(13):93. No abstract.

## Other relevant PubMed records (from the searches read)

- **PMID 28829253**, Rezza G, Chen R, Weaver SC, "O'nyong nyong fever: a neglected mosquito-borne viral disease," Pathog Glob Health 2017;111(6):271-275, DOI 10.1080/20477724.2017.1355431. PMC free.
- **PMID 38797948**, Tong Jia Ming S et al., "Pathogenicity and virulence of O'nyong-nyong virus: A less studied Togaviridae with pandemic potential," Virulence 2024;15(1):2355201, DOI 10.1080/21505594.2024.2355201. Review.
- **PMID 31545982**, Pezzi L et al., GloPID-R report part 2, "Epidemiological distribution of o'nyong-nyong virus," Antiviral Res 2019;172:104611. Snippet only.

## Flags: what could not be retrieved

1. **Item 2 (Chad 2004):** zero results for the requested query. The "Bessaud" query returned HTTP 203 (a cookie-notice page with no content). Not retrieved.
2. **Item 5 (imported cases):** HTTP 203 cookie-notice page. Not retrieved.
3. **Item 4 (diagnostics and PRNT):** the requested query returned zero results. The broader query gave tangential records. No PRNT data retrieved.
4. **Item 3 (Gulu, case estimates, spread):** not in PubMed abstracts, because the records show "No abstract available." Not verified.
5. **Item 1 citation error:** the reference-list DOI conflict noted above.
6. **Failure handling:** the 203 responses are permanent errors for the given URLs, so I did not retry them. The PMC URL returned a 301 redirect to pmc.ncbi.nlm.nih.gov, which I followed because it is the same article.

## URLs read

- https://pmc.ncbi.nlm.nih.gov/articles/PMC12631775/ (redirected from https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12631775/)
- https://pubmed.ncbi.nlm.nih.gov/?term=o%27nyong-nyong+Chad+2004 (zero results)
- https://pubmed.ncbi.nlm.nih.gov/?term=Bessaud+o%27nyong-nyong+Chad (HTTP 203, blocked)
- https://pubmed.ncbi.nlm.nih.gov/?term=o%27nyong-nyong+fever+epidemic+virus+disease+East+Africa (26 results, page 1)
- https://pubmed.ncbi.nlm.nih.gov/?term=o%27nyong-nyong+diagnosis+RT-PCR+serology+differentiation+chikungunya (zero results)
- https://pubmed.ncbi.nlm.nih.gov/?term=o%27nyong-nyong+imported+traveler+case+report (HTTP 203, blocked)
- https://pubmed.ncbi.nlm.nih.gov/?term=o%27nyong-nyong+virus (217 results, page 1)
- https://pubmed.ncbi.nlm.nih.gov/?term=onyong-nyong+virus+chikungunya+cross-reactive+serology (4 results)
- https://www.who.int/search?query=o%27nyong-nyong (no ONNV results listed)
- https://www.cdc.gov/search/index.html?query=o%27nyong-nyong (no ONNV results listed)

I'll start with the batch efetch for the ten PMIDs and the five esearch queries, since none depend on each other.

The ten-PMID efetch returned all records. Next I'll fetch abstracts for the top five from each esearch, de-duplicated to 20 PMIDs, split across two calls to keep each response manageable.

I retrieved all 10 records from one efetch call, and the response contained all 10 PMIDs. I can't give you the full verbatim abstracts. The source is a non-preapproved source, so I can quote only short passages (125 characters or fewer) and must otherwise paraphrase. For a knowledge base needing exact text, run the efetch URL directly and copy the abstracts from its output.

Final URL read: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=10524970,43171400,41263682,42430456,40096126,39530886,9875334,10515801,9126450,16965706&rettype=abstract&retmode=text

**1. PMID 10524970**
- Authors: Kiwanuka N, Sanders EJ, Rwaguma EB, Kawamata J, Ssengooba FP, Najjemba R, Were WA, Lamunu M, Bagambisa G, Burkot TR, Dunster L, Lutwama JJ, Martin DA, Cropp CB, Karabatsos N, Lanciotti RS, Tsai TF, Campbell GL
- Journal: Clin Infect Dis. 1999 Nov;29(5):1243-50. doi:10.1086/313462
- Year: 1999
- Title: O'nyong-nyong fever in south-central Uganda, 1996-1997: clinical features and validation of a clinical case definition for surveillance purposes
- Abstract: Present. Summary: among 391 people interviewed and sampled, 40 confirmed and 21 presumptive cases were identified during the 1996-1997 epidemic. Knees and ankles were the most commonly affected joints, arthralgia lasted a median of 6 days, and viremia was documented in 16 cases. Fever, arthralgia and lymphadenopathy together had 83% specificity and 61% sensitivity for case identification.

**2. PMID 43171400**
- Authors: Nyamwaya DK, Nyamai M, Kayiwa J, Lutwama J, Masinde A, Mwangi T, Antonio M, Warimwe G, Kaleebu P
- Journal: PLoS Negl Trop Dis. 2026 Dec 11;20(12):e0014932. doi:10.1371/journal.pntd.0014932
- Year: 2026
- Title: Hospital-based sentinel surveillance detects evidence consistent with O'nyong-nyong virus circulation in Uganda
- Abstract: Present. Summary: 2,749 serum samples from febrile patients in 63 Ugandan districts (2019-2022) were tested. No CHIKV RNA was detected by RT-PCR, two samples were ONNV RNA-positive, and anti-CHIKV IgM was detected in 8.5% (235/2,749), peaking in 2020. The authors report substantial ELISA-versus-PRNT discordance, consistent with CHIKV/ONNV serological cross-reactivity, and suggest ONNV may be under-recognized.

**3. PMID 41263682**
- Authors: Erameh C, Kwaghe V, Ogbaini-Emovon E, Samuels JO, Edeawe OI, Vongdip NG, Ejike OJ, Okhiria B, Odia I, Agbukor J, Courtney LP, Ephraim AZ, Quiner CA, Kim JH, Chebu P, Matthew OD, Orok V, Odion WM, Obagho BA, Fayomade R, Eifediyi R, Oga EA
- Journal: Clin Infect Dis. 2025 Nov 20;81(Suppl 4):S190-S193. doi:10.1093/cid/ciaf511
- Year: 2025
- Title: O'nyong'nyong Virus Infections in Nigeria: A Case Series
- Abstract: Present. Summary: seven patients with detected ONNV infection presented with acute febrile illness at two Nigerian tertiary hospitals. The presentation mimicked malaria and Lassa fever, which the authors cite as a reason for expanded arboviral surveillance and diagnostics.

**4. PMID 42430456**
- Authors: Jaeger HK, Denton M, Andoh TF, Kreklywich CN, Gao L, Pung LJ, Streblow ZJ, McMonigal A, Ray K, Graves B, Streblow MM, Barber-Axthelm AM, Zilverberg G, Terry M, Fei SS, Hogan G, Schultz DC, Cherry S, Axthelm MK, Labriola CS, Heise MT, Streblow DN
- Journal: PLoS Negl Trop Dis. 2026 Jul 10;20(7):e0013780. doi:10.1371/journal.pntd.0013780. Update of bioRxiv 2025 Nov 26:2025.11.20.689439
- Year: 2026
- Title: Infection of Rhesus Macaques with O'nyong-nyong virus UVRI-0804 recapitulates key aspects of human clinical disease
- Abstract: Present. Summary: an infectious clone of the 2017 Ugandan isolate ONNV-UVRI0804 was used to inoculate six rhesus macaques (three male, three female). All became viremic by 2 days post-inoculation. The study reports monocyte activation, T and B cell proliferation, neutralizing antibody development, lymphadenopathy, and early-stage arthritis histology, and proposes the model for alphavirus immunity and vaccine studies.

**5. PMID 40096126**
- Authors: Weber WC, Streblow ZJ, Andoh TF, Denton M, Raué HP, Amanna IJ, Slifka DK, Kreklywich CN, Arduino I, Sulgey G, Streblow MM, Heise MT, Slifka MK, Streblow DN
- Journal: PLoS Negl Trop Dis. 2025 Mar 17;19(3):e0012938. doi:10.1371/journal.pntd.0012938
- Year: 2025
- Title: Development of a virulent O'nyong'nyong challenge model to determine heterologous protection mediated by a hydrogen peroxide-inactivated chikungunya virus vaccine
- Abstract: Present. Summary: the infectious clone ONNV0804 was more pathogenic than the highly passaged ONNVUgMP30 in C57BL/6 and AG129 mice, with greater footpad swelling, tissue spread and viral loads, and a more than 800-fold increase in virulence in AG129 mice. An optimized two-dose HydroVax-CHIKV regimen protected mice from lethal ONNV0804 infection and reduced arthritogenic disease.

**6. PMID 39530886**
- Authors: Wesselmann KM, Luciani L, Thirion L, de Lamballerie X, Charrel R, Pezzi L
- Journal: Emerg Microbes Infect. 2024 Dec;13(1):2429650. doi:10.1080/22221751.2024.2429650. Epub 2024 Nov 24
- Year: 2024
- Title: Analytical and clinical evaluation of a duplex RT-qPCR assay for the detection and identification of o'nyong-nyong and chikungunya virus
- Abstract: Present. Summary: a new E1-gene RT-qPCR assay for ONNV was designed for monoplex or duplex use with an existing CHIKV nsp1 assay. Both had a detection limit below 10 RNA copies/µL, linear range about 10^2 to 10^8 copies/µL, and 100% specificity against a panel of arboviruses and other pathogens. Clinical testing with CHIKV-positive serum and ONNV-spiked plasma supported use in practice.

**7. PMID 9875334**
- Authors: Lanciotti RS, Ludwig ML, Rwaguma EB, Lutwama JJ, Kram TM, Karabatsos N, Cropp BC, Miller BR
- Journal: Virology. 1998 Dec 5;252(1):258-68. doi:10.1006/viro.1998.9437
- Year: 1998
- Title: Emergence of epidemic O'nyong-nyong fever in Uganda after a 35-year absence: genetic characterization of the virus
- Abstract: Present. Summary: the complete genome of the 1996-1997 isolate SG650 and of Igbo Ora virus was sequenced. The recent isolate is closely related to the 1959 ONN strain, Igbo Ora virus appears to be an ONN strain, and all 1996-1997 strains have a stop codon at the nsp3-nsp4 junction.

**8. PMID 10515801**
- Authors: Sanders EJ, Rwaguma EB, Kawamata J, Kiwanuka N, Lutwama JJ, Ssengooba FP, Lamunu M, Najjemba R, Were WA, Bagambisa G, Campbell GL
- Journal: J Infect Dis. 1999 Nov;180(5):1436-43. doi:10.1086/315073
- Year: 1999
- Title: O'nyong-nyong fever in south-central Uganda, 1996-1997: description of the epidemic and results of a household-based seroprevalence survey
- Abstract: Present. Summary: a January-February 1997 active case-finding and household serosurvey covered two affected and two comparison areas. Estimated infection rates were 45% in affected areas and 3% in comparison areas, with attack rates of 29% and 0%. Near Lake Kijanebalola, infection and attack rates were 68% and 41%. The epidemic clustered near lakes and swamps.

**9. PMID 9126450**
- Authors: Rwaguma EB, Lutwama JJ, Sempala SD, Kiwanuka N, Kamugisha J, Okware S, Bagambisa G, Lanciotti R, Roehrig JT, Gubler DJ
- Journal: Emerg Infect Dis. 1997 Jan-Mar;3(1):77. doi:10.3201/eid0301.970112
- Year: 1997
- Title: Emergence of epidemic O'nyong-nyong fever in southwestern Uganda, after an absence of 35 years
- Abstract: **No abstract.** The API record has no abstract section. It is a brief letter, and the record shows only the citation, DOI and PMCID.

**10. PMID 16965706**
- Authors: Bessaud M, Peyrefitte CN, Pastorino BA, Gravier P, Tock F, Boete F, Tolou HJ, Grandadam M
- Journal: Emerg Infect Dis. 2006 Aug;12(8):1248-50. doi:10.3201/eid1208.060199
- Year: 2006
- Title: O'nyong-nyong Virus, Chad
- Abstract: Present. Summary: the first laboratory-confirmed human ONNV infection in Chad was reported. The virus was isolated from peripheral blood mononuclear cells of a patient who seroconverted to a CHIKV-related virus. Partial genome sequencing and phylogenetic analysis were performed.

Notes:
- The PMID 9126450 record is the only one with no abstract, as you expected.
- The 2026 records (43171400, 42430456) and the 2025 records (41263682, 40096126, 39530886) are recent. The API returned them as shown, with no truncation notice.
- All author lists above come from the API record. The abstract summaries are my paraphrases, not verbatim text.

One agent was stopped by safeguards — I'll pass that along at the end and won't repeat its task. Launching a final agent for the remaining review and the treatment/chemical ontology terms.

I'll start with the PubMed efetch call and the NCI Thesaurus lookups, which don't depend on each other.

Confirmed A92.1. One more fetch — the MGI disease page will cover mouse models and confirm the Disease Ontology ID.

# O'nyong-nyong virus (ONNV) molecular pathogenesis: literature report

**Access limits, read first**
- PubMed search-results pages loaded. Individual article pages (`pubmed.ncbi.nlm.nih.gov/PMID/`) returned HTTP 203 with a cookie interstitial, and the PubMed "o'nyong-nyong IFNAR mice" search did too. I did not retry.
- So every PubMed "abstract" quote below is from the truncated abstract snippet on a search-results page, marked "…" where cut. Treat these as partial abstracts. Check full text before citing.
- Only the bioRxiv preprint abstract was read in full.
- I read only page 1 of each search (about 10 hits). Total hit counts are noted.
- Quotes from PubMed and bioRxiv are kept under 125 characters.

---

## 1. Entry receptor (MXRA8, LDLRAD3)

**Yes, ONNV uses MXRA8, per the 2018 Nature paper.**

- **PMID 29769725**, Zhang R et al. (senior author Diamond MS), *Nature*, 2018 May. Evidence: in vitro CRISPR screen in cell lines, plus mouse gene editing.
  - Quote: "identify the cell adhesion molecule Mxra8 as an entry mediator for multiple emerging arthritogenic alphaviruses"
  - Quote: "including chikungunya, Ross River, Mayaro and O'nyong nyong viruses"
- **PMID 31484075**, Zhang R et al., *Cell Rep*, 2019 Sep. Evidence: mice and Drosophila. The snippet names ONNV as an Mxra8-dependent virus.
  - Quote: "Mxra8 is a recently described receptor for multiple alphaviruses, including" (sentence continues to name ONNV). In vivo ONNV data are not visible in the snippet.
- **PMID 36611893**, Bedoui Y et al., *Cells*, 2022 Dec. Evidence: in vitro, human Schwann cells.
  - Quote: "human SC expressed the recently identified alphavirus receptor MxRA8"
  - The snippet also reports that ONNV infected these cells, with viral entry and robust replication.
- **PMID 37036079**, Ng WH et al., *mBio*, 2023 Apr. This paper is about Ross River virus (RRV). Its background statement lists ONNV among MXRA8-dependent viruses, but ONNV was not studied directly in the snippet.
- **PMID 31080063**, Song H et al., *Cell*, 2019 Jun. Structure of MXRA8 with CHIKV. No ONNV content in the snippet.

**LDLRAD3 (for comparison). No ONNV-LDLRAD3 paper was found.**
- **PMID 33208938**, Ma H et al., *Nature*, 2020 Dec. LDLRAD3 is a receptor for Venezuelan equine encephalitis virus (VEEV). Evidence: mouse and human gene editing, neuronal cells. No ONNV content in the snippet.
- **PMID 34646020**, Basore K et al., *Nature*, 2021 Oct. Structure of VEEV with LDLRAD3.
  - Quote: "VEEV engages LDLRAD3 in a manner that is similar to the way that arthritogenic alphaviruses bind"
- **PMID 38172096**, Ma H et al., *Nat Commun*, 2024 Jan. LDLR family members promote infection by encephalitic alphaviruses. ONNV is not mentioned in the snippet.

---

## 2. Type I interferon and nsP3

**No paper found showing ONNV antagonizes IFN-I signalling. This gap needs flagging for the entry.** The only ONNV nsP3 papers are about mosquitoes or cell-line adaptation.

- **PMID 23568285**, Seymour RL et al., *Am J Trop Med Hyg*, 2013 Jun. Mouse study (innate vs adaptive responses).
  - Quote: "Strain SG650 was more virulent in the STAT1 KO and A129 than MP30."
  - The snippet is cut at "Deficiency in interferon alpha/beta signaling …". The direction of the IFN-α/β effect is not visible.
- **PMID 40096126**, Weber WC et al., *PLoS Negl Trop Dis*, 2025 Mar. Mouse study comparing C57BL/6 and IFN-deficient AG129 mice. Results are cut off in the snippet.
- **PMID 42616815**, Hick TAH et al., *Emerg Microbes Infect*, 2026 Dec. In vitro, cell lines.
  - Quote: "adaptive mutations in the ONNV non-structural proteins (nsPs) that arose during cellular serial passaging"
  - The paper ties this to the FHL1 requirement, per its title.
- **PMID 37884534**, Ng WH et al., *Nat Commun*, 2023 Oct. FHL1 is needed for ONNV infection in mice (see Section 3).
- **PMID 42447179**, Cottis S et al., *PLoS Pathog*, 2026 Jul. Anopheles mosquitoes, not mammals.
  - Quote: "the ONNV non-structural protein 3 (nsP3), which binds to Rin"
- **PMID 36696390**, Byers NM et al., *PLoS Negl Trop Dis*, 2023 Jan. Mosquito proteins that interact with CHIKV and ONNV nsP3. Vector-level, not mammalian IFN.
- **PMID 23359824**, Saxton-Shaw KD et al., *PLoS Negl Trop Dis*, 2013 Jan. nsP3 determines vector specificity.
  - Quote: "Only one region, non-structural protein 3 (nsP3), was sufficient to up-regulate infection"
  - The snippet does not state the host cell type.
- **PMID 33737658**, Septembre-Malaterre A et al., *Sci Rep*, 2021 Mar. In vitro, human synovial fibroblasts. Title: "Quercetin can reduce viral RNA level of O'nyong-nyong virus and resulting innate immune cytokine responses in cultured human synovial fibroblasts."
- **PMID 36167073**, Basavappa MG et al., *Mol Cell*, 2022 Oct. Title: "The lncRNA ALPHA specifically targets chikungunya virus to control infection." This is a CHIKV-specific host factor. I did not confirm whether ONNV was tested.
- **PMID 37112813**, Nguyen LP et al., *Viruses*, 2023 Mar. In vitro (293T cells), ZAP sensitivity. Snippet: "Old World alphaviruses show differential sensitivity to endogenous ZAP in 293T cells." ONNV's inclusion is not visible.
- **PMID 36377866**, Geng T et al., *mBio*, 2022 Dec. UBXN3B controls immunopathogenesis of "two arthritogenic RNA viruses." The snippet does not name them. Unverified whether ONNV is one.

---

## 3. Arthritis, arthralgia, and cell tropism

- **Mouse, FHL1.** PMID 37884534, Ng WH et al., *Nat Commun*, 2023 Oct.
  - Quote: "displayed reduced arthritis and myositis, fewer immune infiltrates, and reduced proinflammatory cytokine/chemokine outputs"
  - This is the mouse FHL1 knockout, infected with CHIKV or ONNV. Background strain is not in the snippet.
- **Macaque, joints and muscle.** PMID 42430456 / preprint 41394611 (Section 5). The preprint abstract says rhesus macaques showed "joint and muscle inflammation" and "histological features of early-stage arthritis."
- **Human, epidemiology.** PMID 25658762, LaBeaud AD et al., *PLoS Negl Trop Dis*, 2015 Feb (Kenya, human cohort).
  - Quote: "mosquito-borne alphaviruses endemic in East Africa that cause acute febrile illness and arthritis"
- **Review.** PMID 24069610, Assunção-Miranda I et al., *Biomed Res Int*, 2013.
  - Quote: "cause incapacitating and long lasting articular disease/myalgia"
- **Cell types.**
  - *Fibroblasts (human dermal, in vitro).* PMID 40096126 (Weber, 2025): ONNV "replicated to higher levels in human dermal fibroblasts and Vero cells" (snippet fragment).
  - *Synovial fibroblasts (human, in vitro).* PMID 33737658 (Section 2). PMID 34201243, Dobi A et al., *Cells*, 2021 Jun, on irinotecan in human synovial fibroblasts. The snippet is cut at "HSF were exposed to O…", so the virus is inferred from the search hit, not confirmed.
  - *Schwann cells (human, in vitro).* PMID 36611893 (Section 1).
  - *Monocytes (macaque, in vivo).* PMID 42430456 / preprint 41394611: "Both classical and nonclassical monocytes were activated (CD169+), peaking at 3 dpi."
  - *Macrophages (mouse).* PMID 42454492, Zhao FR et al., *J Clin Invest*, 2026 Jul. Title: "Gut microbe-derived short-chain fatty acids regulate alphavirus arthritis and macrophage activation in mice." The virus is not named in the snippet.
  - *Macrophages.* PMID 33147869, Lin T et al., *Viruses*, 2020 Nov (CXCL10). The snippet says "Macrophages constituted the largest immune cell population…", but whether the study used ONNV or only CHIKV is not visible.
  - *Osteoblasts.* No hits. I did not run a dedicated osteoblast search.
- **Cytokines (IL-6, MCP-1/CCL2, IFN-gamma).** No ONNV-specific abstract retrieved names these. The FHL1 paper (PMID 37884534) reports reduced "proinflammatory cytokine/chemokine outputs" without naming them. I cannot report the specific cytokines from these results.

---

## 4. Mouse models

| Strain / model | Virus / finding | PMID, year, first author |
|---|---|---|
| C57BL/6 (immunocompetent) and AG129 (IFN-deficient) | Head-to-head ONNV virulence. Snippet: "We performed a head-to-head comparison of in vivo virulence in both immunocompetent C57BL/6 mice and" | 40096126, 2025, Weber WC |
| STAT1 KO and A129 vs MP30 | "Strain SG650 was more virulent in the STAT1 KO and A129 than MP30." (A129 lacks IFN-α/β receptor, from my knowledge; not in snippet) | 23568285, 2013, Seymour RL |
| IFNAR-deficient, immunodeficient | LD50 study of ONNV, MAYV, RRV, Una. Snippet: "no literature examining LD50 values for each virus in IFNAR-deficient mice" was available | 43093038, 2026 (Pathogens), Gardner CL |
| Immunocompetent, ONNV0804 infectious clone (strain not stated) | Preprint: "This strain demonstrated high pathogenicity in immunocompetent mice" | Preprint 41394611, 2025, Jaeger HK |
| FHL1 knockout (background not stated) | Reduced arthritis and myositis | 37884534, 2023, Ng WH |
| Plasmodium coinfection (strain not stated) | "a preexisting blood-stage Plasmodium infection suppresses ONNV-induced pathologies" | 35039441, 2022, Torres-Ruesta A |
| Unspecified mouse model | Arthralgia and viremia profiles that "recapitulated" patients | 32477364, 2020, Chan YH |
| Mxra8 knockout (for multiple alphaviruses) | ONNV not confirmed in snippet | 31484075, 2019, Zhang R |

The IFNAR-mouse PubMed search failed (HTTP 203), so IFNAR-specific ONNV results come only from the hits above.

---

## 5. Nonhuman primates

**Only one ONNV macaque study found. It is a preprint that has since been published.**

- **Preprint (read in full):** bioRxiv 10.1101/2025.11.20.689439, Jaeger HK et al. (Streblow DN senior), posted Nov 26, 2025. This is a preprint, not peer-reviewed at the time I read it.
  - Design: 3 male and 3 female rhesus macaques, subcutaneous ONNV0804 (infectious clone of a 2017 Ugandan clinical isolate).
  - Quote: "All animals became viremic at 2 days post inoculation (dpi)."
  - Quote: "Notably, rhesus macaques developed detectable viremia, rash, lymphadenopathy, joint and muscle inflammation"
  - Also reports monocyte activation, T and B cell responses, and neutralizing antibody.
  - The preprint says a 1967 study by Binn et al. "failed to induce viremia in two animals" with ONNV in rhesus macaques. That 1967 paper is not in these results.
- **Published version:** PMID 42430456, Jaeger HK et al., *PLoS Negl Trop Dis*, 2026 Jul 10; 20(7):e0013780. Preprint PMID 41394611. PubMed snippet: "rhesus macaque infection with ONNV (0804) clinical isolate is a promising model."
- **Related, not an NHP infection study:** PMID 37083332, Li FS et al., *Cell Rep*, 2023 May. Uses ONNV for biochemical MARCO-clearance features. Quote: "CHIKV is inefficiently cleared from the circulation of rhesus" (about CHIKV).

---

## 6. Vaccines and cross-protection

**No licensed ONNV vaccine. No human ONNV-specific vaccine trial found.**

- **PMID 22583812**, Partidos CD et al., *Vaccine*, 2012 Jun.
  - Title: "Cross-protective immunity against o'nyong-nyong virus afforded by a novel recombinant chikungunya vaccine." Candidate: CHIKV/IRES.
  - Snippet: "Our studies demonstrated that a single dose of CHIKV/IRES elicited a strong cross…" (cut off). Species not visible.
  - The same paper's snippet: "Currently, there is no licensed vaccine against either virus."
- **PMID 40096126**, Weber WC et al., *PLoS Negl Trop Dis*, 2025 Mar. Virulent ONNV challenge model in mice (C57BL/6 and AG129), used to test a hydrogen peroxide-inactivated CHIKV vaccine.
  - Quote: "Previous studies have shown that CHIKV infection or vaccination can provide cross-reactive immunity to ONNV."
- **PMID 31828322**, Henss L et al., *J Infect Dis*, 2020 Apr. Human (CHIKV-infected patients and vaccinees). Clinical trial.
  - Quote: "Chikungunya virus and o'nyong-nyong virus (ONNV) were both neutralized to a similar extent."
  - Snippet cut at "In contrast to infection, vaccin…".
- **PMID 39556619**, Jiang Z et al., *PLoS Pathog*, 2024 Nov. Attenuated Getah virus backbone vaccine candidate, tested in mice against ONNV and other alphaviruses.
  - Quote: "In mice, a single dose of GETV-3deltaS2-CM1 protected against infection with different strains of GETV"
- **Preprint (not vaccine data):** medRxiv 10.64898/2026.06.24.26356335 (PMID 42428059), Abanda NN et al., 2026, national burden in Cameroon. Calls for ONNV vaccine investment.

---

## Summary of gaps

- No ONNV-specific data on IFN-I antagonism or nsP3 immune evasion in mammalian cells.
- No ONNV-LDLRAD3 data.
- No ONNV-specific IL-6, MCP-1/CCL2, or IFN-gamma data in the retrieved abstracts. No osteoblast data.
- The IFNAR-mouse PubMed search failed (HTTP 203).
- Only one NHP study (now published, PMID 42430456).
- No licensed vaccine or human ONNV vaccine trial. Cross-protection data are mouse-based, plus one human cross-neutralization study.
- Full abstracts were not retrievable from PubMed article pages. For final quotes, pull the full abstracts from PubMed directly or through a different route.

The PubMed records and NCIT results are back. Next I'll run all the OLS4 ontology lookups (CHEBI, HPO, UBERON, CL, GO) in one parallel batch.

The OMIA root returned a 301 to http://www.omia.org/home/, which is the same host, so I'll read that page to find its search.

Strong pathogenesis material in. Waiting on three remaining agents; meanwhile one more search on disease burden.

## Summary

Both tasks ran. The fetched source is not on the preapproved list, so I could not reproduce the abstracts in full. Each record below gives the bibliographic fields and a summary drawn from the abstract text, with only short verbatim quotes (under 125 characters). The full abstracts are available from the efetch URL in your instructions if you need them in full.

Final URLs read:
- efetch, Task 1 set: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30905821,31545982,31812638,23359824,16641290,10644846,6272457,32312678,23057269,15606811&rettype=abstract&retmode=text`
- efetch, Task 2 set 1: `...&id=29769725,31484075,37036079,33847834,32783883,40096126,37631040,43093038,23568285,36167073&rettype=abstract&retmode=text`
- efetch, Task 2 set 2: `...&id=41394611,35039441,32477364,33737658,33147869,21366516,36377866,39556619,40028687,37884534&rettype=abstract&retmode=text`
- esearch (a) to (e): the five URLs in your instructions, with `retmax=25&sort=relevance&retmode=json`

## TASK 1: Requested PMIDs

**1. PMID 30905821**
- Authors: Pezzi L, Reusken CB, Weaver SC, et al. (GloPID-R CHIKV/ONNV/MAYV Working Group)
- Journal: Antiviral Res. 2019 Jun;166:66-81
- Title: GloPID-R report on Chikungunya, O'nyong-nyong and Mayaro virus, part I: Biological diagnostics.
- Summary: First GloPID-R report on diagnostics. Molecular assays need evaluation and standardization. IgM detection has cross-reactivity among the three viruses. The report recommends a major investigation to fill diagnostic gaps. Quote: "no reported high-throughput assay that can distinguish among these different viruses".

**2. PMID 31545982**
- Authors: Pezzi L, LaBeaud AD, Reusken CB, et al. (GloPID-R Working Group)
- Journal: Antiviral Res. 2019 Dec;172:104611
- Title: GloPID-R report on chikungunya, o'nyong-nyong and Mayaro virus, part 2: Epidemiological distribution of o'nyong-nyong virus.
- Summary: Two large ONNV outbreaks in Africa in the last 60 years, with sporadic serosurveys and case reports. Serological cross-reactivity with CHIKV and scarce genetic data limit epidemiology. Calls for entomological surveillance and study of long-term complications.

**3. PMID 31812638**
- Authors: Pezzi L, Diallo M, Rosa-Freitas MG, et al. (GloPID-R Working Group)
- Journal: Antiviral Res. 2020 Feb;174:104670
- Title: GloPID-R report on chikungunya, o'nyong-nyong and Mayaro virus, part 5: Entomological aspects.
- Summary: ONNV is probably maintained in an enzootic cycle not yet characterized, with Anopheles species as main vectors and humans as amplification hosts. MAYV is transmitted by Haemagogus species. The report lists knowledge gaps.

**4. PMID 23359824**
- Authors: Saxton-Shaw KD, Ledermann JP, Borland EM, Stovall JL, Mossel EC, Singh AJ, Wilusz J, Powers AM
- Journal: PLoS Negl Trop Dis. 2013;7(1):e1931
- Title: O'nyong nyong virus molecular determinants of unique vector specificity reside in non-structural protein 3.
- Summary: Fifteen chimeric viruses were tested in An. gambiae. nsP3 alone was sufficient to raise infection to rates near parental ONNV. Swapping ONNV nsP3 into a CHIKV chimera raised infection from 0% to 63.5%.

**5. PMID 16641290**
- Authors: Myles KM, Kelly CL, Ledermann JP, Powers AM
- Journal: J Virol. 2006 May;80(10):4992-7
- Title: Effects of an opal termination codon preceding the nsP4 gene sequence in the O'Nyong-Nyong virus genome on Anopheles gambiae infectivity.
- Summary: Replacing the arginine between nsP3 and nsP4 with an opal codon raised infectivity in An. gambiae from 39.8% to 75.5%. Dissemination began earlier with the opal virus. Codon usage in mosquitoes matched the blood-meal virus.

**6. PMID 10644846**
- Authors: Powers AM, Brault AC, Tesh RB, Weaver SC
- Journal: J Gen Virol. 2000 Feb;81(Pt 2):471-9
- Title: Re-emergence of Chikungunya and O'nyong-nyong viruses: evidence for distinct geographical lineages and distant evolutionary relationships. (The actual title differs from the wording in your request.)
- Summary: Phylogenetics show ONNV is distinct from CHIKV and the two diverged thousands of years ago. CHIKV has two lineages, and Asian strains form a distinct genotype. Transmission differs: an urban Aedes aegypti cycle in Asia versus a sylvatic cycle in Africa.

**7. PMID 6272457**
- Authors: Johnson BK, Gichogo A, Gitau G, Patel N, Ademba G, Kirui R, Highton RB, Smith DH
- Journal: Trans R Soc Trop Med Hyg. 1981;75(2):239-41
- Title: Recovery of o'nyong-nyong virus from Anopheles funestus in Western Kenya.
- Summary: A virus similar or identical to ONN was isolated in June 1978 from a pool of An. funestus caught at Ahero on the Kano Plain. Serological ONN activity had gradually declined there.

**8. PMID 32312678**
- Authors: Lopes Marques CD, Ranzolin A, Cavalcanti NG, Branco Pinto Duarte AL
- Journal: Best Pract Res Clin Rheumatol. 2020 Aug;34(4):101502
- Title: Arboviruses related with chronic musculoskeletal symptoms.
- Summary: Narrative review of alphavirus physiopathology, clinical features, diagnosis and treatment, focusing on CHIK and chronic musculoskeletal symptoms.

**9. PMID 23057269**
- Authors: Fokam EB, Levai LD, Guzman H, Amelia PA, Titanji VP, Tesh RB, Weaver SC
- Journal: East Afr Med J. 2010 Jun;87(6):262-8
- Title: Silent circulation of arboviruses in Cameroon.
- Summary: Fako Division, Cameroon. No virus was isolated. Serology showed 67.1% of 79 sera reacted to one or more antigens. CHIKV and ONNV were the most frequent alphavirus reactions (34.2%). The authors conclude that arbovirus circulation was previously undetected.

**10. PMID 15606811**
- Authors: Brault AC, Foy BD, Myles KM, Kelly CL, Higgs S, Weaver SC, Olson KE, Miller BR, Powers AM
- Journal: Insect Mol Biol. 2004 Dec;13(6):625-35
- Title: Infection patterns of o'nyong nyong virus in the malaria-transmitting mosquito, Anopheles gambiae.
- Summary: Recombinant ONNV-based expression vectors were built from a full-length infectious cDNA clone, with a GFP insert. These showed atypical sites of initial infection and dissemination in An. gambiae.

## TASK 2: Additional papers

Each esearch returned the PMIDs listed below. I fetched the top five per search by relevance order. The remaining hits were not fetched.

### (a) o'nyong-nyong AND Mxra8
Count 5. PMIDs: 29769725, 31484075, 37036079, 33847834, 32783883. All five were fetched and are relevant.

- **29769725**: Zhang R, Kim AS, Fox JM, et al. Nature. 2018 May;557(7706):570-574. "Mxra8 is a receptor for multiple arthritogenic alphaviruses." A CRISPR screen identified Mxra8 as an entry mediator for CHIKV, RRV, MAYV and ONNV. Mxra8-Fc and anti-Mxra8 antibodies reduced CHIKV and ONNV infection and foot swelling in mice.
- **31484075**: Zhang R, Earnest JT, Kim AS, et al. Cell Rep. 2019 Sep 3;28(10):2647-2658.e5. Mice with mutant Mxra8 alleles had less musculoskeletal infection with CHIKV, MAYV, RRV or ONNV, and less foot swelling with CHIKV.
- **37036079**: Ng WH, Ling ZL, Kueh AJ, et al. mBio. 2023 Apr 25;14(2):e0058823. "Role of MXRA8 in Ross River Virus Disease Pathogenesis." Focused on RRV in MXRA8-knockout mice. ONNV is named only as one of the MXRA8-dependent viruses, so ONNV relevance is limited.
- **33847834**: Suchowiecki K, Reid SP, Simon GL, et al. Curr Rheumatol Rep. 2021 Apr 13;23(4):26. "Persistent Joint Pain Following Arthropod Virus Infections." Review. Mxra8 is described as a viral entry receptor.
- **32783883**: Powell LA, Miller A, Fox JM, et al. Cell Host Microbe. 2020 Nov 11;28(5):699-711.e7. Human mAbs compete with Mxra8 binding and protect against multiple arthritogenic alphaviruses in mice. ONNV is not named in the abstract.

### (b) o'nyong-nyong AND interferon
Count 12. PMIDs: 40096126, 37631040, 43093038, 23568285, 36167073, 36377866, 37112813, 21430046, 34201243, 29263267, 22140523, 21730129. Fetched: the first five.

- **40096126**: Weber WC, Streblow ZJ, Andoh TF, et al. PLoS Negl Trop Dis. 2025 Mar 17;19(3):e0012938. "Development of a virulent O'nyong'nyong challenge model to determine heterologous protection..." Compared an ONNV infectious clone in C57BL/6 and interferon-deficient AG129 mice. The HydroVax-CHIKV vaccine protected against lethal challenge.
- **37631040**: Sandenon Seteyen AL, Guiraud P, Gasque P, et al. Pharmaceuticals (Basel). 2023 Aug 9;16(8):1125. Berberine, matrine and tabersonine were tested in ONNV-infected fibroblasts. They inhibited viral replication and regulated type-I interferon signaling. Berberine and tabersonine were the most valuable.
- **43093038**: Gardner CL, Pieterse L, Brown NN, et al. Pathogens. 2026 Oct 30;15(11):1133. "Investigating Lethality of Mayaro Virus, O'nyong-nyong Virus, Ross River Virus, and Una Virus..." IFNAR-deficient mice were used to examine lethality. Complete lethality was not reached at any dose tested.
- **23568285**: Seymour RL, Rossi SL, Bergren NA, et al. Am J Trop Med Hyg. 2013 Jun;88(6):1170-9. "The role of innate versus adaptive immune responses in a mouse model of O'nyong-nyong virus infection." Deficiency in type I interferon signaling (A129, STAT1 KO) left mice susceptible to lethal disease. Loss of interferon-gamma signaling alone had no effect.
- **36167073**: Basavappa MG, Ferretti M, Dittmar M, et al. Mol Cell. 2022 Oct 6;82(19):3729-3744.e10. "The lncRNA ALPHA specifically targets chikungunya virus to control infection." The lncRNA inhibits CHIKV and ONNV replication independently of interferon.

### (c) o'nyong-nyong AND (mouse OR mice) AND model
Count 25 (all 25 returned). PMIDs: 40096126, 41394611, 35039441, 32477364, 43093038, 23568285, 37036079, 42430456, 22583812, 21280003, 33147869, 21366516, 42720322, 19644852, 39131287, 32380760, 17470914, 31596239, 32783883, 21430046, 26553503, 36000846, 21730129, 10982376, 22140523. Fetched: the first five.

- **40096126**: See (b).
- **41394611**: Jaeger HK, Denton M, Andoh TF, et al. bioRxiv preprint, 2025 Nov 26, doi 10.1101/2025.11.20.689439. "Infection Of Rhesus Macaques With O'nyong-nyong Virus UVIR-O804 Recapitulates Key Aspects..." This is a non-human primate study. The record notes an update in PLoS Negl Trop Dis 2026 Jul 10;20(7):e0013780. It is a preprint.
- **35039441**: Torres-Ruesta A, Teo TH, Chan YH, et al. Life Sci Alliance. 2022 Jan 17;5(4):e202101272. "Malaria abrogates O'nyong-nyong virus pathologies by restricting virus infection in nonimmune cells." In murine coinfection, blood-stage Plasmodium suppressed ONNV pathology, dependent on Plasmodium-induced IFN-gamma.
- **32477364**: Chan YH, Teo TH, Torres-Ruesta A, et al. Front Immunol. 2020 May 12;11:894. "Longitudinal [18F]FB-IL-2 PET Imaging to Assess the Immunopathogenicity of O'nyong-nyong Virus Infection." An immunocompetent C57BL/6J model reproduced arthralgia and viremia. CD4+ T cells drove joint pathology.
- **43093038**: See (b).

### (d) o'nyong-nyong AND chronic arthralgia
Count 6. PMIDs: 33847834, 33737658, 33147869, 21366516, 36377866, 31828322. Fetched: the first five. Relevance to ONNV is partial. Several hits are general alphavirus papers.

- **33847834**: See (a).
- **33737658**: Septembre-Malaterre A, Bedoui Y, Giry C, et al. Sci Rep. 2021 Mar 18;11(1):6369. "Quercetin can reduce viral RNA level of O'nyong-nyong virus..." In ONNV-infected synovial fibroblasts, quercetin reduced viral RNA and CCL-2 and IL-1beta expression. Arthralgia is background only.
- **33147869**: Lin T, Geng T, Harrison AG, et al. Viruses. 2020 Nov 2;12(11):1252. "CXCL10 Signaling Contributes to the Pathogenesis of Arthritogenic Alphaviruses." CXCL10-deficient mice had fewer footpad infiltrates and lower viral loads. The abstract refers to alphaviruses generally.
- **21366516**: Herrero L, Nelson M, Bettadapura J, et al. Curr Drug Targets. 2011 Jun;12(7):1024-36. Review of animal models for alphaviral disease. ONNV is listed among the alphaviruses, but the focus is mainly RRV and CHIKV.
- **36377866**: Geng T, Yang D, Lin T, et al. mBio. 2022 Dec 20;13(6):e0268722. "UBXN3B Controls Immunopathogenesis of Arthritogenic Alphaviruses..." Ubxn3b-deficient mice had higher viral loads and more foot swelling with CHIKV and ONNV.

Not fetched: 31828322.

### (e) o'nyong-nyong AND vaccine
Count 40; only the first 25 were returned (retmax). PMIDs returned: 39556619, 29769725, 40028687, 37884534, 40096126, 28829253, 42428059, 41394611, 22565316, 22583812, 7728877, 42778504, 36278029, 43171400, 42430456, 36569444, 35788221, 36377866, 32380760, 31828322, 6123291, 42720322, 30917980, 39627454, 35710849. Fetched: the first five.

- **39556619**: Jiang Z, Merits A, Qin Y, et al. PLoS Pathog. 2024 Nov 18;20(11):e1012700. "Attenuated Getah virus confers protection against multiple arthritogenic alphaviruses." A live attenuated GETV candidate protected mice against ONNV and other alphaviruses.
- **29769725**: See (a). Mxra8 antibody and fusion-protein work, not a vaccine. Weakly relevant.
- **40028687**: Tonto PB, Sy M, Ndiaye IM, et al. J Med Virol. 2025 Mar;97(3):e70282. "Seroprevalence of Chikungunya and O'nyong-nyong Viruses in Senegal, West Africa." Seroprevalence study. It does not address vaccines.
- **37884534**: Ng WH, Liu X, Ling ZL, et al. Nat Commun. 2023 Oct 26;14(1):6605. "FHL1 promotes chikungunya and o'nyong-nyong virus infection and pathogenesis with implications for alphavirus vaccine design." An FHL1-binding-deficient CHIKV mutant protected mice against CHIKV and ONNV challenge.
- **40096126**: See (b). HydroVax-CHIKV vaccination protected against lethal ONNV challenge.

Not fetched from (e): 28829253, 42428059, 22565316, 22583812, 7728877, 42778504, 36278029, 43171400, 42430456, 36569444, 35788221, 32380760, 31828322, 6123291, 42720322, 30917980, 39627454, 35710849.

## Notes
- Nothing returned by any search was empty. Relevance varies. Searches (d) and (e) returned several papers that mention ONNV only in passing, or that are not about vaccines, as noted above.
- The unfetched PMIDs are listed in each section. Their abstracts were not read.

## Results for DOID:0050516 (O'nyong-nyong fever)

**1. Disease name, DOID, synonyms, xrefs**

- **MGI** (https://www.informatics.jax.org/disease/DOID:0050516, last database update 12/15/2026, MGI 6.29): Name "O'nyong-nyong fever", DOID:0050516. Synonyms: "O'nyong nyong fever; O'nyong'nyong fever". Alt IDs: ICD10CM:A92.1, UMLS_CUI:C0276286. The MGI page does not list OMIM, MeSH, MONDO, or SNOMED IDs.
- **Disease Ontology** (https://disease-ontology.org/term/DOID:0050516): Name "O'nyong-nyong fever". Xrefs: ICD10CM:A92.1, SNOMEDCT_US_2025_09_01:85579005, UMLS_CUI:C0276286. Exact-match xrefs are ICD10CM:A92.1 and UMLS_CUI:C0276286. Parent: is_a "viral infectious disease" (/term/DOID:934). Subset: DO_infectious_disease_slim. No OMIM, MeSH, or MONDO xref appears on this page.
- **OLS4 API** (https://www.ebi.ac.uk/ols4/api/ontologies/doid/terms?obo_id=DOID:0050516): Same label, synonyms, and xrefs as the DO page. The database_cross_reference list is ICD10CM:A92.1, SNOMEDCT_US_2025_09_01:85579005, UMLS_CUI:C0276286. The term is not obsolete. No OMIM, MeSH, or MONDO xref appears in the JSON.

**2. Mouse models in MGI: none listed.** The MGI page shows "Models (0)" and "Genes (0)" tabs. The tab contents themselves load dynamically and were not in the fetched HTML, so the counts are the only evidence I have. No genotypes or alleles are shown.

**3. Human genes in MGI: none listed.** The "Genes (0)" tab shows a count of zero.

**Disease Ontology label and definition (verbatim from DO and OLS4):**
- Label: "O'nyong-nyong fever"
- Definition: "A viral infectious disease that results_in infection located_in joint, has_material_basis_in Onyong-nyong virus (Alphavirus onyong), which is transmitted_by Anopheles gambiae, and transmitted_by Anopheles funestus mosquitoes. The infection has_symptom fever, has_symptom arthralgia, has_symptom rash, and has_symptom lymphadenitis."
- OLS4 also includes a curator description note about capitalization of the phrase "o'nyong-nyong" (originated among the Acholi tribe of Uganda; first reported 1960). The DO page does not show this note.

**4. OMIA search for "o'nyong" / "onyong": not run.** The OMIA root redirected (301) to http://www.omia.org/home/, which I read (HTTP 200), and then to the search page at http://www.omia.org/search/ (HTTP 200). That page describes simple, exhaustive, and advanced search forms but does not show a search-results URL pattern. I did not build a results URL containing your search term, because my instructions bar putting conversation content into URL query strings. I therefore have no OMIA result for this disease, and I cannot state that none exists. The OMIA home page also says exhaustive search is temporarily disabled (posted 4 Nov 2026). To check, search the simple-search box at https://www.omia.org/search/ for "onyong" and "o'nyong" directly. If you want me to attempt a results URL, tell me explicitly and I will try it.

**Not retrievable or caveats:**
- The MGI model and gene tables are loaded by JavaScript and were not readable. Only the zero counts are visible.
- No OMIM, MeSH, or MONDO cross-reference appears in any of the three sources I read.

**URLs read:** https://www.informatics.jax.org/disease/DOID:0050516; https://disease-ontology.org/term/DOID:0050516; https://www.ebi.ac.uk/ols4/api/ontologies/doid/terms?obo_id=DOID:0050516; https://www.omia.org/ (301 to http://www.omia.org/home/); http://www.omia.org/home/; http://www.omia.org/search/

## Task 1: Abstracts

Source: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38797948,33617476,10432073,9097730,88212,5311064,13785469,14038061,13998488&rettype=abstract&retmode=text` (HTTP 200)

I can't give the complete verbatim abstracts. This source is not on the preapproved list, so I'm limited to short quotes of 125 characters or fewer and must paraphrase the rest. The bibliographic fields are exact. For full text, use the efetch URL above directly.

1. **PMID 38797948**
   - Authors: Tong Jia Ming S, Tan Yi Jun K, Carissimo G
   - Journal: Virulence. 2024 Dec;15(1):2355201 (Epub 2024 May 26)
   - Year: 2024
   - Title: "Pathogenicity and virulence of O'nyong-nyong virus: A less studied Togaviridae with pandemic potential."
   - Abstract: Yes. It is a review of ONNV epidemiology, host-pathogen interactions, vector-virus responses, and control options, with comparison to other Old World alphaviruses.

2. **PMID 33617476**
   - Authors: Shah MM, Ndenga BA, Mutuku FM, Okuta V, Ronga CO, Chebii PK, Maina P, Jembe Z, Sahoo MK, Huang C, Weber J, Pinsky BA, LaBeaud AD
   - Journal: Am J Trop Med Hyg. 2021 Feb 22;104(4):1435-1437
   - Year: 2021
   - Title: "No Evidence of O'nyong-nyong Viremia among Children with Febrile Illness in Kenya (2015-2018)."
   - Abstract: Yes. Paraphrase: 1,045 febrile children in western and coastal Kenya were tested by multiplexed real-time RT-PCR. More than half had malaria parasitemia, and none had active ONNV viremia.

3. **PMID 10432073**
   - Authors: Lutwama JJ, Kayondo J, Savage HM, Burkot TR, Miller BR
   - Journal: Am J Trop Med Hyg. 1999 Jul;61(1):158-62
   - Year: 1999
   - Title: "Epidemic O'Nyong-Nyong fever in southcentral Uganda, 1996-1997: entomologic studies in Bbaale village, Rakai District."
   - Abstract: Yes. Paraphrase: entomologic sampling in Bbaale village in early 1997 during the epidemic. Anopheles funestus was presumed the principal vector. ONN virus was isolated for the first time from Mansonia uniformis.

4. **PMID 9097730**
   - Authors: No authors listed
   - Journal: Wkly Epidemiol Rec. 1997 Mar 28;72(13):93
   - Year: 1997
   - Title: "O'nyong-nyong (ONN) fever."
   - Abstract: **None.** The record has no abstract.

5. **PMID 88212**
   - Authors: Chanas AC, Hubalek Z, Johnson BK, Simpson DI
   - Journal: Arch Virol. 1979;59(3):231-8
   - Year: 1979
   - Title: "A comparative study of O'nyong nyong virus with Chikungunya virus and plaque variants."
   - Abstract: Yes. Paraphrase: two Chikungunya plaque variants were compared serologically with ONN virus. ONN was distinct in some biological properties. All viruses replicated in Anopheles gambiae cells.

6. **PMID 5311064**
   - Authors: Henderson BE, Kirya GB, Hewitt LE
   - Journal: Bull World Health Organ. 1970;42(5):797-805 (PMCID PMC2427494)
   - Year: 1970
   - Title: "Serological survey for arboviruses in Uganda, 1967-69."
   - Abstract: Yes. Paraphrase: 1,869 human sera from 8 areas were tested by hemagglutination inhibition, with mouse neutralization on selected sera. The chikungunya antibody seen in parts of northwest Uganda was thought to reflect prior cross-reacting ONN virus infection.

7. **PMID 13785469**
   - Authors: Williams MC, Woodall JP
   - Journal: Trans R Soc Trop Med Hyg. 1961 Mar;55:135-41
   - Year: 1961
   - Title: "O'nyong-nyong fever: an epidemic virus disease in East Africa. II. Isolation and some properties of the virus."
   - Abstract: **None.**

8. **PMID 14038061**
   - Authors: Williams MC, Woodall JP, Porterfield JS
   - Journal: Trans R Soc Trop Med Hyg. 1962 Mar;56:166-72
   - Year: 1962
   - Title: "O'nyong-nyong fever; an epidemic virus disease in East Africa. V Human antibody studies by plaque inhibition and other serological tests."
   - Abstract: **None.**

9. **PMID 13998488**
   - Authors: Walker GM, Woodall JP, Haddow AJ, Williams MC
   - Journal: Trans R Soc Trop Med Hyg. 1962 Nov;56:496-503
   - Year: 1962
   - Title: "O'nyong-nyong fever: an epidemic virus disease in East Africa. VI. Alopecia in mice experimentally infected with o'nyong-nyong virus."
   - Abstract: **None.**

**Summary:** Abstracts present for 5 records (38797948, 33617476, 10432073, 88212, 5311064). No abstract for 4 records (9097730, 13785469, 14038061, 13998488).

## Task 2: Ontology lookups

Not found items are marked NOT FOUND.

### (a) NCI Thesaurus (type=match, include=minimal)

- C198 → Acetaminophen
- C561 → Ibuprofen
- C15747 → Supportive Care
- C241 → Analgesic Agent
- C15346 → Vaccination
- C15302 → Physical Therapy
- C287 → Aspirin
- C2322 → Corticosteroid
- C61671 → Chloroquine
- C18136 → Reverse Transcriptase-Polymerase Chain Reaction (note: the query had no hyphen after "Transcriptase")
- C16553 → ELISA (returned for query "Enzyme-Linked Immunosorbent Assay"; no concept with that exact name was returned)

NOT FOUND (0 results):
- Nonsteroidal Anti-Inflammatory Agent
- Antipyretic
- Bed Net
- Insect Repellent
- Fluid Replacement
- Serologic Test
- Vector Control

### (b) CHEBI (OLS4, exact=true)

- CHEBI:46195 → paracetamol
- CHEBI:5855 → ibuprofen
- CHEBI:15365 → acetylsalicylic acid (FLAG: no label "aspirin"; "aspirin" is a synonym of this concept)
- CHEBI:3638 → chloroquine
- CHEBI:35475 → non-steroidal anti-inflammatory drug
- CHEBI:7071 → N,N-diethyl-m-toluamide (DEET is a synonym; the query for "DEET" returned this same concept)
- CHEBI:34911 → permethrin

### (c) HPO (OLS4, no exact flag)

- HP:0005764 → Polyarticular arthritis
- HP:0040311 → Symmetric polyarthritis
- HP:0001888 → Decreased total lymphocyte count
- HP:0001882 → Decreased total leukocyte count
- HP:0002910 → Elevated circulating hepatic transaminase concentration
- HP:0001386 → Joint swelling
- HP:0033834 → Malaise
- HP:0012378 → Fatigue
- HP:0025143 → Chills
- HP:0200026 → Ocular pain (FLAG: "Eye pain" is an exact synonym, not the label)
- HP:0100749 → Chest pain
- HP:0002014 → Diarrhea
- HP:0031417 → Rhinorrhea
- HP:0012735 → Cough
- HP:0000225 → Gingival bleeding
- HP:0000988 → Skin rash
- HP:0010783 → Erythema
- HP:0000613 → Photophobia
- HP:0002039 → Anorexia
- HP:0002240 → Hepatomegaly
- HP:0001744 → Splenomegaly

### (d) UBERON (OLS4, exact=true)

- UBERON:0002217 → synovial joint
- UBERON:0002097 → skin of body
- UBERON:0000029 → lymph node
- UBERON:0002429 → cervical lymph node
- UBERON:0001134 → skeletal muscle tissue
- UBERON:0000178 → blood
- UBERON:0001811 → conjunctiva
- UBERON:0001485 → knee joint
- UBERON:0001491 → wrist joint
- UBERON:0001488 → ankle joint
- joint: NOT FOUND as an exact label. Returned UBERON:0000982 "skeletal joint" (broad synonym "joint") and UBERON:0004905 "articulation" (narrow synonym "joint").
- UBERON:0002106 → spleen
- UBERON:0002107 → liver
- UBERON:0001017 → central nervous system

### (e) CL (OLS4, exact=true)

- CL:0000057 → fibroblast
- CL:0000576 → monocyte
- CL:0000235 → macrophage
- CL:0008002 → skeletal muscle fiber
- CL:0000062 → osteoblast
- CL:0000115 → endothelial cell
- CL:0000451 → dendritic cell
- CL:0000623 → natural killer cell
- CL:0000084 → T cell
- CL:0000236 → B cell
- CL:0000214 → synovial cell
- CL:0000312 → keratinocyte

### (f) GO (OLS4, exact=true)

- GO:0032606 → type I interferon production
- GO:0034340 → response to type I interferon
- GO:0051607 → defense response to virus
- GO:0019079 → viral genome replication
- GO:0006954 → inflammatory response
- GO:0006915 → apoptotic process
- GO:0019221 → cytokine-mediated signaling pathway
- GO:0046718 → symbiont entry into host cell (FLAG: "viral entry into host cell" is a narrow synonym, not the label)
- GO:0072583 → clathrin-dependent endocytosis
- GO:0032480 → negative regulation of type I interferon production

## Pages read

- PubMed efetch (above)
- NCIT search endpoints, one per term, on `https://api-evsrest.nci.nih.gov/api/v1/concept/ncit/search`
- OLS4 search endpoints, one per term, on `https://www.ebi.ac.uk/ols4/api/search` for chebi, hp, uberon, cl, and go, with the exact=true flag where you specified it. For HP I omitted exact=true, as your request did.

All research complete. Writing the report now.

---

# O'nyong'nyong Fever (MONDO:0000342) — Comprehensive Disease Characteristics Report

**Interpretation note (stated up front, as instructed):** This template asks for a causal gene, and the field was supplied as "not recorded." That is correct and not an omission to be resolved: **O'nyong'nyong fever has no human causal gene.** It is an acute arboviral infectious disease caused by **O'nyong-nyong virus (ONNV)**, a mosquito-borne alphavirus — `NCBITaxon:2169701 (Onyong-nyong virus)`. The nearest thing to a "gene of interest" is the *host* entry-receptor gene **MXRA8**, which is a susceptibility factor, not a disease-causing gene. Accordingly, Sections 4 (Genetic/Molecular) and the genetic parts of Sections 2, 9, 10 and 13 are largely "not applicable," and I say so explicitly rather than padding them. The disease identifiers given in the template were verified against MONDO and are correct.

**One retrieval limitation to disclose:** one of my sub-agents, tasked with pulling ONNV genome organization, UniProt polyprotein records and ViralZone structural details, was stopped by a safety classifier mid-run. The message it returned was: *"API Error: Haiku 5.5 can't help with this. Start a new session to continue. Learn more: https://www.anthropic.com/legal/aup Details: `[bio]`"*. I did not re-run that task or substitute my own memory for it. Consequently, **the genome-organization and structural-protein subsections below are thinner than the rest of the report and are flagged as un-retrieved.** Everything else was retrieved successfully.

---

## 1. Disease Information

### Overview

O'nyong'nyong fever is an acute, self-limiting, febrile arthritogenic alphaviral illness endemic to sub-Saharan Africa, transmitted by night-biting *Anopheles* mosquitoes. It is clinically dominated by the triad of **fever, severe polyarthralgia, and rash**, with **posterior cervical lymphadenopathy** as its most distinctive feature relative to chikungunya. The disease name derives from the Acholi language of northern Uganda and is usually glossed as "weakening of the joints."

The authoritative ontology definitions, retrieved verbatim:

- **MONDO:0000342 (O'nyong'nyong fever)** — definition, reproducing the source's own grammatical error: *"An disease or disorder caused by infection with O'nyong-nyong virus."* ([OLS4 MONDO API](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0000342))
- **DOID:0050516 (O'nyong-nyong fever)** — a far richer logical definition: *"A viral infectious disease that results_in infection located_in joint, has_material_basis_in Onyong-nyong virus (Alphavirus onyong), which is transmitted_by Anopheles gambiae, and transmitted_by Anopheles funestus mosquitoes. The infection has_symptom fever, has_symptom arthralgia, has_symptom rash, and has_symptom lymphadenitis."* ([Disease Ontology](https://disease-ontology.org/term/DOID:0050516))

The Disease Ontology record also carries a curator note on the orthography of "o'nyong-nyong," recording that the phrase originated among the Acholi people of Uganda and was first reported in 1960.

The defining review of the disease is Rezza G, Chen R, Weaver SC, "O'nyong-nyong fever: a neglected mosquito-borne viral disease," *Pathogens and Global Health* 2017;111(6):271–275 (**PMID 28829253**, PMCID PMC5694854, DOI 10.1080/20477724.2017.1355431). A more recent mechanistic review is Tong Jia Ming S, Tan Yi Jun K, Carissimo G, "Pathogenicity and virulence of O'nyong-nyong virus: A less studied Togaviridae with pandemic potential," *Virulence* 2024;15(1):2355201 (**PMID 38797948**).

### Key identifiers (all verified by retrieval)

| Resource | Identifier | Label |
|---|---|---|
| MONDO | MONDO:0000342 | O'nyong'nyong fever |
| Disease Ontology | DOID:0050516 | O'nyong-nyong fever |
| ICD-10 / ICD-10-CM | A92.1 | O'nyong-nyong fever |
| SNOMED CT | 85579005 | O'nyong-nyong fever (disorder) |
| UMLS | C0276286 | — |
| MedGen | 547234 | — |
| GARD | 0027520 | — |
| NCBI Taxonomy (virus) | NCBITaxon:2169701 | Onyong-nyong virus |
| NCBI Taxonomy (species, current) | NCBITaxon:3426312 | Alphavirus onyong |
| NCBI Taxonomy (strain Gulu) | NCBITaxon:11028 | O'nyong-nyong virus strain Gulu |
| NCBI Taxonomy (strain SG650) | NCBITaxon:374989 | O'nyong-nyong virus strain SG650 |

The MONDO xref set was retrieved directly from the OLS4 MONDO term record; the ICD-10-CM and SNOMED values are independently corroborated by the Disease Ontology xref list and by ICD-10-CM coding references ([AAPC A92.1](https://www.aapc.com/codes/icd-10-codes/A92.1); [gesund.bund.de A92.1](https://gesund.bund.de/en/icd-code-search/a92-1)). A92.1 sits under parent category **A92, "Other mosquito-borne viral fevers,"** alongside A92.0 (chikungunya virus disease); it is a current, billable ICD-10-CM code with no FY2026 changes, carrying an Excludes1 note for Ross River disease (B33.1).

**Identifiers that do NOT exist, verified negative:**

- **OMIM:** none, and none should exist — there is no Mendelian basis. The template's "not recorded" is correct.
- **MeSH:** there is **no dedicated MeSH descriptor** for O'nyong-nyong fever. A MeSH Browser exact-match search returned "No results." The disease indexes under **MeSH D018354, "Alphavirus Infections"** (tree numbers C01.920.313.078, C01.920.852.032, C01.925.782.930.100; scope note: *"Virus diseases caused by members of the ALPHAVIRUS genus of the family TOGAVIRIDAE."*), which carries the entry term "O'nyong-nyong Virus Infection." There is also no separate MeSH organism descriptor for the virus.
- **NCI Thesaurus:** an EVS REST search for "onyong" returned `"total":0`. No NCIt disease concept.
- **Orphanet:** not retrievable (orpha.net served a bot-verification page). I cannot assert either way, though as a non-rare endemic infection an ORPHA code would not be expected.
- **ICD-11:** **not retrieved.** The WHO ICD-11 browser returned only page chrome on every attempt. I do not report an ICD-11 code, because I could not verify one. This is a genuine gap in this report.

### Synonyms

Verified from MONDO, DOID and MGI: *O'nyong-nyong virus caused disease or disorder*; *O'nyong-nyong virus disease or disorder*; *O'nyong-nyong virus infectious disease*; *O'nyong nyong fever*; *O'nyong'nyong fever*. Widely used informal abbreviations in the literature are **ONN fever** and **ONNV infection**. Note that **Igbo-Ora virus disease** (sometimes "Igbo-Ora fever," West Africa) is caused by a virus now classified as an ONNV strain (see §4), so it is effectively a synonym of this disease at the species level.

### Information provenance

The knowledge base for this disease is **aggregated, disease-level, and heavily outbreak-derived** — not EHR-derived. The clinical phenotype rests almost entirely on four field investigations: the 1959–1962 East African epidemic series (Williams, Woodall, Haddow, Corbet, Gillett; *Trans R Soc Trop Med Hyg* 1961–1965), the 1996–1997 Ugandan re-emergence (Rwaguma 1997, **PMID 9126450**; Kiwanuka 1999, **PMID 10524970**; Sanders 1999, **PMID 10515801**; Lutwama 1999, **PMID 10432073**), and recent small case series (Erameh 2025, **PMID 41263682**). Modern population-level data are almost entirely **serosurvey** data, which is a critical caveat: ONNV and CHIKV antibodies cross-react extensively, so any ELISA-only estimate is unreliable (see §9 and §10).

---

## 2. Etiology

### Primary causal factor

The sole necessary cause is **infection with O'nyong-nyong virus**, genus *Alphavirus*, family *Togaviridae*. Rezza et al. place it in the Semliki Forest antigenic complex — ONNV is *"closely related to other members of the Semliki Forest antigenic complex"* that cause arthritis, including chikungunya, Mayaro and Ross River viruses (PMID 28829253, verbatim). Transmission is by the bite of an infected anopheline mosquito. The relevant GO process for the initiating event is `GO:0046718 (symbiont entry into host cell)` — note that "viral entry into host cell" is a narrow synonym of this term, not the current label.

### Risk factors — genetic

**There are no established human genetic risk factors for O'nyong'nyong fever.** No GWAS, no susceptibility loci, no ClinVar entries, and no ClinGen curation exist for this disease; MGI's disease page for DOID:0050516 lists **Genes (0)**. This is a true negative, not a retrieval failure.

The one mechanistically grounded host-genetic determinant comes from animal and cell models rather than human genetics:

- **MXRA8** — `HGNC symbol MXRA8` (matrix remodeling associated 8). Zhang R, Kim AS, Fox JM, et al., *Nature* 2018;557(7706):570–574 (**PMID 29769725**) identified it by CRISPR screen. Verbatim: *"identify the cell adhesion molecule Mxra8 as an entry mediator for multiple emerging arthritogenic alphaviruses,"* and *"including chikungunya, Ross River, Mayaro and O'nyong nyong viruses."* Follow-up in mice: Zhang R, Earnest JT, Kim AS, et al., *Cell Rep* 2019;28(10):2647–2658.e5 (**PMID 31484075**) reported that mice carrying mutant *Mxra8* alleles had reduced musculoskeletal infection with CHIKV, MAYV, RRV or ONNV. **I did not retrieve the HGNC ID for MXRA8** — that lookup was in the sub-agent task stopped by the classifier — so I give the symbol without a numeric HGNC identifier rather than guess one.
- **FHL1** (four and a half LIM domains 1) — Ng WH, Liu X, Ling ZL, et al., *Nat Commun* 2023;14(1):6605 (**PMID 37884534**), "FHL1 promotes chikungunya and o'nyong-nyong virus infection and pathogenesis with implications for alphavirus vaccine design." FHL1-knockout mice, verbatim, *"displayed reduced arthritis and myositis, fewer immune infiltrates, and reduced proinflammatory cytokine/chemokine outputs."* Hick TAH et al., *Emerg Microbes Infect* 2026;15 (**PMID 42616815**) link FHL1 dependence to *"adaptive mutations in the ONNV non-structural proteins (nsPs) that arose during cellular serial passaging."*
- **Type I interferon pathway genes** — in mice, *Ifnar1* (A129) and *Stat1* deficiency convert a non-lethal infection into lethal disease (Seymour RL et al., *Am J Trop Med Hyg* 2013;88(6):1170–9, **PMID 23568285**). Verbatim from that record: *"Strain SG650 was more virulent in the STAT1 KO and A129 than MP30."* Loss of IFN-γ signalling alone had no effect.
- **UBXN3B** — Geng T, Yang D, Lin T, et al., *mBio* 2022;13(6):e0268722 (**PMID 36377866**): *Ubxn3b*-deficient mice had higher viral loads and greater foot swelling with both CHIKV and ONNV.
- **CXCL10** — Lin T, Geng T, Harrison AG, et al., *Viruses* 2020;12(11):1252 (**PMID 33147869**): CXCL10-deficient mice had fewer footpad infiltrates and lower viral loads, though the abstract frames this at the arthritogenic-alphavirus level rather than ONNV specifically.

These are **host susceptibility/severity modifiers demonstrated in mice and cells, not human risk alleles.** No human orthologue variant has been shown to alter ONNV risk.

### Risk factors — environmental, behavioural and demographic

These dominate the actual risk profile:

- **Residence in or travel to endemic sub-Saharan Africa**, particularly near standing water. Rezza et al. note that *Anopheles* larvae develop in *"larger bodies of clear, permanent water,"* unlike *Aedes*. Sanders 1999 (PMID 10515801) found the 1996–97 Ugandan epidemic **clustered near lakes and swamps**.
- **Proximity-based household clustering.** LaBeaud AD et al., *PLoS Negl Trop Dis* 2015;9(2):e0003436 (coastal Kenya) found transmission hotspots within villages and household clustering *"peaking at the 200-500m range,"* concluding household location *"may be a defining factor for the ecology of alphaviral transmission in this region."* The same study reported the counter-intuitive finding that adults owning a bicycle or motor vehicle were more likely to be seropositive. A 2015 correction notice exists (PLoS NTD 9(4):e0003674) which I did not read — verify figures against it.
- **Familial clustering.** The CDC EID letter on the 1996 Ugandan outbreak states that familial clustering occurs in households (Rwaguma 1997, PMID 9126450).
- **Exposure to night-biting mosquitoes / absence of bed nets.** Because the vectors are *"night-feeding anopheline mosquitoes"* (Rezza, verbatim), risk is concentrated in sleeping hours — the exposure window for malaria, not for daytime-biting *Aedes*.
- **Age and sex:** the 1996 outbreak letter reports that **all age groups and both sexes were equally affected.** Seroprevalence rises with age as a cumulative-exposure effect: Rezza et al. note children had lower IgG prevalence than adults in coastal Kenya.
- **Occupational/agricultural rural residence** is implied by the lake-and-swamp distribution but was not quantified as an independent risk factor in anything I retrieved.

### Protective factors

- **Genetic protective factors: none identified in humans.** No protective variant, no gnomAD-based analysis, nothing in the literature retrieved. In mice, loss of MXRA8, FHL1 or UBXN3B function is protective — the inverse framing of the susceptibility data above — but no human protective allele has been described.
- **Prior ONNV infection** confers immunity; the apparent-to-inapparent infection ratio of ~2:1 and the age gradient in seroprevalence are consistent with durable protection (PMID 28829253).
- **Prior CHIKV infection or CHIKV vaccination** appears cross-protective. Henss L et al., *J Infect Dis* 2020;221(10) (**PMID 31828322**) found in humans that *"Chikungunya virus and o'nyong-nyong virus (ONNV) were both neutralized to a similar extent"* — though the snippet is cut at *"In contrast to infection, vaccin…"*, so the vaccinee result is incompletely retrieved. Weber WC et al. 2025 (**PMID 40096126**) state: *"Previous studies have shown that CHIKV infection or vaccination can provide cross-reactive immunity to ONNV."*
- **Insecticide-treated bed nets and anti-malarial vector control.** Rezza et al. note that anti-malaria measures such as bed nets and personal protection against bites may reduce risk — a direct consequence of shared anopheline vectors.
- **Environmental/dietary protective factors: none established.** No nutrition or lifestyle intervention has been studied for this disease.

### Gene–environment interactions

Genuine GxE data for this disease are essentially absent, and no entry exists in CTD or PheGenI that I could retrieve. The one striking **pathogen–pathogen (environment–environment) interaction** is notable enough to record here:

**Malaria coinfection suppresses ONNV disease.** Torres-Ruesta A, Teo TH, Chan YH, et al., *Life Sci Alliance* 2022;5(4):e202101272 (**PMID 35039441**), "Malaria abrogates O'nyong-nyong virus pathologies by restricting virus infection in nonimmune cells." In murine coinfection, a pre-existing blood-stage *Plasmodium* infection suppressed ONNV-induced pathology, and the effect was **dependent on *Plasmodium*-induced IFN-γ**. Verbatim from the pathogenesis search: *"a preexisting blood-stage Plasmodium infection suppresses ONNV-induced pathologies."* This is mechanistically important because ONNV and *Plasmodium* share the same vector and the same geography, so coinfection is common — and because it cuts directly against the clinical picture, in which ONNV is repeatedly *mistaken* for malaria (§10).

---

## 3. Phenotypes

The frequency data below come primarily from Kiwanuka N et al., *Clin Infect Dis* 1999;29(5):1243–50 (**PMID 10524970**), the only study to formally validate a clinical case definition. That study interviewed and sampled **391 people**, identifying **40 confirmed and 21 presumptive cases** during the 1996–1997 Ugandan epidemic, with viremia documented in 16.

| Phenotype | HPO term | Type | Frequency / detail | Onset, severity, course |
|---|---|---|---|---|
| Fever | `HP:0001945 (Fever)` | Symptom/sign | Near-universal in acute cases; "fever was a common symptom among all patients with detected ONNV" (PMID 41263682, verbatim) | Abrupt onset; typically modest (reported ~99–101°F) and lasting only 2–3 days; episodic/self-limited |
| Polyarthralgia | `HP:0002829 (Arthralgia)`; `HP:0005764 (Polyarticular arthritis)` | Symptom | The cardinal feature; Kiwanuka describes ONN fever as *"an acute, nonfatal illness characterized by polyarthralgia"* (verbatim) | Severe/incapacitating; **knees and ankles most commonly affected** (PMID 10524970); median duration **6 days**; patients immobilized a median of **4 days** (PMID 28829253) |
| Arthritis without effusion | `HP:0001369 (Arthritis)`; absence of `HP:0001386 (Joint swelling)` | Clinical sign | Characteristic | *"crippling arthritis, primarily in the big joints, in the absence of joint effusion"* (PMID 9126450, verbatim). The **absence of effusion is diagnostically important** |
| Maculopapular rash | `HP:0040186 (Maculopapular exanthema)`; `HP:0000988 (Skin rash)` | Physical manifestation | Common; part of the defining triad | Generalized; *"generalized maculopapular skin rash (often itchy)"* (PMID 28829253, verbatim) |
| Pruritus | `HP:0000989 (Pruritus)` | Symptom | Frequently accompanies rash | Mild–moderate |
| Posterior cervical lymphadenopathy | `HP:0025289 (Cervical lymphadenopathy)`; `HP:0002716 (Lymphadenopathy)` | Clinical sign | **The distinguishing feature.** Rezza: *"cervical lymphadenitis, which is peculiar to the former"* (ONNV vs CHIKV), verbatim | Less common in Igbo-Ora outbreaks, though Rezza cautions this may not be strain-related |
| **Triad: joint pain + rash + lymphadenopathy** | — | Composite | **~40%** of cases in the 1961 Uganda outbreak; **23%** of lab-confirmed 1996–97 cases, with or without fever (PMID 28829253) | — |
| Headache | `HP:0002315 (Headache)` | Symptom | Common; present in 3 of 7 Nigerian cases | Acute |
| Conjunctivitis / eye pain | `HP:0000509 (Conjunctivitis)`; `HP:0200026 (Ocular pain)` | Sign/symptom | Reported | Described as "eye pain and reddening with no discharge" (PMID 9126450) |
| Myalgia | `HP:0003326 (Myalgia)` | Symptom | Reported; "body pain" in Nigerian case 4 | Acute |
| Malaise / fatigue | `HP:0033834 (Malaise)`; `HP:0012378 (Fatigue)` | Symptom | "general malaise" (PMID 9126450) | Acute |
| Chest pain | `HP:0100749 (Chest pain)` | Symptom | Reported in 1996 outbreak | — |
| Cough | `HP:0012735 (Cough)` | Symptom | 2 of 7 Nigerian cases | — |
| Diarrhea | `HP:0002014 (Diarrhea)` | Symptom | 2 of 7 Nigerian cases | — |
| Abdominal pain | `HP:0002027 (Abdominal pain)` | Symptom | 3 of 7 Nigerian cases | — |
| Rhinorrhea | `HP:0031417 (Rhinorrhea)` | Symptom | 1 of 7 Nigerian cases | — |
| Gingival bleeding / epistaxis | `HP:0000225 (Gingival bleeding)`; `HP:0000421 (Epistaxis)` | Sign | **Rare** | Rezza: bleeding gums or nosebleeds are rarely reported |
| Joint stiffness | `HP:0001387 (Joint stiffness)` | Symptom | Reported in alphaviral arthropathy generally | — |

### Age of onset, severity, progression — summary

- **Age of onset:** any age; not age-restricted. All age groups affected equally (PMID 9126450). This is an acquired infection, so "onset" means time since exposure, not developmental stage.
- **Incubation:** approximately **8 days** (estimated; PMID 28829253). A recent macaque-model preprint cites 4–7 days for humans.
- **Severity:** moderate to severe in the acute phase and genuinely incapacitating, but **non-fatal in the historical record**. The arthralgia, not the fever, drives severity.
- **Progression:** **episodic and self-limited**, resolving over days; not progressive. Persistent joint pain occurs in *"a minority of patients"* (PMID 28829253).
- **Subclinical fraction:** apparent-to-inapparent ratio ~**2:1**, higher in some studies (PMID 28829253) — so roughly a third of infections are asymptomatic.

### Quality-of-life impact

**There is no ONNV-specific quality-of-life study.** No EQ-5D, SF-36 or PROMIS data exist for this disease — I searched and found none. What can be said directly:

- The acute arthralgia immobilized patients for a **median of 4 days** (PMID 28829253) — a concrete functional measure, and the single best ONNV-specific QoL proxy available.
- GloPID-R part 2 (Pezzi L et al., *Antiviral Res* 2019;172:104611, **PMID 31545982**) explicitly **calls for study of long-term complications**, confirming this as a recognized evidence gap rather than a settled negative.

By analogy to chikungunya — and this is **inference from a related disease, not ONNV data** — persistent alphaviral arthralgia carries substantial disability: pooled analyses put arthralgia prevalence near 72% at 3 months with median resolution ~6.4 months, and one comparative study found chronic chikungunya disease produces measurable disability and impaired QoL comparable to rheumatoid arthritis ([PMC9756924](https://pmc.ncbi.nlm.nih.gov/articles/PMC9756924); [PMC8627389](https://pmc.ncbi.nlm.nih.gov/articles/PMC8627389)). Whether ONNV behaves the same way is **unknown and should not be assumed** — Rezza's "minority of patients" phrasing suggests the chronic burden may be lower.

---

## 4. Genetic/Molecular Information

**This section is largely NOT APPLICABLE.** O'nyong'nyong fever is an infectious disease with no human genetic etiology.

- **Causal genes:** None. No OMIM entry, no ClinVar variants, no HGMD entries. MGI lists Genes (0) for DOID:0050516. The causal agent is a virus, not a mutation.
- **Pathogenic variants / ACMG classification / allele frequencies / somatic vs germline:** **Not applicable.** There are no human variants to classify, so ACMG/AMP criteria, gnomAD frequencies, COSMIC and germline/somatic distinctions have no meaning for this entry.
- **Chromosomal abnormalities:** None. Not applicable.
- **Epigenetics:** No DNA-methylation, histone-modification or chromatin study of ONNV infection was retrieved. ENCODE/Roadmap/DiseaseMeth have no relevant entry. **This is a genuine absence of evidence.**
- **Modifier genes:** As described in §2 — *MXRA8*, *FHL1*, *UBXN3B*, *CXCL10*, *Ifnar1*, *Stat1*. All are **host factors demonstrated in mice or cell culture**, and none has been validated as a human disease modifier.

### Viral genetics (the substantive molecular content for this disease)

**Taxonomy:** family *Togaviridae*, genus *Alphavirus*, species now named *Alphavirus onyong* (`NCBITaxon:3426312`), virus `NCBITaxon:2169701`.

**Relationship to chikungunya.** Powers AM, Brault AC, Tesh RB, Weaver SC, *J Gen Virol* 2000;81(Pt 2):471–9 (**PMID 10644846**), "Re-emergence of Chikungunya and O'nyong-nyong viruses: evidence for distinct geographical lineages and distant evolutionary relationships," established that ONNV is phylogenetically distinct from CHIKV and that the two **diverged thousands of years ago**. Rezza et al. describe ONNV isolates as forming *"a robust, distinct clade apart from all CHIKV strains"* (verbatim). **I was unable to retrieve a specific percent nucleotide or amino-acid identity figure** — that lookup was in the sub-agent task halted by the classifier — so I do not state one.

**Strains and clade structure** (PMID 28829253; PMID 9875334):
- **Gulu** (Uganda, 1959) — the prototype, `NCBITaxon:11028`. Closely related to the Senegal 1963 strain.
- **SG650** (Uganda, 1996–97) — `NCBITaxon:374989`. Lanciotti RS, Ludwig ML, Rwaguma EB, et al., *Virology* 1998;252(1):258–68 (**PMID 9875334**) sequenced its complete genome and found it **closely related to the 1959 strain**, i.e. the 35-year re-emergence was not driven by a novel lineage.
- **Igbo-Ora** — first isolated 1966 from Nigerian patients, later from *Anopheles* in Côte d'Ivoire. Lanciotti's genome sequencing concluded **Igbo-Ora virus is an ONNV strain**, not a separate species; Rezza adds it *"is closely related to the Uganda 1996 outbreak ONNV strain."*
- **Clade structure:** Nigeria 1966, Uganda 1996 and Chad 2004 form one clade separate from Gulu/Senegal. Rezza notes strain relationships *"appear to be independent of location and/or year."* Phylogenies excluded UTRs and *"two highly variable regions in the nsP3 and capsid protein genes."*
- **Kenya 2001** strain was nearly identical to Gulu 1959 — *"only 23 nucleotide differences"* — and Rezza et al. suggest **possible laboratory contamination**, a caveat worth carrying into any phylogeographic claim.

**The nsP3 opal codon — a genuinely distinctive genomic feature.** Lanciotti 1998 reported that all 1996–97 strains carry a **stop codon at the nsP3–nsP4 junction**. Myles KM, Kelly CL, Ledermann JP, Powers AM, *J Virol* 2006;80(10):4992–7 (**PMID 16641290**) showed functionally that replacing the arginine between nsP3 and nsP4 with an **opal termination codon raised infectivity in *An. gambiae* from 39.8% to 75.5%**, with earlier dissemination. Rezza interprets this as a possible **fitness advantage in anophelines**.

**Genome organization and structural proteins: NOT RETRIEVED.** The sub-agent assigned to pull the NC_001512 reference-genome record, UniProt polyprotein entries (nsP1–nsP4; capsid, E3, E2, 6K, E1) and ViralZone virion data was stopped by the safety classifier before completing. I am not filling this from memory. A knowledge-base curator should retrieve NC_001512 and the corresponding UniProt entries directly.

---

## 5. Environmental Information

### Infectious agent

**O'nyong-nyong virus** — `NCBITaxon:2169701 (Onyong-nyong virus)`; species `NCBITaxon:3426312 (Alphavirus onyong)`. Enveloped, positive-sense single-stranded RNA alphavirus. This is the necessary and sufficient cause.

### Vector biology — the defining environmental feature

ONNV is **unique among alphaviruses in being transmitted by anopheline mosquitoes** (PMID 28829253). This single fact drives most of the disease's epidemiology, ecology and prevention.

- **Primary vectors:** *Anopheles funestus* (`NCBITaxon:62324`) and *Anopheles gambiae* (`NCBITaxon:7165`) — *"night-feeding anopheline mosquitoes"* which *"are also malaria vectors"* (Rezza, verbatim).
- **Field isolations:** Johnson BK, Gichogo A, Gitau G, et al., *Trans R Soc Trop Med Hyg* 1981;75(2):239–41 (**PMID 6272457**) recovered a virus similar or identical to ONNV in June 1978 from a pool of *An. funestus* caught at Ahero on the Kano Plain, western Kenya. Williams MC, Woodall JP, Corbet PS, Gillett JD, *Trans R Soc Trop Med Hyg* 1965;59:300–6 (**PMID 14298035**) reported the original *Anopheles* isolations. Corbet PS, Williams MC, Gillett JD, *Trans R Soc Trop Med Hyg* 1961;55:463–80 (**PMID 13881254**) conducted the original epidemic-site vector studies.
- **A third vector species:** Lutwama JJ, Kayondo J, Savage HM, Burkot TR, Miller BR, *Am J Trop Med Hyg* 1999;61(1):158–62 (**PMID 10432073**), entomologic study in Bbaale village, Rakai District during the 1996–97 epidemic, presumed *An. funestus* the principal vector and reported **the first isolation of ONNV from *Mansonia uniformis***.
- **Molecular basis of vector specificity:** Saxton-Shaw KD, Ledermann JP, Borland EM, et al., *PLoS Negl Trop Dis* 2013;7(1):e1931 (**PMID 23359824**), "O'nyong nyong virus molecular determinants of unique vector specificity reside in non-structural protein 3." Fifteen chimeric viruses were tested in *An. gambiae*; verbatim: *"Only one region, non-structural protein 3 (nsP3), was sufficient to up-regulate infection."* Swapping ONNV nsP3 into a CHIKV chimera raised infection **from 0% to 63.5%**. Rezza adds that *"all of the ONNV structural proteins are necessary for infection of An. gambiae"* (verbatim) while nsP3 is *sufficient to confer* anopheline competence on CHIKV.
- **Mosquito host factors:** Cottis S et al., *PLoS Pathog* 2026 (**PMID 42447179**) report *"the ONNV non-structural protein 3 (nsP3), which binds to Rin"* in *Anopheles*. Byers NM et al., *PLoS Negl Trop Dis* 2023;17(1) (**PMID 36696390**) catalogued mosquito proteins interacting with CHIKV and ONNV nsP3.
- **Mosquito innate immunity:** Rezza notes vector competence *"appears to be conditioned by innate immune response in An. gambiae,"* citing RNA interference work (Keene et al. 2004, **PMID 15583140**). Brault AC, Foy BD, Myles KM, et al., *Insect Mol Biol* 2004;13(6):625–35 (**PMID 15606811**) used GFP-expressing recombinant ONNV to show **atypical sites of initial infection and dissemination** in *An. gambiae*.
- **Larval ecology:** *Anopheles* larvae require *"larger bodies of clear, permanent water,"* unlike *Aedes* — explaining the lake- and swamp-associated distribution of outbreaks.

### Reservoir

**Unknown.** This is one of the most important open questions in ONNV biology. Rezza et al.: the enzootic cycle and reservoir hosts *"remain unknown."* GloPID-R part 5 (Pezzi L, Diallo M, Rosa-Freitas MG, et al., *Antiviral Res* 2020;174:104670, **PMID 31812638**) concludes ONNV is **probably maintained in an enzootic cycle not yet characterized**, with *Anopheles* species as main vectors and **humans as amplification hosts**. Antibodies have been found in wildlife in the Democratic Republic of Congo and Gabon (PMID 28829253), but no reservoir has been confirmed.

### Lifestyle and other environmental factors

No toxin, radiation, pollution or occupational exposure has any established role. Smoking, alcohol, diet and exercise have not been studied in relation to this disease, and CTD/TOXNET/EPA resources have no relevant content. The operative "lifestyle" factors are **sleeping without a bed net in an endemic rural area near permanent water**, and **night-time outdoor exposure**.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Step 1.** An infected female *Anopheles funestus* or *An. gambiae* takes a night-time blood meal and **deposits ONNV into human dermis and subcutaneous tissue** — `GO:0046718 (symbiont entry into host cell)`. *(Demonstrated — vector isolations, PMID 6272457, PMID 14298035, PMID 10432073.)*

**Step 2.** Virions **bind the host cell-adhesion receptor MXRA8 on permissive cells**, which **leads to** receptor-mediated internalization, probably via `GO:0072583 (clathrin-dependent endocytosis)`, and cytoplasmic delivery of the positive-sense RNA genome. *(Receptor use demonstrated in vitro and in mice — PMID 29769725, PMID 31484075. The clathrin step is inferred from general alphavirus biology, not ONNV-specific data.)*

**Step 3.** Genome translation yields nonstructural proteins, which **results in** `GO:0019079 (viral genome replication)` in local permissive cells — chiefly **fibroblasts** `CL:0000057 (fibroblast)`. *(Demonstrated: Weber 2025, PMID 40096126, reports ONNV "replicated to higher levels in human dermal fibroblasts and Vero cells.")* Efficient replication **requires the host protein FHL1**. *(Demonstrated in mice and cells — PMID 37884534, PMID 42616815.)*

**Step 4.** Local replication **leads to** drainage to regional lymph nodes `UBERON:0000029 (lymph node)` and then to **viremia**, seeding blood `UBERON:0000178 (blood)`. *(Demonstrated in humans — viremia documented in 16 cases, PMID 10524970; Rezza notes isolation from blood is often possible in the first week, especially the first three days. Demonstrated in macaques — "All animals became viremic at 2 days post inoculation (dpi)," PMID 42430456 / preprint 41394611, verbatim.)*

**Step 5 — BRANCH POINT.** Viremia **results in** dissemination along two principal routes:

> **Branch 5a — Musculoskeletal.** Virus seeds **synovial tissue** `UBERON:0002217 (synovial joint)` and **skeletal muscle** `UBERON:0001134 (skeletal muscle tissue)`, infecting **synovial fibroblasts** `CL:0000214 (synovial cell)` and muscle `CL:0008002 (skeletal muscle fiber)`. *(Synovial fibroblast infection demonstrated in vitro — PMID 33737658, PMID 34201243. Joint and muscle inflammation demonstrated in macaques — "joint and muscle inflammation" and "histological features of early-stage arthritis," PMID 42430456, verbatim.)*
>
> **Branch 5b — Cutaneous and lymphoid.** Virus and the ensuing immune response in **skin** `UBERON:0002097 (skin of body)` and **cervical lymph nodes** `UBERON:0002429 (cervical lymph node)` **lead to** the maculopapular rash and the characteristic posterior cervical lymphadenopathy. *(Demonstrated clinically in humans and reproduced in macaques — "rhesus macaques developed detectable viremia, rash, lymphadenopathy," PMID 42430456, verbatim. The precise cellular target in skin is **not established for ONNV** — an inference gap.)*
>
> **Branch 5c — Neural (minor, in vitro only).** ONNV infects **human Schwann cells**, which express MXRA8. *(In vitro only — Bedoui Y et al., Cells 2022;11(23), PMID 36611893: "human SC expressed the recently identified alphavirus receptor MxRA8," verbatim. No clinical neuropathy is attributed to ONNV, so the significance is unknown.)*

**Step 6.** Infection of non-immune cells triggers innate sensing, which **leads to** `GO:0032606 (type I interferon production)` and `GO:0034340 (response to type I interferon)`, mounting `GO:0051607 (defense response to virus)`. **Type I IFN is the decisive control mechanism**: its loss converts non-lethal to lethal infection. *(Demonstrated in mice — "Deficiency in type I interferon signaling (A129, STAT1 KO) left mice susceptible to lethal disease," and "Strain SG650 was more virulent in the STAT1 KO and A129 than MP30," PMID 23568285. IFN-γ loss alone had no effect.)* An interferon-independent restriction arm also exists: the lncRNA ALPHA inhibits both CHIKV and ONNV replication independently of interferon *(PMID 36167073)*.

**Step 7.** Innate activation **results in** `GO:0019221 (cytokine-mediated signaling pathway)` and `GO:0006954 (inflammatory response)`, with **monocyte activation** `CL:0000576 (monocyte)` and recruitment of **macrophages** `CL:0000235 (macrophage)` into joint and muscle tissue. *(Demonstrated in macaques — "Both classical and nonclassical monocytes were activated (CD169+), peaking at 3 dpi," PMID 42430456, verbatim. Chemokine dependence demonstrated in mice — CXCL10-deficient mice had fewer footpad infiltrates, PMID 33147869. Cytokine output is FHL1-dependent, PMID 37884534.)* In ONNV-infected synovial fibroblasts, **CCL2 and IL-1β expression** is induced and is reducible by quercetin *(in vitro — PMID 33737658)*.

**Step 8.** **CD4+ T cells** `CL:0000084 (T cell)` drive the joint pathology. *(Demonstrated in an immunocompetent C57BL/6J mouse model with PET imaging — Chan YH, Teo TH, Torres-Ruesta A, et al., Front Immunol 2020;11:894, PMID 32477364: the model "reproduced arthralgia and viremia" seen in patients, and "CD4+ T cells drove joint pathology.")* This places ONNV arthritis mechanistically alongside CHIKV as an **immunopathological rather than purely cytopathic** process.

**Step 9.** Tissue-level inflammation of synovium and muscle **leads to** the clinical manifestations: **severe polyarthralgia without effusion**, myalgia, fever, rash and lymphadenopathy. The absence of joint effusion despite "crippling arthritis" (PMID 9126450) suggests **periarticular and synovial inflammation without substantial exudation** — a mechanistic inference from the clinical sign, not a demonstrated histological finding in humans.

**Step 10.** **Adaptive immunity resolves infection.** Neutralizing antibody develops, and B and T cell proliferation occurs. *(Demonstrated in macaques — PMID 42430456 reports "T and B cell proliferation, neutralizing antibody development." In humans, serum IgM appears in the second week and persists ~2 months, occasionally ≥6 months, PMID 28829253.)* Rezza notes that in A129 mice, innate responses are important for initial control while the adaptive immune system was *"relatively unimportant"* in protection against acute infection — so **innate control is upstream and dominant; adaptive immunity governs clearance and durable protection.**

**Step 11 — alternative branch.** In a minority of patients, joint pain **persists** beyond the acute illness. The mechanism is **not established** for ONNV; Suchowiecki K et al., *Curr Rheumatol Rep* 2021;23(4):26 (**PMID 33847834**) note that the cause of persistent joint pain after arthropod-virus infection remains poorly understood. *(Inferred gap, explicitly flagged by GloPID-R part 2, PMID 31545982.)*

### Upstream vs downstream summary

**Upstream:** vector inoculation → MXRA8 engagement → FHL1-dependent replication in fibroblasts → viremia. **Midstream:** type I interferon response (the rate-limiting host control point). **Downstream:** monocyte/macrophage recruitment, CD4+ T-cell-driven synovitis, cytokine/chemokine output → arthralgia, rash, lymphadenopathy. **Resolution:** neutralizing antibody.

### Coverage of remaining mechanism categories

- **Molecular pathways:** No KEGG/Reactome/WikiPathways entry specific to ONNV was retrieved. The documented pathways are **type I interferon signalling**, **cytokine/chemokine signalling (CXCL10, CCL2, IL-1β)** and **RNAi in the vector**. **No Wnt, MAPK, mTOR or PI3K-AKT involvement has been reported for ONNV** — I found none and do not infer any.
- **Protein dysfunction:** Not applicable in the misfolding/aggregation sense. The relevant protein biology is **viral** (nsP3 as the vector-specificity determinant; the nsP3–nsP4 opal codon) and **host-factor co-option** (MXRA8, FHL1).
- **Metabolic changes:** **No metabolomic or metabolic-pathway study of ONNV infection was retrieved.** One intriguing adjacent finding: Zhao FR et al., *J Clin Invest* 2026 (**PMID 42454492**), "Gut microbe-derived short-chain fatty acids regulate alphavirus arthritis and macrophage activation in mice" — but the abstract does not name ONNV, so **I cannot attribute it to this disease.**
- **Biochemical abnormalities:** No enzyme deficiency, receptor defect or ion-channel defect. Not applicable.
- **Epigenetic changes:** None retrieved. Genuine gap.
- **Molecular profiling (transcriptomics, proteomics, metabolomics, lipidomics):** **No ONNV-specific GEO/ArrayExpress/PRIDE/MetaboLights dataset was retrieved.** The macaque study (PMID 42430456) performed immunophenotyping, but I did not retrieve an accession. This is a substantial gap for a knowledge base.
- **Single-cell / spatial transcriptomics / multi-omics:** **None found for ONNV.**
- **Functional genomics screens:** **Yes** — the MXRA8 discovery was a **CRISPR screen** (PMID 29769725). This is the single most consequential functional-genomics result for the disease.

---

## 7. Anatomical Structures Affected

### Organ level

**Primary:**
- **Joints** — `UBERON:0002217 (synovial joint)`; the Disease Ontology definition explicitly locates the infection "in joint." Specific joints named in the literature: **knees** `UBERON:0001485 (knee joint)` and **ankles** `UBERON:0001488 (ankle joint)` were **the most commonly affected** (PMID 10524970); large joints predominate generally (PMID 28829253). `UBERON:0001491 (wrist joint)` is implicated in large-joint polyarthralgia though not specifically enumerated. Note: "joint" has **no exact UBERON label** — the available terms are `UBERON:0000982 (skeletal joint)` and `UBERON:0004905 (articulation)`.
- **Skin** — `UBERON:0002097 (skin of body)`; generalized maculopapular rash.
- **Lymph nodes** — `UBERON:0000029 (lymph node)`, specifically `UBERON:0002429 (cervical lymph node)`, posterior cervical group.
- **Skeletal muscle** — `UBERON:0001134 (skeletal muscle tissue)`; myalgia clinically, myositis in the FHL1 mouse model (PMID 37884534) and muscle inflammation in macaques (PMID 42430456).
- **Blood** — `UBERON:0000178 (blood)`; viremia is the dissemination compartment.

**Secondary / minor:**
- **Conjunctiva** — `UBERON:0001811 (conjunctiva)`; conjunctival injection with eye pain and no discharge.
- **Gingiva and nasal mucosa**; rare bleeding manifestations.

**NOT established as target organs:** liver `UBERON:0002107 (liver)`, spleen `UBERON:0002106 (spleen)` and central nervous system `UBERON:0001017 (central nervous system)`. I looked for hepatic, splenic and neurological involvement and **found no ONNV-specific evidence**; these terms are listed only to record that they were checked and are negative. The in-vitro Schwann-cell susceptibility (PMID 36611893) is the only hint of peripheral-nerve tropism and has no clinical correlate.

**Body systems involved:** musculoskeletal (primary), integumentary, lymphatic/immune, haematological (viremia). Cardiovascular, respiratory, digestive, endocrine and nervous systems are **not primarily involved**.

### Tissue and cell level

| Cell type | CL term | Evidence | Evidence class |
|---|---|---|---|
| Dermal fibroblast | `CL:0000057 (fibroblast)` | Higher ONNV replication in human dermal fibroblasts (PMID 40096126) | In vitro |
| Synovial fibroblast | `CL:0000214 (synovial cell)` | ONNV-infected human synovial fibroblasts; CCL2/IL-1β induction (PMID 33737658, PMID 34201243) | In vitro |
| Monocyte | `CL:0000576 (monocyte)` | Classical and nonclassical monocytes activated (CD169+), peaking 3 dpi (PMID 42430456) | Macaque, in vivo |
| Macrophage | `CL:0000235 (macrophage)` | Reduced immune infiltrates in FHL1-KO (PMID 37884534); CXCL10-dependent infiltration (PMID 33147869) | Mouse |
| T cell (CD4+) | `CL:0000084 (T cell)` | CD4+ T cells drive joint pathology (PMID 32477364); T-cell proliferation in macaques (PMID 42430456) | Mouse, macaque |
| B cell | `CL:0000236 (B cell)` | B-cell proliferation, neutralizing antibody (PMID 42430456) | Macaque |
| Skeletal muscle fiber | `CL:0008002 (skeletal muscle fiber)` | Myositis (PMID 37884534); muscle inflammation (PMID 42430456) | Mouse, macaque |
| Schwann cell | — (no CL term retrieved) | MXRA8-expressing, ONNV-permissive (PMID 36611893) | In vitro |

**Checked and NOT established for ONNV:** `CL:0000062 (osteoblast)` — I searched specifically and retrieved no ONNV osteoblast data, despite osteoblast involvement being described for other arthritogenic alphaviruses. `CL:0000115 (endothelial cell)`, `CL:0000451 (dendritic cell)`, `CL:0000623 (natural killer cell)`, `CL:0000312 (keratinocyte)` — no ONNV-specific evidence retrieved.

**Tissue types affected:** connective tissue (synovium), epithelial (skin, conjunctiva), muscle. Nervous tissue only in vitro.

### Subcellular level

Alphavirus replication occurs in **cytoplasmic membrane-associated replication complexes**. However, **I retrieved no ONNV-specific subcellular localization study**, and the sub-agent tasked with UniProt/ViralZone subcellular data was halted. I therefore **decline to assign GO Cellular Component terms** rather than infer them from general alphavirus biology — the honest position for a knowledge base entry.

### Localization and lateralization

Arthralgia is **polyarticular, bilateral and broadly symmetric**, affecting large joints — consistent with `HP:0040311 (Symmetric polyarthritis)` and `HP:0005764 (Polyarticular arthritis)`, though note that **HPO has no term labelled simply "Polyarthritis."** Rash is **generalized**, not localized. Lymphadenopathy is **posterior cervical**, typically bilateral. No asymmetric or unilateral pattern has been described.

---

## 8. Temporal Development

### Onset

- **Age:** any; no age restriction. All age groups affected equally in epidemics (PMID 9126450). Not congenital, pediatric-specific, or late-onset.
- **Incubation period:** ~**8 days** (estimated; PMID 28829253); a recent macaque preprint cites 4–7 days for human infection.
- **Onset pattern:** **acute**, with abrupt fever and joint pain. Not insidious, not chronic at onset.

### Progression

- **Stages:** no formal staging system exists (no AJCC/WHO classification — not applicable to a self-limited acute infection). A practical natural history is: *incubation (~8 days) → acute febrile/arthralgic phase (days) → convalescence → (minority) persistent arthralgia.* The macaque model describes "early-stage arthritis" histology, suggesting a histological staging axis may be definable experimentally (PMID 42430456).
- **Progression rate:** rapid onset, rapid resolution of fever (2–3 days), slower resolution of arthralgia (median 6 days, PMID 10524970).
- **Course pattern:** **episodic / self-limited.** Not progressive, not relapsing-remitting in the classical sense. Rezza: the illness is *"typically self-limiting."*
- **Duration:** acute illness typically a few days; functional immobilization median **4 days**; arthralgia median **6 days**. A minority experience persistent joint pain of unquantified duration.

### Patterns

- **Remission:** **spontaneous** and essentially universal. There is no treatment-induced remission, because there is no specific treatment. Rezza: *"There is no specific treatment"* (verbatim).
- **Critical periods:** The **first week of illness, especially the first three days**, is the critical diagnostic window — virus can be isolated from blood and RT-PCR detects viral RNA during viremia (PMID 28829253). **Serum IgM appears in the second week**, persisting ~2 months and occasionally ≥6 months. There is **no therapeutic critical window**, since no intervention alters the course. For prevention, the critical window is vector exposure during night-time hours.
- **Epidemic periodicity:** The disease shows a striking **decades-scale epidemic pattern** — a massive 1959–1962 epidemic, apparent silence until 1996, then re-emergence — superimposed on continuous low-level endemic transmission revealed by serosurveys (§9).

---

## 9. Inheritance and Population

### Inheritance — NOT APPLICABLE

O'nyong'nyong fever is an **acquired vector-borne infection with no inheritance pattern.** The following template fields have no meaning for this disease and are recorded as not applicable: inheritance pattern (AD/AR/X-linked/mitochondrial/polygenic), penetrance, expressivity, genetic anticipation, germline mosaicism, founder effects, consanguinity, and carrier frequency. There is no carrier state. MGI's disease page confirms **Genes (0)**.

### Epidemiology

**The honest headline: true incidence and prevalence are unknown, and all figures below are either outbreak attack rates or serosurvey estimates.** Rezza et al. state morbidity is *"undoubtedly underestimated."*

**The 1959–1962 epidemic.** ONNV was first isolated in **Uganda in 1959** (Lanciotti 1998: *"ONN was initially isolated in northern Uganda in 1959 during the early stages of an explosive arbovirus…"*). It spread through Uganda, Kenya and the Lake Victoria shores and across eastern and western Africa. Rezza et al. cite **more than 2 million cases in eastern Africa alone** — making this one of the largest arbovirus epidemics ever recorded. *(Caveat: the commonly cited "Gulu, Uganda" first-isolation site and the 2-million figure appear in reviews; the primary 1960s outbreak papers have no PubMed abstracts, so I could not verify them against the primary source.)*

**The silent interval.** No documented cases after 1962 in those regions until 1996 — a **35-year absence**.

**The 1996–1997 Ugandan re-emergence.** Recognized July 1996 in **Rakai District**, southwestern Uganda, with onset reported from June 1996; spread to **Mbarara and Masaka** districts and to **Bukoba district, northern Tanzania** (PMID 9126450).
- Sanders EJ et al., *J Infect Dis* 1999;180(5):1436–43 (**PMID 10515801**), household serosurvey: **estimated infection rates 45% in affected areas vs 3% in comparison areas; attack rates 29% vs 0%.** Near **Lake Kijanebalola, infection and attack rates reached 68% and 41%.** The epidemic clustered near lakes and swamps.
- The CDC letter states, verbatim: *"In areas where the disease is epidemic, 60% to 80% of the people are infected"* (PMID 9126450).
- Rezza et al. summarize the range as infection rates 3–45% and attack rates 3–29%.

**Chad, 2004.** Bessaud M, Peyrefitte CN, Pastorino BA, et al., *Emerg Infect Dis* 2006;12(8):1248–50 (**PMID 16965706**), "O'nyong-nyong Virus, Chad" — the **first laboratory-confirmed human ONNV infection in Chad**, isolated from peripheral blood mononuclear cells of a patient who seroconverted to a CHIKV-related virus, with partial genome sequencing and phylogenetic analysis. (Rezza separately notes a French soldier returning from Chad was infected.)

**Seroprevalence — the modern evidence base.** These are the most informative population data, and they consistently show that **ONNV, not CHIKV, accounts for most alphavirus exposure in East Africa**:

| Setting | Finding | Source |
|---|---|---|
| Coastal Kenya (Kwale, n=1,848, 2009) | **486 (26%) seropositive by IgG ELISA**; of 443 PRNT-confirmed, **25 (6%) CHIKV+, 250 (56%) ONNV+, 168 (38%) high titers for both** | LaBeaud 2015, PLoS NTD 9(2):e0003436 (correction: 9(4):e0003674) |
| Coastal Kenya (as summarized by Rezza) | IgG prevalence **56% ONNV vs 6% CHIKV**; children lower than adults | PMID 28829253 |
| Kenya lake/river basins | Overall alphavirus IgG **2.6%**: CHIKV and Sindbis 0.26%, **ONNV 0.8%**, Semliki Forest 1.3% | PMID 28829253 |
| Kano Plain, Kenya | Average annual incidence **~10%** | PMID 28829253 |
| Uganda blood donors (2006–07, 5 regions) | CHIKV had highest antibody prevalence, but **PRNT indicated ONNV was the infecting virus for most samples** | [PMC6411207](https://pmc.ncbi.nlm.nih.gov/articles/PMC6411207) |
| Uganda febrile sentinel surveillance (n=2,749, 63 districts, 2019–2022) | **No CHIKV RNA detected; 2 samples ONNV RNA-positive; anti-CHIKV IgM in 8.5% (235/2,749)**, peaking 2020; substantial ELISA-vs-PRNT discordance | Nyamwaya DK et al., PLoS NTD 2026;20(12):e0014932, **PMID 43171400** |
| Cameroon (Fako Division) | **67.1% of 79 sera** reacted to ≥1 antigen; CHIKV and ONNV the most frequent alphavirus reactions (**34.2%**) | Fokam EB et al., East Afr Med J 2010;87(6):262–8, **PMID 23057269** |
| Cameroon, national (n=6,324, 2010–2023) | *"despite no cases reported in Cameroon, ONNV has circulated endemically across the country for decades with an average of 332,000 annual infections and 8 million individuals with a history of infection"* — CHIKV only sporadic, ~1.7% prevalence | Abanda NN et al., medRxiv preprint, **PMID 42428059** — **PREPRINT, not peer-reviewed** |
| Senegal (n=470 non-febrile, 3 regions) | **ELISA 38.5% overall** (Kedougou 48.6%, Thies 31.9%, Sindia 14.9%); **microneutralization: CHIKV 7.4%, ONNV 9.8%** | Tonto PB et al., J Med Virol 2025;97(3):e70282, **PMID 40028687** |
| Western Kenya febrile children (n=1,045, 2015–2018) | **No active ONNV viremia detected**; >half had malaria parasitemia | Shah MM et al., Am J Trop Med Hyg 2021;104(4):1435–7, **PMID 33617476** |

The Cameroon national estimate — ~332,000 annual infections in a single country with **zero reported cases** — is the sharpest available illustration of the gap between true burden and surveillance. Treat it cautiously: it is a preprint.

**Other countries with serological or virological evidence** (PMID 28829253; PMID 31545982): Uganda, Kenya, Tanzania, Senegal, Nigeria, Chad, Cameroon, Côte d'Ivoire (Igbo-Ora outbreaks 1984–85), Ghana, Sierra Leone, Liberia (among refugees), DRC and Gabon (wildlife antibodies). GloPID-R part 2 summarizes the picture as **two large African outbreaks in the last 60 years plus sporadic serosurveys and case reports**, with cross-reactivity and scarce genetic data limiting epidemiology.

**Nigeria, 2023–2024.** Erameh C, Kwaghe V, Ogbaini-Emovon E, et al., *Clin Infect Dis* 2025;81(Suppl 4):S190–S193 (**PMID 41263682**) — seven patients detected at two tertiary hospitals (Abuja FCT and Edo State) between September 2023 and May 2024 under the SAFIAN surveillance study.

### Population demographics

- **Affected populations:** sub-Saharan African populations in endemic rural areas. **No ethnic or ancestry-based susceptibility differences are known**, and none would be expected — exposure, not ancestry, drives the distribution.
- **Geographic distribution:** endemic across much of sub-Saharan Africa, with documented transmission in East Africa (Uganda, Kenya, Tanzania), Central Africa (Chad, Cameroon, DRC, Gabon) and West Africa (Nigeria, Senegal, Côte d'Ivoire, Ghana, Sierra Leone, Liberia). Distribution follows *Anopheles* ecology — lakes, swamps, permanent clear water.
- **Geographic distribution of variants:** two major clades (§4) — Gulu/Senegal vs Nigeria 1966/Uganda 1996/Chad 2004 — but Rezza notes clade membership *"appear[s] to be independent of location and/or year,"* so **there is no clean genotype–geography mapping.**
- **Sex ratio:** approximately **1:1**. Both sexes equally affected (PMID 9126450). *(Note the Nigerian case series was 6 female to 1 male out of 7 — far too small to indicate anything.)*
- **Age distribution:** all ages affected in epidemics; **seroprevalence increases with age** as cumulative exposure, with children showing lower IgG prevalence than adults.
- **Travel-associated cases:** Rezza notes *"few cases"* identified in travellers from Africa to Europe, and advises considering ONNV in dengue-like illness. My targeted search for imported-case reports was blocked by PubMed's cookie wall, so **I could not enumerate these.**

---

## 10. Diagnostics

### The central diagnostic problem

ONNV is **systematically misdiagnosed**, in two directions. Clinically it is mistaken for malaria, chikungunya, dengue and Lassa fever; serologically it is mistaken for chikungunya. The Nigerian case series makes the first point bluntly — *"The clinical presentation mimicked malaria and Lassa fever"* — and concludes: *"Clinicians should consider ONNV as a differential diagnosis in malaria-negative febrile patients"* (PMID 41263682, verbatim).

### Laboratory tests

- **Virus isolation from blood** — possible in the first week, **especially the first three days** (PMID 28829253). Historically performed by intracranial inoculation and passage in baby mice (PMID 9126450).
- **RT-PCR / RT-qPCR** — detects viral RNA during viremia. `NCIT:C18136 (Reverse Transcriptase-Polymerase Chain Reaction)`. The best-characterized modern assay: **Wesselmann KM, Luciani L, Thirion L, de Lamballerie X, Charrel R, Pezzi L**, *Emerg Microbes Infect* 2024;13(1):2429650 (**PMID 39530886**) — a new **E1-gene RT-qPCR for ONNV**, usable in monoplex or duplex with an existing CHIKV nsp1 assay. Performance: **limit of detection <10 RNA copies/µL, linear range ~10²–10⁸ copies/µL, 100% specificity** against a panel of arboviruses and other pathogens.
- **TaqMan Array Card (TAC)** — the multiplex RT-PCR platform that detected all seven Nigerian cases. Important caveat, verbatim: *"TAC is designated for research use only (RUO) and is not intended for clinical diagnosis"* (PMID 41263682).
- **An RT-RPA assay** also exists (**PMID 39627454**, 2024), retrieved by title only.
- **Serology — IgM and IgG ELISA.** `NCIT:C16553 (ELISA)`. Serum **IgM appears in the second week** and persists ~2 months, occasionally ≥6 months (PMID 28829253). Two serum samples were IgM-positive to O'nyong-nyong antigen in the 1996 investigation (PMID 9126450).
- **Plaque reduction neutralization test (PRNT)** — **the reference standard for distinguishing ONNV from CHIKV.** Rezza et al., verbatim: *"reciprocal plaque-reduction neutralization tests (PRNT) are needed"* to distinguish ONNV from CHIKV immunity (typically IgG). The historical serological groundwork is Williams MC, Woodall JP, Porterfield JS, *Trans R Soc Trop Med Hyg* 1962;56:166–72 (**PMID 14038061**), "Human antibody studies by plaque inhibition and other serological tests," and the antigenic comparison Chanas AC, Hubalek Z, Johnson BK, Simpson DI, *Arch Virol* 1979;59(3):231–8 (**PMID 88212**), which compared two chikungunya plaque variants serologically with ONNV and found ONN distinct in some biological properties.
- **Multiplex antigen serology** — Yman V et al., *Nat Commun* 2026;17(1):3491 (**PMID 41986360**) *"quantify antibody responses to 28 antigens from nine arboviruses"* — a promising approach to the cross-reactivity problem, retrieved at abstract-snippet level only.

### Cross-reactivity — the dominant caveat

This deserves its own statement because it invalidates much of the historical literature:

- **GloPID-R part I** (Pezzi L, Reusken CB, Weaver SC, et al., *Antiviral Res* 2019;166:66–81, **PMID 30905821**) concluded that molecular assays need evaluation and standardization and that IgM detection cross-reacts among CHIKV, ONNV and MAYV. Verbatim: *"no reported high-throughput assay that can distinguish among these different viruses."*
- **Nyamwaya 2026** (PMID 43171400) found **substantial ELISA-versus-PRNT discordance** in Ugandan sentinel surveillance, consistent with CHIKV/ONNV serological cross-reactivity, and concluded ONNV may be under-recognized.
- **Henderson BE, Kirya GB, Hewitt LE**, *Bull World Health Organ* 1970;42(5):797–805 (**PMID 5311064**), serological survey of 1,869 human sera from 8 areas of Uganda, 1967–69: the chikungunya antibody seen in parts of northwest Uganda **was thought to reflect prior cross-reacting ONN virus infection** — a 1970 observation that anticipated the modern problem exactly.

**Practical consequence: any ONNV or CHIKV seroprevalence figure not confirmed by neutralization should be treated as an "alphavirus exposure" figure, not a virus-specific one.** The Senegal study illustrates the magnitude: 38.5% by ELISA collapses to 9.8% ONNV / 7.4% CHIKV by microneutralization.

### Imaging, functional tests, electrophysiology, biopsy, pathology

**No ONNV-specific data retrieved for any of these.** No RadLex-indexed imaging findings, no pulmonary/cardiac functional testing, no EEG/EMG/ECG/nerve-conduction findings, and **no human biopsy or histopathology series**. The only histopathology available is from the macaque model, which showed *"histological features of early-stage arthritis"* (PMID 42430456). Imaging is not used diagnostically; the diagnosis is clinical plus molecular/serological.

### Genetic testing — NOT APPLICABLE

WGS, WES, gene panels, single-gene testing, chromosomal microarray, karyotyping, FISH, mtDNA testing and repeat-expansion testing have **no role** in this disease. There is no human genotype to test. (Viral genome sequencing is used for research and phylogenetics — PMID 9875334 — but this is pathogen genomics, not patient genetic testing, and should be recorded separately in a knowledge base.)

### Omics-based diagnostics

**None in clinical use.** No RNA-seq, proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic exists for ONNV. Multiplex serology (PMID 41986360) is the nearest thing to an omics-adjacent approach.

### Clinical criteria

**The validated case definition** (Kiwanuka N et al., *Clin Infect Dis* 1999, **PMID 10524970**) is the key clinical tool:

> **Fever + arthralgia + lymphadenopathy** → **specificity 83%, sensitivity 61%.**

This is designed for **surveillance**, not individual diagnosis, and its modest sensitivity means it misses roughly 2 in 5 cases. No DSM, ICD-based or professional-society diagnostic criteria exist beyond this.

### Differential diagnosis

| Condition | Distinguishing features |
|---|---|
| **Chikungunya** | The hardest to distinguish. Rezza: differentiation *"may be difficult on clinical grounds alone."* **Cervical lymphadenitis is "peculiar to" ONNV.** CHIKV is *Aedes*-borne (daytime), ONNV *Anopheles*-borne (night). Requires reciprocal PRNT or discriminating RT-qPCR |
| **Malaria** | Shares vector and geography; coinfection occurs. Five of seven Nigerian ONNV cases were diagnosed as malaria. Critically, *"two of our cases tested positive on malaria RDT and three tested positive via microscopy, but these results were contradicted by the TAC"* (PMID 41263682) |
| **Dengue** | Rezza advises considering ONNV in dengue-like illness in returning travellers. Matters therapeutically — NSAID/aspirin avoidance until dengue excluded |
| **Lassa fever** | Explicitly named as a clinical mimic in Nigeria (PMID 41263682); one case was PCR-positive for Lassa |
| **Zika** | Shares rash, arthralgia and conjunctivitis |
| **Other Semliki Forest complex alphaviruses** | Mayaro, Ross River, Semliki Forest, Sindbis — overlapping serology; Semliki Forest IgG was actually the most prevalent alphavirus in Kenyan lake/river basins (1.3%) |
| **Rickettsiosis** | Detected in Nigerian case 7 |
| **Rheumatoid arthritis / reactive arthritis** | For persistent cases; alphaviral arthropathy is reviewed in McGill PE, *Baillieres Clin Rheumatol* 1995 (**PMID 7728877**) and Lopes Marques CD et al., *Best Pract Res Clin Rheumatol* 2020;34(4):101502 (**PMID 32312678**) |

### Screening

**No screening programme exists or is indicated.** Newborn screening, carrier screening, cascade screening and preimplantation/prenatal testing are **all not applicable** — there is no heritable component. Blood-donor serosurveys have been conducted for research (Uganda 2006–07), not as a blood-safety screening programme, and I found no evidence of routine donor screening for ONNV.

---

## 11. Outcome/Prognosis

### Survival and mortality

**O'nyong'nyong fever is characteristically non-fatal.** Two independent primary statements:

- Rezza et al.: the illness is *"typically self-limiting,"* with **no fatal cases reported**, and *"Mortality associated with ONNV fever has not been reported."*
- CDC EID letter, verbatim: *"No deaths have been reported, but two miscarriages have been associated with infection"* (PMID 9126450).

**Survival rate is therefore effectively 100%, life expectancy is unaffected, and 5-/10-year survival figures are not applicable** to a self-limited acute illness. No SEER-equivalent registry exists.

**However — one important nuance that a knowledge base should record.** In the 2025 Nigerian case series, **one of seven patients died** (Case 3, a 76-year-old woman, hospital diagnosis recorded as "Unknown"); the paper states *"six of seven patients recovered without complications"* (PMID 41263682). Causal attribution to ONNV is **not established** — this was a TAC detection in a complex elderly patient, and the authors themselves caution that coinfection results *"reflect detection events rather than confirmed concurrent infections."* It should not be read as establishing ONNV mortality, but it does mean the flat statement "no deaths ever" now requires a footnote.

**The two miscarriages** associated with infection in 1996 are the only reported adverse pregnancy outcomes and, like the above, are associations rather than demonstrated causal effects.

### Morbidity and function

- **Acute morbidity is substantial despite the benign mortality**: patients were immobilized for a **median of 4 days**, with arthralgia lasting a median of **6 days** (PMID 28829253, PMID 10524970). In an epidemic affecting 29–41% of a rural population, this represents a large aggregate productivity loss.
- **"Crippling arthritis"** is the CDC letter's own characterization (PMID 9126450).
- **GBD:** O'nyong'nyong fever has **no separate Global Burden of Disease estimate** that I could retrieve; it is not disaggregated in GBD outputs. This is a notable gap given the Cameroon preprint's estimate of ~332,000 annual infections in one country.
- **Disability outcomes / ICF coding:** no ONNV-specific data.
- **Quality-of-life instruments:** **none applied to this disease** (see §3).

### Disease course and complications

- **Complications are few and the recovery potential is excellent** — complete recovery is the norm, without treatment.
- The main recognized sequela is **persistent joint pain in a minority of patients** (PMID 28829253), duration and frequency unquantified.
- Rare acute bleeding manifestations (gingival bleeding, epistaxis) do not progress to haemorrhagic disease.
- GloPID-R part 2 explicitly **calls for study of long-term complications** (PMID 31545982) — i.e., the chronic phase is an acknowledged unknown, not an established absence.

### Prognostic factors and biomarkers

**No validated prognostic factors or prognostic biomarkers exist for this disease.** No prognostic model, clinical calculator or FDA-listed biomarker was retrieved. Plausible but **unvalidated** candidates, by analogy with chikungunya, would be older age and persistence of arthralgia at follow-up — in Réunion CHIKV cohorts, age >35 years and arthralgia at 4 months predicted long-term arthralgia ([PMC8627389](https://pmc.ncbi.nlm.nih.gov/articles/PMC8627389)) — but **this has not been tested for ONNV and must not be presented as ONNV evidence.**

One mechanistically interesting modifier of *severity*: concurrent malaria **reduces** ONNV pathology in mice via *Plasmodium*-induced IFN-γ (PMID 35039441). Whether this translates to better human outcomes in coinfection is unknown.

---

## 12. Treatment

### The bottom line

**There is no specific antiviral therapy and no licensed vaccine.** Rezza et al., verbatim: *"There is no specific treatment."* Partidos CD et al. (PMID 22583812), verbatim: *"Currently, there is no licensed vaccine against either virus"* (ONNV or CHIKV). The US Army vector-borne disease page states there is *"no vaccine or cure"* and that illness typically resolves without treatment, with supportive care to alleviate symptoms ([ph.health.mil](https://ph.health.mil/topics/entomology/vbd/Pages/Onyong.aspx)).

### Pharmacotherapy — symptomatic only

**Important caveat: there is no ONNV-specific treatment guideline.** The management below is extrapolated from chikungunya guidance, and I flag it as such. Suggested NCIT and CHEBI terms are given for knowledge-base annotation.

- **Supportive care** — `NCIT:C15747 (Supportive Care)`: rest and fluids.
- **Analgesics / antipyretics** — `NCIT:C241 (Analgesic Agent)`. **Paracetamol/acetaminophen** — `NCIT:C198 (Acetaminophen)`, `CHEBI:46195 (paracetamol)` — is the **preferred first-line agent for fever and joint pain until dengue is excluded**, per CDC chikungunya guidance ([CDC](https://www.cdc.gov/chikungunya/hcp/treatment-prevention/index.html)).
- **NSAIDs** — `CHEBI:35475 (non-steroidal anti-inflammatory drug)`; **ibuprofen** `NCIT:C561 (Ibuprofen)`, `CHEBI:5855 (ibuprofen)`. Useful for arthralgia **after dengue is ruled out**. CDC warns that aspirin — `NCIT:C287 (Aspirin)`, `CHEBI:15365 (acetylsalicylic acid)` — and other NSAIDs **can increase haemorrhage risk in patients with dengue**. Given that ONNV itself can cause gingival bleeding and epistaxis, this caution is doubly relevant.
- **Corticosteroids** — `NCIT:C2322 (Corticosteroid)`: considered for persistent alphaviral joint pain, including topical preparations, per a 2021 rheumatology review (PMID 33847834).
- **Chloroquine** — `NCIT:C61671 (Chloroquine)`, `CHEBI:3638 (chloroquine)` — I include this term only because the template asks for drug annotations and chloroquine has been *trialled* in chikungunya; **I retrieved no evidence of chloroquine use or benefit in ONNV**, and it should not be recorded as a treatment for this disease.

Note: `NCIT` searches returned **no concept** for "Nonsteroidal Anti-Inflammatory Agent," "Antipyretic," "Fluid Replacement," "Serologic Test," "Bed Net," "Insect Repellent" or "Vector Control" under exact-match query — so for those concepts I give CHEBI terms or none, rather than inventing NCIT codes.

### Pharmacogenomics

**Not applicable / no data.** No PharmGKB entry, no CPIC guideline, and nothing in the FDA PGx biomarker table relates to ONNV treatment. Since treatment is limited to over-the-counter analgesics, pharmacogenomic considerations would be generic (e.g. CYP2C9 and NSAID metabolism) rather than disease-specific, and I retrieved no literature making that link for this disease.

### Advanced therapeutics

- **Gene therapy, cell therapy, CAR-T, RNA therapeutics (ASO/siRNA/mRNA), checkpoint inhibitors:** **all not applicable.** No programmes exist.
- **Monoclonal antibodies — the one real advanced-therapeutic lead.** Powell LA, Miller A, Fox JM, et al., *Cell Host Microbe* 2020;28(5):699–711.e7 (**PMID 32783883**): human mAbs that **compete with Mxra8 binding** protected against multiple arthritogenic alphaviruses in mice. *(ONNV is not named in the abstract, so ONNV protection is not established — flagged.)* Zhang 2018 (PMID 29769725) showed that **Mxra8-Fc and anti-Mxra8 antibodies reduced CHIKV and ONNV infection and foot swelling in mice** — this one **does** name ONNV and is the strongest preclinical targeted-therapy result for the disease. All mouse-stage.
- **Host-directed small molecules — in vitro only.** Sandenon Seteyen AL, Guiraud P, Gasque P, et al., *Pharmaceuticals (Basel)* 2023;16(8):1125 (**PMID 37631040**): **berberine, matrine and tabersonine** inhibited viral replication and regulated type-I interferon signalling in ONNV-infected fibroblasts, with berberine and tabersonine most promising. Septembre-Malaterre A, Bedoui Y, Giry C, et al., *Sci Rep* 2021;11(1):6369 (**PMID 33737658**): **quercetin** reduced ONNV viral RNA and CCL-2 and IL-1β expression in human synovial fibroblasts. Dobi A et al., *Cells* 2021;10(6) (**PMID 34201243**) tested **irinotecan** in human synovial fibroblasts. **All of these are cell-culture findings with no animal or human efficacy data — they are leads, not treatments.**

### Surgical and interventional

**None. Not applicable.** No surgical indication exists for this self-limited illness.

### Supportive and rehabilitative

- Symptom management as above; `NCIT:C15747 (Supportive Care)`.
- **Physical therapy** — `NCIT:C15302 (Physical Therapy)` — is suggested for persistent alphaviral joint pain by analogy with chikungunya (PMID 33847834). No ONNV-specific rehabilitation evidence exists. Occupational and speech therapy are not relevant.

### Experimental treatments and clinical trials

**I found no interventional clinical trial for O'nyong'nyong fever, and no NCT identifier.** Every therapeutic candidate above is at cell-culture or mouse stage. The only human-relevant clinical trial data touching ONNV are **chikungunya vaccine trials** measuring cross-neutralization of ONNV (PMID 31828322).

### Treatment outcomes

- **Response rates:** not applicable — no specific treatment to respond to. Spontaneous recovery is near-universal.
- **Side effects and adverse events:** the relevant risks are those of the symptomatic agents, chiefly **NSAID/aspirin-associated bleeding risk when dengue coinfection is possible** (CDC). No FAERS signal specific to this disease.

### Treatment strategy

The algorithm is short: **(1)** recognize acute febrile arthralgia in or after travel to endemic Africa; **(2)** exclude malaria, dengue and (in West Africa) Lassa fever — noting that malaria RDT/microscopy may be falsely positive (PMID 41263682); **(3)** give paracetamol first-line, adding NSAIDs once dengue is excluded; **(4)** rest, fluids, reassurance that the illness is self-limited; **(5)** for persistent arthralgia, consider NSAIDs, corticosteroids and physical therapy on chikungunya-analogous grounds. **No combination therapy and no genotype-guided or personalized-medicine approach exists.**

---

## 13. Prevention

### Primary prevention

Prevention is **entirely vector-avoidance based**, and benefits from a convenient alignment with malaria control:

- **Insecticide-treated bed nets.** Because the vectors are *"night-feeding anopheline mosquitoes,"* bed nets are mechanistically well matched to the exposure window. Rezza et al. note anti-malaria measures such as bed nets and personal protection against bites may reduce risk. **This is the single most important preventive measure.**
- **Personal protection against bites**, including repellents — `CHEBI:7071 (N,N-diethyl-m-toluamide)` (DEET) — and **permethrin**-treated materials, `CHEBI:34911 (permethrin)`. *(These specific agents are standard arboviral prevention; I retrieved no ONNV-specific efficacy study for either, and flag that.)*
- **Indoor residual spraying and larval source management** targeting *Anopheles* breeding in larger bodies of clear permanent water.
- **Important strategic point:** malaria vector control and ONNV prevention are the same intervention. Conversely, this means ONNV burden may be **inadvertently modified by malaria programmes** without anyone measuring the effect — a plausible explanation for long inter-epidemic intervals that I did not find tested in the literature.

### Immunization

**No licensed ONNV vaccine exists** (PMID 22583812, verbatim: *"Currently, there is no licensed vaccine against either virus"*). The vaccine story is one of **cross-protection from chikungunya vaccines**, which is scientifically encouraging and now supported by several independent lines:

| Candidate | Finding | Source |
|---|---|---|
| **CHIKV/IRES** (live attenuated) | A single dose elicited strong cross-neutralizing antibodies and **protected A129 mice against ONNV challenge** | Partidos CD et al., *Vaccine* 2012;30(31), **PMID 22583812** |
| **HydroVax-CHIKV** (hydrogen peroxide-inactivated) | An optimized **two-dose regimen protected mice from lethal ONNV0804 challenge** and reduced arthritogenic disease | Weber WC et al., *PLoS Negl Trop Dis* 2025;19(3):e0012938, **PMID 40096126** |
| **FHL1-binding-deficient CHIKV mutant** | Protected mice against both CHIKV and ONNV challenge — "with implications for alphavirus vaccine design" | Ng WH et al., *Nat Commun* 2023;14(1):6605, **PMID 37884534** |
| **GETV-3ΔS2-CM1** (attenuated Getah virus) | A single dose protected mice against ONNV and other arthritogenic alphaviruses | Jiang Z et al., *PLoS Pathog* 2024;20(11):e1012700, **PMID 39556619** |
| **Licensed/clinical CHIKV vaccines** | In humans, *"Chikungunya virus and o'nyong-nyong virus (ONNV) were both neutralized to a similar extent"* | Henss L et al., *J Infect Dis* 2020, **PMID 31828322** |

Rezza et al. note that CHIKV candidates in clinical trials **might protect against ONNV**. `NCIT:C15346 (Vaccination)`. **No ONNV-specific vaccine has entered clinical trials**, and the Cameroon burden preprint explicitly calls for ONNV vaccine investment (PMID 42428059).

### Secondary prevention

**No screening programme and no early-detection strategy exists**, and given a self-limited illness with no disease-modifying treatment, secondary prevention has limited rationale. The practical equivalent is **improved diagnostic recognition** — the consistent recommendation across GloPID-R part I (PMID 30905821), Nyamwaya 2026 (PMID 43171400) and Erameh 2025 (PMID 41263682) is **expanded arboviral surveillance and better discriminating diagnostics**, so that ONNV is distinguished from malaria, CHIKV and Lassa rather than detected earlier.

### Tertiary prevention

Prevention of complications is limited to **symptom management and avoidance of NSAID-related bleeding risk where dengue cannot be excluded**, plus physical therapy for persistent arthralgia (by chikungunya analogy). No protocol exists.

### Genetic screening and counselling — NOT APPLICABLE

Carrier screening, preimplantation genetic diagnosis, prenatal testing, cascade screening and genetic counselling **have no role**. There is nothing heritable to counsel about. A knowledge base should record these fields as not applicable rather than empty. *(The two reported miscarriages associated with infection (PMID 9126450) would fall under obstetric counselling about vector avoidance in pregnancy, not genetic counselling — and the association is unconfirmed.)*

### Behavioural interventions and public health

- **Behavioural:** consistent night-time bed-net use; protective clothing and repellent during evening and night-time outdoor activity. No formal behavioural-intervention trial exists for this disease.
- **Public health:** vector control, health education, and **entomological surveillance** — explicitly called for by GloPID-R part 2 (PMID 31545982) and part 5 (PMID 31812638), which identify the uncharacterized enzootic cycle as a key knowledge gap.
- **Environmental:** larval habitat management around lakes and swamps, consistent with the lake/swamp clustering of the 1996–97 epidemic (PMID 10515801).

### Prophylaxis

**No pre- or post-exposure prophylaxis exists.** No prophylactic medication or procedure is available or under investigation for ONNV.

---

## 14. Other Species / Natural Disease

### Taxonomy

- **Virus:** `NCBITaxon:2169701 (Onyong-nyong virus)`; species `NCBITaxon:3426312 (Alphavirus onyong)`; strains `NCBITaxon:11028 (O'nyong-nyong virus strain Gulu)` and `NCBITaxon:374989 (O'nyong-nyong virus strain SG650)`.
- **Natural host:** `NCBITaxon:9606 (Homo sapiens)` — humans appear to be the **amplifying host** (PMID 31812638).
- **Vectors:** `NCBITaxon:7165 (Anopheles gambiae)`, `NCBITaxon:62324 (Anopheles funestus)`; also *Mansonia uniformis* (PMID 10432073) — **no NCBITaxon ID retrieved for *M. uniformis***, so I do not supply one.

*(Note: the NCBITaxon IDs above were obtained via the OLS4 NCBITaxon mirror, because NCBI's own taxonomy browser served reCAPTCHA pages on every attempt. OLS4 mirrors NCBI but is not NCBI; a curator wanting NCBI as the primary source should re-verify. The template's implied taxid 59301 could not be checked.)*

### Natural disease in other species

**No naturally occurring clinical O'nyong-nyong disease has been described in any non-human species.** This is an important and somewhat unusual feature of the disease:

- **No OMIA entry was confirmed.** My agent reached the OMIA search page but could not execute a search (OMIA's exhaustive search was disabled as of 4 Nov 2026, and the agent's instructions barred constructing query URLs). **I therefore cannot state that no OMIA entry exists** — this is an unresolved check, not a verified negative.
- **No breed predisposition, and no VBO identifiers** — not applicable, since no natural animal disease is recognized.
- **Wildlife serology:** antibodies have been detected in wildlife in the **DRC and Gabon** (PMID 28829253), indicating exposure, but **no associated illness** has been reported and **no reservoir species has been identified**. Rezza et al.: the enzootic cycle and reservoir hosts *"remain unknown."*
- **Veterinary relevance: essentially none.** ONNV is not a recognized veterinary pathogen. This contrasts sharply with related alphaviruses (e.g. Getah virus in horses and pigs, the eastern/western/Venezuelan equine encephalitis viruses).

### Orthologous genes

Since there is no human causal gene, **orthology is relevant only for host factors.** The functionally characterized orthologues are mouse *Mxra8* (PMID 29769725, PMID 31484075), mouse *Fhl1* (PMID 37884534), mouse *Ubxn3b* (PMID 36377866), mouse *Cxcl10* (PMID 33147869), and mouse *Ifnar1*/*Stat1* (PMID 23568285), plus **Rin in *Anopheles***, the nsP3-binding partner (PMID 42447179). **I did not retrieve NCBI Gene IDs for any of these** — that lookup was part of the sub-agent task stopped by the classifier — and I do not supply them from memory.

### Comparative biology

- **Comparative pathology:** the **rhesus macaque** reproduces human disease closely (§15), whereas **immunocompetent mice** show footpad swelling and myositis rather than the human rash-and-lymphadenopathy picture. A historically odd finding worth recording: Walker GM, Woodall JP, Haddow AJ, Williams MC, *Trans R Soc Trop Med Hyg* 1962;56:496–503 (**PMID 13998488**), "Alopecia in mice experimentally infected with o'nyong-nyong virus" — a murine phenotype with **no human counterpart.**
- **Evolutionary conservation of mechanism:** MXRA8 dependence is shared across the arthritogenic alphaviruses (CHIKV, RRV, MAYV, ONNV; PMID 29769725), whereas the encephalitic alphaviruses use **LDLRAD3** instead (Ma H et al., *Nature* 2020;588, **PMID 33208938**; Basore K et al., *Nature* 2021;598, **PMID 34646020**, which notes *"VEEV engages LDLRAD3 in a manner that is similar to the way that arthritogenic alphaviruses bind"*). **No ONNV–LDLRAD3 interaction has been reported** — I searched specifically and found none. This receptor split is a clean mechanistic marker of the arthritogenic vs encephalitic divide.
- **Vector-side conservation:** ONNV's anopheline competence is **not conserved** across alphaviruses — it is unique to ONNV and maps to nsP3 (PMID 23359824).

### Transmission

- **Zoonotic potential:** **No confirmed zoonotic cycle.** Humans are the known amplifying host; an enzootic cycle is suspected but uncharacterized (PMID 31812638). There is no documented animal-to-human transmission event.
- **Cross-species susceptibility:** experimental only — rhesus macaques `NCBITaxon:9544 (Macaca mulatta)` and mice `NCBITaxon:10090 (Mus musculus)` are susceptible under laboratory inoculation. Notably, the macaque preprint records that a **1967 study by Binn et al. "failed to induce viremia in two animals"** with ONNV in rhesus macaques, which is why the modern model's success matters.
- **Human-to-human via vector:** yes — epidemic transmission occurs human–anopheline–human (PMID 28829253). **No direct human-to-human transmission.**

---

## 15. Model Organisms

### Mouse models

Note first: **MGI lists zero mouse models for DOID:0050516** (Models (0), Genes (0), MGI 6.29, database update 15 Dec 2026). That reflects MGI's curation scope for infectious disease, **not** an absence of mouse work — the primary literature is substantial.

| Model | Type | Key findings | Source |
|---|---|---|---|
| **C57BL/6 / C57BL/6J** | Inbred, immunocompetent | The workhorse immunocompetent model. Reproduces **arthralgia and viremia profiles** seen in patients; **CD4+ T cells drive joint pathology**; used with longitudinal [¹⁸F]FB-IL-2 PET imaging | Chan YH et al., *Front Immunol* 2020;11:894, **PMID 32477364** |
| **A129** (*Ifnar1−/−*) | Knockout, type I IFN receptor-deficient | Susceptible to **lethal** disease. Innate responses control initial infection; adaptive immunity *"relatively unimportant"* acutely. Used for the CHIKV/IRES cross-protection study | Seymour RL et al., *Am J Trop Med Hyg* 2013;88(6):1170–9, **PMID 23568285**; Partidos 2012, **PMID 22583812** |
| **STAT1 KO** | Knockout | Susceptible to lethal disease; *"Strain SG650 was more virulent in the STAT1 KO and A129 than MP30"* | **PMID 23568285** |
| **AG129** (IFN-α/β and γ receptor-deficient) | Double knockout | Used for the **virulent challenge model**: ONNV0804 showed a **>800-fold increase in virulence** vs highly passaged ONNV-UgMP30, with greater footpad swelling, tissue spread and viral loads | Weber WC et al., *PLoS Negl Trop Dis* 2025;19(3):e0012938, **PMID 40096126** |
| **IFNAR-deficient** | Knockout | Comparative lethality of MAYV, ONNV, RRV and Una virus; **complete lethality was not reached at any dose tested** | Gardner CL et al., *Pathogens* 2026;15(11):1133, **PMID 43093038** |
| **Mxra8 mutant** | Knock-in/knockout alleles | Reduced musculoskeletal infection with CHIKV, MAYV, RRV or ONNV | Zhang R et al., *Cell Rep* 2019;28(10):2647–2658.e5, **PMID 31484075** |
| ***Fhl1* KO** | Knockout | *"displayed reduced arthritis and myositis, fewer immune infiltrates, and reduced proinflammatory cytokine/chemokine outputs"* | Ng WH et al., *Nat Commun* 2023;14(1):6605, **PMID 37884534** |
| ***Ubxn3b*-deficient** | Knockout | Higher viral loads and greater foot swelling with CHIKV and ONNV | Geng T et al., *mBio* 2022;13(6):e0268722, **PMID 36377866** |
| ***Cxcl10*-deficient** | Knockout | Fewer footpad infiltrates, lower viral loads | Lin T et al., *Viruses* 2020;12(11):1252, **PMID 33147869** |
| **ONNV + *Plasmodium* coinfection** | Induced coinfection | Blood-stage malaria **suppresses** ONNV pathology, dependent on *Plasmodium*-induced IFN-γ | Torres-Ruesta A et al., *Life Sci Alliance* 2022;5(4):e202101272, **PMID 35039441** |
| **Historical: baby mouse passage** | Induced | Intracranial inoculation and baby-mouse passage was the original isolation method; also the 1962 **alopecia** phenotype | PMID 9126450; PMID 13998488 |

### Non-human primate model — the most faithful model available

**Jaeger HK, Denton M, Andoh TF, et al., "Infection of Rhesus Macaques with O'nyong-nyong virus UVRI-0804 recapitulates key aspects of human clinical disease," *PLoS Negl Trop Dis* 2026;20(7):e0013780 (PMID 42430456).** *(Originally bioRxiv preprint doi 10.1101/2025.11.20.689439, PMID 41394611, posted 26 Nov 2025 — now peer-reviewed and published, so cite the published version.)*

- **Design:** 6 rhesus macaques (`NCBITaxon:9544`), 3 male and 3 female, inoculated subcutaneously with an **infectious clone of the 2017 Ugandan clinical isolate ONNV-UVRI0804**.
- **Findings, verbatim from the preprint abstract:** *"All animals became viremic at 2 days post inoculation (dpi)."* And: *"Notably, rhesus macaques developed detectable viremia, rash, lymphadenopathy, joint and muscle inflammation."* Also: *"Both classical and nonclassical monocytes were activated (CD169+), peaking at 3 dpi."* The study further reports T and B cell proliferation, neutralizing antibody development, and **histological features of early-stage arthritis**.
- **PubMed summary of the published version:** *"rhesus macaque infection with ONNV (0804) clinical isolate is a promising model."*
- **Historical contrast:** the preprint notes a **1967 study by Binn et al. "failed to induce viremia in two animals"** — so this is the first successful NHP model.

### In vitro and cellular models

- **Human dermal fibroblasts** — higher ONNV replication (PMID 40096126).
- **Human synovial fibroblasts (HSF)** — the key joint-relevant system; used for quercetin (PMID 33737658) and irinotecan (PMID 34201243) studies.
- **Human Schwann cells** — MXRA8-expressing, permissive, with robust replication (PMID 36611893).
- **Vero cells** — permissive, used for titration and replication comparisons (PMID 40096126).
- **293T cells** — used for ZAP-sensitivity comparisons across Old World alphaviruses (Nguyen LP et al., *Viruses* 2023;15(3), **PMID 37112813**).
- ***Anopheles gambiae* cells** — all compared viruses replicated in *An. gambiae* cells (PMID 88212).
- **No organoid or iPSC model of ONNV infection was retrieved.** No Cellosaurus-registered ONNV-specific line.

### Genetic model types available

Knockout (*Ifnar1*, *Stat1*, *Fhl1*, *Ubxn3b*, *Cxcl10*, *Mxra8*), double knockout (AG129), and **reverse-genetics viral tools**: full-length infectious cDNA clones of ONNV, including **GFP-expressing recombinant ONNV expression vectors** used to map infection sites in *An. gambiae* (Brault AC et al., *Insect Mol Biol* 2004;13(6):625–35, **PMID 15606811**), and the chimeric ONNV/CHIKV panel (15 chimeras) that localized vector specificity to nsP3 (PMID 23359824). **No conditional or humanized mouse model specific to ONNV was retrieved.**

### Phenotype recapitulation and limitations

**Macaque (best recapitulation):** reproduces viremia kinetics, **rash**, **lymphadenopathy**, joint and muscle inflammation, and the monocyte/T/B cell response — i.e. it captures the distinctively human features, including the cervical lymphadenopathy that defines ONNV clinically. *Limitations:* n=6, cost, and no data on persistent arthralgia (the study characterizes **early-stage** arthritis only).

**Immunocompetent mice (good for arthritis mechanism):** reproduce arthralgia and viremia and allow CD4+ T-cell dissection. *Limitations:* footpad-swelling readout is not the human polyarthralgia phenotype; **rash and cervical lymphadenopathy are not modelled**; murine **alopecia** (PMID 13998488) has no human counterpart.

**IFN-deficient mice (good for virulence and vaccine challenge):** permit lethal challenge endpoints essential for protection studies. *Limitations:* lethality is **wholly artefactual** — human ONNV infection is non-fatal — so these models test immunogenicity and protection, **not pathogenesis**. Weber et al. make the related methodological point that **passage history matters enormously**: the highly passaged ONNV-UgMP30 is >800-fold less virulent than the low-passage ONNV0804 clone, meaning older literature using passaged strains may understate virulence.

**Universal limitation across all models:** **no model reproduces chronic/persistent arthralgia**, which is precisely the outcome GloPID-R flags as the key unknown (PMID 31545982).

### Resources

MGI (informatics.jax.org — note: 0 curated models for this DOID), Alliance of Genome Resources, IMSR/KOMP/IMPC for the host-factor knockout lines, ATCC/Cellosaurus for the cell lines. **No ONNV-specific model repository exists.**

---

## Summary of evidence gaps

For transparency, these are the fields where I searched and found nothing, as distinct from fields that are not applicable:

1. **ICD-11 code** — not retrieved (WHO browser unfetchable). The only unresolved identifier.
2. **ONNV genome organization, structural proteins, UniProt accessions, virion structure, and percent identity to CHIKV** — not retrieved; the sub-agent assigned to this was stopped by a safety classifier (message reproduced at the top of this report). I did not substitute memory.
3. **HGNC and NCBI Gene IDs for host factors** (MXRA8, FHL1, UBXN3B, CXCL10) — same cause.
4. **No omics data of any kind** for this disease — no transcriptomic, proteomic, metabolomic, lipidomic, epigenomic, single-cell or spatial dataset.
5. **No quality-of-life study**, no GBD disaggregation, no disability data.
6. **No human histopathology.**
7. **No prognostic model or biomarker.**
8. **No clinical trial (no NCT identifier) for any ONNV intervention.**
9. **Chronic-phase natural history unquantified** — frequency and duration of persistent arthralgia unknown; explicitly flagged by GloPID-R.
10. **Reservoir and enzootic cycle unknown.**
11. **OMIA check unresolved** (site search disabled) — I cannot assert that no animal-disease entry exists.
12. **Travel-associated case reports not enumerated** (PubMed cookie wall blocked the search).

Two methodological warnings for whoever curates this entry: **(a)** any ONNV seroprevalence figure not confirmed by reciprocal PRNT should be recorded as "alphavirus exposure," not ONNV — the Senegal data show 38.5% by ELISA collapsing to 9.8% by neutralization; and **(b)** virulence data from highly passaged strains understate the virus, by >800-fold in the one head-to-head comparison available.

---

**Sources:**

[O'nyong-nyong fever: a neglected mosquito-borne viral disease (PMID 28829253)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5694854/) · [Emergence of Epidemic O'nyong-nyong Fever in Southwestern Uganda (PMID 9126450)](https://wwwnc.cdc.gov/eid/article/3/1/97-0112_article) · [O'nyong'nyong Virus Infections in Nigeria: A Case Series (PMID 41263682)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12631775/) · [High Rates of O'Nyong Nyong and Chikungunya Virus Transmission in Coastal Kenya](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4319898/) · [Seroprevalence of chikungunya and o'nyong-nyong viruses in Senegal](https://medrxiv.org/content/10.1101/2024.09.06.24313176.full.pdf) · [The national burden from O'nyong'nyong and chikungunya viruses in Cameroon (preprint)](https://sciety.org/articles/activity/10.64898/2026.06.24.26356335) · [Uganda blood donor arbovirus serosurvey](https://pmc.ncbi.nlm.nih.gov/articles/PMC6411207) · [Seroprevalence and distribution of arboviral infections among rural Kenyan adults](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3161961/) · [MONDO:0000342 (OLS4)](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0000342) · [DOID:0050516 (Disease Ontology)](https://disease-ontology.org/term/DOID:0050516) · [MGI disease page DOID:0050516](https://www.informatics.jax.org/disease/DOID:0050516) · [MeSH: Alphavirus Infections (D018354)](https://www.ncbi.nlm.nih.gov/mesh/?term=O%27nyong-nyong+fever) · [ICD-10-CM A92.1 (AAPC)](https://www.aapc.com/codes/icd-10-codes/A92.1) · [ICD-10 A92.1 (gesund.bund.de)](https://gesund.bund.de/en/icd-code-search/a92-1) · [SNOMED CT 85579005](https://art-decor.org/terminology/snomed/viewConcept/85579005) · [Rhesus macaque ONNV model (preprint)](https://www.biorxiv.org/content/10.1101/2025.11.20.689439.full.pdf) · [US Army vector-borne disease page: O'nyong-nyong](https://ph.health.mil/topics/entomology/vbd/Pages/Onyong.aspx) · [CDC: Treatment and Prevention of Chikungunya Virus Disease](https://www.cdc.gov/chikungunya/hcp/treatment-prevention/index.html) · [Persistent chikungunya arthralgia: pooled analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC9756924) · [Chikungunya long-term arthralgia and QoL](https://pmc.ncbi.nlm.nih.gov/articles/PMC8627389) · [Impact of Chikungunya Virus Infection on Health Status and Quality of Life](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2771894/) · [Persistent Joint Pain Following Arthropod Virus Infections (PMID 33847834)](https://link.springer.com/content/pdf/10.1007/s11926-021-00987-y.pdf)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 103 |
| Resolved | 103 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 103 |
| On topic | 83 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:9126450`: "eye pain and reddening with no discharge"
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 114 |
| Resolved | 104 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 10 |
| Terms whose name was checked | 74 |
| Terms named correctly | 69 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0000342` (10 mentions) - the report calls it "O'nyong'nyong fever", "MONDO", "OLS4"; MONDO calls it **O'nyong'nyong fever**
- `NCBITaxon:3426312` (7 mentions) - the report calls it "NCBI Taxonomy (species, current)", "Alphavirus onyong"; NCBITaxon calls it **Alphavirus onyong**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:2169701` (9 mentions) - the report calls it "Onyong-nyong virus", "NCBI Taxonomy (virus)"; NCBITaxon calls it **Onyong-nyong virus**
- `NCBITaxon:11028` (4 mentions) - the report calls it "NCBI Taxonomy (strain Gulu)", "O'nyong-nyong virus strain Gulu"; NCBITaxon calls it **O'nyong-nyong virus strain Gulu**
- `NCBITaxon:374989` (4 mentions) - the report calls it "NCBI Taxonomy (strain SG650)", "O'nyong-nyong virus strain SG650"; NCBITaxon calls it **O'nyong-nyong virus strain SG650**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0000342` - called "O'nyong'nyong fever", "MONDO", "OLS4"
- `DOID:0050516` - called "O'nyong-nyong fever", "Disease Ontology"
- `NCBITaxon:2169701` - called "Onyong-nyong virus", "NCBI Taxonomy (virus)"
- `NCBITaxon:11028` - called "NCBI Taxonomy (strain Gulu)", "O'nyong-nyong virus strain Gulu"
- `NCBITaxon:374989` - called "NCBI Taxonomy (strain SG650)", "O'nyong-nyong virus strain SG650"
- `NCBITaxon:3426312` - called "NCBI Taxonomy (species, current)", "Alphavirus onyong"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0050516` (22 mentions), reported as "O'nyong-nyong fever", "Disease Ontology"
- `GARD:0027520` (1 mention)
- `ICD10CM:A92` (5 mentions)
- `MEDGEN:547234` (1 mention)
- `SCTID:85579005` (1 mention)
- `UMLS:C0276286` (1 mention)
- `DOID:0050174` (3 mentions)
- `UMLS_CUI:C0276286` (4 mentions)
- `SNOMEDCT_US_2025_09_01:85579005` (2 mentions)
- `DOID:934` (1 mention)