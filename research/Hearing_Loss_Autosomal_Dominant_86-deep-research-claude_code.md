---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-29T23:25:00.122580'
end_time: '2026-12-29T23:30:32.380083'
duration_seconds: 332.26
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hearing Loss Autosomal Dominant 86
  mondo_id: MONDO:0859524
  category: Mendelian
  causal_genes: THOC1
  omim_id: OMIM:620280
  synonyms: DFNA86; deafness, autosomal dominant 86; autosomal dominant nonsyndromic
    deafness 86; THOC1-related nonsyndromic hearing loss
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
  web_search_requests: 6
  num_turns: 23
  total_cost_usd: 3.4870918800000004
  session_id: afefb6b3-1d0a-4a19-b900-fc6144751757
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 88
  retrieval_calls: 84
  assistant_text_blocks: 24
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
citation_count: 37
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 9
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:32776944
  relevance_assessed: 14
  on_topic: 9
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 55
  verified: 38
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 37
  labels_matching: 36
  labels_variant: 1
  not_configured: 16
  not_configured_terms:
  - MGI:1919668
  - RGD:1308657
  - MGI:2183443
  - MGC:28284
  - MGI:3512076
  - MGI:3698313
  - MGI:3698314
  - MGI:6367976
  - MP:0011093
  - MP:0011099
  - MP:0011094
  - MP:0013292
  - MP:0013293
  - MP:0011100
  - OMIM:620280
  - DOID:0070610
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hearing Loss Autosomal Dominant 86
- **MONDO ID:** MONDO:0859524 (if available)
- **Causal gene(s):** THOC1
- **OMIM:** OMIM:620280
- **Synonyms:** DFNA86; deafness, autosomal dominant 86; autosomal dominant nonsyndromic deafness 86; THOC1-related nonsyndromic hearing loss
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hearing Loss Autosomal Dominant 86** covering all of the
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

I'll research DFNA86 (THOC1-related autosomal dominant hearing loss). Let me first load my search tools, then gather sources.

The server redirected (301) to the PMC host, which serves the same article ID, so I'll follow it.

## Report

### 1. MedGen (https://www.ncbi.nlm.nih.gov/medgen/C5830340): fetched, HTTP 200

The page was fetched from a non-preapproved source, so the definition is paraphrased with one short quote.

- **Title:** "Hearing loss, autosomal dominant 86 (Concept Id: C5830340)"
- **MedGen UID:** 1840976
- **Concept ID:** C5830340 (type: Disease or Syndrome)
- **Synonym listed:** "Deafness, autosomal dominant 86"
- **Abbreviation in the page heading:** DFNA86
- **Gene directly associated:** THOC1 (18p11.32), NCBI Gene ID 9984
- **Definition:** The entry is sourced from OMIM. It says DFNA86 is characterized by late-onset progressive hearing loss through p53-mediated hair cell apoptosis, citing Zhang et al., 2020. The quoted fragment is "late-onset progressive hearing loss through p53 (TP53; 191170)-mediated hair cell apoptosis". The page's own definition line is longer than that.
- **Clinical features ("From HPO"), with MedGen UIDs and concept IDs:**
  - Sensorineural hearing loss (UID 9164, C0018784)
  - Tinnitus (UID 52760, C0040264)
  - Abnormal vestibular function (UID 334848, C1843865)
  - Abnormal inner ear morphology (UID 868967, C4023381)
  - The page's hierarchy places these under "Congenital malformation of ear". No HP: identifiers are shown on the page.
- **Cross-references:**
  - OMIM: 620280 (phenotype entry)
  - OMIM for the molecular/gene entry: 606930 (listed under "Molecular resources")
  - Monarch/MONDO: MONDO:0859524
  - Coriell search term: 620280
  - No Orphanet or ICD codes appear on this page.
- **Other content:** The literature sections (Etiology, Diagnosis, Therapy, Prognosis) list many papers on unrelated conditions, such as Kallmann syndrome, Aymé-Gripp syndrome and Branchio-oto-renal syndrome. The only DFNA86-relevant item I saw is a 2024 case report, PMID 39058882, on an 18p11.32-p11.21 deletion with monaural deafness from THOC1 haploinsufficiency. Treat the list as a loose literature search, not a curated list.

### 2. MalaCards (https://www.malacards.org/card/deafness_autosomal_dominant_86): not retrieved

The fetch returned **HTTP 403 Forbidden**, with no page body. This is a permanent refusal, so retrying the same URL would fail the same way, and I did not retry. I have no synonyms, external IDs, related genes, HPO frequencies or summary text from MalaCards. If you need that data, a browser session or a different source would be required.

I could not get usable content from any of the three sources. Each fetch returned a placeholder or challenge page rather than the gene record, so I have no verified identifiers, aliases, location, or functional text to report.

1. **NCBI Gene (https://www.ncbi.nlm.nih.gov/gene/9984)**: HTTP 200, but the response is a reCAPTCHA "Checking your browser" interstitial. No gene name, aliases, location, Gene ID confirmation, or summary was returned. The "9984" in the URL is what you supplied; I did not confirm it against the page.

2. **HGNC (https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:19070)**: HTTP 200, but the page is a JavaScript shell with only a site banner and no report data. I could not check whether HGNC:19070 is THOC1, so I cannot confirm or correct the ID.

3. **UniProt (https://www.uniprot.org/uniprotkb/Q96FV9/entry)**: HTTP 200, but the response is UniProt's "website fallback message" with no entry content. No protein name, function text, localization, domains, complex membership, or cross-references were returned.

These are permanent failures from the fetch side, so sending the same URLs again would likely return the same pages. I did not try variants or other hosts, and I did not fill the gaps from memory.

To get the data, you could try the NCBI E-utilities or Datasets API for Gene ID 9984, the HGNC REST API (rest.genenames.org) for THOC1, or the UniProt REST API for Q96FV9 (rest.uniprot.org/uniprotkb/Q96FV9.txt). If you want me to fetch one of those, send me the exact URL and I will read it.

**Note on the source:** the fetch was from a non-preapproved source, so quotes below are limited to 125 characters or less. I could not give the full abstract verbatim under that limit, so I quote the key sentences and paraphrase the rest. The full text is at the URL.

**URLs read:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11272337/ returned a 301 redirect to https://pmc.ncbi.nlm.nih.gov/articles/PMC11272337/, which I read (HTTP 200). This is the same article on the PMC host.

**(1) Citation**
- Title: "A patient with 18p11.32-p11.21 deletion have monaural deafness caused by an inadequate haplodose of THOC1: A case report"
- Authors: Ouyang G, Yi E, Qin H, Duan X, Wang S, Peng X
- Journal: Medicine (Baltimore), 2024 Jul 26;103(30):e39048
- PMID: 39058882. PMCID: PMC11272337. DOI: 10.1097/MD.0000000000039048
- Received 2024 Apr 6; accepted 2024 Jul 2. Open access (CC BY 4.0).

**(2) Abstract**
- Background: The abstract opens by stating that THOC1 mutation causes "Deafness, autosomal dominant 86 [OMIM: 620280]," and that it had not been reported whether THOC1 gene deletion causes deafness.
- Methods: A 1-year-old girl with hypotonia, right-ear unilateral deafness, and widened lateral ventricles at 6 months. Gene mutations were identified by whole-exome sequencing.
- Results: A deletion of 18p11.32-p11.21 containing all THOC1 genes was found in the patient but not in her parents. The ClinGen haplodose insufficiency (HI) prediction tool was cited for THOC1 HI. The patient's muscle tone normalized after 6 months of rehabilitation, but at age 1 she developed a large liver and renal hamartomas.
- Conclusion: "From the above results, we propose that in our patient, THOC1 HI may cause unilateral deafness."

**(3) Patient details**
- Sex: female. The abstract says 1 year old; the Results say she was 7 months old at admission.
- Presentation: developmental retardation and low muscle tone. Height and weight both at the 3rd percentile. Head circumference 41 cm. Special facial features, bilateral depression of the suprazygomatic muscles, right head tilt, delayed sitting and unstable head control. Birth weight 2.6 kg at 38 weeks. Apgar score unknown.
- Hearing: failed newborn/infant screening in the right ear. Right ear only; the left ear was normal.
- Audiometry (Figure 1 legend):
  - Right bone-conduction ABR threshold 60 dB HL.
  - Right ASSR average threshold (500, 1000, 2000, 4000 Hz) 80 dB.
  - Right air-conduction click ABR threshold 80 dB nHL; 1 kHz tone-burst ABR 97 dB nHL.
  - DPOAE absent at 750–8000 Hz in the right ear.
  - Stapedius reflex absent in the right ear, present in the left.
  - Ear exam showed no organic abnormality; MRI of both ears normal.
  - The paper does not assign a severity category. The thresholds suggest a severe-to-profound loss, but that is my inference.
- Hearing course: no improvement after 6 months of training.
- Other 18p-deletion-type features: global developmental delay, hypotonia (resolved to "relatively normal" intelligence and language by 6 months with rehabilitation), short stature and growth delay.
- Other findings: bilateral lateral ventricle widening on MRI; hepatomegaly; multiple small punctate renal cortical echoes (hamartomas) in both kidneys; splenic cyst.
- Parents' DNA did not carry the deletion.

**(4) Deletion and genes**
- Size: about 14.95 Mb at 18p11.32-p11.21, classified as pathogenic under ACMG guidelines. Exact coordinates for the patient are not stated in the text.
- Genes: 58 RefSeq protein-coding genes: USP14, THOC1, COLEC12, CETN1, CLUL1, TYMS, ENOSF1, YES1, ADCYAP1, METTL4, NDC80, SMCHD1, EMILIN2, LPIN2, MYOM1, MYL12B, TGIF1, DLGAP1, AKAIN1, ZBTB14, EPB41L3, L3MBTL4, ARHGAP28, LAMA1, PTPRM, RAB12, GACAT2, MTCL1, NDUFV2, ANKRD12, TWSG1, RALBP1, PPP4R1, RAB31, TXNDC2, VAPA, APCDD1, NAPG, PIEZO2, GNAL, CHMP1B, MPPE1, IMPA2, CIDEA, TUBB6, AFG3L2, PRELID3A, SPIRE1, PSMG2, PTPN2, SEH1L, CEP192, LDLRAD4, FAM210A, RNMT, MC5R, MC2R, ANKRD30B.

**(5) Authors' reasoning for THOC1 causing deafness**
- The deletion covers THOC1, which is linked to OMIM 620280 (autosomal dominant deafness).
- Zebrafish THOC1 deficiency causes late-onset hearing loss, citing ref. 3 (Zhang et al., 2020).
- THOC1 is classed as haplodose insufficient by the ClinGen tool (gnomAD pLI ≥ 0.9, o/e upper CI < 0.35) and by DECIPHER pHaplo ≥ 0.86.
- The Results conclude that "insufficient haploids of THOC1 caused unilateral deafness." The Discussion is weaker: the authors "hypothesized" that the deletion caused the deafness.
- Liver enlargement is tentatively linked to THOC1 via a hepatocellular carcinoma study (ref. 11).

**(6) Limitations**
- The paper has no formal limitations section.
- The authors state that no THOC1 deletion has been reported, so "our proposal cannot be confirmed by previous reports."
- The HI evidence comes from prediction tools, not functional testing. No functional or mouse/zebrafish validation of the deletion was done.
- The 58-gene deletion was not narrowed to THOC1 alone. Other genes in the region, such as PIEZO2 and SMCHD1, were not excluded.
- Single case, no segregation (the only affected person is the proband).
- Internal inconsistencies:
  - Age: 1 year in the abstract, 7 months at admission in the Results.
  - Method: the abstract says whole-exome sequencing, while the Methods describe whole-genome sequencing at 20X.
  - Certainty: the abstract says "may cause," but the Results say "caused."
- The authors do not discuss other known deafness genes or the timing of hearing loss relative to the deletion.

Two fetches came back (MedGen succeeded; the gene databases blocked the fetcher). Let me pull the gene and ontology data directly via their REST APIs instead.

## Report: Zhang et al. 2020, THOC1 and late-onset hearing loss (DFNA86)

**Source note:** The PMC page was truncated. I read the first 39,943 of 104,123 characters verbatim, which covers the abstract, the family description, the zebrafish experiments, and the start of the transcriptome results. The rest came as a model-extracted summary, and I flag below which items rest on it. Quotes are kept under 125 characters per the rules for non-preapproved sources, so the full abstract is given as short verbatim segments plus paraphrase.

**URLs read:**
- https://pubmed.ncbi.nlm.nih.gov/?term=THOC1+hearing+loss (HTTP 200)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7444544 (HTTP 200, partial)

### (1) Citation
Zhang L, Gao Y, Zhang R, Sun F, Cheng C, Qian F, Duan X, Wei G, Sun C, Pang X, Chen P, Chai R, Yang T, Wu H, Liu D. "THOC1 deficiency leads to late-onset nonsyndromic hearing loss through p53-mediated hair cell apoptosis." PLoS Genet. 2020 Aug 10;16(8):e1008953.
- PMID: 32776944
- PMCID: PMC7444544
- DOI: 10.1371/journal.pgen.1008953
- Received 2019 Oct 9; accepted 2020 Jun 24. Open access (CC BY).

### (2) Abstract (verbatim segments)
The full abstract is longer than the quote limit, so the key sentences are given as segments:
- "Apoptosis of cochlear hair cells is a key step towards age-related hearing loss."
- "we identified a heterozygous p.L183V variant in THOC1 as the probable cause" (the rest of that sentence describes a late-onset, progressive, non-syndromic hearing loss in a large family with autosomal dominant inheritance, found by linkage and whole exome sequencing)
- "Both Thoc1 mutant and knockdown zebrafish have greatly reduced hair cell numbers"
- "The Thoc1 deficiency resulted in marked apoptosis in zebrafish hair cells."
- "Depletion of p53 or applying the p53 inhibitor Pifithrin-α significantly rescued the hair cell loss"
- "THOC1 deficiency lead to late-onset, progressive hearing loss through p53-mediated hair cell apoptosis."
- "This is to our knowledge the first human disease associated with THOC1 mutations"

### (3) Family details (Family "SH")
- Verbatim: "at least 15 members affected by adulthood-onset hearing loss within 4 generations."
- Linkage used 9 affected and 12 unaffected members. Whole exome sequencing used 4 affected and 2 unaffected.
- Summary (not verbatim): 27 members studied (9 affected, 18 unaffected), at least four generations, recruited at the Affiliated Hospital of Nantong University, Jiangsu, China. Ethnicity is not stated. The 27 count does not match the verbatim 21 sequenced individuals, so treat it with caution.

### (4) Variant nomenclature
- cDNA: c.547C>G
- Protein: p.L183V (Leu183Val), in the elongation factor (efThoc1) domain, conserved from human to fruit fly.
- Transcript: NM_005131 (verbatim).
- Summary states "exon 7" for this variant. This is not in the verbatim text, so it is unconfirmed.
- Splicing: the variant creates a potential new donor site (CT>GT), but RT-PCR in blood showed no differential mRNA level or alternative transcript.

### (5) Phenotype
- Onset: "beginning mildly during the fourth decade," progressing to "severe-to-profound in the seventh and eighth decades."
- Configuration: predominantly high-frequency, bilateral, nonsyndromic. The summary says the audiograms are symmetric in all affected members. Audiogram figures are in Fig 1B and S1 Fig, which I did not see.
- Progression rate: not quantified in the text I read.
- Tinnitus: "All affected subjects reported tinnitus."
- Vestibular: "vestibular dysfunction or other clinical abnormalities were not observed."
- Temporal bone CT: no inner ear malformation.

### (6) Functional and mechanistic findings
- **Expression:** THOC1 protein was in inner and outer hair cells at P0 mouse cochlea, enriched in the nucleus. In zebrafish, thoc1 was enriched in developing neuromasts.
- **Zebrafish mutants (CRISPR, exon 20 frameshift, described as hypomorphic):** fewer neuromasts, fewer hair cells per neuromast and per trunk, and fewer otic vesicle hair cells at 3–4 dpf. The C-startle response was reduced, interpreted as a hearing defect.
- **Morphants (splice-blocking MO, exon 3 deletion, 61 bp):** phenocopied the mutants. Human THOC1 and zebrafish thoc1 mRNA rescued hair cell numbers. Human THOC1 c.547C>G mRNA did not rescue (verbatim).
- **Apoptosis:** about 83% of residual hair cells in mutants had abnormal morphology. TUNEL showed 45% hair cell and supporting cell apoptosis in neuromasts (verbatim).
- **Transcriptome (48 hpf mutants):** 455 genes up and 1,312 down. KEGG showed 35 enriched pathways, including p53 signaling, DNA replication, and cell cycle. p53, bax, casp3, and casp9 were up by RT-qPCR.
- **p53 rescue:** Depleting p53 or applying Pifithrin-α rescued hair cell loss in morphants (verbatim in abstract). The summary adds that p53 knockout partially restored hair cells and reduced TUNEL-positive cells.
- **Numeric hair cell counts:** not given in the text I read, only p-values and n values.
- **Mouse:** no Thoc1 heterozygous or conditional knockout hearing model. Mouse work was limited to THOC1 immunostaining. Earlier hypomorphic and null Thoc1 mouse studies are cited (null is embryonic lethal; hypomorphic is dwarf with gametogenesis defects).

### (7) Proposed mechanism
- Verbatim, Author summary: "the hypomorphic Thoc1 induced hair cell apoptosis."
- The text supports a loss-of-function or reduced-function mechanism. The summary says haploinsufficiency versus dominant-negative was not directly tested. I could not verify the exact wording of the Discussion.

### (8) Penetrance and expressivity
- Summary only: the linkage model assumed dominant inheritance with full penetrance. No empirical penetrance or expressivity estimates were found in the text I read.

### (9) Allele frequency
- Verbatim: p.L183V "was not seen in public databases GnomAD, ExAC, 1000genomes and 1000 Chinese Han normal hearing controls."
- Predicted pathogenic by MutationTaster, PROVEAN, and SIFT (verbatim).
- Summary only: no non-synonymous THOC1 variant had gnomAD MAF above 0.002, and about 1,000 in-house ethnically matched controls were also negative.
- Linkage: 1.57 Mb interval on 18p11.3, maximum LOD 4.93.

### Not read
- The Methods, the full Discussion, and the supplementary figures (audiograms in S1 Fig and the hair cell counts) were not read verbatim. Sending the URL again would return the same split page. The full text is available at the publisher DOI link above.

The case report details arrived. Now let me run the API queries as single commands.

The primary paper details are in. The direct curl calls need approval I can't get in this autonomous run, so I'll route the remaining lookups through fetch agents instead.

All three API sources returned data this time. The HGNC fetch came back as XML, not JSON, because WebFetch has no way to set request headers, so I fetched the URL as given. Quotes are kept under 125 characters per the reporting rules for non-preapproved sources.

**1. HGNC REST (https://rest.genenames.org/fetch/symbol/THOC1)**
- HGNC ID: HGNC:19070
- Approved symbol: THOC1 (status: Approved)
- Approved name: "THO complex subunit 1"
- Previous symbol/name: "THO complex 1"
- Alias symbols: P84, HPR1
- Location: 18p11.32
- NCBI (Entrez) Gene ID: 9984
- Ensembl gene ID: ENSG00000079134
- UniProt ID: Q96FV9
- Other IDs: OMIM 606930, MGI:1919668, RGD:1308657, Vega OTTHUMG00000178051
- MANE Select: ENST00000261600.11 / NM_005131.3
- Gene group: THO complex

**2. UniProt REST (https://rest.uniprot.org/uniprotkb/Q96FV9.json?fields=protein_name,cc_function,cc_subunit,cc_subcellular_location,gene_names)**
- Entry: Q96FV9, reviewed (Swiss-Prot)
- Protein name: "THO complex subunit 1"
- Alternative names: "Nuclear matrix protein p84" (short name p84N5), "hTREX84"
- Gene name: THOC1 (synonym HPR1)
- Function: The first FUNCTION comment says THOC1 is a component of the THO subcomplex of the TREX complex, thought to couple mRNA transcription, processing and nuclear export. It associates with spliced mRNA and not unspliced pre-mRNA. The THOC1-THOC2-THOC3 core complex alone can bind NXF1-NXT1 and promote DDX39B/UAP56 ATPase activity. TREX is recruited to spliced mRNA upstream of the exon-junction complex and functions in export via the TAP/NXF1 pathway. Other listed functions: required for efficient export of polyadenylated RNA; regulates transcriptional elongation of a subset of genes; involved in preventing R-loop formation (by similarity); a possible role in hair cell formation and hearing (by similarity). A second comment describes a pro-apoptotic pathway involving caspase-6, and a third notes a role in KSHV intronless mRNA export. The function text is paraphrased here, not quoted.
- Subunit / complex membership:
  - THO subcomplex: THOC1, THOC2, THOC3, THOC5, THOC6, THOC7.
  - THO-DDX39B complex, which multimerizes into a 28-subunit tetrameric assembly.
  - TREX complex: ALYREF/THOC4, DDX39B, SARNP/CIP29, CHTOP, plus the THO subcomplex. THOC2, THOC5 and THOC7 interact within the complex.
  - Also binds hypophosphorylated RB1, interacts with RNA polymerase II, and interacts with LUZP4.
- Subcellular location:
  - Isoform 1: nucleus speckle, nucleoplasm, nuclear matrix, and cytoplasm. Can shuttle between nucleus and cytoplasm; nuclear localization is required for apoptotic cell death.
  - Isoform 2: cytoplasm.
- Ensembl or HGNC cross-references are not in the fields returned.

**3. NCBI E-utilities esummary (db=gene, id=9984)**
- Official symbol: THOC1
- Official name: "THO complex subunit 1"
- Organism: Homo sapiens (taxid 9606)
- Chromosome: 18; map location 18p11.32
- Genomic coordinates (NC_000018.10, GRCh38): chrstart 268046, chrstop 214519, 23 exons, reported on the minus strand
- Other aliases: DFNA86, HPR1, P84, P84N5
- Other designations: THO complex subunit 1, THO complex 1, hTREX84, nuclear matrix protein p84, tho1
- OMIM: 606930
- Summary (provided by Alliance of Genome Resources, Jun 2026), paraphrased because the full text exceeds the quote limit: the gene enables identical protein binding activity and is involved in mRNA export from the nucleus. It is located in the telomeric region of chromosome, the cytoplasm, and nuclear speckles. It is part of the THO complex and the transcription export complex. It is implicated in autosomal dominant nonsyndromic deafness 86.

**Alias check against the original question:** HCC-1, Nmas and SCAF8 do not appear in any of these sources. The aliases returned are P84, HPR1, P84N5, DFNA86, tho1 and hTREX84.

**Identifiers confirmed:** HGNC:19070, UniProt Q96FV9, NCBI Gene ID 9984, Ensembl ENSG00000079134.

The esearch returned three IDs. Fetching their summaries next.

The first URL is Ccnb3, not Thoc1, so I'll run the MGI search you specified. The IMPC page returned 404, which is a permanent failure, so I won't retry it.

Three ClinVar records matched, and two of them are tied to DFNA86. I did not need the ClinVar web-page fallback because the esummary call succeeded.

**Search (esearch):** `THOC1[gene] AND "hearing"[All Fields]` returned count 3, with IDs 3600363, 2443955, 146225. The gene-only term matches 237 records, so the "hearing" term narrowed the list to these three.

**Records (esummary):**

1. **VCV003600363** (UID 3600363)
   - Variant: NM_005131.3(THOC1):c.1283C>T (p.Thr428Ile), missense, GRCh38 chr18:224105
   - Clinical significance: Uncertain significance (last evaluated 2024/08/08)
   - Review status: criteria provided, single submitter (SCV005685132, RCV005052167)
   - Condition: Hearing loss, autosomal dominant 86 (OMIM 620280, MedGen C5830340)

2. **VCV002443955** (UID 2443955)
   - Variant: NM_005131.3(THOC1):c.547C>G (p.Leu183Val), missense, GRCh38 chr18:254329. Alias L183V. ClinGen CA401651383, dbSNP rs2509932355.
   - Clinical significance: Pathogenic (last evaluated 2023/03/13)
   - Review status: no assertion criteria provided (SCV003841158, RCV003152563)
   - Condition: Hearing loss, autosomal dominant 86 (OMIM 620280, MedGen C5830340)

3. **VCV000146225** (UID 146225)
   - Variant: GRCh38/hg38 18p11.32(chr18:148963-2221286)x3, copy number gain, which spans about 2 Mb and about 40 genes. It is not a THOC1 point variant.
   - Clinical significance: Pathogenic (last evaluated 2011/01/05), a legacy record
   - Review status: no assertion criteria provided (SCV000175412, RCV000135538)
   - Condition: "See cases". It is not tied to DFNA86.

**Caveats:**
- The search used only the term "hearing". A DFNA86 record indexed under a different wording, such as "deafness" or only the DFNA86 name, could be missing. A broader query such as `THOC1[gene] AND (deafness OR DFNA86)` would check this. I did not run it because you asked for the specific steps.
- The ClinVar web page was not fetched, so I have no classification counts for THOC1 overall.

Fetched URLs:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=THOC1%5Bgene%5D+AND+%22hearing%22&retmax=50&retmode=json
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=3600363,2443955,146225&retmode=json

The quick search returned a page shell without result rows. I'll try the MGI marker query for the symbol, and the DFNA86 gene tab that the disease page linked to.

The DFNA86 gene tab links mouse Thoc1 to MGI:1919668, so I'll fetch that marker page.

The Thoc1 marker page gives the MGI ID and the embryonic lethality statement, but not the allele list or phenotype annotations. I'll fetch the allele summary and phenotype pages it links to.

The phenotype page gives the allele symbols and MGI allele IDs, and it lists no hearing or ear terms. The allele summary rows did not render. The phenotype references are shown only as J: numbers, so I'll fetch those three reference pages to get the authors and years.

ClinVar results are in (two DFNA86-linked variants). Let me verify the mouse-paper citations and check Orphanet while waiting on the remaining two agents.

All 28 queries returned HTTP 200 JSON from `https://www.ebi.ac.uk/ols4/api/search?q=<query>&ontology=<onto>&rows=3`, with spaces percent-encoded as `%20`. Labels are as the API returned them, so capitalization may differ from the query.

**HP**
- sensorineural hearing impairment → HP:0000407 (Sensorineural hearing impairment)
- tinnitus → HP:0000360 (Tinnitus)
- high-frequency hearing impairment → HP:0005101 (High-frequency hearing impairment)
- progressive hearing impairment → HP:0001730 (Progressive hearing impairment)
- adult onset → HP:0003581 (Adult onset)
- bilateral sensorineural hearing impairment → HP:0008619 (Bilateral sensorineural hearing impairment)
- unilateral deafness → HP:0009900 (Unilateral deafness)

**GO**
- THO complex → GO:0000347 (THO complex)
- mRNA export from nucleus → GO:0006406 (mRNA export from nucleus)
- apoptotic process → GO:0006915 (apoptotic process)
- transcription-coupled mRNA export → no sensible match. The top 3 were GO:0000346 (transcription export complex), GO:0000347 (THO complex) and GO:0000445 (THO complex part of transcription export complex). None is a process term with this meaning.
- intrinsic apoptotic signaling pathway by p53 class mediator → GO:0072332 (intrinsic apoptotic signaling pathway by p53 class mediator)
- TREX complex (cellular component) → GO:0000346 (transcription export complex). Matched via exact synonym "TREX complex", so the label differs from the query.

**CL**
- cochlear hair cell → CL:4023120 (cochlea auditory hair cell). Matched via exact synonym "cochlear hair cell".
- inner hair cell → CL:0000589 (cochlear inner hair cell). Matched via broad synonym "inner hair cell".
- outer hair cell → CL:0000601 (cochlear outer hair cell)
- auditory hair cell → CL:0000202 (auditory hair cell)
- supporting cell of cochlea → CL:0002315 (supporting cell of cochlea)

**UBERON**
- cochlea → UBERON:0001844 (cochlea)
- organ of Corti → UBERON:0002227 (spiral organ of cochlea). Matched via related synonym "organ of Corti".
- inner ear → no sensible match. The top 3 were UBERON:0005973 (blood-inner ear barrier), UBERON:2005415 (inner ear foramen) and UBERON:0003950 (inner ear canal). None is labeled "inner ear". I did not fetch further rows.
- neuromast → UBERON:0008904 (neuromast)

**MONDO**
- hearing loss, autosomal dominant 86 → MONDO:0859524 (hearing loss, autosomal dominant 86). Confirmed; the only hit (numFound 1).
- nonsyndromic genetic hearing loss → MONDO:0019497 (nonsyndromic genetic hearing loss)
- autosomal dominant nonsyndromic hearing loss → MONDO:0019587 (autosomal dominant nonsyndromic hearing loss)

**NCBITaxon**
- Danio rerio → NCBITaxon:7955 (Danio rerio)
- Mus musculus → NCBITaxon:10090 (Mus musculus)
- Homo sapiens → NCBITaxon:9606 (Homo sapiens)

## Thoc1 mouse models: MGI, IMPC, and DFNA86 report

**Caveat on the sources:** the IMPC page is not in this report, and the MGI reference pages did not render their citations, so the knockout papers have no authors, years, or PMIDs.

### 1. MGI

- **The first URL is the wrong gene.** MGI:2183443 is **Ccnb3** (cyclin B3). Its only allele is targeted/endonuclease-mediated, and its phenotype is abnormal female meiosis and female infertility.
- **Correct gene:** **Thoc1**, THO complex 1, **MGI:1919668** (NCBI Gene 225160). Synonyms: 3110002N20Rik, MGC:28284, NMP-84. Chr18 at 4.91 cM.
- **Viability:** MGI states: "Mutations in this gene result in embryonic lethality around implantation in homozygotes."
- **Alleles:** the marker page counts 21 alleles: 7 targeted, 8 gene-trapped, and 6 endonuclease-mediated. Only four are named in the phenotype annotations. The page does not label any allele as knockout, hypomorph, or conditional. Types below are inferred from MGI's tm/em naming convention.
  - **Thoc1tm1Dwg** (MGI:3512076), targeted
  - **Thoc1tm2Dwg** (MGI:3698313), targeted
  - **Thoc1tm2.1Dwg** (MGI:3698314), targeted
  - **Thoc1em1(IMPC)Ccpcz** (MGI:6367976), endonuclease-mediated, on C57BL/6NCrl
- **Phenotype annotations (21 terms from 4 alleles in 3 backgrounds):**
  - **Thoc1tm1Dwg homozygotes** (129S4 background): embryonic lethality at implantation, complete penetrance (MP:0011093); absent inner cell mass; failure of blastocyst to hatch; increased embryonic tissue cell apoptosis.
  - **Thoc1tm2Dwg homozygotes**: decreased body size; decreased body weight; decreased embryo size.
  - **Thoc1tm1Dwg / tm2Dwg compound**: decreased embryo size; lethality throughout fetal growth and development, complete penetrance (MP:0011099).
  - **Thoc1tm2.1Dwg homozygotes**: abnormal embryonic tissue morphology; embryonic lethality before implantation, complete penetrance (MP:0011094).
  - **Thoc1em1(IMPC)Ccpcz homozygotes**: embryonic lethality prior to organogenesis (MP:0013292); embryonic lethality prior to tooth bud stage (MP:0013293); preweaning lethality, complete penetrance (MP:0011100).
  - **Thoc1em1(IMPC)Ccpcz heterozygotes**: abnormal adipose tissue amount; abnormal lean body mass; decreased lean body mass; increased kidney weight; increased total body fat amount; abnormal mean corpuscular volume; increased mean corpuscular volume; increased mean corpuscular hemoglobin.
- **Hearing/ear:** no hearing, vestibular, or ear phenotype terms appear in the annotations. The phenotype overview links only adipose, cellular, embryo, growth/size/body, hematopoietic, mortality/aging, and renal/urinary.
- **Growth:** covered by the decreased body size, decreased body weight, decreased embryo size, and lethality-during-fetal-growth terms above.
- **References:** the phenotype annotations cite J:109614 (tm1Dwg), J:117869 (tm2Dwg and tm2.1Dwg), and J:211773 (IMPC em1). Their citations did not render, so I could not confirm authors, years, or PMIDs. The marker page also shows the earliest reference as J:65060 (Kawai et al., Nature 2001, cDNA collection) and the latest as J:345621 (Adams et al., Nature 2024, micronucleus formation). Neither is a knockout paper.

### 2. IMPC

- **Not retrieved.** https://www.mousephenotype.org/data/genes/Thoc1 returned HTTP 404. I did not retry, so I have no IMPC viability call, significant-phenotype list, or ABR data.
- The only IMPC-derived information is the MGI annotations for Thoc1em1(IMPC)Ccpcz above, which show homozygous embryonic/preweaning lethality and heterozygous body-composition and hematology changes.

### 3. DFNA86 (OMIM:620280) in MGI

- **Disease:** autosomal dominant nonsyndromic deafness 86, **DOID:0070610**. Synonyms: DFNA86, autosomal dominant deafness 86. Definition: late-onset progressive hearing loss through p53-mediated hair cell apoptosis, caused by heterozygous THOC1 mutation on 18p11.
- **Models: 0.** The disease page shows "Models (0)", so MGI has no mouse model annotated to DFNA86.
- **Genes: 1.** The only linked gene is human THOC1 (HGNC:19070), mapped to mouse Thoc1 (MGI:1919668). The page does not link any mouse allele to the disease.

### URLs read

- https://www.informatics.jax.org/marker/MGI:2183443 (Ccnb3, not Thoc1)
- https://www.informatics.jax.org/quicksearch/summary?queryType=exactPhrase&query=Thoc1 (no result rows rendered)
- https://www.informatics.jax.org/marker/summary?nomen=Thoc1 (no result rows rendered)
- https://www.informatics.jax.org/disease/geneTab/DOID:0070610
- https://www.informatics.jax.org/marker/MGI:1919668
- https://www.informatics.jax.org/allele/summary?markerId=MGI:1919668 (allele rows did not render)
- https://www.informatics.jax.org/marker/phenotypes/MGI:1919668
- https://www.informatics.jax.org/reference/J:109614, J:117869, J:211773 (citations did not render)
- https://informatics.jax.org/disease/OMIM:620280
- https://www.mousephenotype.org/data/genes/Thoc1 (HTTP 404, not retried)

Ontology terms verified. Let me get a few more terms (inner ear, NCIT treatment terms) from the same agent while the mouse-model and citation agents finish.

**Task 1: PubMed summaries**

| PMID | Authors | Title | Journal | Year |
|---|---|---|---|---|
| 32776944 | Zhang L et al. (15 authors) | THOC1 deficiency leads to late-onset nonsyndromic hearing loss through p53-mediated hair cell apoptosis. | PLoS Genet | 2020 |
| 19307311 | Wang X et al. (8 authors) | Thoc1 deficiency compromises gene expression necessary for normal testis development in the mouse. | Mol Cell Biol | 2009 |
| 39058882 | Ouyang G et al. (6 authors) | A patient with 18p11.32-p11.21 deletion have monaural deafness caused by an inadequate haplodose of THOC1: A case report. | Medicine (Baltimore) | 2024 |

Note: 32776944 is a hearing-loss paper, not the embryonic-lethality paper you asked about.

**Esearch** (term `Thoc1 AND "embryonic" AND mouse`): count 8, idlist 32848183, 32776944, 27001308, 24830368, 23816884, 20051105, 17211872, 16705185. I summarized the six I had not already covered:

- 32848183: Tsai SM et al., "Newly identified Gon4l/Udu-interacting proteins implicate novel functions." Sci Rep, 2020. Not Thoc1-specific.
- 27001308: Chinnam M et al., "Evaluating Effects of Hypomorphic Thoc1 Alleles on Embryonic Development in Rb1 Null Mice." Mol Cell Biol, 2016.
- 24830368: Pitzonka L et al., "The Thoc1 encoded ribonucleoprotein is required for myeloid progenitor cell homeostasis in the adult mouse." PLoS One, 2014.
- 23816884: Pitzonka L et al., "The THO ribonucleoprotein complex is required for stem cell homeostasis in the adult mouse small intestine." Mol Cell Biol, 2013.
- 20051105: Mancini A et al., "THOC5/FMIP, an mRNA export TREX complex protein, is essential for hematopoietic primitive cell survival in vivo." BMC Biol, 2010. Concerns THOC5, not THOC1.
- 17211872: Wang X et al., "An allelic series for studying the mouse Thoc1 gene." Genesis, 2007.
- 16705185: Wang X, Chang Y, Li Y, Zhang X, Goodrich DW, "Thoc1/Hpr1/p84 is essential for early embryonic development in the mouse." Mol Cell Biol, June 2006.

**The paper you asked for:** PMID **16705185**, "Thoc1/Hpr1/p84 is essential for early embryonic development in the mouse," Mol Cell Biol, 2006 (Jun). This matches the Wang X / Goodrich DW authorship and the 2006 date. The esummary does not include the abstract, so the null-mice lethality finding is inferred from the title and I have not confirmed it from the abstract.

**Task 2: Orphanet**

Orphanet could not be read. The fetch of https://www.orpha.net/en/disease/gene/THOC1 returned HTTP 200, but the body was a browser verification challenge ("Vérification de la connexion...", protected by haphash), not the gene page. So I cannot say whether any Orphanet disorder is linked to THOC1, and I did not find an ORPHA code for DFNA or for "Rare autosomal dominant non-syndromic sensorineural deafness." I did not try the search URL, since it is on the same blocked host. Fetching it again would likely hit the same challenge.

I also could not confirm the "DFNA86" designation from these sources. The 2020 PLoS Genet paper (32776944) is the hearing-loss paper for THOC1 that I found.

Read: the three esummary URLs above, the esearch URL, and https://www.orpha.net/en/disease/gene/THOC1 (blocked).

Results for the four follow-up lookups. All were fetched from the OLS4 search API (HTTP 200) at the URLs you gave, with spaces percent-encoded and `poly(A)+` encoded as `poly(A)%2B`.

**UBERON**
- inner ear (exact=true) → UBERON:0001846 (internal ear). The only hit (numFound 1). "inner ear" is an exact synonym here, not the label, so the label is "internal ear".

**NCIT**
- Hearing Aid → NCIT:C183182 (Hearing Aid)
- Cochlear Implantation → no exact match in the top 3. The top hit is NCIT:C157820 (Cochlear Implant), which is a device, not a procedure.
- Cochlear Implant Procedure → NCIT:C219863 (Cochlear Implant Revision Surgery). The only hit (numFound 1). This is a revision procedure, so it is not a close match for cochlear implantation in general.
- Genetic Counseling → NCIT:C15240 (Genetic Counseling)

**HP**
- Postlingual sensorineural hearing impairment → HP:0008596 (Postlingual sensorineural hearing impairment). The only hit (numFound 1).

**GO**
- poly(A)+ mRNA export from nucleus → GO:0016973 (poly(A)+ mRNA export from nucleus)
- R-loop processing → GO:0062176 (R-loop processing). Exact synonym: R-loop disassembly.

All research is complete. I now have the primary literature, database records, ClinVar variants, mouse model data, and verified ontology terms. Here is the full report.

---

# Research Report: Hearing Loss, Autosomal Dominant 86 (DFNA86) — THOC1

**Scope note:** This report covers the disease defined by MONDO:0859524 (hearing loss, autosomal dominant 86), OMIM #620280, caused by heterozygous variants in **THOC1** (HGNC:19070). The entire evidence base for this gene–disease relationship rests on **one large Chinese family** reported in a single 2020 PLoS Genetics paper (Zhang et al., PMID 32776944), supported by zebrafish functional work, plus **one 2024 single-patient case report** of a contiguous-gene deletion (PMID 39058882). OMIM flags the association as provisional (question-marked, mapping key 3), and ClinGen has not curated it ([Monarch curation issue](https://github.com/monarch-initiative/dismech/issues/24146)). Statements below should be read against that thin evidence base; sections where no disease-specific data exist say so explicitly rather than extrapolating.

---

## 1. Disease Information

**Overview.** DFNA86 is an autosomal dominant, nonsyndromic, sensorineural hearing loss caused by heterozygous mutation of *THOC1* on chromosome 18p11.32. Per the OMIM-derived definition in [MedGen C5830340](https://www.ncbi.nlm.nih.gov/medgen/C5830340), it is characterized by "late-onset progressive hearing loss through p53 (TP53; 191170)-mediated hair cell apoptosis." In the index family, hearing loss began mildly in the fourth decade of life, affected high frequencies first, and progressed to severe-to-profound loss by the seventh to eighth decades; all affected members reported tinnitus, with no vestibular dysfunction or other clinical abnormalities (Zhang et al. 2020, PLoS Genet, PMID 32776944, [PMC7444544](https://pmc.ncbi.nlm.nih.gov/articles/PMC7444544/)). The authors stated: "This is to our knowledge the first human disease associated with THOC1 mutations."

**Identifiers:**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0859524 (hearing loss, autosomal dominant 86) |
| OMIM (phenotype) | [#620280](https://omim.org/entry/620280) |
| OMIM (gene) | [*606930 (THOC1)](https://omim.org/entry/606930) |
| MedGen | C5830340 (UID 1840976) |
| Disease Ontology | [DOID:0070610](https://disease-ontology.org/term/DOID:0070610) |
| Orphanet | No entry identified (Orphanet could not be queried in this session; MedGen lists no Orphanet cross-reference) |
| ICD-10/ICD-11 | No disease-specific code; falls under general sensorineural hearing loss codes (not retrievable at the DFNA86 level) |

**Synonyms:** DFNA86; deafness, autosomal dominant 86; hearing loss, autosomal dominant 86; autosomal dominant nonsyndromic deafness 86; THOC1-related nonsyndromic hearing loss. Parent class: MONDO:0019587 (autosomal dominant nonsyndromic hearing loss), itself under MONDO:0019497 (nonsyndromic genetic hearing loss).

**Information source type:** Aggregated disease-level resources (OMIM, MedGen, ClinVar, MGI) plus two primary publications describing individual pedigrees/patients. No EHR-derived or registry data exist for this condition.

## 2. Etiology

**Causal factors.** Purely genetic (Mendelian, monogenic). The reported cause is the heterozygous missense variant NM_005131.3:c.547C>G (p.Leu183Val) in *THOC1*, identified by genome-wide linkage (maximum LOD 4.93; 1.57-Mb critical interval at 18p11.3) plus whole-exome sequencing in a four-generation family with "at least 15 members affected by adulthood-onset hearing loss within 4 generations" (PMID 32776944). A second line of evidence is a de novo ~14.95-Mb 18p11.32–p11.21 deletion encompassing *THOC1* and 57 other protein-coding genes in a girl with unilateral (right) congenital deafness; the authors proposed "THOC1 HI [haploinsufficiency] may cause unilateral deafness" (Ouyang et al. 2024, Medicine 103(30):e39048, PMID 39058882, [PMC11272337](https://pmc.ncbi.nlm.nih.gov/articles/PMC11272337/)) — but that attribution is a hypothesis in a single multi-gene deletion case, not proof.

**Genetic risk factors.** Carrying a pathogenic heterozygous *THOC1* variant is the only established risk factor. No susceptibility loci, modifier genes, or polygenic contributions have been reported for DFNA86.

**Environmental risk factors / protective factors.** None studied for DFNA86 specifically. Because the phenotype is late-onset and progressive and mechanistically overlaps with age-related hair-cell apoptosis (PMID 32776944), generic cochlear insults (noise exposure, ototoxic drugs) are plausible aggravators by analogy with other progressive DFNA conditions, but this is inference, not retrieved evidence. No protective variants or exposures have been reported.

**Gene–environment interactions.** No data available (nothing in CTD-indexed literature was retrievable for this phenotype; no studies found).

## 3. Phenotypes

All phenotype data derive from the single index family (9 affected members formally studied; ≥15 affected by history) unless noted (PMID 32776944). HPO terms below were verified against OLS4; MedGen lists the first four as the HPO-derived clinical features of this condition.

| Phenotype | HPO term | Type | Onset | Severity/progression | Frequency in affected |
|---|---|---|---|---|---|
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | Clinical sign (audiometric) | 4th decade | Mild at onset → severe-to-profound by 7th–8th decades; progressive | All affected (defining feature) |
| Bilateral, symmetric loss | HP:0008619 (Bilateral sensorineural hearing impairment) | Clinical sign | — | Symmetric audiograms in affected members | All affected in family SH |
| High-frequency predominance | HP:0005101 (High-frequency hearing impairment) | Clinical sign | Early disease | High frequencies affected first | Typical configuration |
| Progressive course | HP:0001730 (Progressive hearing impairment) | Course modifier | — | Decades-long progression | All affected |
| Postlingual onset | HP:0008596 (Postlingual sensorineural hearing impairment); HP:0003581 (Adult onset) | Onset modifier | Adult | — | All affected |
| Tinnitus | HP:0000360 (Tinnitus) | Symptom | — | Not graded | "All affected subjects reported tinnitus" (PMID 32776944) |
| Unilateral deafness (deletion case only) | HP:0009900 (Unilateral deafness) | Clinical sign | Congenital (failed newborn screen) | Right ear; ABR click threshold 80 dB nHL, ASSR average 80 dB, absent DPOAEs and stapedial reflex | Single patient (PMID 39058882); atypical of DFNA86 proper |

**Explicitly absent features:** vestibular dysfunction and other clinical abnormalities "were not observed"; temporal bone CT showed no inner ear malformation (PMID 32776944). MedGen nonetheless lists "Abnormal vestibular function" and "Abnormal inner ear morphology" among HPO-sourced features — these appear to be hierarchy/annotation artifacts and conflict with the primary report; the primary literature should take precedence.

**Quality of life.** No disease-specific QoL studies exist. By analogy with other adult-onset progressive DFNA conditions (e.g., DFNA2, where "by age 70, all affected persons reach severe-to-profound impairment" per [GeneReviews NBK1209](https://www.ncbi.nlm.nih.gov/books/NBK1209/)), expected impacts include communication difficulty, social isolation, and occupational limitation in mid-to-late adulthood, compounded by chronic tinnitus. This is extrapolation, not measured data.

## 4. Genetic/Molecular Information

**Causal gene.** *THOC1* — HGNC:19070 (THO complex subunit 1); NCBI Gene 9984; Ensembl ENSG00000079134; UniProt Q96FV9; OMIM *606930; location 18p11.32 (GRCh38 chr18:214,519–268,046, minus strand, 23 exons per NCBI esummary). Aliases: HPR1, P84, P84N5, hTREX84, "nuclear matrix protein p84"; NCBI lists DFNA86 itself as a gene alias. MANE Select transcript: NM_005131.3 / ENST00000261600.11 (HGNC REST, retrieved this session).

**Pathogenic variants (all known):**

1. **NM_005131.3:c.547C>G (p.Leu183Val)** — missense; GRCh38 chr18:254329; dbSNP rs2509932355; ClinVar **VCV002443955**, classified *Pathogenic* (last evaluated 2023-03-13) for "Hearing loss, autosomal dominant 86," review status: no assertion criteria provided (single submitter) — i.e., ACMG-criteria-based classification has not been independently asserted in ClinVar. OMIM allelic variant 606930.0001. The leucine 183 residue lies in the elongation-factor-like (efThoc1) domain and is conserved from human to fruit fly. The variant fully segregated with hearing loss in family SH and "was not seen in public databases GnomAD, ExAC, 1000genomes and 1000 Chinese Han normal hearing controls"; predicted damaging by MutationTaster, PROVEAN, and SIFT. Although c.547C>G creates a potential novel splice-donor sequence, RT-PCR on patient blood showed no altered transcript (PMID 32776944). Germline origin; functional class: **loss of function / hypomorphic** — the mutant human mRNA failed to rescue zebrafish *thoc1*-deficient hair-cell loss while wild-type mRNA rescued it.
2. **NM_005131.3:c.1283C>T (p.Thr428Ile)** — missense; GRCh38 chr18:224105; ClinVar **VCV003600363**, *Uncertain significance* (2024-08-08, criteria provided, single submitter) for DFNA86. No publication retrieved for this variant.
3. **18p11.32–p11.21 deletion (~14.95 Mb, 58 genes incl. THOC1)** — de novo, germline, classified pathogenic as a CNV; proposed (not proven) to cause unilateral deafness via THOC1 haploinsufficiency (PMID 39058882). *THOC1* is predicted haploinsufficient: gnomAD pLI ≥ 0.9 with LOEUF upper CI < 0.35, and DECIPHER pHaplo ≥ 0.86, as cited in that report.

**Allele frequency:** p.Leu183Val is absent from population databases (above); no non-synonymous *THOC1* variant exceeded minor allele frequency ~0.002 in gnomAD per the 2020 paper's screen.

**Modifier genes, epigenetics, chromosomal abnormalities:** No modifier genes or epigenetic mechanisms reported. The only chromosomal abnormality is the 18p deletion case above.

## 5. Environmental Information

No environmental, lifestyle, or infectious contributors have been reported for DFNA86. The disease is monogenic. (No CTD or epidemiological records specific to this condition were retrievable.) Generic hazards to residual hearing — ototoxic aminoglycosides, cisplatin, occupational noise — are relevant to counseling by analogy with progressive sensorineural loss generally, but no DFNA86-specific studies exist.

## 6. Mechanism / Pathophysiology

**Causal chain** (steps 1–2 demonstrated in humans at the genetic level; steps 3–6 demonstrated in zebrafish and inferred for human cochlea; evidence per Zhang et al. 2020, PMID 32776944):

1. Heterozygous *THOC1* c.547C>G (p.Leu183Val) **reduces THOC1 function** (hypomorphic allele; mutant mRNA fails rescue in zebrafish) — *demonstrated in model*.
2. Reduced THOC1 **impairs the THO/TREX complex**, GO:0000347 (THO complex) / GO:0000346 (transcription export complex), which couples transcription to mRNA processing and nuclear export — *inferred from THOC1's known biochemistry* (UniProt Q96FV9: component of THO subcomplex of TREX; binds spliced mRNA; promotes DDX39B/UAP56 ATPase activity; required for efficient poly(A)+ RNA export, GO:0016973; prevents R-loop formation, related process GO:0062176).
3. Defective mRNA biogenesis/export **leads to broad transcriptome dysregulation** in sensory tissue: in *thoc1*-mutant zebrafish at 48 hpf, 455 genes were up- and 1,312 down-regulated, with KEGG enrichment of 35 pathways including **p53 signaling, DNA replication, and cell cycle** — *demonstrated in zebrafish*.
4. Dysregulation **activates p53 signaling** (p53, bax, casp3, casp9 up-regulated by RT-qPCR) — *demonstrated in zebrafish*; GO:0072332 (intrinsic apoptotic signaling pathway by p53 class mediator).
5. p53 activation **results in hair-cell apoptosis** (GO:0006915): TUNEL showed ~45% apoptosis of hair cells and supporting cells in mutant neuromasts; ~83% of residual hair cells were morphologically abnormal — *demonstrated in zebrafish*. Critically, "Depletion of p53 or applying the p53 inhibitor Pifithrin-α significantly rescued the hair cell loss," establishing p53-dependence.
6. Cumulative hair-cell loss over decades **manifests as late-onset, progressive, high-frequency sensorineural hearing loss** — *inferred*; the zebrafish larval model "cannot recapture the late-onset, progressive hearing loss phenotype" of patients, and the authors noted a mouse model would be required.

**Branch (unproven):** complete loss of one *THOC1* copy (haploinsufficiency) → possibly congenital unilateral deafness (single 18p-deletion case, PMID 39058882); mechanism and gene attribution unconfirmed.

**Cell types and localization.** THOC1 protein is expressed in both inner and outer hair cells of the neonatal (P0) mouse cochlea, enriched in the nucleus; in zebrafish it is enriched in developing neuromasts (PMID 32776944). Relevant cell types: CL:0000202 (auditory hair cell), CL:4023120 (cochlea auditory hair cell), CL:0000589 (cochlear inner hair cell), CL:0000601 (cochlear outer hair cell), CL:0002315 (supporting cell of cochlea). Subcellular: nucleoplasm/nuclear speckles/nuclear matrix with nucleocytoplasmic shuttling (UniProt Q96FV9).

**Protein dysfunction class:** partial loss of function (hypomorph), not aggregation or dominant-negative — though haploinsufficiency versus dominant-negative was not formally distinguished in the human family. UniProt also records an older, separate pro-apoptotic activity of the p84N5 nuclear death domain acting via caspase-6, and binding of hypophosphorylated RB1; these have not been tied to the deafness mechanism.

**Metabolic, immune, epigenetic involvement:** none reported. **Omics:** the only molecular profiling is the zebrafish bulk transcriptome described above; no human transcriptomic, proteomic, metabolomic, single-cell, or spatial data exist for DFNA86. No CRISPR/RNAi screens specific to this disease were found.

## 7. Anatomical Structures Affected

- **Primary organ:** inner ear — UBERON:0001846 (internal ear), specifically the cochlea — UBERON:0001844 (cochlea) and its sensory epithelium, UBERON:0002227 (spiral organ of cochlea). In zebrafish models, the lateral-line neuromasts — UBERON:0008904 (neuromast) — and otic vesicle hair cells are affected.
- **Secondary organs:** none; the condition is nonsyndromic, with normal vestibular function and normal temporal-bone CT (PMID 32776944). (The multi-organ features in the 2024 deletion case — hypotonia, developmental delay, ventriculomegaly, hepatomegaly, renal hamartomas — reflect the 58-gene deletion, not DFNA86.)
- **Cells:** cochlear inner and outer hair cells (CL:0000589, CL:0000601) and supporting cells (CL:0002315), per expression and zebrafish apoptosis data.
- **Subcellular:** nucleus — THOC1 functions in nuclear mRNA export; localized to nuclear speckles/nucleoplasm/nuclear matrix (UniProt Q96FV9); GO:0000347 (THO complex), GO:0000346 (transcription export complex).
- **Lateralization:** bilateral and symmetric in the index family; the single deletion case was unilateral (right).

## 8. Temporal Development

- **Onset:** adult (postlingual), "beginning mildly during the fourth decade" (PMID 32776944) — HP:0003581 (Adult onset). Insidious.
- **Progression:** slowly progressive over decades; high frequencies first, progressing to "severe-to-profound in the seventh and eighth decades." Chronic, lifelong; no remission described. Rate not quantified (no serial-audiometry natural-history study exists).
- **Critical periods:** none established. The decades between onset and severe loss are the plausible window for hearing habilitation and for any future otoprotective intervention; the zebrafish p53-rescue data (Pifithrin-α) suggest a pharmacologically addressable window in principle, but this is preclinical only.

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant (OMIM #620280; segregation in a 4-generation pedigree, LOD 4.93).
- **Epidemiology:** no prevalence or incidence estimates exist. The disease is known from **one family (≥15 affected, Han Chinese, Jiangsu Province, China)** plus arguably one unrelated deletion patient (also Chinese). It is exceedingly rare. For context, autosomal dominant inheritance accounts for roughly 19–25% of nonsyndromic genetic hearing loss overall ([GeneReviews Genetic Hearing Loss Overview, NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/); [Wikipedia/NIH summary](https://en.wikipedia.org/wiki/Nonsyndromic_deafness)), and DFNA86 is one of >50 mapped DFNA genes.
- **Penetrance:** apparently complete, age-dependent in the index family (the linkage model assumed full dominant penetrance); no formal penetrance estimate published.
- **Expressivity:** audiograms were reported symmetric and consistent among affected members; variability not formally analyzed.
- **Anticipation, germline mosaicism, founder effects, consanguinity:** none reported. **Carrier frequency:** not applicable (dominant); pathogenic variant absent from gnomAD/ExAC/1000 Genomes (PMID 32776944).
- **Demographics:** both sexes affected in the pedigree (dominant transmission); no sex ratio, geographic, or ethnic distribution data beyond the single Chinese family.

## 10. Diagnostics

- **Audiological work-up:** pure-tone audiometry demonstrating bilateral, symmetric, high-frequency-sloping sensorineural loss with adult onset and progression; in the pediatric deletion case, ABR (click threshold 80 dB nHL right), ASSR (average 80 dB at 0.5–4 kHz), absent DPOAEs, and absent stapedial reflex were used (PMID 39058882). Vestibular testing is expected normal; temporal-bone CT/MRI expected normal (no inner-ear malformation; PMID 32776944).
- **Genetic testing (the definitive diagnostic):** comprehensive hearing-loss **multigene panel** or **exome/genome sequencing** — the standard approach for nonsyndromic hearing loss per GeneReviews ([NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/)). *THOC1* is a recent addition and may not be on older commercial panels, so exome/genome sequencing with current gene lists is the more reliable route; the index family itself was solved by linkage plus WES, and the deletion case by genome sequencing/CNV analysis. Chromosomal microarray detects *THOC1*-spanning deletions. Karyotype, FISH, mtDNA, and repeat-expansion testing have no specific role. ClinVar currently holds only the two SNVs listed in §4 for this condition. No clinical biomarkers, omics-based diagnostics, or standardized clinical criteria exist.
- **Differential diagnosis:** other adult-onset progressive high-frequency DFNA forms — e.g., DFNA2/*KCNQ4* (GeneReviews [NBK1209](https://www.ncbi.nlm.nih.gov/books/NBK1209/)), DFNA5/*GSDME* ([example report, PMC7489037](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7489037/)), DFNA36/*TMC1*, and age-related/noise-induced hearing loss. These are clinically indistinguishable; only molecular testing separates them.
- **Screening:** standard newborn hearing screening will *not* detect classic DFNA86 (onset is in adulthood). Cascade/predictive testing of at-risk adult relatives after a familial variant is identified is the applicable screening strategy.

## 11. Outcome / Prognosis

- **Survival/mortality:** no excess mortality; nonsyndromic hearing loss does not shorten life expectancy (no contrary data retrieved).
- **Morbidity:** progressive bilateral hearing disability, reaching severe-to-profound by the seventh–eighth decades (PMID 32776944), with chronic tinnitus. Hearing is not expected to recover spontaneously; hair-cell loss by apoptosis is irreversible in mammals.
- **Prognostic factors/biomarkers:** none established beyond carrying the variant; age is the de facto driver of severity. No DFNA86-specific QoL or disability outcome studies exist.

## 12. Treatment

No disease-specific or molecular therapy exists. Management follows standard care for progressive adult-onset sensorineural hearing loss (per GeneReviews guidance for analogous DFNA conditions, [NBK1209](https://www.ncbi.nlm.nih.gov/books/NBK1209/), [NBK1536](https://www.ncbi.nlm.nih.gov/books/NBK1536/), [NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/)):

- **Hearing aids** — NCIT:C183182 (Hearing Aid) — for mild-to-moderate stages.
- **Cochlear implantation** — device term NCIT:C157820 (Cochlear Implant) — for severe-to-profound stages; expected effective because the pathology is cochlear (hair-cell loss) with presumably preserved spiral ganglion function, though no DFNA86 implant outcomes have been published.
- **Tinnitus management** (sound therapy, counseling) and communication support/audiological rehabilitation.
- **Genetic counseling** — NCIT:C15240 (Genetic Counseling) — see §13.
- **Pharmacotherapy/gene therapy:** none. The preclinical observation that p53 inhibition (Pifithrin-α) or p53 depletion rescues hair-cell loss in *thoc1*-deficient zebrafish (PMID 32776944) identifies p53-mediated apoptosis as a candidate therapeutic target, but no compound has been tested in mammals for this indication, and systemic p53 inhibition carries oncologic risk (my assessment, not a retrieved claim). No DFNA86 trials were found; searching ClinicalTrials.gov for "THOC1" returned nothing relevant in this session's searches.

## 13. Prevention

- **Primary prevention:** not possible for an inherited variant; preimplantation genetic testing and prenatal diagnosis are technically feasible for families with a known pathogenic variant (standard options for any monogenic dominant disorder; counseling per ACMG/NSGC norms).
- **Secondary prevention:** cascade genetic testing of first-degree relatives (50% recurrence risk per offspring of an affected parent), with baseline and serial audiometry in variant carriers so amplification can start promptly — the approach GeneReviews recommends for analogous DFNA conditions ([NBK1209](https://www.ncbi.nlm.nih.gov/books/NBK1209/)).
- **Tertiary prevention:** protecting residual hearing — avoidance of excessive noise and ototoxic medications (aminoglycosides, cisplatin) is prudent generic advice for progressive SNHL; no DFNA86-specific evidence.
- **Genetic counseling:** autosomal dominant; each child of an affected individual has a 50% risk. Late onset means at-risk individuals are typically asymptomatic into their 30s.

## 14. Other Species / Natural Disease

- No naturally occurring *THOC1*-associated deafness is known in any non-human species; no OMIA entry was identified in this session's searches.
- **Orthologs:** mouse *Thoc1* (MGI:1919668; NCBI Gene 225160; chromosome 18) — NCBITaxon:10090 (Mus musculus); zebrafish *thoc1* — NCBITaxon:7955 (Danio rerio); human *THOC1* — NCBITaxon:9606 (Homo sapiens). The THO complex is deeply conserved: the founding member Hpr1 is a yeast protein, and "a functional orthologue of Hpr1p has been identified in metazoan species and is variously known as Thoc1, Hpr1, or p84" (mouse literature via [PMC1489088](https://pmc.ncbi.nlm.nih.gov/articles/PMC1489088); the p.Leu183 residue is conserved human-to-fruit-fly, PMID 32776944).
- No zoonotic or veterinary relevance.

## 15. Model Organisms

**Zebrafish (the disease-relevant model; PMID 32776944):**
- CRISPR *thoc1* mutant (exon 20 frameshift, hypomorphic) and splice-blocking morpholino knockdown. Both show reduced neuromast numbers, reduced hair cells per neuromast/trunk and in the otic vesicle at 3–4 dpf, ~83% abnormal morphology in residual hair cells, ~45% TUNEL-positive apoptosis, and reduced C-startle (acoustic) response. Rescue: wild-type human *THOC1* or zebrafish *thoc1* mRNA restores hair cells; the patient c.547C>G mRNA does not; p53 depletion or Pifithrin-α rescues hair-cell loss.
- **Limitation (authors' own):** the larval zebrafish "cannot recapture the late-onset, progressive hearing loss phenotype" of patients; it models hair-cell vulnerability, not the human time course.

**Mouse (gene biology only — no hearing model exists):**
- *Thoc1* null (Thoc1^tm1Dwg, MGI:3512076): homozygous **embryonic lethal around implantation**, complete penetrance (MP annotations at MGI:1919668); inner cell mass cells "rapidly lose viability coincident with Thoc1 protein loss" (Wang et al. 2006, Mol Cell Biol, PMID 16705185, [PMC1489088](https://pmc.ncbi.nlm.nih.gov/articles/PMC1489088)).
- Hypomorphic allelic series (Thoc1^tm2Dwg, tm2.1Dwg; allelic series described in Wang et al. 2007, Genesis, PMID 17211872): viable but dwarfed (decreased body size/weight), with severely compromised gametogenesis — "male infertility is associated with a loss in spermatocyte viability" (Wang et al. 2009, Mol Cell Biol, PMID 19307311).
- Other hypomorph phenotypes: required for adult intestinal stem-cell homeostasis (Pitzonka et al. 2013, PMID 23816884) and myeloid progenitor homeostasis (Pitzonka et al. 2014, PMID 24830368); interaction with *Rb1* in development (Chinnam et al. 2016, PMID 27001308).
- IMPC allele Thoc1^em1(IMPC)Ccpcz (MGI:6367976): homozygous embryonic/preweaning lethal; heterozygotes show body-composition and red-cell-index changes but **no hearing phenotype annotated** (no ABR deficit recorded; note the IMPC gene page itself returned 404 this session, so this comes via MGI annotations).
- **MGI lists zero mouse models for DFNA86** ([MGI disease page OMIM:620280](https://informatics.jax.org/disease/OMIM:620280)); the 2020 authors explicitly noted a mouse model "should be required" to confirm the late-onset cochlear mechanism — this remains the key open gap.

**Cell/in vitro models:** none reported for DFNA86.

---

## Key Evidence Base (complete, as of December 2026)

1. **Zhang L, et al.** THOC1 deficiency leads to late-onset nonsyndromic hearing loss through p53-mediated hair cell apoptosis. *PLoS Genet.* 2020;16(8):e1008953. PMID 32776944; DOI 10.1371/journal.pgen.1008953. ([PMC7444544](https://pmc.ncbi.nlm.nih.gov/articles/PMC7444544/); [journal](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1008953)) — human genetics + zebrafish mechanism; the founding and essentially sole disease-defining paper.
2. **Ouyang G, et al.** A patient with 18p11.32-p11.21 deletion have monaural deafness caused by an inadequate haplodose of THOC1: A case report. *Medicine (Baltimore).* 2024;103(30):e39048. PMID 39058882. ([PMC11272337](https://pmc.ncbi.nlm.nih.gov/articles/PMC11272337/)) — suggestive haploinsufficiency case; multi-gene deletion, causality unproven.
3. Mouse gene biology: PMIDs 16705185, 17211872, 19307311, 23816884, 24830368, 27001308 (Goodrich lab and successors).
4. Databases consulted this session: [OMIM #620280](https://omim.org/entry/620280) / [*606930](https://omim.org/entry/606930); [MedGen C5830340](https://www.ncbi.nlm.nih.gov/medgen/C5830340); ClinVar (VCV002443955, VCV003600363); HGNC/UniProt/NCBI Gene REST APIs; [MGI:1919668](https://www.informatics.jax.org/marker/MGI:1919668) and [MGI disease page](https://informatics.jax.org/disease/OMIM:620280); [Disease Ontology DOID:0070610](https://disease-ontology.org/term/DOID:0070610); [GeneReviews NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/), [NBK1209](https://www.ncbi.nlm.nih.gov/books/NBK1209/), [NBK1536](https://www.ncbi.nlm.nih.gov/books/NBK1536/); EBI OLS4 for all ontology IDs. MalaCards (HTTP 403) and Orphanet (bot challenge) could not be read; no Orphanet entry for DFNA86 was identifiable via MedGen cross-references.

**Curation caveats for the knowledge base:** (a) OMIM marks the gene–disease relationship as provisional; ClinGen has not curated THOC1 ([Monarch issue #24146](https://github.com/monarch-initiative/dismech/issues/24146)); (b) the only Pathogenic ClinVar assertion for c.547C>G carries "no assertion criteria provided" review status; (c) MedGen/HPO annotations of abnormal vestibular function and abnormal inner ear morphology contradict the primary report and should not be propagated; (d) all phenotype frequencies derive from a single pedigree; (e) the p53-apoptosis mechanism is demonstrated only in larval zebrafish, with no mammalian in vivo confirmation.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 14 |
| On topic | 9 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:32776944`: "a functional orthologue of Hpr1p has been identified in metazoan species and is variously known as Thoc1, Hpr1, or p84"
  - closest text in source: "Several lines of genetic and functional evidences supported that the p.L183V variant in THOC1 is the probable cause of the late-onset, non-syndromic hearing loss in Family SH: a) THOC1 was harbored in the 1.57-Mb critical interval defined by genome-wide linkage analysis with a very high maximum LOD score of 4.93; b) Exome sequencing identified p.L183V in THOC1 as the only candidate pathogenic variant segregating with the hearing phenotype in 21 members of Family SH; c) the p.L183V variant changed a highly conserved amino acid, was predicted to be pathogenic by computational programs Mutation Taster, PROVEAN and SIFT, and was not seen in public databases GnomAD, ExAC, 1000genomes and 1000 ethnically matched normal hearing controls; d) the hair cell loss of the thoc1-knockdown zebrafish can be functionally rescued by embryonic microinjection of the wild-type thoc1 mRNA, but to significantly lesser degree by that of the p.L183V mutant mRNA"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 55 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 16 |
| Terms whose name was checked | 37 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0006915` (2 mentions) - the report calls it "apoptotic process", "results in hair-cell apoptosis", "p53 activation **results in hair-cell apoptosis"; GO calls it **apoptotic process**, and lists "programmed cell death by apoptosis" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:19070` - called "THOC1", "THO complex subunit 1"
- `GO:0006915` - called "apoptotic process", "results in hair-cell apoptosis", "p53 activation **results in hair-cell apoptosis"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1919668` (14 mentions), reported as "allele rows did not render"
- `RGD:1308657` (1 mention)
- `MGI:2183443` (3 mentions), reported as "Ccnb3, not Thoc1"
- `MGC:28284` (1 mention)
- `MGI:3512076` (2 mentions), reported as "Thoc1tm1Dwg"
- `MGI:3698313` (1 mention), reported as "Thoc1tm2Dwg"
- `MGI:3698314` (1 mention), reported as "Thoc1tm2.1Dwg"
- `MGI:6367976` (2 mentions), reported as "Thoc1em1(IMPC)Ccpcz"
- `MP:0011093` (1 mention)
- `MP:0011099` (1 mention)
- `MP:0011094` (1 mention)
- `MP:0013292` (1 mention)
- `MP:0013293` (1 mention)
- `MP:0011100` (1 mention)
- `OMIM:620280` (6 mentions)
- `DOID:0070610` (8 mentions)

38 of 55 terms resolved to a current term; the rest could not be looked up either way.