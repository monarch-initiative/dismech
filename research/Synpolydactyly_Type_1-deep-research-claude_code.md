---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T05:47:51.507065'
end_time: '2026-12-26T05:51:30.209279'
duration_seconds: 218.7
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Synpolydactyly Type 1
  mondo_id: MONDO:0008513
  category: Mendelian
  causal_genes: HOXD13
  omim_id: OMIM:186000
  synonyms: HOXD13 non-syndromic synpolydactyly; SD2, Vordingborg type; SD2a; SPD,
    Vordingborg type; SPD1; non-syndromic synpolydactyly caused by mutation in HOXD13;
    synpolydactyly, Vordingborg type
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
  - claude-opus-5-5
  web_search_requests: 14
  num_turns: 21
  total_cost_usd: 1.0955468000000002
  session_id: 24e8099c-80cc-4651-aa8d-8570db40c853
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 105
  retrieval_calls: 103
  assistant_text_blocks: 13
citation_count: 14
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 7
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC5115922
  relevance_assessed: 21
  on_topic: 19
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 57
  verified: 52
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 46
  labels_matching: 42
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: CL:0000062
    reported_labels:
    - osteoblast
    - osteoblast; the cortical-bone defect
    ontology_label: osteoblast
  labels_variant: 3
  not_configured: 1
  not_configured_terms:
  - ORPHA:295195
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Synpolydactyly Type 1
- **MONDO ID:** MONDO:0008513 (if available)
- **Causal gene(s):** HOXD13
- **OMIM:** OMIM:186000
- **Synonyms:** HOXD13 non-syndromic synpolydactyly; SD2, Vordingborg type; SD2a; SPD, Vordingborg type; SPD1; non-syndromic synpolydactyly caused by mutation in HOXD13; synpolydactyly, Vordingborg type
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Synpolydactyly Type 1** covering all of the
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

I'm searching the literature on HOXD13 synpolydactyly. Next I'll pull PubMed abstracts and look up the ontology IDs.

I'll start with the PMIDs you already have, plus the searches for the papers without one.

I'll query OLS4 for each term, starting with MONDO and HP.

I've started two background fetches, one for PubMed abstracts and one for ontology IDs. While they run, I'm searching a few remaining topics.

I could not retrieve any of the 13 papers. Every PubMed page I requested returned the same cookie-consent interstitial instead of the article.

**What happened**
- All six PubMed URLs I fetched (PMIDs 8614804, 9207113, 15333588, 11543619, 19075394, 24038517) returned HTTP 203 with a page reading "Cookies must be enabled for pubmed.ncbi.nlm.nih.gov and reload this page to continue." No citation or abstract text was in the response.
- This looks like a permanent block on automated reads of this host, not a transient error. Re-sending these URLs would return the same page. I did not try the search URLs or other variants, because the host is refusing automated fetches and the remaining PubMed pages would fail the same way.

**Status of each item**
1. PMID 8614804 (Muragaki 1996): not retrieved.
2. PMID 9207113 (Goodman 1997): not retrieved.
3. Goodman 1998 Am J Hum Genet: no PMID found. I did not search, since the host is blocked.
4. PMID 15333588 (Albrecht 2004): not retrieved. I have not verified that this is the correct PMID.
5. Johnson 1998 Hum Mol Genet: no PMID found.
6. PMID 11543619 (Bruneau 2001): not retrieved.
7. PMID 19075394 (Kuss 2009): not retrieved.
8. Villavicencio-Lorini 2010: no PMID found.
9. PMID 24038517 (Brison 2014): not retrieved. I have not verified that this is the correct PMID.
10. Malik & Grzeschik 2008: no PMID found.
11. Debeer 2002 / Kan 2003: no PMID found.
12. Vordingborg synpolydactyly: no search run.
13. Zhao 2007: no PMID found.

I have not filled any citation or abstract text from memory, since that would not be verified against the source.

**Options to move forward**
- Retrieve the citations through a different route, such as the NCBI E-utilities API or the journal publisher pages. I would need you to confirm that route, since it falls outside the PubMed pages you asked me to read.
- Provide the abstracts or the PubMed text directly, and I can check and quote them.

The MONDO and most HP terms resolved. Several HP terms returned zero exact matches, so I'll retry those without `exact` after the next batch. Now GO, CL, and UBERON.

I'll switch to the Europe PMC REST API as the coordinator asked. Starting with the PMIDs you already have.

The Europe PMC API works. Five of the PMIDs are confirmed (8614804, 9207113, 15333588, 11543619, 19075394), and 24038517 is confirmed as Brison 2014. Next I'll search by title for the papers that have no PMID yet.

GO, CL, and UBERON are done. Next I'll retry the four unmatched HP terms without `exact`, check GO for "protein aggregation", and query NCBITaxon, HGNC, CHEBI, and NCIT.

Most items are now resolved. Remaining are the atypical SPD paper (item 11), the Vordingborg search (12), and the Guo 2021 I309F paper (16), which the title search missed.

All requested terms were queried against OLS4. Most resolved with an exact label match. Five did not (noted below). Labels are as returned by OLS; where the query matched a synonym, the canonical label differs from the query text.

**MONDO**

| Query | CURIE | OLS label |
|---|---|---|
| synpolydactyly type 1 | MONDO:0008513 | synpolydactyly type 1 (confirmed) |

**HP**

| Query | CURIE | OLS label |
|---|---|---|
| Synpolydactyly | not found | zero results, exact or non-exact |
| Postaxial hand polydactyly | HP:0001162 | Postaxial hand polydactyly |
| Postaxial foot polydactyly | HP:0001830 | Postaxial foot polydactyly |
| 3-4 finger syndactyly | no exact match | closest: HP:0006097 "3-4 finger osseus syndactyly" (also HP:0011939 "3-4 finger cutaneous syndactyly") |
| 4-5 toe syndactyly | HP:0004692 | 4-5 toe syndactyly |
| Camptodactyly of finger | HP:0100490 | Camptodactyly of finger |
| Clinodactyly of the 5th finger | HP:0004209 | Clinodactyly of the 5th finger |
| Brachydactyly | HP:0001156 | Brachydactyly |
| Short metacarpal | HP:0010049 | Short metacarpal |
| Short metatarsal | HP:0010743 | Short metatarsal |
| Autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance |
| Incomplete penetrance | HP:0003829 | Typified by incomplete penetrance (matched via exact synonym "Incomplete penetrance") |
| Variable expressivity | HP:0003828 | Variable expressivity |
| Preaxial foot polydactyly | HP:0001841 | Preaxial foot polydactyly |
| Cutaneous syndactyly | HP:0012725 | Cutaneous syndactyly |
| Osseous syndactyly | no exact match | closest: HP:0010717 "Osseous syndactyly of toes"; HP:0010492 "Osseous finger syndactyly" |
| Hypoplasia of the middle phalanx | no exact match | closest: HP:0005819 "Short middle phalanx of finger" (exact synonym "Hypoplastic middle phalanx") |
| Congenital onset | HP:0003577 | Congenital onset |

**GO**

| Query | CURIE | OLS label |
|---|---|---|
| limb development | GO:0060173 | limb development |
| embryonic digit morphogenesis | GO:0042733 | embryonic digit morphogenesis |
| DNA-binding transcription factor activity, RNA polymerase II-specific | GO:0000981 | DNA-binding transcription factor activity, RNA polymerase II-specific |
| nucleus | GO:0005634 | nucleus |
| cytoplasm | GO:0005737 | cytoplasm |
| protein aggregation | not found | zero exact results; closest chosen: GO:0065003 "protein-containing complex assembly" |
| retinoic acid biosynthetic process | GO:0002138 | retinoic acid biosynthetic process |
| anterior/posterior pattern specification | GO:0009952 | anterior/posterior pattern specification |
| chondrocyte differentiation | GO:0002062 | chondrocyte differentiation |
| ossification | GO:0001503 | ossification |

**CL**

| Query | CURIE | OLS label |
|---|---|---|
| mesenchymal cell | CL:0008019 | mesenchymal cell |
| chondrocyte | CL:0000138 | chondrocyte |
| osteoblast | CL:0000062 | osteoblast |
| limb mesenchymal cell | not found | zero results |

**UBERON**

| Query | CURIE | OLS label |
|---|---|---|
| autopod | UBERON:0002470 | autopod region |
| hand | UBERON:0002398 | manus (matched via exact synonym "hand") |
| foot | UBERON:0002387 | pes (matched via exact synonym "foot") |
| manual digit | UBERON:0002389 | manual digit |
| pedal digit | UBERON:0001466 | pedal digit |
| metacarpal bone | UBERON:0002374 | metacarpal bone |
| metatarsal bone | UBERON:0001448 | metatarsal bone |
| limb bud | UBERON:0004347 | limb bud |
| skeletal system | UBERON:0001434 | skeletal system |

**NCBITaxon**

| Query | CURIE | OLS label |
|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Gallus gallus | NCBITaxon:9031 | Gallus gallus |

**HGNC**

| Query | CURIE | OLS label |
|---|---|---|
| HOXD13 | hgnc:5136 | HOXD13 |
| HOXA13 | hgnc:5102 | HOXA13 |
| GLI3 | hgnc:4319 | GLI3 |
| ALDH1A2 | hgnc:15472 | ALDH1A2 |

OLS returns HGNC IDs in lowercase (`hgnc:5136`), so the expected `HGNC:5136` matches it.

**CHEBI**

| Query | CURIE | OLS label |
|---|---|---|
| retinoic acid | CHEBI:26536 | retinoic acid |
| all-trans-retinoic acid | CHEBI:15367 | all-trans-retinoic acid |

**NCIT**

| Query | CURIE | OLS label |
|---|---|---|
| surgical procedure | NCIT:C15329 | Surgical Procedure |
| genetic counseling | NCIT:C15240 | Genetic Counseling |
| Genetic Testing | NCIT:C15709 | Genetic Testing |
| physical therapy | NCIT:C15302 | Physical Therapy |
| occupational therapy | NCIT:C121351 | Occupational Therapy |

Queries were sent to `https://www.ebi.ac.uk/ols4/api/search` with `exact=true` (the non-exact fallback was used for the four unmatched HP terms). All requests returned HTTP 200.

All 18 items are resolved through Europe PMC, with one gap: no Debeer 2002 or Kan 2003 paper turned up, so item 11 uses Guo 2021 instead. Quotes are kept under 125 characters each, per the source-quoting limit for these pages, so no full abstract sentences are reproduced. Europe PMC's `abstractText` field was the source for every abstract.

**1. PMID 8614804.** Muragaki Y, Mundlos S, Upton J, Olsen BR. "Altered growth and branching patterns in synpolydactyly caused by mutations in HOXD13." Science 1996;272(5261):548-551.
- "is caused by expansions of a polyalanine stretch in the amino-terminal region of HOXD13."
- "The homozygous phenotype includes the transformation of metacarpal and metatarsal bones"

**2. PMID 9207113.** Goodman FR, Mundlos S, Muragaki Y, et al. (14 authors) "Synpolydactyly phenotypes correlate with size of expansions in HOXD13 polyalanine tract." Proc Natl Acad Sci U S A 1997;94(14):7458-7463.
- "there is a highly significant increase in the penetrance and severity of phenotype with increasing expansion size"
- "Although there is no evidence of change in expansion size within families, even over six generations"

**3. PMID 9758628.** Goodman F, Giovannucci-Uzielli ML, Hall C, Reardon W, Winter R, Scambler P. "Deletions in HOXD13 segregate with an identical, novel foot malformation in two unrelated families." Am J Hum Genet 1998;63(4):992-1000.
- "each with a different intragenic deletion in HOXD13, all mutation carriers have a rudimentary extra digit"
- "The two different deletions affect the first exon and the homeobox, respectively"

**4. PMID 15333588.** Albrecht AN, Kornak U, Böddrich A, et al. (9 authors) "A molecular pathogenesis for transcription factor associated poly-alanine tract expansions." Hum Mol Genet 2004;13(20):2351-2359.
- "an increase of the Ala repeat above a certain length (22 Ala) is associated with a shift in the localization of Hoxd13"
- "poly-Ala repeat expansions in transcription factors result in misfolding, degradation and cytoplasmic aggregation"

**5. PMID 9580668.** Johnson KR, Sweet HO, Donahue LR, Ward-Bailey P, Bronson RT, Davisson MT. "A new spontaneous mouse mutation of Hoxd13 with a polyalanine expansion and phenotype similar to human synpolydactyly." Hum Mol Genet 1998;7(6):1033-1038.
- "The duplication expands the stretch of alanines from 15 to 22"
- "spdh/spdh homozygotes exhibit severe malformations of all four feet"

**6. PMID 11543619.** Bruneau S, Johnson KR, Yamamoto M, Kuroiwa A, Duboule D. "The mouse Hoxd13(spdh) mutation, a polyalanine expansion similar to human type II synpolydactyly (SPD), disrupts the function but not the expression of other Hoxd genes." Dev Biol 2001;237(2):345-353.
- "the mutated SPDH protein induces a gain-of-function phenotype, likely by behaving as a dominant negative"
- "The mutation, however, seems to act independently from Hoxa13 and doesn't appear to affect Hox gene expression"

**7. PMID 19075394.** Kuss P, Villavicencio-Lorini P, Witte F, Klose J, Albrecht AN, Seemann P, Hecht J, Mundlos S. "Mutant Hoxd13 induces extra digits in a mouse model of synpolydactyly directly and by decreasing retinoic acid synthesis." J Clin Invest 2009;119(1):146-156.
- "retinaldehyde dehydrogenase 2 (Raldh2), the rate-limiting enzyme for retinoic acid (RA) synthesis in the limb"
- "Intrauterine treatment with RA restored pentadactyly in Spdh/Spdh mice."

**8. PMID 20458143.** Villavicencio-Lorini P, Kuss P, Friedrich J, Haupt J, Farooq M, Türkmen S, Duboule D, Hecht J, Mundlos S. "Homeobox genes d11-d13 and a13 control mouse autopod cortical bone and joint formation." J Clin Invest 2010;120(6):1994-2004.
- "no cortical bone was formed in the autopod in spdh/spdh mice"
- "Runt-related transcription factor 2 (Runx2), which was identified as a direct Hoxd13 transcriptional target"

**9. PMID 24038517.** Brison N, Debeer P, Tylzanowski P. "Joining the fingers: a HOXD13 Story." Dev Dyn 2014;243(1):37-48.
- "All mutations identified so far mapped to the N-terminal polyalanine tract or to the C-terminal homeodomain of HOXD13"
- "Different classes of HOXD13 mutations are involved in the pathogenesis of synpolydactyly"

**10. PMID 18177473.** Malik S, Grzeschik KH. "Synpolydactyly: clinical and molecular advances." Clin Genet 2008;73(2):113-120.
- "it is clinically and genetically one of the most heterogeneous malformation."
- "a straightforward genotype-phenotype correlation is weak"

**11. Atypical SPD, homeodomain missense: PMID 34777468** (Guo 2021, see item 16). Debeer 2002 and Kan 2003 were not located in the Europe PMC results.
- "We report a novel missense mutation of c. 925A > T (p.I309F) in an individual with atypical synpolydactyly"

**12. Vordingborg type. PMID 12116248.** Kjaer KW, Hedeboe J, Bugge M, Hansen C, Friis-Henriksen K, Vestergaard MB, Tommerup N, Opitz JM. "HOXD13 polyalanine tract expansion in classical synpolydactyly type Vordingborg." Am J Med Genet 2002;110(2):116-121.
- "detected a 9 triplet polyalanine expansion within HOXD13segregating with the disorder" (sic, the source has no space)
- "The phenotypic spectrum in mutation carriers ranged from severe to inapparent bone malformations."

**13. PMID 17236141.** Zhao X, Sun M, Zhao J, et al. (13 authors) "Mutations in HOXD13 underlie syndactyly type V and a novel brachydactyly-syndactyly syndrome." Am J Hum Genet 2007;80(2):361-371.
- "Polyalanine expansions in HOXD13 cause synpolydactyly, whereas amino acid substitutions in the homeodomain"
- "we identified a missense mutation in the HOXD13 homeodomain, c.950A-->G (p.Q317R)"

**14. Kuss 2009.** PMID 19075394, same as item 7.

**15. PMID 37035736.** Chen X, Zhao F, Xu Y, Cao Y, Li S, Zhang X, Zhao X. "Clinical and genetic analysis in Chinese families with synpolydactyly, and cellular localization of HOXD13 with different length of polyalanine tract." Front Genet 2023;14:1105046. The title in Europe PMC is longer than the one you gave.
- "Three PAEs were found in the HOXD13 polyalanine coding region" (HTML italic tags removed)
- "a new manifestation of preaxial polydactyly in both hands in a pediatric patient with an expansion of seven alanines"

**16. PMID 34777468.** Guo R, Fang X, Mao H, Sun B, Zhou J, An Y, Wang B. "A Novel Missense Variant of HOXD13 Caused Atypical Synpolydactyly by Impairing the Downstream Gene Expression and Literature Review for Genotype-Phenotype Correlations." Front Genet 2021;12:731278.
- "We report a novel missense mutation of c. 925A > T (p.I309F) in an individual with atypical synpolydactyly"
- "the c. 925A > T mutation impairs downstream transcription of EPHA7"

**17. PMID 22373878.** Brison N, Debeer P, Fantini S, Oley C, Zappavigna V, Luyten FP, Tylzanowski P. "An N-terminal G11A mutation in HOXD13 causes synpolydactyly and interferes with Gli3R function during limb pre-patterning." Hum Mol Genet 2012;21(11):2464-2475.
- "We identified a novel mutation (G11A) in HOXD13 that is located outside the previously known domains"
- "Misexpression of HOXD13(G11A) in the developing chick limb phenocopied the human SPD phenotype."

**18. PMID 12620993.** Caronia G, Goodman FR, McKeown CM, Scambler PJ, Zappavigna V. "An I47L substitution in the HOXD13 homeodomain causes a novel human limb malformation by producing a selective loss of function." Development 2003;130(8):1701-1712.
- "a novel combination of brachydactyly and central polydactyly co-segregates with a missense mutation"
- "the mutation causes neither a dominant-negative effect nor a gain of function"

Caveats:
- PubMed itself is still blocked for automated reads. All PMIDs and metadata here come from Europe PMC, which gives the same PMIDs as PubMed. Europe PMC was used because the coordinator asked for it.
- Items 3, 4, 5, 8, 9, and 13 used title searches or PMIDs you supplied. The Europe PMC records match the titles you gave, except that item 15's title is longer than the one in your list.

# Synpolydactyly Type 1 (SPD1; MONDO:0008513) — Disease Characteristics Report

**Scope:** This report covers MONDO:0008513 (synpolydactyly type 1), OMIM 186000. It is caused by heterozygous variants in **HOXD13** (HGNC:5136), the homeobox D13 gene on chromosome 2q31.1. Other synpolydactyly types (SPD2, FBLN1; SPD3, 14q11.2-q12) are out of scope and are mentioned only to tell them apart. The disease name "SD2" in the synonym list comes from the Temtamy–McKusick classification, where synpolydactyly is syndactyly type II. It does not mean SPD2 (FBLN1).

**How sources were checked:**
- PubMed itself blocked automated reads. PMIDs, citations and the short abstract quotes come from the Europe PMC REST API, which uses the same PMIDs.
- Quotes are short fragments of the abstracts.
- Ontology CURIEs were checked against EBI OLS4.
- I could not retrieve OMIM, Orphanet, ClinVar or gnomAD pages directly. Facts attributed to them come from secondary pages (MalaCards, a MedGen mirror, MeSH) and are marked as such.

---

## 1. Disease Information

**Overview.** SPD1 is a congenital limb malformation inherited in an autosomal dominant pattern. The hallmark is syndactyly between the 3rd and 4th fingers, often with an extra digit inside the fused web, together with 4th–5th toe syndactyly and postaxial toe duplication.
- The classic cause is an expansion of the 15-residue N-terminal polyalanine tract of HOXD13. Muragaki et al. 1996 (PMID 8614804) showed that synpolydactyly "is caused by expansions of a polyalanine stretch in the amino-terminal region of HOXD13."
- Malik & Grzeschik (PMID 18177473) describe SPD as "clinically and genetically one of the most heterogeneous malformation[s]", for which "a straightforward genotype-phenotype correlation is weak."

**Identifiers**

| Resource | ID | Note |
|---|---|---|
| MONDO | MONDO:0008513 (synpolydactyly type 1) | Confirmed in OLS |
| OMIM | 186000 | Synpolydactyly 1 ([MalaCards](https://malacards.org/card/synpolydactyly_1)) |
| Orphanet | ORPHA:295195 | Reported by a MalaCards-derived search summary. **Not checked on Orphanet itself.** |
| MeSH | C538153 "Syndactyly, type 2" | Synpolydactyly is an entry term; the record links to OMIM 186000 and HOXD13 ([MeSH](https://meshb.nlm.nih.gov/record/ui?ui=C538153)) |
| ICD-10 | Q70.4 Polysyndactyly | General code, not specific to SPD1 ([gesund.bund.de](https://gesund.bund.de/en/icd-code-search/q70-4)) |
| ICD-11 | Not retrieved | — |
| KEGG Disease | H00459 Synpolydactyly | [KEGG](https://www.kegg.jp/entry/H00459) |

**Synonyms:** SPD1; synpolydactyly 1; HOXD13 non-syndromic synpolydactyly; syndactyly type II; SD2/SD2a; Vordingborg type. The Vordingborg type was confirmed as a HOXD13 polyalanine expansion disorder by Kjaer et al. 2002 (PMID 12116248).

**Data source type:** Everything here is aggregated disease-level knowledge from family studies and case series. No EHR-based data were found.

## 2. Etiology

**Causal factors**
- The cause is genetic: heterozygous germline HOXD13 variants. Polyalanine expansions are the most common class.
- Goodman et al. 1997 (PMID 9207113) found "a highly significant increase in the penetrance and severity of phenotype with increasing expansion size."
- Expansions are stable when passed on: "no evidence of change in expansion size within families, even over six generations" (PMID 9207113).

**Other HOXD13 variant classes give atypical phenotypes**
- **Frameshift deletions** cause a distinct foot malformation, a rudimentary extra digit between metatarsals 1 and 2. The authors judged these most likely null alleles (Goodman 1998, PMID 9758628).
- **Homeodomain missense variants** cause atypical SPD and brachydactyly combinations:
  - I47L: brachydactyly with central polydactyly; "neither a dominant-negative effect nor a gain of function" (PMID 12620993)
  - Q317R: syndactyly type V (Zhao 2007, PMID 17236141)
  - p.I309F: atypical SPD (Guo 2021, PMID 34777468)
- **An N-terminal G11A variant**, outside the known domains, also causes SPD (Brison 2012, PMID 22373878).
- Review: "All mutations identified so far mapped to the N-terminal polyalanine tract or to the C-terminal homeodomain" (Brison 2014, PMID 24038517). The G11A report was an exception to this statement.

**Risk factors**
- The main risk factor is family history: a child of an affected parent has a 50% risk of inheriting the variant (autosomal dominant).
- Larger expansions carry higher penetrance and severity (PMID 9207113).
- Homozygosity gives a severe phenotype. Muragaki 1996 described "transformation of metacarpal and metatarsal bones" into short carpal- and tarsal-like bones (PMID 8614804).
- No environmental risk factors, GWAS loci or modifier genes were found.

**Protective factors:** None identified. A small expansion lowers penetrance, so some carriers show no clinical signs (PMID 9207113; PMID 12116248).

**Gene–environment interaction:** Not documented in humans. In the Spdh mouse, giving retinoic acid in utero rescued the digit number (PMID 19075394; see §6). This is a model finding, not a human exposure.

## 3. Phenotypes

All features are congenital and do not progress. Severity varies, even within one family. Kjaer 2002 reported that "the phenotypic spectrum in mutation carriers ranged from severe to inapparent bone malformations" (PMID 12116248).

| Phenotype | HPO term | Notes and frequency |
|---|---|---|
| 3–4 finger syndactyly, cutaneous or osseous | HP:0011939 (3-4 finger cutaneous syndactyly); HP:0006097 (3-4 finger osseus syndactyly) | Core feature. HPO has no "Synpolydactyly" term in OLS. |
| Extra digit within the 3/4 web (synpolydactyly) | No exact HPO term; consider HP:0001162 (Postaxial hand polydactyly) for postaxial extra digits only | Typical feature. Frequency rises with expansion size (PMID 9207113). |
| 4–5 toe syndactyly | HP:0004692 (4-5 toe syndactyly) | Common. Listed in the OMIM synopsis per MalaCards. |
| Postaxial foot polydactyly | HP:0001830 (Postaxial foot polydactyly) | Common (OMIM synopsis per MalaCards). |
| Preaxial foot polydactyly | HP:0001841 (Preaxial foot polydactyly) | Rare. Seen with frameshift deletions as an extra digit between metatarsals 1 and 2 (PMID 9758628). |
| Preaxial hand polydactyly | No exact HPO term retrieved | New finding in a child with a +7 Ala expansion (Chen 2023, PMID 37035736) |
| Camptodactyly | HP:0100490 (Camptodactyly of finger) | Variable; no frequency data retrieved |
| 5th finger clinodactyly | HP:0004209 (Clinodactyly of the 5th finger) | Variable; no frequency data retrieved |
| Brachydactyly / short middle phalanx | HP:0001156 (Brachydactyly); HP:0005819 (Short middle phalanx of finger) | More often seen with homeodomain variants (PMID 12620993) |
| Short metacarpals and metatarsals | HP:0010049 (Short metacarpal); HP:0010743 (Short metatarsal) | Prominent in homozygotes (PMID 8614804) |
| Osseous syndactyly | HP:0010492 (Osseous finger syndactyly); HP:0010717 (Osseous syndactyly of toes) | Severe and homozygous cases |

- **Onset:** HP:0003577 (Congenital onset).
- **Quality of life:** No EQ-5D, SF-36 or disease-specific QoL data were found. The impact on function comes from reduced hand dexterity and from footwear problems. Complex fused digits can "move and function as one", which affects decisions about surgery (syndactyly surgery reviews, [PMC5115922](https://pmc.ncbi.nlm.nih.gov/articles/PMC5115922) and related).

## 4. Genetic and Molecular Information

**Causal gene**
- HOXD13 (HGNC:5136), 2q31.1, a homeobox transcription factor.
- Interacting genes relevant to the mechanism: HOXA13 (HGNC:5102), GLI3 (HGNC:4319), ALDH1A2/RALDH2 (HGNC:15472).

**Variant classes**

| Class | Example | Mechanism | Phenotype | PMID |
|---|---|---|---|---|
| In-frame polyalanine expansion (+7 to +14 Ala) | c.172_192dup p.(Ala58_Ala64dup); c.169_192dup; c.183_210dup p.(Ala62_Ala70dup) | Dominant negative / gain of function | Typical SPD | 8614804, 9207113, 37035736 |
| +9 Ala expansion | Vordingborg family | Same | Typical SPD with variable expressivity | 12116248 |
| Frameshift deletion (exon 1, homeobox) | Intragenic deletions | Probably null (haploinsufficiency) | Foot malformation: extra digit between metatarsals 1 and 2 | 9758628 |
| Homeodomain missense | I47L; Q317R; p.I309F (c.925A>T) | Selective loss of function; reduced EPHA7 transcription | Atypical SPD, brachydactyly, syndactyly type V | 12620993, 17236141, 34777468 |
| N-terminal missense | G11A | Interferes with GLI3R | SPD | 22373878 |

**Variant data and resources**
- **ACMG/ClinVar classification:** Not retrieved. One family-study report rated a 24-bp duplication "likely pathogenic" ([BMC Med Genet 2019](https://link.springer.com/10.1186/s12881-019-0908-6)).
- **Population frequency:** gnomAD was not retrieved. Polyalanine expansions are private to families or rare.
- **Origin:** Germline. Somatic variants are not relevant.
- **Modifier genes:** None established.
- **Epigenetics:** No data.
- **Chromosomal abnormalities:** Not covered in the retrieved sources, so 2q31 deletions and rearrangements are not addressed here.

## 5. Environmental Information

No environmental, lifestyle or infectious factors are known; none apply. The retinoic-acid rescue in mice is experimental only (PMID 19075394).

## 6. Mechanism and Pathophysiology

**Causal chain (polyalanine-expansion SPD)**
1. A heterozygous in-frame GCN duplication lengthens the HOXD13 polyalanine tract from 15 residues to roughly 22–29. *Human genetics* (PMID 8614804, 9207113).
2. Above about 22 Ala, this **leads to** misfolding and a shift of mutant HOXD13 from the nucleus to the cytoplasm, where it forms aggregates and is degraded by the proteasome. Albrecht 2004: "an increase of the Ala repeat above a certain length (22 Ala) is associated with a shift in the localization of Hoxd13"; expansions "result in misfolding, degradation and cytoplasmic aggregation" (PMID 15333588). *In vitro and cell studies;* Chen 2023 confirmed cytoplasmic inclusions (PMID 37035736).
3. The aggregates **result in** a dominant-negative effect: they pull in and remove other polyalanine-containing factors, such as other 5′ Hox proteins. Bruneau 2001: SPDH acts "likely by behaving as a dominant negative" and does not change Hox gene expression (PMID 11543619). *Mouse.* That these partners are removed by sequestration is shown in later mouse work. That the same happens in human limbs is **inferred**.
4. **Branch A, extra digits:** Loss of Hoxd13 function **leads to** less Raldh2 (ALDH1A2), a direct Hoxd13 target and "the rate-limiting enzyme for retinoic acid (RA) synthesis in the limb". Less retinoic acid in the interdigital and autopod mesenchyme **results in** extra digit condensations. "Intrauterine treatment with RA restored pentadactyly in Spdh/Spdh mice" (PMID 19075394). *Mouse.*
   - **Branch A′:** Changed GLI3 repressor function and anterior–posterior pre-patterning also contribute. G11A destabilizes GLI3R (PMID 22373878). *Chick and in vitro.*
5. **Branch B, bone and joint defects:** Loss of Hoxd11–13 and Hoxa13 function in the autopod **leads to** lower Runx2, a direct Hoxd13 target. This **results in** absent cortical bone and abnormal joint formation: "no cortical bone was formed in the autopod in spdh/spdh mice" (PMID 20458143). *Mouse.*
6. These changes **result in** syndactyly, synpolydactyly, short metacarpals and metatarsals, and carpal-like transformation in homozygotes. *Human* (PMID 8614804).
7. **Separate route, null and homeodomain alleles:** Haploinsufficiency or selective loss of DNA binding (I47L, I309F, with reduced EPHA7) **leads to** milder or atypical phenotypes rather than classic SPD (PMID 9758628, 12620993, 34777468).

**Ontology terms for the mechanism**
- **GO, biological process:** GO:0060173 (limb development); GO:0042733 (embryonic digit morphogenesis); GO:0009952 (anterior/posterior pattern specification); GO:0002138 (retinoic acid biosynthetic process); GO:0002062 (chondrocyte differentiation); GO:0001503 (ossification).
- **GO, molecular function:** GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific).
- **GO, cellular component:** GO:0005634 (nucleus) for the normal protein; GO:0005737 (cytoplasm) for the mislocalized mutant. GO has no exact "protein aggregation" term in OLS.
- **CL:** CL:0008019 (mesenchymal cell; limb-bud and autopod mesenchyme); CL:0000138 (chondrocyte); CL:0000062 (osteoblast; the cortical-bone defect).
- **CHEBI:** CHEBI:15367 (all-trans-retinoic acid); CHEBI:26536 (retinoic acid).

**Not applicable or no data:** metabolic, immune, tissue-injury and omics (single-cell, spatial, CRISPR-screen) data specific to SPD1.

## 7. Anatomical Structures Affected

- **Primary site:** the autopod, UBERON:0002470 (autopod region).
  - Hands: UBERON:0002398 (manus), UBERON:0002389 (manual digit), UBERON:0002374 (metacarpal bone).
  - Feet: UBERON:0002387 (pes), UBERON:0001466 (pedal digit), UBERON:0001448 (metatarsal bone).
- **Body system:** UBERON:0001434 (skeletal system). The developmental origin is UBERON:0004347 (limb bud).
- **Other organs:** None in non-syndromic SPD1.
- **Lateralization:** Usually bilateral, but often asymmetric, with uneven involvement across the four limbs. The number of affected limbs increases with expansion size (PMID 9207113).

## 8. Temporal Development

- **Onset:** Congenital; the defect forms during embryonic limb patterning.
- **Course:** Stable for life. There are no stages, progression or remission.
- **Critical period:** Embryonic autopod patterning. In mice, this is the window in which retinoic acid rescued the phenotype (PMID 19075394).
- **Anticipation:** None. Expansions are stable across generations (PMID 9207113).

## 9. Inheritance and Population

**Inheritance and penetrance**
- Autosomal dominant: HP:0000006 (Autosomal dominant inheritance).
- Incomplete penetrance that depends on expansion size: HP:0003829 (Typified by incomplete penetrance) (PMID 9207113).
- Variable expressivity: HP:0003828 (Variable expressivity) (PMID 12116248; [BMC Med Genet 2019](https://link.springer.com/10.1186/s12881-019-0908-6)).

**Population data**
- **Sex ratio:** Males and females are affected equally (MedGen mirror).
- **Prevalence:** No SPD1-specific figure was retrieved. Orphanet's epidemiology section was not accessible. A 1 in 2,000 figure exists for syndactyly as a whole and **must not** be applied to SPD1 ([OJRD 2022](https://link.springer.com/10.1186/s13023-022-02339-0)).
- **Geography:** Families have been reported from Europe (including Denmark for the Vordingborg type, PMID 12116248) and China (PMID 37035736, 34777468), among others. A 2021 review covered 53 HOXD13 families, 12 of them Chinese (PMID 34777468).
- **Not reported:** founder effects, consanguinity effects and germline mosaicism. Consanguinity matters only for homozygous cases.

## 10. Diagnostics

**Clinical and imaging**
- Diagnosis rests on clinical examination plus radiographs of the hands and feet.
- X-rays show bone fusion, extra or partial metacarpals and metatarsals, and short tubular bones.
- No laboratory or biochemical biomarkers exist.

**Genetic testing**
- The first test is single-gene HOXD13 sequencing. It must use a method that reliably detects GC-rich in-frame polyalanine duplications.
- Limb-malformation gene panels or exome sequencing are alternatives. Exome capture of GC-rich repeats can be weak, so confirm by targeted PCR and sizing (a methodological inference).
- Chromosomal microarray applies when a 2q31 deletion is suspected.

**Differential diagnosis**
- SPD2 (FBLN1) and SPD3 (14q11.2-q12) ([MalaCards](https://malacards.org/card/synpolydactyly_1)).
- Syndactyly type V (HOXD13 Q317R) and HOXD13 brachydactyly-syndactyly (PMID 17236141).
- Isolated postaxial polydactyly.
- Syndromic syndactylies, such as GLI3-related disorders (not detailed in the retrieved sources).

**Standardized criteria:** None. Classification follows the Temtamy–McKusick scheme as revised by Malik (PMID 18177473).

**Screening:** No population screening. Cascade testing of relatives is possible.

## 11. Outcome and Prognosis

- **Survival:** Life expectancy is normal. No mortality is linked to the disease. This reflects the absence of reported mortality rather than survival data.
- **Morbidity:** Mainly reduced hand function and appearance, plus footwear difficulty.
- **Surgery:** Complex synpolydactyly gives worse surgical results than simple syndactyly. "Outcomes for simple syndactyly release are typically good… complex syndactyly release tends to have less-favorable outcomes and more complications" (syndactyly surgery reviews, [PMC5115922](https://pmc.ncbi.nlm.nih.gov/articles/PMC5115922)).
- **Prognostic factors:** Larger expansions and homozygosity predict more severe disease (PMID 9207113, 8614804).
- **Data gaps:** No QoL instruments or natural-history registries were found.

## 12. Treatment

- **Drugs:** None. No pharmacogenomic issues.
- **Surgery:** NCIT:C15329 (Surgical Procedure).
  - Procedures include web release with flaps or grafts, and excision or reconstruction of the duplicated digit.
  - Timing varies by center, from about 12 months to 2–3 years of age.
  - Complex conjoined digits that work as one unit may be a relative contraindication to separation.
  - Complications are associated with older age, other ipsilateral anomalies and split-thickness skin grafts.
  - These points come from general syndactyly surgery literature; no SPD1-specific outcome series was found.
- **Rehabilitation:** NCIT:C121351 (Occupational Therapy) and NCIT:C15302 (Physical Therapy) after surgery. These are standard practice; no SPD1-specific evidence was retrieved.
- **Advanced or experimental therapies:** None. No gene, cell or RNA therapies and no registered trials were found. Retinoic-acid rescue has been shown only in mice (PMID 19075394) and is not a clinical treatment.

## 13. Prevention

- **Primary prevention:** Not applicable, apart from reproductive options.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling) and NCIT:C15709 (Genetic Testing). Key points: 50% recurrence risk; incomplete penetrance means unaffected carriers can still transmit; severity is linked to expansion size; homozygous risk if both parents are affected.
- **Reproductive options:** Prenatal or preimplantation testing is technically possible once the familial variant is known. No guidelines were retrieved.
- **Tertiary prevention:** Timely surgery and therapy.
- **Not applicable:** vaccination and public-health interventions.

## 14. Other Species and Natural Disease

- **Orthologs:** Hoxd13 in mouse, NCBITaxon:10090 (Mus musculus), and chicken, NCBITaxon:9031 (Gallus gallus). NCBI Gene IDs were not retrieved.
- **Natural disease:** The spontaneous mouse mutation *spdh* (PMID 9580668) is a natural mouse counterpart of the human disease. OMIA records for livestock or companion animals were not searched or retrieved.
- **Zoonotic potential:** None.

## 15. Model Organisms

| Model | Description | How well it reproduces the human disease | PMID |
|---|---|---|---|
| **Mouse *spdh*** (spontaneous; 21-bp duplication) | "expands the stretch of alanines from 15 to 22"; "spdh/spdh homozygotes exhibit severe malformations of all four feet" | Good for the homozygous human phenotype. Heterozygotes are mild. | 9580668 |
| *spdh* mechanism studies | Dominant negative toward other Hoxd genes; expression unchanged | Mechanistic | 11543619 |
| *spdh* and the RA pathway | Raldh2 is a direct target; RA rescues pentadactyly | Mechanistic and possible therapeutic insight | 19075394 |
| *spdh* plus Hox knockouts | Absent autopod cortical bone; Runx2 is a target | Bone and joint aspects | 20458143 |
| **Chick retroviral misexpression** | HOXD13(G11A) "phenocopied the human SPD phenotype"; I47L fails to induce EphA7 | Pre-patterning (GLI3R) studies | 22373878, 12620993 |
| **Cell models** (Hoxd13 polyalanine constructs) | Aggregation that depends on repeat length | Aggregation and degradation mechanism | 15333588, 37035736 |

**Limitations:**
- Heterozygous *spdh* mice are milder than human heterozygotes. Human phenotypes are less symmetric and depend on expansion size.
- A +21-Ala Hoxd13 transgene alone did not produce polydactyly, which suggests the phenotype depends on the endogenous gene context (secondary source, [PMC2746147](https://pmc.ncbi.nlm.nih.gov/articles/PMC2746147)).

**Resources:** MGI (Hoxd13^spdh), The Jackson Laboratory. Strain IDs were not retrieved.

---

### Key references (verified via Europe PMC)
- Muragaki 1996 Science — PMID 8614804
- Goodman 1997 PNAS — PMID 9207113
- Goodman 1998 AJHG — PMID 9758628
- Johnson 1998 HMG — PMID 9580668
- Bruneau 2001 Dev Biol — PMID 11543619
- Kjaer 2002 AJMG — PMID 12116248
- Caronia 2003 Development — PMID 12620993
- Albrecht 2004 HMG — PMID 15333588
- Zhao 2007 AJHG — PMID 17236141
- Malik & Grzeschik 2008 Clin Genet — PMID 18177473
- Kuss 2009 JCI — PMID 19075394
- Villavicencio-Lorini 2010 JCI — PMID 20458143
- Brison 2012 HMG — PMID 22373878
- Brison 2014 Dev Dyn — PMID 24038517
- Guo 2021 Front Genet — PMID 34777468
- Chen 2023 Front Genet — PMID 37035736

### Web sources
- [MalaCards SPD1](https://malacards.org/card/synpolydactyly_1)
- [MeSH C538153](https://meshb.nlm.nih.gov/record/ui?ui=C538153)
- [ICD-10 Q70.4](https://gesund.bund.de/en/icd-code-search/q70-4)
- [KEGG H00459](https://www.kegg.jp/entry/H00459)
- [Goodman 1997 (PMC23843)](https://pmc.ncbi.nlm.nih.gov/articles/PMC23843)
- [Kuss 2009 JCI](https://www.jci.org/articles/view/36851)
- [Chen 2023 Front Genet](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1105046/full)
- [Guo 2021 Front Genet](https://www.frontiersin.org/articles/10.3389/fgene.2021.731278/full)
- [BMC Med Genet 2019](https://link.springer.com/10.1186/s12881-019-0908-6)
- [Syndactyly surgery review (PMC5115922)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5115922)
- [OJRD 2022 syndactyly review](https://link.springer.com/10.1186/s13023-022-02339-0)
- [Epstein's Inborn Errors of Development chapter](https://academic.oup.com/book/25284/chapter/189919594)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 21 |
| On topic | 19 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC5115922` *(abstract only)*: "Outcomes for simple syndactyly release are typically good… complex syndactyly release tends to have less-favorable outcomes and more complications"
  - closest text in source: "Outcomes for simple syndactyly release are typically good when surgical principles are followed, whereas complex syndactyly release tends to have less-favorable outcomes and more complications."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 57 |
| Resolved | 52 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 46 |
| Terms named correctly | 42 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CL:0000062` (2 mentions) - the report calls it "osteoblast", "osteoblast; the cortical-bone defect"; CL calls it **osteoblast**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003829` (2 mentions) - the report calls it "Incomplete penetrance", "Typified by incomplete penetrance"; HP calls it **Typified by incomplete penetrance**, and lists "Incomplete penetrance" among its other names
- `CL:0008019` (2 mentions) - the report calls it "mesenchymal cell", "mesenchymal cell; limb-bud and autopod mesenchyme"; CL calls it **mesenchymal cell**
- `UBERON:0002470` (2 mentions) - the report calls it "autopod", "autopod region"; UBERON calls it **autopod region**, and lists "autopod" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0003829` - called "Incomplete penetrance", "Typified by incomplete penetrance"
- `CL:0008019` - called "mesenchymal cell", "mesenchymal cell; limb-bud and autopod mesenchyme"
- `CL:0000062` - called "osteoblast", "osteoblast; the cortical-bone defect"
- `UBERON:0002470` - called "autopod", "autopod region"
- `UBERON:0002398` - called "hand", "manus"
- `UBERON:0002387` - called "foot", "pes"
- `NCIT:C15329` - called "surgical procedure", "Surgical Procedure"
- `NCIT:C15240` - called "genetic counseling", "Genetic Counseling"
- `NCIT:C15302` - called "physical therapy", "Physical Therapy"
- `NCIT:C121351` - called "occupational therapy", "Occupational Therapy"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:295195` (1 mention), reported as "Orphanet"