---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-29T18:22:18.130505'
end_time: '2026-12-29T18:30:23.214054'
duration_seconds: 485.08
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: LHCGR-Related Leydig Cell Hypoplasia
  mondo_id: MONDO:0009384
  category: Mendelian
  causal_genes: LHCGR
  omim_id: OMIM:238320
  synonyms: LHCGR Leydig cell hypoplasia; Leydig cell hypoplasia caused by mutation
    in LHCGR; leydig cell hypoplasia with hypergonadotropic hypogonadism; leydig cell
    hypoplasia with pseudohermaphroditism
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
  web_search_requests: 14
  num_turns: 23
  total_cost_usd: 3.4289161749999995
  session_id: 5c9c2437-6c39-4662-aa2a-e183c0d51110
  stop_reason: end_turn
  tool_calls: 82
  retrieval_calls: 82
  assistant_text_blocks: 7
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
citation_count: 32
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 21
  on_topic: 16
  validator_version: 0.8.0
term_validation:
  total_terms: 56
  verified: 49
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 37
  labels_matching: 36
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: UBERON:0000473
    reported_labels:
    - Primary organs:** testis
    ontology_label: testis
  not_configured: 6
  not_configured_terms:
  - OMIM:238320
  - ORPHA:755
  - ORPHA:96266
  - UMLS:C0266432
  - MedGen:120576
  - GARD:0024669
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** LHCGR-Related Leydig Cell Hypoplasia
- **MONDO ID:** MONDO:0009384 (if available)
- **Causal gene(s):** LHCGR
- **OMIM:** OMIM:238320
- **Synonyms:** LHCGR Leydig cell hypoplasia; Leydig cell hypoplasia caused by mutation in LHCGR; leydig cell hypoplasia with hypergonadotropic hypogonadism; leydig cell hypoplasia with pseudohermaphroditism
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **LHCGR-Related Leydig Cell Hypoplasia** covering all of the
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

I'll research LHCGR-related Leydig cell hypoplasia. First, let me load the web search tool.

Now I'll run several parallel searches covering the key aspects of this disease.

Good foundation. Now I need primary-literature detail: landmark papers with PMIDs, the 2024 systematic review, mechanism, and ontology identifiers.

Good — key landmark papers are emerging. Now I need the 2024 systematic review via PubMed, the Latronico/Gromoll PMIDs, HPO terms, and the Orphanet entry.

Excellent progress. Now I'll fetch the full 2024 systematic review, the key mechanism review, and confirm PMIDs via PubMed.

I now have the core clinical and genetic material. Remaining gaps: ontology term IDs (must be looked up, not recalled), Orphanet/ICD codes, and the NCBI Gene IDs. One more parallel round.

All research retrieved. Writing the comprehensive report now.

# Disease Characteristics Research Report: LHCGR-Related Leydig Cell Hypoplasia

**Scope note:** This report covers Leydig cell hypoplasia (LCH) caused by biallelic inactivating variants in **LHCGR** (MONDO:0009384 (Leydig cell hypoplasia, type 1); OMIM:238320; causal gene HGNC:6585 (LHCGR), NCBI Gene 3973). All identifiers given below were retrieved during this research session; where I could not retrieve an identifier (e.g., the exact ORPHA code of the complete-resistance subtype, ICD-10 code, specific gnomAD frequencies), I say so rather than supply one from memory.

---

## 1. Disease Information

**Overview.** LHCGR-related Leydig cell hypoplasia is a rare autosomal recessive condition in which loss-of-function variants in both copies of *LHCGR* — the gene encoding the luteinizing hormone/chorionic gonadotropin receptor (LHCGR) — render Leydig cells unable to respond to hCG and LH. In 46,XY individuals, the result is failure of fetal and postnatal Leydig cell differentiation and testosterone production, producing a spectrum from completely female-appearing external genitalia with absent puberty (type 1, complete LH resistance) to micropenis, hypospadias, and delayed puberty with infertility (type 2, partial resistance) ([MedlinePlus Genetics](https://medlineplus.gov/genetics/condition/leydig-cell-hypoplasia/), page last updated 2010; Latronico & Segaloff 1999, *Am J Hum Genet* 65:949–958, PMID 10486313, [PMC1288265](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)). In 46,XX individuals the same genotype causes normal female development but LH resistance with oligo/amenorrhea and anovulatory infertility ([Barnabas et al. 2024, *Endocr Connect* 13(11):e240246, PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)). The condition was first molecularly defined in 1995 (Kremer et al., *Nat Genet* 9:160–164, [PMID 7719343](https://pubmed.ncbi.nlm.nih.gov/7719343/)).

**Identifiers** (retrieved this session):
- MONDO:0009384 (Leydig cell hypoplasia, type 1) — definition per Monarch: "Any Leydig cell hypoplasia in which the cause of the disease is a mutation in the LHCGR gene" ([Monarch API](https://api.monarchinitiative.org/v3/api/entity/MONDO:0009384)). Parent: MONDO:0019155 (Leydig cell hypoplasia); children: MONDO:0019930 (Leydig cell hypoplasia due to complete LH resistance) and MONDO:0019931 (Leydig cell hypoplasia due to partial LH resistance).
- OMIM:238320 ("Leydig cell hypoplasia, type I", per [MedlinePlus resource listing](https://medlineplus.gov/genetics/condition/leydig-cell-hypoplasia/)).
- Orphanet: ORPHA:755 is listed by GARD as the Leydig cell hypoplasia grouping (linked to MONDO:0019155), and ORPHA:96266 appears on an Orphanet-derived mirror for the partial-LH-resistance subtype ([GARD JSON record](https://rarediseases.info.nih.gov/assets/singles/3244.json); [gentest.healthdata.be](https://gentest.healthdata.be/disease/3428)). I could not verify the ORPHA code of the complete-resistance subtype on orpha.net during this session.
- MeSH: C562567 (Leydig Cell Hypoplasia, supplementary concept), mapped to the heading "Disorder of Sex Development, 46,XY" ([MeSH record](https://meshb.nlm.nih.gov/record/ui?ui=C562567)).
- UMLS:C0266432; MedGen:120576; GARD:0024669 ([Monarch API](https://api.monarchinitiative.org/v3/api/entity/MONDO:0009384); [GARD #3244](https://rarediseases.info.nih.gov/diseases/3244/leydig-cell-hypoplasia)).
- ICD-10: no dedicated code was found in retrieved sources; the GARD record lists no ICD-10 ID.

**Synonyms** (from [MedlinePlus](https://medlineplus.gov/genetics/condition/leydig-cell-hypoplasia/) and Monarch): 46,XY disorder of sex development due to LH defects; LCH; Leydig cell agenesis; LH resistance due to LH receptor deactivation; male hypergonadotropic hypogonadism due to LHCGR defect; Leydig cell hypoplasia with hypergonadotropic hypogonadism; Leydig cell hypoplasia with pseudohermaphroditism.

**Data provenance.** All information below derives from aggregated disease-level resources and published case reports/series — not individual patient EHR data. The largest evidence base is a 2024 systematic review pooling 88 patients (3 new + 85 from the literature across 59 families) ([Barnabas et al. 2024, PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).

---

## 2. Etiology

**Causal factors.** The disease is purely genetic (Mendelian, monogenic): biallelic (homozygous or compound heterozygous) inactivating variants in *LHCGR*. Kremer et al. (1995) identified the first causal variant, a homozygous Ala593Pro missense change in the sixth transmembrane helix, in two 46,XY siblings of consanguineous parents with Leydig cell hypoplasia ([PMID 7719343](https://pubmed.ncbi.nlm.nih.gov/7719343/)). Latronico et al. (1996, *N Engl J Med* 334:507–512, PMID 8559204, confirmed via [PubMed eutils](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=8559204)) showed that inactivating LHCGR mutations cause both testicular and ovarian resistance to LH, establishing the 46,XX counterpart.

**Genetic risk factors.** The only established risk factor is carrying two pathogenic LHCGR alleles. Parental consanguinity is a major enabling factor: it was present in 57.7% (30/52) of families in the pooled 2024 review ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)). Two recurrent variants (c.161+4A>G and p.Ala483Asp) seen in Turkish families suggest possible founder effects, which the authors note need confirmation (same source).

**Environmental risk factors, protective factors, gene–environment interactions.** None are described in the retrieved literature; as a fully penetrant recessive receptor defect, no environmental modifiers, protective variants, or G×E interactions have been reported. This section is not applicable based on available evidence.

---

## 3. Phenotypes

The curated HPO annotations for MONDO:0009384 in Monarch are sparse — only HP:0000815 (Hypergonadotropic hypogonadism) and HP:0000837 (Increased circulating gonadotropin level), plus HP:0000007 (Autosomal recessive inheritance), with no frequency qualifiers ([Monarch API](https://api.monarchinitiative.org/v3/api/association?subject=MONDO:0009384&category=biolink:DiseaseToPhenotypicFeatureAssociation&limit=100)). The literature supports a much richer phenotype set. Frequencies below are from the 2024 systematic review of 70 46,XY and 18 46,XX patients ([Barnabas et al., PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)) unless noted.

### 46,XY individuals (physical manifestations and signs)

| Phenotype | Suggested HPO term | Frequency / detail |
|---|---|---|
| Female or atypical external genitalia | HP:0000062 (Ambiguous genitalia) | Among those raised female with genital data (n=37), 97.3% had female-type genitalia (Sinnecker 5 in 31, Sinnecker 4 in 5); Sinnecker score ≥3 (indicating antenatal hCG inaction) in 80% (56/70) overall |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | In the female-like group (n=34): bilateral undescended gonads 29/34; inguinal location 24/34; labial 2; abdominal 2 |
| Micropenis | HP:0000054 (Micropenis) | Characteristic of type 2 (partial) LCH; presenting feature in several male-raised patients |
| Hypospadias | HP:0000047 (Hypospadias) | In partial forms (e.g., the Puerto Rican compound heterozygote with severe perineoscrotal hypospadias; [PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)) |
| Delayed/absent puberty, primary amenorrhea in those raised female | HP:0000823 (Delayed puberty); HP:0000786 (Primary amenorrhea) | Most common presentation: pubertal delay in 41 vs atypical genitalia in 17 of the 46,XY cohort; all 33 female-raised patients presenting at puberty had delayed puberty/primary amenorrhea |
| Absent breast development | HP:0100783 (Breast aplasia) | Absent thelarche in 22/24 female-raised patients with data |
| Absent secondary sex characteristics | HP:0008187 (Absence of secondary sex characteristics) | Uniform in complete (type 1) LCH |
| Small testes | HP:0008734 (Decreased testicular size) | Typical in type 2 (e.g., Gromoll exon-10 patient, small testes at 18 y; [PMID 10852464](https://pubmed.ncbi.nlm.nih.gov/10852464/)) |
| Inguinal hernia / inguinal gonads | HP:0000023 (Inguinal hernia) | Gonads inguinal in 82.35% (28/34) of female-raised patients with data; hernia noted in the two new 2024 cases |
| Azoospermia / male infertility | HP:0000027 (Azoospermia); HP:0003251 (Male infertility) | Infertility was the presenting complaint in 4 of 14 male-raised patients; azoospermia documented in treated cases |

### 46,XX individuals

| Phenotype | Suggested HPO term | Frequency / detail |
|---|---|---|
| Oligomenorrhea after (often late) menarche | HP:0000876 (Oligomenorrhea) | All 18 patients had oligo/amenorrhea; menarche after age 16 in all but two |
| Primary amenorrhea | HP:0000786 (Primary amenorrhea) | Presenting complaint in 2/18 |
| Anovulatory infertility | HP:0008222 (Female infertility) | All who attempted conception (n=13) had anovulatory infertility; IVF with hCG trigger retrieved no oocytes in 9/11 (an "empty follicle syndrome" picture) |
| Polycystic/cystic ovaries | — | 7/9 with ovarian imaging |
| Normal breast and pubic hair development | — | Breast development normal in all 18 |

### Laboratory abnormalities (both karyotypes)

- **Elevated LH** — HP:0011969 (Elevated circulating luteinizing hormone level): in 46,XY patients at/after puberty, LH high in 97.6% (41/42; female-raised median 24.3 IU/L, range 11.2–68); in 46,XX, median LH 10 IU/L (1.2–38) ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).
- **Low testosterone** — HP:0040171 (Decreased serum testosterone concentration): basal testosterone <1.0 ng/mL in 94.9% (37/39) of post-pubertal 46,XY patients (median 0.17 ng/mL).
- **Absent testosterone response to hCG stimulation**: hCG-stimulated testosterone <1.1 ng/mL in 77.4% (24/31) of 46,XY patients — the diagnostic hallmark separating complete from partial resistance.
- **FSH normal or mildly elevated** — HP:0000837 (Increased circulating gonadotropin level): FSH ≥10 IU/L in 21/51.
- **Normal/high AMH and inhibin B** (Sertoli cell markers preserved): e.g., median AMH 46 ng/mL (female-raised group); this helps distinguish LCH from gonadal dysgenesis.
- **Low/low-normal estradiol and progesterone in 46,XX**: estradiol low/low-normal in 7/12 (median 48 pg/mL); progesterone fails to reach luteal levels (also described by [Latronico & Segaloff 1999, PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)).

**Onset, severity, progression.** The genital phenotype is congenital and static (established in fetal life); the hormonal/pubertal phenotype manifests at expected puberty age and persists lifelong without treatment. Severity is variable across a continuum tracking residual receptor function (see §4). Notably, "Gender incongruence with the sex of rearing has not been reported" ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).

**Quality of life.** No disease-specific QoL instrument data (EQ-5D, SF-36) were retrieved for this condition. The main burdens inferred from the clinical literature are infertility, lifelong hormone replacement, surgery, and the psychosocial dimensions of a 46,XY DSD; formal QoL studies appear to be lacking.

---

## 4. Genetic/Molecular Information

**Causal gene.** HGNC:6585 (LHCGR); NCBI Gene 3973 (human), located at 2p21, 11 exons: exons 1–10 encode the signal peptide and large leucine-rich extracellular hormone-binding domain; exon 11 encodes all seven transmembrane helices and the cytoplasmic tail ([Latronico & Segaloff 1999, PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/); [De Gruyter/JPEM 2022](https://www.degruyterbrill.com/document/doi/10.1515/jpem-2021-0717/html?lang=en)).

**Variant spectrum** (pooled 2024 review, [PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)): 72 distinct variants in 62 families across all 11 exons; exon 11 harbors the most (n=25). By type: **missense 33, nonsense 14, deletions 8, splice-site 6, frameshift 6, insertions 4, duplication 1**. Zygosity: homozygous in 42 families, compound heterozygous in 17, double homozygous in 1. Recurrent variants: c.161+4A>G, p.Cys131Arg, p.Ala483Asp, p.Ser616Tyr, p.Asn312Ser, p.Arg479Ter, p.Gln18_Pro19ins.

**Landmark pathogenic variants (all germline):**
- **p.Ala593Pro** (TM6, missense) — first reported; abolishes hCG-stimulated cAMP despite retained hormone binding; ClinVar classifies it pathogenic ([Kremer 1995, PMID 7719343](https://pubmed.ncbi.nlm.nih.gov/7719343/); [ClinVar RCV000015465](https://ncbi.nlm.nih.gov/clinvar/RCV000015465)).
- **p.Arg554Ter** (nonsense, third intracellular loop) — complete LCH in 46,XY siblings and hypergonadotropic hypogonadism with primary amenorrhea in a 46,XX Brazilian sister ([Latronico 1996, PMID 8559204]; case detail also in [PMC6456337](https://pmc.ncbi.nlm.nih.gov/articles/PMC6456337)).
- **ΔLeu608/Val609** (TM7 microdeletion) — ~10% cell-surface expression with intracellular retention; surface receptor binds hCG with high affinity but cannot raise cAMP (Latronico et al. 1998, *Mol Endocrinol*, PMID 9514160; reviewed in [PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)).
- **p.Ser616Tyr and p.Ile625Lys** (TM7/juxtamembrane, missense) — partial function; micropenis with descended testes (type 2) ([PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)).
- **Exon 10 deletion (~5 kb, homozygous)** — a unique type 2 mechanism: the receptor lacking exon 10 still responds to **hCG** but not to **LH**, so antenatal (hCG-driven) virilization is normal while pubertal (LH-driven) maturation fails — delayed puberty, small testes, high LH, very low testosterone at 18 years ([Gromoll et al. 2000, *J Clin Endocrinol Metab* 85:2281–2286, PMID 10852464](https://pubmed.ncbi.nlm.nih.gov/10852464/)); in vitro, "exon 10 of the LHR plays no role in ligand binding but... is important for receptor activation by LH" (Müller, Gromoll & Simoni 2003, JCEM, retrieved via [iris.unimore.it PDF](https://iris.unimore.it/retrieve/f91af717-5ef9-449e-a7aa-57f7d6bcd4ca/jcem2242.pdf)). A homozygous small exon-10 deletion in two brothers was reported in 2022 ([PMID 35670320, DOI 10.1515/jpem-2021-0717](https://www.degruyterbrill.com/document/doi/10.1515/jpem-2021-0717/html?lang=en)).
- **Signal peptide insertion p.Gln18_Pro19ins (insLQ)** — expanded type II allelic spectrum reported 2024 ([PMC11219444](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11219444/)).
- **46,XX-ascertained variants**: biallelic variants causing empty follicle syndrome, including three novel variants that reduced LHCGR protein level, altered glycosylation, and mislocalized the receptor in cultured cells ([Lu et al. 2020, PMID 32860205](https://pubmed.ncbi.nlm.nih.gov/32860205/); [PMC7642116](https://pmc.ncbi.nlm.nih.gov/articles/PMC7642116)); homozygous nonsense p.Gln246* and p.Arg283* in two women with empty follicle syndrome whose 46,XY siblings had DSD (*Hum Reprod*, DOI 10.1093/humrep/dey215, via [British Library record](https://eld.bl.uk/catalog/100095626077_0x000001)).

**Functional consequence class:** uniformly **loss of function** (no dominant-negative or gain-of-function mechanism in this disease; gain-of-function LHCGR variants cause a different disease, male-limited precocious puberty — e.g., activating mutations Leu457Arg, Ile542Leu, Cys581Arg raise basal cAMP; [PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/), [PMID 10580072](https://pubmed.ncbi.nlm.nih.gov/10580072/)). Mechanisms of LOF include reduced binding affinity, impaired Gs coupling, reduced expression, and misfolding with ER retention; the 1999 review notes "the LHR is very susceptible to mutations that cause misfolding and intracellular retention."

**Genotype–phenotype correlation:** variants retaining <10% receptor function occurred only in the most severe (Sinnecker 4/5, female-like) phenotype group (10/15 vs 0/5, P=0.033), whereas truncating vs non-truncating status did **not** correlate with severity ("no correlation was observed when variants were classified as per their effect on protein truncation") ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)). Functional data exist for only ~50% of reported variants.

**Allele frequencies:** no aggregate gnomAD carrier-frequency figures for pathogenic LHCGR variants were retrieved this session; population frequency data for individual variants should be checked in gnomAD directly.

**Modifier genes, epigenetics, chromosomal abnormalities:** none reported in retrieved sources. The causal lesions are intragenic; no disease-associated large chromosomal rearrangements beyond multi-exon LHCGR deletions (e.g., exon 1–2 deletion in a 2024 case) were found.

---

## 5. Environmental Information

Not applicable. No environmental, lifestyle, or infectious contributors to this monogenic receptor disorder were identified in any retrieved source. (Exogenous hCG/LH cannot compensate because the defect is in the receptor itself — demonstrated clinically by absent testosterone response to hCG stimulation; [PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/).)

---

## 6. Mechanism / Pathophysiology

### Causal chain (46,XY, complete resistance / type 1)

1. Biallelic inactivating *LHCGR* variants **lead to** absent or non-functional LH/hCG receptor at the Leydig cell surface (via misfolding/ER retention, truncation, impaired ligand binding, or impaired Gs coupling) ([PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)).
2. Loss of receptor function **results in** failure of placental hCG signaling to fetal Leydig cells during the androgen-dependent window of male genital differentiation ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)). *(Mouse data diverge here — see branch below.)*
3. Absent Gs → adenylyl cyclase → cAMP signaling (GO:0007189 (adenylate cyclase-activating G protein-coupled receptor signaling pathway); GO:0042700 (luteinizing hormone signaling pathway)) **leads to** failure of Leydig cell differentiation (GO:0033327 (Leydig cell differentiation)) and failure to induce steroidogenic machinery — testosterone biosynthesis collapses (GO:0061370 (testosterone biosynthetic process); GO:0006694 (steroid biosynthetic process)) ([PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)).
4. Fetal testosterone/DHT deficiency **results in** failure of virilization of external genitalia: female-appearing or ambiguous genitalia, cryptorchidism (clinical manifestation). Sertoli cell AMH secretion is intact, so Müllerian structures regress normally — absent uterus/fallopian tubes despite female external genitalia; Wolffian derivatives (epididymis UBERON:0001301, vas deferens UBERON:0001000) are variably found histologically ([PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/); Müllerian structures absent on laparoscopy in the 2024 index case, [PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).
5. At puberty, LH cannot act on the (absent/immature) adult Leydig cell population, which **leads to** absent pubertal testosterone rise, absent secondary sex characteristics, and arrested spermatogenesis in seminiferous tubules (UBERON:0001343 (seminiferous tubule of testis)).
6. Loss of testosterone/estradiol negative feedback on the hypothalamic–pituitary axis **results in** the hypergonadotropic biochemical signature: markedly elevated LH with normal-to-high FSH (HP:0000815 (Hypergonadotropic hypogonadism)).

**Branch — type 2 (partial resistance):** variants retaining partial signaling (or, for exon-10 deletion, retaining hCG- but not LH-responsiveness) **allow** sufficient fetal hCG-driven testosterone for partial or complete virilization, so the chain manifests mainly at step 5 — micropenis, small testes, delayed puberty, infertility ([Gromoll 2000, PMID 10852464](https://pubmed.ncbi.nlm.nih.gov/10852464/)). The 2024 review's key conclusion: *"In 46,XY LCH patients, pubertal LH inaction is uniform with variable severity of antenatal hCG inaction"* ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).

**Branch — 46,XX:** no Leydig cells exist, so steps 2–4 are moot; LH resistance in theca cells (CL:0000503 (theca cell)) impairs androgen substrate for granulosa cell (CL:0000501 (granulosa cell)) estradiol synthesis, and absent midcycle LH action **leads to** anovulation, absent corpus luteum/progesterone, late menarche, oligomenorrhea, cystic ovaries, and infertility; pubertal estrogenization proceeds (FSH-dependent), hence the 1999 review's conclusion that "LH is not essential for female pubertal development" but is required for ovulation and luteal function ([PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)). In IVF, follicles grow under FSH but hCG triggering fails — empty follicle syndrome ([PMID 32860205](https://pubmed.ncbi.nlm.nih.gov/32860205/)).

**Inferred vs demonstrated:** receptor signaling failure (steps 1, 3) is demonstrated in vitro (transfected cell cAMP assays); the fetal-window step (2) is inferred in humans from phenotype and from the hCG/LH temporal physiology, and is notably **not** recapitulated in mice, where fetal Leydig cells are LHCGR-independent (LuRKO males are born with normal male genitalia, [Zhang et al. 2001, PMID 11145748]; a 2022 genetic study found fetal Leydig cells do not require LH–LHR signaling, [PMID 36555365](https://pubmed.ncbi.nlm.nih.gov/36555365/)).

**Protein dysfunction detail:** LHCGR is a class-A heptahelical GPCR; the leucine-rich extracellular domain (exons 1–10) mediates high-affinity hormone binding, and hormone binding stabilizes an active conformation coupling primarily to Gs/adenylyl cyclase/cAMP (CHEBI:17489 (3',5'-cyclic AMP)); phosphoinositide signaling is a minor, high-occupancy pathway ([PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)). The 2020 EFS study adds trafficking/glycosylation defects as a mechanism class ([PMID 32860205](https://pubmed.ncbi.nlm.nih.gov/32860205/)).

**Metabolic change:** the core biochemical abnormality is deficient gonadal steroidogenesis — low testosterone (CHEBI:17347), low dihydrotestosterone (CHEBI:16330 (17beta-hydroxy-5alpha-androstan-3-one)), and in females low-normal estradiol (CHEBI:16469 (17beta-estradiol)) with absent luteal progesterone (CHEBI:17026 (progesterone)). No immune involvement, oxidative tissue damage mechanism, epigenetic mechanism, or disease-specific transcriptomic/proteomic/metabolomic profiling studies in patients were retrieved; molecular-profiling data come from the mouse model (transcriptional profiling of LuRKO testes showing testosterone treatment "partially reenables the normal developmental transcriptional program," per the LuRKO literature summarized in [Huhtaniemi's review, utupub.fi](https://www.utupub.fi/bitstreams/c7d02865-2a82-4f35-b38c-b9082f052706/download)).

---

## 7. Anatomical Structures Affected

- **Primary organs:** testis (UBERON:0000473) in 46,XY; ovary (UBERON:0000992) in 46,XX. System: endocrine/reproductive.
- **Secondary involvement:** external genitalia (undervirilized), uterus (UBERON:0000995) — absent in 46,XY (normal AMH action), sometimes hypoplastic in 46,XX; epididymis (UBERON:0001301) and vas deferens (UBERON:0001000) present histologically in 46,XY ([PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)). Pituitary is functionally affected (feedback — elevated gonadotropins) but structurally normal.
- **Tissue/cell level:** the targeted population is the Leydig cell (CL:0000178) — absent or immature on biopsy; seminiferous tubules (UBERON:0001343) show Sertoli cells (CL:0000216) of variable maturity with reduced germ cells and arrested spermatogenesis ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/): "testicular tubules with Sertoli cells and absent Leydig cells"). In 46,XX: theca cells (CL:0000503) and granulosa cells (CL:0000501); ovarian biopsy shows antral follicles with theca/granulosa proliferation but no corpora lutea ([PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)).
- **Subcellular:** plasma membrane receptor; several mutants are retained in the endoplasmic reticulum/intracellular compartments (misfolding/trafficking defect) ([PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/); [PMID 32860205](https://pubmed.ncbi.nlm.nih.gov/32860205/)). (GO Cellular Component CURIEs for these compartments were not looked up this session, so none are given.)
- **Lateralization:** gonadal involvement is bilateral and symmetric (bilateral undescended gonads in 29/34 of the severe group; [PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).

---

## 8. Temporal Development

- **Onset:** congenital. The genital phenotype is fixed prenatally; clinical recognition is bimodal — at birth/infancy with atypical genitalia or inguinal masses (17 of 56 female-raised patients presented in mini-/prepuberty), or at adolescence with pubertal delay/primary amenorrhea (the most common presentation; 39/56 female-raised presented at puberty or later) ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)). 46,XX patients present later still (median 29.5 years, range 8–53), usually with infertility.
- **Progression:** non-progressive/stable anatomic defect with a chronic lifelong hormonal deficiency state. There are no disease stages, episodes, or remissions; the course is determined by hormone replacement. Untreated, hypogonadism persists indefinitely. Interestingly, testes "reach near-normal size after puberty" in some patients despite absent Leydig cell function (FSH-driven tubular growth) ([PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)).
- **Critical periods:** (i) the fetal window of hCG-dependent genital virilization (the lesion's timing determines the DSD severity — inferred); (ii) expected puberty, the key intervention window for initiating sex-hormone replacement; (iii) reproductive age for fertility counseling/ART.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (HP:0000007), confirmed consistently since the first family ([PMID 7719343](https://pubmed.ncbi.nlm.nih.gov/7719343/); [MedlinePlus](https://medlineplus.gov/genetics/condition/leydig-cell-hypoplasia/)). Heterozygous carriers are asymptomatic (e.g., asymptomatic heterozygous parents of the Ser616Tyr proband; [PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)).
- **Penetrance:** effectively complete for the biochemical phenotype in both sexes with biallelic severe variants; **expressivity is variable**, forming a continuum from Sinnecker 1 (male) to Sinnecker 5 (female) external genitalia, correlated with residual receptor function ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).
- **Anticipation, germline mosaicism:** not reported.
- **Founder effects:** suggested (unconfirmed) for c.161+4A>G and p.Ala483Asp in Turkish families ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).
- **Consanguinity:** major contributor — 57.7% of reported families (same source).
- **Epidemiology:** prevalence is formally unknown ([MedlinePlus](https://medlineplus.gov/genetics/condition/leydig-cell-hypoplasia/)); an Orphanet-derived figure of point prevalence <1/1,000,000 worldwide appears on [MalaCards](https://malacards.org/card/leydig_cell_hypoplasia), and [Wikipedia](https://en.wikipedia.org/wiki/Leydig_cell_hypoplasia) cites ~1 per 1,000,000 XY individuals. Only ~50 probands had been published worldwide before 2024, with none previously from India ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).
- **Sex ratio:** biallelic genotypes should occur equally in 46,XX and 46,XY, but reported cases are skewed male-karyotype (67 XY vs 18 XX in the pooled series) because the 46,XX phenotype is mild; the authors infer most 46,XX cases go undiagnosed (same source). Carrier frequency: no retrieved data.

---

## 10. Diagnostics

**Hormonal laboratory tests (core work-up):**
- Basal LH, FSH, testosterone: high LH (≥10 IU/L in essentially all post-pubertal patients), low testosterone (<1.0 ng/mL in ~95%), FSH normal or mildly elevated ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).
- **hCG stimulation test** — the functional hallmark: absent/blunted testosterone (and DHT) rise in type 1; measurable rise possible in type 2 (stimulated testosterone was "normal" >1.1 ng/mL in 5/11 male-raised patients). Testosterone precursors are also low and unresponsive (distinguishing LCH from steroidogenic enzyme blocks, which raise precursors) ([PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)).
- AMH and inhibin B: normal/high (preserved Sertoli function) — useful to distinguish from gonadal dysgenesis ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).
- 46,XX: high/high-normal LH, low-normal estradiol, anovulatory progesterone.

**Imaging:** pelvic/inguinal ultrasound or MRI to locate gonads (inguinal in >80% of severe cases) and document absent Müllerian structures in 46,XY; ovarian ultrasound in 46,XX shows polycystic morphology or cysts in 7/9 ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).

**Histopathology:** testicular biopsy shows seminiferous tubules with Sertoli cells, reduced/arrested germ cells, and **absent or immature Leydig cells** (absent in 3/4 male-raised biopsied patients, immature in 1); ovarian biopsy shows follicles without corpora lutea ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/); [PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)).

**Genetic testing:** karyotype (46,XY vs 46,XX) plus *LHCGR* sequencing is confirmatory; single-gene sequencing, a 46,XY DSD gene panel, or exome sequencing are all suitable, with deletion/duplication analysis needed because multi-exon deletions (exons 1–2, exon 8, exon 10) are recurrent mechanisms ([PMID 10852464](https://pubmed.ncbi.nlm.nih.gov/10852464/); [PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)). GTR lists testing for the condition under "Leydig cell agenesis" (C0266432) ([NCBI GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C0266432)). Karyotyping/CMA/FISH beyond sex-chromosome determination, mitochondrial testing, repeat-expansion testing and omics-based diagnostics are not applicable.

**Differential diagnosis** ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/); [PMID 10486313](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288265/)):
- Complete androgen insensitivity syndrome (similar female phenotype with 46,XY, but AIS has normal/high testosterone).
- 46,XY gonadal dysgenesis (distinguished by low AMH/inhibin B and Müllerian remnants).
- Testosterone biosynthesis defects, e.g., 17α-hydroxylase deficiency (precursor pattern differs; precursors accumulate rather than being uniformly low).
- In prepubertal children with high gonadotropins: 46,XX aromatase deficiency.
- In 46,XX adults: PCOS — the 2024 authors advise suspecting LHCGR variants in "NIH phenotype D" PCOS-like presentations with oligo-anovulation but **no** hyperandrogenism.

**Screening:** no newborn or population screening exists; cascade genetic testing of siblings is productive (6 of 18 46,XX patients were found by screening families of affected 46,XY siblings; [PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** no excess mortality is described in any retrieved source; life expectancy is presumed normal. No survival-rate or registry mortality data exist for this ultra-rare condition.
- **Morbidity:** the dominant long-term issues are infertility, lifelong hormone-replacement dependence, consequences of chronic hypogonadism if untreated (undervirilization/under-estrogenization; bone health is a standard concern of hypogonadism, though disease-specific bone data were not retrieved), and surgical/psychosocial burden of DSD management.
- **Tumor risk:** gonadal malignancy risk appears **low**: among 35 gonadectomized patients in the pooled series, one had gonadoblastoma (1-mm foci) and one had normal testicular tissue; the authors suggest the relatively advanced germ-cell maturation may explain the low risk ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).
- **Recovery potential / treatment response:** hormone replacement reliably induces secondary sex characteristics — virilization occurred in all 6 pubertal/post-pubertal testosterone-treated, male-raised patients; fertility is occasionally achievable in partial forms (one patient improved from azoospermia to 3 million/mL sperm and fathered a child on testosterone; another achieved fertility via hCG plus micro-TESE) ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)). In complete forms, infertility is essentially universal; in 46,XX, conventional IVF usually fails at oocyte retrieval (9/11 cycles).
- **Prognostic factors:** residual receptor function (<10% activity predicts the severe female-like phenotype, P=0.033) and whether a variant differentially spares hCG responsiveness (exon 10 class — better virilization potential, possible response to hCG therapy) ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/); [PMID 10852464](https://pubmed.ncbi.nlm.nih.gov/10852464/)).

---

## 12. Treatment

There is no cure and no standardized protocol; management is individualized by phenotype and sex of rearing ([NORD/GARD summaries](https://rarediseases.org/gard-rare-disease/leydig-cell-hypoplasia/); [GARD #3244](https://rarediseases.info.nih.gov/diseases/3244/leydig-cell-hypoplasia)).

**Pharmacotherapy (hormone replacement — NCIT:C15599 (Hormone Replacement Therapy)):**
- **Testosterone replacement** (NCIT:C2299 (Testosterone)) for patients raised male: e.g., testosterone enanthate 150 mg q3wk escalated to 200 mg q2wk in the 2024 index patient, producing growth, penile growth to 6.5 cm, and testicular volume 12 cc, though azoospermia persisted. Across the literature, 9 male-raised patients received testosterone; virilization occurred in all 6 treated at/after puberty, and penile growth in both treated prepubertal boys ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)).
- **Estrogen replacement** for patients raised female, typically begun at pubertal age (most gonadectomized patients started estrogen after surgery) (same source).
- **hCG therapy** — works only when the variant spares hCG responsiveness: one patient on hCG 5000 IU twice weekly ×1 year reached testosterone 1.7 ng/mL (azoospermia persisted; fertility later via micro-TESE); another on 5000 then 3000 IU/week normalized testosterone, grew testes from 25 to 30 cc, and reached 5.3 million/mL sperm at 4 months. In the 2024 index patient (p.Cys131Arg) hCG failed entirely (testosterone 0.05 ng/mL), illustrating genotype-guided futility (same source).
- **Pharmacogenomics:** the disease itself is the extreme pharmacogenomic case — *LHCGR* genotype determines hCG/LH responsiveness; no CPIC-type guidance exists.

**Surgical:** herniotomy/orchidopexy for inguinal gonads; bilateral gonadectomy (NCIT:C15288 (Orchiectomy)) was performed in 34 female-raised patients historically, though the apparently low tumor risk and modern DSD practice support individualized, often deferred decisions — the 2024 center's patient declined gonadectomy and is followed with 6-monthly ultrasound ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)). Genitoplasty is reported in older literature as part of DSD care ([NORD](https://rarediseases.org/gard-rare-disease/leydig-cell-hypoplasia/)).

**Assisted reproduction:** ART including micro-TESE with ICSI for males with partial function; in 46,XX, standard hCG-triggered IVF usually fails (empty follicle syndrome) — the receptor defect means the trigger cannot act, and no retrieved source documents a reliably successful ovulation-induction strategy ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/); [PMID 32860205](https://pubmed.ncbi.nlm.nih.gov/32860205/)). IVF: NCIT:C16580 (In Vitro Fertilization).

**Supportive:** multidisciplinary DSD team care, psychological support, and genetic counseling ([NORD](https://rarediseases.org/gard-rare-disease/leydig-cell-hypoplasia/)).

**Advanced/experimental:** no gene therapy, cell therapy, RNA therapy, or registered interventional trials specific to LHCGR-related LCH were identified in the retrieved sources. (Pharmacological chaperones for misfolded GPCRs are a conceptual approach but no LHCGR-specific clinical program was retrieved, so none is claimed.)

---

## 13. Prevention

- **Primary prevention:** not possible for the affected individual; reproductive options for carrier couples (identified via an affected child or cascade testing) include prenatal testing and preimplantation genetic testing — these are standard options for any autosomal recessive condition, though no LCH-specific guideline was retrieved.
- **Secondary prevention:** cascade/family screening is explicitly productive — a third of 46,XX cases in the pooled series were found by screening siblings of affected 46,XY patients ([PMID 39162678](https://pmc.ncbi.nlm.nih.gov/articles/PMC11466245/)). Early genetic diagnosis in an infant with atypical genitalia avoids diagnostic odysseys and allows timely, correctly targeted puberty induction.
- **Tertiary prevention:** timely sex-steroid replacement to prevent sequelae of untreated hypogonadism; gonadal surveillance (imaging ± biopsy) or gonadectomy decisions to manage the (low) tumor risk; hernia repair/orchidopexy.
- **Counseling:** genetic counseling for 25% recurrence risk in carrier couples; counseling around consanguinity in affected communities. Immunization, behavioral, public-health and prophylactic measures: not applicable.

---

## 14. Other Species / Natural Disease

- **No naturally occurring LHCGR-inactivating disease** in companion animals or wildlife was identified in retrieved sources (OMIA was not directly searchable this session; no veterinary case literature surfaced).
- **Comparative biology — marmoset:** the common marmoset (NCBITaxon:9483 (Callithrix jacchus)) **normally** expresses an LHR lacking exon 10 in toto, yet males are fertile; Gromoll et al. explicitly describe their exon-10-deletion patient as "the clinical counterpart of the normal male marmoset monkey" — a natural experiment showing exon 10 is dispensable for hCG/CG-type signaling but required for human LH action ([PMID 10852464](https://pubmed.ncbi.nlm.nih.gov/10852464/)).
- **Evolutionary conservation:** the mouse ortholog *Lhcgr* (NCBI Gene 16867, Mus musculus NCBITaxon:10090) reproduces the postnatal human phenotype when knocked out (below), but **species divergence in fetal Leydig cell dependence on LHCGR** is a key comparative lesson: human fetal virilization depends on hCG–LHCGR signaling, whereas mouse fetal Leydig cells are LHCGR-independent ([PMID 11145748](https://pubmed.ncbi.nlm.nih.gov/11145748/); [PMID 36555365](https://pubmed.ncbi.nlm.nih.gov/36555365/)).
- Zoonotic transmission: not applicable (non-infectious).

---

## 15. Model Organisms

**LuRKO mouse (LH receptor knockout)** — the principal model, generated by homologous-recombination inactivation of *Lhcgr* exon 11:
- Zhang FP et al., "Normal prenatal but arrested postnatal sexual development of luteinizing hormone receptor knockout (LuRKO) mice," *Mol Endocrinol* 2001 ([PMID 11145748](https://pubmed.ncbi.nlm.nih.gov/11145748/)); an independent knockout: Lei ZM et al., "Targeted disruption of luteinizing hormone/human chorionic gonadotropin receptor gene," *Mol Endocrinol* 2001 ([PMID 11145749](https://pubmed.ncbi.nlm.nih.gov/11145749/)).
- **Phenotype:** males are born with normal male genitalia (no pseudohermaphroditism — "intrauterine sex differentiation in this species is not dependent on LH action"), then show arrested postnatal sexual maturation: hypogonadism, Leydig cell failure, arrested spermatogenesis, infertility; females are also infertile. With age, persistent FSH action permits "qualitatively full spermatogenesis, up to elongated spermatids of late stages 13–16... at the age of 12 months"; testosterone treatment partially restores the developmental transcriptional program and Leydig cell maturation (LuRKO literature summarized in [Huhtaniemi review, utupub.fi](https://www.utupub.fi/bitstreams/c7d02865-2a82-4f35-b38c-b9082f052706/download); [PMC535369](https://pmc.ncbi.nlm.nih.gov/articles/PMC535369)).
- **Phenotype recapitulation:** excellent for the postnatal/pubertal and adult phenotype — an LHβ-knockout comparison paper states that "LH receptor mutant mice reproduce most phenotypes of human inactivating LH-receptor mutations in males, including Leydig cell hypoplasia" (decreased testis size, prominent Leydig cell hypoplasia, reduced steroidogenic enzyme gene expression, low testosterone) ([PMC2874499 / related LHβ-KO literature via search](https://pmc.ncbi.nlm.nih.gov/articles/PMC2874499)).
- **Key limitation:** the mouse does **not** model the human fetal DSD component, because murine fetal Leydig cells function independently of LHCGR ([PMID 11145748](https://pubmed.ncbi.nlm.nih.gov/11145748/); [PMID 36555365](https://pubmed.ncbi.nlm.nih.gov/36555365/)) — so mouse data cannot be used to study genital ambiguity, only pubertal/adult Leydig cell biology, spermatogenesis, and hormone-replacement physiology.
- **Related genetic models:** LHβ-subunit knockout (ligand-side model with Leydig cell hypoplasia); transgenic hCG-overexpressing and humanized models appear in the LuRKO literature review above.
- **In vitro models:** transfected COS/HEK-type cell lines expressing mutant receptors are the workhorse for variant functional classification (cAMP assays, binding, surface expression) — e.g., Ala593Pro ([PMID 7719343](https://pubmed.ncbi.nlm.nih.gov/7719343/)), ΔLeu608/Val609 (PMID 9514160), exon-10-deleted receptor in COS-7 (Müller et al. 2003, [JCEM PDF](https://iris.unimore.it/retrieve/f91af717-5ef9-449e-a7aa-57f7d6bcd4ca/jcem2242.pdf)), and the 2020 EFS variants ([PMID 32860205](https://pubmed.ncbi.nlm.nih.gov/32860205/)).
- **Databases:** MGI carries a disease-model page linking mouse models to OMIM:238320 ([informatics.jax.org/disease/OMIM:238320](https://www.informatics.jax.org/disease/OMIM:238320)).

---

## Key gaps in the evidence base

No data were retrievable this session on: formal prevalence/incidence, gnomAD-derived carrier frequencies, quality-of-life instrument studies, ICD-10/ICD-11 dedicated codes, disease-specific clinical trials (ClinicalTrials.gov NCT entries), patient-derived omics profiling, naturally occurring animal disease (OMIA), or gene-therapy programs. The evidence base consists of case reports/series totaling fewer than ~90 published patients, one 2024 systematic review, two mouse knockouts, and in vitro receptor pharmacology.

**Core citations (PMIDs confirmed this session):** 7719343 (Kremer 1995, first variant); 8559204 (Latronico 1996, NEJM, testicular and ovarian LH resistance); 10486313 (Latronico & Segaloff 1999, mechanism review); 10852464 (Gromoll 2000, exon 10 deletion, hCG/LH differential action); 11145748 and 11145749 (LuRKO/LHCGR-KO mice, 2001); 32860205 (biallelic variants in empty follicle syndrome, 2020); 35670320 (exon 10 deletion brothers, 2022); 36555365 (fetal Leydig cell LHCGR-independence, 2022); 39162678 (Barnabas 2024 systematic review, 88 patients); 9514160 (helix 7 microdeletion, 1998); 10580072 (activating LHCGR mutation contrast, 1999).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 21 |
| On topic | 16 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 56 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 37 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0000473` (1 mention) - the report calls it "Primary organs:** testis"; UBERON calls it **testis**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** autosomal recessive"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:238320` (6 mentions)
- `ORPHA:755` (1 mention)
- `ORPHA:96266` (1 mention)
- `UMLS:C0266432` (1 mention)
- `MedGen:120576` (1 mention)
- `GARD:0024669` (1 mention)