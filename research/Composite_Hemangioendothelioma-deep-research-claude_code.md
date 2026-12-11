---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-11T20:23:16.511560'
end_time: '2026-12-11T20:40:26.567923'
duration_seconds: 1030.06
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Composite Hemangioendothelioma
  mondo_id: MONDO:0018712
  category: Cancer
  causal_genes: YAP1, MAML2, PTBP1
  omim_id: not recorded
  synonyms: CHE; Composite haemangioendothelioma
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
  web_search_requests: 13
  num_turns: 96
  total_cost_usd: 6.600251999999999
  session_id: 713d85eb-fb4e-4d87-85dc-04f6a0fc3ae1
  stop_reason: end_turn
  tool_calls: 95
  retrieval_calls: 95
  assistant_text_blocks: 2
citation_count: 7
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 3
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:34862698
  - PMID:40283372
  - PMID:24894791
  - PMID:26050262
  relevance_assessed: 42
  on_topic: 21
  off_topic: 1
  off_topic_references:
  - PMID:39023471
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 58
  verified: 47
  not_found: 0
  obsolete: 0
  unverifiable: 10
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 1
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0018712
    reported_labels:
    - if available
    ontology_label: composite hemangioendothelioma
  - term_id: NCIT:C27510
    reported_labels:
    - Distinct entity
    ontology_label: Kaposiform Hemangioendothelioma
  not_configured: 1
  not_configured_terms:
  - ORPHA:458758
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Composite Hemangioendothelioma
- **MONDO ID:** MONDO:0018712 (if available)
- **Causal gene(s):** YAP1, MAML2, PTBP1
- **OMIM:** not recorded
- **Synonyms:** CHE; Composite haemangioendothelioma
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Composite Hemangioendothelioma** covering all of the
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

I'll research this now. Let me start by loading the search tools and running broad queries.

**Scope note / interpretation.** This report covers **composite hemangioendothelioma (CHE)**, MONDO:0018712, a somatically-driven, intermediate-grade vascular neoplasm. The three genes supplied in the template — **YAP1 (HGNC:16262)**, **MAML2 (HGNC:16259)** and **PTBP1 (HGNC:9583)** — are **somatic fusion partners found in tumour tissue**, not germline disease genes; CHE is not an inherited Mendelian disorder and has no OMIM entry. Where the template asks about inheritance, penetrance, carrier frequency, germline mosaicism, consanguinity or prenatal screening, the correct answer is "not applicable," and I say so rather than inventing content. All gene identifiers, ontology CURIEs and citations below were retrieved during this session.

---

# Composite Hemangioendothelioma (MONDO:0018712) — Comprehensive Disease Report

---

## 1. Disease Information

### Overview

Composite hemangioendothelioma is a rare vascular neoplasm of **intermediate biological potential**, defined by the simultaneous presence, within a single tumour, of **two or more histologically distinct vascular components** spanning benign, intermediate and frankly malignant morphologies. The MONDO definition retrieved from the EBI Ontology Lookup Service reads: *"An intermediate, locally aggressive and rarely metastasizing blood vessel neoplasm. It is characterized by the presence of spindle, plump, and epithelioid endothelial cells and cellular atypia"* ([OLS4/MONDO:0018712](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0018712)).

The Orphanet-derived definition is complementary and more clinical: *"A rare vascular tumor characterized by a poorly circumscribed, infiltrative nodular lesion with vascular differentiation, centered in the dermis and subcutis,"* combining "histologically benign, intermediate, and malignant components, including epithelioid and retiform hemangioendothelioma, spindle cell hemangioma, and angiosarcoma-like areas" ([ORPHA:458758 disease card](https://chorobyrzadkie.gov.pl/en/disease_card/458758)).

The entity was first delineated by **Nayler, Rubin, Calonje, Chan and Fletcher in 2000** (Am J Surg Pathol 2000;24(3):352–61, **PMID 10716148**) in eight adult cases (median age 39.5 years), predominantly of the hands and feet, defined by a *"complex admixture of histologic components"* in which each lesion showed unique proportions of epithelioid hemangioendothelioma, retiform hemangioendothelioma, spindle-cell elements and angiosarcoma-like areas. The authors classed it as *"a low-grade malignant vascular neoplasm"* with a far better prognosis than conventional angiosarcoma.

In the **WHO Classification of Tumours of Soft Tissue and Bone (5th edition, 2020)**, CHE sits in the "intermediate (rarely metastasizing)" vascular tumour category — a classification stated in the bone case series of Deng & Li (BMC Musculoskelet Disord 2023;24:676, **PMID 37620851**) and in multiple secondary summaries retrieved this session. I was unable to fetch the WHO blue book text directly.

A key conceptual point from the molecular era: **CHE and retiform hemangioendothelioma (RHE) share the same YAP1::MAML2 fusion**, and Antonescu et al. concluded these entities *"represent a morphologic continuum"* rather than wholly separate diseases (Am J Surg Pathol 2020;44(12):1677–84, **PMID 32991341**).

### Key identifiers

| Resource | Identifier | Notes |
|---|---|---|
| **MONDO** | **MONDO:0018712** (Composite hemangioendothelioma) | Primary ID for this entry |
| **NCIT** | **NCIT:C45475** (Composite Hemangioendothelioma) | *"An intermediate, locally aggressive and rarely metastasizing blood vessel neoplasm"* affecting skin and superficial tissues, occasionally kidney, lymph nodes and spleen |
| **Orphanet** | **ORPHA:458758** | Prevalence <1/1,000,000 |
| **ICD-10** | **D48.1** (Neoplasm of uncertain behaviour of connective and other soft tissue) | Per ORPHA:458758 card |
| **SNOMED CT (SCTID)** | **403984006** | Via MONDO xref |
| **UMLS** | **C1304513** | Via MONDO xref |
| **MedGen** | **220987** | Via MONDO xref |
| **GARD** | **0021907** | Via MONDO xref |
| **OMIM** | **None** | No OMIM entry; CHE is not a Mendelian disorder |
| **MeSH** | No dedicated descriptor retrieved | Indexed under *Hemangioendothelioma* |
| **ICD-O / ICD-11** | ICD-O **9136/1**; ICD-11 **2F72.Y + XH8D24** | ⚠️ Retrieved only from a search-engine summary of PathologyOutlines; the primary source could not be fetched (HTTP 429). Treat as provisional. |

### Related NCIT terms (variant/site-specific)

- **NCIT:C207030** (Neuroendocrine Composite Hemangioendothelioma) — *"A composite hemangioendothelioma characterized by aberrant neuroendocrine markers expression"*
- **NCIT:C207028** (Skin Composite Hemangioendothelioma) — *"characterized by the presence of longstanding reddish-blue nodules or plaques"*, sometimes associated with lymphoedema
- **NCIT:C207032** (Skin Neuroendocrine Composite Hemangioendothelioma)
- **NCIT:C205495** (YAP1/MAML2 Fusion Gene)
- **NCIT:C27511** (Retiform Hemangioendothelioma); **NCIT:C3800** (Epithelioid Hemangioendothelioma); **NCIT:C3084** (Hemangioendothelioma)

### Synonyms

CHE; composite haemangioendothelioma; composite hemangioendothelioma. The neuroendocrine subset is variously termed "composite hemangioendothelioma with neuroendocrine marker expression" (Perry et al. 2017, **PMID 28731049**) or "neuroendocrine composite hemangioendothelioma" (NCIT:C207030).

### Source of information: individual-patient vs aggregated

Essentially **all** CHE knowledge derives from **individual patient–level data in published case reports and small institutional series**, subsequently pooled in systematic reviews. There is **no CHE registry, no EHR-derived cohort, no SEER-level dataset, and no GWAS**. The largest aggregation retrieved is the systematic review of Reljic et al. (J Clin Med 2025;14(8):2541, **PMID 40283372**), which pooled **105 cases from 59 publications (2000–2024)**. The largest single-institution molecular series are Perry et al. 2017 (11 cases, **PMID 28731049**) and Antonescu et al. 2020 (11 CHE + 13 RHE, **PMID 32991341**).

---

## 2. Etiology

### Disease causal factors

CHE is a **sporadic somatic neoplasm**. The dominant demonstrated causal mechanism is an **in-frame somatic gene fusion** generating a chimeric transcription(co)factor in endothelial cells. No germline, infectious, dietary or occupational cause has been established.

**Recurrent fusion landscape (all somatic, tumour-restricted):**

| Fusion | Frequency / cases | Clinicopathologic association | Source |
|---|---|---|---|
| **YAP1::MAML2** | 3/11 CHE (**27%**); also 2/13 RHE (YAP1 rearranged in 38% of RHE, 27% of CHE) | Fusion-positive CHE arose "in female children at acral sites" | Antonescu 2020, **PMID 32991341**; Torrence & Antonescu 2022, **PMID 34958509** |
| **PTBP1::MAML2** | ≥4 reported cases | Neuroendocrine CHE; aggressive; neck lymph nodes / visceral | Perry 2017 **PMID 28731049**; Dermawan 2022 **PMID 34862698**; Bontoux 2024 **PMID 38861371** |
| **EPC1::PHC2** | 1 case | Neuroendocrine CHE | Perry 2017, **PMID 28731049** |
| **ARID1B::MAML2** | 1 case | Superficial (abdominal wall), neuroendocrine differentiation | Linos 2024, **PMID 37658696** |
| **ACTB::MAML2** | 1 case | Mediastinum, 80F, local recurrence at 40 months | Linos 2024, **PMID 37658696** |
| **YAP1::FOXR1** | 1 case | Plantar foot, 24M, neuroendocrine differentiation | Linos 2024, **PMID 37658696** |
| **HSPG2::FGFR1** | 1 case | Right brachial plexus, 35F | Linos 2024, **PMID 37658696** |
| **Fusion-negative** | Majority of tested cases | Adults, broader anatomic distribution | Antonescu 2020, **PMID 32991341** |

Importantly, **the majority of CHE remains fusion-negative by current assays**. Perry et al. reported that most of their 11 neuroendocrine cases lacked identifiable fusions, and *"remaining cases tested either by RNA sequencing or FISH were negative for MAML2 and EPC1 gene rearrangements"* (quoted in Torrence & Antonescu 2022, **PMID 34958509**).

**Cooperating somatic point mutations** have been identified in a single whole-exome-sequenced case (Koutlas et al., Head Neck Pathol 2022;16(3):849–56, **PMID 34791601**): *FLT1* c.3046A>G p.(Arg1016Gly), *PIK3CA* c.3140A>T p.(His1047Leu) (a canonical hotspot), *C11orf42* c.910G>C p.(Ala304Pro), and a mitochondrial *MT-ND4* c.1107_1108insC p.(Pro370fs). A *TP53* p.(Pro151Ser) mutation co-occurring with YAP1::MAML2 in a CHE case is noted in the Reljic 2025 review (**PMID 40283372**).

### Risk factors

**Genetic risk factors.** No germline susceptibility locus, GWAS hit, modifier gene or population risk allele has been reported for CHE. Searches of the literature in this session returned **no** GWAS, ClinVar germline, or family-history data for this tumour.

One **syndromic association** exists: Fukunaga et al. (Am J Surg Pathol 2007;31(10):1567–72, **PMID 17895759**) reported 5 CHE cases including **one with Maffucci syndrome** (enchondromatosis with spindle-cell haemangiomas). Stojsic et al.'s review of 22 cutaneous CHE likewise identified **one Maffucci-associated case** (Ann Saudi Med 2014;34(2):182–8, **PMID 24894791**). Maffucci syndrome is itself driven by mosaic *IDH1/IDH2* mutation; whether that mosaicism contributes to CHE pathogenesis has not been tested in any retrieved study.

**Environmental / acquired risk factors.**

- **Chronic lymphoedema** is the most consistently reported predisposing local factor. The ORPHA:458758 description states "many patients have a history of lymphedema." Tronnier et al. (Am J Dermatopathol 2006;28(3):223–7, **PMID 16778491**) described a 73-year-old with multifocal CHE arising **in a lymphoedematous limb**; Stojsic's review found one of 22 cutaneous cases arose in an area of lymphoedema (**PMID 24894791**).
- **Prior therapeutic radiation.** McNab et al. (Am J Dermatopathol 2013;35(4):517–22, **PMID 23694827**) reviewed 26 CHE cases "including one arising from prior radiation and lymphedema."
- **Sex:** mild female predominance (see §9).
- **Age:** very broad — from congenital/neonatal to the ninth decade.
- **No** association with smoking, alcohol, diet, occupational exposure, pollution or toxins has been reported in any source retrieved.

### Protective factors

**None identified.** No protective germline variant, dietary factor, or lifestyle exposure has been studied in CHE. Given <150 published cases worldwide, such studies are not feasible with current data. I note this as an explicit evidence gap rather than extrapolating from other vascular tumours.

### Gene–environment interactions

**No formal GxE analysis exists.** The only mechanistically plausible interaction suggested by the literature is **lymphoedema + somatic fusion**: chronic lymphatic stasis produces a locally altered endothelial microenvironment (a long-established permissive setting for vascular neoplasia, as in Stewart–Treves angiosarcoma), and both lymphoedema-associated and radiation-associated CHE have been reported (**PMID 16778491**, **PMID 23694827**). This is **association-level, not demonstrated interaction** — no study has genotyped lymphoedema-associated CHE for fusions.

---

## 3. Phenotypes

CHE has no systemic phenotype. Its "phenotype" is the **tumour itself, plus site-specific mass effects and (rarely) metastatic complications**. I present it accordingly. No HPO annotations for MONDO:0018712 were retrievable; the HP terms below are my suggested mappings, each looked up in OLS this session.

### Core/defining manifestation

| Phenotype | HPO suggestion | Type | Onset | Severity | Progression | Frequency | QoL impact |
|---|---|---|---|---|---|---|---|
| **Vascular neoplasm (the tumour)** | **HP:0100742** (Vascular neoplasm) | Physical manifestation / clinical sign | Congenital → 9th decade; median **42 y** (Reljic 2025, **PMID 40283372**) | Variable; usually indolent | Slowly progressive; often **years to decades** before presentation | **100%** (definitional) | Variable — often minimal until mass effect or recurrence |
| **Cutaneous/subcutaneous nodule or plaque** | **HP:0008069** (Neoplasm of the skin); **HP:0001482** (Subcutaneous nodule) | Clinical sign | Any age | Mild–moderate | Slow, insidious growth | Majority of cases; NCIT:C207028 describes "longstanding reddish-blue nodules or plaques" | Cosmetic; pain/limitation if acral or large |
| **Soft tissue mass (deep)** | **HP:0031459** (Soft tissue neoplasm) | Physical manifestation | Adult more often than paediatric | Moderate–severe when visceral | Progressive | Substantial minority (mediastinum 7.6%, abdominal organs 7.6% — **PMID 40283372**) | Can be severe |

### Site-dependent secondary phenotypes (each documented in a specific report)

| Manifestation | HPO suggestion | Evidence |
|---|---|---|
| **Lymphadenopathy** (nodal involvement, neck) | **HP:0002716** (Lymphadenopathy); **HP:0025289** (Cervical lymphadenopathy) | Dermawan 2022 — two cases presenting with neck lymphadenopathy, **PMID 34862698** |
| **Chronic lymphoedema** (predisposing and/or concurrent) | **HP:0001004** (Lymphedema) | Tronnier 2006, **PMID 16778491**; ORPHA:458758 |
| Chronic localised **pain** and restricted movement (bone CHE) | — | Deng & Li 2023: both bone cases presented with pain (2-year pubic pain; 6-month hip pain), **PMID 37620851**; Zhang 2025: "progressive lumbar and gluteal pain and impaired mobility," **PMID 40951352** |
| **Myelopathy / spinal cord compression** | — | Nakamura 2022, cervical spine CHE causing significant myelopathy, **PMID 36494779** |
| **Cardiac tamponade / haemorrhagic pericardial effusion** | — | Chandran 2026, 14-year-old girl with right atrial CHE, **PMID 42816802** |
| **Malignant pleural effusion / respiratory failure** | — | Ishida 2026, **PMID 42983797** |
| **Splenomegaly, thrombocytopenia, weight loss, abdominal pain** | — | Li 2021: spleen palpable 5 cm below costal margin, platelets 62 ×10⁹/L, **PMID 34032697**; Reljic 2025 index case: weight loss + abdominal pain ×1 year, **PMID 40283372** |
| **Concurrent pyoderma gangrenosum** | — | Ishida 2026 — single reported co-occurrence; causal relationship unestablished, **PMID 42983797** |

### Phenotype characteristics — synthesis

- **Age of onset:** extraordinarily broad. Congenital cases exist (Reis-Filho et al., J Cutan Pathol 2002;29(4):226–31, **PMID 12028155** — "only the ninth documented" congenital CHE at the time, present from birth on the forearm, excised at age 23). Stojsic's cutaneous review found "three cases present from birth" among 22 (**PMID 24894791**). The youngest in the Reljic pooled series was **9 months**; the oldest **80 years** (**PMID 40283372**). A 2-year-old has been reported (Panizzardi 2025, Pediatr Dermatol, **PMID 39228136**), as has a 9-month-old with hepatic CHE (Huang 2023, **PMID 37771304**).
- **Severity:** usually **mild-to-moderate** and indolent; **severe** in the neuroendocrine variant and in visceral/multifocal disease.
- **Progression:** **slowly progressive**, with a characteristically very long prodrome. Stojsic reported a **mean preoperative duration of 16 years** for cutaneous CHE (**PMID 24894791**); Ishida's patient had an 8-year history of a cutaneous mass before systemic disease (**PMID 42983797**). Behaviour after excision is **episodic/recurrent** rather than continuously progressive.
- **Frequency among affected individuals:** the retiform component is the single most frequent constituent (20/22, **91%**), followed by epithelioid hemangioendothelioma (19/22, **86%**), spindle-cell haemangioma (14/21, **67%**) and angiosarcoma-like areas (12/22, **54.5%**) in cutaneous cases (**PMID 24894791**).

### Quality-of-life impact

**No CHE-specific QoL instrument data exist.** No EQ-5D, SF-36 or PROMIS study was retrievable for this disease. Functional impact must be inferred per-case from the reports: e.g. below-elbow amputation for congenital forearm CHE with 7 years disease-free (**PMID 12028155**); forelimb amputation in the canine analogue (**PMID 34746271**); independent ambulation on postoperative day 1 after en-bloc chest-wall resection and spinal fusion (**PMID 34837560**). This is an explicit evidence gap.

---

## 4. Genetic / Molecular Information

### Causal genes (somatic)

| Gene | HGNC | NCBI Gene | Cytoband | Protein role |
|---|---|---|---|---|
| **YAP1** | **HGNC:16262** | **10413** | **11q22.1** | "Yes1 associated transcriptional regulator"; terminal transcriptional co-activator of the **Hippo pathway** |
| **MAML2** | **HGNC:16259** | **84441** | **11q21** | "Mastermind like transcriptional coactivator 2"; transcriptional co-activator of **Notch signalling** |
| **PTBP1** | **HGNC:9583** | **5725** | **19p13.3** | "Polypyrimidine tract binding protein 1"; hnRNP-family splicing regulator |

Additional 5′/3′ partners reported, with HGNC IDs retrieved this session: **FOXR1 (HGNC:29980)**, **ARID1B (HGNC:18040)**, **ACTB (HGNC:132)**, **HSPG2 (HGNC:5273)**, **FGFR1 (HGNC:3688)**, **EPC1 (HGNC:19876)**, **PHC2 (HGNC:3183)**.

Note that **YAP1 (11q22.1) and MAML2 (11q21) are both on chromosome 11**, consistent with an **intrachromosomal event**. Koutlas et al. observed by FISH *"gene rearrangements in both YAP1 and MAML2 genes"* with *"a constant small gap observed between both gene break-apart signals,"* which they interpreted as suggestive of *"an inversion-type rather than balanced translocation"* (**PMID 34791601**). Ni et al. independently state that the YAP1-MAML2 fusion "arises from an intrachromosomal inversion" (Mol Ther Oncol 2024;32(4):200900, **PMID 39624057**).

### Pathogenic variants

**Variant class.** The driver lesions are **structural variants (balanced/unbalanced intrachromosomal rearrangements producing in-frame fusion transcripts)** — not SNVs. They are **exclusively somatic**; no germline *YAP1*, *MAML2* or *PTBP1* variant causes CHE, and none is listed as a CHE predisposition allele.

**Breakpoint detail (the only CHE fusion with published nucleotide-level coordinates):**

> **PTBP1::MAML2** — *"an in-frame fusion between PTBP1 exon 10 and MAML2 exon 2"*; genomic breakpoint **chr19:806,556 :: chr11:95,826,681** (Dermawan, Westra & Antonescu, Genes Chromosomes Cancer 2022;61(4):187–93, **PMID 34862698**).

**Predicted protein consequences:**

- **YAP1::MAML2** — Driskill, Dermawan, Antonescu & Pan (Annu Rev Cancer Biol 2024;8:331–50, **PMID 40491864**) state the chimera retains YAP1's **TEAD-binding domain and WW domain** while gaining MAML2's **transactivation domain (TAD) and nuclear localisation signal (NLS)**, and critically loses *"the most C-terminal phosphodegron that normally targets phosphorylated YAP/TAZ for proteasomal degradation."* ⚠️ A secondary summary of Antonescu 2020 describes the RHE/CHE fusion as preserving only "150 amino acids of YAP1" while losing the C-terminal TAD; I could not verify the exact residue count from the primary text, so the breakpoint-dependent domain content should be regarded as **not fully resolved for CHE specifically**.
- **PTBP1::MAML2** — swaps PTBP1's N-terminal hnRNP region in place of MAML2's **N-terminal NOTCH/RBPJ-binding domain**, leaving the MAML2 transactivation machinery intact but untethered from Notch control (**PMID 34862698**).
- **Functional class:** **gain of function / neomorphic transcriptional activation** — not loss of function, not dominant-negative.

**Co-occurring somatic SNVs (single WES case, Koutlas 2022, PMID 34791601):**

| Gene | Variant (as reported) | Predicted consequence | Reported classification |
|---|---|---|---|
| *PIK3CA* | c.3140A>T, p.(His1047Leu) | Missense, kinase-domain hotspot | "Disease-causing (known pathogenic)" |
| *FLT1* (VEGFR1) | c.3046A>G, p.(Arg1016Gly) | Missense | "Probably deleterious" |
| *C11orf42* | c.910G>C, p.(Ala304Pro) | Missense | "Possibly damaging / polymorphism" |
| *MT-ND4* | c.1107_1108insC, p.(Pro370fs) | Frameshift (mitochondrial) | Novel |

**ACMG/AMP classification and allele frequency.** The ACMG/AMP germline framework **does not apply** to somatic fusions. No CHE-associated variant has a gnomAD/1000 Genomes/TOPMed population frequency, because these are acquired tumour alterations absent from the germline. A dedicated ClinVar/COSMIC query for CHE-specific entries was not performed in this session; I therefore make no claim about COSMIC accession numbers.

### Modifier genes

**None identified.** The only candidate signal is the suggestion from Reljic 2025 (**PMID 40283372**) that a co-occurring *TP53* p.(Pro151Ser) accompanied a YAP1::MAML2 CHE, and from Dermawan 2023 (**PMID 36344258**) that two YAP1::MAML2 undifferentiated epithelioid neoplasms carried **concurrent RAF-kinase fusions**. Neither has been validated as a modifier of CHE severity.

### Epigenetic information

**No CHE-specific methylome, ChIP-seq, or ENCODE/Roadmap dataset exists.** A targeted PubMed search for hemangioendothelioma + methylation/epigenetics returned work on **hemangioblastoma** methylation subgroups (Woltering et al., Brain Pathol 2022;32(6):e13083, **PMID 35637626**) and infantile haemangioma cell-fate regulation (Chen et al., J Invest Dermatol 2025;145(2):266–79, **PMID 39023471**) — **not CHE**. This is a clear, nameable gap.

The one **mechanistically epigenetic** finding relevant to CHE biology is indirect: YAP-MAML2 fusions undergo **liquid–liquid phase separation** via MAML2's intrinsically disordered region, forming nuclear condensates that *"concentrate transcriptional machinery including BRD4 and MED1 while inhibiting Polycomb repressor complexes"* (Driskill 2024, **PMID 40491864**). Polycomb exclusion is a chromatin-level consequence. Separately, the **EPC1::PHC2** fusion (Perry 2017, **PMID 28731049**) joins two **chromatin-regulator** genes — EPC1 is an Enhancer-of-Polycomb/NuA4-HAT component and PHC2 a Polycomb-group PRC1 component — making that rare CHE variant intrinsically epigenetic in mechanism, though no functional study has been done.

### Chromosomal abnormalities

- **Chromosome 11 intrachromosomal rearrangement** joining 11q22.1 (*YAP1*) to 11q21 (*MAML2*), probably an **inversion** (**PMID 34791601**, **PMID 39624057**).
- **t(11;19)-type** rearrangement implied by **PTBP1 (19p13.3) :: MAML2 (11q21)** (**PMID 34862698**).
- No recurrent aneuploidy, whole-arm gain/loss, or karyotype signature has been reported. No DECIPHER/dbVar CNV association exists for CHE.

---

## 5. Environmental Information

- **Environmental factors:** None established. The only exogenous exposure linked to a CHE case is **prior therapeutic ionising radiation** in one patient who also had lymphoedema (McNab 2013, **PMID 23694827**). No CTD/TOXNET/EPA chemical association exists for this disease.
- **Lifestyle factors:** No reported association with smoking, alcohol, diet, obesity, or physical activity. No NHANES/CDC/WHO data on CHE exist (the disease is far too rare for population surveillance).
- **Infectious agents:** **Not applicable, and actively excluded.** HHV-8 (the driver of Kaposi sarcoma) is **negative** in CHE and its negativity is used diagnostically — Linos et al. report HHV8-negativity across their series (**PMID 37658696**). No bacterial, fungal or parasitic agent has been implicated.
- **Local tissue microenvironment:** **chronic lymphoedema** is the recurring local "environmental" factor (ORPHA:458758; **PMID 16778491**; **PMID 24894791**).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Step 1 — Initiating lesion.** A somatic structural rearrangement occurs in an endothelial cell (or endothelial progenitor) of dermal/subcutaneous or deep soft-tissue vasculature. In the best-characterised branch, an **intrachromosomal inversion on chromosome 11 joins *YAP1* (11q22.1) to *MAML2* (11q21)**, which **leads to** an in-frame **YAP1::MAML2** chimeric transcript. *Demonstrated* by RNA-seq and FISH (Antonescu 2020, **PMID 32991341**; Koutlas 2022, **PMID 34791601**).

> **Branch point.** Alternative initiating fusions: **PTBP1::MAML2** (**PMID 34862698**), **ARID1B::MAML2** and **ACTB::MAML2** (both MAML2 3′ partners), **YAP1::FOXR1** (YAP1 5′, different 3′ partner), **HSPG2::FGFR1** (receptor-tyrosine-kinase branch), **EPC1::PHC2** (chromatin-regulator branch) (**PMID 37658696**, **PMID 28731049**). The majority of CHE is currently **fusion-negative**, so an unidentified initiating lesion must exist for most tumours (**PMID 32991341**).

**Step 2 — Loss of the Hippo off-switch.** The YAP1::MAML2 protein **loses YAP1's C-terminal transactivation domain and, critically, the C-terminal phosphodegron**. This **results in** escape from LATS1/2-mediated phosphorylation → 14-3-3 cytoplasmic sequestration → β-TrCP-dependent proteasomal degradation. *Demonstrated* for YAP/TAZ fusions generally (Driskill 2024, **PMID 40491864**): the fusions lose *"the most C-terminal phosphodegron that normally targets phosphorylated YAP/TAZ for proteasomal degradation."* GO: **GO:0035329** (hippo signaling); **GO:0035331** (negative regulation of hippo signaling).

**Step 3 — Forced nuclear residence.** MAML2 contributes a **nuclear localisation signal**, which **leads to** constitutive nuclear enrichment of the fusion, *"bypassing normal cytoplasmic retention mechanisms"* (**PMID 40491864**). *Demonstrated.*

**Step 4 — Condensate formation.** MAML2's **intrinsically disordered region** drives **liquid–liquid phase separation**, **producing** nuclear condensates that concentrate **BRD4** and **MED1** while excluding Polycomb repressive complexes (**PMID 40491864**). *Demonstrated in model systems; not yet shown in CHE tissue.*

**Step 5 — Aberrant TEAD-dependent transcription.** Nuclear fusion protein binds **TEAD family transcription factors** through the retained YAP1 N-terminus, and MAML2's TAD **drives** a hyperactive YAP/TEAD transcriptional programme. *Demonstrated causally:* mutating the TEAD-binding site *"significantly reduced the oncogenic potential of these protein fusions to initiate brain tumors in mice"* (**PMID 40491864**). GO: **GO:0003713** (transcription coactivator activity).

**Step 6 — Endothelial proliferation and survival.** The YAP/TEAD programme **results in** sustained proliferation and apoptosis resistance. *Demonstrated:* shRNA knockdown of YAP1-MAML2 *"reduced cell proliferation and survival both in vitro and in xenograft tumor models,"* with reduced Ki-67⁺ cells and increased TUNEL⁺ apoptotic cells (Ni et al. 2024, **PMID 39624057**). GO: **GO:0001525** (angiogenesis).

**Step 7 — Formation of a morphologically heterogeneous vascular neoplasm.** Clonal YAP/TEAD-driven endothelium **generates** the characteristic admixture of retiform, epithelioid, spindle-cell, cavernous and angiosarcoma-like architectures. *Inferred* — no study has shown that all morphologic components within one CHE share the same fusion clone, though the shared YAP1::MAML2 fusion across CHE and RHE supports a single-clone, plastic-phenotype model (*"represent a morphologic continuum"*, **PMID 32991341**).

**Step 8 — Clinical manifestation.** Infiltrative, poorly circumscribed dermal/subcutaneous growth **produces** a slowly enlarging reddish-blue nodule or plaque; infiltrative margins **cause** the characteristic high local recurrence rate after excision; rarely, vascular/lymphatic invasion **leads to** nodal or distant metastasis.

**Step 9 — Neuroendocrine branch (aggressive variant).** **PTBP1::MAML2** (or ARID1B::MAML2, YAP1::FOXR1, EPC1::PHC2) **is associated with** aberrant neuroendocrine marker expression (synaptophysin ± others) and a more aggressive course with metastasis (**PMID 28731049**, **PMID 34862698**, **PMID 37658696**). ⚠️ **The mechanistic link from fusion to neuroendocrine marker expression has not been demonstrated** — the association is correlative. Dermawan et al. speculate the chimera loses NOTCH-binding capacity while *"potentially enhancing YAP/TAZ nuclear localization"* (**PMID 34862698**); this is explicitly hypothesis, not data. Relevant GO: **GO:0007219** (Notch signaling pathway).

**Step 10 — Cooperating events (one case).** *PIK3CA* p.H1047L **activates** PI3K–AKT signalling; *FLT1* p.R1016G may, per the authors' hypothesis, *"allow VEGFR-1 to directly induce lymphangiogenesis by binding to VEGF-C and/or -D"*; *MT-ND4* frameshift may alter ROS/NOX1 and thereby *"proliferation, angiogenesis and/or inhibition of apoptosis"* (**PMID 34791601**). *All three are author-proposed mechanisms from a single case — inferred, not demonstrated.*

### Component mechanisms (checklist coverage)

- **Molecular pathways:** **Hippo–YAP/TEAD** (primary; GO:0035329); **Notch** (hijacked co-activator; GO:0007219); **PI3K–AKT** (one case, PIK3CA H1047L); **FGFR** (HSPG2::FGFR1 case); **VEGF/VEGFR1** (FLT1 variant). KEGG/Reactome identifiers were not queried in this session.
- **Cellular processes:** cell-cycle/proliferative drive, apoptosis evasion (Ki-67 ↑, TUNEL ↓ with fusion present — **PMID 39624057**), endothelial differentiation and angiogenesis (**GO:0001525**), **GO:0060853** (Notch signaling pathway involved in arterial endothelial cell fate commitment) is a plausible but untested node.
- **Protein dysfunction:** neomorphic **gain of function** via chimeric domain fusion; loss of the degron is a **regulatory** loss, not a catalytic one. No misfolding or aggregation; the condensate behaviour is a *functional* phase transition, not pathological aggregation.
- **Metabolic changes:** none characterised in CHE. The single *MT-ND4* frameshift (complex I subunit) raises the possibility of altered oxidative phosphorylation/ROS, but no metabolomic study exists.
- **Immune system involvement:** no autoimmunity, immunodeficiency or chronic inflammation implicated. One patient had concurrent **pyoderma gangrenosum** (**PMID 42983797**) — an isolated observation of unknown significance.
- **Tissue damage mechanisms:** direct **local infiltration** of dermis/subcutis and, in bone, **osteolytic destruction with cortical breach and reactive osteosclerosis** (**PMID 37620851**); mass effect (spinal cord compression, tamponade); necrosis is rarely documented (**PMID 24894791**).
- **Biochemical abnormalities:** no enzyme deficiency, receptor defect or channelopathy.
- **Molecular profiling:** **Transcriptomics** — targeted RNA-seq fusion panels only; no CHE expression atlas, no GEO series specific to CHE. **Proteomics/metabolomics/lipidomics** — none. **Single-cell / spatial transcriptomics** — **none performed on CHE**. **Multi-omics** — only the single WES+FISH case (**PMID 34791601**). **Functional genomics screens** — no CHE-derived cell line exists in DepMap; the functional work uses surrogate YAP1-MAML2⁺ lines (see §15).

### Cell types and anatomical structures

Involved cell types: **CL:0000115** (endothelial cell), **CL:0000071** (blood vessel endothelial cell), **CL:0002139** (endothelial cell of vascular tree); lymphatic lineage **CL:0002138** (endothelial cell of lymphatic vessel) is implicated by the lymphoedema association and by the canine comparative case, which was PROX-1⁺ (**PMID 34746271**), though D2-40 is "typically negative" in human CHE (**PMID 24894791**).

---

## 7. Anatomical Structures Affected

### Organ level

**Primary sites** — pooled from 105 cases (Reljic 2025, **PMID 40283372**):

| Site | % |
|---|---|
| Lower extremities (incl. hip) | **30.48%** |
| Face, head and neck | **20.95%** |
| Upper extremities | **18.10%** |
| Mediastinum | **7.62%** |
| Abdominal organs | **7.62%** |
| Vertebral / paravertebral | **6.71%** |
| Abdominal wall / cavity | 3.81% |
| Pelvis | 1.90% |
| Thorax | 1.90% |
| Back | 1.90% |

An earlier pooled review of 52 cases found extremities 27/52, head/neck 13/52, with rare visceral sites (spleen 1, liver 2, kidney 1) (Li et al., Medicine 2021;100(21):e25846, **PMID 34032697**).

**Documented "first case" visceral/unusual sites** (each a single published report): **right ventricle** (**PMID 35486043**), **right atrium** (**PMID 42816802**), **dura/intracranial, interhemispheric fissure** (**PMID 38468685**), **base of tongue** (**PMID 40453626**), **oral/mandibular vestibular mucosa** (**PMID 34791601**), **spleen with hepatic, pulmonary and bone metastases** (**PMID 34032697**; **PMID 40283372**), **liver in a 9-month-old** (**PMID 37771304**), **cervical spine** (**PMID 36494779**), **lumbar L5 vertebra** (**PMID 40951352**), **pubis / ilium / thoracic vertebrae** (**PMID 37620851**), **chest wall with intraspinal extension** (**PMID 34837560**), **brachial plexus** (**PMID 37658696**).

**Secondary (metastatic) organ involvement:** Perry et al. documented metastases to **bone, lung, liver and brain** in 4 of 11 neuroendocrine cases (**PMID 28731049**). Stojsic's cutaneous review recorded metastases to **lymph nodes, liver, lungs and bone** in 3/18 followed cases (**PMID 24894791**). Dermawan's case 1 had **lung** metastasis (**PMID 34862698**).

**Body systems:** primarily **cardiovascular/lymphatic (vascular)** and **integumentary**; secondarily musculoskeletal, respiratory, digestive/hepatobiliary, and (rarely) nervous.

**UBERON terms:** **UBERON:0000014** (zone of skin); **UBERON:0002067** (dermis); **UBERON:0002072** (hypodermis); **UBERON:0002190** (subcutaneous adipose tissue); **UBERON:0000029** (lymph node); **UBERON:0002106** (spleen); **UBERON:0003728** (mediastinum).

### Tissue and cell level

- **Tissue types:** vascular/connective tissue of the **dermis and subcutis**, deep soft tissue, bone, and visceral parenchyma.
- **Cell populations:** neoplastic **endothelial cells** (**CL:0000115**, **CL:0000071**, **CL:0002139**), including the characteristic **"hobnail"/matchstick** endothelium of retiform areas and **epithelioid** endothelium of EHE-like areas (**PMID 10716148**, **PMID 34791601**). **Pericytes** are a reactive, non-neoplastic component — Linos et al. found SMA positivity confined to pericytes in 2/3 cases (**PMID 37658696**). Possible **lymphatic endothelial** participation (**CL:0002138**) given the lymphoedema association and PROX-1 positivity in the canine analogue (**PMID 34746271**).

### Subcellular level

The disease mechanism is **nuclear**. The fusion oncoprotein is constitutively nuclear (**PMID 40491864**) and acts in **nuclear condensates**. Relevant GO Cellular Component terms were not individually queried this session; I decline to assert CURIEs I did not look up. Functionally relevant compartments: nucleus (fusion protein, TEAD complexes), cytoplasm (site of normal 14-3-3 sequestration that the fusion escapes), mitochondrion (the single *MT-ND4* case, **PMID 34791601**).

### Localisation and lateralisation

Typically **unilateral and solitary**, centred on distal extremities. **Multifocal/multicentric** disease occurs and is a recognised adverse feature: Dermawan's case 1 had "multifocal right neck involvement" (**PMID 34862698**); Tronnier's lymphoedema case was multifocal (**PMID 16778491**); Reljic et al. note that multicentric disease "complicates complete excision and increases recurrence risk" (**PMID 40283372**).

---

## 8. Temporal Development

### Onset

- **Age:** congenital to 80 years. Median **42 years** (n=105, range 9 months–80 years) (**PMID 40283372**); mean 42.5 years (range 0–78) in the earlier 52-case pool (**PMID 34032697**); mean 39 years (range 8–75) for cutaneous cases (**PMID 24894791**); median 39.5 years in the original 8-case series (**PMID 10716148**). **Congenital onset is documented** (**PMID 12028155**; 3/22 cutaneous cases present from birth, **PMID 24894791**).
- **Pattern:** **insidious and chronic**. The mean interval from first notice to surgery in cutaneous CHE was **16 years** (**PMID 24894791**). Acute presentations occur only when a critical structure is involved — e.g. cardiac tamponade (**PMID 42816802**).

### Progression

- **No AJCC/WHO stage system is specific to CHE.** Soft-tissue sarcoma staging is not validated for intermediate-grade hemangioendotheliomas, and I found no CHE staging schema.
- **Rate:** slow and variable. Local recurrences develop "from several months to 4 years post-treatment" (**PMID 24894791**); one ACTB::MAML2 mediastinal CHE recurred at **40 months** (**PMID 37658696**); a patient with manubrial CHE developed new iliac and vertebral lesions **10 years** after initial resection (**PMID 37620851**).
- **Course pattern:** **relapsing/recurrent** rather than steadily progressive. Median **recurrence-free survival 48 months (95% CI 7.3–88.7)**, based on 68 evaluable cases with 23 events (**PMID 40283372**).
- **Duration:** effectively **chronic/lifelong** risk; long-term surveillance is universally recommended.

### Patterns

- **Remission:** **treatment-induced only**. No spontaneous regression of CHE has been reported (in explicit contrast to infantile haemangioma). Complete remission follows margin-negative excision in most cases — 42.86% of pooled cases were recurrence-free (**PMID 40283372**).
- **Critical intervention windows:** the operative window at **first presentation** is decisive — complete excision with negative margins is the single modifiable determinant. Khanna et al. state: *"Surgical resection with negative margins is the primary treatment modality"* (**PMID 40453626**). Reljic et al. recommend follow-up *at 6 months post-surgery, then as clinically indicated*, with closer surveillance for deep/infiltrative, multifocal, or recurrent/metastatic disease (**PMID 40283372**).

---

## 9. Inheritance and Population

### Epidemiology

- **Prevalence:** **<1 per 1,000,000** (ORPHA:458758). Orphanet's point prevalence estimate was based on **39 published cases** as of its January 2019 data snapshot.
- **Incidence:** **not estimable.** No registry captures CHE separately; no SEER, GBD or national-registry incidence figure exists.
- **Cumulative published burden:** **105 cases across 59 publications (2000–2024)** in the most recent systematic review (**PMID 40283372**); 52 cases in a 2021 pooled review (**PMID 34032697**); 26 cases in 2013 (**PMID 23694827**); 22 cutaneous cases in 2014 (**PMID 24894791**); 8 in the original 2000 series (**PMID 10716148**). A PubMed title/abstract search for "composite hemangioendothelioma" in this session returned **71 indexed records**, confirming the extreme rarity.

### For genetic etiology — **not applicable**

| Parameter | Status |
|---|---|
| Inheritance pattern | **Not applicable** — somatic, sporadic |
| Penetrance | **Not applicable** |
| Expressivity | **Not applicable** (morphologic *heterogeneity* within a tumour is histologic, not genetic expressivity) |
| Genetic anticipation | **Not applicable** — no repeat expansion |
| Germline mosaicism | **Not reported**. Note that Maffucci syndrome (one associated case, **PMID 17895759**) is itself a mosaic condition |
| Founder effects | **None reported** |
| Consanguinity | **No role** |
| Carrier frequency | **Not applicable** |

### Population demographics

- **Sex ratio:** mild **female predominance**. In the 105-case pool: **56 F (53.3%) : 49 M (46.7%)**, ≈0.88:1 M:F (**PMID 40283372**). In the 52-case pool: 30/52 female (**PMID 34032697**). The cutaneous-only subset is more strongly female-skewed: **F:M = 2.7:1** (**PMID 24894791**). The neuroendocrine subset is roughly balanced (5 M : 6 F, **PMID 28731049**).
- **Fusion-stratified demographics:** Antonescu et al. found that *YAP1-MAML2*-positive **CHE** arose preferentially **in female children at acral sites**, whereas *YAP1-MAML2*-positive **RHE** showed "a predilection for men and lower limbs," and **fusion-negative cases presented in adults** with broader anatomic distribution (**PMID 32991341**, as summarised in **PMID 34958509**). This is the single most important genotype–demographic correlation in the disease.
- **Ethnic/geographic distribution:** **no evidence of any ethnic predisposition or geographic clustering.** Reported cases span East Asia, South Asia, Europe, North America, South America and Australasia. The apparent geographic distribution reflects publication patterns, not biology. No variant shows geographic restriction.
- **Age distribution:** broad, median ~42 years, with a congenital/paediatric tail and cases into the ninth decade. The **neuroendocrine variant skews older in some series** (ages 9–55, median 47 in Perry's series, **PMID 28731049**; but 70 and 71 years in Dermawan's two PTBP1::MAML2 cases, **PMID 34862698**).

---

## 10. Diagnostics

**Diagnosis is histopathological.** There is no screening test, no blood biomarker, and no non-invasive confirmatory modality.

### Clinical tests

**Laboratory tests.** No specific laboratory abnormality. Li et al. concluded: *"Due to the lack of specificity of clinical features and laboratory tests, it is necessary to combine imaging features and pathological findings to make a correct diagnosis"* (**PMID 34032697**). Non-specific findings reported include thrombocytopenia (62 ×10⁹/L) in splenic CHE (**PMID 34032697**).

**Biomarkers.** No circulating or soluble biomarker exists. No FDA-qualified biomarker. Tissue-based immunophenotype serves the biomarker role (below).

**Imaging.**

- **CT:** heterogeneous, contrast-enhancing soft-tissue mass(es), ± lobulation, ± calcification, ± lymphadenopathy. In the splenic case, *"multiple round-like and irregular mixed density masses in the enlarged spleen"* with *"massive and cloud-like calcifications,"* largest 152×85×132 mm (**PMID 34032697**). In bone: **osteolytic destruction with cortical breach, soft-tissue mass and reactive osteosclerosis** (**PMID 37620851**).
- **MRI:** in bone CHE, **high T2 signal, iso-intense T1, inhomogeneous contrast enhancement** (case 1); heterogeneous T2/T1 with central low and peripheral high signal (case 2) (**PMID 37620851**). Splenic lesions have been described as nodular hypointense on both T1 and T2 relative to normal spleen.
- **PET-CT (¹⁸F-FDG):** modestly avid — **SUVmax 5.0 and 4.9** in the two bone cases, 5.9 in a prior manubrial case (**PMID 37620851**). Useful for staging and surveillance given metastatic potential; a postoperative PET-CT showed no residual/metastatic disease in the atrial case (**PMID 42816802**).
- **Echocardiography:** diagnostic in cardiac CHE (right atrial mass + tamponade physiology) (**PMID 42816802**); the right-ventricular case showed a 13.3 × 14.2 mm mass (**PMID 35486043**).
- **SPECT bone scan:** detected widespread bone metastases in the splenic case (**PMID 34032697**).

I could not retrieve Radiopaedia's CHE article (HTTP 402); imaging statements above come from primary case reports.

**Functional tests / electrophysiology:** no role.

**Biopsy, histopathology and immunohistochemistry — the diagnostic cornerstone.**

*Microscopic criteria:* at least **two morphologically distinct vascular components** intimately admixed. Linos et al.: all tumours showed an *"admixture of at least two architectural patterns"* drawn from retiform hemangioendothelioma, haemangioma, epithelioid hemangioendothelioma and angiosarcoma-like areas (**PMID 37658696**). Retiform areas show *"elongated, retiform vascular channels lined by hyperchromatic 'hobnail' endothelial cells"* (**PMID 28731049**) / *"arborizing vascular channels lined by endothelial cells with a hobnail morphology"* (**PMID 32991341**). Component frequencies in cutaneous CHE: retiform 91%, epithelioid 86%, spindle-cell haemangioma 67%, angiosarcoma-like 54.5% (**PMID 24894791**). Kaposiform and cavernous components also occur (**PMID 37620851**).

*Mitoses and proliferation:* mitotic activity is concentrated in angiosarcomatous areas, "ranging from few to 10 per 10 high-power fields"; necrosis is rare (**PMID 24894791**). Ki-67 varies markedly **by component within the same tumour**: 21% in angiosarcomatous areas vs 1.2% in retiform areas vs 0% in sinusoidal haemangioma areas (**PMID 24894791**) — an important sampling caveat. Reported whole-tumour Ki-67 indices: 5%, 10% (bone cases, **PMID 37620851**), 20% (splenic, **PMID 34032697**), ~25% (splenic index case, **PMID 40283372**).

*Immunohistochemistry — positive:*

| Marker | Finding |
|---|---|
| **CD31** | Positive (3/3 in Linos series, **PMID 37658696**); near-universal |
| **ERG** | Positive (4/4, **PMID 37658696**) |
| **CD34** | Frequently positive; **32% of pooled cases were CD34-negative** despite CD31/ERG positivity (**PMID 40283372**) |
| **FLI-1** | Positive (**PMID 28731049**, **PMID 34032697**) |
| **Factor VIII–related antigen (vWF)** | Positive (**PMID 24894791**, **PMID 34032697**) |
| **Synaptophysin** | **Positive in the neuroendocrine variant** — universal in Perry's 11 cases (**PMID 28731049**); "patchy" in 2/3 of Linos's cases (**PMID 37658696**); diffuse and strong in the thoracic case (**PMID 34837560**) |
| **SMA** | Positive in **pericytes only** (2/3, **PMID 37658696**) |
| **Vimentin** | Positive (**PMID 40283372**) |

**Triple positivity for CD31, CD34 and ERG was present in 68%** of cases with complete data (n=25) (**PMID 40283372**).

*Immunohistochemistry — negative (diagnostically important):* **HHV-8, CAMTA1, TFE3, SOX10, desmin** (**PMID 37658696**); **AE1/AE3** and **TFE-3** (**PMID 34032697**); **D2-40** typically negative (**PMID 24894791**); **chromogranin and CD56 negative** even when synaptophysin is strongly positive (**PMID 34837560**) — i.e. the neuroendocrine phenotype is usually **synaptophysin-restricted**.

*Ancillary IHC surrogate for fusion status:* **loss of YAP1 C-terminus (YAP1-CT) staining** marks YAP1-rearranged tumours. Torrence & Antonescu state: *"Loss of YAP1 C-terminus has been shown to be a reliable immunohistochemical marker in vascular tumors harboring YAP1 gene fusions, including CHE and RHE"* (**PMID 34958509**). The assay was developed by Anderson, Fletcher & Hornick across 78 vascular tumours (Mod Pathol 2021;34(11):2036–42, **PMID 34148063**), who reported that *"loss of YAP1-CT expression appears to be associated with good sensitivity and specificity for EHE variant with YAP1-TFE3 fusion"* and may also aid diagnosis of other YAP1-related neoplasms. ⚠️ The precise sensitivity/specificity figures for **CHE specifically** could not be retrieved (publisher paywall, HTTP 403).

### Genetic testing

**Recommended approach.** Somatic tumour testing only — **germline testing has no role**.

| Modality | Utility in CHE |
|---|---|
| **Targeted RNA-sequencing fusion panel** | **Highest yield and the current standard.** All CHE fusions reported to date were discovered or confirmed by RNA-based fusion panels (**PMID 32991341**, **PMID 34862698**, **PMID 37658696**). Dermawan et al. used *"a next-generation sequencing fusion panel"* to confirm the in-frame PTBP1 exon 10–MAML2 exon 2 junction |
| **FISH (break-apart)** | Useful second-line for **YAP1** and **MAML2**; detected the rearrangement and suggested an inversion mechanism in the oral case (**PMID 34791601**). Note the inversion produces a **small gap rather than clean split signals** — a known interpretive pitfall |
| **YAP1-CT immunohistochemistry** | Cheap, rapid surrogate for YAP1 rearrangement (**PMID 34958509**, **PMID 34148063**) |
| **WES** | Research-grade; used once, yielding PIK3CA/FLT1/MT-ND4 variants (**PMID 34791601**). Not standard of care |
| **WGS** | No reported CHE application |
| **Single-gene testing** | Not useful — the partner is unpredictable |
| **Chromosomal microarray** | **Not useful** — balanced inversions/translocations are invisible to CMA |
| **Karyotyping** | Not reported; impractical on FFPE |
| **mtDNA testing** | No clinical role (the *MT-ND4* finding is a single-case research observation) |
| **Repeat-expansion testing** | **Not applicable** |

### Omics-based diagnostics

- **RNA-seq:** the workhorse (above).
- **Proteomics / metabolomics / epigenomics / liquid biopsy:** **none reported for CHE.** No CHE methylation classifier exists, in contrast to CNS tumours. No ctDNA assay.

### Clinical criteria and differential diagnosis

**No formal diagnostic criteria (no DSM/society guideline).** Diagnosis = morphology (≥2 distinct vascular components) + endothelial immunophenotype + exclusion of mimics, ± fusion confirmation.

**Differential diagnosis** (distinguishing features, each from a retrieved source):

| Mimic | Distinguishing feature |
|---|---|
| **Angiosarcoma** | The single most important and most dangerous misdiagnosis. CHE *"is often mistaken for angiosarcoma"*; the original paper is subtitled *"a complex, low-grade vascular lesion mimicking angiosarcoma"* (**PMID 10716148**). CHE contains angiosarcoma-like areas but *"the common presence of an apparently angiosarcomatous component was not associated with a worse prognosis as expected in conventional angiosarcoma"* (**PMID 24894791**). Reljic et al. warn against *"overtreatment due to misdiagnosis as more aggressive neoplasms"* (**PMID 40283372**) |
| **Epithelioid hemangioendothelioma (EHE)** | **CAMTA1 positive** (WWTR1::CAMTA1 in >90%) or **TFE3 positive** (YAP1::TFE3 variant); CHE is CAMTA1- and TFE3-negative (**PMID 37658696**; NCIT:C177552/C177553) |
| **Retiform hemangioendothelioma** | Shares YAP1::MAML2; distinguished by having a **single** architectural pattern. These likely sit on one continuum (**PMID 32991341**) |
| **Kaposi sarcoma** | **HHV-8 positive**; CHE is HHV8-negative (**PMID 37658696**) |
| **Pseudomyogenic hemangioendothelioma** | FOSB rearrangement; FOSB translocation was negative in bone CHE case 2 (**PMID 37620851**) |
| **Kaposiform hemangioendothelioma** | Distinct entity (NCIT:C27510), though kaposiform areas can occur *within* CHE (**PMID 37620851**, **PMID 36494779**) |
| **Vascular neoplasms with NFATC1/C2 alterations** | Newly described bone-predominant entity with "variable architecture, epithelioid phenotype, and cytologic atypia" (Dashti et al., Am J Surg Pathol 2024;48(4):487–96, **PMID 38189436**) — a key new mimic for bone CHE |
| **MAML2-rearranged undifferentiated epithelioid neoplasms** | Share YAP1::MAML2 but lack vascular differentiation; deep soft tissue/retroperitoneum; more aggressive (3/4 metastasised) (**PMID 36344258**) |
| **Metastatic carcinoma / neuroendocrine carcinoma** | The synaptophysin⁺ CHE variant is a serious trap; CD31/ERG positivity and AE1/AE3 negativity resolve it (**PMID 34032697**, **PMID 28731049**) |
| **Acute megakaryoblastic leukaemia / myeloid sarcoma** | **Newly described pitfall:** Altay et al. (Ann Diagn Pathol 2026, **PMID 42664755**) report a case of AMKL **misdiagnosed as composite hemangioendothelioma**, concluding *"ERG/CD31 co-expression in AMKL and, to a lesser extent, MS constitutes an under-recognized pitfall mimicking vascular neoplasms"* |
| **Mesothelioma** | Initial pleural cytology in Ishida's case suggested mesothelioma (**PMID 42983797**) |

### Screening

**No screening exists or is justified.** There is no newborn screening, no carrier screening, no cascade testing, and no population screening for CHE — the disease is sporadic, somatic, and has a prevalence <1/1,000,000.

---

## 11. Outcome / Prognosis

### Survival and mortality

| Metric | Value | Source |
|---|---|---|
| **Median recurrence-free survival** | **48 months (95% CI 7.3–88.7)**, n=68 evaluable, 23 events | Reljic 2025, **PMID 40283372** |
| **Recurrence-free at last follow-up** | **42.86%** (45/105) | **PMID 40283372** |
| **Local recurrence ± metastasis** | **15.24%** (16/105) | **PMID 40283372** |
| **Alive with disease** | 6.67% | **PMID 40283372** |
| **Disease-specific mortality (pooled)** | **1.90%** (2/105) | **PMID 40283372** |
| **Outcome data unavailable** | 30.48% | **PMID 40283372** |
| **Cutaneous subset: recurrence or residual** | **39%** (7/18 with follow-up) | **PMID 24894791** |
| **Cutaneous subset: metastasis** | **17%** (3/18) | **PMID 24894791** |
| **Cutaneous subset: combined recurrence/metastasis** | **55.5%** | **PMID 24894791** |
| **Neuroendocrine variant: metastasis** | **4/11 (36%)** — bone, lung, liver, brain; **1 death** | Perry 2017, **PMID 28731049** |

**5-year and 10-year survival figures do not exist** — there is no CHE cohort with standardised actuarial follow-up. No SEER or registry data.

**An important evolution in the evidence:** the 2015 review by Shang Leen, Fisher & Thway stated that in CHE, "systemic spread remains uncommon and **fatalities have not been documented**" (Adv Anat Pathol 2015;22(4):254–9, **PMID 26050262**). This is **no longer accurate**: Perry et al. reported one death in the neuroendocrine subset in 2017 (**PMID 28731049**), Reljic et al. recorded two disease-related deaths among 105 pooled cases in 2025 (**PMID 40283372**), and Ishida et al. reported death from progressive respiratory failure in 2026 (**PMID 42983797**). Any knowledge-base entry should reflect the current position: **CHE is lethal in a small minority**.

### Morbidity and function

- Morbidity is driven by **repeated local recurrence requiring repeated surgery**, and by **site-specific functional loss** — amputation for congenital forearm CHE (**PMID 12028155**), cervical myelopathy requiring decompression and fusion (**PMID 36494779**), chest-wall resection with spinal fusion T9–L1 (**PMID 34837560**), splenectomy (**PMID 34032697**).
- **No GBD, WHO or ICF disability data exist for CHE.**
- **No validated QoL instrument has been applied to CHE** (EQ-5D, SF-36, PROMIS — none). Explicit gap.

### Complications

Local recurrence; regional nodal metastasis; distant metastasis to bone, lung, liver and brain; malignant pleural effusion (**PMID 42983797**); cardiac tamponade (**PMID 42816802**); spinal cord compression (**PMID 36494779**); pathological bone destruction (**PMID 37620851**).

### Recovery potential

Good with complete excision — the 21-year-old with pubic CHE had **no recurrence or metastasis at 5 years** after radical resection (**PMID 37620851**); the congenital forearm case was **disease-free at 7 years** post-amputation (**PMID 12028155**); the oral case was **tumour-free at 24 months** (**PMID 34791601**). Without complete excision, recurrence is the norm.

### Prognostic factors

**Adverse:**
1. **Neuroendocrine (synaptophysin⁺) differentiation** — the strongest reported adverse feature. Perry et al. concluded this subset demonstrates *"more aggressive behavior"* (**PMID 28731049**); Miyamoto et al. state *"neuroendocrine marker expression in composite hemangioendothelioma is considered as relevant to the aggressive potentiality"* (**PMID 34837560**); Sahu et al. emphasise that *"neuroendocrine marker expression"* may predict local recurrence and metastasis (Am J Dermatopathol 2025;47(3):206–10, **PMID 39660945**).
2. **PTBP1::MAML2 fusion** — segregates with the neuroendocrine, aggressive phenotype (**PMID 34862698**, **PMID 28731049**, **PMID 38861371**).
3. **Visceral/deep location** — the neuroendocrine variant has "a predilection for visceral locations and being associated with an aggressive clinical course."
4. **Deep, infiltrative tumours with unclear margins** and **multicentric/multifocal disease** (**PMID 40283372**).

**Not prognostic:**
- **Anatomic limb vs non-limb site:** no significant difference in recurrence-free survival (**p = 0.700**) (**PMID 40283372**).
- **Presence of an angiosarcoma-like component:** *"not associated with a worse prognosis as expected in conventional angiosarcoma"* (**PMID 24894791**).

**Prognostic biomarkers:** **synaptophysin IHC** is the only practically useful one. **YAP1-CT loss** identifies fusion status but has not been shown to be prognostic. Ki-67 is confounded by intratumoural component heterogeneity (**PMID 24894791**).

---

## 12. Treatment

**There is no clinical practice guideline, no NCCN pathway, and no randomised trial for CHE.** All recommendations below are derived from case series and systematic review.

### Surgical and interventional — first-line

**Complete surgical excision with negative margins is the standard of care.** Deng & Li: *"complete surgical resection is the conventional treatment"* (**PMID 37620851**). Khanna et al.: *"Surgical resection with negative margins is the primary treatment modality, while radiotherapy may be considered in certain cases"* (**PMID 40453626**).

Pooled treatment modalities (n=105) (**PMID 40283372**):

| Modality | % |
|---|---|
| **Surgery alone** | **60.95%** |
| Surgery + radiotherapy | 6.67% |
| Surgery + chemoradiotherapy | 4.76% |
| Biopsy only | 3.81% |
| Other/various | ~4% |
| Not reported | 20% |

Reported surgical approaches include wide local excision, radical resection, amputation (**PMID 12028155**), splenectomy (**PMID 34032697**), cardiopulmonary-bypass tumour excision with autologous pericardial patch reconstruction (**PMID 42816802**), posterior laminectomy + posterolateral thoracotomy + en-bloc chest-wall resection with GORE-TEX reconstruction and T9–L1 spinal fusion (**PMID 34837560**), and posterior cervical decompression and fusion (**PMID 36494779**).

**NCIT suggestions:** **NCIT:C94441** (Wide Local Excision); **NCIT:C158758** (Resection); **NCIT:C154430** (Definitive Surgical Resection); **NCIT:C146855** (Salvage Surgery).

### Radiotherapy

Increasingly supported for unresectable or margin-positive disease:
- Zhang et al. (Front Oncol 2025, **PMID 40951352**): a 75-year-old man with L5 vertebral CHE not amenable to complete resection received **60 Gy in 30 fractions**; *"The patient has been followed up for a period of 20 months with no evidence of recurrence."*
- Miyamoto et al.: adjuvant **split-course radiotherapy, 50 Gy total** to the right lateral T9–L1 region after en-bloc resection; no recurrence at 12 months (**PMID 34837560**).
- Nakamura et al.: cervical decompression/fusion **plus radiotherapy** gave "a good outcome" with no recurrence over 21 months (**PMID 36494779**).
- In the pooled review, **all patients receiving surgery + radiotherapy with available outcome data remained recurrence-free**, whereas surgery + chemotherapy showed inconsistent results (2/4 recurred) (**PMID 40283372**). ⚠️ Small numbers and selection bias; this is hypothesis-generating, not evidence of superiority.

**NCIT:** **NCIT:C15313** (Radiation Therapy); **NCIT:C15751** (External Beam Radiation Therapy).

### Pharmacotherapy

**No drug is approved for CHE.** Reported agents:

| Agent | Class / MoA | Evidence in CHE |
|---|---|---|
| **Sirolimus** (**NCIT:C1212**; **CHEBI:9168**) | mTOR inhibitor | Thongngam et al. (World J Clin Pediatr 2026, **PMID 42626166**): 10-year single-institution series of 11 children with vascular anomalies **including one composite hemangioendothelioma**; **90.9% achieved partial response**, one stable disease; all alive at median 30 months. *"Sirolimus-related adverse events occurred in four patients, with proteinuria being the most common."* Supports use for refractory/unresectable disease |
| **Pazopanib** (**NCIT:C74547**; **CHEBI:71219**) | Multitargeted VEGFR/PDGFR/KIT tyrosine-kinase inhibitor | Ishida et al. (Intern Med 2026, **PMID 42983797**): 40-year-old man with advanced CHE and malignant pleural effusion; pazopanib gave **radiologically stable disease for 5 months** before death from progressive respiratory failure. Authors concluded there is *"limited therapeutic impact on advanced CHE with malignant pleural effusions"* |
| **Doxorubicin** | Anthracycline | Used post-amputation in the canine CHE-like case (**PMID 34746271**); recurrence at 7 months |
| **Thalidomide + immunotherapy** | Anti-angiogenic + checkpoint blockade | Dermawan case 1 (70M, multifocal neck CHE with lung metastasis) "received immunotherapy and thalidomide; alive at one year with stable disease" (**PMID 34862698**) |
| **Interferon, CO₂ laser, electron-beam therapy** | Historical modalities | Reported among cutaneous cases (**PMID 24894791**) |
| Adjuvant chemotherapy (unspecified) | — | Administered after atrial resection; no recurrence at 6 months (**PMID 42816802**) |

**Pharmacogenomics:** no PharmGKB/CPIC guidance applies to CHE. No genotype-guided dosing.

### Advanced therapeutics

- **Gene therapy, cell therapy, CAR-T, RNA-based therapies:** **none exist or are in development for CHE.**
- **Targeted therapy — the most promising direction.** The YAP1::MAML2 fusion creates a direct, druggable dependency on the **YAP–TEAD** interaction. Driskill et al. list the targeting strategies: **TEAD–YAP interaction inhibition (verteporfin, TEAD palmitoylation inhibitors)**, **BRD4 inhibition (JQ1)**, and **MEK inhibition** (**PMID 40491864**). Ni et al. provided preclinical proof: both **verteporfin** and **CA3** *"blocked the proliferation of ES-2 cells in a dose-dependent manner"*, and the YAP1-MAML2 fusion is *"a critical driver of oncogenesis and a promising therapeutic target for cancers harboring the YM fusion"* (**PMID 39624057**).
- **Clinical translation (adjacent, not CHE-specific):**
  - **NCT04665206** — *"Phase I/II, Multi-Center, Open-Label Study of VT3989, Alone or in Combination, in Patients With Locally Advanced or Metastatic Solid Tumors"* (Vivace Therapeutics; recruiting; started 24 March 2021; ~474 participants; primary completion Nov 2029). Conditions include **epithelioid hemangioendothelioma**. VT3989 is an oral TEAD palmitoylation inhibitor. First-in-human results: Yap et al., Nat Med 2025;31(12):4281–90 (**PMID 41111090**) — 172 patients (135 mesothelioma), *"a favorable safety profile with mostly grade 1-2 toxicities"* (proteinuria, peripheral oedema, reversible with dose adjustment); 32% response rate and 86% disease control in optimally dosed mesothelioma, providing *"early clinical proof of concept for effectively drugging the Hippo-YAP-TEAD pathway."*
  - **NCT05228015** — IK-930 (oral TEAD inhibitor, Ikena Oncology), enrolling **YAP1 or TAZ gene fusions**, NF2-deficient tumours and EHE. **Status: terminated.**
  
  ⚠️ **Neither trial lists composite hemangioendothelioma as an eligible condition.** The rationale for extending TEAD inhibition to YAP1::MAML2-positive CHE is biologically strong but **clinically untested**; no CHE patient has been reported to receive a TEAD inhibitor.

- **Immunotherapy:** one anecdotal use with thalidomide (**PMID 34862698**). No checkpoint-inhibitor trial in CHE.

### Supportive and rehabilitative care

Not systematically described. Reported: pericardial drainage for tamponade (**PMID 42816802**); chest-wall reconstruction and early mobilisation (independent ambulation POD1, **PMID 34837560**); decompressive surgery for myelopathy (**PMID 36494779**); analgesia for bone pain. No CHE-specific rehabilitation protocol exists.

### Treatment strategy / algorithm (synthesised from the above)

1. **Biopsy → expert soft-tissue pathology review** (to avoid the angiosarcoma, EHE and AMKL traps).
2. **Immunophenotype:** CD31/ERG/CD34 + synaptophysin + exclusion panel (HHV8, CAMTA1, TFE3, FOSB, keratins).
3. **Fusion testing by RNA-seq panel** (± YAP1-CT IHC, ± YAP1/MAML2 FISH) — for diagnostic confirmation, differential diagnosis, and future trial eligibility.
4. **Staging imaging** (CT ± MRI ± FDG PET-CT), given metastatic potential (**PMID 37620851**).
5. **Complete surgical excision with negative margins** — first-line.
6. **Adjuvant radiotherapy** for positive/close margins, unresectable, or anatomically constrained sites (**PMID 40951352**, **PMID 34837560**, **PMID 36494779**).
7. **Systemic therapy** only for unresectable/metastatic disease — sirolimus (especially paediatric, **PMID 42626166**) or an anti-angiogenic TKI such as pazopanib (acknowledging limited benefit in advanced disease, **PMID 42983797**).
8. **Surveillance:** first follow-up at 6 months post-surgery, then as clinically indicated; **closer surveillance for high-risk CHE** — deep/infiltrative tumours, multifocal disease, recurrent/metastatic lesions, and neuroendocrine-marker-positive tumours (**PMID 40283372**).

**Personalised medicine:** the only genotype-directed opportunity today is **enrolment of YAP1-fusion-positive patients into TEAD-inhibitor trials**. The *PIK3CA* H1047L finding in one case (**PMID 34791601**) theoretically raises PI3K-inhibitor relevance but has never been acted on clinically.

---

## 13. Prevention

**No prevention exists at any level, and none is biologically plausible given a sporadic somatic driver.** I state this plainly rather than constructing recommendations the evidence does not support.

- **Primary prevention:** none. No modifiable exposure has been established. The only two reported predisposing factors — **chronic lymphoedema** (**PMID 16778491**) and **prior therapeutic radiation** (**PMID 23694827**) — are each documented in single cases; good lymphoedema management and radiation-dose stewardship are generically sensible but have **never been shown** to reduce CHE risk.
- **Secondary prevention (early detection):** no screening programme exists or is justified at a prevalence <1/1,000,000 (ORPHA:458758). The practical analogue is **prompt biopsy of a longstanding reddish-blue cutaneous nodule**, given the mean 16-year delay to surgery in cutaneous cases (**PMID 24894791**).
- **Tertiary prevention (preventing complications in affected patients):** this is where the real, evidence-supported action lies — **complete margin-negative resection** plus **structured surveillance** to detect recurrence early (**PMID 40283372**), with adjuvant radiotherapy for high-risk margins (**PMID 40951352**).
- **Immunisation:** not applicable. No infectious agent is involved; HHV-8 is specifically negative (**PMID 37658696**).
- **Genetic screening / counselling:** **not applicable.** CHE is somatic and sporadic; there is no carrier screening, no PGD, no prenatal testing, no cascade testing, and no familial risk to communicate. Genetic counselling has **no role** except to reassure families that the tumour is not heritable.
- **Risk stratification:** applies only *after* diagnosis — see prognostic factors (§11).
- **Behavioural interventions, public-health interventions, environmental interventions, prophylaxis:** none applicable.

---

## 14. Other Species / Natural Disease

### Taxonomy

- **NCBITaxon:9606** (*Homo sapiens*) — the only species with confirmed composite hemangioendothelioma. *(Note: I did not independently query NCBI Taxonomy for this CURIE this session; it is the universally used identifier for human, but treat as unverified-by-retrieval.)*

### Naturally occurring disease in other species

**CHE as such has not been formally described in any non-human species.** A PubMed search combining "composite hemangioendothelioma" with dog/canine/feline/veterinary/animal returned exactly **one** record:

> **Cook MR, Lorbach JN, White ME, Zann GJ, Cianciolo RE, Selmic LE, Wavreille V, Kisseberth WC.** "Case Report: Cutaneous Pleomorphic Lymphangiosarcoma in a Dog Exhibiting Features of Human Composite Hemangioendothelioma." *Front Vet Sci* 2021;8:666226. **PMID 34746271**. doi:10.3389/fvets.2021.666226

This describes a **10-year-old Labrador retriever** with *"an approximately 6-cm-diameter cutaneous mass caudal to the left elbow."* Histology and IHC showed **lymphangiosarcoma with composite hemangioendothelioma features**, expressing **vimentin, CD31, von Willebrand factor and PROX-1**. Treatment: **forelimb amputation + lymph node removal + doxorubicin**. **Recurrence at the amputation site at 7 months**, without systemic metastasis. The authors highlight that cytologic features *"were discordant with its true mesenchymal etiology."* This is the closest documented animal counterpart — a **phenocopy, not a confirmed species homologue**, and no fusion testing was performed.

### Breed

**NCBITaxon:9615** (*Canis lupus familiaris*) — Labrador retriever in the single case. **No VBO identifier was looked up** and no breed predisposition can be claimed from n=1.

### Orthologous genes

| Human gene (NCBI Gene) | Mouse ortholog (NCBI Gene) | Mouse chromosome |
|---|---|---|
| **YAP1** (10413) | **Yap1** (**22601**), "yes-associated protein 1" | 9 |
| **MAML2** (84441) | **Maml2** (**270118**), "mastermind like transcriptional coactivator 2" | 9 |
| **PTBP1** (5725) | **Ptbp1** (**19205**), "polypyrimidine tract binding protein 1" | 10 |

Note that **mouse *Yap1* and *Maml2* are both on chromosome 9** — syntenic with the human 11q arrangement, which is relevant to any attempt to engineer the inversion *in situ*.

### Comparative biology

- **Comparative pathology:** The best-studied comparative vascular tumour is **canine and feline haemangiosarcoma**, which shares "many genetic similarities to human angiosarcoma, including recurrently mutated driver genes, differing mutational profiles between tissues and UV mutational signature." Canine HSA is typically aggressive with high metastatic rate; feline HSA is less aggressive. HSA is estimated at **0.3–2% of all tumours** in dogs and cats, more common in dogs; in cats it occurs after age 10 with ~1.5% prevalence among non-haematopoietic tumours. Haemangiosarcomas are also reported in horses and cattle. ⚠️ These figures come from a web-search synthesis of veterinary review literature, not a primary paper I fetched; treat as indicative. **Importantly, canine/feline HSA is the comparative model for *angiosarcoma*, not for CHE** — no intermediate-grade "composite" vascular tumour category is recognised in veterinary pathology.
- **Kaposiform hemangioendothelioma** has been reported in a non-human animal species, demonstrating that hemangioendothelioma-category tumours do occur in animals, but no equivalent report exists for CHE.
- **Evolutionary conservation of mechanism:** the **Hippo–YAP–TEAD** axis is deeply conserved from *Drosophila* to mammals, and YAP1-MAML2's oncogenic activity has been demonstrated in **mouse** systems (see §15) — so the *mechanism* is highly conserved even though the *tumour phenotype* is not reported outside humans.

### Transmission

**No zoonotic potential and no cross-species transmissibility.** CHE is a non-transmissible somatic neoplasm.

---

## 15. Model Organisms

**Critical framing: there is no animal or cellular model of composite hemangioendothelioma itself.** No CHE-derived cell line exists in ATCC, Cellosaurus or DepMap; no CHE PDX; no CHE organoid; no endothelial-specific *Yap1::Maml2* mouse. Every model below studies **the fusion oncoprotein**, in non-endothelial contexts, and must be interpreted with that limitation.

### Available model systems (all fusion-directed, none CHE-specific)

| System | Type | What it shows | Source |
|---|---|---|---|
| **ES-2** (human ovarian clear-cell carcinoma, endogenously **YAP1-MAML2-positive**) | In vitro, human cell line | shRNA knockdown of YM *"reduced cell proliferation and survival both in vitro and in xenograft tumor models"*, with downregulation of YAP1/TEAD target genes | Ni et al. 2024, **PMID 39624057** |
| **ES-2 intraperitoneal xenograft in female NOD.SCID mice** (1×10⁶ cells, n=6/group) | In vivo, murine xenograft | YM knockdown reduced tumour burden, reduced Ki-67⁺ cells, increased TUNEL⁺ cells by day 17 | **PMID 39624057** |
| **RK3E cells** | In vitro, focus-formation transformation assay | Transforming activity of YM | **PMID 39624057** |
| **Heya-8** (YM-negative) | In vitro negative control | Specificity of YM dependence | **PMID 39624057** |
| **H292, H3118** (mucoepidermoid carcinoma) | In vitro | MAML2-fusion biology (CRTC1-MAML2 context) | **PMID 39624057** |
| **NIH3T3 lentivirally transduced with wtYAP1, wtMAML2 or YM** | In vitro, murine fibroblast | Transforming activity of YM in mouse 3T3 cells; pharmacologic inhibition testing | Retrieved via search summary of the YAP1-MAML2 literature |
| **RCAS/tv-a mouse model, YAP1-MAML2 delivered to p16-null newborn pup brain** | **In vivo genetically engineered mouse** | *"Expression of YAP1-MAML2 in the RCAS/tv-a mouse model induced formation of meningioma-like tumors resembling human YAP1 fusion-positive and NF2 mutant meningiomas by gene expression."* Mutating the TEAD-binding site *"significantly reduced the oncogenic potential of these protein fusions to initiate brain tumors in mice"* | Genes Dev 2022 (via **PMID 40491864** and search retrieval of the Genes Dev meningioma model) |

### Genetic model types available

**Transgenic/somatic-delivery (RCAS/tv-a)** and **lentiviral overexpression** are the only reported forms. **No knock-in of the endogenous inversion, no conditional (Cre-lox) allele, no endothelial-lineage-restricted (e.g. *Cdh5-CreERT2*) YAP1::MAML2 mouse, no humanised model, and no zebrafish, *Drosophila*, *C. elegans* or yeast model of this fusion** was retrieved. No IMPC/KOMP/EuMMCR/IMSR line specific to the fusion exists.

### Phenotype recapitulation

**Poor for CHE specifically.** The RCAS/tv-a model recapitulates **meningioma**, not a vascular tumour — because the fusion was delivered to brain progenitors, not endothelium. ES-2 xenografts recapitulate **ovarian carcinoma** growth. Thus:

- ✅ **Recapitulated:** the *molecular* phenotype — constitutive nuclear YAP/TEAD transcription, TEAD-dependence, proliferative and survival dependency, and druggability.
- ❌ **Not recapitulated:** the defining CHE features — endothelial differentiation, **multi-component architectural heterogeneity** (retiform + epithelioid + spindle-cell + angiosarcoma-like within one lesion), hobnail endothelium, acral/dermal localisation, indolent course with late local recurrence, and the **neuroendocrine (synaptophysin⁺) variant**.
- ❌ **No model at all** for PTBP1::MAML2, EPC1::PHC2, ARID1B::MAML2, ACTB::MAML2, YAP1::FOXR1 or HSPG2::FGFR1 — the fusions most associated with aggressive CHE behaviour.

### Model limitations

1. **Wrong cell of origin** — none of the models uses endothelial cells, so nothing about endothelial-specific transcriptional output or vascular morphogenesis can be studied.
2. **Overexpression artefact** — lentiviral/RCAS delivery uses non-physiological expression levels, whereas the real lesion is a single-copy inversion under the endogenous promoter.
3. **No tumour microenvironment of interest** — the lymphoedematous/dermal niche repeatedly implicated in human CHE is absent.
4. **The neuroendocrine phenotype is entirely unmodelled**, so the key prognostic feature cannot be mechanistically dissected.

### Research applications

The existing models support: (a) validating YAP/TEAD as the oncogenic dependency; (b) **preclinical drug testing** — verteporfin and CA3 *"blocked the proliferation of ES-2 cells in a dose-dependent manner"* (**PMID 39624057**); (c) structure–function mapping of the fusion (TEAD-binding-site mutants); (d) condensate/phase-separation biology (**PMID 40491864**).

### Resources

MGI, IMPC, IMSR, RGD, ZFIN, FlyBase, WormBase, Cellosaurus and DepMap can be queried for *Yap1*/*Maml2*/*Ptbp1* alleles generally, but **no CHE-annotated model is deposited in any of them**. I did not retrieve any specific MGI allele record in this session and therefore cite no MGI identifiers.

---

## Summary of Evidence Gaps (explicit)

For knowledge-base curation, the following are **genuinely absent from the literature**, not merely unretrieved:

1. No incidence estimate; no registry; no EHR cohort; no SEER data.
2. No GWAS, no germline susceptibility data, no modifier genes, no protective factors.
3. No DNA methylation profile, proteome, metabolome, lipidome, single-cell or spatial dataset for CHE.
4. No CHE cell line, PDX, organoid, or lineage-appropriate animal model.
5. No validated QoL, disability or patient-reported-outcome data.
6. No prospective trial; no CHE patient reported to have received a TEAD inhibitor despite strong biological rationale.
7. The mechanism linking MAML2-family fusions to **neuroendocrine marker expression** — the single most important prognostic feature — is **entirely unexplained**.
8. The driver lesion in the **majority of CHE (fusion-negative cases)** remains unknown.

---

## Key References (retrieved this session)

| PMID | Citation |
|---|---|
| **10716148** | Nayler SJ, Rubin BP, Calonje E, Chan JK, Fletcher CD. Composite hemangioendothelioma: a complex, low-grade vascular lesion mimicking angiosarcoma. *Am J Surg Pathol* 2000;24(3):352–61 |
| **12028155** | Reis-Filho JS, Paiva ME, Lopes JM. Congenital composite hemangioendothelioma. *J Cutan Pathol* 2002;29(4):226–31. doi:10.1034/j.1600-0560.2002.290405.x |
| **16778491** | Tronnier M, Vogelbruch M, Kutzner H. *Am J Dermatopathol* 2006;28(3):223–7 |
| **17895759** | Fukunaga M, Suzuki K, Saegusa N, Folpe AL. Composite hemangioendothelioma: report of 5 cases including one with associated Maffucci syndrome. *Am J Surg Pathol* 2007;31(10):1567–72 |
| **23694827** | McNab PM, Quigley BC, Glass LF, Jukic DM. *Am J Dermatopathol* 2013;35(4):517–22 |
| **24894791** | Stojsic Z, Brasanac D, Stojanovic M, Boricic M. Cutaneous composite hemangioendothelioma: case report and review. *Ann Saudi Med* 2014;34(2):182–8 |
| **26050262** | Shang Leen SL, Fisher C, Thway K. Composite hemangioendothelioma: clinical and histologic features of an enigmatic entity. *Adv Anat Pathol* 2015;22(4):254–9 |
| **28731049** | Perry KD, Al-Lbraheemi A, Rubin BP, et al. Composite hemangioendothelioma with neuroendocrine marker expression: an aggressive variant. *Mod Pathol* 2017;30(11):1589–1602 (erratum **PMID 28972580**) |
| **32991341** | Antonescu CR, Dickson BC, Sung YS, et al. Recurrent YAP1 and MAML2 gene rearrangements in retiform and composite hemangioendothelioma. *Am J Surg Pathol* 2020;44(12):1677–84 |
| **34032697** | Li WW, Liang P, Zhao HP, et al. Composite hemangioendothelioma of the spleen with multiple metastases. *Medicine* 2021;100(21):e25846 |
| **34148063** | Anderson WJ, Fletcher CDM, Hornick JL. Loss of expression of YAP1 C-terminus… *Mod Pathol* 2021;34(11):2036–42 |
| **34746271** | Cook MR, et al. Cutaneous pleomorphic lymphangiosarcoma in a dog exhibiting features of human composite hemangioendothelioma. *Front Vet Sci* 2021;8:666226 |
| **34791601** | Koutlas IG, Oetting WS, Burns GM, Gopalakrishnan R, Antonescu CR. WES identifies somatic variants in an oral CHE with YAP1-MAML2 fusion. *Head Neck Pathol* 2022;16(3):849–56 |
| **34827153** | McCollum KJ, Al-Rohil RN. Cutaneous vascular neoplasms of uncertain biological behavior. *Biology* 2021;10(11):1160 |
| **34837560** | Miyamoto E, et al. Thoracic composite hemangioendothelioma with neuroendocrine marker expression. *Surg Case Rep* 2021;7:249 |
| **34862698** | Dermawan JK, Westra WH, Antonescu CR. Recurrent PTBP1::MAML2 fusions in CHE with neuroendocrine differentiation. *Genes Chromosomes Cancer* 2022;61(4):187–93 |
| **34958509** | Torrence D, Antonescu CR. The genetics of vascular tumours: an update. *Histopathology* 2022;80(1):19–32 |
| **35486043** | Zhang X, Wang S, Jin M. The first case of composite hemangioendothelioma in the heart. *Heart Surg Forum* 2022;25(2):E284–7 |
| **36344258** | Dermawan JK, et al. Malignant undifferentiated epithelioid neoplasms with MAML2 rearrangements. *Genes Chromosomes Cancer* 2023;62(4):191–201 |
| **36494779** | Nakamura S, et al. CHE in the cervical spine with kaposiform features. *BMC Geriatr* 2022;22:952 |
| **37620851** | Deng Y, Li M. CHE — report of two cases located in bone and review. *BMC Musculoskelet Disord* 2023;24:676 |
| **37658696** | Linos K, Dermawan JK, Pulitzer M, et al. Untying the Gordian knot of composite hemangioendothelioma: discovery of novel fusions. *Genes Chromosomes Cancer* 2024;63(1):e23198 |
| **37771304** | Huang W, et al. Complex hemangioendothelioma of the liver in an infant. *Rev Esp Enferm Dig* 2023;115(11):668–70 |
| **38189436** | Dashti NK, et al. Vascular neoplasms with NFATC1/C2 gene alterations. *Am J Surg Pathol* 2024;48(4):487–96 |
| **38360216** | Folpe AL. Vascular tumors of intermediate malignancy: an update. *Hum Pathol* 2024;147:114–28 |
| **38468685** | Liu A, et al. Dural composite hemangioendothelioma: the first intracranial case. *Surg Neurol Int* 2024;15:55 |
| **38861371** | Bontoux C, et al. A challenging case of aggressive CHE with neuroendocrine differentiation and PTBP1::MAML2 fusion. *Genes Chromosomes Cancer* 2024;63(6):e23245 |
| **39228136** | Panizzardi AA, et al. Composite hemangioendothelioma in a 2-year-old girl. *Pediatr Dermatol* 2025;42(1):201–2 |
| **39624057** | Ni W, Yu M, Yang R, et al. The YAP1-MAML2 fusion drives tumorigenesis and sustains tumor growth. *Mol Ther Oncol* 2024;32(4):200900 |
| **39660945** | Sahu A, et al. A rare case with a review of cutaneous CHE and the role of neuroendocrine markers. *Am J Dermatopathol* 2025;47(3):206–10 |
| **40283372** | Reljic M, Rajovic N, Rakocevic J, et al. Recurrence-free survival in composite hemangioendothelioma: a case study and updated systematic review. *J Clin Med* 2025;14(8):2541 |
| **40453626** | Khanna P, et al. Unraveling the enigma: CHE of the base of tongue. *J Maxillofac Oral Surg* 2025 |
| **40491864** | Driskill JH, Dermawan JK, Antonescu CR, Pan D. YAP, TAZ, and Hippo-dysregulating fusion proteins in cancer. *Annu Rev Cancer Biol* 2024;8:331–50 |
| **40784049** | Morgado de Abreu MAM, Ferreira CAA, Nai GA. Composite hemangioendothelioma: report of a rare neoplasm. *An Bras Dermatol* 2025 |
| **40951352** | Zhang F, et al. Positive outcomes achieved through radiotherapy in a patient with CHE. *Front Oncol* 2025 |
| **41111090** | Yap TA, Kwiatkowski DJ, Dagogo-Jack I, et al. YAP/TEAD inhibitor VT3989 in solid tumors: a phase 1/2 trial. *Nat Med* 2025;31(12):4281–90 |
| **42626166** | Thongngam N, et al. Sirolimus for vascular tumors and malformations in children. *World J Clin Pediatr* 2026 |
| **42664755** | Altay AY, et al. ERG and CD31 expression in AMKL and myeloid sarcoma: a diagnostic pitfall. *Ann Diagn Pathol* 2026 |
| **42816802** | Chandran R, et al. Composite hemangioendothelioma of the right atrium presenting with cardiac tamponade. *World J Pediatr Congenit Heart Surg* 2026 |
| **42983797** | Ishida T, et al. Composite hemangioendothelioma with concurrent pyoderma gangrenosum treated with pazopanib. *Intern Med* 2026 |

**Database resources:** [MONDO:0018712 via OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0018712) · [Orphanet ORPHA:458758](https://www.orpha.net/en/disease/detail/458758) (mirrored at [chorobyrzadkie.gov.pl](https://chorobyrzadkie.gov.pl/en/disease_card/458758)) · [HGNC REST](https://rest.genenames.org/) · [NCBI Gene eUtils](https://eutils.ncbi.nlm.nih.gov/) · [ClinicalTrials.gov NCT04665206](https://clinicaltrials.gov/study/NCT04665206) · [ClinicalTrials.gov NCT05228015](https://clinicaltrials.gov/study/NCT05228015)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 42 |
| On topic | 21 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:34862698` *(abstract only)*: "multifocal right neck involvement"
  - Text part not found as substring: 'multifocal right neck involvement' (note: only abstract available for PMID:34862698, full text may contain this excerpt)
- `PMID:40283372` *(abstract only)*: "complicates complete excision and increases recurrence risk"
  - closest text in source: "This study presents a case of CHE and an updated systematic review of previously reported cases, providing insights into recurrence patterns and survival outcomes"
- `PMID:24894791` *(abstract only)*: "from several months to 4 years post-treatment"
  - closest text in source: "No recurrent disease was noted 3 months after the surgery"
- `PMID:26050262` *(abstract only)*: "systemic spread remains uncommon and **fatalities have not been documented**"
  - Text part not found as substring: 'systemic spread remains uncommon and **fatalities have not been documented**' (note: only abstract available for PMID:26050262, full text may contain this excerpt)
- `PMID:34862698` *(abstract only)*: "received immunotherapy and thalidomide; alive at one year with stable disease"
  - closest text in source: "One case with clinical follow-up showed stable recurrent disease and metastatic lung deposits following treatment"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:39023471` (1 mention) - Cell Fate Regulation During the Development of Infantile Hemangioma.
  - shared terms: vascular, cell

Weighed against this report's own most characteristic terms: `che`, `fusion`, `maml2`, `yap1`, `tumour`, `disease`, `hemangioendothelioma`, `exist`, `composite`, `gene`, `vascular`, `neuroendocrine`, `variant`, `recurrence`, `cell`, `ptbp1`, `year`, `cutaneous`, `patient`, `month`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 58 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 10 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 3 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0018712` (9 mentions) - the report calls it "if available"; MONDO calls it **composite hemangioendothelioma**
- `NCIT:C27510` (1 mention) - the report calls it "Distinct entity"; NCIT calls it **Kaposiform Hemangioendothelioma**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `ORPHA:458758` - called "Orphanet", "<1 per 1,000,000", "Prevalence:** **<1 per 1,000,000"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:458758` (9 mentions), reported as "Orphanet", "<1 per 1,000,000", "Prevalence:** **<1 per 1,000,000"
