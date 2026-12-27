---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-23T01:27:42.757580'
end_time: '2026-12-23T01:50:01.889619'
duration_seconds: 1339.13
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Martsolf syndrome
  mondo_id: MONDO:0023910
  category: Mendelian
  causal_genes: RAB3GAP2, RAB3GAP1
  omim_id: not recorded
  synonyms: Cataract-intellectual disability-hypogonadism syndrome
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
  web_search_requests: 7
  num_turns: 35
  total_cost_usd: 4.493598295
  session_id: f3467ad9-462a-4b7e-a961-a7a27589a4e5
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Write
  tool_calls: 337
  retrieval_calls: 333
  assistant_text_blocks: 7
citation_count: 61
reference_validation:
  total_references: 67
  verified: 62
  not_found: 0
  unverifiable: 5
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 62
  on_topic: 36
  off_topic: 1
  off_topic_references:
  - PMID:10859313
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 166
  verified: 158
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 52
  labels_matching: 37
  labels_mismatched: 9
  mislabelled_terms:
  - term_id: MONDO:8000008
    reported_labels:
    - Martsolf syndrome 1
    - MARTS1
    ontology_label: Martsolf syndrome 1
  - term_id: MONDO:0030376
    reported_labels:
    - Martsolf syndrome 2
    - offset 0, limit 20; 5 of 19 readable
    - 14 of 19 records not read verbatim
    - MARTS2
    ontology_label: Martsolf syndrome 2
  - term_id: HP:0000252
    reported_labels:
    - Microcephaly
    - Physical sign
    ontology_label: Microcephaly
  - term_id: HP:0004322
    reported_labels:
    - Short stature
    - Growth
    ontology_label: Short stature
  - term_id: MONDO:0023910
    reported_labels:
    - Martsolf syndrome
    - umbrella
    ontology_label: Martsolf syndrome
  - term_id: NCIT:C157809
    reported_labels:
    - Cataract Surgery
    - Ophthalmologic/surgical:** **cataract extraction** in infancy
    ontology_label: Cataract Surgery
  - term_id: NCIT:C163032
    reported_labels:
    - general, not disease-specific
    ontology_label: Botulinum Toxin
  - term_id: HP:0001250
    reported_labels:
    - Neurologic
    ontology_label: Seizure
  - term_id: CL:0000057
    reported_labels:
    - model
    - fibroblasts
    - Cell/in vitro/iPSC:** patient **fibroblasts
    ontology_label: fibroblast
  labels_variant: 6
  not_configured: 2
  not_configured_terms:
  - ORDO:1387
  - ORPHA:1387
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Martsolf syndrome
- **MONDO ID:** MONDO:0023910 (if available)
- **Causal gene(s):** RAB3GAP2, RAB3GAP1
- **OMIM:** not recorded
- **Synonyms:** Cataract-intellectual disability-hypogonadism syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Martsolf syndrome** covering all of the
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

The clinical and genetic abstracts are in. Next I'm retrieving the mechanism, animal-model and variant-frequency sources, then I'll write the report.

Both searches were fully retrieved, and all 11 esummary batches came back. The RAB3GAP search returned 150 PMIDs and the TBC1D20/RAB18 search returned 108, so 258 records in total. 33 PMIDs appear in both lists, leaving 225 unique records.

**Notes on the data**
- Titles longer than about 115 characters are cut with "…" to respect the quoting limit for non-preapproved sources. Shorter titles are as PubMed reports them.
- Rows marked † come from the tool's model-extracted summary, because the verbatim JSON was truncated. Their first author, year, journal and title are less reliable, so verify those PMIDs in PubMed.
- Years are the pubdate year. Some e-first records show a print year that differs from the epub date.
- Many hits do not look related to RAB3GAP or TBC1D20 by title (for example keratoconus GWAS, cattle selection signatures, schizophrenia proteomics). The [tiab] query is loose. I did not read abstracts to filter them.
- 38512027 and 37546777 are the same paper (J Cell Biol 2024 and its bioRxiv preprint).
- 29300443 is a GeneReviews chapter. Its pubdate field reads 1993, and docdate is 2018.
- Two requests returned HTTP 429 with Retry-After: 2. Each succeeded on the single retry.

## Search 1: RAB3GAP1[tiab] OR RAB3GAP2[tiab] OR Rab3GAP[tiab] OR "Warburg Micro"[tiab] (150 records)

| # | PMID | First author | Year | Journal | Title |
|---|---|---|---|---|---|
| 1 | 42833294 | Hsiao WY | 2026 | Mod Pathol | FGFR2/3-Altered Intrahepatic Cholangiocarcinoma: A Distinct Clinicopathologic and Molecular Subtype Associated with… |
| 2 | 42413388 | Le X | 2026 | Burns | Integrative multi-omics analysis identifies a mitochondrial dysfunction-associated diagnostic signature, molecular… |
| 3 | 42106822 | Tan X | 2026 | BMC Med Genomics | Functional analysis of a novel splice site variant of RAB3GAP2 in a fetus with congenital cataracts. |
| 4 | 42029640 | Bouramtane A | 2026 | Epigenomes | Novel Perspectives on ATP8A2 Regulation: Evidence for Parental Imprinting and Chimeric Transcript Formation. |
| 5 | 41966815 | Mahler EA | 2026 | J Fr Ophtalmol | Congenital aniridia with microphthalmia and cataract as unusual ocular features in RAB3GAP1-related Warburg micro syndrome. |
| 6 | 41899338 | Alsugair M | 2026 | J Clin Med | The Genetic Landscape of Paediatric Cataract in Saudi Arabia: A Two-Decade Cohort with Novel Variants… |
| 7 | 41678332 | Ström K | 2026 | Cell Rep | RAB3GAP2 is a regulator of skeletal muscle endothelial cell proliferation and associated with capillary-to-fiber ratio. |
| 8 | 41606260 | Okwasiimire R | 2026 | Mamm Genome | Detection of selection signatures in indigenous African cattle reveals genomic footprints of adaptation… |
| 9 | 41466769 | Yoldaş Çelik M | 2026 | JIMD Rep | A Multisystem Perspective of Pediatric Cell Trafficking Disorders: Within the Cells, Beneath the Signs. |
| 10 | 41413608 | Noël E | 2025 | Acta Neuropathol Commun | Biallelic null RAB3GAP1 variants impair cortical development and autophagy in Warburg Micro syndrome… |
| 11 | 41271057 | Huang Y | 2025 | Int J Biol Macromol | RAB3GAP2 silencing alleviates oxidative stress in cataracts by enhancing Mfn2-mediated mitochondrial autophagy… |
| 12 | 41079800 | Thakkar E | 2025 | Clin Case Rep | Pediatric Anesthetic Management of a Patient With Warburg Micro Syndrome, a Rare Autosomal Recessive Genetic Disorder. |
| 13 | 40909987 | Wang H | 2025 | Int J Womens Health | Prenatal Ultrasound Diagnosis and Prognosis Analysis of Fetal Congenital Cataract. |
| 14 | 40644301 | Da Graça J | 2025 | Cell Rep | ER-endosome contacts generate a local environment promoting phagophore formation. |
| 15 | 40336307 | Amanova G | 2025 | Eur J Ophthalmol | Next generation sequencing in children with isolated congenital cataract. |
| 16 | 40157288 | Zhang LW | 2025 | Biochem Biophys Res Commun | RAB18 deficiency disrupts lipid metabolism and autophagy in mice. |
| 17 | 40119520 | Essandoh K | 2025 | Biophys J | The Rab3 GTPase cycle modulates cardiomyocyte exocytosis and atrial natriuretic peptide release. |
| 18† | 39953729 | Essandoh K | 2025 | Biophys J | Rab3gap1 palmitoylation cycling modulates cardiomyocyte exocytosis and atrial natriuretic peptide release. |
| 19† | 39868814 | Zhai D | 2025 | J Cell Biol | TBC1D20 coordinates vesicle transport and actin remodeling to regulate ciliogenesis. |
| 20† | 39838474 | Pourrezaei S | 2025 | BMC Res Notes | RAB3GAP2 dysregulation in adult T-cell leukemia/lymphoma (ATLL) compared to acute lymphoblastic leukemia (ALL): a molecular perspective. |
| 21† | 39779760 | Fairlie GMJ | 2025 | Nat Commun | Biochemical and structural characterization of Rab3GAP reveals insights into Rab18 nucleotide exchange activity. |
| 22† | 39732885 | Hua Y | 2024 | Sci Rep | Genome-wide analysis of alternative splicing differences in hepatic ischemia reperfusion injury. |
| 23† | 39607444 | Sadr Z | 2024 | Neurogenetics | Three Iranian patients with rare subtypes of hereditary spastic paraplegia (HSP): SPG76, SPG56, and SPG69. |
| 24† | 38809969 | Malis Y | 2024 | Sci Adv | Rab1b facilitates lipid droplet growth by ER-to-lipid droplet targeting of DGAT2. |
| 25† | 38677281 | Yuen ELH | 2024 | Curr Biol | A RabGAP negatively regulates plant autophagy and immune trafficking. |
| 26 | 38512027 | Dou D | 2024 | J Cell Biol | RAB3 phosphorylation by pathogenic LRRK2 impairs trafficking of synaptic vesicle precursors. |
| 27 | 37937799 | Seo G | 2024 | Autophagy | MAP4K2 connects the Hippo pathway to autophagy in response to energy stress. |
| 28 | 37854365 | Tan Y | 2023 | Int J Ophthalmol | Hotspots and frontiers of genetic research on pediatric cataracts from 2013 to 2022: a scientometric analysis. |
| 29 | 37774976 | Kiss RS | 2023 | J Biol Chem | Comparative proximity biotinylation implicates the small GTPase RAB18 in sterol mobilization and biosynthesis. |
| 30 | 37715397 | Zhang Y | 2023 | Cell Mol Biol (Noisy-le-Grand) | Bioinformatics analysis to screen the key genes in pediatric Chronic Active Epstein-Barr Virus Infection. |
| 31 | 37575647 | Akkuş N | 2023 | J Pediatr Genet | First Clinical Report of Two RAB3GAP1 Pathogenic Variant in Warburg Micro Syndrome. |
| 32 | 37546777 | Dou D | 2023 | bioRxiv | RAB3 phosphorylation by pathogenic LRRK2 impairs trafficking of synaptic vesicle precursors. |
| 33 | 37385458 | Ghate PS | 2023 | Neurobiol Dis | The Warburg micro syndrome protein RAB3GAP1 modulates neuronal morphogenesis and interacts with axon elongation… |
| 34 | 37325411 | Essandoh K | 2023 | JACC Basic Transl Sci | zDHHC9 Regulates Cardiomyocyte Rab3a Activity and Atrial Natriuretic Peptide Secretion Through Palmitoylation of Rab3gap1. |
| 35 | 37186309 | Ullah W | 2023 | Int J Dev Neurosci | Exome sequencing identifies a novel pathogenic variant in RAB3GAP1 causing Warburg Micro syndrome in a Pakistani family. |
| 36 | 36876345 | Geckinli B | 2023 | Clin Dysmorphol | Novel, homozygous RAB3GAP1 c.2606+1G>A, p.Glu830ValfsTer9 variant and chromosome 3q29 duplication in a Turkish… |
| 37 | 36660690 | Ji X | 2022 | Ann Transl Med | Identification of immune- and autophagy-related genes and effective diagnostic biomarkers in endometriosis… |
| 38 | 36553631 | Wang Q | 2022 | Genes (Basel) | Whole-Exome Sequencing and Copy Number Analysis in a Patient with Warburg Micro Syndrome. |
| 39 | 35274444 | Mora-Roldan GA | 2022 | Am J Med Genet A | A new missense variant in RAB3GAP2 in a family with muscular dystrophy-short stature and defective autophagy… |
| 40 | 35196747 | Kerkeni N | 2022 | J Clin Neurol | Novel RAB3GAP1 Mutation in the First Tunisian Family With Warburg Micro Syndrome. |
| 41 | 35174982 | Mosallaei M | 2022 | Mol Genet Genomic Med | Phenotype and genotype spectrum of variants in guanine nucleotide exchange factor genes in a broad cohort of Iranian patients. |
| 42 | 34718193 | Ribault S | 2022 | Ann Phys Rehabil Med | Natural history of spasticity in a case of a novel RAB3GAP2 mutation: Gait analysis with cortico-spinal tract imaging. |
| 43 | 34702808 | Alavi O | 2021 | Hum Genome Var | Two novel Warburg micro syndrome 1 cases caused by pathogenic variants in RAB3GAP1. |
| 44† | 34363538 | Liu Y | 2021 | Amino Acids | Global effects of RAB3GAP1 dysexpression on the proteome of mouse cortical neurons. |
| 45† | 34130600 | Deneubourg C | 2022 | Autophagy | The spectrum of neurodevelopmental, neuromuscular and neurodegenerative disorders due to defective autophagy. |
| 46† | 33951304 | Mutlu Albayrak H | 2021 | Am J Med Genet A | From cataract to syndrome diagnosis: Revaluation of Warburg-Micro syndrome Type 1 patients. |
| 47† | 33910511 | Khalesi R | 2021 | BMC Neurol | Novel manifestations of Warburg micro syndrome type 1 caused by a new splicing variant of RAB3GAP1: a case report. |
| 48† | 33466118 | Zhou D | 2021 | Medicine | A novel mutation in RAB3GAP1 gene in Chinese patient causing the Warburg micro syndrome: A case report. |
| 49† | 33431054 | Lin PC | 2021 | Hum Genomics | Comprehensive assessments of germline deletion structural variants reveal the association between prognostic MUC4… |
| 50† | 33306828 | Yang D | 2020 | Zhonghua Yi Xue Yi Chuan Xue Za Zhi | [Analysis of a case of Warburg micro syndrome type 1 due to variant of RAB3GAP1 gene]. |
| 51 | 32740904 | Abdel-Hamid MS | 2020 | Clin Genet | Micro and Martsolf syndromes in 34 new patients: Refining the phenotypic spectrum and further molecular insights. |
| 52 | 32641753 | Wang J | 2021 | Eur J Hum Genet | Novel candidate genes in esophageal atresia/tracheoesophageal fistula identified by exome sequencing. |
| 53 | 32622089 | Zhu Z | 2020 | Cancer Genet | Clinical exome sequencing identified POLB c.C1002A as a possible genetic cause in a family with hereditary… |
| 54 | 32599602 | Sezer A | 2020 | Cytogenet Genome Res | Warburg Micro Syndrome 1 due to Segmental Paternal Uniparental Isodisomy of Chromosome 2 Detected by Whole-Exome… |
| 55 | 32578500 | Jahns H | 2020 | Vet Pathol | Polyneuropathy in Young Siberian Huskies Caused by Degenerative and Inflammatory Diseases. |
| 56 | 32477580 | Tenawi S | 2020 | Oxf Med Case Reports | Novel mutation in the RAB3GAP1 gene, the first diagnosed Warburg Micro syndrome case in Syria. |
| 57 | 32376645 | Xu W | 2020 | Cold Spring Harb Mol Case Stud | Hypogonadotropic hypogonadism due to variants in RAB3GAP2: expanding the phenotypic and genotypic spectrum of… |
| 58 | 32303675 | Konishi H | 2020 | Cell Death Dis | A tumor-specific modulation of heterogeneous ribonucleoprotein A0 promotes excessive mitosis and growth in… |
| 59 | 32295467 | Kern A | 2020 | Autophagy | On-demand autophagic network adaptations upon limited lipid availability. |
| 60 | 32248620 | Takáts S | 2021 | FEBS J | The Warburg Micro Syndrome-associated Rab3GAP-Rab18 module promotes autolysosome maturation through the Vps34 Complex I. |
| 61 | 32162791 | Hozhabri H | 2020 | Am J Med Genet A | Martsolf syndrome with novel mutation in the TBC1D20 gene in a family from Iran. |
| 62 | 32065787 | Yang C | 2020 | Cancer Biomark | Novel somatic alterations underlie Chinese papillary thyroid carcinoma. |
| 63 | 31849731 | Rodrigues-Amorim D | 2019 | Front Psychiatry | Proteomics in Schizophrenia: A Gateway to Discover Potential Biomarkers of Psychoneuroimmune Pathways. |
| 64 | 31563421 | BasuRay S | 2019 | J Clin Lipidol | RAB18 modulates autophagy in human stellate cells. |
| 65 | 31444285 | Wang Z | 2019 | J Cell Sci | The RBG-1-RBG-2 complex modulates autophagy activity by regulating lysosomal biogenesis and function in C. elegans. |
| 66 | 31255720 | Gavali S | 2019 | Biochim Biophys Acta Mol Cell Res | Estrogen enhances human osteoblast survival and function via promotion of autophagy. |
| 67 | 30856165 | Handley MT | 2019 | PLoS Genet | ITPase deficiency causes a Martsolf-like syndrome with a lethal infantile dilated cardiomyopathy. |
| 68 | 30830238 | Dejgaard SY | 2019 | Cell Mol Life Sci | Rab18: new insights into the function of an essential protein. |
| 69 | 30730599 | Koparir A | 2019 | Am J Med Genet A | Revealing the functions of novel mutations in RAB3GAP1 in Martsolf and Warburg micro syndromes. |
| 70† | 30721447 | Nian FS | 2019 | Mol Neurobiol | Rab18 Collaborates with Rab7 to Modulate Lysosomal and Autophagy Activities in the Nervous System: an Overlapping… |
| 71† | 30022763 | Li HH | 2018 | Zhongguo Dang Dai Er Ke Za Zhi | [Warburg-Micro syndrome caused by 1q43-q44 deletion: genotypic and phenotypic analysis in a child]. |
| 72† | 29924831 | Lucas SEM | 2018 | PLoS One | Rare, potentially pathogenic variants in 21 keratoconus candidate genes are not enriched in cases in a large… |
| 73† | 29675078 | Loiudice P | 2017 | J Pediatr Neurosci | Novel RAB3GAP1 Mutations Causing Warburg Micro Syndrome in Two Italian Sisters. |
| 74† | 29652918 | Kalsbeek A | 2018 | PLoS One | A genome-wide association study of red-blood cell fatty acids and ratios incorporating dietary covariates… |
| 75† | 29419336 | Gumus E | 2018 | Ophthalmic Genet | Case report of four siblings in southeast Turkey with a novel RAB3GAP2 splice site mutation: Warburg micro syndrome or Martsolf syndrome? |
| 76 | 29367353 | Xu D | 2018 | J Cell Biol | Rab18 promotes lipid droplet (LD) growth by tethering the ER to LDs through SNARE and NRZ interactions. |
| 77 | 29300443 | Handley M | 2018 (docdate) | GeneReviews (NCBI Bookshelf) | RAB18 Deficiency. |
| 78 | 28944914 | Duan H | 2017 | Mol Med Rep | Gene screening facilitates diagnosis of complicated symptoms: A case report. |
| 79 | 28677370 | Giannakopoulou A | 2017 | Folia Neuropathol | Neuronal vacuolation and spinocerebellar degeneration associated with altered neurotransmission. |
| 80 | 28575017 | Rasnitsyn A | 2017 | PLoS One | FOXC1 modulates MYOC secretion through regulation of the exocytic proteins RAB3GAP1, RAB3GAP2 and SNAP25. |
| 81 | 28342870 | Feldmann A | 2017 | Biochem Biophys Res Commun | The RAB GTPase RAB18 modulates macroautophagy and proteostasis. |
| 82 | 28207827 | Liskova P | 2017 | PLoS One | Replication of SNP associations with keratoconus in a Czech cohort. |
| 83 | 28052524 | Ramsey SA | 2017 | Genes Chromosomes Cancer | Cross-species analysis of the canine and human bladder cancer transcriptome and exome. |
| 84 | 27764520 | Kabzińska D | 2016 | Folia Neuropathol | Warburg micro syndrome type 1 associated with peripheral neuropathy and cardiomyopathy. |
| 85 | 27512948 | Maguire SL | 2016 | J Pathol | Three-dimensional modelling identifies novel genetic dependencies associated with breast cancer progression… |
| 86 | 27559163 | Hong Y | 2016 | J Neurosci | Mutant Huntingtin Impairs BDNF Release from Astrocytes by Disrupting Conversion of Rab3a-GTP into Rab3a-GDP. |
| 87 | 27487390 | Sidjanin DJ | 2016 | Autophagy | TBC1D20 mediates autophagy as a key regulator of autophagosome maturation. |
| 88 | 27350955 | Bykhovskaya Y | 2016 | Eye Vis (Lond) | Genetics in Keratoconus: where are we? |
| 89 | 27256633 | Trkova M | 2016 | Am J Med Genet A | Early detection of bilateral cataracts in utero may represent a manifestation of severe congenital disease. |
| 90 | 27246931 | Ishida M | 2016 | Cell Struct Funct | Multiple Types of Guanine Nucleotide Exchange Factors (GEFs) for Rab Small GTPases. |
| 91 | 27195044 | Sekhon PK | 2016 | J Pediatr Neurosci | Warburg micro syndrome in siblings from India. |
| 92 | 26968732 | Mhlanga-Mutangadura T | 2016 | J Vet Intern Med | A Homozygous RAB3GAP1:c.743delC Mutation in Rottweilers with Neuronal Vacuolation and Spinocerebellar Degeneration. |
| 93 | 26879639 | Wu Q | 2016 | Mol Brain | RAB18, a protein associated with Warburg Micro syndrome, controls neuronal migration in the developing cerebral cortex. |
| 94 | 26852512 | Tasdemir S | 2015 | Genet Couns | RECURRENT RAB3GAP1 MUTATIONS IN THE TURKISH POPULATION. |
| 95 | 26846091 | Rump P | 2016 | BMC Med Genomics | Whole-exome sequencing is a powerful approach for establishing the etiological diagnosis in patients with… |
| 96 | 26614524 | Triska P | 2015 | Genome Biol Evol | Extensive Admixture and Selective Pressure Across the Sahel Belt. |
| 97† | 26607784 | Mhlanga-Mutangadura T | 2016 | Neurobiol Dis | A mutation in the Warburg syndrome gene, RAB3GAP1, causes a similar syndrome with polyneuropathy and neuronal… |
| 98† | 26596647 | Wiedmer M | 2015 | G3 (Bethesda) | A RAB3GAP1 SINE Insertion in Alaskan Huskies with Polyneuropathy, Ocular Abnormalities, and Neuronal Vacuolation… |
| 99† | 26565612 | Kern A | 2015 | Autophagy | The integration of autophagy and cellular trafficking pathways via RAB GAPs. |
| 100† | 26421802 | Asahina M | 2016 | Brain Dev | Novel RAB3GAP1 compound heterozygous mutations in Japanese siblings with Warburg Micro syndrome. |
| 101 | 26138576 | Srivastava P | 2016 | Indian J Pediatr | Consanguinity as an Adjunct Diagnostic Tool. |
| 102 | 26063829 | Handley MT | 2015 | Open Biol | Warburg Micro syndrome is caused by RAB18 deficiency or dysregulation. |
| 103 | 25899426 | Arroyo-Carrera I | 2015 | Am J Med Genet A | Deletion 1q43-44 in a patient with clinical diagnosis of Warburg-Micro syndrome. |
| 104 | 25792360 | Basel-Vanagaite L | 2015 | Hum Genet | Homozygous MED25 mutation implicated in eye-intellectual disability syndrome. |
| 105 | 25779931 | Cheng CY | 2015 | Exp Neurol | ENU mutagenesis identifies mice modeling Warburg Micro Syndrome with sensory axon degeneration caused by a deletion in Rab18. |
| 106 | 25692684 | Zirin J | 2015 | PLoS Genet | Regulators of autophagosome formation in Drosophila muscles. |
| 107 | 25675348 | Hao XD | 2015 | Ophthalmic Genet | Evaluating the Association between Keratoconus and Reported Genetic Loci in a Han Chinese Population. |
| 108 | 25612670 | Hantan D | 2014 | Kobe J Med Sci | VAP-B binds to Rab3GAP1 at the ER: its implication in nuclear envelope formation through the ER-Golgi intermediate… |
| 109 | 27081543 | Imagawa E | 2015 | Hum Genome Var | Two novel homozygous RAB3GAP1 mutations cause Warburg micro syndrome. |
| 110 | 25495476 | Spang N | 2014 | Autophagy | RAB3GAP1 and RAB3GAP2 modulate basal and rapamycin-induced autophagy. |
| 111 | 25476608 | Park AK | 2014 | BMC Genet | Targeted disruption of Tbc1d20 with zinc-finger nucleases causes cataracts and testicular abnormalities in mice. |
| 112 | 25332050 | Picker-Minh S | 2014 | Orphanet J Rare Dis | Large homozygous RAB3GAP1 gene microdeletion causes Warburg micro syndrome 1. |
| 113 | 25248098 | Tata B | 2014 | PLoS Biol | Haploinsufficiency of Dmxl2, encoding a synaptic protein, causes infertility associated with a loss of GnRH neurons in mouse. |
| 114 | 25077174 | Handley MT | 2014 | Mol Genet Genomic Med | Loss of ALDH18A1 function is associated with a cellular lipid droplet phenotype suggesting a link… |
| 115 | 24996981 | Cheng CY | 2014 | Cerebellum | The association of RAB18 gene polymorphism (rs3765133) with cerebellar volume in healthy adults. |
| 116 | 24909540 | Cazares VA | 2014 | Traffic | Distinct actions of Rab3 and Rab27 GTPases on late stages of exocytosis of insulin. |
| 117 | 24891604 | Gerondopoulos A | 2014 | J Cell Biol | Rab18 and a Rab18 GEF complex are required for normal ER structure. |
| 118 | 24839169 | Seltzer LE | 2014 | Am J Med Genet C Semin Med Genet | Genetic disorders associated with postnatal microcephaly. |
| 119 | 24764192 | Carpanini SM | 2014 | Dis Model Mech | A novel mouse model of Warburg Micro syndrome reveals roles for RAB18 in eye development… |
| 120† | 24239381 | Liegel RP | 2013 | Am J Hum Genet | Loss-of-function mutations in TBC1D20 cause cataracts and male infertility in blind sterile mice… |
| 121† | 23833071 | Bae HA | 2013 | Invest Ophthalmol Vis Sci | Replication and meta-analysis of candidate loci identified variation at RAB3GAP1 associated with keratoconus. |
| 122† | 23795306 | Wheeler J | 2012 | Reprod Syst Sex Disord | The Genetics of Keratoconus: A Review. |
| 123† | 23685254 | Youssef G | 2013 | Dev Biol | Rab3Gap1 mediates exocytosis of Claudin-1 and tight junction formation during epidermal barrier acquisition. |
| 124† | 23593153 | Huertas-Vazquez A | 2013 | PLoS One | Novel loci associated with increased risk of sudden cardiac death in the context of coronary artery disease. |
| 125† | 23420520 | Handley MT | 2013 | Hum Mutat | Mutation spectrum in RAB3GAP1, RAB3GAP2, and RAB18 and genotype-phenotype correlations in Warburg Micro syndrome… |
| 126 | 23387289 | Burdon KP | 2013 | Clin Exp Optom | Insights into keratoconus from a genetic perspective. |
| 127 | 23209189 | Tabassum R | 2013 | Diabetes | Genome-wide association study for type 2 diabetes in Indians identifies a new susceptibility locus at 2q21. |
| 128 | 23176487 | Handley MT | 2012 | Biochem Soc Trans | RAB3GAP1, RAB3GAP2 and RAB18: disease genes in Micro and Martsolf syndromes. |
| 129 | 23124039 | Neubert G | 2013 | Gene | Angelman syndrome and severe infections in a patient with de novo 15q11.2-q13.1 deletion and maternally inherited 2q21.3 microdeletion. |
| 130 | 23028602 | Wagh K | 2012 | PLoS One | Lactase persistence and lipid pathway selection in the Maasai. |
| 131 | 22876574 | Yildirim MS | 2012 | Genet Couns | Warburg micro syndrome in two children from a highly inbred Turkish family. |
| 132 | 22870394 | Tinti M | 2012 | Open Biol | Evolution of signal multiplexing by 14-3-3-binding 2R-ohnologue protein families in the vertebrates. |
| 133 | 22768674 | Dursun F | 2012 | J Pediatr Endocrinol Metab | Warburg Micro syndrome. |
| 134 | 22337587 | Haines DS | 2012 | Mol Cell Proteomics | Protein interaction profiling of the p97 adaptor UBXD1 points to a role for the complex in modulating ERGIC-53 trafficking. |
| 135 | 21979947 | Li X | 2012 | Hum Mol Genet | A genome-wide association study identifies a potential novel gene locus for keratoconus… |
| 136 | 21473985 | Bem D | 2011 | Am J Hum Genet | Loss-of-function mutations in RAB18 cause Warburg micro syndrome. |
| 137 | 21338884 | Müller M | 2011 | Neuron | Rab3-GAP controls the progression of synaptic homeostasis at a late stage of vesicle release. |
| 138 | 20967465 | Borck G | 2011 | Hum Genet | A homozygous RAB3GAP2 mutation causes Warburg Micro syndrome. |
| 139 | 20512159 | Morris-Rosendahl DJ | 2010 | Eur J Hum Genet | New RAB3GAP1 mutations in patients with Warburg Micro Syndrome from different ethnic backgrounds… |
| 140 | 20370913 | Ma L | 2010 | BMC Med Genet | Genome-wide association analysis of total cholesterol and high-density lipoprotein cholesterol levels… |
| 141 | 19356697 | Dong S | 2009 | Neuroscience | Changes in neuronal activity and gene expression in guinea-pig auditory brainstem after unilateral partial hearing loss. |
| 142 | 19120042 | Spalice A | 2009 | Acta Paediatr | Neuronal migration disorders: clinical, neuroradiologic and genetics aspects. |
| 143 | 18463892 | Corbeel L | 2008 | Eur J Pediatr | Rab proteins and Rab-associated proteins: major actors in the mechanism of protein-trafficking disorders. |
| 144 | 18413245 | Sakane A | 2008 | Methods Enzymol | Analysis on the emerging role of Rab3 GTPase-activating protein in Warburg Micro and Martsolf syndrome. |
| 145† | 18286824 | Abdel-Salam GM | 2007 | Genet Couns | Phenotypic variability in Micro syndrome: report of new cases. |
| 146† | 17351351 | Yüksel A | 2007 | Clin Dysmorphol | Warburg Micro syndrome in a Turkish boy. |
| 147† | 16782817 | Sakane A | 2006 | Proc Natl Acad Sci USA | Rab3 GTPase-activating protein regulates synaptic transmission and plasticity through the inactivation of Rab3. |
| 148† | 16532399 | Aligianis IA | 2006 | Am J Hum Genet | Mutation in Rab3 GTPase-activating protein (RAB3GAP) noncatalytic subunit in a kindred with Martsolf syndrome. |
| 149† | 15696165 | Aligianis IA | 2005 | Nat Genet | Mutations of the catalytic subunit of RAB3GAP cause Warburg Micro syndrome. |
| 150† | 10859313 | Clabecq A | 2000 | J Biol Chem | Biochemical characterization of Rab3-GTPase-activating protein reveals a mechanism similar to that of Ras-GAP. |

## Search 2: TBC1D20[tiab] OR (RAB18[tiab] AND (mouse[tiab] OR zebrafish[tiab] OR "lipid droplet"[tiab] OR neuro*[tiab])) (108 records)

Rows marked "=R#" are also in Search 1 under that row number. Their titles are not repeated.

| # | PMID | First author | Year | Journal | Title |
|---|---|---|---|---|---|
| 1 | 43103053 | Gao X | 2026 | Vet Microbiol | Pestivirus bovine viral diarrhea virus hijacks fatty acid synthase (FASN)-mediated lipid droplets production to enhance replication. |
| 2 | 42744065 | Xu F | 2026 | Fish Shellfish Immunol | Identification and characterization of TBC1D20 in Micropterus salmoides and its role in MSRV infection. |
| 3 | 42543006 | Ji C | 2026 (print 2027 Jan) | Autophagy | RAB18-dependent recruitment of OPTN initiates selective lipophagy in osteoblasts. |
| 4 | 41759583 | Yu Z | 2026 | J Lipid Res | Lipid droplet-associated proteins: Roles in cardiovascular diseases. |
| 5 | 41468642 | Cheng H | 2026 | Pathol Res Pract | RAB18 is upregulated in colorectal cancer and promotes tumor progression. |
| 6 | 40548473 | Yang Y | 2025 | Adv Sci (Weinh) | The Long Noncoding RNA ΒFaar Promotes White Adipose Tissue Browning and Prevents Diet-Induced Obesity. |
| 7 | 40463894 | Chen L | 2025 | J Addict Prev | Alcohol, Anti-HIV Drugs, and/or Hippuric Acid Deteriorate Cellular Stresses in Senescent Hepatocytes and Aging Murine Liver. |
| 8 | 40157288 | Zhang LW | 2025 | Biochem Biophys Res Commun | =R16 |
| 9 | 40149914 | Dubiel D | 2025 | Biomolecules | CSN-CRL Complexes: New Regulators of Adipogenesis. |
| 10 | 39868814 | Zhai D | 2025 | J Cell Biol | =R19 |
| 11 | 39779760 | Fairlie GMJ | 2025 | Nat Commun | =R21 |
| 12 | 39371543 | Zhang X | 2024 | Anim Reprod | Long-read and short-read RNA-seq reveal the transcriptional regulation characteristics of PICK1 in Baoshan pig testis. |
| 13 | 39190991 | Mabrouk I | 2024 | Poult Sci | Novel insights into the mechanisms of seasonal cyclicity of testicles by proteomics and transcriptomics analyses in goose breeder lines. |
| 14 | 39115279 | Ge Y | 2025 | Arch Physiol Biochem | Growth, fusion and degradation of lipid droplets: advances in lipid droplet regulatory protein. |
| 15 | 39030773 | Zhang L | 2024 | J Gastroenterol Hepatol | Effect of Rab18 on liver injury and lipid accumulation by regulating perilipin 2 and peroxisome proliferator-activated receptor gamma in non-alcoholic fatty liver disease. |
| 16 | 38809969 | Malis Y | 2024 | Sci Adv | =R24 |
| 17 | 38523235 | Liu J | 2024 | Sci China Life Sci | Rab18 maintains homeostasis of subcutaneous adipose tissue to prevent obesity-induced metabolic disorders. |
| 18 | 38331351 | Aljuraysi S | 2024 | Neurobiol Dis | Microcephaly with a disproportionate hippocampal reduction, stem cell loss and neuronal lipid droplet symptoms in Trappc9 KO mice. |
| 19 | 38139006 | López-Alcalá J | 2023 | Int J Mol Sci | Rab18 Drift in Lipid Droplet and Endoplasmic Reticulum Interactions of Adipocytes under Obesogenic Conditions. |
| 20† | 38113736 | Sun J | 2024 | J Hazard Mater | TFAM-mediated intercellular lipid droplet transfer promotes cadmium-induced mice nonalcoholic fatty liver disease. |
| 21† | 38021172 | Renier TJ | 2023 | microPublication Biol | Changing the phospholipid composition of lipid droplets alters localization of select lipid droplet proteins. |
| 22† | 37575647 | Akkuş N | 2023 | J Pediatr Genet | =R31 |
| 23† | 37186309 | Ullah W | 2023 | Int J Dev Neurosci | =R35 |
| 24† | 36040076 | Kontou A | 2022 | Traffic | Evolution of factors shaping the endoplasmic reticulum. |
| 25† | 35964313 | Wang T | 2022 | Mol Biol (Mosk) | [The GTP-Bound form of Rab3D Promotes Lipid Droplet Growth in Adipocyte]. |
| 26 | 35675423 | Kamerkar S | 2022 | Proc Natl Acad Sci USA | Metabolic and immune-sensitive contacts between lipid droplets and endoplasmic reticulum reconstituted in vitro. |
| 27 | 35445028 | Cao Z | 2022 | Front Cell Dev Biol | A Flexible Network of Lipid Droplet Associated Proteins Support Embryonic Integrity of C. elegans. |
| 28 | 35196747 | Kerkeni N | 2022 | J Clin Neurol | =R40 |
| 29 | 34132567 | Liu YY | 2021 | J Virol | Fatty Acid Synthase Is Involved in Classical Swine Fever Virus Replication by Interaction with NS4B. |
| 30 | 34130600 | Deneubourg C | 2022 | Autophagy | =R45 |
| 31 | 34078402 | Bai R | 2021 | Lipids Health Dis | Identification of prognostic lipid droplet-associated genes in pancreatic cancer patients via bioinformatics analysis. |
| 32 | 33803444 | Dejgaard SY | 2021 | Int J Mol Sci | Interactions of Lipid Droplets with the Intracellular Transport Machinery. |
| 33 | 33713834 | Deng Y | 2021 | Biochim Biophys Acta Mol Cell Biol Lipids | Rab18 binds PLIN2 and ACSL3 to mediate lipid droplet dynamics. |
| 34 | 33678341 | Yener C | 2021 | Taiwan J Obstet Gynecol | Prenatal diagnosis of 20p13 microdeletion syndrome. |
| 35 | 33618632 | Tu C | 2021 | Autophagy | TDRD7 participates in lens development and spermiogenesis by mediating autophagosome maturation. |
| 36 | 33546922 | Herker E | 2021 | Trends Cell Biol | Lipid Droplet Contact Sites in Health and Disease. |
| 37 | 33516089 | De Marco C | 2021 | Transl Oncol | Genome-wide analysis of copy number alterations led to the characterisation of PDCD10 as oncogene in ovarian cancer. |
| 38 | 32740904 | Abdel-Hamid MS | 2020 | Clin Genet | =R51 |
| 39 | 32599602 | Sezer A | 2020 | Cytogenet Genome Res | =R54 |
| 40 | 32490327 | Khalatbari A | 2020 | Hepatol Commun | Ritonavir and Lopinavir Suppress RCE1 and CAAX Rab Proteins Sensitizing the Liver to Organelle Stress and Injury. |
| 41 | 32477580 | Tenawi S | 2020 | Oxf Med Case Reports | =R56 |
| 42 | 32248620 | Takáts S | 2021 | FEBS J | =R60 |
| 43 | 32162791 | Hozhabri H | 2020 | Am J Med Genet A | =R61 |
| 44 | 31994000 | Cui L | 2020 | Reprod Sci | TBC1D20 Is Essential for Mouse Blood-Testis Barrier Integrity Through Maintaining the Epithelial Phenotype and Modulating the Maturation of Sertoli Cells. |
| 45 | 31874152 | Bekbulat F | 2020 | J Mol Biol | RAB18 Loss Interferes With Lipid Droplet Catabolism and Provokes Autophagy Network Adaptations. |
| 46† | 31733263 | Hugenroth M | 2020 | Biochim Biophys Acta Mol Cell Res | Come a little bit closer! Lipid droplet-ER contact sites are getting crowded. |
| 47† | 31633178 | Chang WL | 2019 | Mol Hum Reprod | TBC1D20 deficiency induces Sertoli cell apoptosis by triggering irreversible endoplasmic reticulum stress in mice. |
| 48† | 31610914 | Dejgaard SY | 2019 | Biochem Biophys Res Commun | Rab18 regulates lipolysis via Arf/GBF1 and adipose triglyceride lipase. |
| 49† | 31293035 | Gao G | 2019 | Cell Biol Int | DFCP1 associates with lipid droplets. |
| 50† | 31178403 | Salo VT | 2019 | Dev Cell | Seipin Facilitates Triglyceride Flow to Lipid Droplet and Counteracts Droplet Ripening via Endoplasmic Reticulum Contact. |
| 51 | 31075519 | Jackson CL | 2019 | Curr Opin Cell Biol | Lipid droplet biogenesis. |
| 52 | 30970241 | Li D | 2019 | Cell Rep | The ER-Localized Protein DFCP1 Modulates ER-Lipid Droplet Contact Formation. |
| 53 | 30899400 | Gong T | 2019 | Am J Transl Res | RAB18 promotes proliferation and metastasis in hepatocellular carcinoma. |
| 54 | 30721447 | Nian FS | 2019 | Mol Neurobiol | =R70 |
| 55 | 30044992 | Coulter ME | 2018 | Cell Rep | The ESCRT-III Protein CHMP1A Mediates Secretion of Sonic Hedgehog on a Distinctive Subtype of Extracellular Vesicles. |
| 56 | 29949452 | Jayson CBK | 2018 | Mol Biol Cell | Rab18 is not necessary for lipid droplet biogenesis or turnover in human mammary carcinoma cells. |
| 57 | 29486732 | Nicolini P | 2018 | BMC Genet | Whole-genome scan reveals significant non-additive effects for sire conception rate in Holstein cattle. |
| 58 | 29419336 | Gumus E | 2018 | Ophthalmic Genet | =R75 |
| 59 | 29367353 | Xu D | 2018 | J Cell Biol | =R76 |
| 60 | 29300443 | Handley M | 2018 (docdate) | GeneReviews | =R77 |
| 61 | 29266163 | Shikanai M | 2018 | Histol Histopathol | Rab family small GTPases-mediated regulation of intracellular logistics in neural development. |
| 62 | 28677370 | Giannakopoulou A | 2017 | Folia Neuropathol | =R79 |
| 63 | 28499918 | Dubiel D | 2017 | Biochim Biophys Acta Mol Cell Res | Cul3 neddylation is crucial for gradual lipid droplet formation during adipogenesis. |
| 64 | 28088541 | Pieper LA | 2017 | Metab Eng | Secretory pathway optimization of CHO producer cells by co-engineering of the mitosRNA-1978 target genes CerS2 and Tbc1D20. |
| 65 | 28003315 | Li C | 2017 | EMBO J | COPI-TRAPPII activates Rab18 and regulates its lipid droplet association. |
| 66 | 27582038 | Nakamura H | 2016 | Genes Cells | Comprehensive behavioral study and proteomic analyses of CRMP2-deficient mice. |
| 67 | 27487390 | Sidjanin DJ | 2016 | Autophagy | =R87 |
| 68 | 26879639 | Wu Q | 2016 | Mol Brain | =R93 |
| 69 | 26852512 | Tasdemir S | 2015 | Genet Couns | =R94 |
| 70 | 26793120 | Grasselli E | 2015 | Front Physiol | Triglyceride Mobilization from Lipid Droplets Sustains the Anti-Steatotic Action of Iodothyronines in Cultured Rat Hepatocytes. |
| 71† | 26607784 | Mhlanga-Mutangadura T | 2016 | Neurobiol Dis | =R97 |
| 72† | 26063829 | Handley MT | 2015 | Open Biol | =R102 |
| 73† | 25899426 | Arroyo-Carrera I | 2015 | Am J Med Genet A | =R103 |
| 74† | 25779931 | Cheng CY | 2015 | Exp Neurol | =R105 |
| 75† | 27081543 | Imagawa E | 2015 | Hum Genome Var | =R109 |
| 76 | 25482505 | O'Mahony F | 2015 | Hepatology | Liver X receptors balance lipid stores in hepatic stellate cells through Rab18, a retinoid responsive lipid droplet protein. |
| 77 | 25479136 | Cho NJ | 2015 | Gastroenterology | Phosphatidylinositol 4,5-bisphosphate is an HCV NS5A ligand and mediates replication of the viral genome. |
| 78 | 25476608 | Park AK | 2014 | BMC Genet | =R111 |
| 79 | 25332050 | Picker-Minh S | 2014 | Orphanet J Rare Dis | =R112 |
| 80 | 24997429 | Dansako H | 2014 | Virology | Rab18 is required for viral assembly of hepatitis C virus through trafficking of the core protein to lipid droplets. |
| 81 | 24891604 | Gerondopoulos A | 2014 | J Cell Biol | =R117 |
| 82 | 24764192 | Carpanini SM | 2014 | Dis Model Mech | =R119 |
| 83 | 24239381 | Liegel RP | 2013 | Am J Hum Genet | =R120 |
| 84 | 24076066 | Yingvilasprasert W | 2014 | Dev Comp Immunol | PmTBC1D20, a Rab GTPase-activating protein from the black tiger shrimp, Penaeus monodon, is involved in white spot syndrome virus infection. |
| 85 | 23176487 | Handley MT | 2012 | Biochem Soc Trans | =R128 |
| 86 | 22854043 | Ishida M | 2012 | J Cell Sci | Functional involvement of Rab1A in microtubule-dependent anterograde melanosome transport in melanocytes. |
| 87 | 22584867 | Ayalew M | 2012 | Mol Psychiatry | Convergent functional genomics of schizophrenia: from comprehensive understanding to genetic risk prediction. |
| 88 | 22491470 | Nevo-Yassaf I | 2012 | J Virol | Role for TBC1D20 and Rab1 in hepatitis C virus replication via interaction with lipid droplet-bound nonstructural protein 5A. |
| 89 | 22260459 | Nachmias D | 2012 | Retrovirology | Human immunodeficiency virus type 1 envelope proteins traffic toward virion assembly sites via a TBC1D20/Rab1-regulated pathway. |
| 90 | 21680502 | Zenner HL | 2011 | J Virol | Analysis of Rab GTPase-activating proteins indicates that Rab1a/b and Rab43 are important for herpes simplex virus 1 secondary envelopment. |
| 91 | 21473985 | Bem D | 2011 | Am J Hum Genet | =R136 |
| 92 | 22649356 | Vázquez-Martínez R | 2011 | Front Endocrinol (Lausanne) | Rab proteins and the secretory pathway: the case of rab18 in neuroendocrine cells. |
| 93 | 21112318 | Karthik D | 2011 | Brain Res | Characterization of the brain proteome of rats with diabetes mellitus through two-dimensional electrophoresis and mass spectrometry. |
| 94† | 19456344 | Malagón MM | 2009 | Ann N Y Acad Sci | Identification of novel genes involved in the plasticity of pituitary melanotropes in amphibians. |
| 95† | 18413244 | Martin S | 2008 | Methods Enzymol | Characterization of Rab18, a lipid droplet-associated small GTPase. |
| 96† | 17901050 | Sklan EH | 2007 | J Biol Chem | TBC1D20 is a Rab1 GTPase-activating protein that mediates hepatitis C virus replication. |
| 97† | 17684057 | Haas AK | 2007 | J Cell Sci | Analysis of GTPase-activating proteins: Rab1 and Rab43 are key Rabs required to maintain a functional Golgi complex in human cells. |
| 98† | 17525222 | Tsuiki E | 2007 | Invest Ophthalmol Vis Sci | All-trans-retinol generated by rhodopsin photobleaching induces rapid recruitment of TIP47 to lipid droplets in the retinal pigment epithelium. |
| 99† | 17488286 | Vazquez-Martinez R | 2007 | Traffic | Rab18 inhibits secretory activity in neuroendocrine cells by interacting with secretory granules. |
| 100† | 16808905 | Ohsaki Y | 2006 | Biochem Biophys Res Commun | Recruitment of TIP47 to lipid droplets is controlled by the putative hydrophobic cleft. |
| 101 | 16207721 | Martin S | 2005 | J Biol Chem | Regulated localization of Rab18 to lipid droplets: effects of lipolytic stimulation and inhibition of lipid droplet catabolism. |
| 102 | 16151827 | Ohsaki Y | 2005 | Histochem Cell Biol | Fixation and permeabilization protocol is critical for the immunolabeling of lipid droplet proteins. |
| 103 | 15838183 | Curtis LM | 2005 | Nephron Physiol | Distribution of Rab GTPases in mouse kidney and comparison with vacuolar H+-ATPase. |
| 104 | 12051743 | Kuroda TS | 2002 | Biochem Biophys Res Commun | Synaptotagmin-like protein 5: a novel Rab27A effector with C-terminal tandem C2 domains. |
| 105 | 10648831 | Schäfer U | 2000 | FEBS Lett | Isolation and characterisation of the human rab18 gene after stimulation of endothelial cells with histamine. |
| 106 | 9367688 | McMurtrie EB | 1997 | Genomics | Rab17 and rab18, small GTPases with specificity for polarized epithelial cells: genetic mapping in the mouse. |
| 107 | 7916717 | Yu H | 1993 | Gene | Gene cloning and characterization of a GTP-binding Rab protein from mouse pituitary AtT-20 cells. |
| 108 | 8223561 | Agterberg M | 1993 | Eur J Biochem | Isolation and characterization of three cDNAs coding for Rab proteins from the albumen gland of the mollusc Lymnaea stagnalis. |

## A. Monarch phenotype associations

**MONDO:8000008 (Martsolf syndrome 1):** `total` = 102. **MONDO:0030376 (Martsolf syndrome 2):** `total` = 19. Neither response has a top-level count field; counts are per association.

The pages are far larger than their 20-item limit suggests (about 150k to 190k characters each). WebFetch returned verbatim JSON for only the first ~40k characters of each page and a model summary for the rest, which it said may be misread. The middle of each page was not read verbatim, so the list below is incomplete.

Verbatim records, MONDO:8000008:

| Offset | HP ID | Label | has_count / has_total | publications |
|---|---|---|---|---|
| 0 | HP:0001763 | Pes planus | 3 / 3 | PMID:17394201, PMID:17515302 |
| 0 | HP:0005743 | Avascular necrosis of the capital femoral epiphysis | 2 / 2 | PMID:17394201 |
| 0 | HP:0000248 | Brachycephaly | 2 / 2 | PMID:17394201 |
| 0 | HP:0000518 | Cataract | 2 / 2 | PMID:17394201 |
| 0 | (object cut off) | not visible | 1 / 1 | PMID:17515302 |
| 20 | HP:0000054 | Micropenis | 2 / 2 | PMID:16532399 |
| 20 | HP:0000054 | Micropenis | 1 / 1 | PMID:17515302 |
| 20 | HP:0000568 | Microphthalmia | 3 / 3 | PMID:16532399 (onset HP:0003577, Congenital onset) |
| 20 | HP:0000568 | Microphthalmia | 1 / 1 | PMID:17515302 |
| 20 | HP:0030891 | Periventricular white matter hyperintensities | not confirmed | not confirmed |
| 40 | HP:0000272 | Malar flattening (Orphanet) | null | null |
| 40 | HP:0000252 | Microcephaly (Orphanet) | null | null |
| 40 | HP:0011800 | Midface retrusion (Orphanet) | null | null |
| 40 | HP:0007495 | Prematurely aged appearance (Orphanet) | null | null |
| 40 | HP:0000322 | Short philtrum (Orphanet) | null | null |
| 60 | HP:0000248 | Brachycephaly (Orphanet) | null | null |
| 60 | HP:0000028 | Cryptorchidism (Orphanet) | null | null |
| 60 | HP:0005280 | Depressed nasal bridge (Orphanet) | null | null |
| 60 | HP:0000218 | High palate (Orphanet) | null | null |
| 60 | HP:0003307 | Hyperlordosis (Orphanet) | null | null |
| 80 | HP:0000286 | Epicanthus (OMIM) | null | null |
| 80 | HP:0000218 | High palate (OMIM) | null | null |
| 80 | HP:0000044 | Hypogonadotropic hypogonadism (OMIM) | null | null |
| 80 | HP:0001249 | Intellectual disability (OMIM) | null | null |
| 80 | HP:0001382 | Joint hypermobility (OMIM) | null | null |
| 100 | HP:0000692 | Tooth malposition (OMIM) | null | null |
| 100 | HP:0002779 | Tracheomalacia (OMIM) | null | null |

Offset 100 was read in full (2 records). Offsets 0 to 80 are truncated after the records listed.

The model summaries for the unread middle portions contain specific counts and PMIDs, but they conflict with the verbatim text. For example, the offset-20 summary gives HP:0000322 (Short philtrum) a 2/2 count and PMID:17394201, while the verbatim offset-40 text shows it as an Orphanet record with null counts and no publications. I have left the summary-only rows out rather than present them as fact.

Verbatim records, MONDO:0030376 (offset 0, limit 20; 5 of 19 readable):

| HP ID | Label | has_count / has_total | publications |
|---|---|---|---|
| HP:0000252 | Microcephaly | 3 / 3 | PMID:30730599, PMID:23420520 |
| HP:0004322 | Short stature | 3 / 3 | PMID:30730599, PMID:23420520 |
| HP:0000455 | Broad nasal tip | 1 / 1 | PMID:30730599 |
| HP:0012385 | Camptodactyly | 1 / 1 | PMID:30730599 |
| HP:0100490 | Camptodactyly of finger | 1 / 1 | PMID:30730599 |

The remaining 14 records were only in the model summary and are unverified.

URLs read: the 7 Monarch URLs in the request (offset 0, 20, 40, 60, 80, 100 for MONDO:8000008; limit=20 for MONDO:0030376).

## B. ClinVar

- esearch `RAB3GAP2[gene] AND Martsolf`: **Count 581** (RetMax 50). Query translation: `RAB3GAP2[gene] AND Martsolf[All Fields]`.
- esearch `RAB3GAP2[gene] AND "single gene"[Properties] AND "clinsig pathogenic"[Properties]`: **Count 24**.

esummary was run on the first 15 IDs of the Martsolf list, in list order rather than re-sorted for single-gene status. All 15 list only RAB3GAP2 in `genes`, so all are single-gene variants. **None of the 15 has any allele frequency data** (`allele_freq_set` is empty in every record).

| UID | Title | Accession | Germline classification (last evaluated) | Traits |
|---|---|---|---|---|
| 5006131 | NM_012414.4(RAB3GAP2):c.343C>T (p.Gln115Ter) | VCV005006131 | Likely pathogenic (no date given) | Martsolf syndrome 1; Warburg micro syndrome 2 |
| 5006123 | NM_012414.4(RAB3GAP2):c.3213_3220delinsA (p.Tyr1071_Asp1074delinsTer), Indel | VCV005006123 | Likely pathogenic (no date given) | Martsolf syndrome 1; Warburg micro syndrome 2 |
| 5006118 | NM_012414.4(RAB3GAP2):c.3329T>G (p.Leu1110Ter) | VCV005006118 | Likely pathogenic (no date given) | Martsolf syndrome 1; Warburg micro syndrome 2 |
| 4881868 | NM_012414.4(RAB3GAP2):c.2980+1G>A | VCV004881868 | Likely pathogenic (2025/12/01) | Warburg micro syndrome 2 |
| 4823910 | NM_012414.4(RAB3GAP2):c.725del (p.Gly242fs), Deletion | VCV004823910 | Likely pathogenic (2026/04/12) | Warburg micro syndrome 2 |
| 4819066 | NM_012414.4(RAB3GAP2):c.268G>A (p.Val90Met) | VCV004819066 | Uncertain significance (2026/01/13) | Warburg micro syndrome 2 |
| 4793487 | NM_012414.4(RAB3GAP2):c.1259G>A (p.Arg420His) | VCV004793487 | Uncertain significance (2025/06/15) | Martsolf syndrome; Warburg micro syndrome 2 |
| 4792922 | NM_012414.4(RAB3GAP2):c.1779+20G>A | VCV004792922 | Likely benign (2025/08/05) | Martsolf syndrome; Warburg micro syndrome 2 |
| 4792475 | NM_012414.4(RAB3GAP2):c.2310+5G>A | VCV004792475 | Uncertain significance (2025/02/13) | Martsolf syndrome; Warburg micro syndrome 2 |
| 4792184 | NM_012414.4(RAB3GAP2):c.3262-2A>G | VCV004792184 | Likely pathogenic (2025/04/17) | Martsolf syndrome; Warburg micro syndrome 2 |
| 4792105 | NM_012414.4(RAB3GAP2):c.4041T>G (p.Leu1347=) | VCV004792105 | Likely benign (2025/03/02) | Martsolf syndrome; Warburg micro syndrome 2 |
| 4791403 | NM_012414.4(RAB3GAP2):c.3474C>T (p.His1158=) | VCV004791403 | Likely benign (2025/05/25) | Martsolf syndrome; Warburg micro syndrome 2 |
| 4790893 | NM_012414.4(RAB3GAP2):c.660T>C (p.Asp220=) | VCV004790893 | Likely benign (2025/05/01) | Martsolf syndrome; Warburg micro syndrome 2 |
| 4790817 | NM_012414.4(RAB3GAP2):c.511-8C>T | VCV004790817 | Likely benign (2026/01/12) | Martsolf syndrome; Warburg micro syndrome 2 |
| 4790482 | NM_012414.4(RAB3GAP2):c.2405G>A (p.Ser802Asn) | VCV004790482 | Uncertain significance (2025/10/08) | Martsolf syndrome; Warburg micro syndrome 2 |

Every record is single-submitter ("criteria provided, single submitter"). Two trait names are used: "Martsolf syndrome" (MONDO:0023910) and "Martsolf syndrome 1" (MONDO:8000008, OMIM 212720). Warburg micro syndrome 2 is MONDO:0013641, OMIM 614225.

URLs read: esearch (Martsolf, 581 count) and esearch (single gene plus pathogenic, 24 count), esummary batches for IDs 5006131,5006123,5006118 / 4881868,4823910,4819066 / 4793487,4792922,4792475 / 4792184,4792105,4791403 / 4790893,4790817,4790482.

## C. OLS HGNC IDs (exact label matches, one hit each)

| Query | HGNC ID |
|---|---|
| RAB3GAP1 | hgnc:17063 |
| RAB18 | hgnc:14244 |
| TBC1D20 | hgnc:16133 |
| ITPA | hgnc:6176 |
| RAB3GAP2 | hgnc:17168 |
| DMXL2 | hgnc:2938 |

## D. OLS HP exact IDs and labels

| Query | Result |
|---|---|
| Scoliosis | HP:0002650 Scoliosis |
| Osteoporosis | HP:0000939 Osteoporosis |
| Osteopathia striata | HP:0010740 Osteopathia striata |
| Talipes valgus | HP:0004684 Talipes valgus |
| Abnormal cerebral white matter morphology | HP:0002500 Abnormal cerebral white matter morphology |
| Ventriculomegaly | HP:0002119 Ventriculomegaly |
| Brain atrophy | HP:0012444 Brain atrophy |
| Growth hormone deficiency | **No exact label in top 5.** Candidates: HP:0008240 Secondary growth hormone deficiency; HP:0000824 Decreased response to growth hormone stimulation test; HP:0034323 Reduced circulating growth hormone concentration; HP:0000839 Pituitary dwarfism |
| Clinodactyly | HP:0030084 Clinodactyly |
| Hearing impairment | HP:0000365 Hearing impairment |
| Short metacarpal | HP:0010049 Short metacarpal |
| Short phalanx of finger | HP:0009803 Short phalanx of finger |
| Dental malocclusion | HP:0000689 Dental malocclusion |
| Cerebral visual impairment | HP:0100704 Cerebral visual impairment |
| Primary amenorrhea | HP:0000786 Primary amenorrhea |
| Severe intellectual disability | HP:0010864 Severe intellectual disability |
| Klippel-Feil / fused cervical vertebrae | **Klippel-Feil has no HP label.** Queried "Klippel-Feil": HP:0004602 Cervical C2/C3 vertebral fusion; HP:0002949 Fused cervical vertebrae. Queried "fused cervical vertebrae": **HP:0002949 Fused cervical vertebrae** (exact) |
| Motor delay | HP:0001270 Motor delay |
| Congestive heart failure | HP:0001635 Congestive heart failure |
| Postnatal microcephaly | **No exact label in top 5.** Candidates: HP:0000252 Microcephaly; HP:0000253 Progressive microcephaly; HP:0005484 Secondary microcephaly; HP:6001484 Postnatal deceleration of headgrowth |
| Progressive spasticity | HP:0002191 Progressive spasticity |

URLs read: 22 OLS HP search URLs (the Klippel-Feil item was queried twice).

## E. OLS MONDO IDs

| Query | Result |
|---|---|
| Warburg micro syndrome | MONDO:0016649 Warburg micro syndrome (numFound 6; also MONDO:0013638 Warburg micro syndrome 3, MONDO:0010822 Warburg micro syndrome 1, MONDO:0014296 Warburg micro syndrome 4) |
| Warburg micro syndrome 2 | MONDO:0013641 Warburg micro syndrome 2 |
| cerebrotendinous xanthomatosis | MONDO:0008948 cerebrotendinous xanthomatosis |
| galactosemia | MONDO:0018116 galactosemia (numFound 10; also MONDO:0009258 classic galactosemia, MONDO:0030105 galactosemia 4) |
| Marinesco-Sjogren syndrome | MONDO:0009567 Marinesco-Sjogren syndrome (also MONDO:0023696 Marinesco-Sjogren-like syndrome) |
| Lowe syndrome | **No exact label in top 5.** Top hit: MONDO:0010645 oculocerebrorenal syndrome (numFound 344) |
| cerebrooculofacioskeletal syndrome | **No exact label in top 5.** Candidates: MONDO:0008955 cerebrooculofacioskeletal syndrome 1; MONDO:0012553 …2; MONDO:0012554 …4; MONDO:0014696 …3; MONDO:0100506 Cockayne spectrum with or without cerebrooculofacioskeletal syndrome |

URLs read: 7 OLS MONDO search URLs.

## Gaps

- Monarch: verbatim coverage is partial (roughly the first 5 to 13 records per page). Middle sections need further reads at higher offsets, if the full list is required.
- Monarch MONDO:0030376: 14 of 19 records not read verbatim.
- ClinVar: allele frequencies are absent from all 15 records read. The 24 single-gene pathogenic records were counted but not summarised.

# Martsolf syndrome: disease characteristics report

**Scope.** This report covers Martsolf syndrome, MONDO:0023910 (Martsolf syndrome). It is caused by biallelic variants in **RAB3GAP2**, HGNC:17168 (RAB3GAP2), or **RAB3GAP1**, HGNC:17063 (RAB3GAP1). MONDO:0023910 is a grouping term for a two-member OMIM series, so findings for both subtypes are included. Evidence from the severe allelic disorder, Warburg micro syndrome (WARBM), is labelled where it is used.

**Evidence limits**
- Most papers were read as PubMed abstracts. Xu 2020, Handley 2019 and Khalesi 2021 were read as partial full text.
- The GeneReviews chapter was read only as its PubMed abstract and search excerpts.
- OMIM, Orphanet, UniProt, gnomAD and ClinicalTrials.gov pages could not be opened.
- Statements marked † come from search-result excerpts, not the source page. Check them before curation.

---

## 1. Disease information

**Overview.** Martsolf syndrome is a rare autosomal recessive disorder. Its core features are congenital cataracts, intellectual disability and hypogonadism, often with short stature, microcephaly, and hypotonia followed by leg spasticity.
- It was first described in 1978 in two brothers with severe intellectual disability, cataracts, short stature, minor digital abnormalities and primary hypogonadism. Their parents were first cousins ([PMID 677168](https://pubmed.ncbi.nlm.nih.gov/677168/)).
- It is now treated as the mild end of "RAB18 deficiency". WARBM is the severe end and accounts for more than 96% of reported, genetically defined individuals ([GeneReviews, PMID 29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)).
- A 34-patient study proposed a single "Micro/Martsolf spectrum" entity ([PMID 32740904](https://pubmed.ncbi.nlm.nih.gov/32740904/)).

**Identifiers**

| Entity | Gene | Cross-references |
|---|---|---|
| MONDO:0023910 (Martsolf syndrome) | grouping term | OMIM phenotypic series PS212720; UMLS C0796037; MedGen 208658; GARD 0025377 |
| MONDO:8000008 (Martsolf syndrome 1) | RAB3GAP2 | OMIM 212720; Orphanet 1387; MeSH C536028; SNOMED CT 722380003; UMLS C5542298; GARD 0003406 |
| MONDO:0030376 (Martsolf syndrome 2) | RAB3GAP1 | OMIM 619420; UMLS C5543626; GARD 0025555 |

- Sources: [OLS MONDO:0023910](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0023910), [MONDO:8000008](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:8000008), [MONDO:0030376](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0030376), [MedGen C5542298](https://www.ncbi.nlm.nih.gov/medgen/C5542298), [MedGen C5543626](https://www.ncbi.nlm.nih.gov/medgen/C5543626).
- Orphanet's ontology maps the disease to ICD-10 Q87.8 and ICD-11 5A61.0 ([ORDO:1387](https://www.ebi.ac.uk/ols4/api/ontologies/ordo/terms?obo_id=ORDO:1387)).
- **Curation note:** the template lists OMIM as "not recorded". The correct OMIM link for this grouping term is the series PS212720, not a single entry.

**Synonyms.** Cataract-intellectual disability-hypogonadism syndrome; cataract-mental retardation-hypogonadism (historic, discouraged); MARTS; MARTS1; MARTS2. MONDO attaches the "cataract-intellectual disability-hypogonadism" synonym to MONDO:8000008, not to MONDO:0023910.

**Source type.** The information comes from published case reports, family studies and disease-level resources. No EHR-derived data were found.

---

## 2. Etiology

**Causal factor.** The cause is germline and monogenic: biallelic variants that reduce, but do not abolish, RAB3GAP function.
- "MS is associated with variants of lesser severity with residual RAB3GAP2 function" ([PMID 32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)).
- Micro and Martsolf syndromes "represent a phenotypic continuum related to the nature and severity of the mutations present" ([PMID 23420520](https://pubmed.ncbi.nlm.nih.gov/23420520/)).

**Genetic risk factors**
- Having two carrier parents gives each child a 25% risk ([PMID 29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)).
- Parental consanguinity is common in reported families ([PMID 677168](https://pubmed.ncbi.nlm.nih.gov/677168/), [2738902](https://pubmed.ncbi.nlm.nih.gov/2738902/), [17515302](https://pubmed.ncbi.nlm.nih.gov/17515302/), [29419336](https://pubmed.ncbi.nlm.nih.gov/29419336/)).

**Other factors.** No environmental risk factor, protective factor, modifier gene or gene-environment interaction was found in the retrieved literature.

---

## 3. Phenotypes

No systematic frequency data exist for Martsolf syndrome. The counts below come from very small series. Onset is congenital for the eye findings and infantile for hypotonia and delay.

| Phenotype | HPO term | Type, course and severity | Evidence |
|---|---|---|---|
| Congenital cataract, bilateral | HP:0000519 (Developmental cataract) | Sign; congenital; usually needs surgery | Core feature. Present in 7 of 9 literature patients with RAB3GAP2 variants tabulated by [PMID 32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/) |
| Microphthalmia | HP:0000568 (Microphthalmia) | Sign; congenital, stable | 7 of 9 in the same table |
| Intellectual disability | HP:0001249 (Intellectual disability); HP:0001256 (Mild intellectual disability); HP:0002342 (Moderate intellectual disability); HP:0010864 (Severe intellectual disability) | Lifelong | Mild to moderate per [PMID 29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/). Severe in the 1978 and some later clinically diagnosed cases ([677168](https://pubmed.ncbi.nlm.nih.gov/677168/), [4045961](https://pubmed.ncbi.nlm.nih.gov/4045961/), [17394201](https://pubmed.ncbi.nlm.nih.gov/17394201/)) |
| Developmental, motor and speech delay | HP:0001263 (Global developmental delay); HP:0001270 (Motor delay); HP:0000750 (Delayed speech and language development) | Infancy | All four siblings in [PMID 29419336](https://pubmed.ncbi.nlm.nih.gov/29419336/). One woman walked at 2½ years and spoke at 3 ([32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)) |
| Hypotonia | HP:0001252 (Hypotonia) | Infantile, precedes spasticity | 5 of 9 (same table); [29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/) |
| Leg spasticity | HP:0002061 (Lower limb spasticity); HP:0001264 (Spastic diplegia); HP:0001347 (Hyperreflexia) | Slowly progressive | 7 of 9 with limb spasticity (same table) |
| Microcephaly, postnatal | HP:0005484 (Secondary microcephaly) | Acquired | 5 of 9 (same table) |
| Short stature | HP:0004322 (Short stature) | Childhood | 5 of 9 with postnatal growth retardation (same table) |
| Hypogonadotropic hypogonadism | HP:0000044 (Hypogonadotropic hypogonadism) | Endocrine laboratory finding; evident at puberty | [32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/), [17394201](https://pubmed.ncbi.nlm.nih.gov/17394201/) |
| Micropenis, undescended testes | HP:0000054 (Micropenis); HP:0000028 (Cryptorchidism) | Congenital, males | One or both in all 3 tabulated males; the 2 earlier females were reported as normal ([32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)) |
| Failed puberty | HP:0000823 (Delayed puberty); HP:0000786 (Primary amenorrhea) | Adolescence; hormone-responsive | One woman, presenting at 17 ([32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)) |
| Optic atrophy | HP:0000648 (Optic atrophy) | Progressive | 3 of 9 with pale or atrophic discs (same table) |
| Facial features | HP:0000327 (Hypoplasia of the maxilla); HP:0000322 (Short philtrum); HP:0000455 (Broad nasal tip); HP:0000692 (Tooth malposition) | Congenital, stable | [3409931](https://pubmed.ncbi.nlm.nih.gov/3409931/), [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5542298) |
| Hand findings | HP:0010049 (Short metacarpal); HP:0009803 (Short phalanx of finger); HP:0001382 (Joint hypermobility) | Congenital | [3409931](https://pubmed.ncbi.nlm.nih.gov/3409931/), [17394201](https://pubmed.ncbi.nlm.nih.gov/17394201/) |
| Spine, foot and hip | HP:0002650 (Scoliosis); HP:0004684 (Talipes valgus); HP:0001763 (Pes planus); HP:0005743 (Avascular necrosis of the capital femoral epiphysis) | Childhood | Perthes-like hip change in 2 of 2 Japanese siblings ([17394201](https://pubmed.ncbi.nlm.nih.gov/17394201/)) |
| Heart disease | HP:0001638 (Cardiomyopathy); HP:0001635 (Congestive heart failure) | Potentially severe | One sibling pair ([2738902](https://pubmed.ncbi.nlm.nih.gov/2738902/)). See the ITPA warning in Section 10 |
| Growth hormone deficiency | none assigned | Laboratory finding | Severe, in one sibling report ([17394201](https://pubmed.ncbi.nlm.nih.gov/17394201/)) |
| Hearing loss, low-tone | HP:0000365 (Hearing impairment) | Late infancy | One patient ([32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)) |

- **Reliability of counts.** The Xu table draws on three papers (2, 3 and 4 patients). Its intellectual disability and delay counts looked inconsistent with the source reports, so they are omitted.
- **Subtype 2 (RAB3GAP1).** HPO-based annotations list microcephaly and short stature in 3 of 3 patients each, and camptodactyly in 1 of 1: HP:0012385 (Camptodactyly) ([Monarch, MONDO:0030376](https://api.monarchinitiative.org/v3/api/entity/MONDO:0030376/biolink:DiseaseToPhenotypicFeatureAssociation?limit=20)).
- **Behaviour and quality of life.** No behavioural phenotype or quality-of-life instrument data (EQ-5D, SF-36) were found. Vision, mobility and learning are the domains most likely to limit daily life; this is an inference from the phenotype. One woman attended a school for the visually impaired and then a special-needs school ([PMID 32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)).

---

## 4. Genetic and molecular information

**Causal genes**

| Gene | Locus / OMIM | Product | Role |
|---|---|---|---|
| HGNC:17168 (RAB3GAP2) | 1q41 / 609275 | Non-catalytic subunit (p150) | Main Martsolf gene; also causes WARBM2 |
| HGNC:17063 (RAB3GAP1) | 2q21.3 / 602536 | Catalytic subunit (p130) | Martsolf syndrome 2; commonest WARBM gene |
| HGNC:16133 (TBC1D20) | 20p13 / 611663 | RAB1/RAB2 GAP | One family reported as Martsolf syndrome |
| HGNC:14244 (RAB18) | 10p12.1 / 602207 | Target GTPase | WARBM; no Martsolf-labelled case retrieved |

Sources: [NCBI Gene records](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=25782,22930,22931,128637), [PMID 18413245](https://pubmed.ncbi.nlm.nih.gov/18413245/), [PMID 32162791](https://pubmed.ncbi.nlm.nih.gov/32162791/).

**Contribution of each gene**
- Among 144 Micro and 9 Martsolf families combined, mutations were found in RAB3GAP1 in 41%, RAB3GAP2 in 7% and RAB18 in 5% ([PMID 23420520](https://pubmed.ncbi.nlm.nih.gov/23420520/)).
- About 44% of Martsolf cases carry RAB3GAP1 or RAB3GAP2 variants, so many clinically diagnosed cases lack a molecular cause ([PMID 30856165](https://pubmed.ncbi.nlm.nih.gov/30856165/)).
- In a later series, all 7 Martsolf patients had RAB3GAP2 variants ([PMID 32740904](https://pubmed.ncbi.nlm.nih.gov/32740904/)).

**Variants reported with a Martsolf or intermediate phenotype**

| Variant | Class | Context |
|---|---|---|
| RAB3GAP2 p.(Gly1052Cys) | Missense that also disrupts splicing | Original 2006 family ([16532399](https://pubmed.ncbi.nlm.nih.gov/16532399/); protein change from [32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)) |
| RAB3GAP2 c.1276C>T, p.(Arg426Cys) | Missense | Two families of different ethnic origin† ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK475670/)) |
| RAB3GAP2 c.387-2A>G | Splice acceptor; pathogenic (PVS1, PM2, PP3); gnomAD frequency 4.1 × 10⁻⁶ | Adult woman ([32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)) |
| RAB3GAP2 c.1283C>A | Missense; likely pathogenic; not listed in gnomAD | Same woman, presumed in trans, phase untested ([32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)) |
| RAB3GAP2 c.1998+1G>A, homozygous | Splice donor | Four Turkish siblings, intermediate phenotype ([29419336](https://pubmed.ncbi.nlm.nih.gov/29419336/)) |
| RAB3GAP1 c.2607-1G>C, homozygous | Splice acceptor; exon skipping, reduced mRNA | Turkish female ([30730599](https://pubmed.ncbi.nlm.nih.gov/30730599/)) |
| TBC1D20 c.1060C>T, p.(Arg354Ter), homozygous | Nonsense | Two Iranian siblings ([32162791](https://pubmed.ncbi.nlm.nih.gov/32162791/)) |

**Curation warnings**
- For c.1283C>A, the paper gives both p.(Arg428Glu) and p.(Ala428Glu). A C>A change at the second base of a codon can turn alanine into glutamate but not arginine into glutamate. Ala428Glu is therefore the likely correct form. This is my inference; confirm it against the reference transcript.
- An isolated-cataract study labelled RAB3GAP1 c.491C>G as "associated with Martsolf syndrome", but the child was ascertained for isolated cataract ([PMID 40336307](https://pubmed.ncbi.nlm.nih.gov/40336307/)). Treat this as weak evidence.

**ClinVar.** A search returned 24 single-gene RAB3GAP2 records classed as pathogenic ([query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmax=50&term=RAB3GAP2[gene]+AND+%22single+gene%22[Properties]+AND+%22clinsig+pathogenic%22[Properties])). All 15 records I sampled from the broader RAB3GAP2/Martsolf search were single-submitter entries. They included likely pathogenic c.343C>T (p.Gln115Ter), VCV005006131, and c.3262-2A>G, VCV004792184.

**Functional consequence and origin.** The effect is partial loss of function, and the variants are germline. No somatic role, dominant-negative effect or gain of function was found.

**Structural and chromosomal findings.** Most of this evidence comes from WARBM:
- whole-gene deletion of RAB3GAP1 in one Micro patient ([32740904](https://pubmed.ncbi.nlm.nih.gov/32740904/));
- a deletion removing 4 of 24 RAB3GAP1 exons ([36553631](https://pubmed.ncbi.nlm.nih.gov/36553631/));
- segmental paternal isodisomy of chromosome 2 ([32599602](https://pubmed.ncbi.nlm.nih.gov/32599602/));
- a WARBM-like phenotype with a 9.6 Mb deletion at 1q43-qter and no variant in the four genes ([25899426](https://pubmed.ncbi.nlm.nih.gov/25899426/)).

**Modifiers and epigenetics.** No disease-specific data were found.

---

## 5. Environmental information

No environmental, lifestyle or infectious contributor was identified. This section is not applicable to a fully penetrant-appearing recessive disorder, although penetrance has not been formally measured.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. **Biallelic hypomorphic variants** in RAB3GAP2 or RAB3GAP1 **lead to** reduced amount or function of the RAB3GAP heterodimer. *Demonstrated at RNA level for some splice variants* ([30730599](https://pubmed.ncbi.nlm.nih.gov/30730599/), [16532399](https://pubmed.ncbi.nlm.nih.gov/16532399/)).
2. Reduced RAB3GAP **results in** loss of guanine nucleotide exchange on RAB18, so RAB18 is not activated or targeted to the endoplasmic reticulum (ER). *Demonstrated in cells* ([24891604](https://pubmed.ncbi.nlm.nih.gov/24891604/)).
3. RAB18 failure **leads to** four cellular branches:
   - **3a. ER structure.** Tubular ER networks are disrupted and ER sheets spread. *Demonstrated in cells* ([24891604](https://pubmed.ncbi.nlm.nih.gov/24891604/)).
   - **3b. Autophagy.** Autophagic activity falls and ubiquitinated proteins accumulate. *Demonstrated in human fibroblasts* ([28342870](https://pubmed.ncbi.nlm.nih.gov/28342870/), [25495476](https://pubmed.ncbi.nlm.nih.gov/25495476/)).
   - **3c. Lipids.** Lipid droplets become abnormal and cholesterol synthesis is impaired. *Demonstrated in cells, with conflicting droplet data* ([24239381](https://pubmed.ncbi.nlm.nih.gov/24239381/), [37774976](https://pubmed.ncbi.nlm.nih.gov/37774976/), [29949452](https://pubmed.ncbi.nlm.nih.gov/29949452/)).
   - **3d. Neuronal development.** Neuronal migration slows and neurite growth is reduced. *Demonstrated in mouse cortex and human stem-cell-derived neurons* ([26879639](https://pubmed.ncbi.nlm.nih.gov/26879639/), [37385458](https://pubmed.ncbi.nlm.nih.gov/37385458/)).
4. **A parallel branch from step 1:** loss of GAP activity on RAB3 **leads to** excess GTP-bound Rab3A and altered glutamate release. *Demonstrated in p130-deficient mice* ([16782817](https://pubmed.ncbi.nlm.nih.gov/16782817/)). *Its contribution to human disease is uncertain.*
5. These cellular defects **result in** tissue phenotypes:
   - **Lens:** steps 3a–3c lead to lens opacity. *The cataract is demonstrated in RAB18-mutant mice; the cellular link is inferred* ([24764192](https://pubmed.ncbi.nlm.nih.gov/24764192/)).
   - **Brain:** step 3d leads to microcephaly, cortical and callosal changes, and intellectual disability. *Partly demonstrated in WARBM tissue* ([41413608](https://pubmed.ncbi.nlm.nih.gov/41413608/)).
   - **Long axons:** cytoskeletal disorganisation and axon degeneration lead to spasticity or weakness. *Axon defects are demonstrated in mice; the link to human spasticity is inferred* ([24764192](https://pubmed.ncbi.nlm.nih.gov/24764192/), [25779931](https://pubmed.ncbi.nlm.nih.gov/25779931/)).
   - **Hypothalamus and pituitary:** disturbed secretion leads to low LH and FSH, then hypogonadism. *The hormone pattern is demonstrated in patients; the cellular step is inferred* ([32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)).
6. **Residual RAB3GAP activity** results in the milder Martsolf picture instead of WARBM. *Supported by genotype-phenotype correlation* ([23420520](https://pubmed.ncbi.nlm.nih.gov/23420520/)).

### Supporting detail

**Protein dysfunction**
- "The Rab3GAP complex localizes to the endoplasmic reticulum (ER) and is necessary for ER targeting of Rab18." ([PMID 24891604](https://pubmed.ncbi.nlm.nih.gov/24891604/))
- The same study tested disease-linked residues Rab3GAP1 T18P and E24V and Rab3GAP2 R426C. These changes "result in loss of the Rab18 GEF and membrane-targeting activities".
- **Unresolved tension:** R426C is a Martsolf allele†, yet it lost GEF activity in that assay. This does not fit neatly with a residual-function model, so the "hypomorphic" label should be allele-specific.
- A 2025 cryo-EM study resolved the RAB3GAP catalytic core. It found that the RAB3GAP2 N-terminal domain binds RAB3GAP1 and suggested autoinhibition by the RAB3GAP2 C-terminal domain ([PMID 39779760](https://pubmed.ncbi.nlm.nih.gov/39779760/)).
- GO terms: GO:0005085 (guanyl-nucleotide exchange factor activity); GO:0005096 (GTPase activator activity); GO:0071786 (endoplasmic reticulum tubular network organization).

**Autophagy**
- RAB3GAP1 and RAB3GAP2 modulate autophagosome biogenesis. This depends on RAB3GAP1 GAP activity but not on RAB3 ([PMID 25495476](https://pubmed.ncbi.nlm.nih.gov/25495476/)).
- In flies, the Rab3GAP-Rab18 module promotes autolysosome maturation by binding the Vps34 complex ([PMID 32248620](https://pubmed.ncbi.nlm.nih.gov/32248620/)).
- Fibroblasts from two siblings with a homozygous RAB3GAP2 missense variant had defective autophagic flux. Their disease was a muscular dystrophy without eye anomalies, not Martsolf syndrome ([PMID 35274444](https://pubmed.ncbi.nlm.nih.gov/35274444/)).
- GO term: GO:0016236 (macroautophagy).

**Metabolic changes**
- The precursor lathosterol, CHEBI:17168 (5alpha-cholest-7-en-3beta-ol), accumulates in RAB18-null HeLa cells and RAB3GAP1-deficient patient fibroblasts. New synthesis of CHEBI:16113 (cholesterol) is impaired ([PMID 37774976](https://pubmed.ncbi.nlm.nih.gov/37774976/)).
- Lipid-droplet data conflict. RAB18- and RAB3GAP1-deficient patient fibroblasts have abnormal droplets ([24239381](https://pubmed.ncbi.nlm.nih.gov/24239381/)). A breast cancer cell line study concluded that Rab18 "is not a general, necessary component" of droplet biogenesis or turnover ([29949452](https://pubmed.ncbi.nlm.nih.gov/29949452/)). The role may be cell-type dependent.
- GO terms: GO:0034389 (lipid droplet organization); GO:0006695 (cholesterol biosynthetic process).

**Hypogonadism**
- Low LH (0.2 IU/L) and FSH (0.8 IU/L) in an adult woman, and GnRH non-response in Japanese siblings, point to a hypothalamic or pituitary defect ([32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/), [17394201](https://pubmed.ncbi.nlm.nih.gov/17394201/)).
- The original 1978 brothers were instead described as having primary hypogonadism ([677168](https://pubmed.ncbi.nlm.nih.gov/677168/)).
- One candidate mechanism involves DMXL2 (rabconnectin-3α), found in GnRH axon terminals and in LH/FSH cells. Reduced Dmxl2 in mouse neurons delays puberty and lowers GnRH neuron number ([25248098](https://pubmed.ncbi.nlm.nih.gov/25248098/)). A direct link to Martsolf syndrome is unproven.
- RAB18 also negatively regulates secretory granule transport in neuroendocrine cells ([17488286](https://pubmed.ncbi.nlm.nih.gov/17488286/)).

**Synaptic function.** Fly Rab3-GAP is required for synaptic homeostasis at a late stage of vesicle release ([21338884](https://pubmed.ncbi.nlm.nih.gov/21338884/)). GO term: GO:0016079 (synaptic vesicle exocytosis).

**Molecular profiling.** No Martsolf-specific omics dataset was found. The nearest evidence is from WARBM:
- Fetal WARBM brain showed cortical plate thinning, fewer SOX2+ progenitors, fewer DCX+ and CTIP2+ neurons, and increased caspase-3 ([41413608](https://pubmed.ncbi.nlm.nih.gov/41413608/)).
- Proximity proteomics found 28 RAB18 interactions that depend on the RAB3GAP complex ([37774976](https://pubmed.ncbi.nlm.nih.gov/37774976/)).

**Immune involvement and epigenetics.** No evidence was found for either.

**Cell types.** CL:0002224 (lens epithelial cell); CL:0011004 (lens fiber cell); CL:0010012 (cerebral cortex neuron); CL:0011111 (hypothalamic gonadotropin-releasing hormone neuron); CL:0000437 (gonadtroph). Lens and endocrine cell assignments are inferred from the phenotype.

---

## 7. Anatomical structures affected

| Level | Structures |
|---|---|
| Primary organs | UBERON:0000970 (eye); UBERON:0000965 (lens of camera-type eye); UBERON:0000955 (brain); UBERON:0000956 (cerebral cortex); UBERON:0002336 (corpus callosum) |
| Motor pathway | UBERON:0002707 (corticospinal tract); UBERON:0002240 (spinal cord). Inferred from spasticity |
| Endocrine | UBERON:0001898 (hypothalamus); UBERON:0000007 (pituitary gland); UBERON:0000991 (gonad); UBERON:0000473 (testis) |
| Subcellular | GO:0005789 (endoplasmic reticulum membrane); GO:0005811 (lipid droplet); GO:0008021 (synaptic vesicle) |

- **Laterality:** cataracts are bilateral in the reported cases.
- **Brain imaging is variable.** Findings include frontal and temporal atrophy with mild ventricular enlargement ([17394201](https://pubmed.ncbi.nlm.nih.gov/17394201/)), white matter change ([17515302](https://pubmed.ncbi.nlm.nih.gov/17515302/)), and a structurally normal brain ([32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/), [32162791](https://pubmed.ncbi.nlm.nih.gov/32162791/)).
- **Secondary involvement:** skeleton (hips, spine, feet) and, rarely, the heart.

---

## 8. Temporal development

- **Onset:** neonatal ([ORDO:1387](https://www.ebi.ac.uk/ols4/api/ontologies/ordo/terms?obo_id=ORDO:1387)). In RAB3GAP2 disease, lens echogenicity has been seen on fetal ultrasound ([42106822](https://pubmed.ncbi.nlm.nih.gov/42106822/)).
- **Typical sequence** (assembled from the cited reports; no formal staging exists):
  1. Birth to early weeks: cataracts and genital anomalies in males.
  2. Infancy: hypotonia and developmental delay.
  3. Childhood: slowly progressive leg spasticity, microcephaly and short stature.
  4. Adolescence: absent or incomplete puberty.
- **Course:** chronic and lifelong. Cognition is not described as regressing. Spasticity progresses more slowly than in WARBM† ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK475670/)).
- **Remission:** not described.
- **Critical periods:** early infancy for cataract surgery, and puberty for hormone replacement. This is an inference from general practice, not from Martsolf-specific trials.

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). Affected siblings of opposite sex supported this in 1988 ([3409931](https://pubmed.ncbi.nlm.nih.gov/3409931/)).
- **Prevalence:** below 1 per 1,000,000, with about 20 cases or families recorded by Orphanet ([ORDO:1387](https://www.ebi.ac.uk/ols4/api/ontologies/ordo/terms?obo_id=ORDO:1387)). Incidence is unknown.
- **Genetically confirmed cases are fewer.** GeneReviews (2018) counted eight Martsolf individuals†; seven more were reported in 2020 ([32740904](https://pubmed.ncbi.nlm.nih.gov/32740904/)).
- **Penetrance:** not formally estimated.
- **Expressivity:** variable. In the TBC1D20 family, the brother had spastic quadriplegia while his sister had only mild hyperreflexia ([32162791](https://pubmed.ncbi.nlm.nih.gov/32162791/)).
- **Anticipation and germline mosaicism:** no reports found.
- **Founder effects:** none established for Martsolf syndrome. RAB18 p.Leu24Gln is a founder variant in Pakistani WARBM families ([21473985](https://pubmed.ncbi.nlm.nih.gov/21473985/)).
- **Populations:** the original family was Polish Jewish and another was Sephardic ([4045961](https://pubmed.ncbi.nlm.nih.gov/4045961/)). Non-Jewish, Turkish, Japanese and Iranian patients followed ([2896798](https://pubmed.ncbi.nlm.nih.gov/2896798/), [17515302](https://pubmed.ncbi.nlm.nih.gov/17515302/), [17394201](https://pubmed.ncbi.nlm.nih.gov/17394201/), [32162791](https://pubmed.ncbi.nlm.nih.gov/32162791/)). No ethnic restriction is supported.
- **Sex ratio and carrier frequency:** both sexes are affected. No ratio or carrier frequency was retrieved.

---

## 10. Diagnostics

**Diagnostic basis.** GeneReviews allows two routes ([PMID 29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)):
1. suggestive clinical and imaging findings plus biallelic pathogenic variants in RAB3GAP1, RAB3GAP2, RAB18 or TBC1D20; or
2. clinical criteria alone, when testing is unavailable or negative.

**Clinical tests**
- **Eye:** slit-lamp and fundus examination; visual evoked potentials where vision is poor.
- **Brain MRI:** look for polymicrogyria, a thin corpus callosum, atrophy and white matter change. These are common in the combined Micro/Martsolf cohort ([32740904](https://pubmed.ncbi.nlm.nih.gov/32740904/)). A normal scan does not exclude Martsolf syndrome.
- **Endocrine:** LH, FSH, sex steroids, GnRH stimulation, and growth hormone testing if growth is poor.
- **Heart:** echocardiography is reasonable given the sibling report and the ITPA mimic. This is my suggestion, not a guideline.
- **Biomarkers:** none is validated. Lathosterol accumulation is a cell-based research finding.

**Genetic testing**
- NCIT:C101295 (Whole Exome Sequencing) has made most recent diagnoses. A cataract or intellectual disability panel should include all four genes.
- Add copy-number analysis, because exon and whole-gene deletions occur ([32740904](https://pubmed.ncbi.nlm.nih.gov/32740904/), [36553631](https://pubmed.ncbi.nlm.nih.gov/36553631/)).
- RNA studies or minigene assays help with splice variants, as shown for RAB3GAP2 c.304+5G>T ([42106822](https://pubmed.ncbi.nlm.nih.gov/42106822/)). Genome sequencing is a logical next step if exome is negative.
- Microarray can detect deletions such as 1q43-qter ([25899426](https://pubmed.ncbi.nlm.nih.gov/25899426/)). Mitochondrial DNA and repeat-expansion testing are not indicated by known mechanisms.

**Differential diagnosis**

| Condition | Distinguishing features |
|---|---|
| MONDO:0016649 (Warburg micro syndrome) | Severe to profound disability; spastic diplegia in the first year progressing to quadriplegia ([29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)) |
| ITPase deficiency, HGNC:6176 (ITPA) | Martsolf-like, but with lethal infantile dilated cardiomyopathy; found in 2 of 85 mutation-negative probands ([30856165](https://pubmed.ncbi.nlm.nih.gov/30856165/)) |
| TBC1D20-related disease | Glaucoma, unusual with the other three genes† ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK475670/)); seen with seizures and osteoporosis in one family ([32162791](https://pubmed.ncbi.nlm.nih.gov/32162791/)) |
| CTDP1-related cataract, facial dysmorphism and neuropathy | Neuropathy and myopathy† ([GeneReviews EPG5 table](https://www.ncbi.nlm.nih.gov/books/NBK584989/table/epg5.T.multisystem_disorders_in_the_diff/)) |
| RAB3GAP2 muscular dystrophy-short stature | Limb-girdle weakness, ptosis, no eye anomalies ([35274444](https://pubmed.ncbi.nlm.nih.gov/35274444/)) |

**Screening.** No newborn screening programme was identified. Carrier testing of at-risk relatives is possible once the family variants are known ([29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)).

---

## 11. Outcome and prognosis

- **Survival:** MedlinePlus states that neither Martsolf nor Warburg micro syndrome affects life expectancy† ([MedlinePlus](https://medlineplus.gov/genetics/condition/rab18-deficiency)). No survival cohort supports a numerical estimate. Early cardiac death should prompt ITPA testing.
- **Mobility:** three of eight reported Martsolf individuals could walk with assistance† ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK475670/)).
- **Vision:** it often stays poor despite early surgery, probably because of optic atrophy and cortical visual impairment ([29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)). Impairment is milder than in WARBM†.
- **Complications:** contractures, hip and spine deformity, feeding difficulty, seizures and untreated hypogonadism.
- **Prognostic factors:** residual gene function is the best available predictor. Truncating RAB3GAP2 variants track with WARBM ([32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)). No prognostic biomarker exists.

---

## 12. Treatment

There is no disease-modifying therapy. Care is "symptomatic and supportive" in the sense used by GeneReviews and is best delivered by a multidisciplinary team ([29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)).

| Intervention | NCIT term | Target and evidence |
|---|---|---|
| Cataract removal | NCIT:C157809 (Cataract Surgery) | "Cataracts are usually removed surgically." ([29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)) |
| Sex steroid replacement | NCIT:C15599 (Hormone Replacement Therapy) | One woman developed secondary sexual characteristics, a growth spurt and menses ([32376645](https://pubmed.ncbi.nlm.nih.gov/32376645/)) |
| Surgery for undescended testes | NCIT:C111066 (Orchiopexy) | May be needed ([29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)) |
| Physical therapy and mobility equipment | NCIT:C15302 (Physical Therapy) | Progressive spasticity ([29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)) |
| Developmental support | NCIT:C121351 (Occupational Therapy); NCIT:C159273 (Speech Language Therapy); NCIT:C159269 (Special Education) | GeneReviews advises standard practice for delay; these specific therapies are my mapping |
| Seizure treatment | none assigned | By seizure type, under a neurologist ([29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)) |
| Antispasticity drugs | NCIT:C28858 (Baclofen); NCIT:C163032 (Botulinum Toxin) | General practice options; no Martsolf-specific evidence retrieved |

- **Surveillance:** regular review by ophthalmology, neurology, development, feeding/nutrition and endocrinology ([29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)).
- **Advanced or experimental therapy:** web searches found no gene, cell or RNA therapy and no trial. ClinicalTrials.gov could not be queried directly, so this is not confirmed.
- **Preclinical caution:** silencing RAB3GAP2 reduced oxidative injury in a chemically induced mouse cataract model ([41271057](https://pubmed.ncbi.nlm.nih.gov/41271057/)). This runs opposite to the human loss-of-function mechanism and should not be read as a therapy for Martsolf syndrome.
- **Response rates, pharmacogenomics and algorithms:** no data available.

---

## 13. Prevention

- **Primary:** NCIT:C15240 (Genetic Counseling) for affected families. "At conception, each sib of an affected individual has a 25% chance of" being affected; 50% are carriers ([29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)).
- **Reproductive options:** carrier testing, prenatal testing and preimplantation genetic testing are possible once the variants are known ([29300443](https://pubmed.ncbi.nlm.nih.gov/29300443/)).
- **Secondary:** fetal lens ultrasound in at-risk pregnancies. In a WARBM family, lens echogenicity was seen at 13 weeks 4 days ([27256633](https://pubmed.ncbi.nlm.nih.gov/27256633/)).
- **Tertiary:** early cataract care, contracture prevention, hip and spine monitoring, and timely puberty assessment.
- **Not applicable:** disease-specific immunisation, behavioural, environmental and public health measures.

---

## 14. Other species and natural disease

Naturally occurring disease is known in dogs, NCBITaxon:9615 (Canis lupus familiaris). All reports involve **RAB3GAP1**, resemble WARBM more than Martsolf syndrome, and show homozygosity in affected dogs.

| Breed | Variant | Findings |
|---|---|---|
| Black Russian Terrier | c.743delC | Neuropathy, microphthalmia, cataracts, miotic pupils, spongiform change ([26607784](https://pubmed.ncbi.nlm.nih.gov/26607784/)) |
| Rottweiler | c.743delC | Neuronal vacuolation and spinocerebellar degeneration; all 8 affected dogs homozygous ([26968732](https://pubmed.ncbi.nlm.nih.gov/26968732/)) |
| Alaskan Husky | 218-bp SINE insertion in exon 7 | Polyneuropathy, eye abnormalities, neuronal vacuolation; 43 affected dogs ([26596647](https://pubmed.ncbi.nlm.nih.gov/26596647/)) |

- **RAB3GAP2 orthologues (NCBI Gene):** mouse 98732, rat 289350, zebrafish 368905, dog 478964.
- **RAB3GAP1 orthologues (NCBI Gene):** mouse 226407, rat 304759, zebrafish 777744, dog 476127.
- **Comparison:** dogs show peripheral neuropathy and neuronal vacuolation, which are not typical Martsolf features.
- **Transmission:** none; this is an inherited disorder with no zoonotic potential.
- **Gap:** no natural RAB3GAP2 disease in animals was found.

---

## 15. Model organisms

No model carrying a Martsolf-specific hypomorphic allele was found. Existing models reflect stronger loss of the pathway.

| Model | Recapitulates | Limitations |
|---|---|---|
| Rab18-mutant mouse, NCBITaxon:10090 (Mus musculus) ([24764192](https://pubmed.ncbi.nlm.nih.gov/24764192/)) | Congenital nuclear cataract, atonic pupils, progressive hind-limb weakness | "Rab18-mutant mice are viable and fertile." Hypogonadism is not modelled |
| Rab18 ENU mouse ([25779931](https://pubmed.ncbi.nlm.nih.gov/25779931/)) | Small eyes and testes, axon degeneration; rescued by a Rab18 transgene | Sensory rather than motor axon loss |
| Rab18 CRISPR knockout mouse ([40157288](https://pubmed.ncbi.nlm.nih.gov/40157288/)) | Small eyes, hind-limb weakness, altered lipid and autophagy genes | Three animals per group |
| Rab3gap1 (p130) knockout mouse ([16782817](https://pubmed.ncbi.nlm.nih.gov/16782817/)) | Excess Rab3A-GTP and altered synaptic plasticity | Milder than human or canine disease ([26596647](https://pubmed.ncbi.nlm.nih.gov/26596647/)) |
| Tbc1d20 blind-sterile and ZFN mice ([24239381](https://pubmed.ncbi.nlm.nih.gov/24239381/), [25476608](https://pubmed.ncbi.nlm.nih.gov/25476608/)) | Severe cataracts, male infertility | The defect is testicular, unlike the central hypogonadism in patients |
| Zebrafish, NCBITaxon:7955 (Danio rerio) ([16532399](https://pubmed.ncbi.nlm.nih.gov/16532399/), [21473985](https://pubmed.ncbi.nlm.nih.gov/21473985/)) | rab3gap2 expression restricted to the central nervous system; rab18 knockdown supports a developmental role | Expression and knockdown data only |
| Fly Rab3GAP2 mutant, NCBITaxon:7227 (Drosophila melanogaster) ([32248620](https://pubmed.ncbi.nlm.nih.gov/32248620/)) | Reduced motility and autophagic degradation | No lens or endocrine equivalent |
| Patient fibroblasts and human stem-cell-derived neurons ([37774976](https://pubmed.ncbi.nlm.nih.gov/37774976/), [37385458](https://pubm

I have enough retrieved material now. Let me get the GeneReviews and OMIM detail from the accessible mirror, then write the report.

I have retrieved enough across clinical, genetic, mechanistic, ontology, and epidemiologic sources. Writing the report now.

The report is complete. Since file-writing wasn't permitted, here is the full report inline.

---

# Comprehensive Research Report: Martsolf Syndrome

**Disease:** Martsolf syndrome · **MONDO:0023910 (Martsolf syndrome)** · Causal genes **RAB3GAP2** (HGNC:17168) and **RAB3GAP1** (HGNC:17063)

**Scope note / interpretation adopted:** The MONDO ID given in the template (MONDO:0023910, "Martsolf syndrome") is the umbrella term that groups two molecularly defined entities confirmed via OLS/MONDO and MedGen in this session: **Martsolf syndrome 1 (MARTS1; OMIM 212720; MONDO:8000008)**, caused by biallelic **RAB3GAP2** variants, and **Martsolf syndrome 2 (MARTS2; OMIM 619420; MONDO:0030376)**, caused by biallelic **RAB3GAP1** variants. Because the template lists RAB3GAP2 first and gives the umbrella MONDO ID, this report treats **RAB3GAP2-related Martsolf syndrome as the primary subject**, with RAB3GAP1 (MARTS2) and the broader "RAB18 deficiency / Warburg Micro–Martsolf spectrum" covered throughout. Both genes encode the two subunits of the same enzyme complex (RAB3GAP), and the two syndromes are the mild end of a single clinical/genetic continuum whose severe end is Warburg Micro syndrome (WARBM). A recurring theme in the retrieved literature is that Martsolf syndrome arises from **hypomorphic (residual-function) variants**, whereas complete loss of function causes Warburg Micro syndrome (Handley et al. 2013, PMID 23420520; Borck et al. 2011, PMID 20967465; Xu et al. 2020, PMID 32376645).

**Evidence-source caveat:** All factual claims were retrieved this session, chiefly from PubMed/E-utilities abstracts (verbatim), Europe PMC full text (partial), OLS4 ontology lookups, the Monarch Initiative API, ClinVar via E-utilities, Orphanet via OLS (ORDO:1387), MedGen, and MedlinePlus/GeneReviews via web search. Several primary portals (live OMIM entry pages, live GeneReviews HTML, UniProt, MalaCards, ClinicalTrials.gov, orpha.net HTML, PMC article HTML) **refused automated fetches**; where their content appears it is from the GeneReviews chapter text retrieved via E-utilities efetch of PMID 29300443, from MedGen/Monarch/OLS structured records, or from search-engine snippets, and is flagged as such. Direct quotes from abstracts are verbatim (≤125 characters).

---

## 1. Disease Information

**Overview.** Martsolf syndrome is a rare autosomal-recessive multisystem disorder whose cardinal triad is **congenital cataracts, impaired intellectual development, and hypogonadism**, with postnatal microcephaly, short stature, variable facial dysmorphism, and a neurological course of infantile hypotonia evolving to slowly progressive (mainly lower-limb) spasticity. It was first delineated by Martsolf, Hunter and Haworth in two severely affected brothers of consanguineous parents (Martsolf et al. 1978, *Am J Med Genet* 1(3):291–9, **PMID 677168**; verbatim: *"Their parents were first cousins."*). It is now understood to be the **mild phenotypic pole of the "RAB18 deficiency" / Warburg Micro–Martsolf spectrum** (GeneReviews "RAB18 Deficiency," Handley & Sheridan, **PMID 29300443**; MedlinePlus Genetics "RAB18 deficiency").

**Key identifiers (retrieved):**
- **MONDO:** MONDO:0023910 (umbrella); MONDO:8000008 (MARTS1); MONDO:0030376 (MARTS2) — OLS4.
- **OMIM:** 212720 (MARTS1); 619420 (MARTS2); phenotypic series PS212720 — OMIM esummary + MONDO xrefs.
- **Orphanet:** ORPHA:1387 ("Cataract-intellectual disability-hypogonadism syndrome").
- **ICD-10:** Q87.8; **ICD-11:** 5A61.0 (ORDO:1387 xrefs).
- **MeSH:** C536028. **UMLS:** C0796037 (umbrella), C5542298 (MARTS1), C5543626 (MARTS2). **MedGen:** 208658 / 1778114 / 1779703. **GARD:** 0003406, 0025555, 0025377. **SNOMED CT:** 722380003. **DOID:** 0111586.

**Synonyms (OLS, MedGen):** "Cataract–intellectual disability–hypogonadism syndrome"; "cataract–mental retardation–hypogonadism" (historic/discouraged); "Congenital cataract with intellectual disability and hypogonadotropic hypogonadism syndrome"; abbreviations MARTS, MARTS1, MARTS2.

**Data derivation.** Knowledge is **disease-level and case-based**, aggregated from individual case reports and small consanguineous kindreds (not EHR cohorts), plus a few larger molecular series (Handley 2013 PMID 23420520, 144 Micro + 9 Martsolf families; Abdel-Hamid 2020 PMID 32740904, 34 patients incl. 7 Martsolf) and model/in-vitro mechanistic studies.

---

## 2. Etiology

**Primary cause — genetic (Mendelian, autosomal recessive).**
- **RAB3GAP2** (OMIM 609275; "RAB3 GTPase-activating protein, noncatalytic subunit"; HGNC:17168; Gene 25782; 1q41) → MARTS1. Established by Aligianis et al. 2006 (*Am J Hum Genet* 78:702–7, **PMID 16532399**; verbatim *"We identified a homozygous missense mutation in the noncatalytic subunit"*).
- **RAB3GAP1** (OMIM 602536; "catalytic subunit"; HGNC:17063; Gene 22930; 2q21.3) → MARTS2 (Koparir 2019, **PMID 30730599**).

The two proteins form the heterodimeric **RAB3GAP** complex (catalytic p130 = RAB3GAP1; noncatalytic p150 = RAB3GAP2; Sakane 2008, PMID 18413245). In the wider spectrum, LoF variants in **RAB18** (OMIM 602207; HGNC:14244) and **TBC1D20** (OMIM 611663; HGNC:16133) cause the same phenotypes, and TBC1D20 has been reported in a Martsolf-type case (Hozhabri 2020, PMID 32162791). A **Martsolf-like** phenotype with lethal infantile dilated cardiomyopathy is caused by **ITPA/ITPase deficiency** (Handley 2019, PMID 30856165) — a phenocopy, not RAB3GAP-related.

**No environmental, infectious, or acquired cause.** Onset is congenital/genetic.

### Risk factors
- **Genetic (causal):** biallelic RAB3GAP2 (or RAB3GAP1) variants; disease-determining factor is **variant severity** — hypomorphic → Martsolf, null → WARBM (Handley 2013 PMID 23420520, verbatim *"represent a phenotypic continuum related to the nature and severity of the mutations present"* and *"with more deleterious mutations causing Micro syndrome and milder mutations causing MS"*; Borck 2011 PMID 20967465).
- **Consanguinity / family history:** dominant epidemiologic risk factor. Nearly every kindred is consanguineous or endogamous — first-cousin parents (Martsolf 1978 PMID 677168; Bora 2007 PMID 17515302 *"His parents were first cousins."*; Harbord 1989 PMID 2738902 *"of consanguineous parents"*), Turkish (Gumus 2018 PMID 29419336 *"We describe four siblings from healthy consanguineous Turkish"*; Amanova 2025 PMID 40336307: consanguinity 7/10 cataract families, citing 23.3% Turkish rate), Mennonite (Mora-Roldan 2022 PMID 35274444), Sephardic Jewish (Sánchez 1985 PMID 4045961).
- **Sex:** both sexes affected; opposite-sex affected sibs established AR inheritance (Hennekam 1988 PMID 3409931 *"The occurrence of Martsolf syndrome in sibs of opposite sex suggests autosomal recessive inheritance."*).
- **No environmental/occupational/toxic/age risk factors.**

### Protective factors
No genetic/environmental protective factors for this monogenic disorder. Conceptually, **residual RAB3GAP2 function** (hypomorphic rather than null) attenuates severity, "protecting" against the WARBM phenotype (Xu 2020 PMID 32376645, verbatim *"MS is associated with variants of lesser severity with residual RAB3GAP2 function"*).

### Gene–environment interactions
None established; phenotype is essentially fully genetically determined, with variability tracking allele severity/background, not exposure.

---

## 3. Phenotypes

Martsolf-specific frequencies are **not systematically quantified** in a single validated cohort; most derive from small case series. Monarch (MONDO:8000008 / MONDO:0030376) stores per-publication evidence counts (e.g., 3/3), not population frequencies, and HPO frequency qualifiers were null in records retrieved. Frequencies below are qualitative unless a count is cited.

| Phenotype | Type | HPO term | Onset / course | Frequency | Evidence |
|---|---|---|---|---|---|
| Bilateral congenital cataracts | Ophthalmic sign | HP:0000519 (Developmental cataract); HP:0000518 (Cataract) | Congenital | Near-universal / defining | Martsolf 1978 (677168); Aligianis 2006 (16532399); GeneReviews (29300443) |
| Impaired intellectual development (mild–moderate in MS) | Cognitive | HP:0001249; HP:0001256 (mild); HP:0002342 (moderate) | Infancy; stable | Universal; milder than WARBM | GeneReviews (29300443); Handley 2013 (23420520) |
| Hypo-/hypergonadotropic hypogonadism | Endocrine/lab | HP:0000044; HP:0000815; HP:0000786; HP:0008187; HP:0000823 | Recognized at puberty | Variable (Xu 2020: present 3/absent 2/NR 4 of 9) | Xu 2020 (32376645); Ehara 2007 (17394201) |
| Micropenis / cryptorchidism (males) | Physical sign | HP:0000054; HP:0000028; HP:0000046 | Congenital | All 3 reported males (Xu 2020 table) | Xu 2020 (32376645); GeneReviews (29300443) |
| Postnatal microcephaly | Physical sign | HP:0000252 | Postnatal | Common | GeneReviews (29300443); Monarch MONDO:0030376 3/3 (30730599, 23420520) |
| Short stature | Growth | HP:0004322 | Childhood | Common | Monarch MONDO:0030376 3/3; Ehara 2007 (17394201) |
| Hypotonia → slowly progressive lower-limb spasticity | Neurologic | HP:0001252; HP:0002061; HP:0001264; HP:0002191 | Infancy; slowly progressive | Characteristic of MS | GeneReviews (29300443); Ribault 2022 (34718193) |
| Microphthalmia | Ophthalmic sign | HP:0000568 | Congenital | Frequent (Xu 2020 7/9) | Xu 2020 (32376645); Monarch (16532399, congenital onset) |
| Optic atrophy / poor vision | Ophthalmic sign | HP:0000648; HP:0100704 | Early; progressive | Variable | GeneReviews (29300443) |
| Developmental/motor/speech delay | Behavioral | HP:0001263; HP:0001270; HP:0000750 | Infancy | Common | Xu 2020 (32376645) |
| Facial dysmorphism (short philtrum, depressed nasal bridge, maxillary hypoplasia, malocclusion, epicanthus) | Physical sign | HP:0000322; HP:0000327; HP:0000689; HP:0000286 | Congenital | Common | Hennekam 1988 (3409931); Monarch MONDO:8000008 |
| Skeletal: joint hypermobility, hyperlordosis, scoliosis, short metacarpals/phalanges, pes planus, talipes valgus | Physical sign | HP:0001382; HP:0002938; HP:0002650; HP:0010049; HP:0009803; HP:0001763; HP:0004684 | Childhood | Variable | Ehara 2007 (17394201); Monarch (17394201, 17515302) |
| Femoral-head AVN (Perthes-like); osteopathia striata; fused cervical vertebrae | Physical/imaging | HP:0005743; HP:0010740; HP:0002949 | Childhood | Rare/novel | Ehara 2007 (17394201; Monarch 2/2) |
| White-matter changes / brain atrophy / ventriculomegaly / hypoplastic corpus callosum | Imaging/CNS | HP:0002500; HP:0012444; HP:0002119; HP:0002079 | Congenital/early | Variable (milder than WARBM) | Bora 2007 (17515302); Ehara 2007 (17394201) |
| Cardiomyopathy / cardiac failure | Physical sign | HP:0001638; HP:0001635 | Variable | Rare in classic MS | Harbord 1989 (2738902) |
| Seizures | Neurologic | HP:0001250 | Variable | Minority | GeneReviews (29300443) |
| Tracheomalacia; recurrent respiratory infections; feeding difficulties | Various | HP:0002779; HP:0002205; HP:0011968 | Infancy | Variable | Monarch MONDO:8000008; GeneReviews (29300443) |

**Progression & severity.** CNS course is **slowly progressive** (hypotonia → lower-limb spasticity), milder/slower than WARBM's ascending spastic quadriplegia (GeneReviews 29300443). ID is **mild–moderate** (vs severe/profound in WARBM). Cataracts/dysmorphism **congenital, stable**; spasticity and optic atrophy **progressive**. Severity generally **moderate** and **variable**.

**Quality-of-life.** No validated QoL instrument data retrievable. Functional burden: lifelong visual impairment (poor vision persists despite cataract surgery owing to optic atrophy/cortical visual impairment — GeneReviews 29300443), ID requiring educational support, mobility limitation from spasticity; life expectancy reportedly normal (MedlinePlus/GHR).

---

## 4. Genetic / Molecular Information

**Causal genes.** **RAB3GAP2** (OMIM 609275, HGNC:17168, Gene 25782, 1q41; GRCh38 ~chr1:220,148,292–220,272,452) → ~150-kDa **noncatalytic (p150)** subunit. **RAB3GAP1** (OMIM 602536, HGNC:17063, Gene 22930, 2q21.3; 24 exons; catalytic C-terminus ~codons 601–981) → **catalytic (p130)** subunit (Sakane 2008 PMID 18413245; Khalesi 2021 PMID 33910511).

**Pathogenic variants — RAB3GAP2 (MARTS1), NM_012414.4** (missense, splice, nonsense, indel/frameshift):
- **p.Arg426Cys (c.1276C>T)** — recurrent hypomorphic missense in two families of different ancestry; sisters K44.1 (17 y) and K44.2 (14 y) homozygous (GeneReviews 29300443; Handley 2013 PMID 23420520).
- **c.387-2A>G** (splice acceptor; Pathogenic PVS1+PM2+PP3; gnomAD ~4.1×10⁻⁶) **+ c.1283C>A p.(Arg428Glu)** (missense; Likely pathogenic; CADD 28.6), compound het in an adult woman with hypogonadotropic hypogonadism (Xu 2020 PMID 32376645). *(Nomenclature note: the original Aligianis 2006 kindred allele is reported elsewhere as p.Gly1052Cys; confirm against primary papers.)*
- **c.304+5G>T + c.812-2A>G** compound het in a fetus with cataracts; c.304+5G>T causes exon-3 skipping (RT-PCR + minigene) (Tan 2026 PMID 42106822, verbatim *"The minigene assay showed that the RAB3GAP2 c.304 + 5G > T variant impaired mRNA splicing"*).
- **c.1998+1G>A** homozygous splice, four Turkish siblings (Gumus 2018 PMID 29419336).
- **c.499_507delTTCTACACT p.(Phe167_Thr169del)** → severe (WARBM) end, showing RAB3GAP2 is not Martsolf-specific (Borck 2011 PMID 20967465, verbatim *"we provide evidence that RAB3GAP2 mutations are not specific to Martsolf syndrome."*).

**ClinVar (RAB3GAP2, retrieved):** 55 pathogenic records; 24 single-gene pathogenic. Examples (NM_012414.4, single-submitter): c.343C>T p.Gln115Ter (LP), c.3213_3220delinsA (LP), c.3329T>G p.Leu1110Ter (LP), c.2980+1G>A (LP), c.725del p.Gly242fs (LP), plus VUS (c.1259G>A p.Arg420His; c.268G>A p.Val90Met) and likely-benign synonymous/intronic. Traits: "Martsolf syndrome / Martsolf syndrome 1" and "Warburg micro syndrome 2" (MONDO:0013641/OMIM 614225). **No allele-frequency data populated** in the 15 records examined.

**RAB3GAP1 (MARTS2 / WARBM1), NM_012233.2.** Martsolf-associated homozygous **c.2607-1G>C** splice (intron 22), exon skipping + reduced expression (Koparir 2019 PMID 30730599); the same study's **c.2187_2188delinsCT p.(Met729_Lys730delinsIleTer)** → severe phenotype illustrates the gradient. Many LoF variants (nonsense, frameshift, splice, large intragenic/multi-exon deletions, segmental UPD) cause WARBM1 (Picker-Minh 2014 PMID 25332050; Sezer 2020 PMID 32599602; Wang 2022 PMID 36553631). RAB3GAP1 is most frequently mutated (~40–41%; Handley 2013 PMID 23420520; Khalesi 2021 PMID 33910511 "approximately 40% of WARBM cases").

**Allele frequency.** Variants individually rare; many **private/founder** in consanguineous kindreds, absent from gnomAD/population-matched controls (Khalesi 2021 checked 300 controls). Recurrent RAB3GAP1 founder effect in **Turkish** population (Tasdemir 2015 PMID 26852512); RAB18 p.Leu24Gln founder in four **Pakistani** families (Bem 2011 PMID 21473985). (gnomAD not directly queryable this session.)

**Somatic vs germline.** All disease variants **germline**; no somatic/cancer relevance to the Mendelian disease.

**Functional consequences.** **Loss-of-function/hypomorphic.** Null/severe → WARBM; partial-LoF (residual function) → Martsolf (Handley 2013; Xu 2020). Disease point mutations abolish the RAB18-GEF and membrane-targeting activity of the RAB3GAP complex (Gerondopoulos 2014 PMID 24891604, verbatim *"result in loss of the Rab18 GEF and membrane-targeting activities"*). Catalysis depends on a critical arginine (Arg-728, "arginine-finger," Ras-GAP-like; Clabecq 2000 PMID 10859313, verbatim *"Substitution of a single arginine residue (Arg-728) of Rab3-GAP disrupted its catalytic activity"*).

**Modifier genes.** No validated Martsolf modifiers; variability tracks allele severity/background. DMXL2/rabconnectin-3α links to the GnRH-neuron/hypogonadism axis (Tata 2014 PMID 25248098) but is a separate disease gene, not a proven modifier.

**Epigenetics & chromosomal abnormalities.** No disease-specific methylation/histone signature reported. Structural lesions within the spectrum: intragenic RAB3GAP1 microdeletions (25332050), multi-exon CNV deletions (36553631), segmental paternal UPD of chr 2 (32599602), contiguous 1q43-q44 deletions with WARBM-like picture (Arroyo-Carrera 2015 PMID 25899426).

**Gene/HGNC annotations:** HGNC:17168, HGNC:17063, HGNC:14244, HGNC:16133, HGNC:6176 (ITPA), HGNC:2938 (DMXL2).

---

## 5. Environmental Information

**Not applicable.** Monogenic, congenital, autosomal-recessive disorder with no established environmental, lifestyle, toxic/occupational, or infectious contributors. The only population-level "environmental" determinant is **consanguinity/endogamy**, increasing homozygosity for rare recessive alleles (§2, §9).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic hypomorphic variants in RAB3GAP2 (or RAB3GAP1)** reduce — in Martsolf, do not abolish — the respective subunit (splice variants cause exon skipping/NMD and reduced mRNA; Koparir 2019 PMID 30730599; Tan 2026 PMID 42106822). → leads to
2. **Impaired assembly/activity of the heterodimeric RAB3GAP (p130/p150) complex** (RAB3GAP1 catalytic, RAB3GAP2 noncatalytic/regulatory; Sakane 2008 PMID 18413245). → results in
3. **Loss of RAB3GAP's guanine-nucleotide-exchange (GEF) activity toward RAB18** — the complex is a specific RAB18 GEF at the ER, required for ER targeting of RAB18 (Gerondopoulos 2014 PMID 24891604, verbatim *"the Rab3GAP complex is a specific Rab18 guanine nucleotide exchange factor (GEF)"* and *"necessary for ER targeting of Rab18."*). → leads to
4. **Reduced active (GTP-bound) RAB18 at the ER/lipid-droplet interface** (and, via lost ancillary GAP activity toward RAB3, dysregulated RAB3-GTP at synapses — branch B). Convergence node: RAB18, RAB3GAP1/2 and TBC1D20 deficiencies produce **clinically indistinguishable** phenotypes (Handley 2013 PMID 23420520; Bem 2011 PMID 21473985; Handley 2015 PMID 26063829). → branches:

   **Branch A — ER/lipid droplets/autophagy.** 5A. Loss of RAB18 disrupts ER tubular-network structure and spreads ER sheets to the periphery (Gerondopoulos 2014 PMID 24891604); RAB18 tethers ER to lipid droplets via SNARE/NRZ (Xu 2018 PMID 29367353). → 6A. **Aberrant lipid droplets** (Liegel 2013 PMID 24239381; Carpanini 2014 PMID 24764192) and **impaired autophagy/lipophagy** — RAB3GAP1/2 and RAB18 are positive autophagy modulators via Vps34 Complex I (Spang 2014 PMID 25495476; Feldmann 2017 PMID 28342870 *"the RAB GTPase RAB18 is a positive modulator of autophagy"*; Takáts 2021 PMID 32248620; Bekbulat 2020 PMID 31874152), with defective flux in patient fibroblasts (Mora-Roldan 2022 PMID 35274444; Noël 2025 PMID 41413608); RAB18 also participates in **sterol mobilization/cholesterol biosynthesis** (lathosterol accumulates; Kiss 2023 PMID 37774976). → 7A. dysfunction in **lens fiber cells and neurons** → cataract and neurodevelopmental impairment.

   **Branch B — synaptic/neurodevelopmental.** 5B. RAB3GAP inactivates **RAB3**; its loss raises GTP-RAB3A, inhibits Ca²⁺-dependent glutamate release, alters plasticity (Sakane 2006 PMID 16782817 *"Rab3 GTPase-activating protein regulates synaptic transmission and plasticity"*; Müller 2011 PMID 21338884); original hypothesis = **failure of exocytic release of trophic factors** (Aligianis 2005 PMID 15696165 *"the underlying pathogenesis of Micro syndrome is a failure of exocytic release"*). → 6B. **Impaired neuronal migration/morphogenesis** (Wu 2016 PMID 26879639 *"RAB18 is a critical regulator of neuronal migration and morphogenesis"*; Ghate 2023 PMID 37385458 DOCK7/TMF1, ATF6/MAPK/PI3K-AKT; Noël 2025 PMID 41413608 reduced progenitors, increased caspase-3). → 7B. **ID, developmental delay, brain malformations, spasticity** (Carpanini 2014 PMID 24764192).

   **Branch C — endocrine.** 5C. Hypothalamic-pituitary-gonadal failure; in Martsolf, low LH/FSH indicates **hypothalamic/pituitary defect** (Xu 2020 PMID 32376645 *"demonstrates hypogonadotropic hypogonadism as a key pathophysiologic abnormality in MS"*), though early adult males were hypergonadotropic (lesion-level variability). *Inferred* link via GnRH-neuron regulated-exocytosis machinery (rabconnectin-3α/DMXL2; Tata 2014 PMID 25248098). → 6C. **micropenis/cryptorchidism, absent/delayed puberty, primary amenorrhea.**

**Upstream vs downstream.** Upstream = RAB3GAP defect → RAB18 (and RAB3) dysregulation. Downstream = ER/LD/autophagy failure, synaptic/migration defects, endocrine dysfunction → ocular, neurological, endocrine features.

**GO pathways:** GO:0005096, GO:0005085, GO:0043087, GO:0016079, GO:0006914/GO:0016236, GO:0034389, GO:0071786, GO:0006890, GO:0001764, GO:0002088, GO:0006695. **GO cellular components:** GO:0005783, GO:0005789, GO:0005811, GO:0008021. **CHEBI:** CHEBI:15996 (GTP), CHEBI:17552 (GDP), CHEBI:16113 (cholesterol), CHEBI:16521 (lanosterol), CHEBI:17347 (testosterone).

The lesion is a **GEF/GAP-activity loss** in a Rab-regulatory complex (not primarily misfolding/aggregation). Metabolic footprint: perturbed lipid-droplet/cholesterol handling, impaired lipophagy. **No immune component.** Neuronal damage is degenerative (progressive axonal degeneration in Rab18-null mice; Cheng 2015 PMID 25779931). Model-level transcriptomic/proteomic studies show cytoskeletal/autophagy changes (Carpanini 2014; Noël 2025); no human multi-omics/single-cell/spatial datasets specific to Martsolf were retrieved.

---

## 7. Anatomical Structures Affected

- **Organ/system:** **Eye/lens** (UBERON:0000970; UBERON:0000965) — cataract; retina/optic nerve, cornea (microcornea HP:0000482 severe end). **Brain/CNS** (UBERON:0000955; UBERON:0000956; UBERON:0002336; UBERON:0002240; UBERON:0002707) — ID, microcephaly, CC hypoplasia, white-matter changes, spasticity. **Endocrine/reproductive** (UBERON:0001898 hypothalamus; UBERON:0000007 pituitary; UBERON:0000473 testis; UBERON:0000991 gonad). **Musculoskeletal** (UBERON:0001134). **Cardiovascular** (secondary). **Respiratory** (secondary).
- **Tissue/cell (CL):** lens epithelial cell CL:0002224; lens fiber cell CL:0011004; neuron CL:0000540; cerebral cortex neuron CL:0010012; fibroblast CL:0000057 (model); GnRH (hypothalamic GnRH) neuron CL:0011111; gonadotroph CL:0000437; Leydig cell CL:0000178; Sertoli cell CL:0000216.
- **Subcellular (GO CC):** ER GO:0005783 / ER membrane GO:0005789; lipid droplet GO:0005811; synaptic vesicle GO:0008021.
- **Lateralization:** eye involvement **bilateral**; neurological involvement symmetric.

---

## 8. Temporal Development

- **Onset:** **congenital/neonatal** (cataracts, microphthalmia, hypogenitalism). Orphanet (ORDO:1387): onset **Neonatal**. Delay evident in infancy; hypogonadism recognized at puberty.
- **Pattern:** congenital, **chronic/insidious**.
- **Progression:** no formal staging; **hypotonia → slowly progressive lower-limb spasticity** (GeneReviews 29300443); optic atrophy progressive; cataracts/dysmorphism stable. Progression **slow** — the defining contrast with WARBM. Natural-history gait/corticospinal imaging documented in a RAB3GAP2 case (Ribault 2022 PMID 34718193).
- **Course/duration:** chronic, lifelong, no remission. **Critical window:** early cataract surgery (visual outcome still limited by optic atrophy/cortical visual impairment).
- **Life expectancy:** reportedly **not shortened** (MedlinePlus/GHR). Exception: ITPA-related phenocopy is lethal in infancy (PMID 30856165).

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (HP:0000007) — OMIM, Orphanet (ORDO:1387), established by affected opposite-sex sibs of consanguineous parents (Hennekam 1988 PMID 3409931).
- **Epidemiology:** **very rare.** Orphanet (ORDO:1387): **point prevalence <1/1,000,000**, ~**20 cases/families** recorded; exact prevalence unknown. Within RAB18 deficiency, **WARBM >96%**, Martsolf the small remainder (GeneReviews 29300443); only ~**8 individuals** reported with Martsolf historically. Incidence not established.
- **Penetrance/expressivity:** presumed **complete penetrance** for the biallelic genotype; **variable expressivity** (e.g., hypo- vs hypergonadotropic hypogonadism; cardiac involvement).
- **Anticipation:** N/A (not a repeat disorder). **Germline mosaicism:** none reported.
- **Founder effects/consanguinity:** recurrent RAB3GAP1 founders in **Turkey** (Tasdemir 2015 PMID 26852512); RAB18 p.Leu24Gln in **Pakistani** families (Bem 2011 PMID 21473985). Overwhelming excess of consanguineous/endogamous kindreds (Turkish, Iranian, Egyptian, Pakistani, Mennonite, Sephardic/Polish Jewish).
- **Carrier frequency:** not established (variants rare/private; gnomAD not queried).
- **Demographics:** disproportionately consanguineous/Middle Eastern, South Asian, and certain endogamous populations (ascertainment, not true predisposition); first noted in a Jewish family (Martsolf 1978), later non-Jewish (Strisciuglio 1988 PMID 2896798).
- **Sex ratio:** ~**1:1**. **Age distribution:** affected from birth, lifelong.

---

## 10. Diagnostics

**Approach (GeneReviews 29300443).** Diagnosis established in a proband with **(a)** suggestive clinical + neuroimaging findings **and biallelic pathogenic variant(s) in RAB3GAP1, RAB3GAP2, RAB18, or TBC1D20**, or **(b)** clinical criteria when molecular testing is negative/not done.

- **Laboratory/endocrine:** LH, FSH, sex steroids; in Martsolf, characteristically **low LH/FSH + low estradiol** (Xu 2020: LH 0.2, FSH 0.8 IU/L, estradiol 49 pmol/L; PMID 32376645); some early cases hypergonadotropic (Martsolf 1978). GnRH-stimulation, insulin-tolerance and glucagon tests localize the defect/assess GH (Ehara 2007 PMID 17394201: severe GH deficiency, non-response to GnRH). LOINC-coded serum analytes (LH, FSH, estradiol, testosterone).
- **Ophthalmology/slit-lamp:** bilateral cataracts, microphthalmia/microcornea, optic atrophy; VEPs (absent in severe cases). **Pelvic US** (females): rudimentary uterus, small ovaries (Xu 2020).
- **Brain MRI:** CC hypoplasia, white-matter signal change, brain/cortical atrophy, ventriculomegaly; severe/WARBM end → polymicrogyria, dysmyelination (Abdel-Hamid 2020 PMID 32740904); milder Martsolf may be normal/mild atrophy (Hozhabri 2020 PMID 32162791).
- **Genetic testing:** **WES** is the principal route (Gumus 2018; Koparir 2019; Hozhabri 2020; Xu 2020; Mora-Roldan 2022); **WGS** also. **Multigene panel** (RAB3GAP1/2, RAB18, TBC1D20 ± ITPA). **Single-gene/Sanger** for segregation/founders. **CMA/CNV/MLPA** for intragenic/multi-exon deletions (25332050, 36553631, 25899426); **SNP-array/homozygosity mapping** for UPD (32599602) and autozygosity mapping. **RNA studies/minigene** confirm splice consequences (Koparir 2019; Khalesi 2021; Tan 2026).
- **Biomarkers/omics:** no validated clinical biomarker; research-level fibroblast assays (defective autophagy, aberrant LDs, lathosterol) are adjuncts.
- **Clinical criteria & differential dx:** no DSM/ICD operational criteria. Differentials: **Warburg Micro syndrome** (same genes, severe end); **ITPA deficiency** (Martsolf-like + lethal infantile dilated cardiomyopathy, 30856165); **Micro syndrome / other congenital-cataract+ID+hypogenitalism** (Derbent 2004 PMID 15216542); **CTDP1** cataracts–facial dysmorphism–neuropathy (GeneReviews differential tables); other syndromic cataract genes (CRYGD, HSF4, FYCO1; Amanova 2025 PMID 40336307); TBC1D20 cases may show **glaucoma**.
- **Screening:** cascade **carrier testing**, **prenatal testing**, **PGT** once familial variants known (GeneReviews 29300443); prenatal **ultrasound** can detect bilateral cataracts in utero (Trkova 2016 PMID 27256633; Tan 2026 PMID 42106822). No newborn-screening program.

---

## 11. Outcome / Prognosis

- **Survival/life expectancy:** reportedly **normal/not shortened** (MedlinePlus/GHR). Exception: ITPA phenocopy lethal in infancy (30856165).
- **Morbidity/function:** lifelong **visual impairment** (persists despite early surgery — GeneReviews 29300443), **mild–moderate ID**, **mobility limitation** from progressive lower-limb spasticity (some ambulate with assistance), **hypogonadism/infertility**. QoL instruments not reported.
- **Complications:** feeding difficulties, recurrent respiratory infections, seizures (minority), scoliosis/femoral-head AVN, rarely cardiac.
- **Prognostic factors:** **genotype (allele severity/gene)** dominant — hypomorphic → milder, null → severe (Handley 2013; Xu 2020). No molecular prognostic biomarker beyond genotype.
- **Recovery:** none; non-reversible; supportive management only.

---

## 12. Treatment

**No disease-modifying or curative therapy**; management is **symptomatic, supportive, multidisciplinary** (GeneReviews 29300443, verbatim *"Cataracts are usually removed surgically."*).

- **Ophthalmologic/surgical:** **cataract extraction** in infancy (NCIT:C157809); optical/low-vision support; strabismus repair (Xu 2020). Visual prognosis guarded.
- **Endocrine:** **sex-hormone replacement** (NCIT:C15599; testosterone NCIT:C2299/CHEBI:17347; estrogen in females) — in Xu 2020, induced breast development, pubertal growth spurt and menses (32376645). GeneReviews: hormone supplementation "may occasionally be used."
- **Urologic:** **orchiopexy** (NCIT:C111066) for undescended testes.
- **Neurologic/rehabilitative:** antiseizure meds by type; **physical therapy** (NCIT:C15302) for spasticity/mobility + durable equipment; spasticity agents where indicated (baclofen NCIT:C28858; botulinum toxin NCIT:C163032 — general, not disease-specific); **occupational** (NCIT:C121351) and speech therapy; **special education** (NCIT:C159269).
- **Supportive:** feeding/nutrition support; respiratory-infection management.
- **Pharmacogenomics / targeted / gene / cell / RNA / immunotherapy:** **none established.** No gene/RNA therapy; 2025 literature notes WARBM pathophysiology "remains speculative, limiting efforts to identify therapeutic targets."
- **Clinical trials:** **no interventional trials** identifiable this session (ClinicalTrials.gov not directly queryable; web search surfaced none; no NCT IDs).
- **Outcomes/adverse events:** symptomatic benefit only (successful pubertal induction with HRT; cataract surgery improves but does not normalize vision). No disease-specific response-rate/FAERS data.
- **Strategy:** individualized multidisciplinary care across ophthalmology, neurology, endocrinology, genetics, rehabilitation, developmental services (GeneReviews 29300443).

NCIT terms: C157809, C15599, C2299, C111066, C15302, C121351, C159269, C15240 (Genetic Counseling), C101295 (WES).

---

## 13. Prevention

- **Primary:** no primary prevention of the genetic disease; **reduction of consanguineous marriage** and genetic education reduce recessive-disease burden. **Genetic counseling** (NCIT:C15240) central — AR 25% recurrence risk (GeneReviews 29300443, verbatim *"each sib of an affected individual has a 25% chance of"* being affected, 50% carrier, 25% unaffected non-carrier).
- **Secondary/early detection:** once variants known — **cascade carrier testing**, **prenatal testing**, **PGT** (29300443); prenatal **ultrasound** cataract detection (27256633; 42106822); early postnatal ophthalmologic exam enables timely surgery.
- **Tertiary:** surveillance with ophthalmology, neurology, developmental specialists, feeding/nutrition, endocrinology (29300443); orthopedic monitoring (scoliosis, hips); physiotherapy to prevent contractures.
- **Immunization/infectious/public-health/environmental:** not applicable.
- No newborn-screening program; GeneReviews "agents to avoid" content could not be fully retrieved this session.

---

## 14. Other Species / Natural Disease

- **Taxonomy (NCBITaxon):** **dog** *Canis lupus familiaris* NCBITaxon:9615; human NCBITaxon:9606.
- **Natural veterinary disease (RAB3GAP1, WARBM1-like):** **Black Russian Terriers** — RAB3GAP1 c.743delC: axonal neuropathy, microphthalmia, cataracts, miotic pupils, spongiform encephalopathy (Mhlanga-Mutangadura 2016 PMID 26607784, verbatim *"affected dogs exhibit microphthalmia, cataracts, and miotic pupils"*); **Rottweilers** — same c.743delC, neuronal vacuolation + spinocerebellar degeneration, all 8 affected homozygous (PMID 26968732, verbatim *"All 8 NVSD-affected dogs were homozygous for the RAB3GAP1:c.743delC allele"*); **Alaskan Huskies** — 218-bp SINE insertion in RAB3GAP1 exon 7, POANV, AR (Wiedmer 2015 PMID 26596647).
- **Orthologs (NCBI Gene):** RAB3GAP2 — mouse 98732, rat 289350, zebrafish 368905, dog 478964; RAB3GAP1 — mouse 226407, rat 304759, zebrafish 777744, dog 476127.
- **Comparative biology/conservation:** RAB3GAP–RAB18 axis conserved invertebrates→mammals; disease-equivalent functions in zebrafish (Bem 2011 PMID 21473985), *C. elegans* RBG-1/RBG-2 (Spang 2014 PMID 25495476; Wang 2019 PMID 31444285), *Drosophila* (Müller 2011 PMID 21338884; Takáts 2021 PMID 32248620). Canine disease mirrors the **severe** end; rodent models generally **milder** than dogs/humans (Wiedmer 2015).
- **Transmission/zoonosis:** none — genetic, non-communicable.

---

## 15. Model Organisms

- **Mouse (NCBITaxon:10090):** **Rab18-null/mutant** (incl. ENU) — congenital nuclear cataracts, atonic pupils, small eyes/testes, progressive hind-limb weakness, sensory axonal degeneration, enlarged lipid droplets (Carpanini 2014 PMID 24764192, verbatim *"They present with congenital nuclear cataracts and atonic pupils, recapitulating the"*; Cheng 2015 PMID 25779931, verbatim *"Rab18(-/-) mice were obviously less sensitive to pain and touch than WT mice."*; Zhang 2025 PMID 40157288). **Tbc1d20 "blind sterile (bs)"/ZFN** — cataracts, male infertility, acrosome/BTB defects, enlarged Golgi, aberrant LDs (Liegel 2013 PMID 24239381; Park 2014 PMID 25476608; Cui 2020 PMID 31994000; Chang 2019 PMID 31633178). **Rab3gap1 (p130)-deficient** — ↑GTP-Rab3A, impaired glutamate release, altered plasticity (Sakane 2006 PMID 16782817); milder than human/canine. Model types: knockout, ENU point mutant, ZFN knock-in.
- **Zebrafish (NCBITaxon:7955):** rab18 knockdown → conserved developmental role (Bem 2011 PMID 21473985); rab3gap2 CNS-restricted vs generalized rab3gap1 expression (Aligianis 2006 PMID 16532399).
- **Drosophila (NCBITaxon:7227):** rab3-GAP synaptic homeostasis (Müller 2011 PMID 21338884); Rab3GAP2 autophagy/autolysosome maturation (Takáts 2021 PMID 32248620).
- **C. elegans (NCBITaxon:6239):** RBG-1/RBG-2 autophagy/lysosomal biogenesis (Spang 2014 PMID 25495476; Wang 2019 PMID 31444285).
- **Cell/in vitro/iPSC:** patient **fibroblasts** (CL:0000057) — defective autophagic flux, aberrant LDs (Mora-Roldan 2022 PMID 35274444; Noël 2025 PMID 41413608); human **stem-cell-derived neurons** (Ghate 2023 PMID 37385458); HeLa/HEK293T for GEF/sterol/minigene assays (24891604; 37774976; 42106822); cryo-EM of Rab3GAP complex (Fairlie 2025 PMID 39779760).
- **Phenotype recapitulation & limitations:** mouse/canine models reproduce cataracts, neurological decline, and (mouse) gonadal/lipid phenotypes well; rodent models are **milder** and do not fully capture human cortical malformation/full ID; no model is specifically a **hypomorphic "Martsolf-equivalent"** allele series (most are nulls modeling the severe end). Fetal-tissue + iPSC-neuron studies now address human cortical development (Noël 2025 PMID 41413608).
- **Resources:** MGI, ZFIN, FlyBase, WormBase, Alliance of Genome Resources; Cellosaurus/ATCC for cell lines (not individually queried).

---

## Key References (PMIDs)

Martsolf 1978 **677168** · Aligianis 2006 **16532399** (PMC1424696) · Aligianis 2005 **15696165** · Borck 2011 **20967465** · Bem 2011 **21473985** (PMC3071920) · Handley 2013 **23420520** · Handley 2012 **23176487** · Handley 2015 **26063829** · Gerondopoulos 2014 **24891604** · Spang 2014 **25495476** · Takáts 2021 **32248620** · Sakane 2006 **16782817** / 2008 **18413245** · Wu 2016 **26879639** · Ghate 2023 **37385458** · Noël 2025 **41413608** · Liegel 2013 **24239381** · Carpanini 2014 **24764192** · Cheng 2015 **25779931** · Koparir 2019 **30730599** · Hozhabri 2020 **32162791** · Xu 2020 **32376645** (PMC7304352) · Abdel-Hamid 2020 **32740904** · Handley 2019 **30856165** (PMC6428344) · GeneReviews "RAB18 Deficiency" 2018 **29300443** · Tan 2026 **42106822** (PMC13330085) · Tata 2014 **25248098** · Kiss 2023 **37774976** · Clabecq 2000 **10859313** · canine: **26607784 / 26968732 / 26596647**.

---

**Gaps flagged:** live OMIM/GeneReviews HTML, UniProt, ClinicalTrials.gov, orpha.net, and MalaCards refused automated access this session; their content here comes from efetch of the GeneReviews chapter (PMID 29300443), MedGen/Monarch/OLS/Orphanet(ORDO) structured records, and search snippets. gnomAD allele frequencies and a validated Martsolf-specific phenotype-frequency table were not obtainable; Monarch returns per-publication evidence counts only. No interventional clinical trials were found. All ontology CURIEs were verified via OLS4/Monarch during this session; where an exact label match was unavailable (e.g., some NCIT intervention terms), the nearest verified term is used and noted.

Would you like me to save this to a file (I can retry the write with permission) or adjust depth in any section?

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 67 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 5 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 62 |
| On topic | 36 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:10859313` (1 mention) - Biochemical characterization of Rab3-GTPase-activating protein reveals a mechanism similar to that of Ras-GAP.
  - shared terms: genetic

Weighed against this report's own most characteristic terms: `rab3gap2`, `martsolf`, `cataract`, `syndrome`, `rab18`, `variant`, `rab3gap1`, `gene`, `warbm`, `genetic`, `micro`, `disease`, `severe`, `spasticity`, `hypogonadism`, `verbatim`, `mondo`, `phenotype`, `patient`, `tbc1d20`.

62 of 67 references resolved; the rest could not be looked up either way.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 166 |
| Resolved | 158 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 52 |
| Terms named correctly | 37 |
| Terms named as a **different** term | 9 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:8000008` (14 mentions) - the report calls it "Martsolf syndrome 1", "MARTS1"; MONDO calls it **Martsolf syndrome 1**
- `MONDO:0030376` (16 mentions) - the report calls it "Martsolf syndrome 2", "offset 0, limit 20; 5 of 19 readable", "14 of 19 records not read verbatim", "MARTS2"; MONDO calls it **Martsolf syndrome 2**
- `HP:0000252` (4 mentions) - the report calls it "Microcephaly", "Physical sign"; HP calls it **Microcephaly**
- `HP:0004322` (3 mentions) - the report calls it "Short stature", "Growth"; HP calls it **Short stature**
- `MONDO:0023910` (11 mentions) - the report calls it "Martsolf syndrome", "umbrella"; MONDO calls it **Martsolf syndrome**
- `NCIT:C157809` (2 mentions) - the report calls it "Cataract Surgery", "Ophthalmologic/surgical:** **cataract extraction** in infancy"; NCIT calls it **Cataract Surgery**
- `NCIT:C163032` (2 mentions) - the report calls it "general, not disease-specific"; NCIT calls it **Botulinum Toxin**
- `HP:0001250` (1 mention) - the report calls it "Neurologic"; HP calls it **Seizure**
- `CL:0000057` (2 mentions) - the report calls it "model", "fibroblasts", "Cell/in vitro/iPSC:** patient **fibroblasts"; CL calls it **fibroblast**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000568` (4 mentions) - the report calls it "Microphthalmia", "Ophthalmic sign"; HP calls it **Microphthalmia**, and lists "Nanophthalmos" among its other names
- `HP:0000007` (2 mentions) - the report calls it "Autosomal recessive inheritance", "Autosomal recessive", "Inheritance:** **Autosomal recessive"; HP calls it **Autosomal recessive inheritance**, and lists "Autosomal recessive" among its other names
- `NCIT:C111066` (2 mentions) - the report calls it "Orchiopexy", "orchiopexy", "Urologic:** **orchiopexy"; NCIT calls it **Orchiopexy**
- `NCIT:C121351` (2 mentions) - the report calls it "occupational"; NCIT calls it **Occupational Therapy**
- `NCBITaxon:7227` (2 mentions) - the report calls it "Drosophila melanogaster", "Drosophila"; NCBITaxon calls it **Drosophila melanogaster**
- `UBERON:0001134` (1 mention) - the report calls it "Musculoskeletal"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:8000008` - called "Martsolf syndrome 1", "MARTS1"
- `MONDO:0030376` - called "Martsolf syndrome 2", "offset 0, limit 20; 5 of 19 readable", "14 of 19 records not read verbatim", "MARTS2"
- `HP:0000568` - called "Microphthalmia", "Ophthalmic sign"
- `HP:0000252` - called "Microcephaly", "Physical sign"
- `HP:0004322` - called "Short stature", "Growth"
- `MONDO:0023910` - called "Martsolf syndrome", "umbrella"
- `HP:0000007` - called "Autosomal recessive inheritance", "Autosomal recessive", "Inheritance:** **Autosomal recessive"
- `NCIT:C157809` - called "Cataract Surgery", "Ophthalmologic/surgical:** **cataract extraction** in infancy"
- `NCIT:C111066` - called "Orchiopexy", "orchiopexy", "Urologic:** **orchiopexy"
- `NCIT:C15302` - called "Physical Therapy", "physical therapy"
- `NCIT:C15240` - called "Genetic Counseling", "Genetic counseling"
- `NCBITaxon:10090` - called "Mus musculus", "Mouse"
- `NCBITaxon:7955` - called "Danio rerio", "Zebrafish"
- `NCBITaxon:7227` - called "Drosophila melanogaster", "Drosophila"
- `CL:0000057` - called "model", "fibroblasts", "Cell/in vitro/iPSC:** patient **fibroblasts"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORDO:1387` (12 mentions)
- `ORPHA:1387` (1 mention), reported as "Cataract-intellectual disability-hypogonadism syndrome"