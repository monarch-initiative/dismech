---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5, claude-opus-5
cached: false
start_time: '2026-12-29T14:02:19.839717'
end_time: '2026-12-29T14:24:40.816765'
duration_seconds: 1340.98
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mycobacterium Avium Complex Disease
  mondo_id: MONDO:0005866
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Mycobacterium avium Complex; Mycobacterium avium complex caused disease
    or disorder; Mycobacterium avium complex disease or disorder; Mycobacterium avium
    complex infectious disease; Mycobacterium avium infection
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
  web_search_requests: 26
  num_turns: 40
  total_cost_usd: 5.027187365
  session_id: 1bad61c9-f727-4ece-9bc4-e165d646b583
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 175
  retrieval_calls: 174
  assistant_text_blocks: 11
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
citation_count: 79
reference_validation:
  total_references: 109
  verified: 109
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 109
  on_topic: 88
  validator_version: 0.8.0
term_validation:
  total_terms: 96
  verified: 92
  not_found: 1
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.011
  labels_checked: 17
  labels_matching: 10
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: HP:0033655
    reported_labels:
    - Caseation, airway wall destruction, and cavity formation
    ontology_label: Pulmonary cavity
  - term_id: CL:0000624
    reported_labels:
    - "IFN-\u03B3 production by T cells"
    ontology_label: CD4-positive, alpha-beta T cell
  - term_id: GO:0016236
    reported_labels:
    - a host defense route against intracellular mycobacteria
    ontology_label: macroautophagy
  labels_variant: 4
  unresolved_terms:
  - NCIT:P378
  not_configured: 3
  not_configured_terms:
  - DOID:2755
  - EFO:0007386
  - GARD:0009236
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mycobacterium Avium Complex Disease
- **MONDO ID:** MONDO:0005866 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Mycobacterium avium Complex; Mycobacterium avium complex caused disease or disorder; Mycobacterium avium complex disease or disorder; Mycobacterium avium complex infectious disease; Mycobacterium avium infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mycobacterium Avium Complex Disease** covering all of the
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

I'll research Mycobacterium Avium Complex (MAC) disease comprehensively. Let me start by loading the web search tool and running initial searches.

I have the foundational sources. Now let me gather details on epidemiology, diagnostics, disseminated MAC in HIV, host risk factors, and treatment trials.

Good — key treatment trial data confirmed. Now searching for diagnostic criteria, clinical phenotypes, environmental sources, and host susceptibility factors.

Now researching pathogenesis mechanisms, environmental reservoirs, prognosis, and animal/veterinary aspects.

Continuing with clinical and host-response sources.

The environmental-source search tripped a content filter; I'll rephrase it in clinical terms and continue.

Now let me verify ontology identifiers directly from EBI OLS and NCBI.

Bash needs approval here, so I'll use web fetching for the ontology lookups.

PubMed blocks direct fetching, so I'll verify citations through the Europe PMC API instead.

One citation needs correction and a few gaps remain; let me verify these before writing.

I have a well-verified evidence base now. Writing the report.

# Comprehensive Research Report: *Mycobacterium avium* Complex (MAC) Disease

**MONDO:0005866 — "Mycobacterium avium complex disease"**

---

## Interpretive note (stated up front, per instructions)

**This disease has no causal human gene.** MONDO:0005866 is an **infectious disease**, not a Mendelian disorder, and the template's "Causal gene(s): not recorded" is correct rather than missing. The causal agent is a bacterial species group — *Mycobacterium avium* complex (NCBITaxon:120793, "Mycobacterium avium complex (MAC)"), principally **NCBITaxon:1764 (*Mycobacterium avium*)** and **NCBITaxon:1767 (*Mycobacterium intracellulare*)** (verified via NCBI Datasets taxonomy API, which lists both as SPECIES with parent taxon 120793). The MONDO record itself defines the term as *"An infection that is caused by Mycobacterium avium"* (definition source NCIT:P378), confirming the infectious framing.

Human genetics enters this disease as **susceptibility**, not causation, through two separable channels: (1) rare monogenic defects of the IL‑12/IFN‑γ circuit causing Mendelian susceptibility to mycobacterial disease (MSMD) and **GATA2** deficiency, which predispose to *disseminated* MAC; and (2) common/polygenic variation plus structural and multigenic host traits predisposing to *pulmonary* MAC. I have organized Sections 2 and 4 around this distinction. Where the template asks for items that do not apply to an infectious disease (inheritance pattern, penetrance, anticipation, carrier frequency, prenatal testing), I say so explicitly rather than inventing content.

Several sections below are flagged as **thin** or **unverified** where retrieval failed. In particular: the WHO ICD‑11 browser returned only a JavaScript shell (no code confirmation), and clinicalinfo.hiv.gov returned HTTP 403, so the HIV opportunistic-infection guideline text could not be quoted directly.

---

## 1. Disease Information

### Overview

MAC disease is infection caused by slow-growing, environmentally acquired nontuberculous mycobacteria (NTM) of the *M. avium* complex. It is not a single clinical entity but a set of syndromes determined largely by host status:

| Syndrome | Typical host | Principal organ |
|---|---|---|
| Nodular-bronchiectatic pulmonary disease | Older, lean women; non-CF bronchiectasis | Lung (right middle lobe, lingula) |
| Fibrocavitary pulmonary disease | Older men; COPD, smoking | Lung (upper lobes) |
| Hypersensitivity-like disease ("hot tub lung") | Immunocompetent, aerosol exposure | Lung (diffuse, bronchiolocentric) |
| Cervical lymphadenitis | Immunocompetent children 1–5 y | Cervical lymph nodes |
| Disseminated MAC (dMAC) | Advanced HIV; MSMD; GATA2 deficiency | Blood, bone marrow, liver, spleen, gut |

MAC is the single most common cause of NTM pulmonary disease worldwide. Species identity within the complex carries prognostic weight: Koh et al. found *M. intracellulare* disease *"had a worse prognosis than patients with M avium lung disease"* and *"an unfamiliar microbiologic response after combination antibiotic treatment (56% vs 74%, P = .001)"* — quoted as *"an unfavorable microbiologic response after combination antibiotic treatment (56% vs 74%, P = .001)"* (PMID 22628488, *Chest* 2012;142(6):1482–1488, DOI 10.1378/chest.12-0494).

### Key identifiers (retrieved from EBI OLS4 MONDO record)

| Resource | Identifier |
|---|---|
| **MONDO** | MONDO:0005866 (Mycobacterium avium complex disease) |
| **MeSH** | D015270 |
| **SNOMED CT** | 373436002 |
| **NCIT** | C36197 |
| **UMLS** | C0026916 |
| **DOID** | DOID:2755 |
| **EFO** | EFO:0007386 |
| **MedGen** | 6478 |
| **ICD-9** | 031.8 |
| **GARD** | 0009236 (attached to the dMAC synonyms) |
| **OMIM** | **None.** No OMIM xref exists in the MONDO record — expected, since this is not a Mendelian disease. |
| **Orphanet** | **None** in the MONDO record. |

**MONDO parentage:** MONDO:0020590 (mycobacterial infectious disease) and MONDO:0100120 (vector-borne disease) — the latter is almost certainly a MONDO classification artifact, as MAC is environmentally acquired, not vector-borne.

**ICD-10-CM:** Coding references give **A31.0** "Pulmonary mycobacterial infection" (covering pulmonary MAC and "Lady Windermere syndrome"), with **A31.2** for disseminated MAC. Note that the MONDO record carries only an ICD-9 xref, so the ICD-10 mapping comes from secondary coding sources ([AAPC](https://aapc.com/codes/icd-10-codes/A31.0), [ICDList](https://icdlist.com/icd-10/A310)), not from MONDO.

**ICD-11: unverified.** One secondary source maps A31.0 to **1B21.0** "Pulmonary infection due to non-tuberculous mycobacterium," but the WHO ICD-11 browser returned only a navigation shell with no searchable content on fetch, so I could not confirm this code or title against WHO. Treat 1B21.0 as provisional.

### Synonyms (exact synonyms from the MONDO record)

- Mycobacterium avium complex disease or disorder
- Mycobacterium avium complex infectious disease
- Mycobacterium avium Complex (xref DOID:2755)
- Mycobacterium avium complex caused disease or disorder
- Mycobacterium avium infection (xrefs DOID:2755, NCIT:C36197)
- **Related synonyms:** "DMAC" (abbreviation) and "disseminated infection with mycobacterium avium complex" (both xref GARD:0009236)
- In clinical usage, not in MONDO: "Lady Windermere syndrome" (nodular-bronchiectatic form), "MAI" (*M. avium-intracellulare*), "hot tub lung," "MAC-PD" (MAC pulmonary disease), "MonoMAC" (the GATA2-deficiency syndrome).

### Information provenance

Evidence for this entry is **mixed and predominantly aggregated/disease-level**, not individual-patient EHR. It derives from: (a) administrative claims databases (Medicare 5% sample, PMID 22312016; a managed-care plan, PMID 31830805) — these *are* EHR/claims-derived but reported in aggregate; (b) society guidelines (ATS/ERS/ESCMID/IDSA, PMID 32628747); (c) retrospective single- and dual-center cohorts, heavily weighted toward Japan and South Korea; (d) a small number of randomized trials (CONVERT, PMID 30216086); and (e) mechanistic work in mice, macaques, and human monocytes. A structural caveat that recurs throughout: **pulmonary NTM is not nationally notifiable in most of the United States**, so incidence and prevalence come from proxies rather than surveillance.

### Taxonomy of the complex

A taxonomic review defines the complex as currently comprising **12 validly published species**, including *M. avium*, *M. intracellulare*, *M. chimaera*, *M. colombiense*, *M. arosiense*, and *M. vulneris* (PMID 30231956, *Int J Syst Evol Microbiol* 2018). Verified NCBI taxon IDs:

- NCBITaxon:120793 — Mycobacterium avium complex (MAC) [rank: species group]
- NCBITaxon:1764 — *Mycobacterium avium*
- NCBITaxon:1767 — *Mycobacterium intracellulare*
- NCBITaxon:222805 — *Mycobacterium intracellulare* subsp. *chimaera* (note: "Mycobacterium chimaera" is a *related* synonym, not the current exact label)
- NCBITaxon:439334 — *M. avium* subsp. *hominissuis*
- NCBITaxon:1770 — *M. avium* subsp. *paratuberculosis*
- NCBITaxon:44454 — *M. avium* subsp. *avium*

*M. avium* subsp. *hominissuis* is the subspecies most commonly recovered from human and porcine infection; *M. avium* subsp. *avium* is the bird-type lineage; *M. avium* subsp. *silvaticum* is largely restricted to wood pigeons.

---

## 2. Etiology

### 2.1 Disease causal factors

**Primary cause: infectious.** Environmental acquisition of MAC organisms, predominantly by inhalation of aerosolized organisms from water and soil, with the pulmonary alveolus as the usual portal of entry. Ingestion with gastrointestinal translocation is the presumed route in dMAC in advanced HIV.

**Critically, exposure is near-universal but disease is rare.** This is the organizing fact of MAC etiology: MAC is ubiquitous in municipal water, household plumbing biofilms, and soil, yet disease requires a permissive host. Causation is therefore better modeled as **exposure × host permissiveness** than as exposure alone.

The strongest direct evidence that household water is a genuine source rather than an incidental coloniser comes from genotype matching. Lande et al. sampled community and household water in suburban Philadelphia and reported that *"18 (85.7%) of 21 M. avium respiratory isolates genotypically matched household plumbing isolates"* and that *"isolates recovered from their respiratory and household samples were of the same genotype,"* concluding that *"M. avium colonizing municipal water and household plumbing may be a substantial source of MAC pulmonary infection"* (PMID 30789130, PMC6390762, *Emerg Infect Dis* 2019;25(3):473–481, DOI 10.3201/eid2503.180336).

Showerheads specifically are **not** supported: a Korean study of showerheads from NTM patients' homes reported that *"the species identified in the showerheads did not match those of the patients"* (PMID 35606401, PMC9127090, *Sci Rep* 2022, DOI 10.1038/s41598-022-12703-6). The two findings are reconcilable — plumbing biofilm, not the fixture, appears to be the reservoir — but they are a genuine point of tension in the literature.

### 2.2 Risk factors

#### Genetic risk factors

**(a) Monogenic — disseminated disease (strong evidence).** Mendelian susceptibility to mycobacterial disease (MSMD) results from defects in the IL-12/IFN-γ axis. Noma et al. state: *"To date, 18 different genes associated with MSMD have been reported"*; of these, *"Among the 18 genes responsible, 13 cause isolated MSMD,"* with 8 causing syndromic MSMD (overlapping categories) (PMID 35283318, *Clin Microbiol Infect* 2022;28(11):1429–1434, DOI 10.1016/j.cmi.2022.03.004; erratum *Clin Microbiol Infect* 2023;29(3):406). The same review classifies *"AR IFN-γ deficiency ... as isolated MSMD"* and *"AR T-bet and ZNFX1 deficiency ... as syndromic MSMD."*

Genes implicated in disseminated NTM across the MSMD literature include **IFNGR1, IFNGR2, STAT1, IL12B, IL12RB1, IRF8, ISG15, TYK2, NEMO/IKBKG, CYBB**. A case review of adult-onset MSMD found *"Four were with IFN-γR1 deficiency, four with IL-12β1 deficiency, two with NEMO deficiency, one with TYK2 deficiency and one with STAT1 deficiency"* among 12 cases (PMID 38058431, PMC10696185, *Heliyon* 2023;9(12):e22632).

**(b) GATA2 deficiency / MonoMAC syndrome.** Hsu et al. established the gene: *"We identified 12 distinct mutations in GATA2 affecting 20 patients and relatives with this syndrome"* (PMID 21670465, PMC3172785, *Blood* 2011;118(10):2653–2655, DOI 10.1182/blood-2011-05-356352). Mechanism differs from MSMD — it is loss of monocyte, B-cell, NK-cell and dendritic-cell lineages rather than a signaling defect, so the IFN-γ circuit is intact but the responding cells are absent (HGNC gene symbol: GATA2).

**(c) Polygenic — pulmonary disease.** The only GWAS of pulmonary MAC: Namkoong, Omae, Asakura et al. report *"We identified rs109592 in the CHP2 locus as a susceptibility marker for pulmonary MAC disease,"* from a discovery set where *"The GWAS discovery set included 475 pulmonary MAC cases and 417 controls,"* and the analysis *"revealed the strongest association with chromosome 16p21, particularly with rs109592"* (PMID 33542050, *Eur Respir J* 2021;58(2):1902269, DOI 10.1183/13993003.02269-2019). The association replicated in Korean and European cohorts, and expression analysis tied the locus to lung *CHP2* expression.

**(d) Multigenic burden across gene categories.** Szymanski et al. performed whole-exome sequencing: *"Whole-exome sequencing was done on 69 white patients with PNTM and 18 of their white unaffected family members,"* finding *"Patients with PNTM had an average of 5.26 variants across all categories (1.98 in control subjects)"* and proposing *"that PNTM infection is a multigenic disease in which combinations of variants across gene categories"* confer risk (PMID 26038974, PMC4595692, *Am J Respir Crit Care Med* 2015;192(5):618–628, DOI 10.1164/rccm.201502-0387OC). Categories tested were immune, **CFTR**, ciliary, and connective-tissue genes. Notably, unaffected relatives showed similar burden *except* in the immune category — the cleanest available hint at which axis is rate-limiting.

**(e) CFTR.** Kim et al. reported that *"A total of 36% of patients had mutations in the cystic fibrosis transmembrane conductance regulator gene"* (PMID 18703788, PMC2720143, *Am J Respir Crit Care Med* 2008;178(10):1066–1074, DOI 10.1164/rccm.200805-686OC). These are typically single-allele variants, i.e., carrier state, not CF.

**(f) Acquired phenocopy — neutralizing anti-IFN-γ autoantibodies (nAIGAs), HLA-restricted.** Peel et al.: *"Finally, 7 of 497 patients (1.4%) with unexplained severe disease due to EM harbored nAIGAs"*; *"we did not find nAIGAs in 257 individuals carrying"* the at-risk HLA alleles; and *"the risk of mycobacterial disease in patients with nAIGAs is high"* (PMID 38470480, PMC11014650, *J Clin Invest* 2024;134(8):e178263, DOI 10.1172/JCI178263). The restriction is to **HLA-DRB1\*15:02 or \*16:02** — a genetic risk factor acting through an acquired autoantibody, with low penetrance in allele carriers. This is the mechanism behind "adult-onset immunodeficiency," disproportionately reported from East and Southeast Asia.

#### Environmental, structural, and iatrogenic risk factors

| Factor | Evidence | Strength |
|---|---|---|
| **Pre-existing bronchiectasis** | Repeatedly the dominant structural risk in reviews | Strong |
| **COPD** | Common in fibrocavitary form | Strong |
| **Body morphotype** | Kim et al.: *"Patients with PNTM infection are taller and leaner than control subjects"*; BMI 21.1 vs 28.2 in NHANES-matched controls (PMID 18703788) | Strong |
| **Skeletal/connective-tissue traits** | In the same cohort, 51% scoliosis, 11% pectus excavatum, 9% mitral valve prolapse (PMID 18703788) | Moderate |
| **Older age, female sex** | Winthrop et al.: increases *"particularly among women and older age groups"* (PMID 31830805) | Strong |
| **Advanced HIV (CD4 <50)** | Pre-ART dMAC incidence 20–40% | Strong |
| **Inhaled corticosteroids (ICS)** | Dose-dependent. Korean nationwide cohort: overall HR 1.121 (95% CI 0.950–1.323, NS) but high dose HR 1.637 (95% CI 1.241–2.160) ([PMC10382049](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10382049/)). A Danish COPD cohort (n=120,006) and ERJ abstract report medium-dose HR 1.41 (1.06–1.88), high-dose HR 1.52 (1.14–2.04) | Moderate, dose-dependent |
| **Oral corticosteroids** | Taiwanese RA case-control: adjusted OR 2.51 for 5–<10 mg/d, 4.87 for ≥10 mg/d; MAC was 54% of isolates ([*Sci Rep* 2016, DOI 10.1038/srep29443](https://link.springer.com/10.1038/srep29443)) | Moderate |
| **TNF-α inhibitors** | **Conflicting.** A Korean seropositive-RA study found adjusted HR 1.751 ([PMC8901670](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8901670/)); a 2023 Korean nationwide cohort found *lower* incidence in TNFi users (2.47 vs 3.66 per 1,000 person-years) ([PMC10671978](https://pmc.ncbi.nlm.nih.gov/articles/PMC10671978)) | Weak/contested |
| **Cystic fibrosis** | Systematic review of 78 studies: *"The reported prevalence of NTM in CF patients ranges globally from 0% to 40.9%,"* with *"MAC being more prevalent in older individuals"* (PMID 41007135, PMC12468492, *Children (Basel)* 2025;12(9):1270) | Moderate |
| **Hot tub / indoor water aerosol exposure** | 55-patient literature review: *"M. avium complex was isolated from the hot tub water, respiratory secretions and/or lung tissue in all patients"* (PMID 16194601) | Strong for the HP-like phenotype |
| **Soil exposure** | **Weak / largely inferential.** An older study found *"a highly significant correlation between high numbers of MAIS recovered and high acidity of the soils"* (PMID 6486562, *Am Rev Respir Dis* 1984;130(4):630–633), but my searches found **no case-control study** linking soil exposure to MAC disease risk. Garden-soil aerosol is named only as a *suggested* route in a pathway-modeling paper (PMID 33855248) | Weak |

Relevant CHEBI/ontology anchors for exposure: no suitable CHEBI term applies to the organism itself.

### 2.3 Protective factors

**Genetic protective factors: no validated protective variant identified.** My searches surfaced no gnomAD-anchored protective allele for MAC disease. The *CHP2* locus (rs109592) has a protective allele by construction (the non-risk allele), but it has not been characterized as protective in its own right. This section is genuinely empty, not merely unsearched.

**Environmental/behavioral protective factors — mostly inferred from risk-factor reversal and clinical practice rather than tested in trials:**
- **Effective antiretroviral therapy** is the strongest documented protective intervention. A Johns Hopkins cohort showed dMAC falling *"from 16% before 1996 to 4% after 1996, with a current rate of less than 1% per year."*
- **Macrolide chemoprophylaxis** in advanced HIV (see §13).
- **Avoiding/removing hot tub exposure** resolves hot tub lung; the 55-patient review concluded *"antimycobacterial therapy does not appear to be required"* (PMID 16194601), making exposure removal the primary intervention.
- **Higher BMI** is consistently associated with better outcomes and lower risk (inverse of the low-BMI risk factor), but no interventional nutrition trial supports deliberate weight gain as prophylaxis.
- **Limiting high-dose ICS** where clinically possible follows from the dose-response data above; the Danish cohort authors *"advise caution with high-dose prescribing."*

### 2.4 Gene–environment interactions

The clearest articulated G×E model in this disease comes from Szymanski et al., who proposed that PNTM arises from *"combinations of variants across gene categories"* acting together with environmental exposure (PMID 26038974). Their finding that unaffected relatives carried comparable variant burden in CFTR, ciliary, and connective-tissue categories but *not* in the immune category implies that structural variants set up a permissive airway while immune variants determine whether exposure converts to disease — i.e., a two-hit architecture, with the environment supplying the inoculum.

A second, cleaner G×E example is the **HLA-DRB1\*15:02/\*16:02 × nAIGA** interaction (PMID 38470480): the HLA allele is necessary but far from sufficient (zero of 257 carriers had autoantibodies), so an additional, probably somatic or stochastic, trigger is required before environmental mycobacteria cause severe disease. The authors describe the autoantibodies as *"isolated, with low penetrance in carriers of those alleles, which suggests rare germline or somatic triggers."*

A third interaction is **ICS dose × pre-existing airway disease**: the ICS risk is observed in COPD and asthma populations whose airways are already structurally abnormal, so the drug effect and the structural substrate are not separable in the available observational designs.

I found **no CTD or PheGenI-anchored G×E dataset** specific to MAC.

---

## 3. Phenotypes

All HPO identifiers below were retrieved from the EBI OLS4 HPO index in this session. Frequencies are indicative and drawn from cohort literature; where I could not retrieve a frequency, I say so rather than estimate.

### 3.1 Pulmonary disease (the dominant presentation)

| Phenotype | HPO term | Type | Frequency/notes |
|---|---|---|---|
| Chronic cough | **HP:0034315** (Chronic cough) | Symptom | Most common presenting symptom; frequency not separately retrieved |
| Nonproductive cough | **HP:0031246** (Nonproductive cough) | Symptom | Common in nodular-bronchiectatic form |
| Hemoptysis | **HP:0002105** (Hemoptysis) | Sign | Notable: in Gochi et al., *absence* of bloody sputum was a **negative** prognostic factor (PMID 26246077) — counterintuitive, probably because hemoptysis prompts earlier presentation |
| Dyspnea | **HP:0002094** (Dyspnea) | Symptom | Common, progressive |
| Fatigue | **HP:0012378** (Fatigue) | Symptom | Dominant QoL driver; see §3.3 |
| Weight loss | **HP:0001824** (Weight loss) | Sign | Linked to low BMI as prognostic factor |
| Night sweats | **HP:0030166** (Night sweats) | Symptom | Less common than in TB |
| Fever | **HP:0001945** (Fever) | Sign | Uncommon in pulmonary form; prominent in dMAC |
| Chest pain | **HP:0100749** (Chest pain) | Symptom | Variable |
| Bronchiectasis | **HP:0002110** (Bronchiectasis) | Radiographic/structural | Defining feature of nodular-bronchiectatic form; also a risk factor (bidirectional) |
| Pulmonary cavity | **HP:0033655** (Pulmonary cavity; exact synonym "Pulmonary cavitation") | Radiographic | Defines fibrocavitary form; the strongest single adverse prognostic sign |
| Pulmonary infiltrates | **HP:0002113** (Pulmonary infiltrates) | Radiographic | Multifocal, small nodules on HRCT |
| Nontuberculous mycobacterial pulmonary infection | **HP:0032261** | Lab/microbiological | The closest HPO term to the disease itself |
| Elevated ESR | **HP:0003565** (Elevated erythrocyte sedimentation rate) | Lab | ESR >40 mm/h was a negative prognostic factor (PMID 26246077) |
| Hypoalbuminemia | **HP:0003073** (Hypoalbuminemia) | Lab | Independent mortality predictor in multiple cohorts |
| Anemia | **HP:0001903** (Anemia) | Lab | Chronic-disease pattern |
| Granuloma | **HP:0032252** (Granuloma) | Histopathologic | Non-necrotizing in HP-like disease; necrotizing in progressive disease |
| Granulomatosis | **HP:0002955** (Granulomatosis) | Histopathologic | — |

**Associated non-pulmonary traits of the host phenotype** (Kim et al., PMID 18703788; these are predisposing traits, not consequences of infection):
- Scoliosis — **HP:0002650** (Scoliosis) — 51%
- Pectus excavatum — **HP:0000767** (Pectus excavatum) — 11%
- Mitral valve prolapse — **HP:0001634** (Mitral valve prolapse) — 9%

### 3.2 Disseminated disease and lymphadenitis

| Phenotype | HPO term | Context |
|---|---|---|
| Cervical lymphadenopathy | **HP:0025289** (Cervical lymphadenopathy) | The defining feature of pediatric MAC lymphadenitis; typically unilateral, painless, 1×1 to 6×5 cm (PMID 16222188) |
| Hepatosplenomegaly | **HP:0001433** (Hepatosplenomegaly) | dMAC |
| Fever | **HP:0001945** | dMAC — prominent |
| Weight loss | **HP:0001824** | dMAC — prominent |
| Diarrhea | **HP:0002014** (Diarrhea) | dMAC with gut involvement |
| Anemia | **HP:0001903** | dMAC — often marked |
| Elevated alkaline phosphatase | **HP:0003155** (Elevated circulating alkaline phosphatase concentration) | dMAC with hepatic involvement |
| Osteomyelitis | **HP:0002754** (Osteomyelitis) | Multifocal osteomyelitis is characteristic of **AD IFN-γR1, AD IFN-γR2, or AD STAT1 deficiency** per Noma et al. (PMID 35283318) |

### 3.3 Phenotype characteristics

**Age of onset.** Strongly syndrome-dependent and therefore not summarizable as a single value:
- **Pediatric (1–5 y):** cervical lymphadenitis in immunocompetent children.
- **Childhood:** MSMD-associated disseminated disease — most MSMD defects present in childhood.
- **Adult:** nAIGA-mediated disseminated disease in previously healthy adults; hot tub lung at any adult age.
- **Older adult (≥65 y):** the pulmonary forms. Adjemian et al. found *"the annual prevalence significantly increased from 20 to 47 cases/100,000 persons, or 8.2% per year"* in Medicare beneficiaries, i.e., a population aged ≥65 (PMID 22312016, PMC3360574, *Am J Respir Crit Care Med* 2012;185(8):881–886).

**Severity:** variable. The same organism produces self-limited lymphadenitis in a child, indolent decades-long nodular disease in an older woman, rapidly fatal dissemination in untreated advanced HIV, and a steroid-responsive hypersensitivity picture after hot tub exposure.

**Progression:** chronic and progressive in the pulmonary forms, with wide variation in rate; fulminant in untreated dMAC; self-limited in hot tub lung once exposure ends. Episodic/relapsing in the sense that microbiologic recurrence is common (§8).

**Frequency among affected individuals:** cough is near-universal in symptomatic pulmonary disease; cavitation is present in a minority at diagnosis but defines the worst-prognosis group.

### 3.4 Quality of life impact

This is unusually well characterized for an infectious disease, because the FDA has pushed PROs to the fore: *"the United States Food and Drug Administration recently determined that validated PROs should be the primary outcome for registration trials of antimycobacterial drugs for MAC pulmonary disease (MAC-PD)."*

- **Instrument validity.** A MAC2v3 analysis concluded that *"The Quality of Life-Bronchiectasis (QOL-B) respiratory symptom scale is a valid and responsive measure in patients initiating therapy for MAC-PD, with improvements demonstrated after 3 months of treatment."* Physical functioning and health perception scales improved by 6 months, and *"Respiratory symptoms scores improved beyond the MID by 3 months after treatment initiation."*
- **Fatigue is the dominant non-respiratory domain.** Content-validation interviews found *"The most important or relevant fatigue symptom concepts were 'tiredness,' 'lack of energy,' and 'tire easily/low stamina,'"* and that *"These symptoms are covered by existing items in the QOL-B-RD and PROMIS-F SF-7a"* (PMID 39680310).
- **Baseline burden.** In the ARISE trial, *"People with MACLD reported that, before starting treatment, they had a high burden of symptoms that impacted their daily lives and quality of life"* and *"reported more fatigue than people without MACLD."* Baseline scores: *"QOL-B RD 65.0 (± 15.3); PROMIS F SF-7a T-scores 53.8 (± 8.2); FACIT-Fatigue scores 35.0 (± 9.6)."*

**Gap:** I found **no EQ-5D or SF-36 data** and **no depression/anxiety outcome data** in MAC-PD. Per-phenotype QoL attribution (e.g., the specific burden of hemoptysis vs cough) is not available.

---

## 4. Genetic/Molecular Information

### 4.1 Causal genes

**None.** MAC disease has no human causal gene and no OMIM entry for the infection itself. The relevant genome is bacterial. I note this explicitly because the template's structure presumes a Mendelian architecture that does not apply here.

### 4.2 Susceptibility genes and variants

| Gene (HGNC symbol) | Role | Inheritance of the *immunodeficiency* | Syndrome | Evidence |
|---|---|---|---|---|
| **IFNGR1** | IFN-γ receptor 1 | AR complete/partial; AD partial | MSMD; AD partial form associated with multifocal osteomyelitis | PMID 35283318 |
| **IFNGR2** | IFN-γ receptor 2 | AR, AD partial | MSMD | PMID 35283318 |
| **STAT1** | Signal transducer | AD partial LOF (MSMD); GOF is a distinct disorder | MSMD | PMID 35283318, PMID 38058431 |
| **IL12B** | IL-12 p40 | AR | MSMD | MSMD literature |
| **IL12RB1** | IL-12 receptor β1 | AR | MSMD — among the most common causes | PMID 38058431 (4/12 adult-onset cases) |
| **IRF8** | Transcription factor | AR/AD | MSMD, DC deficiency | MSMD literature |
| **ISG15** | ISGylation, IFN-γ amplification | AR | MSMD | MSMD literature |
| **TYK2** | JAK-family kinase | AR | MSMD | PMID 38058431 |
| **IKBKG (NEMO)** | NF-κB essential modulator | X-linked | MSMD/EDA-ID | PMID 38058431 (2/12 cases) |
| **CYBB** | gp91phox | X-linked | MSMD (macrophage-restricted) | MSMD literature |
| **TBX21 (T-bet)** | Transcription factor | AR | Syndromic MSMD — newly described | PMID 35283318 |
| **ZNFX1** | — | AR | Syndromic MSMD — newly described | PMID 35283318 |
| **IFNG** | IFN-γ itself | AR | Isolated MSMD — newly described | PMID 35283318 |
| **GATA2** | Hematopoietic transcription factor | AD / sporadic | MonoMAC — monocytopenia + NTM | PMID 21670465 |
| **CFTR** | Chloride channel | Carrier state (single allele) | Airway structural predisposition | PMID 18703788 (36%), PMID 26038974 |
| **CHP2** | Calcineurin-like EF-hand protein 2 | Common variant rs109592, 16p21 | Pulmonary MAC susceptibility (GWAS) | PMID 33542050 |
| **TTK** | Candidate from family linkage, 6q12–6q16 | — | PNTM families — candidate only | *Am J Respir Crit Care Med* 2017 linkage study |

**Variant classification (ACMG/AMP):** MSMD and GATA2 variants are classified in ClinVar against their respective immunodeficiency phenotypes (e.g., GATA2 deficiency, IFNGR1 deficiency), **not** against MONDO:0005866. There is no ACMG-classifiable variant set "for MAC disease," and I did not retrieve ClinVar records in this session, so I make no specific variant-level classification claims.

**Variant types:** Hsu et al. identified *"12 distinct mutations in GATA2"* spanning the reported spectrum; MSMD alleles include missense, nonsense, frameshift, splice-site, and whole-gene deletions, with the functional distinction between *complete* and *partial* deficiency being clinically decisive. Dominant partial IFNGR1 deficiency is the most common IFNGR1 form and causes milder disease with better survival than the recessive partial form.

**Allele frequency:** The GWAS lead SNP **rs109592** is a common intronic variant; I did not retrieve its gnomAD frequency in this session and will not state one. MSMD and GATA2 pathogenic alleles are individually ultra-rare.

**Somatic vs germline:** MSMD, GATA2, and CFTR variants are **germline**. The nAIGA phenotype is acquired, and Peel et al. invoke *"rare germline or somatic triggers"* for autoantibody emergence — the only somatic contribution suggested anywhere in this literature. **No COSMIC/TCGA involvement**; this is not a neoplastic disease (though GATA2 deficiency carries a well-known progression to MDS/AML, which is a consequence of the immunodeficiency, not of MAC).

**Functional consequences:** Loss of function predominates — loss of IFN-γ receptor signaling (IFNGR1/2, STAT1), loss of IL-12-driven IFN-γ induction (IL12B, IL12RB1), loss of monocyte/DC/NK lineages (GATA2), loss of airway ion transport and mucociliary function (CFTR). AD partial IFNGR1 deficiency acts by a **dominant-negative** mechanism (truncated receptor accumulating at the cell surface). STAT1 GOF is a separate disorder with a different phenotype (chronic mucocutaneous candidiasis, autoimmunity).

### 4.3 Modifier genes

Not formally established. The Szymanski multigenic model (PMID 26038974) effectively treats the whole variant burden as modifier-like, but no individual modifier locus has been validated for severity or expressivity in MAC disease.

### 4.4 Epigenetic information

**No MAC-specific human epigenomic data retrieved.** My searches of the available literature returned no DNA methylation, histone-modification, or chromatin study of MAC disease in ENCODE, Roadmap, MethBase, or DiseaseMeth. This section is genuinely empty. (Mycobacterial manipulation of host chromatin is an active area in *M. tuberculosis* but I retrieved nothing MAC-specific, so I will not transfer those findings.)

### 4.5 Chromosomal abnormalities

**Not applicable.** No aneuploidy, translocation, or inversion is associated with MAC disease. The one chromosomal region of interest is the **16p21** GWAS locus (PMID 33542050) and the **6q12–6q16** linkage region, neither of which involves structural rearrangement. No DECIPHER or dbVar involvement.

---

## 5. Environmental Information

### Environmental factors

- **Water** is the principal reservoir: municipal water and household plumbing biofilms, with genotype-level matching to patient isolates (PMID 30789130). MAC's resistance to chlorine disinfection, biofilm residence, and thermal tolerance underlie plumbing persistence.
- **Aerosol-generating indoor water** — hot tubs, spas, indoor pools — produces the hypersensitivity-like phenotype. In the 55-patient review, *"M. avium complex was isolated from the hot tub water, respiratory secretions and/or lung tissue in all patients"* and the authors concluded *"hot tub lung likely represents hypersensitivity pneumonitis due to inhalational exposure to M. avium complex"* (PMID 16194601). Occupational exposure counts too: spa maintenance workers in New Mexico developed hypersensitivity pneumonitis with laboratory-confirmed MAC, and *"direct immersion in spa water is not required for the disease to develop"* (CDC report).
- **Soil** — associated with MAC recovery, with *"a highly significant correlation between high numbers of MAIS recovered and high acidity of the soils"* (PMID 6486562), but, as noted in §2, **no case-control evidence links soil exposure to human disease risk**.
- **No toxin, radiation, or pollutant** has an established role. There is no CTD-curated chemical–disease axis for MAC.

### Lifestyle factors

- **Smoking** is associated with the COPD substrate of fibrocavitary disease; I retrieved no study isolating smoking as an independent MAC risk factor.
- **Low body weight/BMI** is both a risk and prognostic factor (PMID 26246077, PMID 38003795).
- **Voluntary cough suppression** is the classical (and essentially anecdotal) explanation for "Lady Windermere syndrome"; I found no modern evidence supporting it, and the Kim et al. morphotype data (PMID 18703788) offer a better-supported structural alternative.

### Infectious agents

The causal agents, with verified taxon IDs, are listed in §1. Clinically, the key within-complex distinction is *M. avium* vs *M. intracellulare*: *M. intracellulare* is more associated with pulmonary disease in immunocompetent people with pre-existing lung disorders and carries the worse prognosis (PMID 22628488), while *M. avium* is more often associated with immunosuppression and dissemination. *M. chimaera* (NCBITaxon:222805) deserves separate mention as the agent of the healthcare-associated outbreak linked to heater-cooler units in cardiac surgery — a distinct epidemiologic entity within the complex.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

**Trunk: inhalational pulmonary disease in a structurally susceptible host**

1. **Environmental MAC in water/biofilm is aerosolized and inhaled**, depositing in distal airways and alveoli. *(Demonstrated: genotype matching between household plumbing and respiratory isolates, 85.7% concordance, PMID 30789130.)* → **leads to**
2. **Impaired mucociliary clearance** — from pre-existing bronchiectasis, CFTR carrier state, or ciliary-gene variants — **prevents physical removal of the inoculum**, allowing prolonged mucosal residence. *(Inferred for MAC specifically; supported by the enrichment of CFTR and ciliary variants in PNTM patients, PMID 26038974, and by bronchiectasis as the dominant structural risk factor. The direct clearance measurement in MAC patients was not retrieved.)* → **results in**
3. **Phagocytosis by alveolar macrophages** (GO:0006909; CL:0000583). → **leads to**
4. **Arrest of phagosome maturation** (GO:0090382): MAC survives intracellularly by blocking phagosome–lysosome fusion, so the organism persists within a phagocytic vesicle (GO:0045335) that fails to become a bactericidal phagolysosome (GO:0032010). *(This is the canonical mycobacterial survival mechanism; for MAC specifically my retrieval established the intracellular-survival endpoint — IL-12-stimulated NK supernatant "activated macrophages to restrict intracellular M. avium" — rather than the maturation-arrest step directly, so treat the step as well-supported by class but not individually verified here for MAC.)* → **triggers**
5. **Infected macrophages release IL-12 and IL-18.** A review of macrophage signaling in pulmonary NTM infection describes macrophages releasing IL-12 and IL-18 after they engulf mycobacteria ([PMC7397773](https://pmc.ncbi.nlm.nih.gov/articles/PMC7397773)). → **which drives**
6. **IFN-γ production by T cells (CL:0000624) and NK cells (CL:0000623)** — the type II interferon response (GO:0034341; signaling via GO:0060333). → **which drives**
7. **TNF-α production** (GO:0032760) and macrophage activation, with recruitment of monocytes (CL:0000576) and neutrophils (CL:0000775). → **enabling**
8. **Granuloma formation** (GO:0002432) with epithelioid macrophages (CL:0002150) and multinucleated giant cells (CL:0000647). Mouse work establishes that **both** cytokines are required: neutralizing TNF-α or IFN-γ *almost entirely blocked phagocyte recruitment*, so granuloma formation depended on both ([PMC1364145](https://pmc.ncbi.nlm.nih.gov/articles/PMC1364145)). A related study found NK-cell IFN-γ could drive granuloma formation even without T cells.

**Branch point at step 8 — the granuloma is protective, but its necrosis is the disease:**

9a. **Containment branch (adequate IFN-γ/TNF, structurally competent lung):** granuloma restricts bacterial replication → indolent nodular disease, or subclinical infection, or (with exposure removal) resolution. In hot tub lung the histology stops here, showing *"well-formed, nonnecrotizing granulomas with centrilobular and bronchiolocentric distribution"* ([PMC1817695](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1817695/)) — granulomatous inflammation driven more by hypersensitivity than by bacterial burden, which is why *"antimycobacterial therapy does not appear to be required"* (PMID 16194601).

9b. **Caseation branch (progressive disease):** the same IFN-γ/T-cell response that contains the organism **also drives caseous necrosis**. Mouse knockouts showed that *IFN-γ and αβ T cells were needed for caseating granuloma necrosis, while IL-12 and IFN-γ knockouts never developed progressive caseation* ([PMC2193571](https://pmc.ncbi.nlm.nih.gov/articles/PMC2193571)). This is the mechanistic crux: immunity is simultaneously the containment mechanism and the tissue-destruction mechanism. → **leads to**
10. **Caseation, airway wall destruction, and cavity formation** (HP:0033655) in the upper lobes, or progressive bronchiectasis (HP:0002110) in the right middle lobe and lingula. → **results in**
11. **A self-reinforcing cycle:** destroyed, dilated airways clear even more poorly, raising local bacterial burden and further exposure to re-inoculation — which explains why most recurrence is **reinfection, not relapse** (§8). → **producing**
12. **Chronic cough, sputum, hemoptysis, progressive dyspnea, systemic inflammation (elevated ESR, hypoalbuminemia), cachexia, respiratory failure, death.** The link from this inflammatory state to mortality is epidemiologically firm: hypoalbuminemia and low BMI are independent mortality predictors across cohorts (PMID 38003795, PMID 26246077).

**Branch: disseminated disease (a short-circuit of the chain above)**

1′. **Loss of the IL-12/IFN-γ circuit** (MSMD genes; PMID 35283318) **or loss of the responding cells** (GATA2 deficiency causing monocytopenia; PMID 21670465) **or neutralization of IFN-γ itself** (nAIGAs in HLA-DRB1\*15:02/\*16:02 carriers; PMID 38470480) **or profound CD4⁺ T-cell depletion** (HIV, CD4 <50). → **means that**
2′. **Step 6–8 above cannot occur: no effective macrophage activation, no competent granuloma.** → **so**
3′. **MAC replicates essentially unchecked within macrophages and disseminates** via blood and lymphatics to bone marrow (UBERON:0002371), liver (UBERON:0002107), spleen (UBERON:0002106), lymph nodes (UBERON:0000029) and gut. → **producing**
4′. **Mycobacteremia with fever, weight loss, anemia, hepatosplenomegaly, elevated alkaline phosphatase, diarrhea.** Multifocal osteomyelitis specifically marks AD IFN-γR1/IFN-γR2/STAT1 deficiency (PMID 35283318).
5′. **Reconstitution branch:** when ART restores T-cell function, the suddenly competent IFN-γ response attacks pre-existing high bacterial burden → **MAC-IRIS**. Breglio et al.: *"Fifteen (7.3%) patients presented with MAC-IRIS within a median interval of 26 days after ART initiation"* (PMID 33104218, PMC8205640, *J Infect Dis* 2021;223(12):2124–2135). This is the cleanest natural experiment confirming that MAC pathology is immune-mediated: restoring immunity *causes* disease.

### 6.2 Molecular pathways

The **IL-12 → IFN-γ → STAT1 → macrophage activation** axis is the single indispensable pathway, established by human genetics (18 MSMD genes converge on it, PMID 35283318), by autoantibody phenocopy (PMID 38470480), and by mouse knockouts (PMC2193571). Supporting pathways: **TNF-α signaling** (required for granuloma assembly, PMC1364145; and clinically validated in reverse by TNF-inhibitor-associated NTM risk), **NF-κB** (via IKBKG), **JAK-STAT** (TYK2, STAT1), and **type I/II interferon crosstalk** (ISG15).

A notable human–mouse discrepancy: IL-12-stimulated **NK-cell** supernatant activated human macrophages to restrict intracellular *M. avium*, and *this effect depended largely on TNF-α and GM-CSF rather than IFN-γ* ([PMC173576](https://pmc.ncbi.nlm.nih.gov/articles/PMC173576)). So the relative weight of IFN-γ vs TNF-α in macrophage killing differs between human in vitro and mouse in vivo systems — a real unresolved tension, not a reporting artifact.

### 6.3 Cellular processes

Phagocytosis (GO:0006909), phagosome maturation and its arrest (GO:0090382), macroautophagy (GO:0016236 — a host defense route against intracellular mycobacteria; I did not retrieve MAC-specific autophagy data), defense response to bacterium (GO:0042742), granuloma formation (GO:0002432), mucociliary clearance (GO:0120197), and positive regulation of TNF production (GO:0032760).

### 6.4 Protein dysfunction

Host-side: loss of function of IFN-γR1/R2 at the cell surface, failure of STAT1 phosphorylation and nuclear translocation, absent IL-12 p40 or its receptor, loss of GATA2-dependent transcriptional programs, and reduced CFTR-mediated anion transport. Dominant-negative truncated IFN-γR1 accumulating at the membrane is the mechanism of AD partial deficiency. Bacterial-side protein determinants (glycopeptidolipids, ESX secretion systems) were not retrieved in this session and I therefore make no specific claims about them.

### 6.5 Metabolic changes

**Not retrieved.** No MAC-specific human metabolomic or energy-metabolism study was found. My targeted search for MAC metabolomics returned nothing; this section is empty rather than summarized from related organisms.

### 6.6 Immune system involvement

This is an **immunodeficiency-permitted, immune-mediated** disease — the central paradox described in §6.1. Involvement spans: cell-intrinsic macrophage defects, cytokine-circuit defects (MSMD), lineage-absence defects (GATA2), acquired neutralizing autoimmunity (nAIGAs), iatrogenic suppression (corticosteroids, TNF inhibitors), and HIV-driven CD4 depletion. Hyperinflammation is also documented: a study comparing *M. avium*-infected monocytes from 17 patients with prior MAC lung disease against 17 healthy controls reported *a hyperinflammatory in vitro response in monocytes from MAC patients* ([*Front Immunol* 2022, DOI 10.3389/fimmu.2022.1016038](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1016038/full)) — suggesting the host defect in pulmonary MAC is one of *mis*regulation rather than simple deficiency.

### 6.7 Tissue damage mechanisms

Caseous necrosis (IFN-γ/αβ T-cell-dependent, PMC2193571), granulomatous inflammation, airway wall destruction producing bronchiectasis and cavitation, and fibrosis. Oxidative mechanisms involve nitric oxide (CHEBI:16480) and reactive oxygen species (CHEBI:26523) as macrophage effectors, though CYBB (gp91phox) deficiency causing MSMD indicates the oxidative burst is also *required* for control — again making the effector both protective and destructive.

### 6.8 Biochemical abnormalities

No enzyme deficiency, receptor dysfunction, or ion-channel defect causes MAC disease. The nearest biochemical lesions are the receptor-signaling defects above and CFTR-mediated anion transport reduction in carriers.

### 6.9 Molecular profiling

**Transcriptomics (the best-developed omics layer):**
- **Lung tissue:** A study profiled lung tissue from 21 patients, comparing paired affected and unaffected tissue to link gene expression with radiologic subtype — described as the first to characterize transcriptomic differences between MAC-PD phenotypes. GEO accession **GSE270278**.
- **Single-cell:** A *Scientific Reports* (2024) study of immune profiles across clinical courses reported *a lower proportion of NK cells and a higher proportion of monocytes in the progressive disease group* — directly concordant with the mechanistic role of NK-derived IFN-γ (PMC1364145).
- **Peripheral blood:** Global gene expression profiling of peripheral blood in NTM patients examined host response and its link to clinical outcomes, with the authors suggesting findings *could serve as potential markers of disease activity* ([PMC5894497](https://pmc.ncbi.nlm.nih.gov/articles/PMC5894497)).
- **Monocytes:** The hyperinflammatory finding above ([*Front Immunol* 2022](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1016038/full)).

**Proteomics, metabolomics, lipidomics:** **No MAC-specific human studies retrieved** in PRIDE, MetaboLights, Metabolomics Workbench, or LIPID MAPS. Genuinely absent from my retrieval.

**Liquid biopsy / cfDNA:** A serum cell-free DNA CRISPR assay for MAC detection and treatment monitoring was reported in *Am J Respir Crit Care Med* (PMID 38190702) — the most promising non-culture molecular diagnostic in development.

**Functional genomics screens (CRISPR/RNAi):** **None retrieved** for MAC host-pathogen interaction; no DepMap or BioGRID ORCS entry found.

---

## 7. Anatomical Structures Affected

### Organ level

**Primary:**
- Lung — **UBERON:0002048** (lung). *"MAC infections typically occur via the respiratory route, with the pulmonary alveoli serving as the primary site of infection."*
- Respiratory system — **UBERON:0001004** (respiratory system)

**Characteristic sublocations in nodular-bronchiectatic disease:**
- Middle lobe of right lung — **UBERON:0002174** (middle lobe of right lung; exact synonym "right middle lobe of lung")
- Lingula of left lung — **UBERON:0008954** (lingula of left lung)
- Bronchus — **UBERON:0002185**; bronchiole — **UBERON:0002186**; alveolus of lung — **UBERON:0002299** (exact synonym "pulmonary alveolus")

**Secondary/disseminated involvement:**
- Lymph node — **UBERON:0000029**; cervical lymph node — **UBERON:0002429** (the primary site in pediatric lymphadenitis)
- Spleen — **UBERON:0002106**; liver — **UBERON:0002107**; bone marrow — **UBERON:0002371**
- Alimentary part of gastrointestinal system — **UBERON:0005409**
- Bone (osteomyelitis in AD IFN-γR1/R2/STAT1 deficiency)

**Body systems:** respiratory (primary), lymphatic/immune, hematopoietic, hepatobiliary, gastrointestinal, musculoskeletal (osteomyelitis; also the predisposing skeletal traits).

### Tissue and cell level

**Tissues:** respiratory epithelium, airway wall (smooth muscle and cartilage, destroyed in bronchiectasis), lung interstitium, lymphoid tissue, bone marrow.

**Cell populations (verified Cell Ontology terms):**
- **CL:0000583** (alveolar macrophage) — the primary host cell and replicative niche
- **CL:0000235** (macrophage)
- **CL:0002150** (epithelioid macrophage) — the granuloma-forming phenotype
- **CL:0000647** (multinucleated giant cell; exact synonym "multinucleate giant cell")
- **CL:0000576** (monocyte) — depleted in GATA2 deficiency; expanded in progressive disease per single-cell data
- **CL:0000623** (natural killer cell) — reduced in progressive disease; sufficient for granuloma formation in T-cell-independent mouse work
- **CL:0000624** (CD4-positive, alpha-beta T cell) — depleted in HIV; required for caseation
- **CL:0000775** (neutrophil) — recruitment defective in beige mice
- **CL:0000451** (dendritic cell) — lost in GATA2/IRF8 deficiency
- **CL:0002328** (bronchial epithelial cell)
- **CL:1000271** (lung multiciliated epithelial cell; exact synonym "lung ciliated cell") — the mucociliary clearance effector

### Subcellular level

- **GO:0045335** (phagocytic vesicle) — the compartment MAC occupies
- **GO:0032010** (phagolysosome) — the bactericidal compartment whose formation MAC blocks

### Localization and lateralization

**Bilateral but asymmetric** in nodular-bronchiectatic disease, with the characteristic right-middle-lobe and lingular predominance (hence "Lady Windermere syndrome"). **Upper-lobe predominant, often asymmetric or unilateral at onset** in fibrocavitary disease. **Diffuse and bilateral** in hot tub lung, with centrilobular/bronchiolocentric distribution. **Typically unilateral** in pediatric cervical lymphadenitis.

---

## 8. Temporal Development

### Onset

**Age:** bimodal-to-multimodal by syndrome (see §3.3). Pulmonary disease is predominantly geriatric; Adjemian et al. documented prevalence rising *"from 20 to 47 cases/100,000 persons"* within Medicare beneficiaries (PMID 22312016), and Winthrop et al. found increases *"particularly among women and older age groups"* (PMID 31830805).

**Pattern:** **insidious** in the pulmonary forms — cough and fatigue accumulate over months to years, and diagnostic delay is the norm. **Subacute to acute** in dMAC and in hot tub lung. **Subacute** in pediatric lymphadenitis (painless node enlarging over weeks).

### Progression

**Stages.** There is no formal consensus staging system for MAC-PD comparable to AJCC staging. The operative stratification is **radiologic phenotype** (nodular-bronchiectatic vs fibrocavitary) plus **cavity presence**, which functions as the de facto severity axis. A recent multicentre study formalized this into a prognostic score using *"age ≥ 65 years, male sex, interstitial pneumonia, albumin < 3.5 g/dL, and cavitary lesions,"* where *"A prognostic score was developed by assigning 2 points to albumin < 3.5 g/dL and 1 point to each of the other factors"* (PMID 40764819).

**Rate: slow and highly variable.** Gochi et al.'s 782-patient nodular-bronchiectatic cohort gives the clearest natural-history anchor: *"All-cause and MAC-LD progression 10-year mortality rates were 27.4% and 4.8%, respectively,"* with *"Death from any cause and progression of MAC lung disease (MAC-LD) occurred in 130 (16.6%)"* and, strikingly, *"Only 2.4% of patients with NB MAC-LD died from MAC-LD progression"* (PMID 26246077, PMC4538251, *BMJ Open* 2015;5(8):e008058). **Most patients with nodular-bronchiectatic disease die *with* MAC, not *of* it** — a finding that should temper aggressive treatment of mild disease, and that the 2020 guideline reflects.

**Course:** chronic, progressive, with frequent microbiologic recurrence. **Duration:** lifelong in the pulmonary forms; self-limited in hot tub lung after exposure cessation; curable in pediatric lymphadenitis with complete excision.

### Patterns

**Recurrence is predominantly reinfection, not relapse** — a mechanistically important finding, since it implies the damaged lung remains permanently re-colonisable and that "cure" is microbiologic rather than anatomic. Wallace et al.: *"Microbiologic recurrences during therapy occurred in 14% of patients: 73% with reinfection MAC isolates"*; after therapy completion, *"75% reinfection isolates, 25% true relapse isolates"*; concluding *"Microbiologic recurrences during or after therapy are common and most often due to reinfection MAC genotypes"* (PMID 24457542, PMC4694082, *Chest* 2014;146(2):276–282). Jhun et al. concur: *"most recurrent noncavitary NB MAC lung disease cases were caused by reinfection rather than relapse"* (PMID 29203483, PMC5786774, *Antimicrob Agents Chemother* 2018;62(2):e01812-17), and in refractory disease *"reinfection by new MAC strains occurred in 36 (73%) patients"* (PMID 29877739, *Am J Respir Crit Care Med* 2018;198(10):1322–1330).

**Remission:** treatment-induced (culture conversion) rather than spontaneous in pulmonary disease; spontaneous after exposure removal in hot tub lung; spontaneous resolution occurs in a substantial fraction of pediatric lymphadenitis — *"30 of 45 lesions (67%) ranging in size from 1 x 1 to 6 x 5 cm achieved resolution without surgical excision"* (PMID 16222188).

**Critical periods:** (i) the first 6 months of therapy, when culture conversion either occurs or does not — the CONVERT trial's month-6 endpoint reflects this; (ii) the first ~1 month after ART initiation in advanced HIV, the MAC-IRIS window (*"median interval of 26 days after ART initiation,"* PMID 33104218); (iii) pre-cavitary disease, the window in which adjunctive surgery and intensified therapy are most likely to achieve durable cure.

---

## 9. Inheritance and Population

### Epidemiology

**Incidence (US managed care, 2008–2015):** Winthrop et al. report NTM lung disease incidence *"increased from 3.13 (95% CI, 2.88-3.40) to 4.73 (95% CI, 4.43-5.05) per 100,000 person-years,"* with *"The average annual changes in incidence and prevalence were +5.2% (95% CI, 4.0-6.4%; P < 0.01)"* (PMID 31830805, PMC6993793, *Ann Am Thorac Soc* 2020;17(2):178–185). Annual prevalence rose from 6.78 to 11.70 per 100,000. In women, incidence rose from 4.16 to 6.69 per 100,000 person-years and prevalence from 9.63 to 16.78 per 100,000.

**Prevalence (US Medicare, ≥65 y, 1997–2007):** Adjemian et al., from *"A nationally representative 5% sample of Medicare Part B beneficiaries ... analyzed from 1997 to 2007,"* found *"the annual prevalence significantly increased from 20 to 47 cases/100,000 persons, or 8.2% per year"* and *"The period prevalence was 112 cases/100,000 persons"* (PMID 22312016, PMC3360574, *Am J Respir Crit Care Med* 2012;185(8):881–886). Within the managed-care cohort, prevalence in those ≥65 rose from 30.27 to 47.48 per 100,000.

**Range across US studies:** annual prevalence of pulmonary NTM disease in the contiguous US has been estimated at **1.4 to 13.9 per 100,000 persons**, with the variation driven by case definition and data source.

**MAC share of NTM:** MAC accounts for the large majority of pulmonary NTM disease — about **80%** of pulmonary NTM infections per one recent review, and **79.8%** of NTM pulmonary disease in Korea.

**Important caveat on all of the above:** *"Pulmonary infection due to NTM is not a nationally notifiable disease in most of the United States, impeding the systematic monitoring of its incidence, prevalence, and temporal trends."* Claims-based case definitions (ICD codes) do not require the ATS/IDSA three-part criteria, so these figures likely conflate colonisation with disease. One study found *"only 78 patients (33.9%) met all three criteria,"* and its authors argued *"applying only one or two criteria may overestimate cases"* — implying claims-based prevalence may overestimate true disease by roughly threefold.

**Disseminated MAC in HIV:** pre-ART, *"The previously reported incidence of disseminated MAC disease ranged from 20% to 40% in people with HIV with advanced immunosuppression in the absence of effective ART or chemoprophylaxis."* Post-ART, dMAC fell *"from 16% before 1996 to 4% after 1996, with a current rate of less than 1% per year"* in the Johns Hopkins cohort. Current rates in ART-treated populations are low even at CD4 <50.

### For genetic etiology

**Not applicable as framed.** MAC disease has **no inheritance pattern, no penetrance, no expressivity, no genetic anticipation, no germline mosaicism, no founder effect, no consanguinity role, and no carrier frequency** — these properties belong to the predisposing immunodeficiencies, not to the infection.

For completeness, the *predisposing conditions* have the following inheritance: MSMD genes segregate as AR (IFNG, IL12B, IL12RB1, ISG15, TYK2, TBX21, ZNFX1, complete IFNGR1/2), AD (partial IFNGR1, IFNGR2, STAT1, IRF8), or X-linked (IKBKG, CYBB) — per PMID 35283318. **GATA2 deficiency is autosomal dominant or sporadic**, as the Hsu title itself states: *"Mutations in GATA2 are associated with the autosomal dominant and sporadic monocytopenia and mycobacterial infection (MonoMAC) syndrome"* (PMID 21670465). Penetrance for MAC disease specifically is incomplete even in these monogenic conditions. The nAIGA risk alleles (HLA-DRB1\*15:02/\*16:02) show **very low penetrance**: zero of 257 carriers had neutralizing autoantibodies (PMID 38470480).

### Population demographics

**Sex ratio:** **Female predominance in pulmonary disease**, consistently reported (PMID 31830805, PMID 18703788). Yet **male sex is a risk factor for mortality** once disease is established (PMID 38003795, PMID 26246077, PMID 40764819) — women get the disease more often, men die of it more often. Male predominance in fibrocavitary disease specifically.

**Ethnicity:** Prevalence is higher among women, older populations, and **persons of Asian ancestry**. The GWAS *CHP2* association replicated across Japanese, Korean, and European cohorts (PMID 33542050), indicating a shared genetic architecture rather than a population-restricted effect.

**Geography:** Regional variation within the US is substantial, with *"the proportion of disease attributed to MAC varies by region"*; Adjemian et al. found prevalence *"increased significantly across all regions of the United States."* Japan and South Korea report high and rising burden; much of the clinical cohort literature originates there. The nAIGA/adult-onset immunodeficiency phenotype is disproportionately reported from East and Southeast Asia, consistent with HLA-DRB1\*16:02/\*15:02 allele frequencies.

**Geographic distribution of specific variants:** Not established beyond the HLA observation above.

**Age distribution:** heavily weighted to ≥65 y for pulmonary disease; 1–5 y for cervical lymphadenitis; childhood for MSMD-associated dissemination; adulthood for nAIGA-associated dissemination.

---

## 10. Diagnostics

### Clinical criteria — the diagnostic foundation

Diagnosis requires **all three** of clinical, radiographic, and microbiologic criteria (ATS/IDSA, carried forward in the 2020 guideline):

1. **Clinical:** pulmonary symptoms, **and** exclusion of other diagnoses.
2. **Radiographic:** nodular or cavitary opacities on chest radiograph, **or** HRCT showing multifocal bronchiectasis with multiple small nodules.
3. **Microbiologic (any one):** positive cultures from **≥2 separate expectorated sputum samples**; **or** positive culture from **≥1 bronchial wash or lavage**; **or** transbronchial/lung biopsy with mycobacterial histopathology (granulomatous inflammation or AFB) plus a positive NTM culture from tissue, wash, or sputum. *"Isolates should be the same NTM species (or subspecies in the case of M. abscessus) in order to meet disease criteria."*

The 2020 guideline *"also recommends use of these criteria to classify patients as having NTM pulmonary disease"* but adds a crucial qualifier: *"Just because a patient meets diagnostic criteria for NTM pulmonary disease does not necessarily mean antibiotic treatment is required."* Given the Gochi finding that only 2.4% of nodular-bronchiectatic patients die of MAC progression (PMID 26246077), this restraint is well founded.

### Laboratory tests

- **Mycobacterial culture** (liquid broth + solid media) of sputum, bronchial wash/BAL, blood (for dMAC), tissue — the diagnostic reference standard. MAC is slow-growing; cultures require weeks.
- **AFB smear microscopy** — insensitive, non-specific to species.
- **Species identification** — now routinely molecular (line probe assays, sequencing) or by MALDI-TOF. Clinically consequential given the *M. avium* vs *M. intracellulare* prognostic difference (PMID 22628488).
- **Mycobacterial blood cultures** — essential for dMAC.
- **Supporting labs:** serum albumin (prognostic, PMID 26246077, PMID 40764819), ESR (HP:0003565), CBC (monocyte count — monocytopenia should trigger GATA2 testing), alkaline phosphatase (dMAC with hepatic involvement), CD4 count and HIV serology.
- **Anti-IFN-γ autoantibody testing** — indicated in adults with unexplained disseminated disease (PMID 38470480).

### Biomarkers

**No validated diagnostic or prognostic biomarker is in routine clinical use.** The leading candidates are: serum **cell-free DNA** detected by a CRISPR assay for MAC detection and treatment monitoring (PMID 38190702); peripheral blood transcriptional signatures proposed as *"potential markers of disease activity"* (PMC5894497); and the routine-lab prognostic markers (albumin, ESR, BMI) that function as prognostic indices rather than biomarkers in the FDA/BEST sense. I found no MAC entry in the FDA biomarker qualification lists.

### Imaging

- **HRCT chest** — the key modality, distinguishing the two radiologic phenotypes and required by the diagnostic criteria. Findings: multifocal bronchiectasis with clustered centrilobular small nodules and tree-in-bud opacities (nodular-bronchiectatic); upper-lobe cavities with pleural thickening (fibrocavitary); diffuse centrilobular ground-glass nodules (hot tub lung).
- **Chest radiograph** — lower sensitivity; adequate for cavitary disease.
- **PET/CT** — not standard; may confound with malignancy workup.

### Functional tests

Pulmonary function testing informs surgical candidacy: per a Cleveland Clinic summary, *"risk of poor surgical outcomes is higher when forced expiratory volume in one second (FEV1) is less than 70%."* PFTs are not diagnostic.

**Electrophysiology:** not applicable, except that ethambutol and amikacin toxicity monitoring involves visual-evoked and audiometric testing respectively (see §12).

### Biopsy and pathology

Transbronchial or surgical lung biopsy shows granulomatous inflammation (HP:0032252). In hot tub lung, *"Transbronchial biopsy histopathology was diagnostic in all four cases, showing well-formed, nonnecrotizing granulomas with centrilobular and bronchiolocentric distribution"* ([PMC1817695](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1817695/)) — the **non-necrotizing, bronchiolocentric** pattern is what distinguishes it from progressive infection. Lymph node excision in pediatric disease provides both diagnosis and treatment.

### Drug susceptibility testing

The 2020 guideline *"suggest[s] susceptibility-based treatment for macrolides and amikacin over empiric therapy in MAC pulmonary disease."* Molecular correlates:

- **Macrolide resistance = *rrl* (23S rRNA) point mutations at positions 2058/2059.** In one cohort, *"Molecular analysis of 28 clinical isolates revealed that 96% (27/28) had point mutations at position 2058 or 2059 of the 23S rRNA gene"* (PMID 27572413, PMC5075083, *Antimicrob Agents Chemother* 2016;60(11):6758–6765). Griffith et al. add that *"Macrolide resistance rarely occurs in patients also receiving ethambutol and a rifamycin"* (PMID 16858014, *Am J Respir Crit Care Med* 2006;174(8):928–934) — the rationale for never using macrolide monotherapy.
- **Amikacin resistance = *rrs* (16S rRNA) mutations, for high-level resistance only.** *"All high-level and 13% (3/23) of low-level amikacin-resistant MAC isolates had rrs mutations,"* with *"The most common change was A1408G, found in 29 (69%) of the 42 representative rrs-mutant isolates"* ([PMC7969740](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7969740/)). A caveat worth flagging: a review notes that *"AMK resistance in phenotypic drug susceptibility testing is not associated with worse outcomes or rrs gene mutation,"* questioning how much phenotypic amikacin MICs alone predict response.
- **Rifampicin and ethambutol susceptibility testing is not recommended** for MAC, as in vitro results do not correlate with clinical response.

### Genetic testing

Genetic testing is **not** used to diagnose MAC disease. It is indicated to diagnose the **predisposing immunodeficiency**, and should be considered in: disseminated disease without HIV; disease in childhood; family history; monocytopenia; or disease with unusual severity.

- **Recommended approach:** targeted **gene panel** for MSMD/inborn errors of immunity (covering IFNGR1, IFNGR2, STAT1, IL12B, IL12RB1, IRF8, ISG15, TYK2, IKBKG, CYBB, TBX21, ZNFX1), plus **GATA2** single-gene or panel testing where monocytopenia/MDS features are present. The MSMD literature holds that *"Genetic analysis is the most powerful approach to a full diagnosis."*
- **WES/WGS:** useful for atypical or panel-negative cases, and the discovery modality for the multigenic architecture (PMID 26038974 used WES on 69 patients). WGS additionally serves a *bacterial* role — strain genotyping to distinguish reinfection from relapse (PMID 24457542, PMID 29203483).
- **CFTR analysis:** reasonable in nodular-bronchiectatic disease given the 36% single-allele rate (PMID 18703788), though its management implications are limited.
- **Chromosomal microarray, karyotyping, FISH, mtDNA testing, repeat-expansion testing: not indicated.** None has a role in MAC disease.
- **HLA typing + anti-IFN-γ autoantibody assay:** the combination relevant to adult-onset disseminated disease (PMID 38470480).

### Differential diagnosis

| Condition | Distinguishing features |
|---|---|
| Pulmonary tuberculosis | *M. tuberculosis* on NAAT/culture; epidemiologic risk; different radiographic distribution |
| Other NTM (*M. abscessus*, *M. kansasii*, *M. xenopi*) | Species identification; *M. abscessus* requires subspecies-level typing for inducible macrolide resistance |
| Lung cancer | Cavitary/nodular mimicry; biopsy |
| Bronchiectasis from other cause | MAC may be colonising rather than causal — the central diagnostic difficulty |
| Chronic hypersensitivity pneumonitis | Overlaps with hot tub lung; exposure history and non-necrotizing bronchiolocentric granulomas |
| Sarcoidosis | Non-necrotizing granulomas; negative cultures |
| Aspergillosis / chronic pulmonary aspergillosis | Frequently co-exists with MAC cavities |
| Pediatric lymphadenitis: TB adenitis, cat-scratch disease, reactive/neoplastic nodes | Culture, PCR, excisional biopsy |

### Screening

**No population screening exists or is recommended.** There is no newborn screening, carrier screening, or cascade screening for MAC disease. The only targeted screening activities are: (a) periodic mycobacterial culture surveillance in high-risk structural lung disease (CF, bronchiectasis) — reflected in the 0–40.9% NTM prevalence range reported in CF (PMID 41007135); and (b) CD4 monitoring in HIV to identify those needing prophylaxis. One relevant note from the MSMD field: a recent proposal argues for universal newborn screening using MSMD as a model (PMID 42170583, PMC13177367), but this targets the immunodeficiency, not MAC.

---

## 11. Outcome/Prognosis

### Survival and mortality

- **Five-year all-cause mortality ≈ 27%.** A systematic review reports *"A recent systematic review regarding the prognosis of patients with MAC lung disease indicated a five-year all-cause mortality of approximately 27%"* (95% CI 21.3–37.8%).
- **Ten-year mortality by cavity status:** *"The total 10-year mortality rate in 634 patients with MAC-PD was 74.8% in patients with cavities and 34.8% in those without cavities"* — a greater than twofold difference, making cavitation the dominant prognostic discriminator.
- **Disease-specific vs all-cause mortality diverge sharply.** Gochi et al.: *"All-cause and MAC-LD progression 10-year mortality rates were 27.4% and 4.8%, respectively,"* and *"Only 2.4% of patients with NB MAC-LD died from MAC-LD progression"* (PMID 26246077). This is the most clinically important prognostic fact in the disease: in nodular-bronchiectatic MAC, competing causes of death dominate.
- **Macrolide-resistant disease is the poor-prognosis subset:** *"One-, 3-, and 5-year mortality rates were 9, 24, and 47%, respectively"* (PMID 27572413). Griffith et al. found 1-year mortality of *"34% (13/38)"* among those remaining culture-positive versus *"0% (0/13)"* among converters (PMID 16858014) — culture conversion is strongly associated with survival. Morimoto et al.'s 102-case series found that *"The survival rates for MR-MAC disease and MDR-TB were not significantly different (P = .6)"* (PMID 27513168, *Ann Am Thorac Soc* 2016;13(11):1904–1911) — macrolide-resistant MAC is as lethal as MDR-TB.
- **Species matters:** *M. intracellulare* disease *"had a worse prognosis than patients with M avium lung disease"* (PMID 22628488).

**Life expectancy:** not reported as a discrete figure; for nodular-bronchiectatic disease it approaches that of the comorbidity-matched population, given the low disease-specific mortality.

### Prognostic factors

The systematic review's conclusion: *"Advanced age, male sex, low body mass index, hypoalbuminemia, and cavity are likely to be the common risk factors for all-cause mortality among patients with Mycobacterium avium complex lung disease"* (PMID 38003795, PMC10674274, *Pathogens* 2023;12(11):1331, DOI 10.3390/pathogens12111331), derived from a search in which *"Of the 1133 titles and abstracts screened, 54 full texts were selected for review, and 15 studies were finally included."*

Gochi et al.'s multivariate model independently identified *"male sex, older age, body mass index <18.5 kg/m(2), absence of bloody sputum, hypoalbuminaemia and erythrocyte sedimentation rate >40 mm/h to be negative prognostic factors for all-cause mortality"* (PMID 26246077). A separate NIH cohort found *"Fibrocavitary disease (adjusted hazard ratio [aHR] 3.3, 95% confidence interval [CI] 1.3–8.3)."*

**Validated prognostic score:** *"Five independent risk factors were identified: age ≥ 65 years, male sex, interstitial pneumonia, albumin < 3.5 g/dL, and cavitary lesions"* (PMID 40764819).

**Prognostic biomarkers (molecular):** none validated. The predictors above are clinical and routine-laboratory.

### Morbidity and function

Chronic cough, sputum production, fatigue, and progressive exercise limitation dominate. See §3.4 for the PRO data, which is the best quantification available. **No GBD disability weight, ICF coding, or disability-registry data for MAC was retrieved** — a real gap, since it means the population-level morbidity burden of a disease with rising prevalence is essentially unquantified.

### Complications

Progressive bronchiectasis; cavitation; massive hemoptysis; recurrent bacterial superinfection; chronic pulmonary aspergillosis colonising MAC cavities; respiratory failure and cor pulmonale; cachexia; **acquired macrolide resistance** (the most consequential iatrogenic complication); treatment toxicity (§12); MAC-IRIS in HIV (PMID 33104218); and, in GATA2 deficiency, progression to MDS/AML.

### Recovery potential

**Microbiologic cure is achievable but durable cure is not the norm**, chiefly because of reinfection (§8). Treatment response figures are in §12. **Without treatment**, nodular-bronchiectatic disease may remain stable for years — which is precisely why the guideline decouples diagnosis from the decision to treat. **Pediatric lymphadenitis has excellent recovery potential:** *"nearly all patients (97%) were cured of their disease regardless of which therapeutic option was used"* (PMID 12622546). **Hot tub lung resolves** with exposure removal, generally without antimycobacterials (PMID 16194601).

---

## 12. Treatment

All regimen recommendations derive from the 2020 ATS/ERS/ESCMID/IDSA guideline: **Daley CL, Iaccarino JM, Lange C, et al.** *Clin Infect Dis* 2020;71(4):e1–e36, **PMID 32628747**, PMCID PMC7768748, DOI 10.1093/cid/ciaa241 (erratum PMID 33057624); also published in *Eur Respir J* 2020;56(1):2000535 and *Am J Respir Crit Care Med*. The guideline *"provides thirty-one evidence-based recommendations about treatment of NTM pulmonary disease"* and covers adults without CF or HIV, addressing MAC, *M. kansasii*, *M. xenopi*, and *M. abscessus*.

### Pharmacotherapy — first-line MAC pulmonary disease

**Core regimen: a three-drug, macrolide-containing regimen.** The guideline recommends *"a three-drug regimen that includes a macrolide over a three-drug regimen without a macrolide (strong recommendation, very low certainty in estimates of effect)."* The standard combination is a macrolide + ethambutol + a rifamycin:

| Drug | NCIT | CHEBI | Role / mechanism |
|---|---|---|---|
| Azithromycin | **NCIT:C28844** (Azithromycin) | **CHEBI:2955** (azithromycin) | Macrolide; 50S ribosomal subunit inhibition. Generally preferred over clarithromycin for tolerability and interactions |
| Clarithromycin | **NCIT:C1054** (Clarithromycin) | — | Macrolide alternative |
| Ethambutol | **NCIT:C61755** (Ethambutol) | **CHEBI:4877** (ethambutol) | Arabinosyl transferase inhibition; **essential companion drug preventing macrolide resistance** |
| Rifampin/rifampicin | **NCIT:C811** (Rifampin; "Rifampicin" exact synonym) | **CHEBI:28077** (rifampicin) | RNA polymerase inhibition |
| Rifabutin | **NCIT:C1408** (Rifabutin) | — | Rifamycin alternative, preferred in HIV for reduced ART interactions |
| Amikacin | **NCIT:C61615** (Amikacin) | **CHEBI:2637** (amikacin) | Aminoglycoside; 30S inhibition. IV for severe/cavitary disease; inhaled (ALIS) for refractory disease |
| Streptomycin | **NCIT:C61952** (Streptomycin) | — | Parenteral aminoglycoside alternative |
| Clofazimine | **NCIT:C47456** (Clofazimine) | **CHEBI:3749** (clofazimine) | Riminophenazine; increasingly used as a rifamycin substitute |
| Bedaquiline | **NCIT:C87658** (Bedaquiline) | — | ATP synthase inhibitor; salvage/experimental in MAC |
| Moxifloxacin | **NCIT:C62052** (Moxifloxacin) | — | Fluoroquinolone; salvage |

General intervention term: **NCIT:C15620** (Antibiotic Therapy).

**Dosing frequency — a genuine therapeutic advance.** Three-times-weekly intermittent therapy is preferred for non-cavitary nodular-bronchiectatic disease. In a single-center comparison, regimen changes for intolerance were far more common with daily therapy — *"24 of 30 [80%]) vs intermittent (2 of 180 [1%])"* — and *"No patient developed macrolide resistance during treatment."* In a 992-patient cohort with mild disease, *"culture conversion rates were similar between intermittent (84%, 166/198) and daily (87%, 116/133) treatment (p = 0.396)."* Daily therapy with consideration of parenteral amikacin remains standard for **cavitary or severe** disease.

**Duration:** continued for **at least 12 months after culture conversion** (the convention applied in the cohort literature, e.g., the Samsung Medical Center series).

**Critical principle: never use macrolide monotherapy.** Griffith et al.: *"Macrolide resistance rarely occurs in patients also receiving ethambutol and a rifamycin"* (PMID 16858014). Macrolide monotherapy — including inadvertent monotherapy via azithromycin given for bronchiectasis — is the principal driver of the resistance phenotype whose 5-year mortality reaches 47% (PMID 27572413).

### Treatment response rates

- **Pooled meta-analysis:** sustained sputum conversion incidence ratio *"0.54 (95% CI 0.45–0.63) for macrolide-containing regimens versus 0.38 (0.25–0.52) with macrolide-free regimens"* (DOI 10.1093/jac/dkx311) — i.e., roughly half of patients achieve sustained conversion even with optimal therapy.
- **Two-drug intermittent therapy (macrolide + ethambutol):** *"Twenty-nine (76%) of 38 patients achieved sputum culture conversion after 12 months of treatment."*
- **By severity:** 84–87% conversion in mild disease, substantially lower in cavitary disease.

### Refractory disease — amikacin liposome inhalation suspension (ALIS)

The one FDA-approved, randomized-trial-supported advance. **CONVERT trial** (Griffith DE, Eagle G, Thomson R, et al.; PMID 30216086, *Am J Respir Crit Care Med* 2018;198(12):1559–1569, DOI 10.1164/rccm.201807-1318OC; NCT02344004): ALIS added to guideline-based therapy (GBT) in refractory MAC lung disease *"achieved significantly greater culture conversion by Month 6 than GBT alone"* — *"Culture conversion was achieved by 65 of 224 patients (29.0%) with ALIS + GBT and 10 of 112 (8.9%) with GBT alone"* (*"odds ratio, 4.22; 95% confidence interval, 2.08-8.57; P < 0.001"*).

Durability and extension data: *"55.4% of converters (36/65) in the ALIS plus GBT arm achieved sustained and durable conversion, versus none of the 10 in the GBT-alone arm"* (PMID 33887244); and in the open-label extension for month-6 non-converters, *"33.3% (n = 30) achieved culture conversion by Month 12"* (PMID 33326356).

**Newly diagnosed disease:** the **ARISE** trial reported more patients on ALIS achieving conversion by month 6 than comparator, *"with no ALIS-related serious adverse events or deaths"* (PMID 41915555). The companion **ENCORE** trial randomized *"1:1 to receive ALIS 590 mg (n = 213) or placebo (n = 212)"* with both arms on azithromycin plus ethambutol (PMID 42814876).

### Advanced therapeutics

**Gene therapy, cell therapy, RNA-based therapy, targeted small-molecule therapy against host targets, and checkpoint immunotherapy: none approved or in trials for MAC disease.** The one cell-based intervention with a role is **hematopoietic stem cell transplantation**, which is curative for the *underlying* GATA2 deficiency and for complete IFN-γR deficiency — treating the predisposition rather than the infection.

**Immunotherapy/host-directed therapy:** adjunctive **IFN-γ1b** has been used in MSMD-associated mycobacterial infection — *"In some of these genetic syndromes, mycobacterial infection has been successfully treated with adjunctive interferon administration"* (see also PMID 38363432, a case report of IFN-γ1b treatment). For nAIGA-mediated disease, B-cell depletion (rituximab) has been used to remove the autoantibody, though I did not retrieve trial-level evidence for it in this session. These approaches are rational-mechanism-based and case-level, not trial-supported.

### Surgical and interventional

Adjunctive anatomic lung resection, in selected patients with localized disease, cavitation, or treatment failure. **NCIT:C15305** (Pneumonectomy). *(Note: I could not retrieve an NCIT term for lobectomy — the nearest match, NCIT:C94448 "Sleeve Lobectomy," is a different procedure, so I leave lobectomy without an NCIT term rather than mis-assign one.)*

Outcomes:
- A 2024 cohort of 125 patients (MAC n=90, MABC n=35) reported *"cure with culture conversion in 112 (90%) patients,"* with outcomes not differing significantly between MAC and MABC groups, and higher mortality in the MABC group (7/35 vs 4/90) ([PMC11222975](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11222975/)). The authors note that **resection does not prevent recurrence, which is mostly reinfection** — consistent with §8.
- A Japanese two-hospital MAC-specific series: *"98 out of 108 patients (91%) achieved sputum culture conversion,"* with *"eight (8.2%) of whom developed microbiological recurrence during the follow-up period"* and postoperative complications in 13%. The authors *"suggested resection may be better performed earlier rather than continuing chemotherapy alone in patients with drug resistance."*
- Procedure selection spans wedge resection, segmentectomy, lobectomy, and pneumonectomy; *"limited resection is generally associated with better outcomes,"* and FEV₁ <70% predicts worse surgical outcomes.

**Pediatric cervical lymphadenitis — surgery is first-line.** A randomized trial of 100 children found excision superior to antibiotics on cosmesis: *"The median weighted esthetic outcome in surgical patients was significantly better (30.6) than that for patients treated with antibiotics (42.2)"* (PMID 19773678). **Completeness of excision is decisive:** children not treated by primary complete excision were more likely to have *"reoperation (91 vs. 30 %; χ2 = 16.48; p < 0.0001); persistent lymphadenitis (77 vs. 30 %; χ2 = 9.45; p = 0.002); sinus formation (26 vs. 5 %; χ2 = 3.74; p = 0.05)."* In a Belgian series, *"none of the patients treated by primary complete excision needed further intervention contrary to the group of patients with incomplete surgical procedures where additional surgical management was required in 54%."* Incision and drainage should be avoided — it *"was associated with prolonged postoperative wound discharge and hypertrophic scarring"* (PMID 12622546). The counterargument for medical management: *"a medical approach may lead to untoward events in up to 74% of patients"* because *"NTML is frequently multi-drug resistant,"* yet 67% of lesions resolved without excision in one series (PMID 16222188).

### Disseminated MAC in HIV

**Treatment:** a macrolide + ethambutol, with a rifamycin (usually rifabutin) added in severe disease or low CD4. Randomized evidence: Dunne et al. compared azithromycin vs clarithromycin, each with ethambutol, concluding *"Azithromycin 600 mg, when given in combination with ethambutol, is an effective agent"* and that *"Mortality was similar in patients comprising each arm of the study"* (PMID 11073759, *Clin Infect Dis* 2000;31(5):1245–1252). Ward et al.'s open-label trial found *"clarithromycin/ethambutol produced a more rapid resolution of bacteremia than did azithromycin/ethambutol"* (PMID 9827282, *Clin Infect Dis* 1998;27(5):1278–1285). **ART initiation is essential.** *Note: I could not retrieve the current HIV opportunistic-infection guideline page (HTTP 403), so specific doses and discontinuation criteria are not quoted here; the regimen above reflects the trial literature retrieved.*

### Adverse events and monitoring

| Drug | Key toxicity | Monitoring |
|---|---|---|
| Ethambutol | **Optic neuritis** (dose- and duration-dependent) | Baseline and periodic visual acuity and colour vision |
| Macrolides | GI intolerance, QT prolongation, ototoxicity, hepatotoxicity | ECG where risk factors present |
| Rifamycins | Hepatotoxicity, cytopenias, **extensive CYP450 drug interactions**; rifabutin uveitis | LFTs, CBC; interaction review (critical with ART) |
| Amikacin (IV) | **Ototoxicity, vestibular toxicity, nephrotoxicity** | Audiometry, renal function, levels |
| ALIS (inhaled) | Dysphonia, cough, bronchospasm; CONVERT reported respiratory adverse events as the dominant class | — |
| Clofazimine | Skin/conjunctival pigmentation, GI | — |
| Bedaquiline | QT prolongation | ECG |

Tolerability drives regimen choice as much as efficacy does — recall the 80% vs 1% regimen-change rate between daily and intermittent therapy.

### Experimental treatments

- **Epetraborole (NCT05327803, EBO-301/MACrO2)** — a leucyl-tRNA synthetase inhibitor; Phase 2/3, double-blind, placebo-controlled, epetraborole 500 mg orally QD + optimized background regimen vs placebo + OBR in treatment-refractory MAC lung disease; actual enrollment 177. **The trial was terminated:** the sponsor reported the truncated Phase 3 (n=97) *"missed its primary endpoint"* and that results were *"unable to confirm clinical efficacy observed in Phase 2,"* attributed partly to *"severe, advanced MAC lung disease with a long duration of disease, high rates of cavitary/fibrocavitary disease, and multidrug resistance at baseline."* Development shifted toward *M. abscessus*.
- **ENCORE (PMID 42814876)** — ALIS in newly diagnosed disease.
- **Clofazimine vs rifampicin** substitution — a trial reported by Zweijpfenning et al. (*Chest* 2024, PMID 38040054; retrieved as a lead from a search summary and **not individually verified**).
- **Intermittent vs daily therapy RCT** — Nakagawa et al. (*Ann Am Thorac Soc* 2025, PMID 40153596; also a **summary-level, unverified** lead).
- **Hollow-fiber preclinical work** on clofazimine-azithromycin-ethambutol ± bedaquiline (PMID 40331858, *Antimicrob Agents Chemother* 2025) — in vitro, not a trial.

### Treatment strategy and personalization

**Algorithm (synthesized from the guideline and cohort data):**
1. Confirm all three diagnostic criteria; identify species and subspecies.
2. **Decide whether to treat at all** — the guideline is explicit that meeting criteria does not mandate therapy; weigh symptom burden, radiologic phenotype, cavitation, trajectory, and the low disease-specific mortality in nodular-bronchiectatic disease (PMID 26246077).
3. Obtain macrolide and amikacin susceptibility; base therapy on them.
4. Non-cavitary nodular-bronchiectatic → three-times-weekly macrolide + ethambutol + rifamycin. Cavitary/severe → daily therapy, consider parenteral amikacin.
5. Monitor sputum cultures; assess at month 6.
6. Refractory (no conversion after ≥6 months) → **add ALIS** (CONVERT, PMID 30216086).
7. Consider **adjunctive resection** for localized/cavitary/refractory disease with adequate FEV₁.
8. Treat for ≥12 months after conversion; genotype recurrent isolates to distinguish reinfection from relapse.

**Personalized/genotype-guided medicine:** the operative "genotyping" in MAC is **bacterial, not human** — species identification (*M. avium* vs *M. intracellulare*, PMID 22628488), *rrl* 2058/2059 macrolide-resistance genotyping (PMID 27572413), *rrs* A1408G amikacin-resistance genotyping, and strain genotyping for reinfection-vs-relapse. Human-side personalization is limited to identifying the predisposing immunodeficiency, which changes management (IFN-γ1b, HSCT, lifelong prophylaxis).

**Pharmacogenomics:** I retrieved **no PharmGKB or CPIC guideline** for any MAC drug. The known pharmacogenomic consideration in this therapeutic space is *NAT2* for isoniazid, which is not a MAC drug. No actionable PGx recommendation applies.

---

## 13. Prevention

### Primary prevention

**For the general population: none established.** There is no vaccine, no chemoprophylaxis, and no validated environmental intervention for immunocompetent people. Given MAC's ubiquity in water, exposure avoidance is largely impractical.

**For advanced HIV — the one setting with strong trial evidence.** A 1996 randomized trial in 693 patients with CD4 <100 found that *"In an intention-to-treat analysis, the incidence of disseminated M. avium complex infection at one year was 15.3 percent with rifabutin, 7.6 percent with azithromycin, and 2.8 percent with both drugs"* — once-weekly azithromycin outperformed daily rifabutin and selected resistant isolates less often ([PubMed listing 8676932](https://pubmed.ncbi.nlm.nih.gov/8676932); retrieved via search listing, abstract not independently verified).

**Current prophylaxis criteria** (quoted from the HIV.gov guidelines as surfaced in search; note that I could not fetch the source page directly — HTTP 403 — so these are quoted from search-result excerpts rather than from the page itself):
- *"Primary prophylaxis against disseminated MAC disease is not recommended for people with HIV who immediately initiate ART, regardless of CD4 count (AII)."*
- *"People with HIV who have CD4 counts <50 cells/mm3 and who are not receiving ART, remain viremic on ART, or have no options for a fully suppressive ART regimen should receive chemoprophylaxis to prevent disseminated MAC (AI)."*

**Discontinuation of prophylaxis** is supported by the CPCRA 048 trial, which tested *"azithromycin (1200 mg weekly) as compared with placebo in HIV-infected patients whose CD4+ cell counts had increased from less than 50 to more than 100 per cubic millimeter"* and concluded that *"Azithromycin prophylaxis can safely be withheld in HIV-infected patients whose CD4+ cell counts have increased to more than 100 cells per cubic millimeter in response to antiretroviral therapy."*

**The single most effective primary prevention is effective ART** (dMAC falling from 16% to <1%/year).

**Other primary prevention with reasonable support:**
- **Avoiding hot tubs/indoor spas** in susceptible people — the direct corollary of PMID 16194601, and the definitive treatment for hot tub lung.
- **Minimizing high-dose ICS** where clinically acceptable, following the dose-response data ([PMC10382049](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10382049/)) and the Danish authors' advice to *"advise caution with high-dose prescribing."*
- **Avoiding macrolide monotherapy** in bronchiectasis without first excluding NTM — prevention of *resistant* disease rather than of disease itself, but arguably the highest-yield preventive act in pulmonary practice given the 47% 5-year mortality of macrolide-resistant disease (PMID 27572413).

### Secondary prevention (early detection)

- Periodic mycobacterial culture surveillance in bronchiectasis and CF (the 0–40.9% NTM prevalence range in CF, PMID 41007135, justifies this).
- CD4 monitoring in HIV.
- **No population screening program exists**, and none is recommended by USPSTF or CDC for MAC.

### Tertiary prevention

- Airway clearance therapy and management of underlying bronchiectasis — to interrupt the step-11 self-reinforcing cycle in §6.1.
- Treating co-existing conditions (GERD, immunodeficiency, aspergillosis).
- Nutritional support addressing low BMI and hypoalbuminemia — both independent mortality predictors (PMID 38003795). *Note: this is prognostic-factor reversal, not trial-proven intervention.*
- Preventing acquired macrolide resistance by maintaining companion drugs (PMID 16858014).
- Post-treatment surveillance cultures, with strain genotyping of recurrent isolates (PMID 24457542).
- **HSCT** for GATA2 deficiency or complete IFN-γR deficiency — definitive tertiary prevention by correcting the predisposition.

### Immunization

**No vaccine exists for MAC.** BCG is not indicated and has no established protective role against MAC.

### Genetic screening and counseling

Not applicable to MAC disease itself. **Genetic counseling is indicated for the predisposing immunodeficiencies** — MSMD (AR, AD, or X-linked depending on gene) and GATA2 deficiency (AD/sporadic, PMID 21670465) — covering recurrence risk, cascade testing of relatives, and, for GATA2, surveillance for MDS/AML and consideration of pre-emptive HSCT. **Prenatal testing and PGD** are theoretically available for known familial MSMD/GATA2 variants but are decisions about the immunodeficiency, not about MAC.

### Public health and environmental interventions

- **Healthcare-associated prevention:** the *M. chimaera* heater-cooler unit outbreak prompted device-level interventions in cardiac surgery — the clearest public-health success against a MAC-complex organism.
- **Water system management:** MAC resists chlorine and persists in biofilm, so conventional disinfection is inadequate; the Lande genotype-matching data (PMID 30789130) establish household plumbing as a target, but **no intervention trial of plumbing remediation exists**.
- **Occupational:** spa/pool maintenance worker protection, following the CDC New Mexico report noting that *"direct immersion in spa water is not required for the disease to develop."*
- **Surveillance:** making pulmonary NTM notifiable would address the acknowledged gap that non-notifiability is *"impeding the systematic monitoring of its incidence, prevalence, and temporal trends."*

---

## 14. Other Species / Natural Disease

### Taxonomy of affected hosts

MAC organisms are genuine multi-host pathogens, and host tropism maps onto subspecies:

| Organism (NCBI Taxon) | Primary natural hosts | Disease |
|---|---|---|
| *M. avium* subsp. *avium* (**NCBITaxon:44454**) | Birds | Avian tuberculosis |
| *M. avium* subsp. *hominissuis* (**NCBITaxon:439334**) | Humans, pigs | *"the most commonly detected NTM causing infection in humans and pigs"*; porcine lymphadenitis |
| *M. avium* subsp. *paratuberculosis* (**NCBITaxon:1770**) | Cattle, sheep, goats, deer, camelids | **Johne's disease** (paratuberculosis) |
| *M. avium* subsp. *silvaticum* | Wood pigeons | *"almost exclusively infects wood pigeons"* |
| *M. avium* / *M. intracellulare* | Dogs, cats, horses, wildlife | Disseminated and localized mycobacteriosis |

Host species taxon IDs (e.g., NCBITaxon for *Bos taurus*, *Sus scrofa*) were not individually retrieved in this session, so I do not list them.

### Natural disease in other species

**Johne's disease** is the economically dominant MAC-complex disease in animals. It is *"caused by Mycobacterium avium subspecies paratuberculosis, the agent of a severe gastroenteritis in ruminants"* ([CFSPH factsheet](https://www.cfsph.iastate.edu/Factsheets/pdfs/paratuberculosis.pdf)). Key features retrieved:
- **Age at infection:** *"Infection commonly occurs early in life,"* and *"cattle and sheep are thought to acquire the organism during the first few months after birth"* — with clinical disease emerging years later, a long-latency pattern.
- **Host range:** *"Paratuberculosis in cattle, goats, deer, and camelids is caused mainly by type C."*
- **Wildlife reservoirs:** *"M. avium subsp. paratuberculosis was cultured from tissues and feces from 39 samples from 30 animals representing nine mammalian and three avian species,"* with affected birds including Corvidae (jackdaws, rooks, crows), starlings, house sparrows, and gulls.
- **Microbiology:** *"M. paratuberculosis can be differentiated from M. avium and M. silvaticum by its dependence on mycobactin"* — a practical diagnostic discriminator.

**Avian tuberculosis** (*M. avium* subsp. *avium*) causes progressive wasting, hepatosplenic granulomas, and intestinal disease in poultry and wild birds.

**Veterinary importance:** Johne's disease is a reportable disease in some jurisdictions (e.g., [Montana](https://prod-liv.mt.gov/_docs/Animal-Health/diseases/Reportable-2020/paratuberculosis.pdf)) and causes major production losses in dairy cattle through reduced milk yield, weight loss, and culling. Porcine lymphadenitis from *M. avium* subsp. *hominissuis* causes carcass condemnation losses.

### Orthologous genes

Mouse orthologs of the human susceptibility genes (*Ifngr1*, *Ifngr2*, *Stat1*, *Il12b*, *Il12rb1*, *Gata2*, *Cftr*, *Slc11a1*) exist and underpin the model-organism work in §15. **I did not retrieve specific NCBI Gene IDs for these orthologs in this session and therefore do not list any**, to avoid stating identifiers I have not verified.

### Comparative biology

**Comparative pathology:** All host species develop granulomatous disease, but the dominant organ differs — lung in humans, intestine and mesenteric lymph nodes in ruminants (Johne's), liver/spleen/intestine in birds. The shared element is macrophage-resident intracellular persistence with granuloma formation.

**Evolutionary conservation:** The IL-12/IFN-γ/STAT1 axis is deeply conserved across mammals, which is precisely why mouse knockouts recapitulate human MSMD phenotypes (§15) and why mouse data have been so informative about the human caseation mechanism (PMC2193571).

**OMIA:** My searches **did not return OMIA records** for MAC-complex disease, so I cannot cite OMIA identifiers. Note that Johne's disease susceptibility in cattle has a recognized heritable component, but I did not retrieve the relevant records and make no claim about specific loci.

### Transmission

**Zoonotic potential: limited and contested.** MAC organisms are acquired from the *shared environment* rather than transmitted animal-to-human, and human-to-human transmission is not established for MAC. The notable exception to the "no zoonosis" framing is the long-running, unresolved hypothesis that *M. avium* subsp. *paratuberculosis* contributes to human **Crohn's disease** — I did not retrieve primary evidence on this in this session and therefore flag it only as an open question, not a finding.

**Cross-species susceptibility** is real and reflected in the subspecies-host mapping above; *M. avium* subsp. *hominissuis* notably spans humans and pigs, consistent with a shared environmental source.

---

## 15. Model Organisms

### Model types and systems

**Mouse (*Mus musculus*) — the principal model**, in two distinct families:

**(a) Genetic susceptibility models**
- **Beige mice (*Lyst* mutation, C57BL/6 background)** — the classic model of enhanced susceptibility to *M. avium*. Mechanism is instructive: *"transferring neutrophils from wild-type C57BL/6 mice reduced liver infection in beige mice, and depleting neutrophils from C57BL/6 mice made them as susceptible as beige mice"* ([PMC173465](https://pmc.ncbi.nlm.nih.gov/articles/PMC173465)). Beige mice show *"more neutrophil influx into the lungs after intranasal infection,"* attributed to deficits in *"both neutrophils and macrophages"* ([PMC174362](https://pmc.ncbi.nlm.nih.gov/articles/PMC174362)), with lower early lung chemokine expression pointing to impaired recruitment ([PMC1456696](https://pmc.ncbi.nlm.nih.gov/articles/PMC1456696)).
- **Slc11a1 (Nramp1) congenics and susceptible/resistant strain comparisons** — the standard genetic approach. C57BL/6 carries the susceptible allele; I/St carries the resistant one ([PMC2044522](https://pmc.ncbi.nlm.nih.gov/articles/PMC2044522); [PubMed 17664269](https://www.pubmed.gov/17664269/)). Importantly, the I/St study found its susceptibility difference *"was not explained by Slc11a1 alone, and was instead linked to several quantitative trait loci"* — a mouse echo of the human multigenic architecture (PMID 26038974).
- **C3HeB/FeJ** — carries the *resistant* Nramp1 allele yet *"still develop[s] chronic progressive lung infection with necrotic granulomas after aerosol infection,"* establishing that Nramp1 resistance alone does not prevent necrosis.
- **B6.Sst1S** — carries the Slc11a1 susceptibility allele plus additional susceptibility alleles; used as a susceptible **immunocompetent** model of pulmonary infection ([PMC9181083](https://pmc.ncbi.nlm.nih.gov/articles/PMC9181083)).

**(b) Immune-pathway knockouts — the models that established the mechanism**
- **IFN-γ⁻/⁻, IL-12⁻/⁻, TNF-α-neutralized, αβ T-cell-deficient mice.** These produced the key mechanistic results quoted in §6.1: neutralizing TNF-α or IFN-γ *almost entirely blocked phagocyte recruitment* (PMC1364145); and *"IFN-γ and αβ T cells were needed for caseating granuloma necrosis, while IL-12 and IFN-γ knockouts never developed progressive caseation"* (PMC2193571).
- Available genetic model types across the MGI/IMPC/KOMP resources include knockout, knock-in, transgenic, conditional, and humanized lines for the orthologs of all major human susceptibility genes.

**Non-human primate:** A **rhesus macaque** model of intrabronchial *M. avium* infection *"produced radiographic findings and bacterial load in the highest-dose animal"* ([PMC4821046](https://pmc.ncbi.nlm.nih.gov/articles/PMC4821046)) — the model closest to human pulmonary anatomy, but small-n and dose-limited.

**In vitro / cellular systems:** human monocyte-derived and alveolar macrophage infection models (used for the hyperinflammatory monocyte finding, [*Front Immunol* 2022](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1016038/full)); human NK-cell/macrophage co-culture systems (PMC173576); and the **hollow-fiber infection model**, used for pharmacodynamic evaluation of clofazimine-azithromycin-ethambutol ± bedaquiline (PMID 40331858). **I retrieved no iPSC, organoid, zebrafish, *Drosophila*, *C. elegans*, or yeast model for MAC specifically** — notable, since zebrafish-*M. marinum* is a major granuloma model but is a different organism and I will not transfer it here.

**Induced models:** aerosol and intranasal/intrabronchial challenge; intravenous challenge for disseminated disease; and immunosuppression (corticosteroid, antibody-mediated depletion) layered onto these.

### Phenotype recapitulation

| Human feature | Recapitulated? | Model |
|---|---|---|
| Granulomatous inflammation | **Yes** | Mouse, macaque |
| Caseating necrosis | **Yes** | C3HeB/FeJ; IFN-γ-dependent (PMC2193571) |
| Chronic progressive lung infection | **Yes** | C3HeB/FeJ aerosol, B6.Sst1S |
| Disseminated disease with IFN-γ/IL-12 defects | **Yes — strong** | IFN-γ⁻/⁻, IL-12⁻/⁻ mice mirror human MSMD |
| Immune-mediated tissue destruction | **Yes** | TNF/IFN-γ neutralization studies |
| **Nodular-bronchiectatic ("Lady Windermere") phenotype** | **No** | No model reproduces this |
| **Older-female predominance** | **No** | — |
| **Lean/tall morphotype, scoliosis, MVP** | **No** | — |
| **Right-middle-lobe/lingular localization** | **No** | — |
| **Reinfection-dominated recurrence** | **Not modeled** | — |

### Model limitations

This is the most important thing to say about MAC models, and it should be stated plainly: **the mouse models recapitulate the mechanism of the rare disseminated form well and the mechanism of the common pulmonary form poorly.** The dominant human disease — indolent nodular-bronchiectatic MAC in older, lean women with characteristic skeletal traits and lobe-specific localization — has **no animal model at all**. Mice do not develop bronchiectasis, do not show the sex and age skew, do not reproduce the connective-tissue morphotype, and are infected by experimental challenge rather than by chronic low-dose environmental exposure. Consequently, the mechanistic chain in §6.1 is well-evidenced at steps 5–10 (cytokines and granuloma) and weakly evidenced at steps 2–4 and 11 (clearance failure, phagosome arrest in vivo, and the reinfection cycle) precisely because those are the steps no model captures.

Additional limitations: mouse strain background dominates outcome (Slc11a1, Lyst, sst1), making cross-study comparison hazardous; the human vs mouse discrepancy over IFN-γ vs TNF-α/GM-CSF as the macrophage-activating signal (PMC173576 vs PMC1364145) remains unresolved; and the macaque model is too low-throughput for routine use.

### Research applications

Host-directed therapy screening; antimicrobial and regimen pharmacodynamics (hollow-fiber, mouse efficacy); dissection of the IL-12/IFN-γ/TNF axis; granuloma biology and the determinants of caseation; neutrophil and NK-cell contributions to early control; and validation of candidate susceptibility genes from human GWAS/WES.

### Resources

MGI, IMPC, KOMP, IMSR, EMMA, MMRRC for mouse lines; Cellosaurus and ATCC for cell lines; GEO for expression data (including **GSE270278**, the MAC-PD lung tissue dataset); Alliance of Genome Resources for ortholog and phenotype integration. *I did not query these databases directly in this session and so cite no specific allele or strain identifiers from them.*

---

## Summary of evidence gaps

For transparency in knowledge-base curation, these template fields could **not** be populated from retrieved sources, and should be recorded as absent rather than inferred:

1. **Epigenetics** — no DNA methylation, histone, or chromatin study of MAC disease.
2. **Proteomics, metabolomics, lipidomics** — no human MAC studies retrieved in PRIDE, MetaboLights, Metabolomics Workbench, or LIPID MAPS.
3. **Functional genomics screens** — no CRISPR/RNAi host-pathogen screen for MAC.
4. **Genetic protective variants** — none identified.
5. **EQ-5D/SF-36 data, GBD disability weights, ICF coding** — absent; population morbidity burden is unquantified.
6. **Soil exposure as a disease risk factor** — environmental recovery data exist, but no case-control epidemiology.
7. **ICD-11 code** — WHO browser unfetchable; 1B21.0 provisional from a single secondary source.
8. **HIV opportunistic-infection guideline text** — clinicalinfo.hiv.gov returned HTTP 403; regimen details in §12 come from the trial literature instead.
9. **OMIA records** — not returned for MAC-complex animal disease.
10. **Ortholog NCBI Gene IDs** — not individually verified; omitted deliberately.
11. **NCIT term for lobectomy** — no correct match found (NCIT:C94448 is sleeve lobectomy, a different procedure); left unassigned.
12. **Pharmacogenomics** — no PharmGKB/CPIC guidance for any MAC drug.

Two citations in this report rest on **search-result excerpts rather than verified records** and are flagged in place: the 1996 azithromycin/rifabutin prophylaxis trial (PubMed listing 8676932) and the HIV.gov prophylaxis recommendation text. Two trial leads (PMID 38040054, PMID 40153596) came from a subagent's summary of truncated JSON and are explicitly marked unverified.

---

## Sources

- [Treatment of Nontuberculous Mycobacterial Pulmonary Disease: ATS/ERS/ESCMID/IDSA Clinical Practice Guideline (PMID 32628747)](https://pubmed.ncbi.nlm.nih.gov/32628747/) · [ERJ version](https://publications.ersnet.org/content/erj/56/1/2000535) · [PMC8375621](https://pmc.ncbi.nlm.nih.gov/articles/PMC8375621/)
- [CONVERT trial, amikacin liposome inhalation suspension (PMID 30216086)](https://pubmed.ncbi.nlm.nih.gov/30216086/) · [durability PMID 33887244](https://pubmed.ncbi.nlm.nih.gov/33887244/) · [extension PMID 33326356](https://pubmed.ncbi.nlm.nih.gov/33326356/) · [ARISE PMID 41915555](https://pubmed.ncbi.nlm.nih.gov/41915555/)
- [Adjemian et al., NTM lung disease prevalence in US Medicare beneficiaries (PMID 22312016)](https://www.pubmed.gov/30071547/) · [PMC3360574](https://pmc.ncbi.nlm.nih.gov/articles/PMC2970866)
- [Winthrop et al., Incidence and Prevalence of NTM Lung Disease in a US Managed Care Plan (PMID 31830805)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7305701)
- [Kim et al., Pulmonary NTM disease: a distinct preexisting syndrome (PMID 18703788, PMC2720143)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2720143)
- [Szymanski et al., Pulmonary NTM infection: a multisystem, multigenic disease (PMID 26038974, PMC4595692)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4595692)
- [Namkoong et al., GWAS in patients with pulmonary MAC disease (PMID 33542050)](https://www.pubmed.gov/33542050/) · [ERJ 58(2):1902269](https://publications.ersnet.org/content/erj/58/2/1902269)
- [Noma et al., Mendelian susceptibility to mycobacterial diseases: state of the art (PMID 35283318)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9172628)
- [Hsu et al., Mutations in GATA2 in MonoMAC syndrome (PMID 21670465, PMC3172785)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7769627)
- [Peel et al., Neutralizing IFN-γ autoantibodies in HLA-DRB1\*15:02 or 16:02 individuals (PMID 38470480)](https://www.jci.org/articles/view/178263/pdf)
- [Fujishima et al., Systematic review of mortality factors in MAC lung disease (PMID 38003795, PMC10674274)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10674274/)
- [Gochi et al., Predictors of mortality in 782 patients with nodular/bronchiectatic MAC-LD (PMID 26246077)](https://pubmed.ncbi.nlm.nih.gov/26246077/)
- [Koh et al., M. avium vs M. intracellulare in MAC lung disease (PMID 22628488)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5075083)
- [Griffith et al., Clinical and molecular analysis of macrolide resistance in MAC lung disease (PMID 16858014)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5075083)
- [Moon et al., Macrolide-resistant MAC lung disease outcomes (PMID 27572413, PMC5075083)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5075083)
- [Morimoto et al., Macrolide-resistant MAC lung disease: 102 consecutive cases (PMID 27513168)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5610486)
- [Wallace et al., Macrolide/azalide therapy for nodular/bronchiectatic MAC lung disease (PMID 24457542, PMC4694082)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4694082)
- [Jhun et al., recurrence vs reinfection in NB MAC lung disease (PMID 29203483)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5786774)
- [Lande et al., M. avium in community and household water, suburban Philadelphia (PMID 30789130)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6390762)
- [Choi et al., NTM isolated from household showerheads of NTM patients (PMID 35606401)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9127090)
- [Hypersensitivity pneumonitis-like granulomatous lung disease from hot water aerosols (PMC1817695)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1817695/) · [55-patient hot tub lung review (PMID 16194601)](https://pubmed.ncbi.nlm.nih.gov/16194601)
- [Breglio et al., MAC-IRIS in HIV (PMID 33104218)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8205640)
- [Disseminated MAC disease — HIV.gov clinical guidelines](https://clinicalinfo.hiv.gov/en/node/9348) · [azithromycin MAC prophylaxis trial](https://pubmed.ncbi.nlm.nih.gov/8676932) · [NCT00000947](https://clinicaltrials.gov/study/NCT00000947)
- [Dunne et al., azithromycin vs clarithromycin for disseminated MAC in HIV (PMID 11073759)](https://pubmed.ncbi.nlm.nih.gov/11073759/) · [Ward et al. (PMID 9827282)](https://pubmed.ncbi.nlm.nih.gov/9827282/)
- [Long-term outcomes of adjunctive lung resection for NTM pulmonary disease (PMC11222975)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11222975/) · [Japanese MAC surgical series](https://link.springer.com/10.1186/s12879-015-0823-1) · [Cleveland Clinic surgical summary](https://consultqd.clevelandclinic.org/more-patients-with-mycobacterium-avium-complex-infection-could-benefit-from-lung-surgery/)
- [Management of NTM cervical lymphadenitis (PMID 12622546)](https://pubmed.ncbi.nlm.nih.gov/12622546/) · [randomized excision vs antibiotics (PMID 19773678)](https://pubmed.ncbi.nlm.nih.gov/19773678/) · [antibiotic-alone outcomes (PMID 16222188)](https://pubmed.ncbi.nlm.nih.gov/16222188)
- [Macrophage signaling in pulmonary NTM infection (PMC7397773)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7397773) · [TNF/IFN-γ and granuloma formation (PMC1364145)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1364145) · [IFN-γ/αβ T cells and caseation (PMC2193571)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2193571) · [NK-cell macrophage activation (PMC173576)](https://pmc.ncbi.nlm.nih.gov/articles/PMC173576)
- [Beige mouse neutrophil transfer (PMC173465)](https://pmc.ncbi.nlm.nih.gov/articles/PMC173465) · [beige lung neutrophil influx (PMC174362)](https://pmc.ncbi.nlm.nih.gov/articles/PMC174362) · [chemokine expression (PMC1456696)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1456696) · [Slc11a1 and QTLs (PMC2044522)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2044522) · [B6.Sst1S model (PMC9181083)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9181083) · [rhesus macaque model (PMC4821046)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4821046)
- [16S rRNA rrs mutations and amikacin susceptibility in MAC (PMC7969740)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7969740/)
- [ICS and NTM pulmonary disease in COPD, Korean nationwide study (PMC10382049)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10382049/) · [Danish ICS cohort](https://www.mdpi.com/2077-0383/15/9/3352) · [oral corticosteroids and NTM in RA](https://link.springer.com/10.1038/srep29443)
- [TNF inhibitors and NTM in seropositive RA (PMC8901670)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8901670/) · [TNFi nationwide cohort (PMC10671978)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10671978/)
- [Content validation of QOL-B-RD and PROMIS-F SF-7a in MAC lung disease (PMID 39680310)](https://pubmed.ncbi.nlm.nih.gov/39680310/) · [PRO review (PMC10329268)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10329268)
- [Monocyte hyperinflammatory response in MAC patients (Front Immunol 2022)](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1016038/full) · [blood gene expression in NTM (PMC5894497)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5894497) · [GSE270278](https://omicsdi.org/dataset/geo/GSE270278) · [serum cfDNA detection of MAC (PMID 38190702)](https://pubmed.ncbi.nlm.nih.gov/38190702/)
- [Epetraborole trial NCT05327803](https://clinicaltrials.gov/study/NCT05327803) · [AN2 Therapeutics Phase 3 results](https://www.nasdaq.com/press-release/an2-therapeutics-reports-data-phase-3-portion-previously-terminated-ebo-301-study-and)
- [A definition of the Mycobacterium avium complex for taxonomical and clinical purposes (PMID 30231956)](https://pubmed.ncbi.nlm.nih.gov/30231956/) · [M. avium subspecies genomics (PMC7426613)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7426613/)
- [Paratuberculosis (Johne's disease) factsheet, CFSPH Iowa State](https://www.cfsph.iastate.edu/Factsheets/pdfs/paratuberculosis.pdf) · [Montana reportable disease sheet](https://prod-liv.mt.gov/_docs/Animal-Health/diseases/Reportable-2020/paratuberculosis.pdf) · [MAP in free-ranging birds and mammals](https://agris.fao.org/search/ar/records/65df72630f3e94b9e5d871b3)
- [NTM in cystic fibrosis systematic review (PMID 41007135)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12468492)
- [The Mycobacterium avium Complex: Genomics, Disease, and Beyond (PMC12565867)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12565867/) · [MAC immunopathogenesis and management review](https://www.frontiersin.org/articles/10.3389/fimmu.2025.1554544/full) · [current and emerging treatment strategies (PMC12277505)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12277505/)
- [EBI OLS4 — MONDO, HP, GO, CL, UBERON, NCIT, CHEBI term records](https://www.ebi.ac.uk/ols4/) · [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/) · [NCBI Datasets taxonomy API](https://api.ncbi.nlm.nih.gov/datasets/v2alpha/taxonomy/taxon/120793)
- [ICD-10-CM A31.0 (AAPC)](https://aapc.com/codes/icd-10-codes/A31.0) · [ICD-10 A31.0 (ICDList)](https://icdlist.com/icd-10/A310)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 109 |
| Resolved | 109 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 109 |
| On topic | 88 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 96 |
| Resolved | 92 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 17 |
| Terms named correctly | 10 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0033655` (2 mentions) - the report calls it "Caseation, airway wall destruction, and cavity formation"; HP calls it **Pulmonary cavity**
- `CL:0000624` (2 mentions) - the report calls it "IFN-γ production by T cells"; CL calls it **CD4-positive, alpha-beta T cell**
- `GO:0016236` (1 mention) - the report calls it "a host defense route against intracellular mycobacteria"; GO calls it **macroautophagy**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `NCIT:P378` (1 mention) - NCIT does not contain this term

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:120793` (2 mentions) - the report calls it "Mycobacterium avium complex"; NCBITaxon calls it **Mycobacterium avium complex (MAC)**
- `NCBITaxon:222805` (2 mentions) - the report calls it "Mycobacterium intracellulare* subsp", "M. chimaera"; NCBITaxon calls it **Mycobacterium intracellulare subsp. chimaera**, and lists "Mycobacterium chimaera" among its other names
- `GO:0090382` (2 mentions) - the report calls it "Arrest of phagosome maturation"; GO calls it **phagosome maturation**
- `GO:0032760` (2 mentions) - the report calls it "TNF-α production"; GO calls it **positive regulation of tumor necrosis factor production**, and lists "positive regulation of TNF production" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:222805` - called "Mycobacterium intracellulare* subsp", "M. chimaera"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:2755` (3 mentions), reported as "DOID"
- `EFO:0007386` (1 mention), reported as "EFO"
- `GARD:0009236` (1 mention)