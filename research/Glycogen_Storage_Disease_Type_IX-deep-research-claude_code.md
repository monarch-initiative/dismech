---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T14:26:57.495446'
end_time: '2026-12-10T14:33:40.653638'
duration_seconds: 403.16
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Glycogen Storage Disease Type IX
  mondo_id: MONDO:0700291
  category: Mendelian
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: GSD IX; GSD type 9; GSD type IX; GSD9; GSDIX; glycogen storage disease
    9; glycogen storage disease type 9; glycogenosis due to phosphorylase kinase deficiency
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
  web_search_requests: 4
  num_turns: 17
  total_cost_usd: 1.2705463750000001
  session_id: 025cc4fb-6740-4a7c-8265-090a9215c640
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 123
  retrieval_calls: 121
  assistant_text_blocks: 2
citation_count: 44
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 3
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:42182040
  relevance_assessed: 42
  on_topic: 21
  off_topic: 1
  off_topic_references:
  - PMID:2602386
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 56
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 51
  labels_matching: 50
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0700291
    reported_labels:
    - if available
    - glycogen storage disease IX
    ontology_label: glycogen storage disease IX
  not_configured: 3
  not_configured_terms:
  - Orphanet:370
  - ORPHA:370
  - Orphanet:79240
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Glycogen Storage Disease Type IX
- **MONDO ID:** MONDO:0700291 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** GSD IX; GSD type 9; GSD type IX; GSD9; GSDIX; glycogen storage disease 9; glycogen storage disease type 9; glycogenosis due to phosphorylase kinase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Glycogen Storage Disease Type IX** covering all of the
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

I'm pulling abstracts and PMIDs from Europe PMC, because NCBI and PubMed are blocking automated fetches.

# Glycogen Storage Disease Type IX (MONDO:0700291): research report

**Scope.** This report covers MONDO:0700291 (glycogen storage disease IX). It is a group of disorders caused by phosphorylase kinase (PhK) deficiency. The causal genes, the template's "Causal gene(s)" field being empty, are **PHKA2** (hgnc:8926), **PHKB** (hgnc:8927), **PHKG2** (hgnc:8931) and **PHKA1** (hgnc:8925):

- **PHKA2** is X-linked and causes liver PhK deficiency. It is the most common form (GSD IXa1/IXa2).
- **PHKB** is autosomal recessive and causes liver and muscle PhK deficiency (GSD IXb).
- **PHKG2** is autosomal recessive and causes liver PhK deficiency (GSD IXc).
- **PHKA1** is X-linked and causes muscle PhK deficiency (GSD IXd).

**How the sources were retrieved.** NCBI pages (PubMed, PMC, GeneReviews), Orphanet, OMIA, MGI, ClinicalTrials.gov, ClinVar and gnomAD all returned bot checks or refused the connection. Bibliographic records were therefore taken from the Europe PMC REST API and ontology IDs from EBI OLS4. Europe PMC allowed only short verbatim quotes (125 characters or fewer). Abstract content is otherwise paraphrased, and quotation marks are kept only for text that was retrieved verbatim. Where a section could not be sourced, it says so.

---

## 1. Disease information

**Overview.** MONDO defines GSD IX, citing Orphanet:370, as a group of inborn errors of glycogen metabolism. The group comprises GSD due to liver PhK deficiency, GSD due to muscle PhK deficiency, and GSD due to liver and muscle PhK deficiency ([OLS MONDO:0700291](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0700291)).

The ACMG clinical practice resource covers GSD VI and IX together because they are often clinically indistinguishable. It describes hepatomegaly with elevated transaminases, ketotic hypoglycemia, hyperlipidemia and poor growth ([PMID 30659246](https://pubmed.ncbi.nlm.nih.gov/30659246/); Kishnani et al., *Genet Med* 2019).

**Identifiers** (all from MONDO cross-references):

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0700291 (glycogen storage disease IX) |
| Orphanet | ORPHA:370 |
| MeSH | C580130 |
| UMLS | C0268147 |
| NCIT | NCIT:C122662 (Glycogen Storage Disease Type IX) |
| DOID | 0050594 |
| GARD | 0027381 |
| MedGen | 468559 |
| SNOMED CT | 235908005 |
| OMIM | None at the group level; see the subtypes below |
| ICD-10 / ICD-11 | No cross-reference in MONDO. Not verified independently because Orphanet was blocked. |

**MONDO child terms (subtypes)**

| MONDO | Label | Gene | OMIM |
|---|---|---|---|
| MONDO:0010598 | glycogen storage disease IXa1 | PHKA2 | 306000 |
| MONDO:0100439 | glycogen storage disease IXa2 | PHKA2 (normal erythrocyte PhK activity) | 306000 |
| MONDO:0009868 | glycogen storage disease IXb | PHKB | 261750 (also Orphanet:79240) |
| MONDO:0013091 | glycogen storage disease IXc | PHKG2 | 613027 |

MONDO has no child term for muscle-only PHKA1 disease (GSD IXd), although the parent definition includes it.

**Synonyms (MONDO):**
- GSD IX; GSD type 9; GSD type IX; GSD9; GSDIX
- glycogen storage disease 9; glycogen storage disease type 9; glycogen storage disease type IX
- glycogenosis due to phosphorylase kinase deficiency; glycogenosis type 9; glycogenosis type IX
- phosphorylase kinase deficiency
- Literature names: X-linked liver glycogenosis (XLG), XLG2 ([PMID 9600238](https://pubmed.ncbi.nlm.nih.gov/9600238/))

**Data source type.** This summary draws on aggregated disease-level resources (MONDO, ACMG) and on case series, cohorts and systematic reviews built from individual patient data.

## 2. Etiology

**Causal factors.** GSD IX is a monogenic loss of PhK activity caused by germline pathogenic variants in the PhK subunit genes:

- **PHKA2 (α2, liver):** a broad phenotypic spectrum ([PMID 17689125](https://pubmed.ncbi.nlm.nih.gov/17689125/)).
- **PHKB (β):** a mild phenotype in the Beauchamp series ([PMID 17689125](https://pubmed.ncbi.nlm.nih.gov/17689125/)).
- **PHKG2 (γ2, liver):** a severe phenotype, associated with cirrhosis ([PMID 9384616](https://pubmed.ncbi.nlm.nih.gov/9384616/), [PMID 17689125](https://pubmed.ncbi.nlm.nih.gov/17689125/)).
- **PHKA1 (α1, muscle):** myopathy ([PMID 15637709](https://pubmed.ncbi.nlm.nih.gov/15637709/)).

Beauchamp et al. found 7 novel PHKA2, 2 PHKG2 and 2 PHKB mutations in 15 patients from 12 families. They linked PHKG2 with severe disease, PHKB with mild disease, and PHKA2 with a broad spectrum. Molecular analysis was diagnostic where enzymology was uninformative ([PMID 17689125](https://pubmed.ncbi.nlm.nih.gov/17689125/)).

**Genetic risk factors**
- Male sex for the X-linked PHKA2 and PHKA1 forms.
- Biallelic variants for PHKB and PHKG2.
- Heterozygous PHKA2 females can be symptomatic: "Overall, 17/31 (55%) reported clinical symptoms, most commonly exercise intolerance and hypoglycemia" ([PMID 43111185](https://pubmed.ncbi.nlm.nih.gov/43111185/)).

**Environmental risk factors.** None are causal. Fasting and intercurrent illness precipitate hypoglycemia and ketosis, a clinical inference consistent with the dietary-management literature ([PMID 30659246](https://pubmed.ncbi.nlm.nih.gov/30659246/)).

**Protective factors.** No protective genetic variants were identified. Dietary therapy is the main mitigating factor:
- Uncooked cornstarch and protein supplementation improved growth, hepatomegaly and radiographic fibrosis ([PMID 23578772](https://pubmed.ncbi.nlm.nih.gov/23578772/)).
- Nutritional intervention was associated with better height SDS and fewer fasting hypoglycemia episodes ([PMID 41732189](https://pubmed.ncbi.nlm.nih.gov/41732189/)).

**Gene–environment interaction.** Fasting duration interacts with the genotype-determined inability to mobilize hepatic glycogen. No CTD or GxE data were retrieved.

## 3. Phenotypes

**Sources for the frequencies in the table:**
- [PMID 40428406](https://pubmed.ncbi.nlm.nih.gov/40428406/): Candela 2025 systematic review, n=400 (274 IXa, 72 IXc, 39 IXb, 15 IXd).
- [PMID 42493860](https://pubmed.ncbi.nlm.nih.gov/42493860/): UK cohort, n=89.
- [PMID 41732189](https://pubmed.ncbi.nlm.nih.gov/41732189/): European cohort, n=52.

| Phenotype | HPO | Frequency | Onset / course |
|---|---|---|---|
| Hepatomegaly | HP:0002240 (Hepatomegaly) | 82% in the UK cohort; 82% in the European cohort; 91.7% in IXc | Infancy or childhood; usually improves with age |
| Elevated transaminases | HP:0002910 (Elevated circulating hepatic transaminase concentration) | 81% (European); frequent in IXa, IXb and IXc, uncommon in IXd | Childhood |
| Ketotic hypoglycemia | HP:0012734 (Ketotic hypoglycemia); HP:0001943 (Hypoglycemia) | 46% (UK); 46% (European); 52.7% in IXc; not reported in IXd | Fasting-related and episodic; severe episodes uncommon ([PMID 41732189](https://pubmed.ncbi.nlm.nih.gov/41732189/)) |
| Hypertriglyceridemia | HP:0002155 (Hypertriglyceridemia) | 71% (European) | Childhood |
| Hypercholesterolemia | HP:0003124 (Hypercholesterolemia) | Hyperlipidemia reported ([PMID 30659246](https://pubmed.ncbi.nlm.nih.gov/30659246/)); no specific frequency retrieved | — |
| Short stature / growth delay | HP:0004322 (Short stature) | 30% (European); 43.8% in IXa; mean height Z-score −1.21 at presentation (UK) | Childhood; catch-up growth in 14% of treated patients ([PMID 42194174](https://pubmed.ncbi.nlm.nih.gov/42194174/)) |
| Hepatic fibrosis | HP:0001395 (Hepatic fibrosis) | Steatosis, fibrosis and/or chronic hepatitis on 52% of biopsies (European); in 4 of 5 PHKG2 children ([PMID 24389071](https://pubmed.ncbi.nlm.nih.gov/24389071/)) | Can be progressive |
| Cirrhosis | HP:0001394 (Cirrhosis) | Characteristic of PHKG2 disease ([PMID 9384616](https://pubmed.ncbi.nlm.nih.gov/9384616/), [PMID 10905889](https://pubmed.ncbi.nlm.nih.gov/10905889/), [PMID 24326380](https://pubmed.ncbi.nlm.nih.gov/24326380/)); rare in PHKA2 ([PMID 21857251](https://pubmed.ncbi.nlm.nih.gov/21857251/)) and PHKB ([PMID 33858366](https://pubmed.ncbi.nlm.nih.gov/33858366/)) | Can appear in infancy in IXc |
| Hepatic steatosis | (no HPO ID retrieved) | 71% of biopsied patients (UK); common in female carriers on ultrasound (12/26 abnormal) ([PMID 43111185](https://pubmed.ncbi.nlm.nih.gov/43111185/)) | — |
| Increased hepatic glycogen | HP:0006568 (Increased hepatic glycogen content) | Characteristic biopsy finding ([PMID 38034453](https://pubmed.ncbi.nlm.nih.gov/38034453/)) | — |
| Hepatocellular adenoma | HP:0012028 (Hepatocellular adenoma) | Rare: 1/52 (European); 1 of 5 in a PHKG2 series, which resolved ([PMID 24389071](https://pubmed.ncbi.nlm.nih.gov/24389071/)); 0/89 (UK) | Adolescence |
| Hepatocellular carcinoma | HP:0001402 (Hepatocellular carcinoma) | None in the UK cohort (n=89) | — |
| Exercise intolerance | HP:0003546 (Exercise intolerance) | Prominent in IXd; most common symptom in female PHKA2 carriers | — |
| Myalgia / muscle weakness | HP:0003326 (Myalgia); HP:0001324 (Muscle weakness) | IXd; distal myopathy can start at age 71 ([PMID 35710611](https://pubmed.ncbi.nlm.nih.gov/35710611/)) | Adult onset, slowly progressive |
| Elevated CK | HP:0003236 (Elevated circulating creatine kinase activity) | All IXd patients (mean 1011 U/L) ([PMID 40428406](https://pubmed.ncbi.nlm.nih.gov/40428406/)) | — |
| Cognitive impairment / neurological involvement | (no HPO ID retrieved) | Infrequent; reported with PHKA1 ([PMID 33799212](https://pubmed.ncbi.nlm.nih.gov/33799212/)) and PHKA2 G1207W ([PMID 9600238](https://pubmed.ncbi.nlm.nih.gov/9600238/)) | — |
| Renal tubular acidosis | (no HPO ID retrieved) | Rare; PHKA2 P399S ([PMID 9600238](https://pubmed.ncbi.nlm.nih.gov/9600238/)) | — |
| Osteopenia / osteoporosis | HP:0000938 (Osteopenia) | Listed as a complication ([PMID 42194174](https://pubmed.ncbi.nlm.nih.gov/42194174/)) | — |

Other HPO terms that were looked up and may be relevant, without retrieved frequencies:
- HP:0002194 (Delayed gross motor development)
- HP:0001252 (Hypotonia)
- HP:0002919 (Ketonuria)
- HP:0012378 (Fatigue)
- HP:0001538 (Protuberant abdomen)
- HP:0003710 (Exercise-induced muscle cramps)

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life studies were found. Tsilianidis et al. report improved energy and well-being with therapy ([PMID 23578772](https://pubmed.ncbi.nlm.nih.gov/23578772/)).

## 4. Genetic and molecular information

**Causal genes**

| Gene | HGNC | Subunit | Inheritance | Disease (MONDO / OMIM) |
|---|---|---|---|---|
| PHKA2 | hgnc:8926 | α2, liver | X-linked recessive, HP:0001419 (X-linked recessive inheritance) | MONDO:0010598 / MONDO:0100439; OMIM 306000 |
| PHKB | hgnc:8927 | β (liver and muscle) | Autosomal recessive, HP:0000007 (Autosomal recessive inheritance) | MONDO:0009868; OMIM 261750 |
| PHKG2 | hgnc:8931 | γ2, liver | Autosomal recessive | MONDO:0013091; OMIM 613027 |
| PHKA1 | hgnc:8925 | α1, muscle | X-linked | GSD IXd; no MONDO child term |

Related genes:
- PHKG1 (hgnc:8930), the muscle γ subunit, and CALM1 (hgnc:1442), calmodulin, the δ subunit, are part of the PhK complex.
- Most muscle-PhK-deficiency cases were *not* explained by PHKA1, PHKG1 or six other candidate genes ([PMID 12825073](https://pubmed.ncbi.nlm.nih.gov/12825073/)).

**Variant spectrum (examples)**
- **PHKA2:**
  - Truncating mutations, in-frame deletions and missense changes ([PMID 9600238](https://pubmed.ncbi.nlm.nih.gov/9600238/)). K189E causes the XLG2 variant, with normal erythrocyte activity. The study added 8 new mutations to 16 already known.
  - Large Alu-mediated deletion of introns 19–26 ([PMID 17581768](https://pubmed.ncbi.nlm.nih.gov/17581768/)).
  - In Korean patients, gross deletion was the most common variant type ([PMID 27103379](https://pubmed.ncbi.nlm.nih.gov/27103379/)).
  - Japanese patients: exon 2 deletion, Q1169X, R497X, and R295C, the last with normal erythrocyte activity ([PMID 12862311](https://pubmed.ncbi.nlm.nih.gov/12862311/)).
  - G193V ([PMID 7549948](https://pubmed.ncbi.nlm.nih.gov/7549948/)).
  - c.1155_1156insT ([PMID 38192425](https://pubmed.ncbi.nlm.nih.gov/38192425/)).
  - Some variants cause ketotic hypoglycemia alone ([PMID 34117828](https://pubmed.ncbi.nlm.nih.gov/34117828/)).
- **PHKG2:**
  - The gene has 10 exons. Homozygous truncating 277delC and R44X were found in children with cirrhosis ([PMID 9384616](https://pubmed.ncbi.nlm.nih.gov/9384616/)).
  - H144Y and L225R ([PMID 10905889](https://pubmed.ncbi.nlm.nih.gov/10905889/)).
  - p.G220E ([PMID 24326380](https://pubmed.ncbi.nlm.nih.gov/24326380/)).
  - A splice-site variant ([PMID 9245685](https://pubmed.ncbi.nlm.nih.gov/9245685/)).
  - Five novel variants in Pakistani children ([PMID 32697758](https://pubmed.ncbi.nlm.nih.gov/32697758/)).
- **PHKB:** novel compound variants in a girl with cirrhosis ([PMID 33858366](https://pubmed.ncbi.nlm.nih.gov/33858366/)).
- **PHKA1:**
  - A frameshift with absent muscle PhK activity ([PMID 15637709](https://pubmed.ncbi.nlm.nih.gov/15637709/)).
  - c.1360A>G p.Ile454Val ([PMID 38586167](https://pubmed.ncbi.nlm.nih.gov/38586167/)).

**Functional consequence.** All forms are loss of function. Variants are germline; no somatic role is reported.

**ACMG classifications and population allele frequencies.** Not retrieved, because ClinVar and gnomAD were inaccessible.

**Modifier genes, epigenetics and chromosomal abnormalities.** No data were found. Genotype–phenotype correlation is incomplete: "no clear genotype-phenotype correlation emerged" in the European cohort ([PMID 41732189](https://pubmed.ncbi.nlm.nih.gov/41732189/)). Large deletions are intragenic and Alu-mediated rather than chromosomal ([PMID 17581768](https://pubmed.ncbi.nlm.nih.gov/17581768/)).

## 5. Environmental information

- No toxins, pollutants or infectious agents cause GSD IX.
- Lifestyle factors are fasting, dietary composition and exercise. Exercise is relevant to exercise intolerance in IXd and in carriers ([PMID 43111185](https://pubmed.ncbi.nlm.nih.gov/43111185/)).
- Infectious agents: not applicable.

## 6. Mechanism and pathophysiology

**Causal chain**

1. Germline loss-of-function variants in PHKA2, PHKB, PHKG2 or PHKA1 **result in** loss of activity of the PhK holoenzyme, GO:0005964 (phosphorylase kinase complex), in the affected tissue. Demonstrated by enzyme assays in patients ([PMID 15637709](https://pubmed.ncbi.nlm.nih.gov/15637709/), [PMID 12862311](https://pubmed.ncbi.nlm.nih.gov/12862311/)).
2. Reduced GO:0004689 (phosphorylase kinase activity) **leads to** impaired conversion of glycogen phosphorylase b to its active form a. Demonstrated in gsd/gsd rat liver, where phosphorylase b kinase and phosphorylase a were about 10% of control ([PMID 3099776](https://pubmed.ncbi.nlm.nih.gov/3099776/)).
3. Impaired phosphorylase activation **results in** defective GO:0005980 (glycogen catabolic process) in response to hormonal and Ca²⁺ signals. In gsd/gsd livers, phosphorylase activation under anoxia was "much smaller" and glucose output about half of normal ([PMID 6499846](https://pubmed.ncbi.nlm.nih.gov/6499846/)).
4. **Branch A, liver (PHKA2, PHKB, PHKG2):**
   - 4a. Failed glycogenolysis in CL:0000182 (hepatocyte) **leads to** glycogen accumulation, CHEBI:28087 (glycogen), and hepatomegaly ([PMID 3865652](https://pubmed.ncbi.nlm.nih.gov/3865652/) in rat; [PMID 38034453](https://pubmed.ncbi.nlm.nih.gov/38034453/) in human).
   - 4b. Reduced hepatic glucose output during fasting **leads to** disrupted GO:0042593 (glucose homeostasis), so the patient becomes hypoglycemic.
   - 4c. Hypoglycemia drives increased fatty-acid oxidation, which **results in** ketosis, CHEBI:20067 (3-hydroxybutyric acid). This step is inferred clinically.
   - 4d. Glucose-6-phosphatase and gluconeogenesis remain intact, so lactic acidosis is usually absent. This is inferred and was not demonstrated in the retrieved sources.
   - 4e. When glycogenic flux is impeded, substrate is diverted into lipogenesis ([PMID 3481265](https://pubmed.ncbi.nlm.nih.gov/3481265/), rat). This **plausibly contributes** to hypertriglyceridemia and steatosis, CHEBI:17855 (triglyceride). The link to human disease is inferred.
   - 4f. Chronic hepatocyte glycogen overload and injury **lead to** raised transaminases and fibrosis, which can progress to cirrhosis. Progression is fastest with PHKG2 deficiency ([PMID 9384616](https://pubmed.ncbi.nlm.nih.gov/9384616/); [PMID 34083142](https://pubmed.ncbi.nlm.nih.gov/34083142/), where Phkg2⁻/⁻ mice showed early fibrosis). Activation of CL:0000632 (hepatic stellate cell) is inferred.
   - 4g. Chronic hypoglycemia and metabolic stress **lead to** growth failure. This step is inferred; it is reversible with therapy ([PMID 23578772](https://pubmed.ncbi.nlm.nih.gov/23578772/)).
5. **Branch B, muscle (PHKA1, and PHKB in some cases):** loss of muscle PhK in CL:0008002 (skeletal muscle fiber) **leads to** impaired glycogenolysis during exercise. This **results in** exercise intolerance, myalgia, elevated CK and, in some patients, a slowly progressive myopathy with glycogen accumulation on biopsy ([PMID 35710611](https://pubmed.ncbi.nlm.nih.gov/35710611/), [PMID 15637709](https://pubmed.ncbi.nlm.nih.gov/15637709/)).

**Biochemical context.** PhK is regulated by GO:0005516 (calmodulin binding), CHEBI:29108 (calcium(2+)) and GO:0071880 (adenylate cyclase-activating adrenergic receptor signaling pathway), the last via CHEBI:17489 (3',5'-cyclic AMP). The GO terms were verified, but this textbook regulatory model was not tied to a retrieved primary source.

Hormonal regulation of hepatic metabolism is altered in deficient rat liver, which shows impaired control of protein phosphatases ([PMID 2557839](https://pubmed.ncbi.nlm.nih.gov/2557839/)). Pyruvate kinase is still hormonally regulated without PhK ([PMID 6525178](https://pubmed.ncbi.nlm.nih.gov/6525178/)).

**Ontology terms**
- Cellular components: GO:0005829 (cytosol); GO:0042587 (glycogen granule).
- Immune involvement: none established. "Chronic hepatitis" appears on some biopsies ([PMID 41732189](https://pubmed.ncbi.nlm.nih.gov/41732189/)).

**Omics, single-cell and functional screens.** No transcriptomic, proteomic, single-cell or CRISPR-screen data were retrieved.

## 7. Anatomical structures

**Organs**
- Primary: UBERON:0002107 (liver) for IXa, IXb and IXc. UBERON:0001134 (skeletal muscle tissue) for IXd and for some IXb patients.
- Secondary: growth and bone (osteopenia).
- Heart, UBERON:0000948 (heart): cardiac involvement was not documented in the retrieved human literature. In I-strain mice, α/α′ mRNA is reduced in heart ([PMID 2602386](https://pubmed.ncbi.nlm.nih.gov/2602386/)).

**Cells**
- CL:0000182 (hepatocyte); CL:0008002 (skeletal muscle fiber).
- CL:0000232 (erythrocyte) is the diagnostic tissue for the enzyme assay. Erythrocyte activity is normal in IXa2/XLG2 ([PMID 12862311](https://pubmed.ncbi.nlm.nih.gov/12862311/)).

**Subcellular.** Cytosol and glycogen granules.

**Laterality.** Not applicable; involvement is diffuse and organ-wide.

## 8. Temporal development

**Onset**
- Liver forms present in early childhood. Mean age at diagnosis is 5.1 years for IXa, 4.2 years for IXb and 4.9 years for IXc.
- IXd presents in adulthood, with a mean age of 44.9 years ([PMID 40428406](https://pubmed.ncbi.nlm.nih.gov/40428406/)).
- Onset is insidious, with episodic hypoglycemia during fasting.

**Course**
- Liver symptoms often improve with age. In the UK cohort, "75% (n = 33) of adults were on no dietary therapy" ([PMID 42493860](https://pubmed.ncbi.nlm.nih.gov/42493860/)).
- Fibrosis can persist or progress, especially in IXγ2: "Individuals with IXγ2 had a more severe disease course" ([PMID 42493860](https://pubmed.ncbi.nlm.nih.gov/42493860/)).
- Therapy induced regression of fibrosis in 2 children ([PMID 23578772](https://pubmed.ncbi.nlm.nih.gov/23578772/)).
- The condition is lifelong.

**Critical period.** Infancy and childhood, when growth and the fasting-tolerance window are most relevant.

## 9. Inheritance and population

**Prevalence**
- Liver GSD IX is estimated at about 1 in 100,000. The muscle and combined forms are rarer, with unknown prevalence ([Genetics Home Reference / MedlinePlus](https://ghr.nlm.nih.gov/condition/glycogen-storage-disease-type-ix)).
- No incidence data were retrieved.

**Relative frequency of subtypes**
- 274/400 IXa ([PMID 40428406](https://pubmed.ncbi.nlm.nih.gov/40428406/)).
- 60/89 IXα2 in the UK ([PMID 42493860](https://pubmed.ncbi.nlm.nih.gov/42493860/)).
- 86.5% IXa in Europe ([PMID 41732189](https://pubmed.ncbi.nlm.nih.gov/41732189/)).

**Inheritance**
- PHKA2 and PHKA1 are X-linked; PHKB and PHKG2 are autosomal recessive.
- Mothers of affected boys were heterozygous carriers ([PMID 12862311](https://pubmed.ncbi.nlm.nih.gov/12862311/)).
- Heterozygous PHKA2 females can be symptomatic, at 55% ([PMID 43111185](https://pubmed.ncbi.nlm.nih.gov/43111185/)).

**Expressivity.** Highly variable, including within a genotype ([PMID 17689125](https://pubmed.ncbi.nlm.nih.gov/17689125/), [PMID 34117828](https://pubmed.ncbi.nlm.nih.gov/34117828/)).

**Not reported in the retrieved sources:** anticipation, germline mosaicism, founder effects and carrier frequency.

**Populations**
- Gross PHKA2 deletions are prominent in Koreans ([PMID 27103379](https://pubmed.ncbi.nlm.nih.gov/27103379/)).
- A PHKG2 series in consanguineous Pakistani families ([PMID 32697758](https://pubmed.ncbi.nlm.nih.gov/32697758/)) supports a role for consanguinity in the autosomal recessive forms. This is inferred from family structure.
- An ethnic-distribution review is available ([PMID 39707443](https://pubmed.ncbi.nlm.nih.gov/39707443/)).

**Sex ratio.** Males predominate because IXa is the most common form.

## 10. Diagnostics

**Laboratory tests**
- Fasting glucose and ketones.
- Transaminases.
- Lipid profile.
- CK for muscle forms.
- PhK enzyme assays in erythrocytes, liver or muscle. Erythrocyte activity can be normal in IXa2 ([PMID 12862311](https://pubmed.ncbi.nlm.nih.gov/12862311/)), and enzymology may be uninformative ([PMID 17689125](https://pubmed.ncbi.nlm.nih.gov/17689125/)).

**Liver disease scoring**
- In 56 children, the Pediatric NAFLD Fibrosis Score "correctly differentiated between mild and severe liver disease in 82.4% of participants" ([PMID 42182040](https://pubmed.ncbi.nlm.nih.gov/42182040/)).
- Elastography was informative in a case report ([PMID 38034453](https://pubmed.ncbi.nlm.nih.gov/38034453/)).

**Biopsy.** Hepatocellular glycogenation, steatosis, and fibrosis or cirrhosis. Muscle biopsy shows glycogen accumulation in IXd ([PMID 35710611](https://pubmed.ncbi.nlm.nih.gov/35710611/)).

**Genetic testing**
- Molecular testing is the preferred definitive approach ([PMID 17689125](https://pubmed.ncbi.nlm.nih.gov/17689125/), [PMID 39707443](https://pubmed.ncbi.nlm.nih.gov/39707443/)).
- Options include multigene GSD panels covering PHKA2, PHKB, PHKG2, PHKA1 and PYGL, and trio exome sequencing ([PMID 38192425](https://pubmed.ncbi.nlm.nih.gov/38192425/)).
- Deletion and duplication analysis is needed because of gross PHKA2 deletions ([PMID 27103379](https://pubmed.ncbi.nlm.nih.gov/27103379/), [PMID 17581768](https://pubmed.ncbi.nlm.nih.gov/17581768/)).
- Not routinely relevant: karyotype, FISH, mtDNA testing and repeat-expansion testing.

**Clinical criteria and differential diagnosis.** The ACMG 2019 practice resource provides diagnostic algorithms and differential diagnosis ([PMID 30659246](https://pubmed.ncbi.nlm.nih.gov/30659246/)). The full text was not retrieved. Key differentials:
- GSD VI (PYGL), which is clinically indistinguishable.
- GSD 0, I and III.
- Idiopathic ketotic hypoglycemia ([PMID 34117828](https://pubmed.ncbi.nlm.nih.gov/34117828/)).
- Pompe disease for muscle presentations ([PMID 38586167](https://pubmed.ncbi.nlm.nih.gov/38586167/)).

**Screening.** No newborn screening exists. Cascade testing of mothers and female relatives is used ([PMID 43111185](https://pubmed.ncbi.nlm.nih.gov/43111185/): 81% of carriers were identified through family screening).

## 11. Outcome and prognosis

**Survival.** Generally near-normal survival is suggested by adult cohorts, but no formal life-expectancy data exist. Two deaths in GSD IXa patients were reported in the systematic review ([PMID 42194174](https://pubmed.ncbi.nlm.nih.gov/42194174/)).

**Complications**
- Cirrhosis, mainly in IXc.
- Adenoma, which is rare.
- Neurological involvement.
- Osteopenia or osteoporosis.
- No adenomas or HCC were seen in the UK cohort of 89 ([PMID 42493860](https://pubmed.ncbi.nlm.nih.gov/42493860/)).

**Prognostic factors**
- PHKG2 genotype, which is the most severe.
- Fibrosis at diagnosis.
- Adherence to diet.

**Recovery.** Fibrosis or cirrhosis can partially regress with intensive therapy ([PMID 23578772](https://pubmed.ncbi.nlm.nih.gov/23578772/)).

**Quality of life.** No validated quality-of-life data were found.

## 12. Treatment

**Diet** is the cornerstone of treatment ([PMID 40428406](https://pubmed.ncbi.nlm.nih.gov/40428406/), [PMID 30659246](https://pubmed.ncbi.nlm.nih.gov/30659246/)).

- **Uncooked cornstarch**, CHEBI:753068 (starch, corn), was used in 96.1% of treated patients. The NCIT term for cornstarch was not found.
- **Outcomes in the 129 treated patients** ([PMID 42194174](https://pubmed.ncbi.nlm.nih.gov/42194174/)):
  - Hepatic manifestations improved in 45.7%.
  - Hypoglycemia improved in 34.9%.
  - Catch-up growth occurred in 14.0%.
  - Growth impairment persisted in 19.4%.
  - No treatment-related adverse events were reported.
- **Protein supplementation:** NCIT:C165170 (High-Protein Nutritional Supplement); NCIT:C1505 (Dietary Supplement). Combined with frequent cornstarch, it improved cirrhosis in 2 children ([PMID 23578772](https://pubmed.ncbi.nlm.nih.gov/23578772/)).
- **Liver transplantation**, NCIT:C15271 (Liver Transplantation), is a consideration for end-stage cirrhosis. No GSD IX-specific outcome data were retrieved.

**Other treatment categories**
- Pharmacotherapy and pharmacogenomics: no disease-specific drugs and no PGx data.
- Gene, cell and RNA therapies: none reported. ClinicalTrials.gov was inaccessible, so no NCT identifiers can be given.
- Genetic counseling: NCIT:C15240 (Genetic Counseling).

## 13. Prevention

- **Primary prevention:** genetic counseling, carrier testing of female relatives in X-linked families, and prenatal diagnosis ([PMID 30659246](https://pubmed.ncbi.nlm.nih.gov/30659246/)).
- **Secondary prevention:** early molecular diagnosis in children with hepatomegaly or ketotic hypoglycemia.
- **Tertiary prevention:**
  - Avoid prolonged fasting; use cornstarch and protein.
  - Monitor liver disease with scores, elastography and imaging ([PMID 42182040](https://pubmed.ncbi.nlm.nih.gov/42182040/)).
  - Carry out long-term multidisciplinary follow-up ([PMID 40428406](https://pubmed.ncbi.nlm.nih.gov/40428406/)).
- Vaccines and public-health measures: not applicable.

## 14. Other species and natural disease

- Natural PhK deficiency is documented in laboratory rodent strains:
  - The gsd/gsd rat, with hepatic PhK deficiency.
  - The NZR/Gd rat, an inbred strain with liver glycogen storage disease ([PMID 6947084](https://pubmed.ncbi.nlm.nih.gov/6947084/)).
  - I-strain mice (see §15).
- OMIA could not be accessed, and Europe PMC searches for dogs, cats, horses and cattle returned no records. Companion-animal disease is therefore unverified.
- Zoonotic potential: not applicable.

## 15. Model organisms

| Model | Gene / lesion | Phenotype | Source |
|---|---|---|---|
| gsd/gsd rat, NCBITaxon not retrieved | Hepatic PhK deficiency. The PHKA2 lesion was not confirmed in the retrieved records. | Liver glycogen about 12% w/w. Phosphorylase b kinase about 10% of control at 9 weeks, increasing with age. Impaired fasting glycogenolysis and diversion into lipogenesis. Normal muscle glycogen. | [PMID 3865652](https://pubmed.ncbi.nlm.nih.gov/3865652/), [PMID 3099776](https://pubmed.ncbi.nlm.nih.gov/3099776/), [PMID 3481265](https://pubmed.ncbi.nlm.nih.gov/3481265/), [PMID 2635861](https://pubmed.ncbi.nlm.nih.gov/2635861/) |
| I-strain (I/Lyn) mouse | Phka1 frameshift, a single-nucleotide insertion; X-linked | Near-complete muscle PhK deficiency; α/α′ mRNA reduced in muscle and heart. A model of IXd. | [PMID 8298647](https://pubmed.ncbi.nlm.nih.gov/8298647/), [PMID 2602386](https://pubmed.ncbi.nlm.nih.gov/2602386/) |
| Phkg2⁻/⁻ mouse | Knockout | Reduced liver PhK, increased liver glycogen, raised liver markers, early fibrosis. Recapitulates IXc. | [PMID 34083142](https://pubmed.ncbi.nlm.nih.gov/34083142/) |

**Limitations.** The rodent models show mild or absent hypoglycemia relative to humans; this is inferred from the rat data, in which glucose output is preserved during starvation. No Phka2 mouse model was found. No zebrafish, Drosophila or iPSC models were retrieved. The MGI and IMPC databases were inaccessible.

---

**Retrieval gaps (for curators to fill):**
- The full text of GeneReviews (NBK55061) and of the ACMG 2019 resource.
- Orphanet prevalence and ICD codes.
- ClinVar variant classifications and gnomAD allele frequencies.
- ClinicalTrials.gov NCT identifiers.
- OMIA animal entries.
- NCBITaxon IDs.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 42 |
| On topic | 21 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42182040` *(abstract only)*: "correctly differentiated between mild and severe liver disease in 82.4% of participants"
  - closest text in source: "The Pediatric Non-Alcoholic Fatty Liver Disease Fibrosis Score demonstrated the highest accuracy in liver disease severity classification, correctly differentiating between mild and severe liver disease in 82.4% of participants"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:2602386` (4 mentions) - I/Lyn mouse phosphorylase kinase deficiency: mutation disrupts expression of the alpha/alpha'-subunit mRNAs.
  - shared terms: muscle

Weighed against this report's own most characteristic terms: `liver`, `gsd`, `disease`, `muscle`, `phkg2`, `glycogen`, `hypoglycemia`, `phka2`, `ixd`, `phka1`, `phk`, `phkb`, `patient`, `fibrosis`, `cirrhosis`, `ixc`, `activity`, `x-linked`, `fasting`, `form`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 56 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 51 |
| Terms named correctly | 50 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0700291` (6 mentions) - the report calls it "if available", "glycogen storage disease IX"; MONDO calls it **glycogen storage disease IX**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0700291` - called "if available", "glycogen storage disease IX"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `Orphanet:370` (1 mention)
- `ORPHA:370` (1 mention), reported as "Orphanet"
- `Orphanet:79240` (1 mention)
