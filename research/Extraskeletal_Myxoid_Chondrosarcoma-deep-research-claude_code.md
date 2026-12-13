---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-08T19:27:52.716731'
end_time: '2026-12-08T19:49:50.061201'
duration_seconds: 1317.34
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Extraskeletal Myxoid Chondrosarcoma
  mondo_id: MONDO:0012825
  category: Neoplastic
  causal_genes: NR4A3
  omim_id: OMIM:612237
  synonyms: extraosseous chondrosarcoma; extraskeletal chondrosarcoma; myxoid extraosseous
    chondrosarcoma; myxoid extraskeletal chondrosarcoma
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
  web_search_requests: 15
  num_turns: 93
  total_cost_usd: 6.264776999999999
  session_id: 677d2def-0d15-4fd6-8b64-67b61a04464d
  stop_reason: end_turn
  tool_calls: 92
  retrieval_calls: 92
  assistant_text_blocks: 4
citation_count: 27
reference_validation:
  total_references: 49
  verified: 49
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 39
  quotes_valid: 10
  quotes_unsupported: 29
  unsupported_quote_references:
  - PMID:32967265
  - PMID:24746215
  - PMID:31331701
  - PMID:41055792
  - PMID:39256245
  - PMID:35144048
  - PMID:36948401
  - PMID:32856598
  - PMID:40885991
  relevance_assessed: 49
  on_topic: 29
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 52
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 42
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0012825
    reported_labels:
    - if available
    - extraskeletal myxoid chondrosarcoma
    - EBI OLS4
    ontology_label: extraskeletal myxoid chondrosarcoma
  - term_id: NCIT:C27502
    reported_labels:
    - Extraskeletal Myxoid Chondrosarcoma
    - EBI OLS4
    ontology_label: Extraskeletal Myxoid Chondrosarcoma
  not_configured: 6
  not_configured_terms:
  - OMIM:612237
  - ORPHA:209916
  - DOID:6496
  - UniProtKB:Q92570
  - MGI:1352457
  - RGD:61882
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Extraskeletal Myxoid Chondrosarcoma
- **MONDO ID:** MONDO:0012825 (if available)
- **Causal gene(s):** NR4A3
- **OMIM:** OMIM:612237
- **Synonyms:** extraosseous chondrosarcoma; extraskeletal chondrosarcoma; myxoid extraosseous chondrosarcoma; myxoid extraskeletal chondrosarcoma
- **Category:** Neoplastic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Extraskeletal Myxoid Chondrosarcoma** covering all of the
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

I'll research this systematically. Let me start by loading the web tools and searching authoritative sources.

I'll research this comprehensively, starting with core identifiers and the molecular genetics.

Let me fetch the authoritative identifier sources and the most recent comprehensive review.

# Extraskeletal Myxoid Chondrosarcoma (MONDO:0012825) — Comprehensive Disease Research Report

**Prepared:** 8 December 2026 | **Target disease:** Extraskeletal myxoid chondrosarcoma (EMC) | **Causal gene:** `NR4A3` | **OMIM:** 612237

**Interpretation note:** This report covers the NR4A3-rearranged soft-tissue sarcoma indexed as MONDO:0012825 / OMIM:612237, i.e. the entity now preferentially designated "NR4A3-rearranged myxoid sarcoma." It is *not* conventional skeletal chondrosarcoma (IDH1/IDH2, COL2A1), not mesenchymal chondrosarcoma (HEY1::NCOA2), and not myxoid liposarcoma (FUS/EWSR1::DDIT3) — all of which carry similar names but different causal genes.

**Retrieval limitations encountered:** The OMIM full entry page (omim.org/entry/612237) returned HTTP 403 and PathologyOutlines returned HTTP 429 in this session; identifiers and definitions below are therefore sourced from MONDO (EBI OLS4), Orphanet/Orphadata, HGNC, NCBI Gene, KEGG DISEASE and the primary literature, which I did retrieve. Where a claim rests only on a search-engine summary of a page I could not open directly, I say so explicitly.

---

## 1. Disease Information

### Overview

EMC is an ultra-rare malignant mesenchymal neoplasm **of uncertain differentiation**, driven in essentially all cases by a somatic rearrangement of the **`NR4A3`** gene (HGNC:7982, "nuclear receptor subfamily 4 group A member 3", locus 9q31.1), most often fused to `EWSR1`. MONDO defines it as "a rare malignant soft tissue neoplasm of uncertain differentiation, characterized by the presence of chondroblast-like cells in a myxoid stroma and a multinodular growth pattern" ([MONDO:0012825 via EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012825)).

Despite the name, the tumour shows **little or no true cartilaginous differentiation**; well-formed hyaline cartilage is "virtually never seen" (Stacchiotti et al., *Cancers* 2020;12(9):2703, PMID 32967265). Reflecting this, the WHO 2020 classification of soft tissue and bone tumours places EMC among **tumours of uncertain differentiation** and introduced the alternative designation **"NR4A3-rearranged myxoid sarcoma"** (PMID 32967265).

Clinically EMC is an **indolent-but-relentless** sarcoma: prolonged overall survival coexists with high rates of local recurrence and late distant metastasis, chiefly to lung.

### Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0012825 (extraskeletal myxoid chondrosarcoma) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012825) |
| OMIM | 612237 (CHONDROSARCOMA, EXTRASKELETAL MYXOID) | MONDO xref; Orphadata xref (exact) |
| Orphanet | ORPHA:209916 | [Orphadata rd-cross-referencing](https://api.orphadata.com/rd-cross-referencing/orphacodes/209916?lang=en) |
| ICD-10 | C49.9 (mapped NTBT — "narrower than target") | Orphadata |
| ICD-11 | 2B50.Y (mapped NTBT) | Orphadata |
| ICD-O-3 | 9231/3 (myxoid chondrosarcoma) | search-snippet only; **not directly verified in this session** |
| MeSH | C563195 | MONDO + Orphadata (exact) |
| UMLS | C1275278 | MONDO + Orphadata (exact) |
| MedDRA | 10073134 | Orphadata (exact) |
| NCIT | NCIT:C27502 (Extraskeletal Myxoid Chondrosarcoma) | [OLS4 NCIT](https://www.ebi.ac.uk/ols4/api/search?q=C27502&ontology=ncit) |
| SNOMED CT | 404079008 | MONDO xref |
| DOID | DOID:6496 | MONDO xref |
| MedGen | 220892 | MONDO xref |
| GARD | 0017105 | MONDO xref |
| OncoTree | EMCHS | MONDO xref |
| ICD-9 | 171.9 | MONDO xref |
| KEGG DISEASE | H00053 | [KEGG](https://www.genome.jp/dbget-bin/www_bget?H00053) |
| Causal gene | `NR4A3` — HGNC:7982, NCBI Gene 8013, Ensembl ENSG00000119508, UniProt Q92570, OMIM 600542 | [HGNC REST](https://rest.genenames.org/fetch/symbol/NR4A3) |

### Synonyms

From MONDO and Orphanet: *extraosseous chondrosarcoma; extraskeletal chondrosarcoma; myxoid extraosseous chondrosarcoma; myxoid extraskeletal chondrosarcoma; EMC*. Additional literature synonyms: **NR4A3-rearranged myxoid sarcoma** (WHO 2020, per PMID 32967265); historically "chordoid sarcoma." The gene has itself carried the aliases `CHN`, `TEC`, `NOR1`, `CSMF`, `MINOR` (HGNC; NCBI Gene 8013), so older papers describe the fusion as **EWS/CHN** or **EWS/TEC**.

### Information provenance

Information in this report is **aggregated disease-level** evidence: institutional pathology series (MSKCC, Mayo, Istituto Oncologico Veneto/Gustave Roussy, National Cancer Center Japan, Taiwan), national/population registries (**SEER**), a single disease-specific prospective phase 2 trial (NCT02066285), and curated ontologies/databases (MONDO, Orphanet, HPO, KEGG, Cellosaurus, MGI, Alliance of Genome Resources). **No EHR-derived individual-patient datasets** were accessed. Because EMC is ultra-rare, nearly all clinical estimates derive from retrospective cohorts of 17–171 patients or from SEER (270–791 cases).

---

## 2. Etiology

### 2.1 Disease causal factors

EMC is a **somatic, fusion-driven** neoplasm. The initiating and defining lesion is a **balanced reciprocal chromosomal translocation producing an in-frame `NR4A3` fusion gene**. This is present in essentially all bona fide cases and is considered pathognomonic; Agaram et al. state that "all tumors harbored NR4A3 rearrangements, the pathognomonic genetic hallmark of EMC" (PMID 24746215).

KEGG DISEASE H00053 summarises: EMC is "a unique, rare soft-tissue tumor with prominent myxoid morphology"; the fusion genes EWSR1-NR4A3 (t(9;22), ~75%) and TAF15-NR4A3 (t(9;17)) produce "abnormal proteins [that] disrupt gene transcription and cellular signaling, contributing to sarcoma formation."

**The etiology upstream of the translocation is unknown.** No infectious, toxic, occupational, radiation or dietary cause has been established for EMC specifically. Retrieved reviews (PMID 32967265; PMID 41055792) discuss only tumour-intrinsic prognostic factors, not exogenous causes. This is an **absence of evidence** statement rather than evidence of absence — EMC's rarity makes case-control epidemiology essentially infeasible.

### 2.2 Risk factors

**Genetic risk factors.** No germline predisposition gene, susceptibility locus, modifier gene, or GWAS signal for EMC was retrieved in this session. The `NR4A3` rearrangement is **somatic**, not inherited. Consistent with this, HPO annotates OMIM:612237 with the inheritance term **HP:0001442 (Typified by somatic mosaicism)** — i.e. the causal lesion is confined to the tumour clone ([HPO/ontology.jax.org annotation for OMIM:612237](https://ontology.jax.org/api/network/annotation/OMIM:612237)). There is accordingly **no meaningful population allele frequency** for the driver in gnomAD/1000 Genomes: a somatic gene fusion is not a germline polymorphism.

Secondary somatic genetic alterations do act as **prognostic** (not predisposing) risk factors — see §4.

**Demographic risk factors (established):**
- **Sex:** consistent male predominance. Male:female ≈ **2:1** (PMID 32967265); 1.7:1 in a 59-patient two-centre European cohort (37M/22F, PMID 32612944); 5:1 in an 18-patient MSK molecular cohort (PMID 40828003); 19M/11F in a 30-patient imaging cohort (PMID 39256245).
- **Age:** adult disease, peaking in the **fifth to sixth decades**. Median age 54 years (range 24–90) (PMID 32612944); mean 52.7 ± 16.2 years (PMID 39256245); mean 61 years (PMID 40828003); median ~50 years with a reported range of 5–90 years (PMID 41055792). Paediatric EMC exists but is exceptional (see §9).
- **Family history:** no familial clustering reported in retrieved literature.

**Environmental risk factors.** None identified for EMC in any retrieved source. Unlike angiosarcoma or undifferentiated pleomorphic sarcoma, EMC has **no documented association with prior therapeutic irradiation**, chemical exposure, or lymphoedema in the sources retrieved.

### 2.3 Protective factors

**No genetic or environmental protective factors have been reported for EMC.** No chemoprevention, dietary, or lifestyle factor was identified in any retrieved source. This section is **not applicable / no data** for this disease.

### 2.4 Gene–environment interactions

**No data retrieved.** CTD/PheGenI-type gene–environment interaction evidence for `NR4A3` in EMC was not found. The only "interaction" with clinical relevance is **genotype–treatment interaction** (a gene–intervention rather than gene–environment effect): responses to antiangiogenic tyrosine kinase inhibitors segregate by fusion partner. All pazopanib RECIST responders carried `EWSR1::NR4A3`; "TAF15-NR4A3 cases showed poor response" (PMID 31331701; PMID 32967265). With sunitinib, "all patients who responded showed the EWSR1-NR4A3 fusion gene whilst no activity was observed in the two TAF15-NR4A3-positive patients" (PMID 32967265).

---

## 3. Phenotypes

### 3.1 Formal ontology annotations (sparse)

HPO currently annotates OMIM:612237 with only **two** terms ([ontology.jax.org](https://ontology.jax.org/api/network/annotation/OMIM:612237)):

| HPO term | Category | Frequency annotated |
|---|---|---|
| **HP:0006765 (Chondrosarcoma)** | Neoplasm | not specified |
| **HP:0001442 (Typified by somatic mosaicism)** | Inheritance | not specified |

This is a **major gap in the HPO annotation** for this disease. The clinical phenotypes below are drawn from the primary literature; suggested HPO terms are given where a verified term exists.

### 3.2 Clinical phenotypes from the literature

**Primary presenting sign — deep soft-tissue mass (near-universal, ~100%)**
- *Type:* physical manifestation / clinical sign.
- *Description:* "an enlarged, deep-seated soft tissue mass, accompanied by pain and tenderness" (PMID 32967265); "slow-growing, deep-seated soft tissue mass, which may be accompanied by pain and tenderness" (PMID 41055792, quoting Stacchiotti 2020).
- *Frequency:* essentially all cases. 82% of tumours are **deep to fascia** on MRI (PMID 41074947).
- *Onset/severity/progression:* adult-onset; insidious, slowly progressive over months to years; moderate severity at presentation.
- *Suggested HPO:* **HP:0031459 (Soft tissue neoplasm)**; **HP:0030448 (Soft tissue sarcoma)**; **HP:0100242 (Sarcoma)**.
- *QoL impact:* a large deep extremity mass impairs ambulation and limb function; periarticular lesions "can cause functional impairment" (PMID 32967265). **No EQ-5D, SF-36 or PROMIS data specific to EMC were retrieved.**

**Pain and tenderness (common, frequency not precisely quantified)**
- *Type:* symptom.
- Co-reported with the mass in both major reviews (PMID 32967265; PMID 41055792). Orphanet notes the mass "can be painful."
- *Progression:* progressive with tumour growth.
- *QoL impact:* substantial; drives presentation and analgesic need. No disease-specific instrument data retrieved.

**Large tumour size**
- Mean maximal dimension **8.8 cm** across 44 MRI-characterised tumours (PMID 41074947); mean 7–9.3 cm with range 1.3–25 cm across series (PMID 41055792). **Size >10 cm** is an independent adverse prognosticator (PMID 36948401) and is disproportionately associated with the `TAF15::NR4A3` subtype (78% of TAF15 cases >10 cm, PMID 36948401).

**Restricted range of motion / functional impairment (periarticular lesions)**
- Orphanet notes lesions adjacent to joints "restrict range of motion"; PMID 32967265 reports periarticular lesions cause functional impairment. Frequency not quantified.

**Skin ulceration (uncommon)**
- Orphanet describes that the mass "may ulcerate the skin." Frequency not quantified in retrieved sources.

**Pulmonary metastasis (the dominant distant phenotype)**
- *Frequency:* 35–45% of all patients develop distant metastasis over the disease course (PMID 41055792); 40.8% in the 59-patient Italo-French cohort (PMID 32612944); 83% in an MSK molecular cohort enriched for advanced disease (PMID 40828003). **Lung accounts for 88%** of metastatic sites (PMID 32612944) and 50–90% across series (PMID 41055792).
- *Timing:* median time to metastasis **~28 months** in one synthesis (PMID 41055792) versus **5.9 years** in the Veneto/Gustave Roussy cohort (PMID 32612944) — a genuine between-cohort discrepancy reflecting referral patterns.
- *Suggested HPO:* a precise "pulmonary metastasis" HP term was **not confirmed** in my OLS query (results returned HP:6000931 *Calcified pulmonary nodule* and HP:0025400 *Nodular-random pattern on pulmonary HRCT*, neither of which is the concept needed). **I am deliberately leaving this phenotype without an HPO term rather than guessing.**
- *QoL impact:* late-stage dyspnoea and the burden of indefinite systemic therapy; notably, patients with indolent metastatic disease may be managed with watchful waiting and "drug holidays" averaging 22.8 months (PMID 32612944).

**Lymph-node metastasis (distinctive for a sarcoma)**
- Nodal metastases were detected on preoperative imaging in **4/44 patients (9%)** (PMID 41074947). Reviews note "lymph node involvements seen more often than in other soft tissue sarcoma subtypes" (PMID 32967265).

**Site-specific phenotypes (rare locations)**
- **Intracranial EMC:** a 17-year-old presented with acute headache, nausea and emesis from a 7.2 × 5.2 cm haemorrhagic right frontal mass with anterior skull-base involvement; Ki-67 80%, INI1 loss (Wang et al., *Oncol Lett* 2026;31(2):84, PMID 41476450).
- Other documented sites producing site-specific symptoms: paravertebral, retroperitoneum, nasopharynx/nasal cavity, pancreas, vulva, dura, mediastinum (PMID 41055792).

**Laboratory abnormalities.** **None specific to EMC.** No diagnostic serum/urine biomarker, enzyme assay, or circulating analyte has been established. All laboratory-level diagnostics in EMC are **tissue-based** (immunohistochemistry and molecular — see §10).

**Behavioural phenotypes.** **Not applicable** — EMC has no primary neuropsychiatric phenotype. (The intracranial case above produced symptoms by mass effect, not by a disease-intrinsic behavioural mechanism.)

---

## 4. Genetic / Molecular Information

### 4.1 Causal gene

**`NR4A3`** — HGNC:7982; approved name "nuclear receptor subfamily 4 group A member 3"; locus type "gene with protein product"; **9q31.1**; aliases `CSMF`, `CHN`, `NOR1`, `MINOR`; Ensembl ENSG00000119508; Entrez 8013; UniProt **Q92570**; OMIM **600542** ([HGNC REST](https://rest.genenames.org/fetch/symbol/NR4A3)).

NCBI Gene summarises NR4A3 as "a member of the steroid-thyroid hormone-retinoid receptor superfamily that functions as a transcriptional activator"; the protein "can efficiently bind the NGFI-B Response Element (NBRE)," and the gene "is notably associated with extraskeletal myxoid chondrosarcomas, which arise from reciprocal translocations between NR4A3 and genes on chromosomes 22, 17, or 15" ([NCBI esummary, Gene 8013](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=8013&retmode=json)).

**Fusion partner genes:** `EWSR1` (22q12.2, HGNC not separately retrieved in this session), `TAF15` (17q12; historically *RBP56*/*TAF2N*), `TCF12` (15q21), `TFG` (3q12), `FUS` (16p11.2), `HSPA8`, `LSM14A`.

### 4.2 Pathogenic variants — the fusion landscape

The causal lesion is a **somatic structural variant (balanced reciprocal translocation)**, not a point mutation. Architecture: "NR4A3 breaks in proximity to the ATG start site and translocates, with its whole coding sequence, downstream of the partner gene that … contributes with a strong promoter and part of the N-terminus" (PMID 32967265). The resulting chimera therefore contains the **N-terminal transactivation domain of the FET-family partner fused to the essentially complete NR4A3 protein** (long N-terminal domain, central zinc-finger DNA-binding domain, C-terminal ligand-binding/dimerisation domain).

**Fusion frequencies across the three largest molecularly characterised series:**

| Fusion | Translocation | Huang 2023, n=58 (PMID 36948401) | Agaram 2014, n=26 (PMID 24746215) | Lenz 2023, n=12 (PMID 36563884) | Suemitsu 2025, n=18 (PMID 40828003) |
|---|---|---|---|---|---|
| `EWSR1::NR4A3` | t(9;22)(q22;q12) | 79% | 62% (16/26) | 67% (8/12) | 78% (14/18) |
| `TAF15::NR4A3` | t(9;17)(q22;q11) | 16% | 27% (7/26) | 17% (2/12) | 11% (2/18) |
| `TCF12::NR4A3` | t(9;15)(q22;q21) | 3% | 4% (1/26) | 8% (1/12) | 6% (1/18) |
| `FUS::NR4A3` | t(9;16)(q22;p11.2) | — | — | — | 6% (1/18) |
| `NR4A3` rearranged, partner unidentified | — | — | 2 cases | 8% (1/12) | — |

Pooled estimates from the 2020 and 2025 reviews: `EWSR1::NR4A3` **>70–90%**, `TAF15::NR4A3` **~15–27%**, with `TCF12`, `TFG`, `FUS`, `HSPA8` each **<3–5%** (PMID 32967265; PMID 41055792).

**Historical discovery papers (retrieved):**
- Labelle Y et al., *Hum Mol Genet* 1995, **PMID 8634690** — "Oncogenic conversion of a novel orphan nuclear receptor by chromosome translocation"; identified the EWS-TEC fusion from t(9;22), with TEC containing "a DNA-binding domain characteristic of nuclear receptors."
- Brody RI, Ueda T, Hamelin A et al., *Am J Pathol* 1997;150(3):1049-1058, **PMID 9060841** — EWS/CHN fusion "present in 6 of 8 extraskeletal myxoid CSs and … not detected in any of the remaining cases" of 46 chondrosarcomas tested; two EMCs lacked the fusion, establishing early evidence of genetic heterogeneity.
- Panagopoulos I, Mencinger M, Dietrich CU et al., *Oncogene* 1999;18(52):7594-7598, **PMID 10602519** — identified **RBP56/CHN** (i.e. `TAF15::NR4A3`) in t(9;17)(q22;q11), concluding "the N-terminal parts of EWS and RBP56 have similar oncogenic potential making them pathogenetically equivalent."

**Newest partner (2023):** Ngo C, Verret B, Vibert J et al., *Genes Chromosomes Cancer* 2023;62(1):52-56, **PMID 35932215** — a novel **`LSM14A::NR4A3`** transcript identified by whole-transcriptome RNA-seq in a 34-year-old man with calf EMC and slowly progressive metastatic disease, "expanding the molecular spectrum of EMC."

**Variant classification.** ACMG/AMP germline criteria do **not** apply. Under somatic variant frameworks these fusions are **Tier I / Level A diagnostic biomarkers** (disease-defining). **Population allele frequency: not applicable** (somatic structural variant; absent from gnomAD/1000 Genomes as a germline allele).

**Functional consequence: gain of function (neomorphic transcriptional activation).** The EWS/NR4A3 chimera is a highly potent transcriptional activator, reported as **~270-fold more active than native NR4A3** at NBRE-containing promoters (figure cited consistently in secondary literature retrieved via web search; the primary measurement is attributed to the early EWS/CHN transactivation work and I was unable to open that primary paper directly in this session — treat the exact fold-value as **secondary-source**).

### 4.3 Secondary genetic alterations (prognostically important; 2025 landmark)

Suemitsu Y, Chang HY, Saoud C et al., "Secondary Genetic Alterations in Extraskeletal Myxoid Chondrosarcoma," *Genes Chromosomes Cancer* 2025;64(8):e70076, **PMID 40828003** — the first systematic genomic landscape study (MSK-IMPACT, 341–505 gene matched tumour-normal panel; 18 patients/20 samples):

> "All cases showed a low tumor mutation burden (TMB) (0-2, mean 0.83). Two-thirds of cases had concurrent SGAs, while the remaining showed only the driver NR4A3 fusion (0-8, mean 1.67 mut/case). Among the detected SGAs, only TP53 alterations were recurrent, seen in 2 cases with EWSR1::NR4A3 and TAF15::NR4A3 fusions, respectively. Other non-recurrent alterations involved CDKN1B, TERT, and MET genes, among others. Non-EWSR1 fusion variant tumors showed a tendency for a higher number of SGAs compared to EWSR1-rearranged tumors (mean 2.75 versus 1.36 mut/case). Patients with ≥ 1 SGA showed lower disease-free survival (DFS) (p = 0.022) and poor overall survival (OS) (p = 0.014)."

This complements Davis EJ, Wu YM, Robinson D et al., *Oncotarget* 2017;8(13):21770-21777, **PMID 28423517**: "The previously reported EWSR1-NR4A3 translocation was identified in all patient tumors; however, other recurring genomic abnormalities were not detected… the mutational profile of metastatic EMC is limited beyond the pathognomonic translocation." That study also found "RET expression was significantly greater in patients with EMC relative to other types of sarcomas except for liposarcoma (p<0.0002)" and folate-receptor overexpression in 2/6 patients.

### 4.4 Modifier genes

No classical germline modifier genes are known. The functional equivalent in EMC is the **fusion partner itself**, which modifies histology, aggressiveness and drug response (§6). Secondary alterations (notably `TP53`) modify survival (PMID 40828003). Exploratory transcriptional modifiers of outcome — `PXN`, `TYMS`, `H1FX` — are reported in Chaiboonchoe et al. 2026 (PMID 42465974) but the authors explicitly caution these are "exploratory" with "model overfitting."

### 4.5 Epigenetic information

EMC has a **distinctive, classifiable DNA methylation profile**. Bangerter JL et al. (*Hum Cell* 2023;36(1):446-455, **PMID 36316541**) molecularly characterised two patient-derived EMC models "using DNA sequencing and methylation profiling," finding that "both cell models represent their native tumor tissue as confirmed by histomorphology and their molecular profiles." Sarcoma DNA methylation classifiers are now being assessed for diagnostic use in surgical pathology generally (Miettinen M, Abdullaev Z, Turakulov R et al., *Am J Surg Pathol* 2024;48(1):112-122, **PMID 37921028**).

Mechanistically relevant epigenetic observations: the fusion-driven transcriptional programme implies chromatin recruitment, and NR4A3 is annotated with **GO:0035035 (histone acetyltransferase binding)** ([QuickGO, UniProtKB:Q92570](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB:Q92570)). Consistent with epigenetic dependency, high-throughput drug screening on a patient-derived EMC line identified the HDAC inhibitors **panobinostat and romidepsin** (alongside brigatinib) among the three most potent of 221 agents tested (Iwata S et al., *Hum Cell* 2025;38(4), **PMID 40580361**). **No EMC-specific ENCODE/Roadmap/DiseaseMeth dataset was retrieved.**

### 4.6 Chromosomal abnormalities

- **Primary:** balanced reciprocal translocations listed in §4.2 — t(9;22)(q22;q12), t(9;17)(q22;q11), t(9;15)(q22;q21), t(9;16)(q22;p11.2).
- **Secondary (non-random, recurrent):** per PMID 32967265 — copy-number gains of **1q25-qter** and **8q**, **trisomy 12**, additional copies of **chromosomes 7 and 19**, losses of **6q** and **8p**. Per PMID 41055792 — recurrent gains of **1q, 7, 8, 12, 19** and **del(22)(q12-13)** in some cases.
- **INI1/SMARCB1 loss:** retained in all five rhabdoid-morphology cases tested by Agaram et al. (PMID 24746215), explicitly "excluding epithelioid sarcoma relationship." However, INI1 loss *is* documented in rare high-grade EMC — the intracranial adolescent case showed "loss of integrase interactor 1 (INI1) expression and a Ki-67 labeling index of 80%" (PMID 41476450).

---

## 5. Environmental Information

- **Environmental factors:** **None identified.** No toxicant, radiation, pollution or occupational exposure has been linked to EMC in any source retrieved (searches of the 2020 and 2025 comprehensive reviews, PMID 32967265 and PMID 41055792, surfaced only tumour-intrinsic prognostic factors).
- **Lifestyle factors:** **None identified.** No smoking, diet, alcohol, or physical-activity association retrieved.
- **Infectious agents:** **Not applicable.** No viral, bacterial, fungal or parasitic agent implicated. EMC is not a virus-associated sarcoma.

This is a genuinely **gene-fusion-autonomous** disease as currently understood: the entire retrieved mechanistic literature runs from the translocation forward, with no exogenous input.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain — from translocation to clinical disease

1. **A somatic balanced reciprocal translocation occurs in a mesenchymal precursor cell** (the cell of origin is **inferred, not demonstrated**; EMC is formally "of uncertain differentiation," PMID 32967265), **leading to** juxtaposition of a FET-family gene (`EWSR1` 22q12, `TAF15` 17q12, or `FUS` 16p11.2) or a non-FET partner (`TCF12`, `TFG`, `HSPA8`, `LSM14A`) with `NR4A3` at 9q31.1.

2. **The breakpoint falls close to the `NR4A3` ATG, placing the entire NR4A3 coding sequence downstream of the partner's strong promoter and N-terminus** (PMID 32967265), **which results in** a chimeric transcript encoding *partner transactivation domain + full-length NR4A3*. Two consequences follow simultaneously:
   - **(a) Dysregulated expression:** NR4A3 — normally an *immediate-early response gene* induced transiently by growth factors, cytokines and stress (Maxwell MA, *Nucl Recept Signal* 2006, **PMID 16604165**) — is converted into a **constitutively expressed** product driven by the partner promoter.
   - **(b) Neomorphic transactivation potency:** the FET N-terminus is a far stronger activation domain than NR4A3's own, **leading to** a chimera reported as ~270-fold more active than native NR4A3 at NBRE promoters (secondary-source figure).

3. **The chimeric protein localises to the nucleus and binds NR4A3 consensus response elements (NBRE/NurRE) in target-gene promoters via the retained zinc-finger DNA-binding domain**, **resulting in** aberrant activation of a non-physiological transcriptional programme. Direct binding was demonstrated by ChAP-qPCR for the `SEMA3C` promoter (Brenca M et al., *J Pathol* 2019;249(1):90-101, **PMID 31020999**).
   - *Relevant GO terms for this step:* **GO:0003700 (DNA-binding transcription factor activity)**, **GO:0043565 (sequence-specific DNA binding)**, **GO:0008270 (zinc ion binding)**, **GO:0045944 (positive regulation of transcription by RNA polymerase II)**, **GO:0035035 (histone acetyltransferase binding)** — all annotated to Q92570 in QuickGO.

4. **Aberrant transactivation induces a defined set of downstream effectors.** Demonstrated targets:
   - **`PPARG`** — Filion C, Motoi T, Olshen AB et al., *J Pathol* 2009;217(1):83-93, **PMID 18855877**: "Bioinformatic analysis identified a DNA response element for EWSR1/NR4A3 in the PPARG promoter, and band-shift experiments and transient transfections indicate that EWSR1/NR4A3 can activate transcription through this element." `NDRG2` is co-overexpressed.
   - **Class 3 vs class 4–6 semaphorins** — PMID 31020999 (see branch point, step 6).
   - **`SGK1`** (serum/glucocorticoid regulated kinase 1) — reported as a fusion target (PMID 32967265).
   - **Angiogenic receptor-ligand axis:** "canonical pazopanib targets FMS-like tyrosine kinase 1 (FLT1/VEGFR1), kinase insert domain receptor (KDR/VEGFR2), FLT4/VEGFR3, and cognate ligands (VEGFA and VEGFC), as well as components of the Notch pathway" are upregulated in responder tumours (PMID 32967265).
   - **`RET`** — significantly overexpressed relative to other sarcomas (PMID 28423517). Clinical significance **unproven**.

5. **This transcriptional programme sustains proliferation and survival of the neoplastic clone while the genome remains otherwise quiet.** EMC has "a very low mutation burden with no recurrent gene mutation pattern" (PMID 32967265), quantified as TMB 0–2 (mean 0.83) with only `TP53` recurrent among secondary hits (PMID 40828003) — **leading to** a tumour whose biology is essentially entirely fusion-dictated, which is *why* the fusion partner identity (step 6) dominates phenotype.

6. **BRANCH POINT — the identity of the N-terminal partner determines an "axon guidance switch" that bifurcates the disease into indolent and aggressive courses** (PMID 31020999):
   - **Branch A — `EWSR1::NR4A3`:** the chimera "efficiently binds NR4A3 consensus sites in the *SEMA3C* promoter," **leading to** higher expression of **growth-inhibitory class 3 semaphorins**, **resulting in** lower colony-forming capacity in soft agar, lower-grade myxoid histology, and the more indolent clinical course.
   - **Branch B — `TAF15::NR4A3`:** the chimera shows **impaired DNA-binding competence** at the same site despite comparable RNA levels, **leading to** preferential expression of **pro-tumorigenic class 4–6 semaphorins**, **resulting in** significantly more and larger soft-agar colonies, rhabdoid/epithelioid high-grade morphology, larger tumours, and worse survival.
   - Functional annotation ranked **"axon guidance"** and **"neurogenesis"** as the top discriminating categories, alongside **Semaphorin-Plexin** and **ephrin receptor signalling**.
   - *GO terms:* **GO:0007411 (axon guidance)**, **GO:0071526 (semaphorin-plexin signaling pathway)**.
   - Branch B additionally tends toward **more secondary genetic alterations** (mean 2.75 vs 1.36 mut/case, PMID 40828003) — an **inferred** amplifying loop, since causality between fusion type and SGA accumulation has not been demonstrated.

7. **Neoplastic cells secrete an abundant myxoid (proteoglycan/hyaluronan-rich) extracellular matrix and grow in a multinodular pattern partitioned by fibrous septa**, **resulting in** the defining histology — "cords, clusters and trabeculae of polygonal to oval neoplastic cells arranged within a rich myxoid matrix" (PMID 41055792) — and directly **producing the imaging phenotype**: markedly T2-hyperintense, multilobulated, septated masses "a consequence of the high water content within the myxoid matrix" (imaging literature; PMID 39256245 confirms T2 hyperintensity in 14/14 cases and chondroid matrix appearance in 12/14).

8. **The mass expands within deep soft tissue, usually encased by a pseudocapsule** (Orphanet), **leading to** the clinical presentation of a slowly enlarging, painful deep mass with restricted joint motion and occasional skin ulceration.

9. **The pseudocapsule promotes marginal rather than truly wide excision, and tumour satellites beyond it survive**, **leading to** high local recurrence when margins are positive: 7.6% after R0 versus 41.6% after R1 (PMID 32612944); "an R1 or R2 surgical margin was a risk factor for unfavorable local recurrence" (Masunaga T et al., *J Orthop Surg Res* 2025;20(1):805, **PMID 40885991**).

10. **Haematogenous dissemination occurs late, preferentially to lung**, **resulting in** metastases in 35–45% of patients at a median of ~2.3–5.9 years, with lung involved in 88% (PMID 32612944; PMID 41055792). Lymphatic spread is unusually frequent for a sarcoma (9% nodal on presentation imaging, PMID 41074947) — the mechanism is **not established**.

11. **Over time the disease undergoes grade progression**: "EMC, although indolent, tends to become more aggressive throughout its natural history" (PMID 32967265), **resulting in** eventual disease-specific mortality despite initial long survival.

### 6.2 Mechanism detail by category

**Molecular pathways.** Nuclear receptor/NBRE-dependent transcription (primary); **semaphorin–plexin and ephrin receptor signalling** (PMID 31020999); **VEGF/VEGFR (FLT1, KDR, FLT4) and Notch** (PMID 32967265); **PPARG** nuclear-receptor signalling (PMID 18855877); **SGK1**; WNT and MYC pathways flagged as future targets (PMID 32967265). Note: a dedicated KEGG/Reactome EMC pathway map does not exist — KEGG H00053 lists **no pathway** for this disease.

**Cellular processes.** Deregulated proliferation and anchorage-independent growth (soft-agar colony formation assays, PMID 31020999); migration and spheroid formation demonstrated in patient-derived models (PMID 40580361); apoptosis resistance is **inferred** from HDAC-inhibitor and proteasome-inhibitor sensitivity rather than directly demonstrated.

**Protein dysfunction.** Not misfolding or aggregation — this is a **chimeric gain-of-function transcription factor**. The FET partner contributes a low-complexity, prion-like transactivation domain; Kovar H (*Sarcoma* 2011, **PMID 21197473**) notes the FUS/EWS/TAF15 family bridges "RNA transcription, processing, transport, and DNA repair," so the fusion also removes the partner's own C-terminal RNA-binding function from one allele. Mertens F et al. (*Genes Chromosomes Cancer* 2016, **PMID 26684580**) place this within the general theme that "most fusions create structurally altered and/or deregulated transcription factors" in soft-tissue malignancy. *Subcellular compartment:* nucleus. *Structural resources:* UniProt **Q92570**; no experimental PDB structure of the chimera was retrieved.

**Metabolic changes.** Indirect only, via `PPARG` (adipogenic/lipid-metabolic master regulator) — PMID 18855877. NR4A3 is annotated with **GO:0045444 (fat cell differentiation)** and glucose-transport regulation terms in QuickGO. **No metabolomic or lipidomic study of EMC was retrieved** (no MetaboLights/HMDB entry found).

**Immune system involvement.** Newly emerging. Chaiboonchoe et al. 2026 (PMID 42465974) report "higher B-cell infiltration in low-risk tumors (P = 0.005)" and, by multiplex immunofluorescence on two specimens, "a spatially localized immunosuppressive microenvironment in the high-risk tumor, with increased exhausted CD3⁺CD8⁺PD1⁺ T cells (P = 6.4 × 10⁻⁵), FOXP3⁺ regulatory T cells (P = 0.006), and elevated PXN protein expression (P = 0.008)." The authors stress these are "within-specimen region of interest (ROI) analyses … hypothesis-generating." A remarkable single case of **spontaneous regression of lung metastases** after palliative re-resection of the primary (Carroll HK et al., *Rare Tumors* 2025;17, **PMID 41321774**) is compatible with — but does not prove — immune-mediated control.

**Tissue damage mechanisms.** Expansile mass effect and local infiltration rather than oxidative stress, ischaemia or fibrosis. High-grade variants show necrosis (PMID 41055792).

**Biochemical abnormalities.** No enzyme deficiency, receptor loss, or channelopathy. The abnormality is purely transcriptional.

**Molecular profiling.**
- *Transcriptomics:* RNA-seq of 7 `EWSR1::NR4A3` + 5 `TAF15::NR4A3` primary tumours plus engineered tBJ/ER fibroblast models (PMID 31020999); expression microarray comparing EMC to other sarcomas (PMID 18855877); TempO-Seq targeted whole-transcriptome on 12 FFPE EMCs with LASSO-Cox modelling and cross-validation in 31 external cases (PMID 42465974); capture transcriptome in 6 metastatic EMCs (PMID 28423517).
- *Proteomics:* **no dedicated EMC proteomics dataset retrieved** (no PRIDE/ProteomeXchange entry found). Protein-level data are confined to Western blot/IHC validation of PPARG and NDRG2 (PMID 18855877) and PXN (PMID 42465974).
- *Metabolomics / lipidomics:* **none retrieved.**
- *Epigenomics:* DNA methylation profiling of patient-derived models (PMID 36316541); sarcoma methylation classifier (PMID 37921028).
- *Genomic structural features:* MSK-IMPACT targeted DNA NGS with matched normal (PMID 40828003); Archer FusionPlex and NR4A3 break-apart FISH for fusion confirmation.

**Advanced technologies.**
- *Single-cell:* **none retrieved for EMC.**
- *Spatial:* multiplex immunofluorescence spatial immune profiling, n=2 specimens, explicitly proof-of-concept (PMID 42465974). Not spatial transcriptomics.
- *Multi-omics integration:* PMID 42465974 integrates transcriptomics with spatial immune phenotyping. Pan-sarcoma radiogenomic integration exists but is not EMC-specific (Crombé A et al., *NPJ Precis Oncol* 2024;8:129, **PMID 38849448**).
- *Functional genomics screens:* no CRISPR/RNAi screen in EMC retrieved. **Pharmacological** high-throughput screening has been done: 221 anticancer agents against NCC-EMC1-C1 identifying brigatinib, panobinostat, romidepsin (PMID 40580361); drug-sensitivity and synergy screening on USZ20-EMC1/USZ22-EMC2 (PMID 36316541).

### 6.3 Cell types

EMC's line of differentiation is **unresolved**. The historical "chondroblast-like" descriptor is morphological (Orphanet; NCIT:C27502), and WHO explicitly places EMC in *uncertain differentiation*. Strong contemporary evidence supports a **neuroendocrine phenotype**: Yoshida A et al. (*Mod Pathol* 2018;31(5):744-752, **PMID 29327709**) found INSM1 positivity in 28/31 (90%) NR4A3-rearranged EMCs, "providing strong evidence for neuroendocrine differentiation."

Candidate CL terms, offered as **hypotheses consistent with morphology and marker expression, not as established cell-of-origin**: **CL:0000058 (chondroblast)** — the morphological descriptor used in MONDO/Orphanet/NCIT definitions; **CL:0000134 (mesenchymal stem cell)** — the presumed mesenchymal precursor compartment; **CL:0000138 (chondrocyte)** and **CL:0007009 (prechondroblast)** for comparison.

---

## 7. Anatomical Structures Affected

### Organ level

**Primary site — deep soft tissue of the proximal limbs and limb girdles, thigh most common.**
- Lower limb accounts for **~60–86%** of cases: 86% of 44 MRI-imaged tumours (PMID 41074947); 66.7% (20/30) in a second imaging cohort (PMID 39256245); 67.8% in the 59-patient European cohort (PMID 32612944). Trunk/abdomen 10–20%; upper limb ~10%.
- Documented sites (PMID 41055792): thigh, buttock, foot, ankle; hand, forearm, shoulder, arm, scapula; chest wall, abdominal wall, paravertebral tissues, pancreas, vulva; scalp, nasopharynx, nasal cavity, neck; pelvis, retroperitoneum, dura, mediastinum. Also intracranial frontal lobe (PMID 41476450). Rare superficial (subcutis) and **primary osseous** EMC harbouring `EWSR1::NR4A3` are documented (PMID 36948401).
- **UBERON terms:** **UBERON:0000376 (hindlimb stylopod)** — "The part of the hindlimb between pelvis and the knee, corresponding to the femur," the ontology's representation of the thigh; **UBERON:0002384 (connective tissue)**.

**Secondary organ involvement.**
- **Lung** — dominant metastatic organ, 88% of metastatic sites (PMID 32612944), 50–90% across series (PMID 41055792). **UBERON:0002048 (lung)**.
- Regional **lymph nodes** — 9% nodal involvement at presentation imaging (PMID 41074947); disproportionately frequent for a sarcoma (PMID 32967265).
- Other reported metastatic sites: soft tissue, bone, pancreas, testis, breast (PMID 41055792).

**Body systems involved:** musculoskeletal/connective tissue (primary); respiratory (metastatic); lymphatic (nodal spread); occasionally central nervous system (rare primary intracranial EMC, PMID 41476450).

### Tissue and cell level

- **Tissue type:** deep connective/soft tissue, **82% deep to fascia** (PMID 41074947). Characterised by an abundant **myxoid extracellular matrix** with multinodular architecture demarcated by fibrous septa.
- **Cell populations:** uniform polygonal-to-oval cells with round/oval nuclei in cords, clusters and reticular networks; epithelioid and plasmacytoid/rhabdoid variants in the aggressive subtype (50% of non-`EWSR1` cases showed "plasmacytoid/rhabdoid morphology," PMID 24746215). See §6.3 for CL term caveats.
- **Microenvironment:** B cells, CD3⁺CD8⁺PD1⁺ exhausted T cells and FOXP3⁺ Tregs are differentially distributed between low- and high-risk tumours (PMID 42465974, n=2 for spatial data).

### Subcellular level

- **Nucleus** — the compartment of fusion-protein action (NR4A3 is a nuclear receptor transcription factor; GO cellular-component annotations for Q92570 retrieved via QuickGO). *A specific GO CC CURIE is omitted here because the QuickGO result I retrieved was summarised without unambiguous CC-term labels; I am not guessing one.*

### Localization and lateralization

Typically a **solitary, unilateral, well-circumscribed deep mass** — "well-circumscribed borders" in the MRI cohort (PMID 41074947), encased by a pseudocapsule with nodular fibrous division (Orphanet). No systematic left/right predilection was reported in any retrieved source. Pulmonary metastases are usually **bilateral and multiple** when established, though solitary lung metastasis occurs and carries better prognosis (PMID 32612944).

---

## 8. Temporal Development

### Onset

- **Age:** adult-onset. Orphanet records age of onset as "adult." Median age at diagnosis **~50–54 years**, i.e. fifth-to-sixth decade (PMID 32612944: median 54, range 24–90; PMID 39256245: mean 52.7 ± 16.2; PMID 41055792: median ~50, range 5–90). Paediatric onset is rare (§9).
- **Onset pattern:** **insidious and chronic.** A slow-growing deep mass, often present for months to years before diagnosis; some tumours mimic haematomas (PMID 32967265), contributing to delayed recognition and to inadvertent unplanned excision.

### Progression

- **Staging:** there is **no EMC-specific staging system**; AJCC soft-tissue sarcoma staging (size, grade, nodal and M1 status) is applied (PMID 41055792).
- **Grade/stage correlates:** low cellularity with minimal atypia in most `EWSR1`-rearranged tumours; increased cellularity, severe atypia, >4 mitoses/10 HPF and rhabdoid change in the aggressive variants (PMID 24746215). Grade progression occurs over the natural history (PMID 32967265).
- **Rate:** **slow but variable.** Median time to distant metastasis ranges from ~28 months (PMID 41055792) to 5.9 years (PMID 32612944). Median OS after metastasis also varies widely across cohorts — ~17.8 months in the pazopanib-era Italian series versus **76 months** in the two-institution European cohort (PMID 32612944); the discrepancy likely reflects selection for progressive disease in trial cohorts.
- **Course pattern:** **chronically progressive with long plateaus.** EMC is frequently described as indolent; the Veneto/Gustave Roussy group offered 8 patients deliberate **"drug holidays" averaging 22.8 months (range 2–41)** without apparent harm (PMID 32612944).
- **Duration:** lifelong once established; disease-specific death may occur decades after diagnosis. Mean follow-up of 9.4 ± 7.5 years (to 29.6 years) was required to capture outcomes in one cohort (PMID 39256245) — EMC **requires very long surveillance**.

### Patterns

- **Remission:** treatment-induced remission after complete (R0) resection is the norm for localised disease; "at the last follow-up, 14 out of 28 (50%) subjects were disease-free" after mean 9.4-year follow-up (PMID 39256245). **Spontaneous regression is exceptional** — one documented case of spontaneous regression of lung metastases after palliative re-resection of the primary, disease-free >5 years post-surgery, described as "the first described case of spontaneous regression of metastatic disease following resection of a primary tumour in a patient with EMC" (PMID 41321774).
- **Critical periods / intervention windows:** (i) **the first operation** is the single most consequential event — achieving R0 at the index procedure determines local control (7.6% vs 41.6% LR for R0 vs R1, PMID 32612944), and "unplanned excision is associated with worse outcomes and usually mandates wide re-excision" (PMID 41055792); (ii) **early local recurrence (<12 months)** marks a biologically worse disease and independently predicts overall survival (PMID 41055792); (iii) the **oligometastatic window**, when metastasectomy or ablation can still achieve durable control.

---

## 9. Inheritance and Population

### Epidemiology

- **Incidence:** **<1 per 1,000,000 population per year** (PMID 32967265: "an incidence of <1/1,000,000 inhabitants/year"; reiterated in PMID 41055792).
- **Prevalence:** Orphanet classifies prevalence as **1–9 per 1,000,000** (retrieved via search of the Orphanet entry for ORPHA:209916; the Orphanet detail page itself was behind a bot check, so the prevalence class is a **search-snippet-level** citation).
- **Proportion of sarcomas:** approximately **1–3%** of all soft-tissue sarcomas (PMID 41055792); a separate secondary source gives 2.5–3%.
- **Registry case counts:** SEER 1973–2016 yielded **791 cases** coded as myxoid chondrosarcoma, of which **439 met inclusion criteria**, with **85% locoregional disease** (Wagner MJ, Chau B, Loggers ET et al., *Cancer Epidemiol Biomarkers Prev* 2020;29(11):2351-2357, **PMID 32856598**). A SEER 2004–2015 analysis identified **270 cases** (Brown JM, Rakoczy K, Pretell-Mazzini J, *Cancer Treat Res Commun* 2022;31:100530, **PMID 35144048**). A Japanese nationwide/multi-institutional analysis assembled **171 patients** (PMID 40885991).

### Genetic etiology — inheritance

- **Inheritance pattern:** **none — EMC is not heritable.** The driver is a somatic translocation; HPO annotates OMIM:612237 with **HP:0001442 (Typified by somatic mosaicism)** as its inheritance descriptor.
- **Penetrance / expressivity / anticipation / germline mosaicism / founder effects / consanguinity / carrier frequency:** **all not applicable.** No retrieved source documents germline transmission, familial clustering, founder mutations, or carrier testing for EMC. Carrier screening has no role.

### Population demographics

- **Sex ratio:** **male predominance, M:F ≈ 2:1** (PMID 32967265, citing Saleh et al. 1992); 1.5–1.7:1 in other series (PMID 32612944: 37M/22F = 1.7:1); 19M:11F (PMID 39256245); 5:1 in a small advanced-disease molecular cohort (PMID 40828003).
- **Age distribution:** unimodal adult peak in the 5th–6th decades; range 5–90 years (PMID 41055792). **Paediatric/adolescent EMC is rare** — one source counts only ~17 reported paediatric and adolescent cases, with highly variable behaviour: some indolent, but "of nine children in one series, six died of the disease within several months after diagnosis" (figures from a search-engine synthesis of paediatric case reports; **the underlying primary series was not opened directly in this session** — treat as low-confidence). Individual paediatric reports retrieved include an intracranial case in a 17-year-old (PMID 41476450) and a leg EMC in a child (PMID 30985717, abstract not retrieved).
- **Ethnic/geographic distribution:** **no ethnic predilection and no geographic clustering reported** in any retrieved source. Cohorts span North America, Western Europe, Japan, Taiwan, Thailand and China with broadly similar features, consistent with a sporadic somatic event occurring at uniform low rate.
- **Geographic distribution of specific variants:** no evidence of geographic variation in fusion-partner distribution; across European (PMID 24746215, Taiwanese PMID 36948401, Czech PMID 36563884 and US PMID 40828003) series, `EWSR1::NR4A3` consistently predominates at 62–79%.

---

## 10. Diagnostics

### 10.1 Clinical and laboratory tests

**Laboratory tests / circulating biomarkers: none.** There is **no blood, urine or serum biomarker** for EMC. No FDA-qualified biomarker exists. Diagnosis is entirely tissue-based.

**Imaging.**
- *Radiograph / CT:* a soft-tissue mass **without mineralisation**. Kandoussi AE, Hung YP, Tung EL et al., *Skeletal Radiol* 2025;54(5):959-966, **PMID 39256245**: "All cases presented as a soft-tissue mass without mineralization on XR or CT… Unlike conventional chondrosarcomas, EMC do not demonstrate mineralization on XR or CT." On CT, low-attenuation density (PMID 32967265). **This absence of mineralisation is a key discriminator from conventional chondrosarcoma.**
- *MRI (the modality of choice):* "On MRI, tumors were typically hyperintense on T2-weighted sequences (14/14; 100%) and had a chondroid matrix appearance (12/14; 85.7%)" (PMID 39256245). T2 hyperintensity with hypointense internal septa and pronounced lobular architecture; T1 signal varies from low to intermediate/high depending on haemorrhagic/necrotic degeneration (PMID 32967265). Ashburner G, Almohsen SS, Demicco EG et al., *Skeletal Radiol* 2026;55(2):425-438, **PMID 41074947**, characterised 44 preoperative MRIs: 86% lower extremity, 82% deep to fascia, well-circumscribed, mean 8.8 cm, with enhancement solid (18%), mixed (53%) or sparse (29%). Prognostically: "a 'solid' (> 80%) pattern of enhancement was significantly associated with metastatic disease," and "nodal metastases were detected on preoperative imaging in four patients (9%)." MRI is also required for surgical planning — "mapping of fascial planes and neurovascular relationships" (PMID 41055792).
- *PET:* of limited value — "not particularly effective in the diagnosis and staging of EMC" (PMID 41055792, citing Hirasawa et al. 2024).
- *Ultrasound:* limited documentation (PMID 41055792).
- *Staging imaging:* chest CT for pulmonary metastasis surveillance. (A trial comparing chest CT vs chest X-ray surveillance, NCT06526897, was **withdrawn**.)

**Functional tests / electrophysiology:** **not applicable** to EMC diagnosis.

**Biopsy, histopathology and immunohistochemistry.**
- *Gross/microscopic:* multinodular, pseudoencapsulated; "cords, clusters and trabeculae of polygonal to oval neoplastic cells arranged within a rich myxoid matrix" with lobules demarcated by fibrous septa (PMID 41055792); "an abundant hypo-cellular myxoid matrix and interconnecting cords of uniform neoplastic cells with a common spindle cell differentiation" (PMID 32967265). Mitotic rate usually low. **Well-formed hyaline cartilage is virtually never seen.** High-grade variants: increased cellularity, decreased matrix, rhabdoid/epithelioid cells, necrosis; rare **pseudopapillary** architecture in non-`EWSR1` cases (PMID 36563884).
- *Positive stains:* **INSM1** (see below); **vimentin** (consistently strong); **synaptophysin** (22–87%); **NSE**; **S-100** (20–58%, variable); **PGP9.5** (~40%) (PMID 41055792). EMA focal in some.
- *Negative stains:* cytokeratins (AE1/AE3, CAM5.2), **GFAP**, **KIT/CD117**; CD99 negative or only focal (PMID 41055792). INI1 is typically **retained** (PMID 24746215) though loss occurs in rare high-grade cases (PMID 41476450).
- *Caution — pan-TRK:* EMC may show **pan-Trk expression**, a recognised diagnostic pitfall that can mis-suggest an NTRK-rearranged tumour (PMID 36948401).

**INSM1 — the most useful immunohistochemical adjunct, but contested.**
- Supporting: Yoshida A et al., *Mod Pathol* 2018;31(5):744-752, **PMID 29327709** — "Twenty-eight of the 31 extraskeletal myxoid chondrosarcomas (90%) were positive for INSM1… In contrast, INSM1 expression was negative in 94% of the 187 other mesenchymal tumors." Conclusion: "Although not entirely sensitive or specific, INSM1 could be a potential marker for the diagnosis of extraskeletal myxoid chondrosarcoma when molecular genetic access is limited."
- Qualifying: Lenz J, Klubíčková N, Ptáková N et al., *Hum Pathol* 2023;134:19-29, **PMID 36563884** — 13/16 (81%) positive at a permissive threshold, but "moderate/strong expression of INSM1 in more than 25% of tumor cells was present in only 31% of cases. Thus, the diagnostic utility of INSM1 is rather low."
- **NR4A3 immunohistochemistry is not a substitute for molecular testing:** Vargas AC, Maclean FM, Bonar F, Mahar A, Gill AJ, "NR4A3 Immunohistochemistry Lacks Sensitivity for the Diagnosis of Extraskeletal Myxoid Chondrosarcoma," *Am J Surg Pathol* 2019;43(12):1726-1728, **PMID 31414988** (a Letter; no abstract).

### 10.2 Genetic testing — the diagnostic gold standard

**Recommended approach:** demonstrate the `NR4A3` rearrangement.

- **FISH — NR4A3 break-apart probe (preferred single assay).** "NR4A3 break-apart fluorescence in situ hybridisation (FISH) provides a practical single-assay solution" because it detects the rearrangement **regardless of partner**, works on routine FFPE, and is applicable to small core biopsies (PMID 41055792). An `EWSR1` break-apart probe alone **misses the ~20–30% of non-EWSR1 cases** and is therefore inferior as a standalone test. NCIT term: **NCIT:C17563 (Fluorescence In Situ Hybridization)**.
- **Targeted RNA fusion panels** (e.g. Archer FusionPlex) identify the specific partner — clinically meaningful because `TAF15::NR4A3` predicts worse outcome and antiangiogenic resistance (PMID 31331701; PMID 32967265; PMID 36948401). Used in combination with FISH in PMID 40828003.
- **RT-PCR** for specific fusion transcripts — the historical method (PMID 9060841).
- **Whole-transcriptome RNA sequencing** — required to find novel partners; this is how `LSM14A::NR4A3` was discovered (PMID 35932215).
- **Targeted DNA NGS with matched normal** (MSK-IMPACT, 341–505 genes) — adds prognostic secondary-alteration information (`TP53`, `CDKN1B`, `TERT`, `MET`) and confirms low TMB (PMID 40828003). Not required for diagnosis.
- **Karyotyping** can show t(9;22)(q22;q12) and variants but is rarely used clinically today.
- **WGS / WES:** WES/targeted exome has been applied in research (PMID 28423517) but adds little diagnostically given the quiet genome; **WGS has no established diagnostic role.**
- **Chromosomal microarray:** detects secondary copy-number changes (1q, 8q gains; trisomy 12; 6q, 8p losses — PMID 32967265) but **cannot detect the balanced driver translocation** and is therefore unsuitable as a primary test.
- **Mitochondrial DNA testing, repeat-expansion testing:** **not applicable.**
- **Germline testing:** no indication. There is no known EMC predisposition syndrome.

NIH Genetic Testing Registry lists EMC under UMLS C1275278, noting genetic testing is useful based on the `EWSR1-NR4A3` fusion (GTR condition page, retrieved via search).

### 10.3 Omics-based diagnostics

- **RNA sequencing:** established research/diagnostic role for partner identification and novel-fusion detection (PMID 35932215; PMID 42465974).
- **Epigenomics:** **sarcoma DNA methylation classification** is an emerging adjunct — "The classifier may also help to define new entities and give new insight into the interrelationships of sarcomas" (PMID 37921028). EMC methylation profiles faithfully distinguish patient-derived models from other sarcomas (PMID 36316541). Not yet standard of care for EMC.
- **Proteomics / metabolomics / liquid biopsy:** **no EMC-specific validated application retrieved.** Circulating-tumour-DNA detection of `NR4A3` fusions is a biologically plausible but, in the sources retrieved, **unreported** application.

### 10.4 Clinical criteria and differential diagnosis

**Diagnostic criteria:** no DSM/ICD-style criteria. Diagnosis rests on WHO 2020 classification, requiring **integration of morphology, immunophenotype, and molecular confirmation** of `NR4A3` rearrangement (PMID 41055792).

**Differential diagnosis** (with distinguishing features; PMID 41055792; PMID 32967265; PMID 29327709):

| Mimic | Key discriminator |
|---|---|
| **Myxoid liposarcoma** | `FUS::DDIT3` or `EWSR1::DDIT3` fusion; delicate plexiform "chicken-wire" vasculature, lipoblasts |
| **Soft-tissue myoepithelioma / myoepithelial carcinoma** | Keratin and/or GFAP positivity; `EWSR1` rearranged with a *different* partner — **this is why NR4A3 (not EWSR1) break-apart FISH is required** |
| **Chordoma** | Brachyury-positive, keratin-positive; axial midline location |
| **Myxofibrosarcoma** | Curvilinear vessels, pleomorphism, elderly, superficial |
| **Ossifying fibromyxoid tumour** | Peripheral metaplastic bone shell; `PHF1` fusions; can be INSM1-positive (3/10 in PMID 29327709) |
| **Synovial sarcoma** | `SS18::SSX`; TLE1-positive |
| **Conventional/skeletal chondrosarcoma** | Mineralised chondroid matrix on XR/CT; true hyaline cartilage; `IDH1/2` mutations |
| **Mesenchymal chondrosarcoma** | `HEY1::NCOA2`; biphasic small round cell + cartilage; NCOA2 FISH (see PMID 42967628) |
| **Ewing sarcoma** | `EWSR1::FLI1`; CD99 diffuse membranous; can be INSM1-positive (3/10 in PMID 29327709) |
| **Cutaneous atypical myoepithelial neoplasm** | Note: `EWSR1::NR4A3` has been reported outside classic EMC in this setting (Scholl, *J Cutan Pathol* 2023) — fusion alone is not sufficient without clinicopathological context |

### 10.5 Screening

**No screening programme exists or is indicated.** There is no newborn screening, carrier screening, cascade screening, or population screening for EMC — the disease is somatic, sporadic, ultra-rare, and has no premalignant state. The only "screening" relevant is **post-treatment surveillance** for recurrence and pulmonary metastasis, which must extend for **decades** given late relapses at 5.9 years median and outcomes still evolving at ~30 years of follow-up (PMID 32612944; PMID 39256245).

---

## 11. Outcome / Prognosis

### Survival and mortality

| Metric | Value | Source |
|---|---|---|
| 5-year OS (SEER 2004–2015, n=270) | **76.5%** | PMID 35144048 |
| 5-year OS (two-centre European, n=59) | **75%** | PMID 32612944 |
| 10-year OS (two-centre European) | **63%** | PMID 32612944 |
| Median OS (whole cohort, n=59) | **180 months** (15 years) | PMID 32612944 |
| Median OS, metastatic patients | **76 months** | PMID 32612944 |
| 5-/10-/15-year OS, large retrospective series | **82–90% / 65–70% / 58–60%** | PMID 32967265 |
| 10-year survival with distant disease at diagnosis (SEER) | **~10%** | PMID 32856598 |
| Post-distant-relapse 5-year survival, complete metastasectomy vs not | **100% vs 92%** | PMID 32967265 |
| 5-/10-year DFS (Japanese multi-institutional, n=42) | **45% / 36%** | PMID 32967265 (citing Kawaguchi 2003, PMID 12599237) |
| Disease-free at last follow-up (mean 9.4 y, n=28) | **50%**; 6/28 persistent metastatic; 8/28 died | PMID 39256245 |

**Interpretation:** EMC has a *dissociated* survival profile — excellent short-term survival with steady attrition thereafter. Five-year figures substantially overstate cure. The 2022 SEER analysis concluded that "survival may be worse than previously documented" (PMID 35144048).

**Life expectancy without treatment:** no natural-history data exist for untreated EMC; surgery is universally attempted. **Disease-specific mortality:** 10-year disease-specific survival ~85% (PMID 41055792); disease-specific survival "significantly shorter in the group with distant metastasis at presentation" (PMID 40885991).

### Morbidity and function

- **Local recurrence:** overall 13–42% across series (PMID 41055792); 28.6% overall in PMID 32612944. Strongly margin-dependent: **R0 7.6% vs R1 41.6%** (PMID 32612944); 8.3% R0, 25–41.6% R1, 71% R2 in the 2025 review synthesis (PMID 41055792). With radiotherapy added, 10-year local control reached **100% vs 63%** for surgery alone (PMID 32967265, citing Bishop 2019, PMID 31436747).
- **Distant metastasis:** 35–45% lifetime (PMID 41055792); 40.8% at median 5.9 years (PMID 32612944); **15.4% even after R0 resection** vs 58.3% after R1 (PMID 32612944).
- **Disability outcomes:** limb function depends on the extent of resection; large proximal-thigh resections and neurovascular sacrifice drive long-term impairment. **No ICF-coded disability data or formal functional-outcome study specific to EMC was retrieved.**
- **Quality of life:** **no EQ-5D, SF-36, PROMIS or sarcoma-specific QoL dataset for EMC was retrieved.** This is a clear evidence gap.

### Complications

Local recurrence; pulmonary and nodal metastasis; surgical morbidity (wound complications, neurovascular deficit); radiotherapy toxicity; treatment-related adverse events — for pazopanib, grade 3 hypertension 35%, elevated liver enzymes 23%, anaemia 4% (PMID 41055792 reporting NCT02066285). Site-specific complications occur in unusual locations — e.g. postoperative bacterial meningitis after intracranial resection (PMID 41476450).

### Prognostic factors

**Adverse (consistently replicated):**
1. **Metastasis at presentation** — independent predictor (PMID 36948401; PMID 40885991); present in 13–23% at diagnosis (PMID 41055792).
2. **Tumour size, especially >10 cm** — independent predictor (PMID 36948401); risk rises continuously with size (PMID 41055792). SEER: tumours >8 cm worse (PMID 35144048).
3. **Positive surgical margin (R1/R2)** — "an R1 or R2 surgical margin was a risk factor for unfavorable local recurrence" (PMID 40885991).
4. **Non-extremity / pelvic or truncal location** (PMID 35144048; PMID 41055792).
5. **Older age** (>60 years in SEER, PMID 35144048).
6. **Higher histologic grade / moderate-to-severe nuclear pleomorphism / rhabdoid or epithelioid morphology / high mitotic rate / necrosis** (PMID 36948401; PMID 24746215).
7. **`TAF15::NR4A3` fusion** — associated with shorter survival on univariate analysis (PMID 36948401); 43% (3/7) died of disease vs 6% (1/16) for `EWSR1::NR4A3` (PMID 24746215). **Note:** in multivariate analysis by Huang et al., "only size and metastasis remained independent prognostic factors" (PMID 36948401), and PMID 40828003 "detected no statistically significant correlation … between OS and fusion subtypes." Fusion type is best regarded as a **correlate of aggressive phenotype** rather than an independent variable.
8. **≥1 secondary genetic alteration** — lower DFS (p=0.022) and worse OS (p=0.014) (PMID 40828003).
9. **Early local recurrence (<12 months)** — independent predictor of OS (PMID 41055792).
10. **Solid (>80%) enhancement pattern on MRI** — significantly associated with metastatic disease (PMID 41074947).
11. **Ki-67 ≥10%** — worse metastasis-free survival in one series; OS effect inconsistent (PMID 41055792).

**Favourable:** R0 resection; extremity location; solitary lung metastasis; `EWSR1::NR4A3` fusion (PMID 32612944).

**Paradoxical registry finding — handle with care:** in SEER, "chemotherapy and radiotherapy associated with inferior outcomes" (PMID 32856598), and chemotherapy in metastatic patients "was significantly associated with worse survival (p=0.009)" in PMID 32612944. One SEER analysis reported chemotherapy HR 2.54 (95% CI 1.07–6.08) (PMID 41055792). **This is almost certainly confounding by indication** — systemic therapy is given to patients with worse disease — and should not be read as evidence of harm.

**Prognostic biomarkers (exploratory).** A three-gene signature (**`PXN`, `TYMS`, `H1FX`**) stratified OS in a 12-patient training cohort (log-rank P = 0.0099), with `H1FX` upregulated in EMC versus other cartilaginous tumours (P = 0.001) and `PXN` showing "the most consistent cross-platform support" — but the authors state plainly: "Given the small cohort and model overfitting, these findings are exploratory. Prospective validation in larger, multi-center cohorts is required" (PMID 42465974).

---

## 12. Treatment

### 12.1 Overall strategy

**Localised disease → surgery is the cornerstone; add radiotherapy for margin or anatomical risk. Metastatic disease → consider observation first in indolent cases; local therapy for oligometastases; systemic therapy favouring antiangiogenic TKIs over conventional chemotherapy.** Management should occur in a sarcoma reference centre (UK guidance: Hayes AJ, Nixon IF, Strauss DC et al., "UK guidelines for the management of soft tissue sarcomas," *Br J Cancer* 2025;132(1):11-31, **PMID 38734790**: "The main modality of management is usually surgical excision performed by a specialist surgeon, combined with pre- or post-operative radiotherapy for tumours at higher risk for local recurrence").

### 12.2 Surgical and interventional

- **Wide local excision with negative microscopic margins** — standard of care. "Wide local resection with negative microscopic margins remains the standard treatment" (PMID 41055792, per ESMO/STS guidance); "wide resection is mandatory to reduce the risk of local recurrence of localized EMCs" (PMID 40885991). *NCIT:* **NCIT:C94441 (Wide Local Excision)**.
- **Planned marginal excision after preoperative RT** is acceptable where critical neurovascular structures prevent a wide cuff; a close margin on a natural barrier (fascia, periosteum) is acceptable (PMID 41055792).
- **Unplanned excision** mandates wide re-excision and is associated with worse outcomes (PMID 41055792).
- **Metastasectomy** — video-assisted thoracoscopic resection is preferred for pulmonary oligometastases when complete resection is feasible; 5-year survival ~50% in sarcoma series generally (PMID 41055792). In EMC specifically, post-relapse 5-year survival was **100% in those achieving complete surgical remission of metastases vs 92% in those who did not** (PMID 32967265). *NCIT:* **NCIT:C94461 (Metastasectomy)**, **NCIT:C157965 (Pulmonary Metastasectomy)**, **NCIT:C94450 (Complete Metastasectomy)**.
- **Percutaneous image-guided ablation** (cryoablation, microwave) — high local control for lesions ≤1 cm (PMID 41055792).

### 12.3 Radiotherapy

*NCIT:* **NCIT:C15313 (Radiation Therapy)**.

- **Neoadjuvant RT:** typically **50 Gy in 25 fractions**, considered when margins will be narrow for anatomical reasons; a complete pathological response after 50 Gy has been reported (PMID 41055792).
- **Adjuvant RT:** **60–66 Gy** postoperatively for R1/R2 margins or high-risk locations (PMID 41055792).
- **Efficacy:** the strongest signal is local control. "10-year local control was 63% with surgery alone vs 100% with combined surgery-RT," with surgery alone conferring a **12.7-fold increased risk of local recurrence (p=0.02)** on multivariate analysis (PMID 41055792; PMID 32967265, citing Bishop 2019). A SEER analysis of 156 irradiated patients showed cancer-specific survival favouring RT at 3 and 5 years (**97% vs 85%** and **94% vs 85%**) (PMID 32967265).
- **Counter-evidence:** the SEER 1973–2016 analysis found no OS benefit from radiotherapy (PMID 32856598), and the 171-patient Japanese analysis concluded both radiotherapy and chemotherapy "demonstrate limited effectiveness in improving outcomes" (PMID 40885991). **Net position:** RT improves local control; an overall-survival benefit is unproven.
- **SBRT** for oligometastatic/recurrent disease has produced durable local control in case reports (Karger *Case Rep Oncol* case of repeated excision/SBRT, retrieved via search).

### 12.4 Pharmacotherapy — cytotoxic chemotherapy

**Localised disease: no role.** "No data are available to support the use of (neo)adjuvant chemotherapy in EMC" (PMID 32967265); neoadjuvant chemotherapy in 7 patients produced "no complete pathological responses" (PMID 41055792); SEER found no survival benefit (PMID 32856598).

**Advanced disease: modest activity, mostly disease stabilisation.**
- **Doxorubicin** ± **ifosfamide** (first line): doxorubicin 75 mg/m² q3w ± ifosfamide 9 g/m² over 3 days. Italian series: "four partial responses (40%)" with median PFS ~8 months in 10 patients (PMID 32967265; PMID 41055792). Multi-institutional: partial response in only 1/10 evaluable, but ~60% disease control (PMID 41055792). Pooled ORR 10–20%, PFS 5–9 months. In the two-institution European cohort, first-line anthracycline disease control was **60%** (11 patients) and overall first-line DCR 50% (PMID 32612944). *Terms:* **NCIT:C456 / CHEBI:28748 (doxorubicin)**; **NCIT:C564 / CHEBI:5864 (ifosfamide)**.
- **Trabectedin:** second-line activity is predominantly **prolonged stabilisation**. Disease control 66% (2/3 patients) second line in PMID 32612944; "prolonged disease stabilization (over 1 year)" in a metastatic case (PMID 32967265); in a comparison against best supportive care, five EMC patients had median PFS **12.5 months (95% CI 7.4–NR) versus 1.0 month** (PMID 41055792). *Terms:* **NCIT:C1691 / CHEBI:84050 (trabectedin)**.
- **Oral cyclophosphamide** (metronomic): 25% disease control, 4 patients (PMID 32612944).
- **Historical agents** (dacarbazine, older anthracycline regimens): minimal responses (PMID 32967265).

### 12.5 Targeted therapy — antiangiogenic TKIs (the most effective systemic option)

- **Pazopanib** — **the only antiangiogenic agent formally approved for EMC treatment, from second line and restricted to adult patients** (PMID 32967265). Evidence: Stacchiotti S, Ferrari S, Redondo A et al., "Pazopanib for treatment of advanced extraskeletal myxoid chondrosarcoma: a multicentre, single-arm, phase 2 trial," *Lancet Oncol* 2019;20(9):1252-1262, **PMID 31331701** (**NCT02066285**). "Between June 24, 2014, and Jan 17, 2017, 26 patients entered the study and started pazopanib. Of these, 23 met the eligibility criteria for the modified intention-to-treat analysis." Four patients achieved objective response (**ORR 18%**, 95% CI 1–36%); 73% stable disease; 9% progressive disease; **median PFS 19 months** (95% CI 11–27); 12-/24-month PFS 74%/40%; 12-/24-month OS 96%/90%. Toxicity: grade 3 hypertension 35%, transaminase elevation 23%, anaemia 4%. Conclusion: "Pazopanib had clinically meaningful antitumour activity" and "could be considered a suitable option after failure to respond to first-line anthracycline-based chemotherapy." **All responders carried `EWSR1::NR4A3`**; TAF15 cases did not respond. *Terms:* **NCIT:C74547 / CHEBI:71219 (pazopanib)**; NCIT:C60779 (Pazopanib Hydrochloride).
- **Sunitinib** — retrospective series of 10 NR4A3-positive EMCs: **six RECIST partial responses**; "all patients who responded showed the EWSR1-NR4A3 fusion gene whilst no activity was observed in the two TAF15-NR4A3-positive patients" (PMID 32967265). *Terms:* **NCIT:C71622 / CHEBI:38940 (sunitinib)**.
- **Apatinib** — retrospective: 1 PR and 2 SD of 3 EMC patients, median DoR 21.2 months (PMID 32967265).
- **Anlotinib** — not EMC-specific, but front-line activity in chemotherapy-ineligible soft-tissue sarcoma is established (Li T et al., *Clin Cancer Res* 2024;30(19):4310-4317, **PMID 38483309**).
- **Mechanistic rationale:** upregulation of `FLT1`/VEGFR1, `KDR`/VEGFR2, `FLT4`/VEGFR3, `VEGFA`, `VEGFC` and Notch components in responders (PMID 32967265).
- **IGF1R inhibitors** — clinical activity was observed in EMC but development was discontinued due to disappointing results in other malignancies (PMID 32967265). Trials: R1507 (**NCT00642941**), cixutumumab + doxorubicin (**NCT00720174**).

### 12.6 Immunotherapy

Not systematically evaluated. "Isolated reports of responses to interferon-α exist, but these do not establish a role"; one case achieved 16-month disease control on interferon-alpha-2b (PMID 41055792). In a phase I–II trial combining sunitinib and nivolumab (**NCT03277924**, now completed), there were "one RECIST and two Choi partial responses out of four patients with EMC," though the design "prevents attribution of benefit from nivolumab alone" (PMID 32967265). Ipilimumab/nivolumab ± cabozantinib (**NCT05836571**, active not recruiting) includes advanced STS. The emerging immune-microenvironment data (PMID 42465974) provide a rationale but no clinical validation.

### 12.7 Gene, cell and RNA-based therapies

- **Gene therapy / CRISPR / gene replacement:** **none in development for EMC.**
- **Cell therapy / CAR-T:** **none retrieved for EMC.**
- **RNA-based therapy:** at the earliest conceivable stage. A 2026 purely computational preprint designed 190 junction-spanning 16-mer antisense gapmers across 38 reading-frame-preserving `NR4A3` fusion junctions (McRae T, *Qeios* 2026, DOI 10.32388/vl3ljr.4). The author is explicit about its limits: "No laboratory work was performed"; the designs "establish no cleavage, potency, delivery, safety or therapeutic window," and 45.8% of designs matched a normal parent transcript at the screening cutoff. **This is a hypothesis, not a therapy.**

### 12.8 Epigenetic and experimental agents

- **Tazemetostat** (EZH2 inhibitor) is being tested in INI1-negative tumours within basket trials **NCT02601937** (paediatric, phase 1) and **NCT02601950** (adult, phase 2), which can include rare INI1-negative EMC; results pending as of the 2020 review (PMID 32967265).
- **Seclidemstat (SP-2577)**, an LSD1 inhibitor, is in trial for FET-translocated sarcomas (**NCT03600649**; rollover **NCT05266196**) — mechanistically rationalised by the shared FET-fusion biology (LSD1 inhibitor landscape reviewed in Noce B et al., *Front Pharmacol* 2023;14:1120911, **PMID 36817147**).
- **Preclinical screening hits:** **brigatinib, panobinostat, romidepsin** showed the lowest IC50 values among 221 agents against NCC-EMC1-C1 (PMID 40580361). **Romidepsin** has been tested in sarcoma clinically (**NCT00112463**, completed) though not in an EMC-specific trial. Carfilzomib ± venetoclax synergy was explored in the USZ EMC cell models (PMID 36316541 reports "novel anti-cancer drug sensitivities including potential synergistic combinations").

### 12.9 Supportive, rehabilitative and strategy

- **Supportive care:** analgesia for the painful mass; symptom-directed palliative RT; wound care. No EMC-specific supportive-care guideline retrieved.
- **Rehabilitation:** physiotherapy after limb-sparing resection. **No EMC-specific rehabilitation evidence retrieved.**
- **Watchful waiting / drug holidays:** a distinctive and evidence-supported strategy. "Watchful waiting [is] appropriate for indolent, asymptomatic metastatic disease" (PMID 41055792); eight patients in PMID 32612944 took therapeutic breaks averaging 22.8 months (range 2–41), supporting the safety of interruption in selected patients.
- **Treatment algorithm (synthesised from PMID 41055792, PMID 32967265, PMID 38734790):**
  1. Core-needle biopsy → morphology + INSM1/S100/synaptophysin → **NR4A3 break-apart FISH** (± RNA fusion panel for partner).
  2. MRI of the primary; chest CT for staging.
  3. **Localised:** wide excision (R0). Add pre-op RT 50 Gy if margins will be narrow, or post-op RT 60–66 Gy if R1/R2 or high-risk site.
  4. **Oligometastatic:** metastasectomy (preferably complete), ablation, or SBRT.
  5. **Advanced/progressive:** first line anthracycline-based; **second line pazopanib** (approved; strongest evidence, median PFS 19 months) or trabectedin. Consider sunitinib/apatinib. Enrol in trial where possible.
  6. **Indolent asymptomatic metastatic disease:** observation, with planned reassessment.
- **Personalised medicine:** fusion-partner genotyping (`EWSR1` vs `TAF15`) should inform expectations from antiangiogenic TKIs (PMID 31331701; PMID 32967265). INI1 status identifies candidates for EZH2-inhibitor basket trials. `RET` overexpression (PMID 28423517) and folate-receptor overexpression are untested hypotheses. **No pharmacogenomic (PharmGKB/CPIC) guidance specific to EMC was retrieved**; standard pazopanib hepatotoxicity monitoring applies.

---

## 13. Prevention

**There is no primary prevention for EMC, and none is plausible with current knowledge.** The disease arises from a sporadic somatic translocation with no identified modifiable or heritable risk factor (§2, §5). Each subsection below is a genuine negative:

- **Primary prevention:** **not applicable / no data.** No risk factor has been identified to modify.
- **Immunization:** **not applicable.** EMC is not infection-associated; no vaccine strategy exists or is rational.
- **Secondary prevention (screening and early detection):** **no population or targeted screening programme exists.** No USPSTF, CDC or WHO screening recommendation covers EMC. The practical equivalent is **prompt specialist referral of any deep soft-tissue mass >5 cm or any enlarging deep mass**, per general soft-tissue sarcoma pathways (PMID 38734790), plus **long-term post-treatment surveillance** — chest imaging and clinical review extending well beyond 10 years, justified by the 5.9-year median time to metastasis (PMID 32612944).
- **Genetic screening (carrier screening, PGD, prenatal testing):** **not applicable.** The driver is somatic; there is no germline risk to screen for and no indication for preimplantation or prenatal testing.
- **Risk stratification:** applies **after** diagnosis, not before — size, margin status, location, grade, fusion partner, SGA burden, Ki-67, MRI enhancement pattern (§11).
- **Behavioural interventions:** **none identified.**
- **Genetic counselling:** the appropriate counselling message is **reassurance** — EMC is not inherited, family members are not at increased risk, and no family testing is indicated. (This is my clinical-logic inference from the somatic-only evidence base, not a quoted guideline; no EMC-specific genetic counselling guidance was retrieved.)
- **Public health / environmental interventions:** **not applicable** — no environmental driver to target.
- **Tertiary prevention (preventing complications in affected patients):** this is where real preventive value lies — (i) **R0 resection at the index operation** prevents local recurrence (7.6% vs 41.6%, PMID 32612944); (ii) **avoiding unplanned "whoops" excision** by biopsying before resecting (PMID 41055792); (iii) **adjuvant RT for close/positive margins** (10-year local control 100% vs 63%, PMID 32967265); (iv) **structured long-term chest surveillance** to catch resectable oligometastases, where complete metastasectomy is associated with 100% 5-year post-relapse survival (PMID 32967265).
- **Prophylaxis:** no preventive medication exists. Adjuvant chemotherapy specifically **does not** serve this function — "no data are available to support the use of (neo)adjuvant chemotherapy in EMC" (PMID 32967265).

---

## 14. Other Species / Natural Disease

### Taxonomy and orthologs

`NR4A3` is deeply conserved. Orthologs retrieved from the [Alliance of Genome Resources](https://www.alliancegenome.org/api/gene/HGNC:7982/orthologs):

| Species | NCBI Taxon | Gene symbol | Model-organism ID | Prediction methods |
|---|---|---|---|---|
| *Homo sapiens* | NCBITaxon:9606 | `NR4A3` | HGNC:7982 / NCBI Gene 8013 | — |
| *Mus musculus* | NCBITaxon:10090 | `Nr4a3` | MGI:1352457 | 9 matched |
| *Rattus norvegicus* | NCBITaxon:10116 | `Nr4a3` | RGD:61882 | 9 matched |
| *Danio rerio* | NCBITaxon:7955 | `nr4a3` | ZFIN:ZDB-GENE-070824-4 | 7 matched |
| *Xenopus tropicalis* | NCBITaxon:8364 | `nr4a3` | Xenbase:XB-GENE-493441 | 8 matched |
| *Xenopus laevis* | NCBITaxon:8355 | `nr4a3.L` | Xenbase:XB-GENE-17332812 | 1 matched |
| *Drosophila melanogaster* | NCBITaxon:7227 | `Hr38` | FB:FBgn0014859 | 6 matched |
| *Caenorhabditis elegans* | NCBITaxon:6239 | `nhr-6` | WB:WBGene00003605 | 8 matched |

*Note: NCBITaxon IDs are the standard identifiers for these species; the Alliance response returned species names rather than taxon CURIEs, so these specific numeric IDs were not independently re-retrieved in this session.*

Mouse `Nr4a3` maps to **Chr 4:48,045,153–48,086,447 bp, forward strand (26.07 cM, cytoband B2)**, with the human ortholog on 9q31.1 ([MGI:1352457](https://www.informatics.jax.org/marker/MGI:1352457)).

### Natural disease in other species

**No naturally occurring EMC is documented in any non-human species in the sources retrieved.** An OMIA search for `NR4A3` returned no matching phene entries for NR4A3 or for myxoid chondrosarcoma in any animal species. A targeted search for canine/feline EMC with NR4A3 returned only human literature.

**Caveat on interpretation:** the OMIA search interface returned a broad unfiltered listing rather than a clean negative, so this should be read as "no entry found by this query" rather than a definitive catalogue-level absence. It is biologically plausible that EMC-like myxoid sarcomas occur in companion animals without having been molecularly characterised — the sarcoma fusion landscape of veterinary species is far less studied than the human one.

**Breed (VBO):** **not applicable** — no breed predisposition can be stated in the absence of documented natural disease.

### Comparative biology

- **Evolutionary conservation of the gene:** very high — orthologs span mammals, fish, amphibians, insects (`Hr38`) and nematodes (`nhr-6`), indicating NR4A3 is an ancient immediate-early nuclear receptor (consistent with Maxwell MA, *Nucl Recept Signal* 2006, PMID 16604165, describing the NR4A subgroup as "early response genes" induced by "fatty acids, stress, growth factors, cytokines, peptide hormones").
- **Conservation of the disease mechanism:** **not conserved as a disease.** The pathogenic lesion is a *human-specific chromosomal rearrangement event*, not a conserved pathway defect. The partner genes (`EWSR1`, `TAF15`, `FUS`) are the human FET family; equivalent spontaneous fusions have not been described in animals.
- **Comparative pathology:** no cross-species comparison possible given the absence of documented animal cases.

### Transmission

- **Zoonotic potential:** **none.** EMC is a non-transmissible somatic neoplasm.
- **Cross-species susceptibility:** **not applicable.**

---

## 15. Model Organisms

### 15.1 Cell lines — the dominant model system for EMC

Four EMC cell lines are catalogued in **Cellosaurus** ([API query](https://api.cellosaurus.org/search/cell-line?q=extraskeletal+myxoid+chondrosarcoma)):

| Line | Cellosaurus | Sex | Age | Primary site |
|---|---|---|---|---|
| **H-EMC-SS** | **CVCL_1238** | Female | 77 y | (classic, long-established line) |
| **USZ20-EMC1** | **CVCL_C6MX** | Female | 54 y | leg / thigh / foot / muscle (sites listed collectively) |
| **USZ22-EMC2** | **CVCL_C6MY** | Male | 68 y | as above |
| **NCC-EMC1-C1** | **CVCL_F6LL** | Female | 60 y | as above |

**USZ20-EMC1 and USZ22-EMC2** — Bangerter JL, Harnisch KJ, Chen Y, Hagedorn C, Planas-Paz L, Pauli C, *Hum Cell* 2023;36(1):446-455, **PMID 36316541**:

> "The molecular consequences of the NR4A3 gene fusions are not yet fully elucidated as well-characterized ex vivo cell models for EMC are lacking… We established two novel EMC ex vivo models (USZ20-EMC1 and USZ22-EMC2) for functional testing and research purposes… maintained as sarco-sphere cell models for several months in culture. The cells were molecularly characterized using DNA sequencing and methylation profiling. Both cell models represent their native tumor tissue as confirmed by histomorphology and their molecular profiles… Using a functional screening approach, novel anti-cancer drug sensitivities including potential synergistic combinations were identified."

**NCC-EMC1-C1** — Iwata S, Noguchi R, Osaki J et al., *Hum Cell* 2025;38(4), **PMID 40580361**:

> "NCC-EMC1-C1 cells exhibited constant proliferation in monolayer culture, spheroid formation in low-attachment plates, and migration. High-throughput screening of 221 anticancer drugs using NCC-EMC1-C1 identified three candidates, brigatinib, panobinostat, and romidepsin, that demonstrated low IC50 values… NCC-EMC1-C1 is a valuable tool for preclinical and basic research on EMC."

### 15.2 Engineered in vitro systems

**tBJ/ER transformed human fibroblasts expressing either `EWSR1::NR4A3` or `TAF15::NR4A3`** — the key mechanistic model (PMID 31020999). Used alongside RNA-seq of 12 primary tumours to establish the semaphorin/axon-guidance switch, with ChAP-qPCR demonstrating differential `SEMA3C` promoter binding and soft-agar assays showing TAF15-fusion cells form "significantly more and larger colonies." **This is the single most informative functional model of fusion-partner-specific biology in EMC.**

Transient transfection/reporter and band-shift systems were used to establish `PPARG` promoter transactivation by EWSR1/NR4A3, and to show that a C-terminally truncated native NR4A3 isoform "may negatively regulate the activity of the fusion protein on the PPARG promoter" (PMID 18855877) — a useful autoregulatory model.

### 15.3 Mouse models

**Critical distinction: no fusion-driven mouse model of EMC was retrieved.** A targeted search for EWS-NR4A3/EWS-CHN transgenic mouse models returned no such model; the search explicitly noted it "did not find detailed information about transgenic mouse models specifically designed to study EWS-NR4A3-driven tumorigenesis." **This is a major gap in the EMC model landscape** — unlike Ewing sarcoma and synovial sarcoma, EMC lacks a genetically engineered mouse model, and no patient-derived xenograft was identified in this session either.

What **does** exist is a well-developed set of **`Nr4a3` loss-of-function mice**, which inform normal gene function rather than EMC tumorigenesis. From [MGI:1352457](https://www.informatics.jax.org/marker/MGI:1352457):

- **15 total documented mutations**: 9 endonuclease-mediated, 6 targeted knockouts; **55 strains/lines available through IMSR**.
- **Phenotypes (22 distinct annotations):**
  - Defective semicircular canals in the inner ear with **bidirectional circling behaviour**;
  - "**embryonic lethality with impaired cell migration during gastrulation**" (one null allele) — mechanistically interesting given NR4A3's GO annotation **GO:0007369 (gastrulation)**;
  - Decreased B-cell apoptosis and increased proliferation following antigen stimulation;
  - Additional growth, nervous-system and hearing/vestibular phenotypes.

**Phenotype recapitulation assessment:** `Nr4a3`-null mice recapitulate **none** of the EMC tumour phenotype. This is expected and informative: EMC is driven by a **gain-of-function chimera**, not by NR4A3 loss, so knockouts model the wrong direction of perturbation. The models are nonetheless valuable for understanding what wild-type NR4A3 normally does (vestibular development, gastrulation-stage cell migration, lymphocyte homeostasis) and therefore which normal programmes the chimera hijacks.

### 15.4 Other model systems

- **Invertebrate models:** orthologs exist (`Hr38` in *Drosophila*, `nhr-6` in *C. elegans*) but **no EMC disease model** has been built in them.
- **Zebrafish:** `nr4a3` ortholog exists (ZFIN:ZDB-GENE-070824-4); **no EMC model retrieved.**
- **Organoids:** no EMC-specific organoid reported; patient-derived sarcoma organoids are an emerging general platform (Xu S, Tan S, Guo L, *Cancers* 2023;15(17):4339, **PMID 37686615**).
- **iPSC models:** **none retrieved.**
- **Induced models (chemical, surgical, radiation):** **none** — consistent with the absence of any known environmental cause.

### 15.5 Model limitations and research applications

**Applications currently supported by available models:**
- Fusion-partner-specific transcriptional biology and the semaphorin/axon-guidance switch (tBJ/ER system, PMID 31020999);
- Target-gene identification and promoter-level transactivation (PMID 18855877);
- High-throughput drug screening and synergy discovery (PMID 40580361; PMID 36316541);
- Methylation-profile and molecular-fidelity validation of models against native tumour (PMID 36316541).

**What cannot currently be studied:**
- Tumour initiation from a defined cell of origin — **the cell of origin remains unidentified**, and no model recapitulates transformation;
- In vivo tumour growth, metastasis to lung, and the characteristic myxoid stroma — requires a GEMM or PDX that does not exist;
- Immune microenvironment biology — all four cell lines are ex vivo; no syngeneic immunocompetent model exists, which blocks testing of the immunotherapy hypothesis raised by PMID 42465974;
- Fusion-partner-dependent drug resistance in vivo (currently inferred only from clinical correlation).

**Resources:** Cellosaurus (CVCL_1238, CVCL_C6MX, CVCL_C6MY, CVCL_F6LL); MGI (MGI:1352457) and IMSR for `Nr4a3` mouse lines; RGD:61882; ZFIN:ZDB-GENE-070824-4; Alliance of Genome Resources for orthology.

---

## Appendix A — Consolidated ontology term suggestions

| Concept | CURIE + label | Verified in this session |
|---|---|---|
| The disease | **MONDO:0012825 (extraskeletal myxoid chondrosarcoma)** | OLS4 |
| The disease (NCI Thesaurus) | **NCIT:C27502 (Extraskeletal Myxoid Chondrosarcoma)** | OLS4 |
| Causal gene | **HGNC:7982 (NR4A3)** | HGNC REST |
| Phenotype — chondrosarcoma | **HP:0006765 (Chondrosarcoma)** | OLS4 + HPO annotation |
| Phenotype — somatic origin | **HP:0001442 (Typified by somatic mosaicism)** | HPO annotation |
| Phenotype — soft tissue mass | **HP:0031459 (Soft tissue neoplasm)** | OLS4 |
| Phenotype — sarcoma | **HP:0030448 (Soft tissue sarcoma)**; **HP:0100242 (Sarcoma)** | OLS4 |
| Phenotype — skeletal neoplasm (rare osseous EMC) | **HP:0010622 (Neoplasm of the skeletal system)** | OLS4 |
| Anatomy — thigh | **UBERON:0000376 (hindlimb stylopod)** | OLS4 |
| Anatomy — connective tissue | **UBERON:0002384 (connective tissue)** | OLS4 |
| Anatomy — metastatic organ | **UBERON:0002048 (lung)** | OLS4 |
| Cell type (morphological descriptor) | **CL:0000058 (chondroblast)** | OLS4 |
| Cell type (presumed precursor compartment) | **CL:0000134 (mesenchymal stem cell)** | OLS4 |
| Mechanism — transcription | **GO:0003700 (DNA-binding transcription factor activity)** | OLS4 (exact label verified) |
| Mechanism — transcription | **GO:0045944 (positive regulation of transcription by RNA polymerase II)** | OLS4 (exact label verified) |
| Mechanism — DNA binding | **GO:0043565 (sequence-specific DNA binding)**; **GO:0008270 (zinc ion binding)** | QuickGO |
| Mechanism — coactivator recruitment | **GO:0035035 (histone acetyltransferase binding)** | QuickGO |
| Mechanism — fusion-specific switch | **GO:0007411 (axon guidance)**; **GO:0071526 (semaphorin-plexin signaling pathway)** | OLS4 (exact labels verified) |
| Mechanism — downstream nuclear receptor | **GO:0045444 (fat cell differentiation)**; **GO:0030522 (intracellular receptor signaling pathway)** | QuickGO |
| Diagnostic intervention | **NCIT:C17563 (Fluorescence In Situ Hybridization)** | OLS4 |
| Treatment — surgery | **NCIT:C94441 (Wide Local Excision)**; **NCIT:C94461 (Metastasectomy)**; **NCIT:C157965 (Pulmonary Metastasectomy)**; **NCIT:C94450 (Complete Metastasectomy)** | OLS4 |
| Treatment — radiotherapy | **NCIT:C15313 (Radiation Therapy)** | OLS4 |
| Treatment — pazopanib | **NCIT:C74547 (Pazopanib)**; **CHEBI:71219 (pazopanib)** | OLS4 |
| Treatment — trabectedin | **NCIT:C1691 (Trabectedin)**; **CHEBI:84050 (trabectedin)** | OLS4 |
| Treatment — doxorubicin | **NCIT:C456 (Doxorubicin)**; **CHEBI:28748 (doxorubicin)** | OLS4 |
| Treatment — ifosfamide | **NCIT:C564 (Ifosfamide)**; **CHEBI:5864 (ifosfamide)** | OLS4 |
| Treatment — sunitinib | **NCIT:C71622 (Sunitinib)**; **CHEBI:38940 (sunitinib)** | OLS4 |
| Model species | *Mus musculus* `Nr4a3` **MGI:1352457**; *Rattus* **RGD:61882**; *Danio* **ZFIN:ZDB-GENE-070824-4** | Alliance / MGI |

---

## Appendix B — Key evidence table (PMID, type, core claim)

| PMID | Citation | Evidence type | Core contribution |
|---|---|---|---|
| 8634690 | Labelle Y et al., *Hum Mol Genet* 1995 | Human molecular | Discovery of EWS-TEC(NR4A3) fusion from t(9;22) |
| 9060841 | Brody RI et al., *Am J Pathol* 1997;150:1049-58 | Human molecular | EWS/CHN in 6/8 EMC, absent in other chondrosarcomas |
| 10602519 | Panagopoulos I et al., *Oncogene* 1999;18:7594-8 | Human molecular | TAF15(RBP56)::NR4A3 from t(9;17); FET partners "pathogenetically equivalent" |
| 16604165 | Maxwell MA, *Nucl Recept Signal* 2006 | Review | NR4A subgroup as immediate-early response genes |
| 18855877 | Filion C et al., *J Pathol* 2009;217:83-93 | Human + in vitro | `PPARG` and `NDRG2` as EWSR1/NR4A3 targets; truncated NR4A3 isoform antagonises the fusion |
| 21197473 | Kovar H, *Sarcoma* 2011 | Review | FET family normal and aberrant function |
| 24746215 | Agaram NP et al., *Hum Pathol* 2014;45:1084-91 | Human clinicopathological | Variant fusions → rhabdoid phenotype, high grade; TAF15 43% died vs EWSR1 6% |
| 26684580 | Mertens F et al., *Genes Chromosomes Cancer* 2016 | Review | Soft-tissue fusions create deregulated transcription factors |
| 28423517 | Davis EJ et al., *Oncotarget* 2017;8:21770-7 | Human NGS | Quiet genome beyond the fusion; RET overexpression |
| 29327709 | Yoshida A et al., *Mod Pathol* 2018;31:744-52 | Human IHC | INSM1 positive in 28/31 (90%) EMC vs negative in 94% of 187 mimics |
| 31020999 | Brenca M et al., *J Pathol* 2019;249:90-101 | Human + in vitro | **Semaphorin/axon-guidance switch** distinguishing EWSR1 vs TAF15 fusions |
| 31331701 | Stacchiotti S et al., *Lancet Oncol* 2019;20:1252-62 | Prospective phase 2 (NCT02066285) | Pazopanib ORR 18%, median PFS 19 months |
| 31414988 | Vargas AC et al., *Am J Surg Pathol* 2019;43:1726-8 | Human IHC (Letter) | NR4A3 IHC lacks sensitivity — not a substitute for FISH |
| 32612944 | Chiusole B et al., *Front Oncol* 2020;10:828 | Retrospective, n=59 | Median OS 180 mo; R0 LR 7.6% vs R1 41.6%; drug holidays |
| 32856598 | Wagner MJ et al., *Cancer Epidemiol Biomarkers Prev* 2020;29:2351-7 | SEER 1973–2016 | 791 cases; surgery benefits OS; no chemo/RT OS benefit |
| 32967265 | Stacchiotti S et al., *Cancers* 2020;12:2703 | Comprehensive review | State of the art: biology, WHO reclassification, antiangiogenics |
| 35144048 | Brown JM et al., *Cancer Treat Res Commun* 2022;31:100530 | SEER 2004–2015 | 270 cases; 5-y OS 76.5%; adverse factors |
| 35932215 | Ngo C et al., *Genes Chromosomes Cancer* 2023;62:52-6 | Human molecular | Novel `LSM14A::NR4A3` fusion |
| 36316541 | Bangerter JL et al., *Hum Cell* 2023;36:446-55 | In vitro model | USZ20-EMC1 / USZ22-EMC2 ex vivo models + methylation profiling |
| 36563884 | Lenz J et al., *Hum Pathol* 2023;134:19-29 | Human IHC/molecular | INSM1 utility "rather low"; pseudopapillary non-EWSR1 variants |
| 36948401 | Huang SC et al., *Mod Pathol* 2023;36:100161 | Human, n=58 | EWSR1 79% / TAF15 16% / TCF12 3%; only size and metastasis independent |
| 37921028 | Miettinen M et al., *Am J Surg Pathol* 2024;48:112-22 | Diagnostic | Sarcoma DNA methylation classifier utility |
| 39256245 | Kandoussi AE et al., *Skeletal Radiol* 2025;54:959-66 | Imaging, n=30 | T2 hyperintense 14/14; **no mineralisation on XR/CT** |
| 40580361 | Iwata S et al., *Hum Cell* 2025;38(4) | In vitro model | NCC-EMC1-C1; brigatinib/panobinostat/romidepsin hits |
| 40828003 | Suemitsu Y et al., *Genes Chromosomes Cancer* 2025;64:e70076 | Human NGS, n=18 | TMB 0–2; only TP53 recurrent; ≥1 SGA → worse DFS (p=0.022) and OS (p=0.014) |
| 40885991 | Masunaga T et al., *J Orthop Surg Res* 2025;20:805 | Retrospective, n=171 | R1/R2 margin drives LR; RT and chemo of limited effectiveness |
| 41055792 | Remiszewski P et al., *J Cancer Res Clin Oncol* 2025;151:283 | Comprehensive review | Pathogenesis-to-bedside synthesis; FISH as single-assay solution |
| 41074947 | Ashburner G et al., *Skeletal Radiol* 2026;55:425-38 | Imaging, n=44 | 86% lower limb, 82% deep; solid enhancement ↔ metastatic disease |
| 41321774 | Carroll HK et al., *Rare Tumors* 2025;17 | Case report | First reported spontaneous regression of EMC lung metastases |
| 41476450 | Wang H et al., *Oncol Lett* 2026;31:84 | Case report | Intracranial EMC in adolescent; INI1 loss, Ki-67 80% |
| 42465974 | Chaiboonchoe A et al., *PeerJ* 2026;14:e21497 | Transcriptomic/spatial, n=12 | PXN/TYMS/H1FX candidate signature; immune microenvironment heterogeneity |
| 38734790 | Hayes AJ et al., *Br J Cancer* 2025;132:11-31 | Guideline | UK soft-tissue sarcoma management standards |

---

## Appendix C — Explicit evidence gaps for knowledge-base curation

1. **HPO annotation is critically thin** — only 2 terms for OMIM:612237. The clinically dominant phenotypes (deep soft-tissue mass, pain, pulmonary metastasis, local recurrence) are unannotated.
2. **No quality-of-life data** of any kind specific to EMC (no EQ-5D, SF-36, PROMIS).
3. **No genetically engineered mouse model and no PDX** — the most consequential gap in EMC translational research.
4. **No proteomics, metabolomics or lipidomics dataset.**
5. **No single-cell or true spatial-transcriptomic study**; spatial immune data rest on n=2.
6. **No CRISPR/RNAi functional genomics screen.**
7. **Cell of origin unresolved** — "uncertain differentiation" is a genuine, not nominal, designation; neuroendocrine evidence (INSM1) competes with the historical chondroblastic descriptor.
8. **No documented natural disease in any non-human species** (OMIA negative).
9. **Only one disease-specific prospective trial ever conducted** (NCT02066285, n=26) — all other therapeutic evidence is retrospective or registry-based, and registry analyses of chemo/RT are heavily confounded by indication.
10. **OMIM full entry text could not be retrieved** in this session (HTTP 403); OMIM-derived statements here are cross-validated through MONDO, Orphanet/Orphadata and KEGG rather than quoted from the OMIM record.

---

**Sources:**
- [MONDO:0012825 — EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012825)
- [Orphanet ORPHA:209916 — Orphadata cross-referencing API](https://api.orphadata.com/rd-cross-referencing/orphacodes/209916?lang=en)
- [HGNC:7982 NR4A3 — genenames.org REST](https://rest.genenames.org/fetch/symbol/NR4A3)
- [NCBI Gene 8013 (NR4A3) — eutils esummary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=8013&retmode=json)
- [HPO annotations for OMIM:612237 — ontology.jax.org](https://ontology.jax.org/api/network/annotation/OMIM:612237)
- [KEGG DISEASE H00053](https://www.genome.jp/dbget-bin/www_bget?H00053)
- [QuickGO annotations for UniProtKB:Q92570](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB:Q92570)
- [Cellosaurus — EMC cell lines](https://api.cellosaurus.org/search/cell-line?q=extraskeletal+myxoid+chondrosarcoma)
- [MGI:1352457 — mouse Nr4a3](https://www.informatics.jax.org/marker/MGI:1352457)
- [Alliance of Genome Resources — NR4A3 orthologs](https://www.alliancegenome.org/api/gene/HGNC:7982/orthologs)
- [ClinicalTrials.gov API — EMC studies](https://clinicaltrials.gov/api/v2/studies?query.cond=extraskeletal+myxoid+chondrosarcoma)
- [Agaram et al. 2014, PMC4015728 (PMID 24746215)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/)
- [Brenca et al. 2019, PMC6766969 (PMID 31020999)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6766969/)
- [Stacchiotti et al. 2020, PMC7563993 (PMID 32967265)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/)
- [Chiusole et al. 2020, PMC7308468 / Front Oncol 10:828 (PMID 32612944)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/)
- [Remiszewski et al. 2025, J Cancer Res Clin Oncol (PMID 41055792)](https://link.springer.com/article/10.1007/s00432-025-06316-5)
- [Europe PMC REST API — abstracts for PMIDs 31331701, 36948401, 36563884, 29327709, 31414988, 18855877, 28423517, 32856598, 35144048, 40828003, 40885991, 41074947, 39256245, 35932215, 36316541, 40580361, 41321774, 41476450, 42465974](https://www.ebi.ac.uk/europepmc/webservices/rest/)
- [Wagner et al. 2020, Cancer Epidemiol Biomarkers Prev (PMID 32856598)](https://pubmed.ncbi.nlm.nih.gov/32856598/)
- [Huang et al. 2023, Modern Pathology (PMID 36948401)](https://www.modernpathology.org/article/S0893-3952(23)00066-2/fulltext)
- [Lenz et al. 2023, Hum Pathol (PMID 36563884)](https://pubmed.ncbi.nlm.nih.gov/36563884/)
- [Davis et al. 2017, Oncotarget (PMID 28423517)](https://www.oncotarget.com/article/15568/text/)
- [Iwata et al. 2025, Hum Cell (PMID 40580361)](https://link.springer.com/article/10.1007/s13577-025-01250-7)
- [Kandoussi et al. 2025, Skeletal Radiol (PMID 39256245)](https://link.springer.com/article/10.1007/s00256-024-04800-6)
- [Masunaga et al. 2025, J Orthop Surg Res (PMID 40885991)](https://josr-online.biomedcentral.com/articles/10.1186/s13018-025-06245-6)
- [NCIT:C27502 — EBI OLS4](https://www.ebi.ac.uk/ols4/api/search?q=C27502&ontology=ncit)
- [OMIM 612237 entry (page returned HTTP 403; referenced via search index)](https://omim.org/entry/612237)
- [OMIM 600542 — NR4A3](https://omim.org/entry/600542)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 49 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 39 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 29 |
| References weighed for topical relevance | 49 |
| On topic | 29 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:32967265` *(abstract only)*: "virtually never seen"
  - Text part not found as substring: 'virtually never seen' (note: only abstract available for PMID:32967265, full text may contain this excerpt)
- `PMID:24746215` *(abstract only)*: "all tumors harbored NR4A3 rearrangements, the pathognomonic genetic hallmark of EMC"
  - closest text in source: "Extraskeletal myxoid chondrosarcomas (EMC) are rare soft tissue sarcomas with distinctive histology and uncertain histogenesis, characterized by Ewing sarcoma breakpoint region 1-nuclear receptor subfamily 4, group A, member 3 (EWSR1-NR4A3) fusion in 75% of the cases"
- `PMID:31331701` *(abstract only)*: "TAF15-NR4A3 cases showed poor response"
  - closest text in source: "In this cohort, adult patients (aged ≥18 years) with a diagnosis of NR4A3-translocated, metastatic, or unresectable extraskeletal myxoid chondrosarcoma, who had Response Evaluation Criteria in Solid Tumors (RECIST) progression in the previous 6 months, and had an Eastern Cooperative Oncology Group performance status of 0-2, were enrolled at 11 study sites of the Spanish, Italian, and French sarcoma groups"
- `PMID:32967265` *(abstract only)*: "TAF15-NR4A3 cases showed poor response"
  - closest text in source: "Although EMC biology is still poorly defined, recent studies have started shedding light on the specific contribution of NR4A3 chimeric proteins to EMC pathogenesis and clinical outcome"
- `PMID:32967265` *(abstract only)*: "all patients who responded showed the EWSR1-NR4A3 fusion gene whilst no activity was observed in the two TAF15-NR4A3-positive patients"
  - closest text in source: "EMC is marked by a translocation involving the NR4A3 gene, which can be fused in-frame with different partners, most often EWSR1 or TAF1"
- `PMID:32967265` *(abstract only)*: "an enlarged, deep-seated soft tissue mass, accompanied by pain and tenderness"
  - closest text in source: "Extraskeletal myxoid chondrosarcoma (EMC) is an ultra-rare mesenchymal neoplasm with uncertain differentiation, which arises mostly in the deep soft tissue of proximal extremities and limb girdles"
- `PMID:41055792` *(abstract only)*: "slow-growing, deep-seated soft tissue mass, which may be accompanied by pain and tenderness"
  - closest text in source: "It typically arises in the deep soft tissues of the proximal lower limb, particularly the thigh"
- `PMID:32967265` *(abstract only)*: "can cause functional impairment"
  - Text part not found as substring: 'can cause functional impairment' (note: only abstract available for PMID:32967265, full text may contain this excerpt)
- `PMID:32967265` *(abstract only)*: "lymph node involvements seen more often than in other soft tissue sarcoma subtypes"
  - closest text in source: "In advanced cases, besides the standard chemotherapy currently used for soft tissue sarcoma, antiangiogenic agents have recently shown promising activity"
- `PMID:32967265` *(abstract only)*: "NR4A3 breaks in proximity to the ATG start site and translocates, with its whole coding sequence, downstream of the partner gene that … contributes with a strong promoter and part of the N-terminus"
  - closest text in source: "EMC is marked by a translocation involving the NR4A3 gene, which can be fused in-frame with different partners, most often EWSR1 or TAF1"
- `PMID:32967265` *(abstract only)*: "a very low mutation burden with no recurrent gene mutation pattern"
  - closest text in source: "EMC is marked by a translocation involving the NR4A3 gene, which can be fused in-frame with different partners, most often EWSR1 or TAF1"
- `PMID:41055792` *(abstract only)*: "cords, clusters and trabeculae of polygonal to oval neoplastic cells arranged within a rich myxoid matrix"
  - closest text in source: "Extraskeletal myxoid chondrosarcoma (EMC) is characterised by recurrent NR4A3 gene rearrangements, most commonly EWSR1::NR4A3, and accounts for approximately 1-3% of soft-tissue sarcomas (STS)"
- `PMID:39256245` *(abstract only)*: "a consequence of the high water content within the myxoid matrix"
  - closest text in source: "On MRI, tumors were typically hyperintense on T2-weighted sequences (14/14; 100%) and had a chondroid matrix appearance (12/14; 85.7%)"
- `PMID:32967265` *(abstract only)*: "EMC, although indolent, tends to become more aggressive throughout its natural history"
  - closest text in source: "Although EMC biology is still poorly defined, recent studies have started shedding light on the specific contribution of NR4A3 chimeric proteins to EMC pathogenesis and clinical outcome"
- `PMID:41055792` *(abstract only)*: "unplanned excision is associated with worse outcomes and usually mandates wide re-excision"
  - closest text in source: "For localised disease, complete surgical excision remains the cornerstone of treatment"
- `PMID:41055792` *(abstract only)*: "mapping of fascial planes and neurovascular relationships"
  - Text part not found as substring: 'mapping of fascial planes and neurovascular relationships' (note: only abstract available for PMID:41055792, full text may contain this excerpt)
- `PMID:41055792` *(abstract only)*: "not particularly effective in the diagnosis and staging of EMC"
  - closest text in source: "It typically arises in the deep soft tissues of the proximal lower limb, particularly the thigh"
- `PMID:32967265` *(abstract only)*: "an abundant hypo-cellular myxoid matrix and interconnecting cords of uniform neoplastic cells with a common spindle cell differentiation"
  - closest text in source: "Extraskeletal myxoid chondrosarcoma (EMC) is an ultra-rare mesenchymal neoplasm with uncertain differentiation, which arises mostly in the deep soft tissue of proximal extremities and limb girdles"
- `PMID:35144048` *(abstract only)*: "survival may be worse than previously documented"
  - closest text in source: "The findings of this study suggest the overall survival may be worse than previously reported, and poor prognostic factors are those associated with worse survival in other soft tissue sarcomas, including high histologic grade, older age, larger tumor size, and lack of wide resection"
- `PMID:36948401` *(abstract only)*: "only size and metastasis remained independent prognostic factors"
  - closest text in source: "Size >10 cm, moderate-to-severe nuclear pleomorphism, metastasis at presentation, TAF15::NR4A3 fusion, and the administration of chemotherapy portended shorter univariate disease-specific survival, whereas only size >10 cm (P = .004) and metastasis at presentation (P = .032) remained prognostically independent"
- `PMID:32856598` *(abstract only)*: "chemotherapy and radiotherapy associated with inferior outcomes"
  - closest text in source: "In univariate analysis with LRD, surgery correlated with superior OS [HR = 0.27; 95% confidence interval (CI), 0.16-0.47]; chemotherapy and radiotherapy associated with inferior OS (HR = 1.90; 95% CI, 1.11-3.27 and HR = 1.45; 95% CI, 1.03-2.06, respectively)"
- `PMID:41055792` *(abstract only)*: "Wide local resection with negative microscopic margins remains the standard treatment"
  - closest text in source: "For localised disease, complete surgical excision remains the cornerstone of treatment"
- `PMID:40885991` *(abstract only)*: "demonstrate limited effectiveness in improving outcomes"
  - closest text in source: "Chemotherapy has a limited effect on improving survival."
- `PMID:32967265` *(abstract only)*: "No data are available to support the use of (neo)adjuvant chemotherapy in EMC"
  - closest text in source: "The aim of this review is to provide the state of the art of treatment for localized and advanced disease, with a focus on pharmacological treatments available for EMC"
- `PMID:41055792` *(abstract only)*: "no complete pathological responses"
  - Text part not found as substring: 'no complete pathological responses' (note: only abstract available for PMID:41055792, full text may contain this excerpt)
- `PMID:32967265` *(abstract only)*: "all patients who responded showed the EWSR1-NR4A3 fusion gene whilst no activity was observed in the two TAF15-NR4A3-positive patients"
  - closest text in source: "EMC is marked by a translocation involving the NR4A3 gene, which can be fused in-frame with different partners, most often EWSR1 or TAF1"
- `PMID:32967265` *(abstract only)*: "prevents attribution of benefit from nivolumab alone"
  - Text part not found as substring: 'prevents attribution of benefit from nivolumab alone' (note: only abstract available for PMID:32967265, full text may contain this excerpt)
- `PMID:41055792` *(abstract only)*: "Watchful waiting [is] appropriate for indolent, asymptomatic metastatic disease"
  - closest text in source: "Overall survival (OS) reflects the typically indolent yet metastatic course: 5-year OS 66-88%, and 10-year disease-specific survival approximately 85%"
- `PMID:32967265` *(abstract only)*: "no data are available to support the use of (neo)adjuvant chemotherapy in EMC"
  - closest text in source: "The aim of this review is to provide the state of the art of treatment for localized and advanced disease, with a focus on pharmacological treatments available for EMC"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 52 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 44 |
| Terms named correctly | 42 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012825` (10 mentions) - the report calls it "if available", "extraskeletal myxoid chondrosarcoma", "EBI OLS4"; MONDO calls it **extraskeletal myxoid chondrosarcoma**
- `NCIT:C27502` (4 mentions) - the report calls it "Extraskeletal Myxoid Chondrosarcoma", "EBI OLS4"; NCIT calls it **Extraskeletal Myxoid Chondrosarcoma**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0012825` - called "if available", "extraskeletal myxoid chondrosarcoma", "EBI OLS4"
- `ORPHA:209916` - called "Orphanet", "Orphadata cross-referencing API"
- `NCIT:C27502` - called "Extraskeletal Myxoid Chondrosarcoma", "EBI OLS4"
- `MGI:1352457` - called "Nr4a3", "mouse Nr4a3"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:612237` (11 mentions), reported as "ontology.jax.org"
- `ORPHA:209916` (3 mentions), reported as "Orphanet", "Orphadata cross-referencing API"
- `DOID:6496` (1 mention), reported as "DOID"
- `UniProtKB:Q92570` (4 mentions)
- `MGI:1352457` (9 mentions), reported as "Nr4a3", "mouse Nr4a3"
- `RGD:61882` (3 mentions), reported as "Nr4a3"
