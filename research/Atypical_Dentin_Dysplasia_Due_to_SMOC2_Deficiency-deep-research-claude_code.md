---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T16:25:52.483925'
end_time: '2026-12-23T16:36:24.603592'
duration_seconds: 632.12
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Atypical Dentin Dysplasia Due to SMOC2 Deficiency
  mondo_id: MONDO:0017819
  category: Mendelian
  causal_genes: SMOC2
  omim_id: OMIM:125400
  synonyms: dentin dysplasia, type IA; dentin dysplasia type 1 with microdontia and
    shape anomalies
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
  - claude-opus-5-6
  web_search_requests: 12
  num_turns: 35
  total_cost_usd: 1.9789901649999997
  session_id: 2c6061fb-a877-4096-a001-29d107798c3a
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 227
  retrieval_calls: 223
  assistant_text_blocks: 5
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 53
reference_validation:
  total_references: 59
  verified: 51
  not_found: 8
  unverifiable: 0
  confabulation_rate: 0.136
  quotes_checked: 21
  quotes_valid: 11
  quotes_unsupported: 10
  unsupported_quote_references:
  - PMID:32908163
  - PMID:29575674
  - PMID:37629767
  - PMID:22152679
  - PMID:20205797
  quotes_not_checkable: 1
  relevance_assessed: 51
  on_topic: 20
  off_topic: 1
  off_topic_references:
  - GEO:GSE171213
  unresolved_references:
  - DOI:10.1038/s42003-021-02717-7
  - DOI:10.1155/2023/5915988
  - DOI:10.1016/j.job.2026.100738
  - DOI:10.1002/dvdy.24164
  - DOI:10.3760/cma.j.cn112144-20220901-00471
  - DOI:10.1111/cge.14184
  - DOI:10.7518/hxkq.2025184
  - DOI:10.3389/fcell.2024.1474966
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 76
  verified: 68
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 43
  labels_matching: 43
  not_configured: 3
  not_configured_terms:
  - ORPHA:314721
  - DOID:0070704
  - OMIM:125400
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Atypical Dentin Dysplasia Due to SMOC2 Deficiency
- **MONDO ID:** MONDO:0017819 (if available)
- **Causal gene(s):** SMOC2
- **OMIM:** OMIM:125400
- **Synonyms:** dentin dysplasia, type IA; dentin dysplasia type 1 with microdontia and shape anomalies
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Atypical Dentin Dysplasia Due to SMOC2 Deficiency** covering all of the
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

## Results

I read all 14 PubMed records and the Nature Communications abstract (PMC12660891), but the full-text sources for that paper did not give me the molar or mechanism details you asked for (see the last section). Quotes are verbatim from the PubMed abstracts, all under 125 characters.

### Batch 1

**1. PMID 41309624**
- Chen Z (co-first Cai M), 2025, *Nat Commun* 16(1):10676, DOI 10.1038/s41467-025-65705-z
- No numbers in the abstract. Smoc2+ incisor MSCs establish identity and quiescence between E14.5 and E16.5. Smoc1/2 disrupt canonical WNT ligand binding to glypican, which is needed to carry hydrophobic WNT ligands in the niche.
- Quotes: "establish their identity and quiescence between E14.5 and E16.5"; "They function by disrupting the binding between canonical WNT ligands and glypican"

**2. PMID 34667264**
- Takahata Y, 2021, *Commun Biol* 4(1):1199, DOI 10.1038/s42003-021-02717-7
- No numbers. Smoc1 KO: no fibula. Smoc2 KO: mild craniofacial phenotypes. Smoc1/2 double KO (DKO): no skull, shortened tibiae, no fibulae, and impaired late endochondral ossification.
- Quotes: "Smoc2 KO mice had mild craniofacial phenotypes"; "Smoc1 and Smoc2 double KO (DKO) mice manifested no skull, shortened tibiae, and no fibulae"; "Smoc1 and Smoc2 function as novel targets for Runx2"

**3. PMID 29897942**
- Peeters T, 2018, *PLoS One* 13(6):e0198104, DOI 10.1371/journal.pone.0198104
- No numbers. In MC3T3-E1 cells, SMOC2 overexpression inhibited osteogenic differentiation and mineralization. Knockdown had no effect on mineralization. Extracellular calcium supplementation rescued the inhibition. Results were validated in human periosteal cells and transdifferentiated HUVECs.
- Quotes: "SMOC2 inhibits osteogenic differentiation and extracellular matrix mineralization"; "Stable Smoc2 knockdown in these cells had no effect on mineralization"

**4. PMID 36698376**
- He WG, 2023, *Stem Cells Int* 2023:5915988, DOI 10.1155/2023/5915988
- No numbers. In mouse embryonic fibroblasts, SMOC2 potentiated BMP9-induced osteogenesis via FAK/PI3K/AKT. SMOC2 interacts with integrin β1.
- Quotes: "exogenous SMOC2 expression potentiated BMP9-induced osteogenic markers"; "SMOC2 can promote BMP9-induced osteogenic differentiation by enhancing the FAK/PI3K/AKT pathway"

**5. PMID 28552356**
- Marchant TW, 2017, *Curr Biol* 27(11):1573-1584.e6, DOI 10.1016/j.cub.2017.04.057
- Morphometrics of 374 dogs. A 188-kb critical interval containing SMOC2. A retrotransposon in an intron promotes cryptic splicing and drastically reduces SMOC2 expression in brachycephalic dogs. The haplotype accounts for 36% of facial length variation.
- Quotes: "accounting for 36% of facial length variation in the dogs we tested"; "An intronic, transposable element within SMOC2 promotes the utilization of cryptic splice sites"

**6. PMID 41714037** (review)
- Takahata Y, 2026, *J Oral Biosci* 68(1):100738, DOI 10.1016/j.job.2026.100738
- No numbers. Review of Smoc1/2 as Runx2 targets. At lower concentrations SMOC2 enhances BMP2 signaling; at higher concentrations it inhibits receptor engagement.
- Quotes: "SMOC1/2 exhibit distinct yet complementary roles in skeletal morphogenesis"; "At lower concentrations, SMOC2 enhances BMP2 signaling"

**7. PMID 25044883**
- Mommaerts H, 2014, *Dev Dyn* 243(11):1375-90, DOI 10.1002/dvdy.24164
- No numbers. In zebrafish, smoc2 morphants had myelopoietic defects in rostral blood islands. Bmp target genes were down-regulated.
- Quotes: "Smoc2 is an essential player in the development of myeloid cells of the anterior lateral plate mesoderm"; "Bmp target genes were down-regulated in smoc2 morphants"

### Batch 2

**8. PMID 38612855**
- Huang Q, 2024, *Int J Mol Sci* 25(7):4045, DOI 10.3390/ijms25074045
- No numbers. FTO promotes SMOC2 expression and odontoblastic differentiation of stem cells from the apical papilla (hSCAPs). LPS lowers FTO. SMOC2 knockdown partly reverses FTO's effect.
- Quotes: "FTO promoted the expression of secreted modular calcium-binding protein 2 (SMOC2)"; "Knockdown of FTO impaired odontoblastic differentiation"

**9. PMID 29233684**
- Wang Y, 2018 (Epub 2017), *Exp Cell Res* 362(2):444-449, DOI 10.1016/j.yexcr.2017.12.008
- No numbers. mmu-miR-1963 directly targets the Smoc2 3'UTR and suppresses ameloblast differentiation of LS8 cells. Smoc2 itself promotes that differentiation.
- Quotes: "we further confirmed Smoc2 as one direct target of mmu-miR-1963"; "Smoc2 itself could promote the ameloblast differentiation of LS8"

**10. PMID 23559552**
- Melvin VS, 2013, *Dev Dyn* 242(7):817-31, DOI 10.1002/dvdy.23969
- Morpholino screen of about 80 genes in zebrafish. Three classes of cranial cartilage phenotype were found. Smoc2 is among the genes with consistent phenotypes.
- Quotes: "This set of ∼80 genes was used for a high-throughput functional analysis"; "extracellular matrix function (smoc2)"

**11. PMID 37082848** (molar-relevant; the English abstract is used here, the rest of the record is Chinese)
- Wen Q, 2023, *Zhonghua Kou Qiang Yi Xue Za Zhi* 58(5):442-450, DOI 10.3760/cma.j.cn112144-20220901-00471
- Single-cell atlas of mouse first molars at PN0, PN3 and PN7. 26 clusters across 8 cell types. Smoc2+ dental papilla cells are the starting point of both pulp trajectories. These go through Top2a+ cycling cells to Cxadr+ mature pulp or Dspp+ odontoblasts.
- Quotes: "There were twenty-six cell clusters within mouse molars, which were identified as eight different cell types"; "They both started from SPARC related modular calcium binding 2 (Smoc2)+ dental papilla cells"

**12. PMID 27020968**
- Kim SH, 2016, *J Endod* 42(5):752-9, DOI 10.1016/j.joen.2016.01.024
- Human microarray of coronal vs apical pulp. Genes at least 2-fold higher: 125 in the apical pulp complex (APC) and 139 in the coronal pulp (CP), out of 33,297 total. SMOC2 was strongly expressed in the APC. DMP1, CALB1 and GABRB1 were strongly expressed in the CP.
- Quotes: "expression increases of at least 2-fold were present in 125 genes in the APC"; "SMOC2, SHH, BARX1, CX3CR1, SPP1, COL XII, and LAMC2 were strongly expressed in the APC"

**13. PMID 33160095** (not Smoc2-related; the abstract does not mention Smoc2)
- Kramer K, 2021, *Bone* 143:115732, DOI 10.1016/j.bone.2020.115732
- Hypophosphatasia (HPP) case with 8 primary teeth analyzed. About a 10% reduction in outer mantle dentin density. All 4 incisors and the molar lacked acellular cementum. 2 of 3 canines had normal cementum.
- Quotes: "an approximate 10% reduction in the density of outer mantle dentin of HPP vs. control teeth"; "All 4 incisors and the molar lacked acellular cementum by micro-CT and histology"

**14. PMID 31263560** (not dental; the abstract does not mention teeth)
- Smith SP, 2019, *Evol Med Public Health* 2019(1):93-103, DOI 10.1093/emph/eoz015
- GWAS across dog breeds. 12 genome-wide significant associations. SMOC2 is associated with cesarean section rate.
- Quotes: "We identified 12 genome-wide significant associations between these traits and genetic loci"; "SMOC2 with cesarean section rate and UFM1 with stillbirth rate"

## Smoc2 KO vs dKO (incisors, molars, WNT mechanism)

- **PMC12660891 (Chen Z et al., 2025, *Nat Commun*, DOI 10.1038/s41467-025-65705-z):** The PMC page returned a reCAPTCHA challenge, so I could not read it. I used the Europe PMC full-text XML instead. Its abstract is verbatim (quoted above). Its Results were only partly readable: the first 39,913 characters were verbatim, and the middle section was returned only as a model-extracted summary. The final sections are references. The summary says the following, but I could not verify it against verbatim text:
  - Single Smoc2 KO: Ki67 increased in E18.5 apical incisor mesenchyme; Sp7 unchanged. No counts given.
  - DKO incisors: apical and distal pulp populations strongly reduced; proliferation and odontoblast markers increased; EdU/BrdU+ cells increased in the apical pulp; E16.5 incisor germs about half size.
  - WNT mechanism: Axin2 and Lef1 extended into the apical mesenchyme; WNT10a protein accumulated apically without RNA change; SMOC1/2 compete with WNT10a for glypican GPC6 binding; FRET showed more than 5-fold reduction in WNT10a–GPC6 binding with SMOC2.
  - Molars: the summary says they were not examined. I did not verify this.
  - The summary's "abstract quotes" are not in the abstract and should be disregarded.
- **Nature s42003-021-02717-7 (Takahata Y et al., 2021, *Commun Biol*):** The Nature page returned a 303 redirect to an identity-provider login (idp.nature.com). I did not follow it. The PubMed abstract (PMID 34667264, above) gives the KO and DKO phenotypes, with no numbers. The full text was not read.

Final URLs read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=41309624,34667264,29897942,36698376,28552356,41714037,25044883&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38612855,29233684,23559552,37082848,27020968,33160095,31263560&rettype=abstract&retmode=text
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12660891/fullTextXML (fallback, partly read)

Not read: https://pmc.ncbi.nlm.nih.gov/articles/PMC12660891/ (reCAPTCHA page) and https://www.nature.com/articles/s42003-021-02717-7 (redirected to login).

## Summary

I read the seven PubMed abstracts, the BMC Oral Health 2025 record and full text (partly), and two Europe PMC search pages. The Wiley page for the Clin Genet 2022 paper returned HTTP 403, so I could not read it. Sending that URL again would fail the same way.

**DOI mismatch:** the PubMed record for the Ruan & Duan letter gives DOI 10.1111/cge.14184, but the URL you gave is cge.14189. I did not fetch the 14184 DOI because it was not one of your URLs.

## Papers

### 1. PMID 23317772: Alfawaz et al. (2013), recessive oligodontia, SMOC2
- **DOI:** 10.1016/j.archoralbio.2012.12.008
- **Authors:** Alfawaz S, Fong F, Plagnol V, Wong FS, Fearne J, Kelsell DP
- **Journal:** Arch Oral Biol 2013;58(5):462-6
- **Patients:** Consanguineous Pakistan family with oligodontia and microdontia. Exome sequencing was done on two affected members. Total number affected, ages, sex, missing teeth, roots and enamel are not in the abstract.
- **Variant:** SMOC2 c.681T>A (p.C227X), exon 8, homozygous. Quoted from the abstract: "homozygous with a novel mutation in exon 8 of the SMOC2 gene".
- **Functional evidence:** None beyond sequencing, per the abstract.
- **Quotes:**
  - "a consanguineous Pakistan family with oligodontia and microdontia"
  - "This is the second report describing SMOC2 mutations with oligodontia and microdontia"

### 2. PMID 35796346: Ruan & Duan (2022), Clin Genet letter
- **DOI:** 10.1111/cge.14184 (per PubMed; see DOI note above)
- **Authors:** Ruan W, Duan X (Fourth Military Medical University, Xi'an)
- **Journal:** Clin Genet 2022;102(4):352-354
- **Title:** "A new SMOC2 mutation within selective tooth agenesis, malformed teeth and dentin dysplasia"
- **Abstract:** None in PubMed (letter format).
- **Patient details, variant, zygosity, functional data:** Could not be found. The Wiley full text was blocked (403), and the PubMed record has no abstract.

### 3. PMID 33725141: Keskin et al. (2022), Turkish tooth agenesis cohort
- **DOI:** 10.1007/s00056-021-00284-4
- **Authors:** Keskin G, Karaer K, Uçar Gündoğar Z
- **Journal:** J Orofac Orthop 2022;83(Suppl 1):65-74
- **Patients:** 49 individuals, aged 6 to 13 years, Turkish cohort. Targeted NGS of 14 nonsyndromic tooth agenesis genes. Mutations were found in 12 of 49 subjects. Sex, consanguinity and ethnicity beyond "Turkish" are not stated.
- **Missing teeth:** Second premolar agenesis was 43.3% of mutated tooth agenesis cases. Lateral incisor agenesis was 20%. Both are reported for all mutated genes, not for SMOC2 alone.
- **Roots, enamel:** Not reported.
- **Variants:** Fifteen variants across six genes, including SMOC2. No SMOC2 nomenclature, zygosity or count is in the abstract.
- **Functional evidence:** None reported.
- **Quotes:**
  - "The study included 49 individuals aged between 6 and 13 years."
  - "Mutations in six genes were detected in 12 of 49 subjects."

### 4. PMID 34207061 (PMCID PMC8234607): Papagiannis et al. (2021), dentin dysplasia type I case
- **DOI:** 10.3390/children8060519
- **Authors:** Papagiannis A, Fanourakis G, Mitsea A, Karayianni K, Vastardis H, Sifakakis I
- **Journal:** Children (Basel) 2021;8(6):519
- **Patients:** One 11-year-old female with dentin dysplasia type I and bilateral maxillary canine impaction. Family members were tested, but the number and their ages are not in the abstract.
- **Missing teeth:** None reported as missing. Lateral incisors were extracted as part of treatment.
- **Roots:** The abstract describes the disease generally as shorter roots. It does not give patient-specific root findings.
- **Enamel:** Not reported.
- **Variants:** No SMOC2 variant was found. Family analysis was negative for SSUH2, VPS4B and SMOC2. Zygosity is not applicable.
- **Functional evidence:** None.
- **Quotes:**
  - "Orthodontic treatment was conducted on an 11-year-old female patient"
  - "Family-based genetic analysis did not reveal any mutations in the aforementioned genes"

### 5. PMID 41408627 (PMCID PMC12930740): Chen et al. (2025), WNT10A-SMOC2-LRP4
- **DOI:** 10.1186/s12903-025-06451-y
- **Authors:** Chen Y, Li X, Ma S, Sun J, Zhang C, Wu Y, Liu Y, Wu X, Gao Q
- **Journal:** BMC Oral Health 2025;26(1):365 (open access, CC BY-NC-ND)
- **Patients:** One 19-year-old female (Xiangya Hospital, Changsha, China). Consanguinity and ethnicity are not reported. Family history: her father had died, and her parents' DNA was not available.
- **Missing teeth:** Nine permanent teeth absent: 12, 13, 14, 22, 23, 24, 35, 42, 45 (full text). Retained primary teeth.
- **Roots:** Shortened roots of the residual deciduous teeth (full text).
- **Enamel:** Not explicitly reported. The figure legend says the residual deciduous teeth were "severely worn".
- **CBCT:** Diffuse increase in alveolar bone density. The HU value was 933, against a control mean of 221.20 (n = 10).
- **Variants (as written in the paper):**
  - LRP4 NM_002334 c.1831 C>T, p.R611C, exon 14. Described as heterozygous and novel.
  - SMOC2 NM_001166412 c.1138 C>T, p.R380C, exon 11. gnomAD frequency 0.0002. The paper says it is not reported in the literature.
  - WNT10A NM_025216 c.354T>G, p.Y118*, exon 2. Nonsense, previously reported.
  - Zygosity for SMOC2 and WNT10A is not stated in the part of the full text I read verbatim. The model summary of the rest also says it is not stated.
- **Functional evidence:**
  - Sanger confirmation of all three variants.
  - ACMG classes: LRP4 PM2 (uncertain significance); WNT10A PVS1+PM2 (likely pathogenic); SMOC2 PM1+PM2+BP1 (uncertain significance).
  - In silico: PROVEAN deleterious, MutationTaster disease causing, PolyPhen-2 probably damaging (for SMOC2 and LRP4).
  - ConSurf: SMOC2 R380 scored 9 (highly conserved and exposed). LRP4 R611 and WNT10A Y118 scored as average.
  - AlphaFold structure comparison with RMSD values: 3.142 nm (LRP4), 18.041 nm (SMOC2), 20.818 nm (WNT10A). Hydrogen bonds were lost in the LRP4 and SMOC2 variants.
  - scRNA-seq reanalysis of GSE146123 and GSE171213, and immunofluorescence on a 28-week embryo mandible, both in silico or on non-patient tissue. The predicted LRP4-to-pulp FGF signalling is not experimentally tested.
- **Quotes:**
  - "Genetic analysis revealed a novel variation in LRP4 (c.1831 C > T, p.R611C)"
  - "The patient exhibited significant retention of primary teeth and loss of nine permanent teeth"

### 6. PMID 23712319: Cherkaoui Jaouad et al. (2013), Moroccan family, dentin dysplasia
- **DOI:** 10.1016/j.ejmg.2013.05.003
- **Authors:** Cherkaoui Jaouad I, El Alloussi M, Laarabi FZ, Bouhouche A, Ameziane R, Sefiani A
- **Journal:** Eur J Med Genet 2013;56(8):442-4
- **Patients:** Large consanguineous Moroccan family. Four affected males and females with dentin dysplasia type I features, from healthy consanguineous parents. Ages, sex split, and missing teeth or roots are not in the abstract.
- **Variants:** None. SMOC2 was excluded in this family, and the DSPP locus was excluded by polymorphic markers.
- **Functional evidence:** None reported.
- **Quotes:**
  - "We also excluded in our family the SMOC2 gene"
  - "Four males and females family members born from healthy consanguineous parents"

### 7. PMID 29575674: Chen D et al. (2019), dentin dysplasia type I review
- **DOI:** 10.1111/odi.12861
- **Authors:** Chen D, Li X, Lu F, Wang Y, Xiong F, Li Q
- **Journal:** Oral Dis 2019;25(2):439-446 (review, open access)
- **Patients:** None. It is a literature review.
- **SMOC2 content:** It notes SMOC2, VPS4B and SSUH2 as dentin dysplasia type I genes "in three affected families from different countries".
- **Quotes:**
  - "researchers have found three pathogenicity genes-VPS4B, SSUH2, and SMOC2-in three affected families"
  - "DD-I is a genetically heterogeneous disease"

## Other SMOC2-related search hits (Europe PMC search, not verbatim)

- The search returned 52 hits. I read about 40,000 characters verbatim, then a model summary, then about 40,000 more verbatim, then a final summary. Some records are only summarized.
- **PMID 42576768 (Deng et al. 2026, Hua Xi Kou Qiang Yi Xue Za Zhi, DOI 10.7518/hxkq.2025184):** dentin dysplasia type I family, four affected. The verbatim abstract reports SSUH2 c.353C>A (p.P118Q), not SMOC2. This is verbatim text.
- **PMID 37629767 (Putrino et al. 2023, Medicina):** dentin dysplasia type I siblings. Only a summary is available. It does not name the gene or variant in the visible text.
- **PMID 40040554 (Wang et al. 2025):** DSPP variant c.38C>A (p.A13E), not SMOC2. Only a summary is available.
- **PMID 35869056, PMID 33725141, PMID 38001110 and others:** SMOC2 appears in cancer, tooth root or review contexts. They do not report SMOC2 patients.
- **PMID 38612855 (FTO and SMOC2 in apical papilla stem cells):** cell and rat study, not patient data. Summary only.
- **PMID 37448626 and PMID 32908163:** SMOC2 in bone density (Mendelian randomization) and SMOC2-knockout bone healing in mice.

## Not found

- Clin Genet 2022 (Ruan & Duan): abstract, patient details, and variant. The Wiley page returned 403.
- Patient ethnicity, consanguinity and sex for the Keskin, Alfawaz and Cherkaoui Jaouad cohorts are not in the abstracts.
- Enamel findings for all papers.
- SMOC2 zygosity in the BMC 2025 paper (the part I read verbatim does not say).
- Europe PMC SMOC2 hits: I did not verify the ClinVar submission IDs that the summary mentioned for the BMC paper.

## Report on the three requested articles

Only two of the three were read. The Medicina 2023 review (PMC10456812) could not be fetched. Both attempts timed out at 30 seconds, so I have nothing from it and have not retried further.

Quote-length rule: the PMC11438518 and PMC7818184 pages were fetched from a non-preapproved source, so all quotes below are under 125 characters. I did not add quotes from the model-extracted summary in the PMC7818184 fetch.

### 1. PMC7818184 (Chen et al., Oral Dis 2019), read at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7818184/fullTextXML

**Citation:** Chen D, Li X, Lu F, Wang Y, Xiong F, Li Q. "Dentin dysplasia type I—A dental disease with genetic heterogeneity." Oral Dis. 2019;25(2):439-446. Review article. DOI 10.1111/odi.12861. PMID 29575674. Epub 2018 Apr 10.

**Fetch caveat:** The page was truncated at about 39,900 of 103,422 characters. The rest came as a model-extracted summary. Parts of this section rely on that summary and are marked. The summary says SMOC2 "appears only in two reference titles". That contradicts the verbatim text, which has a full SMOC2 section (4.1), so I have not used the summary's claim.

**SMOC2 (verbatim text)**
- **Gene and protein:** 14 exons, encodes SMOC2, mapped to 6q27. SMOC2 is a SPARC-family matricellular protein.
- **Variant:** Table 1 lists SMOC2 (NM_022138, 6q27), intron 1, "c.84 + 1G>T", splice mutation, from Bloch-Zupan et al. (2011). No p. nomenclature is given.
- **Family 1 (Bloch-Zupan 2011):** "homozygous mutant SMOC2" in a family with short roots. The authors describe the inheritance as autosomal recessive, not dominant. Pedigree A is from the AJHG paper.
- **Family 2 and other reports:** The review says "Two families with the SMOC2 mutation have been reported" and that patients "usually exhibit extreme microdontia, oligodontia, dental shape anomalies, and short roots" (Alfawaz et al., 2013). Origin/ethnicity of the families is not stated.
- **Tooth germ expression:** Not described. The only related statement is that SMOC2 "appeared to have a developmental function similar to that in the root of human teeth in a mouse model" (Kim et al., 2016).
- **Mechanism:** "the specific function of SMOC2 in tooth development remains unknown". Zebrafish morpholino knockdown of smoc2 affected dlx2b, bmp2a and pitx2 expression (Bloch-Zupan et al., 2011).
- **Negative family:** Cherkaoui Jaouad et al. (2013) reported an autosomal recessive DD-I family with no SMOC2 mutation.

**Comparison genes (verbatim text)**
- **VPS4B (Yang et al., 2016):** Table 1 gives intron 7, "IVS7 + 46C>G", splice mutation, northern China family. Reduced VPS4B mRNA in patients. Zebrafish knockdown gave reduced tooth numbers and shorter teeth.
- **SSUH2 (Xiong et al., 2017):** Table 1 gives exon 2, "c.353C>A", missense, southern China family. The verbatim text is cut off before any mechanism is described.

**DD-I general (verbatim text)**
- **Prevalence:** "with an incidence of 1/100,000" (Kalk et al., 1998). Inheritance: "a rare disease with an autosomal dominant pattern of inheritance".
- **Subtypes:** The review gives the radiographic classification of Carroll, Duncan & Perkins (1991) with four types, 1a to 1d. Type 1a has "no pulp chamber or root formation". Type 1d has "roots of normal length with a visible pulp chamber". Ravnik-Glavac is not mentioned in the verbatim text.
- **Clinical picture:** "DD‐I teeth always appear normal shape and crown color, but are accompanied by sharp or absent root". "Patients with DD‐I always present with either mobile teeth or pain".
- **Histology:** "normal coronal enamel with a thin layer of subjacent normal dentin". "Deeper layers of dentin exhibit an atypical tubular pattern with an amorphous, atubular area". The word "cascade" does not appear.
- **Differential diagnosis:** "share analogous characteristics of amber translucent crowns accompanied by significant attrition" (DGI and DD-II). The review says DSPP causes DGI-II, DGI-III and DD-II, but not DD-I.
- **Diagnosis and classification (verbatim):** The review proposes a new classification: "dentinogenesis imperfecta (DI, DSPP‐related disease) and radicular dentin dysplasia (Shields DD‐I)".

**Treatments and prognosis (summary only, not verified):** The summary lists conservative endodontics and preventive care, extraction for pulp necrosis, and implants around age 18. The verbatim text does not cover these, so treat them as unverified.

### 2. PMC11438518 (Sharma et al., Cureus 2024), read at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11438518/fullTextXML

**Citation:** Sharma G, Mundada B, Bhola N, Vishnani R, Shukla D, Pathak A. "A Novel Approach to the Management of Dentin Dysplasia Using Zygoma Implants: A Case Report." Cureus. 2024;16(8):e68099. DOI 10.7759/cureus.68099. PMID 39347344. Case report, single patient.

**Clinical details:** A 19-year-old male with generalized tooth mobility and no relevant medical or family history. Provisional diagnosis of juvenile periodontitis was revised to DD. Serum ALP and calcium were within normal limits.

**Quotes (verbatim):**
- "a rudimentary or complete absence of root formation was noted in all the teeth, with no evidence of bone loss"
- "After examining the patient, a provisional diagnosis of juvenile periodontitis was made."
- "The surgical team advised the patient to undergo the extraction of all teeth, followed by rehabilitation via an implant-supported prosthesis."
- "The implant surgery for the upper arch was initiated by placing a pterygoid implant in the right quadrant."
- "the implant failed to engage with adequate torque"
- "Therefore, the decision was made to use zygoma implants instead of pterygoid implants."
- "we placed bilateral zygoma implants, which negated the need for sinus lift surgery"
- "In the present case, all the implants showed good osteointegration, after four months of placement."
- "They suggest definitive management in the form of implant-supported prostheses after a patient is 18 years of age"
- "The management of DD is case-based, and the age of the patient seems to be a key influential factor."

**Implant plan:** Eight mandibular endosteal implants placed first, then two zygoma implants and four endosteal implants in the maxilla, with delayed loading. Second-stage surgery at four months. The authors did no sinus lift and no bone grafting.

**Limits the authors state:** Bone grafting and PRP were not used because "the patient had adequate bone height". Follow-up in the text is only to four months.

### 3. PMC10456812 (2023 Medicina DD-I review)

Not read. The fetch timed out twice. I have no first author, DOI, PMID, diagnosis, prognosis or management content from this article.

Most sources are in. I'm now running a last round of checks on the individual variants, the 2022–2023 cases and the management evidence, and then I'll write the report.

# Atypical Dentin Dysplasia Due to SMOC2 Deficiency (MONDO:0017819; OMIM 125400): Disease Characteristics Report

**Scope.** This report covers the autosomal recessive tooth disorder caused by biallelic loss-of-function variants in **SMOC2**, HGNC:20323 (SMOC2), on 6q27. It is a genetic subtype of dentin dysplasia type I (DD-I). General DD-I evidence is used only where SMOC2-specific data are missing, and is labelled **[DD-I generic]**.

**Access limits**
- For the 2011 discovery paper (PMID 22152679), the 2013 paper (PMID 23317772) and the 2022 letter (PMID 35796346), I could not read the full text. Their details come from abstracts, ClinVar/OMIM submissions, search extracts and later reviews.
- Text in quotation marks was retrieved in this session. Items marked † come from a search-engine extract of the cited page, not from the page itself.

**Key points for curation**
- Three probable loss-of-function alleles are reported: one splice-site and two nonsense. Only a handful of patients are known.
- c.681T>A (p.Cys227Ter) and c.648T>A (p.Cys216Ter) are **the same variant** on two transcripts ([ClinVar VCV000225685](https://www.ncbi.nlm.nih.gov/clinvar/variation/225685/)).
- OMIM 125400 mixes classic DD-I features (pulp obliteration, periapical lesions) with SMOC2-specific ones. Reported SMOC2 patients instead have microdontia, oligodontia, misshapen crowns and taurodontic or enlarged pulps.
- One 2023 family is described as *autosomal dominant* with the same splice variant. This conflicts with the other evidence (see section 9).

---

## 1. Disease Information

**Overview.** MedGen, quoting SNOMED CT, defines it as "A rare, genetic, dentin dysplasia disease characterised by extreme microdontia, oligodontia, and abnormal tooth shape (including globular teeth, incisal notches and double tooth formation)." Short roots, a variable pulp phenotype (taurodontia, flame-shaped pulp), enamel hypoplasia and anterior open bite may also occur ([MedGen 1673452](https://www.ncbi.nlm.nih.gov/medgen/1673452)).

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0017819 (atypical dentin dysplasia due to SMOC2 deficiency) ([OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0017819)) |
| OMIM | 125400 (phenotype, DTDP1A); 607223 (gene) ([UniProt Q9H3U7](https://rest.uniprot.org/uniprotkb/Q9H3U7.txt)) |
| Orphanet | ORPHA:314721, a clinical subtype ([Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/314721?lang=en)) |
| ICD-10 | K00.5, a broader code ([Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/314721?lang=en)) |
| UMLS / SNOMED CT | C5190802 / 783059004 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/1673452)) |
| GARD | 0017433 ([OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0017819)) |
| Disease Ontology | DOID:0070704 ([MGI](https://www.informatics.jax.org/disease/OMIM:125400)) |
| ICD-11, MeSH | No specific code found in the sources retrieved |

**Synonyms**
- Dentin dysplasia, type IA (DTDP1A)
- Dentin dysplasia type 1 with microdontia and shape anomalies
- Dentin dysplasia, type I, with microdontia and misshapen teeth ([JAX/HPO](https://ontology.jax.org/api/network/annotation/OMIM:125400))

**Broader and related terms:** MONDO:0007436 (dentin dysplasia type I); MONDO:0015613 (dentin dysplasia).

**Source of information.** The evidence is a few family case reports plus aggregated resources (OMIM, Orphanet, ClinVar). No registry, cohort or EHR-derived data were found.

---

## 2. Etiology

**Primary cause.** The cause is genetic: homozygous germline loss-of-function variants in SMOC2.
- "The two affected children were found to carry a homozygous mutation in SMOC2" ([PMID 22152679](https://pubmed.ncbi.nlm.nih.gov/22152679/), 2011; human).
- A second family was "homozygous with a novel mutation in exon 8 of the SMOC2 gene" ([PMID 23317772](https://pubmed.ncbi.nlm.nih.gov/23317772/), 2013; human).

**Genetic risk factors**
- Two carrier parents, made more likely by consanguinity. Both the 2011 and 2013 families were consanguineous ([PMID 22152679](https://pubmed.ncbi.nlm.nih.gov/22152679/); [PMID 23317772](https://pubmed.ncbi.nlm.nih.gov/23317772/)).
- No validated modifier gene is known. One patient with tooth agenesis carried variants in WNT10A, SMOC2 and LRP4 together ([PMID 41408627](https://pubmed.ncbi.nlm.nih.gov/41408627/), 2025). This is a single case, and its SMOC2 variant is of uncertain significance.

**Environmental risk factors, protective factors and gene-environment interactions.** I found no human evidence for any of these. In *Smoc2*-mutant mice, tooth injury and ageing worsen bone and root loss, and ibuprofen lessens the injury response ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/), 2020; mouse). Trauma as an aggravating factor in patients is therefore plausible but unproven.

---

## 3. Phenotypes

HPO frequencies derive from the two children in the 2011 paper ([JAX/HPO annotations](https://ontology.jax.org/api/network/annotation/OMIM:125400)). A value of "2/2" is not a reliable population estimate.

| Phenotype | HPO term | Frequency | Notes and source |
|---|---|---|---|
| Extreme microdontia | HP:0000691 (Microdontia) | 2/2; also in the 2013 family | "extreme microdontia affecting both primary and permanent teeth" ([ClinVar 30657](https://www.ncbi.nlm.nih.gov/clinvar/variation/30657/)) |
| Oligodontia | HP:0000677 (Oligodontia) | 2/2; also in the 2013 family | Counts of missing teeth not retrievable ([PMID 23317772](https://pubmed.ncbi.nlm.nih.gov/23317772/)) |
| Short roots | HP:0006336 (Short dental root) | 2/2 | "Short and blunt" in the 2022 case ([Xue 2024](https://doi.org/10.3389/fcell.2024.1474966)) |
| Taurodontia | HP:0000679 (Taurodontia) | 2/2 | Affects molars ([MGI/DO](https://www.informatics.jax.org/disease/OMIM:125400)) |
| Thin or deficient enamel | HP:0006297 (Enamel hypoplasia) | 2/2 | [HPO](https://ontology.jax.org/api/network/annotation/OMIM:125400) |
| Double teeth | HP:0011089 (Double tooth) | Reported, not quantified | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1673452) |
| Globular or malformed crowns, extra cusps, incisal notches | No suitable term found | Reported, not quantified | "extra cusps and tiny globular, and malformed crowns" ([ClinVar 30657](https://www.ncbi.nlm.nih.gov/clinvar/variation/30657/)) |
| Macrodontia of some permanent teeth | Term not looked up | Reported, not quantified | [ClinVar 30657](https://www.ncbi.nlm.nih.gov/clinvar/variation/30657/); one enlarged lower right first molar in the follow-up ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)) |
| Alveolar bone hypoplasia | HP:0006329 (Alveolar process hypoplasia) | Reported, not quantified | "Tooth alveolar bone hypoplasia appeared generalized" ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)) |
| Anterior open bite | HP:0009102 (Anterior open-bite malocclusion) | "May be associated" | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1673452) |
| Abnormal dentin | HP:0033784 (Dentin dysplasia); HP:0010299 (Abnormal dentin morphology) | Defining feature | [PMID 22152679](https://pubmed.ncbi.nlm.nih.gov/22152679/) |
| Pulp obliteration; periapical bone loss | HP:0006350 (Pulp obliteration); HP:0000700 (Periapical bone loss) | No frequency given | Sourced only to OMIM. Probably classic DD-I features; verify before assigning to SMOC2 disease ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:125400)) |

**Possible skeletal findings.** Follow-up of a 9-year-old affected girl reported lumbar platyspondyly, a hyperlordotic spine and wider iliac wings. The skull was normal apart from the jaws ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)). This rests on one patient, and consanguinity leaves room for a second cause. It should not be recorded as an established feature.

**Onset, severity and progression**
- Orphanet lists onset as neonatal or infancy ([Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/314721)). This fits a developmental defect that becomes visible as teeth erupt.
- Dental severity is marked. "Continual clinical monitoring of a 9 year-old affected girl showed similarly severe defects of permanent incisors" ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)).
- In that follow-up, "Affected teeth are typically 15–20% smaller than normal."
- The malformations are fixed. Progressive periodontal decline is shown in mice, not in patients.

**Quality of life.** I found no EQ-5D, SF-36 or oral-health quality-of-life data. Effects on chewing, speech, appearance and confidence are likely, by inference.

---

## 4. Genetic and Molecular Information

**Gene.** SMOC2 (SPARC related modular calcium binding 2): HGNC:20323 (SMOC2), NCBI Gene 64094, Ensembl ENSG00000112562. The MANE Select transcript is NM_001166412.2 ([HGNC](https://rest.genenames.org/fetch/symbol/SMOC2)).

**Protein.** It is a 446-amino-acid secreted protein with a signal peptide, one Kazal-like domain, two thyroglobulin type-1 domains and two EF-hands. It localizes to extracellular matrix and basement membrane ([UniProt Q9H3U7](https://rest.uniprot.org/uniprotkb/Q9H3U7.txt)).

### Reported disease variants

| Variant (NM_001166412.2) | Type | Family | Zygosity | Classification and frequency |
|---|---|---|---|---|
| **c.84+1G>T**, rs786200927, chr6:168441455 (GRCh38) | Canonical splice donor, intron 1 | Consanguineous Turkish, 2 first cousins | Homozygous | ClinVar Pathogenic, single submitter with criteria ([VCV000030657](https://www.ncbi.nlm.nih.gov/clinvar/variation/30657/)); gnomAD AF 0 in populations shown ([Ensembl VEP](https://rest.ensembl.org/vep/human/hgvs/NM_001166412.2:c.84+1G%3ET?content-type=application/json)) |
| **c.648T>A (p.Cys216Ter)**, rs875989843; published as NM_022138 c.681T>A (p.C227X) | Nonsense | Consanguineous Pakistani, 3 sibs | Homozygous | ClinVar Pathogenic, no assertion criteria ([VCV000225685](https://www.ncbi.nlm.nih.gov/clinvar/variation/225685/)) |
| **c.24G>A (p.Trp8Ter)**, rs1162825579 | Nonsense, exon 1 | Ruan & Duan 2022 | Not confirmed | No ClinVar record found; gnomAD AF 5.9×10⁻⁶ ([Ensembl VEP](https://rest.ensembl.org/vep/human/hgvs/NM_001166412.2:c.24G%3EA?content-type=application/json)); listed in [Xue 2024](https://doi.org/10.3389/fcell.2024.1474966) |

A 2025 paper describes c.24G>A as causing "selective tooth agenesis but also in vast pulp chambers, bulbous crowns, short blunted roots"†. It adds that the dentin changes are not identical to classic DD-I† ([PMID 41408627](https://pubmed.ncbi.nlm.nih.gov/41408627/)).

**Variants of uncertain significance in ClinVar** (from [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=SMOC2%5Bgene%5D+AND+%22dentin+dysplasia%22)):
- c.256+2T>C (VCV005006993)
- c.1138C>T, p.Arg380Cys (VCV003378398)
- c.842G>A, p.Cys281Tyr (VCV001679408)
- c.400G>A, p.Val134Ile (VCV001027789)

**Functional consequence.** Loss of function is the accepted mechanism and fits all three alleles. No patient RNA or protein study was found in the material I could read, so missplicing and nonsense-mediated decay remain predictions.

**Origin.** Germline. No somatic involvement is described.

**Allelic contrast.** A different SMOC2 variant, heterozygous c.1076T>G (p.Leu359Arg), was found in a Chinese family with multiple epiphyseal dysplasia† ([preprint](https://www.biorxiv.org/content/10.1101/2020.01.27.921825v1.full.pdf); [PMID 33059102](https://pubmed.ncbi.nlm.nih.gov/33059102/)). The mutant protein is thought to block BMP signalling through BMPR1B. This is a separate disorder with a different proposed mechanism.

**Gene-disease validity.** Ratings vary. PanelApp lists SMOC2 as confidence 2 (amber) for ectodermal dysplasia and 1 (red) for amelogenesis imperfecta and fetal anomalies. It is confidence 3 (green) on the DDG2P panel. All entries are biallelic ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/SMOC2/)).

**Epigenetics.** No disease-specific data exist. FTO, a demethylase, promotes SMOC2 expression and odontoblastic differentiation in human apical papilla stem cells ([PMID 38612855](https://pubmed.ncbi.nlm.nih.gov/38612855/), 2024; in vitro).

**Chromosomal abnormalities.** None are established as causing this disease. The 45 pathogenic or likely pathogenic ClinVar records I screened, out of 76 overlapping SMOC2, were large multi-gene 6q copy-number or structural changes, several labelled 6q terminal deletion syndrome ([ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=SMOC2%5Bgene%5D)).

---

## 5. Environmental Information

- **Toxins, radiation, occupation, lifestyle:** no contributing factor was found.
- **Infectious agents:** not a cause. Periapical abscesses are a recognized DD-I complication **[DD-I generic]** ([PMID 37629767](https://pubmed.ncbi.nlm.nih.gov/37629767/)).

---

## 6. Mechanism and Pathophysiology

### Causal chain

1. **Biallelic SMOC2 null-type variants** (c.84+1G>T, c.648T>A, probably c.24G>A) are predicted to **lead to** missplicing or truncated transcripts. *(Variants demonstrated; transcript effect inferred.)*
2. This **results in** loss of secreted SMOC2 in the matrix around dental and bone progenitors. *(Inferred in humans. In mice, a reporter shows "SMOC2 dynamically marks a range of dental and bone progenitors," [PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/).)*
3. Loss of SMOC2 **leads to** disturbed growth-factor signalling in dental mesenchyme:
   - **3a. BMP and odontogenic genes.** "smoc2 depletion in zebrafish affected the expression of three major odontogenesis genes: dlx2, bmp2, and pitx2" ([PMID 22152679](https://pubmed.ncbi.nlm.nih.gov/22152679/)). *(Demonstrated in zebrafish.)*
   - **3b. WNT and stem-cell quiescence.** Smoc1/2 act "by disrupting the binding between canonical WNT ligands and glypican" ([PMID 41309624](https://pubmed.ncbi.nlm.nih.gov/41309624/), 2025). *(Demonstrated in mouse incisor; relevance to patients inferred.)*
4. Disturbed signalling **causes** abnormal progenitor maintenance, patterning and differentiation. *(Inferred link between steps 3 and 5.)*
5. This **results in** three developmental outcomes:
   - **5a.** Fewer, smaller and misshapen teeth (oligodontia, microdontia, double or globular teeth). *(Seen in patients.)*
   - **5b.** Short roots, taurodontia and abnormal dentin. *(Seen in patients; cellular basis unproven.)*
   - **5c.** Thin or poorly organized enamel. *(Seen in patients and mice.)*
6. **Parallel bone branch.** SMOC2 loss **leads to** thin alveolar bone, then excess osteoclast activity after injury and with ageing. This **results in** bone loss and root resorption. *(Demonstrated in mice; only alveolar hypoplasia is confirmed in a patient.)*
7. Short roots plus weak alveolar support are expected to **cause** poor anchorage, mobility and early tooth loss. *(Inferred for SMOC2 disease; documented in DD-I generally.)*

A 2019 review states that "the specific function of SMOC2 in tooth development remains unknown" ([PMID 29575674](https://pubmed.ncbi.nlm.nih.gov/29575674/)). The chain above is a working model.

### Supporting detail

**Molecular pathways**
- **BMP:** SMOC2's effect depends on dose. "At lower concentrations, SMOC2 enhances BMP2 signaling"; at higher concentrations it inhibits receptor engagement ([PMID 41714037](https://pubmed.ncbi.nlm.nih.gov/41714037/), 2026 review). In zebrafish, "Bmp target genes were down-regulated in smoc2 morphants" ([PMID 25044883](https://pubmed.ncbi.nlm.nih.gov/25044883/)).
- **RUNX2:** "Smoc1 and Smoc2 function as novel targets for Runx2" ([PMID 34667264](https://pubmed.ncbi.nlm.nih.gov/34667264/), 2021; mouse).
- **FAK/PI3K/AKT:** SMOC2 potentiates BMP9-induced osteogenic differentiation and interacts with integrin β1 ([PMID 36698376](https://pubmed.ncbi.nlm.nih.gov/36698376/), 2023; in vitro).

**Conflicting evidence on mineralization.** One cell study found "SMOC2 inhibits osteogenic differentiation and extracellular matrix mineralization," while knockdown had no effect ([PMID 29897942](https://pubmed.ncbi.nlm.nih.gov/29897942/), 2018). That overexpression result does not predict the bone loss seen in mutant mice. Dose and context may explain the difference.

**Cellular evidence**
- *Dental papilla and odontoblasts:* a mouse molar single-cell atlas (PN0–PN7) places Smoc2+ dental papilla cells at the start of the pulp and odontoblast trajectories ([PMID 37082848](https://pubmed.ncbi.nlm.nih.gov/37082848/), 2023).
- *Human root region:* SMOC2 was among genes "strongly expressed in the APC" (apical pulp complex) of immature teeth ([PMID 27020968](https://pubmed.ncbi.nlm.nih.gov/27020968/), 2016). This fits the root phenotype.
- *Ameloblasts:* "Smoc2 itself could promote the ameloblast differentiation of LS8" ([PMID 29233684](https://pubmed.ncbi.nlm.nih.gov/29233684/); in vitro).

**Immune and inflammatory changes (mouse).** After extraction, mutants had higher *Cox2*, *Mmp9* and RANKL/OPG ratio, with lower *Tnfa*, *Cxcl13* and *Il17a*. Ibuprofen lowered *Cox2*, *Mmp9* and RANKL/OPG. The authors present persistent inflammation as a hypothesis ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)).

**Transcriptomics (mouse).** Mutant E14.5 molars had reduced *Bglap*, *Dmp1* and *Odam*. Mutant E18.5 mandible had reduced *Dspp* ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)). These are plausible links to the dentin and enamel defects.

**Not available:** patient proteomics, metabolomics, lipidomics, spatial transcriptomics or CRISPR-screen data. No metabolic defect is described.

### Suggested ontology terms

- **GO processes:** GO:0042475 (odontogenesis of dentin-containing tooth); GO:0097187 (dentinogenesis); GO:0071895 (odontoblast differentiation); GO:0097186 (amelogenesis); GO:0034505 (tooth mineralization); GO:0030510 (regulation of BMP signaling pathway); GO:0060070 (canonical Wnt signaling pathway); GO:0030198 (extracellular matrix organization); GO:0001503 (ossification); GO:0046849 (bone remodeling)
- **GO function:** GO:0005509 (calcium ion binding)
- **CL:** CL:0000345 (dental papilla cell); CL:0000060 (odontoblast); CL:0000059 (ameloblast); CL:0000134 (mesenchymal stem cell); CL:0000062 (osteoblast); CL:0000092 (osteoclast)
- **CHEBI:** CHEBI:29108 (calcium(2+)), the EF-hand ligand

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary organ | UBERON:0001091 (calcareous tooth). Both dentitions are affected ([ClinVar 30657](https://www.ncbi.nlm.nih.gov/clinvar/variation/30657/)), including UBERON:0007774 (secondary dentition) |
| Tooth tissues | UBERON:0001751 (dentine); UBERON:0003677 (tooth root); UBERON:0001754 (dental pulp); UBERON:0001752 (enamel) |
| Developing tissues | UBERON:0001763 (odontogenic papilla); UBERON:0008969 (dental follicle). *Smoc2*-GFP marked "first molar dental follicle mesenchymal populations" in mice ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)) |
| Secondary | Jaw alveolar bone: UBERON:0004527 (alveolar process of maxilla). Hypoplasia was less marked in the maxilla than the mandible ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)) |
| Subcellular | GO:0005604 (basement membrane); GO:0031012 (extracellular matrix) ([UniProt](https://rest.uniprot.org/uniprotkb/Q9H3U7.txt)) |

**Lateralization.** The alveolar hypoplasia was generalized. No systematic left-right data were found. No other organ system is established as affected.

---

## 8. Temporal Development

- **Onset:** the defect arises during tooth formation. Orphanet records neonatal or infantile onset ([Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/314721)). Published patients were recognized in childhood or adolescence: a 10-year-old boy and 5-year-old girl† ([OMIM 125400](https://omim.org/entry/125400)), and sibs aged 16, 10 and 8† ([OMIM 125400](https://omim.org/entry/125400)).
- **Pattern:** insidious and lifelong. No staging system exists. The Carroll 1a–1d radiographic scheme was built for classic DD-I ([PMID 29575674](https://pubmed.ncbi.nlm.nih.gov/29575674/)).
- **Progression:** adult human natural history is unknown. In mice, "spontaneous age-induced periodontal bone and root loss are observed" ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)).
- **Remission:** none is expected, as the defects are structural.
- **Critical period:** fetal tooth development is the likely window, by inference. Mouse incisor Smoc2+ stem cells "establish their identity and quiescence between E14.5 and E16.5" ([PMID 41309624](https://pubmed.ncbi.nlm.nih.gov/41309624/)).

---

## 9. Inheritance and Population

**Epidemiology**
- Point prevalence is **<1 per 1,000,000** ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/314721)).
- The often-quoted 1/100,000 applies to DD-I as a whole ([PMID 29575674](https://pubmed.ncbi.nlm.nih.gov/29575674/)) and should not be used here.
- No incidence figure was found.

**Inheritance.** HP:0000007 (Autosomal recessive inheritance) ([HPO, from PMID 22152679](https://ontology.jax.org/api/network/annotation/OMIM:125400)). In the 2011 family, a review notes, "the heterozygous showed normal teeth" ([Xue 2024](https://doi.org/10.3389/fcell.2024.1474966)).

**Conflicting report.** Putrino et al. 2023 found c.84+1G>T by Sanger sequencing in two affected children and their father. They wrote that "Pedigree data were consistent with autosomal dominant inheritance" ([PMID 37629767](https://pubmed.ncbi.nlm.nih.gov/37629767/)). I recommend against using this family to define the disease, for three reasons:
- Zygosity is never stated.
- Neither microdontia nor oligodontia is described in the patients.
- Heterozygotes in the 2011 family were unaffected.

Possible explanations include pseudodominance, an unrelated DD-I cause with incidental carriage, or an error. None has been tested.

| Item | Status |
|---|---|
| Penetrance | Appears complete in the few known homozygotes; too few to estimate |
| Expressivity | Somewhat variable (pulp shape, tooth size, tooth number) |
| Anticipation, germline mosaicism | No evidence |
| Founder effect | Not established; each variant was initially reported in one family |
| Consanguinity | Important: present in both the Turkish and Pakistani families |
| Carrier frequency | Not established; c.24G>A AF is about 6×10⁻⁶ ([VEP](https://rest.ensembl.org/vep/human/hgvs/NM_001166412.2:c.24G%3EA?content-type=application/json)) |
| Populations | Turkish, Pakistani; the 2022 case was reported from Xi'an, China ([PMID 35796346](https://pubmed.ncbi.nlm.nih.gov/35796346/)). This reflects ascertainment, not true distribution |
| Sex ratio | Both sexes affected; no ratio can be calculated |

**Wider cohort data.** Targeted sequencing of 49 Turkish children with nonsyndromic tooth agenesis found variants in six genes, including SMOC2, in 12 children ([PMID 33725141](https://pubmed.ncbi.nlm.nih.gov/33725141/), 2022). The abstract does not give SMOC2 variant details or zygosity.

---

## 10. Diagnostics

**Clinical and imaging assessment**
- Dental examination with radiographs shows tooth number, crown size, root length and pulp shape.
- NCIT:C71695 (Cone-Beam Computed Tomography) was used in the follow-up patient and showed a micro-root structure with microdontia ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)).
- A skeletal survey is reasonable where there are symptoms or short stature. This is my suggestion, based on the single patient with spinal findings.

**Laboratory tests and biomarkers.** No diagnostic biomarker exists. Alkaline phosphatase and calcium can help exclude metabolic causes, as was done in one DD case **[DD-I generic]** ([PMID 39347344](https://pubmed.ncbi.nlm.nih.gov/39347344/)). Functional tests and electrophysiology are not applicable.

**Histopathology [DD-I generic].** Enamel and a thin outer dentin layer are normal, while "Deeper layers of dentin exhibit an atypical tubular pattern" ([PMID 29575674](https://pubmed.ncbi.nlm.nih.gov/29575674/)). No SMOC2-specific histology was retrievable.

**Genetic testing**
1. **Sequencing first:** a dental-anomaly panel including SMOC2, or NCIT:C101295 (Whole Exome Sequencing).
2. **Check coverage of exon 1 and intron 1.** The 2011 splice variant was "Missed by Whole-Exome Sequencing" (paper title, [PMID 22152679](https://pubmed.ncbi.nlm.nih.gov/22152679/)). The authors linked this to poor coverage of a GC-rich region†.
3. **If negative and suspicion remains,** use targeted Sanger sequencing or NCIT:C101294 (Whole Genome Sequencing).
4. **Homozygosity mapping** helps in consanguineous families, and is how the gene was found.
5. **Microarray** suits syndromic cases with possible 6q deletion.

Karyotype, FISH, mitochondrial, repeat-expansion and liquid-biopsy tests have no defined role. RNA analysis could clarify splice variants of uncertain significance, such as c.256+2T>C.

**Clinical criteria.** No formal criteria exist. A practical trigger, by my synthesis, is oligodontia with extreme microdontia, misshapen crowns and short roots, especially with consanguinity.

**Differential diagnosis**

| Condition | Distinguishing features |
|---|---|
| Classic DD-I, MONDO:0007436 (dentin dysplasia type I); genes HGNC:10895 (VPS4B), HGNC:24809 (SSUH2) | Usually autosomal dominant; crowns normal in shape and colour ([PMID 29575674](https://pubmed.ncbi.nlm.nih.gov/29575674/)) |
| MONDO:0007437 (dentin dysplasia type II) and MONDO:0018849 (dentinogenesis imperfecta); HGNC:3054 (DSPP) | "amber translucent crowns" with marked attrition ([PMID 29575674](https://pubmed.ncbi.nlm.nih.gov/29575674/)) |
| SMOC2-negative recessive DD-I | A Moroccan family had SMOC2 and the DSPP locus excluded ([PMID 23712319](https://pubmed.ncbi.nlm.nih.gov/23712319/), 2013) |
| MONDO:0005486 (tooth agenesis), including HGNC:13829 (WNT10A) | Overlap in missing teeth ([PMID 41408627](https://pubmed.ncbi.nlm.nih.gov/41408627/)); marked root and crown defects favour SMOC2 (my inference) |
| Others to consider (clinical judgement, not SMOC2-sourced) | MONDO:0016535 (hypohidrotic ectodermal dysplasia); MONDO:0019367 (regional odontodysplasia); MONDO:0018570 (hypophosphatasia) |

**Screening.** No newborn or population screening exists. Cascade testing of siblings and at-risk relatives is reasonable once the family variant is known.

---

## 11. Outcome and Prognosis

- **Survival:** no survival, mortality or life-expectancy data were found. No life-threatening feature is reported. *Smoc2*-mutant mice survived like controls up to 18 months ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)).
- **Morbidity:** mainly dental, with missing teeth, poor anchorage and reduced alveolar bone.
- **Complications [DD-I generic]:** mobility, abscesses and early tooth loss ([PMID 29575674](https://pubmed.ncbi.nlm.nih.gov/29575674/); [PMID 37629767](https://pubmed.ncbi.nlm.nih.gov/37629767/)).
- **Recovery:** the malformations do not reverse. Function can be restored prosthetically.
- **Prognostic factors [DD-I generic]:** "The age of the patient at the time of diagnosis greatly influences the dental prognosis" ([PMID 37629767](https://pubmed.ncbi.nlm.nih.gov/37629767/)). No prognostic biomarker is known.

---

## 12. Treatment

**No SMOC2-specific treatment, trial or guideline was found.** A ClinicalTrials.gov search for "dentin dysplasia" returned no studies ([API query](https://clinicaltrials.gov/api/v2/studies?query.cond=dentin+dysplasia&pageSize=20)). The table below is extrapolated from DD-I case reports, which are low-certainty evidence.

| Approach | Evidence | NCIT term |
|---|---|---|
| Oral hygiene, professional cleaning, fluoride | Used in a 12-year-old with DD-I ([PMID 20205797](https://pubmed.ncbi.nlm.nih.gov/20205797/)) | NCIT:C60725 (Oral Hygiene); NCIT:C62548 (Dental Prophylaxis); NCIT:C28149 (Fluoride Ion) |
| Regular review | Every 3–4 months in one family ([PMID 37629767](https://pubmed.ncbi.nlm.nih.gov/37629767/)) | None assigned |
| Restorations | Caries restored in one case ([PMID 20205797](https://pubmed.ncbi.nlm.nih.gov/20205797/)) | NCIT:C60718 (Dental Restoration) |
| Removable prosthesis during growth | Light nylon prosthesis after incisor loss ([PMID 37629767](https://pubmed.ncbi.nlm.nih.gov/37629767/)) | NCIT:C63720 (Denture) |
| Extraction | "suggested as a treatment alternative for teeth with pulp necrosis and peri-apical abscess" ([PMID 20205797](https://pubmed.ncbi.nlm.nih.gov/20205797/)) | NCIT:C51770 (Extraction of Tooth) |
| Endodontics or periapical surgery | Disputed. One review recommends retrograde filling in teeth with long roots ([PMID 20205797](https://pubmed.ncbi.nlm.nih.gov/20205797/)); another says endodontics "is not appropriate" ([PMID 37629767](https://pubmed.ncbi.nlm.nih.gov/37629767/)) | NCIT:C52575 (Endodontic Treatment) |
| Orthodontics | Disputed. Completed in an 11-year-old with DD-I but no SMOC2 variant ([PMID 34207061](https://pubmed.ncbi.nlm.nih.gov/34207061/)); elsewhere called potentially "highly counterproductive" ([PMID 37629767](https://pubmed.ncbi.nlm.nih.gov/37629767/)) | NCIT:C64248 (Orthodontic Treatment) |
| Implants, usually after growth | 19-year-old with DD of unknown genotype: 8 mandibular endosteal, 4 maxillary endosteal and 2 zygoma implants; osseointegrated at 4 months ([PMID 39347344](https://pubmed.ncbi.nlm.nih.gov/39347344/), 2024) | NCIT:C63718 (Dental Implant) |
| Bone augmentation | Onlay graft plus sinus lift described for implant placement ([PMID 20205797](https://pubmed.ncbi.nlm.nih.gov/20205797/)) | NCIT:C116464 (Bone Graft) |

**SMOC2-specific caution.** Alveolar hypoplasia in a patient, and poor bone healing in mutant mice, suggest extractions, orthodontic loading and implants may carry extra risk. This is inference; no human surgical outcomes were found.

**Pharmacotherapy.** None is established. In mutant mice, ibuprofen (30 mg/kg for 10 days) reduced second-molar root resorption from 5/7 to 2/7 animals ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)). The authors caution that "The effects of NSAIDs in bone repair need to be better defined." This does not support clinical use.

**Advanced therapies and pharmacogenomics.** No gene, cell, RNA or targeted therapy, and no pharmacogenomic guidance, was found.

**Suggested pathway (my synthesis):**
1. Confirm the genotype.
2. Prevent caries and infection, and preserve teeth and bone.
3. Provide interim prostheses during growth.
4. Assess bone by CBCT.
5. Plan definitive implants in adulthood.

---

## 13. Prevention

- **Primary:** the disease cannot be prevented by lifestyle, medication or vaccination.
- **Counselling:** NCIT:C15240 (Genetic Counseling) is appropriate. For two carrier parents, standard recessive risk is 25% per pregnancy. Discuss consanguinity sensitively.
- **Reproductive options:** carrier testing and prenatal or preimplantation testing are technically possible once the variant is known. I found no published use for this disease.
- **Secondary:** early dental and radiographic review of siblings. For DD-I, "Early diagnosis of the condition is important for initiation of effective preventive treatment" ([PMID 20205797](https://pubmed.ncbi.nlm.nih.gov/20205797/)).
- **Tertiary:** hygiene, fluoride, regular review, prompt treatment of infection and avoidance of dental trauma.
- **Immunization, public health and environmental measures:** not applicable.

---

## 14. Other Species and Natural Disease

| Species | Gene (NCBI Gene) | Finding |
|---|---|---|
| NCBITaxon:9615 (Canis lupus familiaris) | SMOC2 (476270) | Natural intronic retrotransposon linked to brachycephaly |
| NCBITaxon:10090 (Mus musculus) | Smoc2 (64074) | Engineered models only |
| NCBITaxon:7955 (Danio rerio) | smoc2 (266988) | Knockdown models only |

**Dogs.** In 374 dogs, a retrotransposon within SMOC2 promoted cryptic splicing and sharply reduced expression. The haplotype explained "36% of facial length variation in the dogs we tested" ([PMID 28552356](https://pubmed.ncbi.nlm.nih.gov/28552356/), 2017). This is a skull-shape trait, not a natural model of the dental disease; the abstract does not describe dentin dysplasia. A separate canine study linked SMOC2 to caesarean section rate ([PMID 31263560](https://pubmed.ncbi.nlm.nih.gov/31263560/), 2019).

**Comparative biology.** Reduced SMOC2 affects craniofacial or dental structures in humans, dogs, mice and zebrafish, indicating a conserved role. No naturally occurring animal equivalent of the dental disease was found. Transmission and zoonotic potential do not apply.

---

## 15. Model Organisms

| Model | Key findings | Fit to human disease |
|---|---|---|
| ***Smoc2* loss-of-function mouse** ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/), 2020) | Molar field about 12% shorter; altered cusps; shorter, tapering roots; disorganized enamel; thin alveolar bone; age-related periodontal loss | **Partial.** Reproduces small teeth, short roots, enamel and bone defects |
| ***Smoc2* knockout mouse** ([PMID 34667264](https://pubmed.ncbi.nlm.nih.gov/34667264/), 2021) | "Smoc2 KO mice had mild craniofacial phenotypes" | Limited |
| ***Smoc1/Smoc2* double knockout** (same paper) | "no skull, shortened tibiae, and no fibulae" | Shows overlap between the genes; far more severe than the human disease |
| **Mouse incisor stem-cell models** ([PMID 41309624](https://pubmed.ncbi.nlm.nih.gov/41309624/), 2025) | Smoc1/2 maintain stem-cell quiescence via WNT control | Mechanistic value |
| **Zebrafish knockdown** ([PMID 22152679](https://pubmed.ncbi.nlm.nih.gov/22152679/), 2011) | "pharyngeal teeth that had abnormalities reminiscent of the human phenotype" | Partial |
| **Zebrafish morpholino screen** ([PMID 23559552](https://pubmed.ncbi.nlm.nih.gov/23559552/), 2013) | smoc2 among genes giving cranial cartilage phenotypes | Craniofacial role only |
| **Cell models** | MC3T3-E1, LS8, embryonic fibroblasts, human apical papilla stem cells (section 6) | Single processes only |

**Main limitations**
- **Tooth number differs.** Most mutant mice have normal incisor and molar number. Extra distal fourth molars appeared in 25% of females and 16% of males ([PMID 32908163](https://pubmed.ncbi.nlm.nih.gov/32908163/)), the opposite of human oligodontia.
- **Dentin is under-studied.** That mouse paper reported no dentin-specific histology.
- **Allele description is inconsistent.** The paper describes both an exon 2 deletion and an intron 1 splice-donor mutation. Check this before annotating the allele.
- **Morpholinos** can have off-target effects, and I found no stable zebrafish *smoc2* mutant with a dental phenotype.
- **Redundancy with Smoc1** may mask effects in single mutants, although *Smoc1* mRNA did not rise in the 2020 line.
- MGI's disease page currently lists no curated models for this disease ([MGI](https://www.informatics.jax.org/disease/OMIM:125400)).

**Applications.** These models suit studies of root formation, alveolar bone healing, dental stem-cell control and enamel organization.

---

## Evidence Confidence and Gaps

| Claim | Confidence | Basis |
|---|---|---|
| Biallelic SMOC2 loss causes the disorder | High | Two segregating families, one further allele, mouse and fish support |
| Autosomal recessive inheritance | High | Two families; one unresolved contrary report |
| Core phenotype (microdontia, oligodontia, short roots, shape anomalies) | High | Consistent across families |
| Phenotype frequencies | Very low | 2/2 patients only |
| Skeletal involvement in patients | Low | One patient |
| BMP or WNT as the driving pathway | Moderate to low | Animal and cell data only |
| Treatment recommendations | Low | Extrapolated from DD-I case reports |

**Priority checks before finalizing the entry**
1. Read the full text of PMID 22152679, PMID 23317772 and PMID 35796346 for tooth counts, histology and zygosity of c.24G>A.
2. Clarify zygosity in the Putrino family.
3. Review whether pulp obliteration and periapical bone loss belong in this entry.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 59 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 8 |
| Unverifiable | 0 |
| Quoted claims checked | 21 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 10 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 51 |
| On topic | 20 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/s42003-021-02717-7` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1155/2023/5915988` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.job.2026.100738` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/dvdy.24164` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3760/cma.j.cn112144-20220901-00471` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1111/cge.14184` (1 mention) - Identifier did not resolve to a record
- `DOI:10.7518/hxkq.2025184` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3389/fcell.2024.1474966` (4 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:32908163` *(abstract only)*: "Tooth alveolar bone hypoplasia appeared generalized"
  - closest text in source: "We report a patient with a loss-of-function of the secreted matricellular protein SMOC2 (SPARC related modular calcium binding 2) presenting severe oligodontia, microdontia, tooth root deficiencies, alveolar bone hypoplasia, and a range of skeletal malformations"
- `PMID:32908163` *(abstract only)*: "Continual clinical monitoring of a 9 year-old affected girl showed similarly severe defects of permanent incisors"
  - closest text in source: "We report a patient with a loss-of-function of the secreted matricellular protein SMOC2 (SPARC related modular calcium binding 2) presenting severe oligodontia, microdontia, tooth root deficiencies, alveolar bone hypoplasia, and a range of skeletal malformations"
- `PMID:29575674` *(abstract only)*: "the specific function of SMOC2 in tooth development remains unknown"
  - closest text in source: "However, DD-I appears to be special in that researchers have found three pathogenicity genes-VPS4B, SSUH2, and SMOC2-in three affected families from different countries"
- `PMID:37629767` *(abstract only)*: "Pedigree data were consistent with autosomal dominant inheritance"
  - closest text in source: "Background and Objectives: Type I dentin dysplasia (DD-I) is a rare genetic disorder with autosomal dominant or recessive inheritance at risk of late or long-misunderstood diagnosis because the teeth, compared to other degenerative dentin diseases, do not have coronal defects and/or alterations but only at the root level (absent, conical, pointed roots, and obliterated pulp canals)"
- `PMID:29575674` *(abstract only)*: "Deeper layers of dentin exhibit an atypical tubular pattern"
  - closest text in source: "It is believed that DD-I is a genetically heterogeneous disease and is distinguished from other types of dentin disorders"
- `PMID:22152679` *(abstract only)*: "Missed by Whole-Exome Sequencing"
  - Text part not found as substring: 'Missed by Whole-Exome Sequencing' (note: only abstract available for PMID:22152679, full text may contain this excerpt)
- `PMID:37629767` *(abstract only)*: "The age of the patient at the time of diagnosis greatly influences the dental prognosis"
  - closest text in source: "Case Presentation: This case report describes the oral and radiographic characteristics of two siblings, 12 and 10 years old, a male and a female, at an early age affected by DD-I, whose diagnosis was made for a first orthodontic visit"
- `PMID:20205797` *(abstract only)*: "suggested as a treatment alternative for teeth with pulp necrosis and peri-apical abscess"
  - closest text in source: "Radiographic analysis shows obliteration of all pulp chambers, short, blunted and malformed or absent roots and peri-apical radiolucencies of non carious teeth"
- `PMID:37629767` *(abstract only)*: "highly counterproductive"
  - Text part not found as substring: 'highly counterproductive' (note: only abstract available for PMID:37629767, full text may contain this excerpt)
- `PMID:20205797` *(abstract only)*: "Early diagnosis of the condition is important for initiation of effective preventive treatment"
  - closest text in source: "Early diagnosis of the condition and initiation of effective regular dental treatments may help these patients to prevent or delay loss of dentition."

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `GEO:GSE171213` (1 mention) - Single-cell RNA sequencing to identify 51248 single cells from periodontal tissues of healthy humans and periodontitis patients with or without treatment
  - shared terms: patient

Weighed against this report's own most characteristic terms: `smoc2`, `patient`, `root`, `tooth`, `found`, `gene`, `teeth`, `dentin`, `variant`, `family`, `bone`, `dd-i`, `abstract`, `dysplasia`, `dental`, `disease`, `pulp`, `read`, `quote`, `enamel`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.3389/fcell.2024.1474966`: "the heterozygous showed normal teeth"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 76 |
| Resolved | 68 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 43 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:314721` (1 mention)
- `DOID:0070704` (1 mention)
- `OMIM:125400` (10 mentions)

68 of 76 terms resolved to a current term; the rest could not be looked up either way.