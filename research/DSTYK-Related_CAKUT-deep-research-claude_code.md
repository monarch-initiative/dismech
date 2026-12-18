---
provider: claude_code
cached: false
start_time: '2026-12-05T05:12:30.699505'
end_time: '2026-12-05T05:21:18.022538'
duration_seconds: 527.32
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: DSTYK-Related CAKUT
  mondo_id: MONDO:0012561
  category: Mendelian
  causal_genes: DSTYK
  omim_id: OMIM:610805
  synonyms: CAKUT1; DSTYK congenital anomaly of kidney and urinary tract; congenital
    anomaly of kidney and urinary tract caused by mutation in DSTYK; renal hypodysplasia,
    nonsyndromic, 1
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
  web_search_requests: 11
  num_turns: 28
  total_cost_usd: 3.4181879699999995
  session_id: c4b1983c-a029-4f73-9388-030912c8550f
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 90
  retrieval_calls: 88
  assistant_text_blocks: 4
citation_count: 19
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 21
  on_topic: 7
  off_topic: 2
  off_topic_references:
  - PMID:15178406
  - PMID:17123648
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 12
  verified: 8
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 1
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: DOID:0080206
    reported_labels:
    - DOID
    ontology_label: congenital anomalies of the kidney and urinary tract 1
  - term_id: HP:0000122
    reported_labels:
    - Ureteropelvic junction obstruction, with hydronephrosis
    ontology_label: Unilateral renal agenesis
  - term_id: HP:0000074
    reported_labels:
    - Vesicoureteral reflux
    ontology_label: Ureteropelvic junction obstruction
  - term_id: HP:0000076
    reported_labels:
    - Unilateral renal agenesis (solitary kidney)
    ontology_label: Vesicoureteral reflux
  labels_variant: 1
  unresolvable_prefixes:
  - EXT_ID
  - OMIM
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** DSTYK-Related CAKUT
- **MONDO ID:** MONDO:0012561 (if available)
- **Causal gene(s):** DSTYK
- **OMIM:** OMIM:610805
- **Synonyms:** CAKUT1; DSTYK congenital anomaly of kidney and urinary tract; congenital anomaly of kidney and urinary tract caused by mutation in DSTYK; renal hypodysplasia, nonsyndromic, 1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **DSTYK-Related CAKUT** covering all of the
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


## Output

Waiting on the last fetch (the original NEJM paper's full text); meanwhile I'm confirming its abstract wording and the dissenting cohort evidence.

I did not get the NEJM article text. The Europe PMC full-text XML returned HTTP 500, and the two eScholarship/IRIS PDFs could not be read as text. The Google Patents page (WO2014169294) did load and contains most of the requested data, but it is a Columbia PCT application, not the paper, so cite it as the patent. Much of what I report from it comes from a model-extracted summary of the page rather than verbatim text; I mark those parts.

**Failed sources**
- (a) Europe PMC search returned a record (metadata below). `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3846391/fullTextXML` timed out once, then returned HTTP 500. That is a permanent failure, so I did not retry.
- (b) `https://escholarship.org/uc/item/2hg4p0g8` returned HTTP 202 with an empty body. `https://escholarship.org/content/qt2hg4p0g8/qt2hg4p0g8.pdf` was saved locally but is compressed PDF data with no readable text, and I could not confirm it is the NEJM paper.
- (c) `https://iris.unibs.it/bitstream/11379/355106/1/nejm-sanna.pdf` was also saved locally and is likewise unreadable, with no title or text recovered.
- (d) `https://patents.google.com/patent/WO2014169294` was read (two offsets). Usable.

**(1) Identifiers** [verbatim from Europe PMC record]
- PMID 23862974
- PMCID PMC3846391
- DOI 10.1056/NEJMoa1214479
- Title: "Mutations in DSTYK and dominant urinary tract malformations." Journal NEJM, year 2013. I did not verify the volume/page (369(7):621-629).

**(2) Abstract**
Not retrieved verbatim. A model summary of the Europe PMC JSON says the study used linkage and exome sequencing in a family with autosomal dominant congenital kidney/urinary tract abnormalities, found a DSTYK splice-site mutation in affected members, and found further DSTYK mutations in 7 of 311 unrelated patients. The summary also gives this sentence in quotation marks, which I could not confirm: "We detected independent DSTYK mutations in 2.3% of patients with congenital abnormalities of the kidney or urinary tract." Note that 7/311 is about 2.25%, and the patent says 2.2%.

**(3) Index family K100** [patent paragraphs 0118 to 0121, verbatim-derived]
- Origin: Sardinian. The pedigree was re-evaluated in Sardinia in 2009. The c.654+1G>A variant was absent from 48 Sardinian controls.
- Affected: 7 individuals, classified by imaging showing solitary kidney, renal hypodysplasia, UPJ obstruction, or vesicoureteral reflux.
- Unaffected: 14 classified by normal ultrasound and renal function. Two apparently unaffected individuals carried the variant, so penetrance is incomplete.
- Laterality, age at diagnosis, kidney failure, and extra-renal features (including epilepsy) for K100 were not reported in the text I could read. The patent says all patients were investigated for extra-renal manifestations but does not give K100 results.

**(4) DSTYK variants** (patent Table 3 is not rendered in the text; details below come from figure legends and the summary)
- **c.654+1G>A** (K100, splice donor after exon 2): absent from 48 Sardinian and 384 European controls. Heterozygous in all affected, obligate carriers, and two unaffected members. The patent describes an alternative cryptic donor producing a 27-bp in-frame deletion in exon 2 (9 amino acids, reported as VTMHHALLQ). This is an in-frame deletion through a cryptic donor, not a whole-exon skip. Lymphoblastoid cDNA from 17 cell lines was used to show it (Methods 0123).
- **c.655-3C>T** (exon 3 splice region): found in a girl with bilateral UPJ obstruction and hydronephrosis at birth (figure 1G legend), and in two siblings with obstructive uropathy. Predicted to reduce the splice consensus value from 96.68 to 89 (HSF).
- **p.W8X** (your p.Trp8*, nonsense, exon 1): in a 2-year-old boy, with IVP showing right fornix blunting and left calyceal dilatation (summary). A later summary said "UPJO and early-onset ataxia." These two summaries conflict; check the source.
- **p.R29Q** (exon 1): girl with left renal hypoplasia at birth (figure 1F). A 5-year-old boy with left UPJ obstruction (summary).
- **p.D200G** (your p.Asp200Gly, exon 2): listed as pathogenic. Phenotype not described in the text I read.
- **p.S843L** (your p.Ser843Leu, exon 13): listed as pathogenic. Phenotype not described in the text I read.
- **p.L86Q and p.R739W**: common variants, not shown to be causative.
- Six novel variants are cited in total. Patients were recruited in Italy, North Macedonia, Poland, Croatia, and New York; self-reported ethnicity was recorded, but I did not find per-variant ethnicity.
- Controls: variants absent from dbSNP137, the Exome Variant Server, and 384 European controls (patent 0134 and table note, as summarized).

**(5) Linkage** [patent 0118, 0120, 0121]
- Affected-only, multipoint parametric analysis, autosomal dominant, disease allele frequency 0.001, phenocopy rate 0.001 (Allegro 2.0).
- Signals on 1p32-33, 1q25-41, and 6p23-24. The maximum LOD was 1.5 across five regions. DSTYK lies in the 1q25-41 interval.
- Exome sequencing in individuals 13 and 20 found two candidate SNVs within linkage intervals, both on 1q25-41. Sanger sequencing confirmed them in all affected individuals and the obligate carrier. One is in TIMM17A; that line is garbled in the source.

**(6) Expression** [mostly from the patent's overview, which I read verbatim]
- "DSTYK localizes to cell membranes with high expression in maturing epithelia of all major organs."
- "expressed in the ureteric bud (UB) and metanephric mesenchyme (MM) during nephrogenesis, colocalizing with FGF receptors."
- FGFR1 and FGFR2 colocalization in UB and comma-shaped bodies (summary).
- Kidney/ureter in a 3-month-old human (FIG. 2A-D). Summary lists nephrogenic zone, tubular epithelia, collecting duct principal and intercalated cells, and ureter.
- Thin limb, distal tubule, bladder, and mouse expression: not found in what I read.

**(7) Zebrafish morpholino** [verbatim overview]
- Multi-organ defects including growth retardation (small fins), abnormal tail morphogenesis, loss of heartbeat, cloacal malformations, jaw defects, loss of median fin fold, and pericardial effusion.
- The overview says these "resembl[e] loss of Fibroblast Growth Factor (FGF) signaling."
- Pronephric defects, "similar results in p53 mutant fish," and day-5 edema were reported in the summary only.
- Rescue by human mRNA: not reported.

**(8) Cell experiment** [patent; note it says HEK293, not HEK293T]
- siRNA reduced DSTYK transcripts by up to 80-82% and protein by 96 h (summary).
- Knockdown abrogated or significantly prevented FGF-stimulated ERK phosphorylation (verbatim overview: "siRNA knockdown of DSTYK in HEK293 cell lines resulted in abrogation of ERK phosphorylation").
- Co-immunoprecipitation showed no direct interaction with FGFR2 (summary).

**(9) Discussion**
- Verbatim: "DSTYK is a positive regulator of ERK-phosphorylation downstream of FGF receptor activation."
- Haploinsufficiency: one summary said the text suggests haploinsufficiency; a later read said it is not discussed. I could not resolve this. The patent describes a heterozygous in-frame deletion and nonsense variants.
- Clinical: the patent proposes monitoring carriers' kidneys and early surgical correction of obstructive uropathy (summary).
- The NEJM discussion itself was not accessed.

**Suggested next steps**
- Open the article at https://pmc.ncbi.nlm.nih.gov/articles/PMC3846391/ or https://europepmc.org/article/MED/23862974 for verbatim text. I did not fetch these.
- The harness-saved eScholarship and IRIS PDFs may be readable with a local PDF text extractor such as pdftotext. Their content is unverified.

Final URLs read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:23862974%20AND%20SRC:MED&resultType=core&format=json; https://patents.google.com/patent/WO2014169294 (offsets 0 and 139945). Failed: the Europe PMC fullTextXML URL (HTTP 500), https://escholarship.org/uc/item/2hg4p0g8 (HTTP 202, empty), and the two PDFs (unreadable text).

The NEJM paper's PDF was saved locally, so I'm reading it directly for exact wording before writing the report.

# DSTYK-Related CAKUT (CAKUT1; MONDO:0012561; OMIM:610805): Disease Characteristics Report

**Scope and reliability.** This report covers the disorder attributed to heterozygous variants in **DSTYK** (HGNC:29043, 1q32.1), not the other CAKUT loci (CAKUT2/TBX18, CAKUT3/NRIP1).

- **Read in full text:** Sanna-Cherchi 2013 (author manuscript) and Liu 2017. Quotes from these are exact.
- **Abstract only:** Martino 2023 (full text was inaccessible), so its mouse and burden details are limited. Quotes are short fragments as returned by Europe PMC or search.
- **Not retrieved:** OMIM, ClinVar, gnomAD and NCBI Gene pages were blocked. OMIM content is given as relayed by MedGen and UniProt.
- **Ontology IDs:** only the five HPO IDs returned by the Monarch API were retrieved. Other ontology suggestions are given as labels without IDs and need lookup.

## 1. Disease Information

- **Overview.** CAKUT1 is a proposed autosomal dominant, non-syndromic form of congenital anomalies of the kidney and urinary tract, attributed to heterozygous DSTYK variants. MONDO defines it as "Any congenital anomaly of kidney and urinary tract in which the cause of the disease is a mutation in the DSTYK gene" ([OLS/MONDO](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0012561&ontology=mondo)).
- **Contested validity.** The gene–disease link is disputed; the most recent evidence frames DSTYK loss of function as a low-penetrance risk factor, not a fully penetrant Mendelian cause (PMID:37746849).
- **Identifiers** ([Monarch API](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0012561), [MedGen](https://www.ncbi.nlm.nih.gov/medgen/?term=610805)):

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0012561 (parent MONDO:0019719, congenital anomaly of kidney and urinary tract) |
| OMIM phenotype / gene | 610805 / 612666 |
| MedGen / UMLS | 322763 / C1835826 |
| MeSH | C563661 |
| DOID | DOID:0080206 |
| GARD | 0024873 |
| Orphanet | None returned for this MONDO term |
| ICD-10/ICD-11 | Not retrieved; no gene-specific code was found |

- **Synonyms.** CAKUT1; RHDNS1; renal hypodysplasia, nonsyndromic, 1; "Congenital anomalies of kidney and urinary tract 1, susceptibility to"; DSTYK congenital anomaly of kidney and urinary tract.
- **Data provenance.** Knowledge comes from one Sardinian pedigree, small research case series and case-control burden analyses. It is aggregated research-level data, not EHR-derived.

## 2. Etiology

**Causal factor.** Heterozygous germline DSTYK variants, proposed to act by haploinsufficiency. The discovery paper states: "The identification of a heterozygous nonsense mutation suggests haploinsufficiency as a potential genetic mechanism" (PMID:23862974, full text).

**Supporting evidence.**
- Abstract of PMID:23862974: "Additional, independent DSTYK mutations, including nonsense and splice-site mutations, were detected in 7 of 311 unrelated patients."
- Full text of the same paper: rare damaging variants were in excess versus the Exome Variant Server ("7 of 311 affected persons [2.3%]; odds ratio, 7.1; P = 0.0003 by Fisher's exact test").
- Martino 2023 (PMID:37746849) reports a significant excess of DSTYK loss-of-function variants in CAKUT and epilepsy cases versus controls, concluding the data "support causality for DSTYK LOF variants".
- A PanelApp Australia summary quotes OR 9.13, P=0.0065 for CAKUT and OR 6.2, P=0.0135 for epilepsy. This is secondhand from a [search snippet](https://panelapp-aus.org/panels/63/gene/DSTYK/); I could not open the page.

**Conflicting evidence.**
- Heidet 2017 (PMID:28566479), 204 CAKUT patients: "the frequency of SOX17 and DSTYK variants recently reported as pathogenic in CAKUT did not indicate causality."
- A Genomics England PanelApp reviewer (2021) rated the gene Red: c.654+1G>A has 74 heterozygotes in gnomAD, c.655-3C>T has 112 heterozygotes and 1 homozygote, and p.(Arg29Gln) has 228 heterozygotes. Her comment: "This is out of keeping for a rare, monogenic disorder" ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/234/gene/DSTYK/)).
- ClinGen has no CAKUT validity curation for DSTYK. Its only curation is Moderate for autosomal recessive complex hereditary spastic paraplegia, dated 2023-09-29 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:29043)).

**Risk and modifying factors.**
- Genetic background modifies penetrance in mice: about 20–25% in C57BL/6J and FVB/NJ knockouts versus about 40% in C3H/HeJ (PMID:37746849). No specific modifier gene has been identified.
- Family history: renal abnormalities occur in close relatives of up to 10% of CAKUT patients (OMIM text via MedGen).
- No DSTYK-specific environmental risk factors, protective factors or gene–environment interactions were found.

## 3. Phenotypes

Sources: PMID:23862974 full text; HPO annotations via Monarch. The ID–label pairing came back as parallel arrays and should be confirmed against HPO.

| Phenotype | HPO | Evidence and frequency |
|---|---|---|
| Ureteropelvic junction obstruction, with hydronephrosis | HP:0000122 | Predominant. 5 of 7 cohort carriers had "congenital obstructive uropathy". Three index-family members with this lesion reached kidney failure. Unilateral or bilateral. |
| Renal hypoplasia / hypodysplasia | HP:0000089 | Index family; left renal hypoplasia at birth in a p.R29Q carrier. |
| Vesicoureteral reflux | HP:0000074 | One of the index-family classification criteria. |
| Unilateral renal agenesis (solitary kidney) | HP:0000076 | Index family criterion. Two Chinese Han patients with unilateral renal agenesis shared a DSTYK variant (PMID:28618409). |
| Stage 5 chronic kidney disease | HP:0003774 | 3 of 7 affected in the index family, at ages 8, 10 and 23. |
| Seizures (label only) | — | "Epilepsy developed in these three persons during their third decade of life." Absence epilepsy in the p.Leu91Met family (PMID:34608560). |
| Ataxia (label only) | — | p.W8X carrier had UPJ obstruction "and early-onset ataxia". |
| Lower urinary tract dysfunction, lower-limb spasticity (labels only) | — | Single family with p.Leu91Met: dysfunctional voiding, bladder neck hypertrophy, trabeculated bladder, later spasticity (PMID:34608560). |

- **Onset.** Congenital, though often diagnosed later: "The mean age at diagnosis was 12 years (range, 1 to 37)."
- **Severity and course.** Variable, from asymptomatic carriers to childhood kidney failure. Affected relatives other than the three with kidney failure "did not have evidence of renal dysfunction at the last follow-up visit."
- **Quality of life.** No DSTYK-specific data were found.

## 4. Genetic/Molecular Information

**Gene.** DSTYK, dual serine/threonine and tyrosine protein kinase (previously RIPK5, RIP5); HGNC:29043; Entrez 25778; UniProt Q6XUX3; MANE transcript NM_015375.3. The protein is 929 amino acids with a kinase domain at residues 652–906 ([UniProt](https://rest.uniprot.org/uniprotkb/Q6XUX3.txt)). ClinGen lists pLI 1 and LOEUF 0.45 (gnomAD v4).

**Reported variants** (all heterozygous germline; PMID:23862974 unless noted):

| Variant | Type | Carriers | Notes |
|---|---|---|---|
| c.654+1G>A | Canonical splice donor | Sardinian index family | Cryptic donor use gives a 27-bp deletion and "an in-frame deletion of nine amino acids (VTMHHALLQ)". Absent in 48 Sardinian and 384 European controls; 74 gnomAD heterozygotes per PanelApp review. |
| p.W8X (p.Trp8*) | Nonsense | 2-year-old boy, UPJ obstruction, ataxia | |
| c.655-3C>T | Splice region | Two siblings with UPJ obstruction | 112 heterozygotes and 1 homozygote in gnomAD per PanelApp review. |
| p.R29Q (rs200780796) | Missense | Girl with left renal hypoplasia; 5-year-old boy with left UPJ obstruction | UniProt: uncertain significance. |
| p.D200G; p.S843L (rs778586547) | Missense | Cohort patients | Predicted damaging by PolyPhen-2. |
| c.271C>A, p.Leu91Met | Missense | Father and twin sons | PMID:34608560; in silico support only. |
| Truncations at residues 8, 269, 385 | Loss of function | — | UniProt, citing PMID:37746849; uncertain significance. |

- **ACMG classification.** ClinVar could not be retrieved, so no classifications are stated.
- **Functional consequence.** Presumed loss of function. No functional assay of patient missense alleles was found.
- **Allelic disorder.** A homozygous 4-kb deletion/20-bp insertion removing the last two exons causes SPG23 (OMIM 270750) (PMID:28157540). One homozygous proband had a horseshoe kidney, but the authors note "the lack of urinary tract abnormalities in heterozygotes and some homozygotes."
- **Modifier genes, epigenetics, chromosomal abnormalities.** None reported. Copy-number analysis in the index family "excluded major genomic imbalances."
- **Somatic.** A somatic DSTYK mutation in a solitary fibrous tumor (PMID:31201369) is unrelated to CAKUT.

## 5. Environmental Information

No environmental, lifestyle or infectious factors specific to DSTYK-related CAKUT were found. This section is not applicable beyond general CAKUT risk factors, which I did not retrieve.

## 6. Mechanism / Pathophysiology

**Causal chain:**

1. A heterozygous DSTYK loss-of-function variant (nonsense, splice-altering, or putatively damaging missense) **leads to** reduced functional DSTYK. Aberrant splicing is demonstrated for c.654+1G>A; haploinsufficiency is inferred.
2. Reduced DSTYK **results in** blunted ERK phosphorylation downstream of FGF receptors. This is demonstrated in vitro only: "siRNA silencing of DSTYK significantly prevented ERK phosphorylation"; the effect "was not mediated by a direct physical interaction of DSTYK with FGFR2" (PMID:23862974).
3. Attenuated FGF–ERK signalling in the ureteric bud and metanephric mesenchyme, where "DSTYK colocalizes with both FGFR1 and FGFR2", **is proposed to disturb** reciprocal bud–mesenchyme induction. This step is inferred from colocalisation and zebrafish morphants, not shown in patient tissue.
4. The developmental disturbance **leads to** two branches:
   - **(a) Ureter and pelvis:** UPJ obstruction or vesicoureteral reflux, causing hydronephrosis. DSTYK is present "in all layers of transitional ureteric epithelium and in the ureteric smooth-muscle cells". Knockout mice develop obstructive uropathy at 20–40% penetrance (PMID:37746849).
   - **(b) Parenchyma:** renal hypodysplasia or agenesis.
5. Obstruction and reduced nephron mass **result in** progressive chronic kidney disease and kidney failure in a subset. This is observed clinically; the tissue-level mechanism was not studied.
6. **Extra-renal branch (inferred):** DSTYK's central nervous system role may explain epilepsy, ataxia and spasticity in some carriers, supported by the loss-of-function burden in epilepsy (PMID:37746849).

**Supporting detail:**

- **Expression.** "DSTYK is highly expressed in the maturing epithelia of all major organs, localizing to cell membranes." In human fetal kidney at week 6, RIP5/DSTYK was in 89.6% of metanephric mesenchyme cells (PMID:31047684). RIP5-positive cells were decreased in CAKUT fetal kidneys (PMID:36555181).
- **Cell death.** RIP5 overexpression induces caspase-dependent and caspase-independent death (PMID:15178406). DSTYK-depleted skin cells show increased death after UV irradiation (PMID:28157540).
- **Lysosome/mTORC1.** DSTYK is "located in late endosomal/lysosomal compartments". Its loss inhibits lysosome biogenesis through mTORC1-dependent repression of TFEB nuclear translocation in zebrafish notochord (PMID:31980602). Relevance to kidney is untested.
- **Cytoskeleton.** Knockout mice show "swelling and diffuse distribution of F-actin cytoskeleton in proximal convoluted tubules"; profilin 1 and 2 are binding partners (Liu et al., Int J Clin Exp Pathol 2017;10(5):6157-6169; no PMID retrieved).
- **Innate immunity.** DSTYK phosphorylates STING at late endosomes (PMID:39979465). There is no evidence of immune involvement in CAKUT1.
- **Omics.** No transcriptomic, proteomic, metabolomic, single-cell or spatial datasets specific to this disease were retrieved.

**Suggested ontology labels (IDs not retrieved):**
- GO: fibroblast growth factor receptor signaling pathway; positive regulation of ERK1 and ERK2 cascade; ureteric bud development; metanephros development.
- CL: ureteric bud cell; metanephric mesenchyme cell; kidney collecting duct principal and intercalated cells; urothelial cell; ureter smooth muscle cell.

## 7. Anatomical Structures Affected

- **Primary organs:** kidney; renal pelvis and ureteropelvic junction; ureter. Bladder and bladder neck are involved in one family (PMID:34608560).
- **Secondary:** central nervous system (epilepsy, ataxia, spasticity) in a minority.
- **Tissue and cell level:** ureteric bud epithelium, metanephric mesenchyme, tubular epithelia, urothelium and ureteric smooth muscle.
- **Subcellular:** apical and basolateral plasma membrane, apical cell–cell junctions and cytoplasm (PMID:23862974); late endosome/lysosome (PMID:31980602).
- **Laterality:** unilateral (left hypoplasia, left hydronephrosis) or bilateral (bilateral hydronephrosis).
- **UBERON labels (IDs not retrieved):** kidney, ureter, renal pelvis, ureteric bud, metanephric mesenchyme, urinary bladder.

## 8. Temporal Development

- **Onset.** Congenital, during nephrogenesis. Detection ranges from birth to adulthood (1–37 years in the index family).
- **Course.** Lifelong structural defect; stable in many, progressive to kidney failure in some (ages 8, 10 and 23). Epilepsy arose in the third decade.
- **Remission.** No spontaneous remission is described.
- **Critical period.** Embryonic kidney induction, plus the postnatal window for relieving obstruction. The latter is a general CAKUT principle, not DSTYK-specific evidence.

## 9. Inheritance and Population

- **Inheritance.** Autosomal dominant with incomplete penetrance; OMIM frames it as susceptibility.
- **Penetrance.** The index family showed "low penetrance (43.8%)" on re-analysis (PMID:37746849). The variant was present in "two apparently unaffected members (who were 44 and 20 years old at the last follow-up visit)" (PMID:23862974).
- **Expressivity.** Variable, both within and between families.
- **Anticipation, germline mosaicism, consanguinity.** Not reported.
- **Founder effect.** Not established; the index variant arose in a Sardinian family but also appears in gnomAD.
- **Epidemiology.**
  - Disease-specific prevalence is unknown.
  - CAKUT overall occurs in about 1 in 500 live births (OMIM text via MedGen).
  - The original estimate of 2.3% of CAKUT cases was not reproduced in the French cohort (PMID:28566479).
- **Populations.** Reported carriers come from cohorts recruited in Italy, Macedonia, Poland, Croatia and New York (author affiliations; per-patient ethnicity was not retrieved). One further report is in Chinese Han patients (PMID:28618409).
- **Sex ratio.** Both sexes are affected; no ratio is available.

## 10. Diagnostics

- **Imaging.** Renal ultrasound was used to classify the index family, and an intravenous pyelogram is shown for the p.W8X carrier. Cystoscopy was used in the p.Leu91Met family.
- **Laboratory.** Renal function testing; no disease-specific biomarker exists.
- **Genetic testing.**
  - DSTYK is on the Genomics England CAKUT panel (Green, monoallelic).
  - The Australian panel reportedly rates it Amber with a "disputed" tag (search snippet only).
  - Exome or panel sequencing is the practical route. Single DSTYK variants, particularly missense variants and c.654+1G>A, need cautious interpretation given their population frequencies.
  - The discovery study excluded HNF1B, PAX2 and EYA1 mutations and structural variants in carriers.
  - Karyotype, FISH, mitochondrial and repeat-expansion testing are not applicable.
- **Differential diagnosis.** Other monogenic CAKUT (HNF1B, PAX2, EYA1, TBX18, NRIP1, PBX1, GREB1L), copy-number disorders, and SPG23 for biallelic DSTYK variants.
- **Screening.** Renal ultrasound of variant-carrying relatives is reasonable. No formal guideline was found.

## 11. Outcome/Prognosis

- **Kidney failure.** 3 of 7 affected index-family members developed it, all with UPJ obstruction. The remainder had preserved function.
- **Survival, mortality, quality of life.** No DSTYK-specific data.
- **General CAKUT context.** CAKUT accounts "for 40 to 50% of pediatric cases and 7% of adult cases of end-stage renal disease (ESRD) worldwide" (PMID:23862974, introduction).
- **Prognostic factors (inferred).** Obstructive lesions, bilateral disease and reduced renal mass. No molecular prognostic biomarker exists.

## 12. Treatment

No DSTYK-specific therapy, clinical trial or pharmacogenomic data were found. Management follows general CAKUT practice; I did not retrieve guideline sources, so these are generic.

- **Surgical:** correction of obstruction (pyeloplasty) or reflux (NCIT labels: Pyeloplasty; Ureteral Reimplantation).
- **Supportive:** chronic kidney disease care, blood pressure control, infection management.
- **Kidney replacement:** dialysis and transplantation (NCIT labels: Dialysis; Kidney Transplantation).
- **Neurological:** antiseizure treatment where epilepsy occurs.
- **Research only:** DSTYK inhibition is being explored in oncology (PMID:36169652, PMID:39536877); this is not relevant to treating CAKUT1.

## 13. Prevention

- **Primary prevention.** None known.
- **Secondary prevention.** Ultrasound surveillance of carriers and prenatal ultrasound in at-risk pregnancies (inferred from general practice).
- **Genetic counselling.** Should stress about 44% penetrance in the best-studied family, variable expressivity, and the unsettled gene–disease validity. Predictive, prenatal or preimplantation testing has limited utility for this reason.
- **Tertiary prevention.** Timely relief of obstruction and kidney-protective care.
- **Immunization, public health measures.** Not applicable.

## 14. Other Species / Natural Disease

- **Orthologs.**
  - Mouse *Dstyk*: MGI:1925064, NCBI Gene 213452.
  - Zebrafish *dstyk*: ZDB-GENE-040826-2, taken secondhand from an MGI link.
  - NCBI Taxon IDs were not retrieved.
- **Natural disease.** No naturally occurring veterinary disease or breed association was found; OMIA was not searched. Zoonotic transmission is not applicable.
- **Conservation.** Dusty is a single-copy gene widely expressed in vertebrates (PMID:17123648).

## 15. Model Organisms

| Model | Design | Findings | Recapitulation |
|---|---|---|---|
| Mouse knockout, three inbred strains (PMID:37746849) | *Dstyk*-/- | "∼20% to 25% penetrance of obstructive uropathy, at least, in C57BL/6J and FVB/NJ"; about 40% in C3H/HeJ, mild to moderate | Good for incomplete penetrance and obstructive phenotype. Human disease is heterozygous; heterozygote mouse data were not retrieved. |
| Mouse knockout, exons 4–13 deleted (Liu 2017; PMID:25400726) | Kinase-domain ablation | "The appearance of the urogenital system and the gross kidney anatomy of Dstyk-/- mice were normal"; proximal tubule F-actin disorganisation; impaired spatial learning | Does not reproduce CAKUT; consistent with low penetrance or small sample. |
| Zebrafish morpholino (PMID:23862974) | Exon 9 splice-blocking, also in p53 mutants | Growth retardation, "cloacal malformations that correspond to lower genitourinary defects in mammals", pericardial effusion "attributable to both heart and kidney failure" | Resembles global FGF loss; morpholino caveats apply. |
| Zebrafish germline mutants (PMID:31980602, PMID:31995030) | ENU and CRISPR alleles | Notochord vacuole defects and scoliosis; adult-viable | No kidney phenotype reported in the text retrieved; contrasts with morphants. |
| HEK293T siRNA (PMID:23862974) | Knockdown | Blocks FGF-stimulated ERK phosphorylation | Pathway model only. |

- **Resources.** MGI lists 20 *Dstyk* alleles and links the gene to CAKUT1 and SPG23 ([MGI](https://www.informatics.jax.org/marker/MGI:1925064)). IMPC and ZFIN pages could not be read.
- **Not found.** No iPSC or organoid model of this disease was found.

## Key References

- Sanna-Cherchi S, et al. Mutations in DSTYK and dominant urinary tract malformations. N Engl J Med 2013;369(7):621-9. PMID:23862974; PMCID PMC3846391; doi:10.1056/NEJMoa1214479. [Author manuscript](https://escholarship.org/uc/item/2hg4p0g8)
- Martino J, et al. Genet Med 2023;25(12):100983. PMID:37746849; doi:10.1016/j.gim.2023.100983
- Heidet L, et al. J Am Soc Nephrol 2017;28(10):2901-14. PMID:28566479
- Vidic C, et al. Mol Cell Pediatr 2021;8(1):13. PMID:34608560; doi:10.1186/s40348-021-00122-y
- Lee JYW, et al. Am J Hum Genet 2017;100(2):364-70. PMID:28157540
- Wu H, et al. Am J Nephrol 2017;46(1):55-63. PMID:28618409
- Liu JW, et al. Int J Clin Exp Pathol 2017;10(5):6157-69. [PDF](https://e-century.us/files/ijcep/10/5/ijcep0052103.pdf)
- Li K, et al. Int J Clin Exp Pathol 2014;7(10):6486-92. PMID:25400726
- Sun X, et al. Nat Commun 2020;11:479. PMID:31980602
- Bagwell J, et al. eLife 2020;9:e51221. PMID:31995030
- Racetin A, et al. Acta Histochem 2019;121(5):531-8. PMID:31047684
- Kelam N, et al. Int J Mol Sci 2022;23(24):15537. PMID:36555181
- Zha J, et al. Biochem Biophys Res Commun 2004;319(2):298-303. PMID:15178406
- Peng J, et al. Biochim Biophys Acta 2006;1759(11-12):562-72. PMID:17123648

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 21 |
| On topic | 7 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:15178406` (2 mentions) - RIP5 is a RIP-homologous inducer of cell death.
  - shared terms: family
- `PMID:17123648` (2 mentions) - Dusty protein kinases: primary structure, gene evolution, tissue specific expression and unique features of the catalytic domain.
  - shared terms: gene

Weighed against this report's own most characteristic terms: `dstyk`, `cakut`, `kidney`, `disease`, `found`, `variant`, `renal`, `family`, `obstruction`, `carrier`, `gene`, `epilepsy`, `heterozygous`, `patient`, `urinary`, `mutation`, `affected`, `index`, `penetrance`, `failure`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 12 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 6 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0080206` (1 mention) - the report calls it "DOID"; DOID calls it **congenital anomalies of the kidney and urinary tract 1**
- `HP:0000122` (1 mention) - the report calls it "Ureteropelvic junction obstruction, with hydronephrosis"; HP calls it **Unilateral renal agenesis**
- `HP:0000074` (1 mention) - the report calls it "Vesicoureteral reflux"; HP calls it **Ureteropelvic junction obstruction**
- `HP:0000076` (1 mention) - the report calls it "Unilateral renal agenesis (solitary kidney)"; HP calls it **Vesicoureteral reflux**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000089` (1 mention) - the report calls it "Renal hypoplasia / hypodysplasia"; HP calls it **Renal hypoplasia**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `OMIM`, `MGI`.