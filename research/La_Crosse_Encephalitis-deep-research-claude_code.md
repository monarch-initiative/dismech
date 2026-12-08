---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-03T02:56:56.348100'
end_time: '2026-12-03T03:00:59.209406'
duration_seconds: 242.86
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: La Crosse Encephalitis
  mondo_id: MONDO:0019378
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: La Crosse virus infectious encephalitis; Californian encephalitis; La
    Crosse virus caused infectious encephalitis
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
  - claude-opus-5-5
  web_search_requests: 12
  num_turns: 18
  total_cost_usd: 1.0871593000000002
  session_id: 3ecab310-6f87-4557-b7b5-2feb14e36368
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 16
  retrieval_calls: 14
  assistant_text_blocks: 5
citation_count: 24
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 35
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 1
  labels_mismatched: 8
  mislabelled_terms:
  - term_id: HP:0001945
    reported_labels:
    - Very common, acute onset
    ontology_label: Fever
  - term_id: HP:0002315
    reported_labels:
    - Common prodrome
    ontology_label: Headache
  - term_id: HP:0002013
    reported_labels:
    - Common prodrome
    ontology_label: Vomiting
  - term_id: HP:0001250
    reported_labels:
    - "~\u2153 of hospitalized; nearly **50%** in some pediatric series"
    ontology_label: Seizure
  - term_id: HP:0011446
    reported_labels:
    - Frequent in encephalitis
    ontology_label: Abnormality of mental function
  - term_id: HP:0033858
    reported_labels:
    - meningitis
    ontology_label: Organized thrombi within interlobular vein lumen
  - term_id: HP:0012310
    reported_labels:
    - Typical; glucose normal
    ontology_label: Abnormal monocyte count
  - term_id: HP:0002922
    reported_labels:
    - "~\u2153 of cases"
    ontology_label: Increased CSF protein concentration
  labels_variant: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** La Crosse Encephalitis
- **MONDO ID:** MONDO:0019378 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** La Crosse virus infectious encephalitis; Californian encephalitis; La Crosse virus caused infectious encephalitis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **La Crosse Encephalitis** covering all of the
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

Let me try PubMed E-utilities directly for abstracts.

Let me gather more on virology, mechanism, diagnostics, and the key cohort papers.

Let me gather the mechanism/animal-model and prevention details, plus confirm key review facts.

I have enough material to write a comprehensive, well-sourced report. Let me pin down a few key PMIDs.

# Comprehensive Research Report: La Crosse Encephalitis

**MONDO:0019378 · Category: Infectious Disease**

**Interpretation note (stated per instructions):** This template is built around monogenic/heritable disease fields (causal gene, OMIM, inheritance, ACMG variants, etc.). La Crosse encephalitis is an **arboviral infectious disease**, not a genetic disorder. The "causal gene(s): not recorded" field is correct — there is **no human causal gene**; the etiologic agent is **La Crosse virus (LACV)**, a segmented negative-sense RNA orthobunyavirus. Accordingly, gene/variant/inheritance sections are reframed around the viral genome and host-susceptibility factors, and are marked "not applicable" where a human Mendelian gene is expected. Sections are populated from retrieved sources; where I could not retrieve adequate primary data, I say so in that section rather than fill from memory.

---

## 1. Disease Information

La Crosse encephalitis (LACE) is a mosquito-borne (arboviral) neuroinvasive disease caused by La Crosse virus, the most common cause of pediatric neuroinvasive arboviral disease in the United States ([CDC, clinical signs](https://www.cdc.gov/la-crosse-encephalitis/hcp/clinical-signs/); [Gaensbauer et al., *Pediatrics* 2014, PMID 25113294](https://pubmed.ncbi.nlm.nih.gov/25113294/)). Infection ranges from asymptomatic/mild febrile illness to aseptic meningitis and severe encephalitis with seizures, focal neurologic signs, and (rarely) death. Severe disease predominantly affects children under 16 ([CDC, treatment/prevention](https://www.cdc.gov/la-crosse-encephalitis/hcp/treatment-prevention/)).

**Key identifiers:**
- **MONDO:** 0019378
- **MeSH:** "Encephalitis, California" (La Crosse encephalitis is the dominant cause of "California serogroup" encephalitis); the virus is indexed as "La Crosse virus."
- **ICD-10:** A83.5 (California encephalitis / La Crosse encephalitis). **ICD-11:** arboviral encephalitis (California-serogroup) under mosquito-borne viral encephalitis.
- **OMIM:** Not applicable (infectious, not Mendelian).
- **Orphanet:** Not a classic rare-genetic entry; it is a notifiable arboviral disease in the US.

**Synonyms:** La Crosse virus infectious encephalitis; California encephalitis (historical, because LACV is the principal member of the California serogroup); La Crosse virus-caused infectious encephalitis.

**Information source type:** Predominantly **aggregated, disease-level** — national surveillance (CDC ArboNET), published clinical cohorts, and experimental virology/animal models — rather than individual EHR records.

---

## 2. Etiology

**Primary cause (infectious):** Infection with **La Crosse virus (LACV)**, genus *Orthobunyavirus*, family *Peribunyaviridae* (older literature: *Bunyaviridae*), California serogroup ([PMC6784171](https://pmc.ncbi.nlm.nih.gov/articles/PMC6784171); CHEBI/NCBI Taxonomy — see §14). Transmission is by the bite of an infected mosquito, principally the **eastern treehole mosquito *Aedes (Ochlerotatus) triseriatus***; the virus is maintained in a mosquito–small-mammal (chipmunk, tree squirrel) cycle, with **transovarial transmission** being the most important maintenance mechanism ([PMC6784171](https://pmc.ncbi.nlm.nih.gov/articles/PMC6784171)).

**Risk factors (environmental/behavioral):**
- **Young age** — severe disease occurs most often in children <16 years ([CDC treatment/prevention](https://www.cdc.gov/la-crosse-encephalitis/hcp/treatment-prevention/)); 60% of 2003–2019 cases were in children aged 0–9 ([Vahey et al. 2021, PMID 34280142](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592351)).
- **Outdoor exposure** in or near wooded areas; residences near woods or with numerous water-holding containers (eastern treehole mosquito breeding sites) ([CDC about](https://www.cdc.gov/la-crosse-encephalitis/about/); Minnesota DOH; North Carolina DHHS).
- **Season** — highest risk July–September in temperate zones ([CDC](https://www.cdc.gov/la-crosse-encephalitis/about/)).
- **Geography** — upper Midwest historically, with expansion into the mid-Atlantic and southeastern/Appalachian states.

**Genetic/host-susceptibility risk factors:** No validated human susceptibility loci were retrieved. Experimental data indicate **age** is the dominant host determinant: in mice, juveniles are susceptible and adults resistant, and adaptive immunity (T and B cells) is required for adult resistance ([*J Neuroinflammation* 2017, s12974-017-0836-3](https://jneuroinflammation.biomedcentral.com/articles/10.1186/s12974-017-0836-3)). I could not retrieve GWAS/ClinVar data for human LACE susceptibility — **not available**.

**Protective factors:** Personal protective measures reduce risk (repellents, clothing, screens, elimination of breeding sites — see §13). No genetic protective variants retrieved — **not available**.

**Gene–environment interactions:** Not characterized in humans in retrieved literature; the principal interaction is **host age × neuroinvasion** (demonstrated in animal models, §6, §15).

---

## 3. Phenotypes

Evidence is primarily from pediatric cohorts ([McJunkin et al., *NEJM* 2001, PMID 11248155](https://www.qxmd.com/r/11248155); [CDC clinical signs](https://www.cdc.gov/la-crosse-encephalitis/hcp/clinical-signs/)).

| Phenotype | Type | Frequency / characteristics | Suggested HPO |
|---|---|---|---|
| Fever | sign | Very common, acute onset | HP:0001945 |
| Headache | symptom | Common prodrome | HP:0002315 |
| Vomiting | symptom | Common prodrome | HP:0002013 |
| Seizures | sign | ~⅓ of hospitalized; nearly **50%** in some pediatric series | HP:0001250 |
| Altered mental status / disorientation | sign | Frequent in encephalitis | HP:0011446 |
| Aphasia / dysarthria | sign | Reported | HP:0002381 / HP:0001260 |
| Paresis/paralysis | sign | Reported in encephalitis | HP:0001269 |
| Movement disorders | sign | Reported | HP:0100022 |
| Cranial nerve palsies | sign | Reported | HP:0001291 |
| Aseptic meningitis | clinical entity | ~13% | HP:0033858 (meningitis) |
| Hyponatremia (SIADH) | lab abnormality | ~21% | HP:0002902 |
| CSF pleocytosis (mild) | lab abnormality | Typical; glucose normal | HP:0012310 |
| Elevated CSF protein | lab abnormality | ~⅓ of cases | HP:0002922 |

> Quote: "Most of the patients were school-aged children (mean … age, 7.8±3.5 years; range, 0.5 to 15.0)… 13 percent had aseptic meningitis… hyponatremia (sodium, <135 mmol per liter) was present in 21 percent" ([McJunkin et al. 2001](https://www.qxmd.com/r/11248155)).

**Onset:** Acute, typically after a ~5–15 day incubation (late spring–early fall). **Severity:** Variable — most infections mild/subclinical; a minority progress to severe encephalitis. **Progression:** Acute, usually monophasic/self-limited over days to ~2 weeks; ~11% of hospitalized children deteriorate in hospital, associated with **falling serum sodium and rising temperature** ([McJunkin et al. 2001](https://www.qxmd.com/r/11248155)).

**Quality-of-life impact:** Long-term cognitive and behavioral deficits are reported; in McJunkin's follow-up of 28 children, more cognitive/behavioral deficits were evident 10–18 months after illness. Sequelae (epilepsy, hemiparesis, cognitive/neurobehavioral abnormalities) occur in **6–15%** of diagnosed cases ([CDC clinical signs](https://www.cdc.gov/la-crosse-encephalitis/hcp/clinical-signs/)). Formal EQ-5D/SF-36 data: **not retrieved**.

---

## 4. Genetic/Molecular Information

**Not applicable as a human Mendelian disease** — there is no human causal gene (OMIM/ClinVar/HGMD not applicable). The relevant "genetics" is the **viral genome**:

- LACV has a **tripartite, negative-sense, single-stranded RNA genome**: **Large (L)** segment → RNA-dependent RNA polymerase; **Medium (M)** segment → glycoprotein precursor processed into Gn, Gc, and the nonstructural protein NSm; **Small (S)** segment → nucleocapsid (N) protein and, in an overlapping reading frame, the nonstructural protein **NSs** ([PMC6784171](https://pmc.ncbi.nlm.nih.gov/articles/PMC6784171)).
- **Key virulence determinant — NSs:** NSs is the principal virulence factor and a type-I interferon antagonist; it degrades the **RPB1 subunit of host RNA polymerase II**, shutting down host transcription. A recombinant NSs-deletion virus (rLACVΔNSs) strongly induced interferon, whereas wild-type suppressed it ([Blakqori/Verbruggen et al., *J Virol*; St Andrews research portal](https://research-portal.st-andrews.ac.uk/en/publications/la-crosse-bunyavirus-nonstructural-protein-nss-serves-to-suppress/); [PMC7081911, 2020, Elongin C link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7081911)). Suggested GO: **GO:0039563** (suppression by virus of host RNA polymerase II activity); **GO:0039502** (suppression of host type I IFN).
- **Neuroinvasion determinant — Gc:** Reassortant studies mapped neurovirulence/neuroinvasion largely to the **M and L segments**; a recent study found the **Gc fusion peptide** affects the virus's ability to access the CNS (neuroinvasion) but not intrinsic neurovirulence after direct intracranial inoculation ([PMC12458954](https://pmc.ncbi.nlm.nih.gov/articles/PMC12458954)).
- **Reassortment:** ~25% of naturally infected *Ae. triseriatus* carried reassorted segments; the prototype LACV S/L segments align with Bunyamwera-like and the M segment with Batai-like lineages ([PMC6784171](https://pmc.ncbi.nlm.nih.gov/articles/PMC6784171)).

Human modifier genes, epigenetics, and chromosomal abnormalities: **not applicable**.

---

## 5. Environmental Information

- **Infectious agent:** La Crosse virus (see §1, §14).
- **Vector/ecological factors:** *Aedes triseriatus* (eastern treehole mosquito); breeding in **water-filled tree holes and artificial containers** (tires, buckets). Invasive *Aedes albopictus* and *Aedes japonicus* can also carry LACV and may contribute to geographic spread ([PMC6784171](https://pmc.ncbi.nlm.nih.gov/articles/PMC6784171)).
- **Lifestyle/occupational:** Time spent outdoors in wooded/peridomestic environments ([CDC](https://www.cdc.gov/la-crosse-encephalitis/about/)).
- **Toxins/radiation/pollution:** Not relevant to etiology.

CHEBI terms are not applicable to etiology (no chemical cause).

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain** (initiating event → clinical manifestation; inferred steps flagged):

1. An infected *Aedes triseriatus* mosquito bites a host → **inoculation of LACV into skin/subcutaneous tissue** ([PMC6784171](https://pmc.ncbi.nlm.nih.gov/articles/PMC6784171)).
2. LACV replicates in peripheral tissues → **primary viremia**. *(In adults, limited peripheral replication + adaptive immunity usually terminates infection here — hence age-dependent resistance; demonstrated in mice, [PMC/*J Neuroinflammation* 2017](https://jneuroinflammation.biomedcentral.com/articles/10.1186/s12974-017-0836-3).)*
3. **NSs suppresses the host type-I interferon response** by degrading RNA Pol II subunit RPB1 → blunted antiviral state permits viral amplification ([St Andrews portal](https://research-portal.st-andrews.ac.uk/en/publications/la-crosse-bunyavirus-nonstructural-protein-nss-serves-to-suppress/); [PMC7081911](https://pmc.ncbi.nlm.nih.gov/articles/PMC7081911)).
4. Viremia leads to **neuroinvasion** — crossing into the CNS; the **Gc glycoprotein fusion peptide** is a key determinant of CNS access, and **age influences brain capillary endothelial cell susceptibility/death**, contributing to BBB crossing in the young ([PMC12458954](https://pmc.ncbi.nlm.nih.gov/articles/PMC12458954); [PMC8173794, 2021](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8173794/)).
   - **Branch — age:** juvenile/weanling hosts permit neuroinvasion and disease; adults generally resist (peripheral control + adaptive immunity) ([*J Neuroinflammation* 2017](https://jneuroinflammation.biomedcentral.com/articles/10.1186/s12974-017-0836-3)).
5. Within the CNS, **LACV infects neurons** → results in **neuronal apoptosis**. Newborn mice show TUNEL-positive apoptosis with neuronal dropout; in culture, human **bcl-2** expression protects neurons, implicating the intrinsic (mitochondrial) apoptotic pathway ([Pekosz et al., *J Virol* 1996, PMC190490](https://pmc.ncbi.nlm.nih.gov/articles/PMC190490)).
6. Apoptotic signaling involves **SARM1** and **caspase-3 activation**; neuronal maturation increases susceptibility to LACV-induced apoptosis ([2013 *J Virol*, PMID 23499490](https://www.pubmed.gov/23499490/); [*J Neuroinflammation* 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6433036)). *(Inferred as central effector of tissue injury.)*
7. Neuronal death + **neuroinflammation** (microglial/immune activation) → **encephalitis**: cerebral edema, seizures, focal deficits → clinical neuroinvasive disease; severe deterioration tracks with hyponatremia/SIADH and raised ICP ([McJunkin 2001](https://www.qxmd.com/r/11248155)).

**Pathway/process coverage:**
- **Molecular pathways:** Type-I IFN induction/signaling antagonism (host RNA Pol II shutdown via RPB1 degradation, Elongin C–dependent) ([St Andrews](https://research-portal.st-andrews.ac.uk/en/publications/la-crosse-bunyavirus-nonstructural-protein-nss-serves-to-suppress/); [PMC7081911](https://pmc.ncbi.nlm.nih.gov/articles/PMC7081911)).
- **Cellular processes:** **Apoptosis** (GO:0006915), intrinsic apoptotic pathway (GO:0097193), neuroinflammation, SARM1-dependent neuronal death.
- **Protein dysfunction:** NSs → loss of host transcription; Gc fusion activity → neuroinvasion.
- **Immune involvement:** IFN antagonism; adaptive (T/B cell) immunity required for host resistance in adults.
- **Tissue damage:** Neuronal apoptosis/necrosis, cerebral edema.
- **Suggested GO/CL:** biological process — GO:0006915 (apoptotic process), GO:0039563 (suppression of host RNA Pol II); cell types — neuron **CL:0000540**, brain microvascular endothelial cell **CL:0002139**, microglial cell **CL:0000129**.

**Molecular profiling (transcriptomics/proteomics/metabolomics/single-cell/spatial):** Human organoid and cerebral-organoid models have been used to study LACV-induced brain cell death ([NIH news](https://www.nih.gov/news-events/news-releases/cerebral-organoid-model-provides-clues-about-how-prevent-virus-induced-brain-cell-death)), but I did not retrieve specific GEO/PRIDE/metabolomics datasets — **largely not available** in retrieved sources.

---

## 7. Anatomical Structures Affected

- **Primary organ:** Brain — **central nervous system** (encephalitis). UBERON: brain **UBERON:0000955**; cerebral cortex **UBERON:0000956**; meninges **UBERON:0002360**.
- **Regional involvement (imaging):** Temporal lobe (can mimic herpes simplex encephalitis), thalamus, basal ganglia, with leptomeningeal and cortical gadolinium enhancement reported in a 2025 pediatric cohort (n=56); imaging is often normal or nonspecific ([CDC clinical signs](https://www.cdc.gov/la-crosse-encephalitis/hcp/clinical-signs/); [MRI cohort summary](https://ersearch2.cvtisr.sk/vufind/SummonRecord/FETCH-LOGICAL-c328t-72a999e685fe1a28d671291d2440c0da2ce47d55b75f1cf987777a99b868fdae2?lng=en)). Temporal lobe UBERON:0002771; thalamus UBERON:0001897; basal ganglia UBERON:0002420.
- **Body system:** Nervous system (UBERON:0001016). Secondary: endocrine (SIADH → hyponatremia).
- **Tissue/cell level:** Nervous tissue; **neurons** (CL:0000540) are the principal infected/dying cell; **brain microvascular endothelial cells** (CL:0002139) are infected during neuroinvasion ([PMC8173794](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8173794/)).
- **Subcellular:** Mitochondria (intrinsic apoptosis; bcl-2 protection) — GO:0005739; nucleus (host RNA Pol II degradation) — GO:0005634.
- **Lateralization:** Often **asymmetric/unilateral** — EEG commonly shows unilateral slowing or periodic lateralized epileptiform discharges ([CDC clinical signs](https://www.cdc.gov/la-crosse-encephalitis/hcp/clinical-signs/)).

---

## 8. Temporal Development

- **Onset:** Acute, seasonal (July–September in temperate US; year-round possible in subtropical Gulf states where vectors remain active) ([CDC](https://www.cdc.gov/la-crosse-encephalitis/about/)). Primarily **pediatric** onset.
- **Progression:** Prodrome (fever, headache, vomiting) → in neuroinvasive cases, encephalitis with seizures/altered consciousness over days; ~11% of hospitalized children worsen acutely in hospital ([McJunkin 2001](https://www.qxmd.com/r/11248155)).
- **Course/duration:** Usually **self-limited/monophasic**, with acute illness resolving over ~1–2 weeks; most recover. A minority have persistent sequelae (epilepsy, cognitive/behavioral deficits).
- **Critical period / intervention window:** Early supportive management of raised ICP, seizures, and hyponatremia during the acute deterioration phase is the key intervention window.

---

## 9. Inheritance and Population

**Inheritance:** Not applicable (infectious; no Mendelian inheritance, penetrance, anticipation, founder effects, carrier frequency, or consanguinity).

**Epidemiology:**
- **US burden:** ~30–90 neuroinvasive cases reported annually ([CDC data & maps](https://www.cdc.gov/la-crosse-encephalitis/data-maps/)); LACV is the leading cause of pediatric neuroinvasive arboviral disease ([Gaensbauer et al. 2014, PMID 25113294](https://pubmed.ncbi.nlm.nih.gov/25113294/)).
- **2003–2019 surveillance:** 1,281 total reported cases; 1,183 (92%) neuroinvasive; **766 (60%) in children aged 0–9** ([Vahey et al. 2021, PMC8592351](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592351)).
- **2003–2012 pediatric data:** LACV 665 cases (55%) and West Nile 505 (41%) were the top etiologies of pediatric neuroinvasive arboviral disease; LACV affected **younger** children than WNV ([Gaensbauer et al. 2014, PMID 25113294](https://pubmed.ncbi.nlm.nih.gov/25113294/)).
- **Under-reporting:** CDC notes substantial under-diagnosis/under-reporting of milder cases; neuroinvasive counts are the most reliable trend metric ([CDC data & maps](https://www.cdc.gov/la-crosse-encephalitis/data-maps/)).

**Geographic distribution:** Historically the upper Midwest (named for La Crosse, Wisconsin); now also **mid-Atlantic and southeastern/Appalachian** states (West Virginia, North Carolina, Tennessee). Nine states reported LACV-positive mosquito pools in 2003–2019, including three with no reported human cases ([Vahey et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592351)).

**Sex ratio / age distribution:** Male predominance is reported in several series (consistent with outdoor-exposure patterns); strongly skewed to **children**, especially <10 years. Exact current sex ratio: check primary surveillance — a specific figure was **not retrieved** here.

---

## 10. Diagnostics

**Primary method — serology** ([CDC diagnosis/testing](https://www.cdc.gov/la-crosse-encephalitis/hcp/diagnosis-testing/)):
- **IgM-capture ELISA (MAC-ELISA)** on serum and/or CSF — presumptive diagnosis.
- **Confirmation by plaque-reduction neutralization test (PRNT)** because the IgM assay cross-reacts with related California-serogroup viruses (e.g., **Jamestown Canyon virus**). "A positive La Crosse virus IgM test result should be confirmed by neutralizing antibody testing" ([CDC](https://www.cdc.gov/la-crosse-encephalitis/hcp/diagnosis-testing/)).

**CSF:** Mild lymphocytic pleocytosis, **normal glucose**, protein elevated in ~⅓ of cases ([CDC clinical signs](https://www.cdc.gov/la-crosse-encephalitis/hcp/clinical-signs/)). LOINC-type analytes: CSF WBC, CSF protein, CSF glucose.

**Molecular/culture:** Virus isolation/RT-PCR is insensitive on blood/CSF — most isolates/RNA come from **brain tissue**; molecular testing may be needed in immunocompromised patients. **Negative NAT/culture does not exclude infection** ([CDC](https://www.cdc.gov/la-crosse-encephalitis/hcp/diagnosis-testing/)).

**Imaging:** CT usually normal; MRI often normal or nonspecific but may show temporal-lobe/thalamic/basal ganglia signal change and leptomeningeal or cortical enhancement — can mimic **herpes simplex encephalitis** ([2025 MRI cohort](https://ersearch2.cvtisr.sk/vufind/SummonRecord/FETCH-LOGICAL-c328t-72a999e685fe1a28d671291d2440c0da2ce47d55b75f1cf987777a99b868fdae2?lng=en)).

**EEG:** Unilateral slowing, **periodic lateralized epileptiform discharges (PLEDs)**, or seizures in up to ~90% of patients; PLEDs associated with higher complication rate ([CDC clinical signs](https://www.cdc.gov/la-crosse-encephalitis/hcp/clinical-signs/)).

**Clinical criteria / differential:** Diagnosed as a **nationally notifiable arboviral neuroinvasive disease** per CDC/CSTE case definitions (clinically compatible encephalitis/meningitis + laboratory confirmation). Key differential: **herpes simplex encephalitis** (overlapping temporal-lobe MRI and EEG features — empiric acyclovir is given until HSV is excluded), other arboviruses, bacterial/other viral meningoencephalitis.

**Genetic testing / omics diagnostics / screening:** Not applicable (no germline testing, newborn/carrier screening). Genetic/CMA/karyotype/mitochondrial/repeat-expansion testing — **not applicable**.

---

## 11. Outcome / Prognosis

- **Mortality:** ~**1%** case-fatality among diagnosed neuroinvasive disease; most patients survive ([CDC clinical signs](https://www.cdc.gov/la-crosse-encephalitis/hcp/clinical-signs/)). In McJunkin's 127-child cohort, **all survived** ([McJunkin 2001](https://www.qxmd.com/r/11248155)).
- **Sequelae/morbidity:** Neurologic sequelae in **6–15%** — epilepsy, hemiparesis, cognitive and neurobehavioral abnormalities ([CDC](https://www.cdc.gov/la-crosse-encephalitis/hcp/clinical-signs/)). 12% had neurologic deficits at discharge in the 2001 cohort; follow-up suggested additional cognitive/behavioral deficits at 10–18 months ([McJunkin 2001](https://www.qxmd.com/r/11248155)).
- **Recovery:** Most children recover fully; recovery potential is generally good with supportive care.
- **Prognostic factors:** In-hospital deterioration associated with **declining serum sodium and rising temperature**; seizures and PLEDs on EEG associated with greater severity/complications ([McJunkin 2001](https://www.qxmd.com/r/11248155); [CDC](https://www.cdc.gov/la-crosse-encephalitis/hcp/clinical-signs/)).
- Formal QoL instruments (EQ-5D/SF-36/PROMIS), 5/10-year survival tables: **not applicable/not retrieved** (acute, non-chronic disease).

---

## 12. Treatment

**No specific approved antiviral therapy exists; management is supportive** ([CDC treatment/prevention](https://www.cdc.gov/la-crosse-encephalitis/hcp/treatment-prevention/)). Supportive care includes seizure control, management of raised intracranial pressure/cerebral edema, and correction of hyponatremia/SIADH. NCIT suggestions: supportive care NCIT:C15277; anticonvulsant therapy NCIT:C265.

**Investigational antivirals:**
- **Ribavirin (IV):** Used under FDA emergency/compassionate use for severe cases with herniation; a case series followed brain-biopsy-confirmed severe cases ([*Pediatrics* 1997, 99(2):261-267](https://scilit.com/publications/61ec03f2ed55298bb2d9d91a0fd4b965)). A **Phase I safety/pharmacokinetics trial** was conducted ("Safety and pharmacokinetics of ribavirin for the treatment of La Crosse encephalitis," *Pediatr Infect Dis J* 2011;30(10):860-5); dose-escalation was limited by adverse events and the trial was reportedly discontinued at escalated doses. I could not retrieve the trial's full outcome data — **partial**. NCIT: ribavirin NCIT:C1203.
- **Molnupiravir / N4-hydroxycytidine (EIDD-2801):** Preclinically inhibits LACV-induced encephalitis by error catastrophe (less-fit mutated virus) — promising experimental candidate ([PMID 39348391](https://pubmed.ncbi.nlm.nih.gov/39348391/); [NIAID news](https://www.niaid.nih.gov/news-events/lacv-molnupiravir)). Not approved for LACE. NCIT: molnupiravir NCIT:C170244.
- Favipiravir/ribavirin in cell models did not show potency sufficient to advance to mouse testing in one 2024 study.

**Gene/cell/RNA/targeted/immunotherapies, surgery, pharmacogenomics, personalized medicine:** Not applicable — no such therapies exist for this acute viral encephalitis.

**Adverse events:** Ribavirin — dose-dependent toxicity limiting escalation (hematologic/other), per the Phase I experience ([secondary summary](https://en.wikipedia.com/wiki/LaCrosse_virus)); verify against the primary PIDJ 2011 record.

---

## 13. Prevention

**No licensed vaccine** — prevention relies on reducing mosquito exposure ([CDC treatment/prevention](https://www.cdc.gov/la-crosse-encephalitis/hcp/treatment-prevention/)).

- **Primary prevention (personal protection):** EPA-registered repellents (**DEET, picaridin, IR3535, oil of lemon eucalyptus**), long-sleeved shirts/long pants (light-colored), intact window/door screens; protect children playing in wooded areas (Minnesota DOH; North Carolina DHHS).
- **Vector/environmental control:** Eliminate breeding sites — **fill water-holding tree holes** with dirt/sand/pliable cement and remove artificial containers (tires, buckets), ideally in spring before vegetation obscures them (Minnesota DOH).
- **Secondary prevention:** Early recognition and supportive management; no screening programs for asymptomatic individuals.
- **Public health:** Surveillance via ArboNET (nationally notifiable), community source reduction, health education in endemic regions.
- **Genetic counseling / immunization / prophylactic medication / chemoprophylaxis:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Virus taxonomy:** La Crosse virus (La Crosse orthobunyavirus), genus *Orthobunyavirus*, family *Peribunyaviridae*, California serogroup ([Wikipedia/ICTV; PMC6784171](https://pmc.ncbi.nlm.nih.gov/articles/PMC6784171)).
- **Vector host (NCBI Taxon):** *Aedes triseriatus* (eastern treehole mosquito).
- **Vertebrate amplifying/reservoir hosts:** Small mammals — **eastern chipmunk (*Tamias striatus*)** and **tree squirrels (*Sciurus* spp.)**; these are amplifying hosts rather than clinically diseased hosts ([PMC6784171](https://pmc.ncbi.nlm.nih.gov/articles/PMC6784171)).
- **Natural disease in companion animals/wildlife:** Not a recognized clinical disease in domestic animals in retrieved sources; humans are considered dead-end (incidental) hosts. OMIA entry: **not retrieved**.
- **Zoonotic/transmission:** Vector-borne zoonosis; maintained by **transovarial** and horizontal mosquito transmission; no direct person-to-person or animal-to-person transmission.
- **Breed (VBO) / orthologous human gene:** Not applicable.

---

## 15. Model Organisms

- **Primary model — mouse:** Age-dependent model reproducing human age susceptibility. **Weanling/juvenile C57BL/6 mice** develop neurologic disease after peripheral (intraperitoneal) inoculation, while **adults are resistant** ([EID 25(4):18-1016](https://wwwnc.cdc.gov/eid/article/25/4/18-1016)). Adult resistance depends on adaptive immunity — depleting T or B cells increases neurologic disease and brain viral load ([*J Neuroinflammation* 2017](https://jneuroinflammation.biomedcentral.com/articles/10.1186/s12974-017-0836-3)).
  - **Phenotype recapitulation:** Good for the central feature — **juvenile susceptibility / adult resistance** mirroring the pediatric human disease.
  - **Limitations:** Peripheral-vs-intracranial route strongly affects outcome; distinguishes **neuroinvasion** (Gc/BBB, age-dependent) from intrinsic **neurovirulence** ([PMC12458954](https://pmc.ncbi.nlm.nih.gov/articles/PMC12458954)).
- **Newborn mouse model:** Demonstrated in vivo neuronal apoptosis (TUNEL) with neuronal dropout ([Pekosz et al. 1996, PMC190490](https://pmc.ncbi.nlm.nih.gov/articles/PMC190490)).
- **In vitro / cellular:** Neuronal cell lines (e.g., N18-RE-105, NT2N); **human bcl-2** expression protects against LACV-induced apoptosis; neuronal maturation increases susceptibility ([Pekosz et al. 1996](https://pmc.ncbi.nlm.nih.gov/articles/PMC190490); [*J Neuroinflammation* 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6433036)). Brain capillary endothelial cell cultures show **age-dependent** susceptibility/death ([PMC8173794](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8173794/)).
- **Organoids:** Human **cerebral organoids** used to model LACV-induced brain cell death and screen protective strategies ([NIH news release](https://www.nih.gov/news-events/news-releases/cerebral-organoid-model-provides-clues-about-how-prevent-virus-induced-brain-cell-death)).
- **Reverse genetics:** Recombinant LACV systems (rLACV, rLACVΔNSs) enable dissection of NSs IFN antagonism ([St Andrews portal](https://research-portal.st-andrews.ac.uk/en/publications/la-crosse-bunyavirus-nonstructural-protein-nss-serves-to-suppress/)).
- **Applications:** Neuroinvasion, age-dependent susceptibility, IFN antagonism, apoptosis mechanisms (SARM1/caspase-3), antiviral testing (ribavirin, molnupiravir).
- **Model databases (MGI, etc.):** No disease-specific MGI allele line retrieved; mouse strain is standard C57BL/6.

---

## Evidence Summary & Key Citations

| Claim | Source | Evidence type |
|---|---|---|
| Leading cause of pediatric neuroinvasive arboviral disease; LACV 55% of pediatric cases 2003–2012 | [Gaensbauer et al., *Pediatrics* 2014, PMID 25113294](https://pubmed.ncbi.nlm.nih.gov/25113294/) | Human surveillance |
| 1,281 cases 2003–2019, 60% aged 0–9, 92% neuroinvasive | [Vahey et al. 2021, PMC8592351 (PMID 34280142)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592351) | Human surveillance |
| 127-child cohort; mean age 7.8 y; 13% aseptic meningitis; 21% hyponatremia; 12% deficits at discharge | [McJunkin et al., *NEJM* 2001, PMID 11248155](https://www.qxmd.com/r/11248155) | Human clinical cohort |
| ~1% fatal, 6–15% sequelae; EEG PLEDs; serology/PRNT diagnosis | [CDC clinical signs & diagnosis](https://www.cdc.gov/la-crosse-encephalitis/hcp/clinical-signs/) | Guideline/surveillance |
| NSs degrades RNA Pol II RPB1, suppresses type-I IFN | [St Andrews portal](https://research-portal.st-andrews.ac.uk/en/publications/la-crosse-bunyavirus-nonstructural-protein-nss-serves-to-suppress/); [PMC7081911](https://pmc.ncbi.nlm.nih.gov/articles/PMC7081911) | In vitro/molecular |
| Neuronal apoptosis; bcl-2 protective | [Pekosz et al., *J Virol* 1996, PMC190490](https://pmc.ncbi.nlm.nih.gov/articles/PMC190490) | In vitro + mouse |
| Age-dependent mouse susceptibility; adaptive immunity required | [*J Neuroinflammation* 2017](https://jneuroinflammation.biomedcentral.com/articles/10.1186/s12974-017-0836-3); [EID 25(4)](https://wwwnc.cdc.gov/eid/article/25/4/18-1016) | Mouse model |
| Gc fusion peptide → neuroinvasion not neurovirulence | [PMC12458954](https://pmc.ncbi.nlm.nih.gov/articles/PMC12458954) | Experimental virology |
| Genome/vector/reassortment biology | [PMC6784171](https://pmc.ncbi.nlm.nih.gov/articles/PMC6784171) | Review |
| Ribavirin IV in severe cases; Phase I PK/safety | [*Pediatrics* 1997](https://scilit.com/publications/61ec03f2ed55298bb2d9d91a0fd4b965); PIDJ 2011;30(10):860-5 | Human clinical (partial) |
| Molnupiravir preclinical efficacy | [PMID 39348391](https://pubmed.ncbi.nlm.nih.gov/39348391/); [NIAID](https://www.niaid.nih.gov/news-events/lacv-molnupiravir) | Animal/in vitro |

**Gaps / not retrieved (stated rather than filled from memory):** human susceptibility GWAS/loci; formal QoL instrument data; current-year case counts and exact sex ratio; the full primary abstract of the 2011 ribavirin Phase I trial and of the 2025 MRI cohort; dedicated LACE omics datasets (GEO/PRIDE/metabolomics); an OMIA veterinary entry. These are marked "not available" in their sections.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 11 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 35 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 13 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 8 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001945` (1 mention) - the report calls it "Very common, acute onset"; HP calls it **Fever**
- `HP:0002315` (1 mention) - the report calls it "Common prodrome"; HP calls it **Headache**
- `HP:0002013` (1 mention) - the report calls it "Common prodrome"; HP calls it **Vomiting**
- `HP:0001250` (1 mention) - the report calls it "~⅓ of hospitalized; nearly **50%** in some pediatric series"; HP calls it **Seizure**
- `HP:0011446` (1 mention) - the report calls it "Frequent in encephalitis"; HP calls it **Abnormality of mental function**
- `HP:0033858` (1 mention) - the report calls it "meningitis"; HP calls it **Organized thrombi within interlobular vein lumen**
- `HP:0012310` (1 mention) - the report calls it "Typical; glucose normal"; HP calls it **Abnormal monocyte count**
- `HP:0002922` (1 mention) - the report calls it "~⅓ of cases"; HP calls it **Increased CSF protein concentration**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0039563` (2 mentions) - the report calls it "suppression of host RNA Pol II"; GO calls it **symbiont-mediated suppression of host JAK-STAT cascade via inhibition of STAT1 activity**, and lists "suppression by virus of host STAT1 activity" among its other names
- `GO:0006915` (2 mentions) - the report calls it "Apoptosis", "Cellular processes:** **Apoptosis", "apoptotic process"; GO calls it **apoptotic process**, and lists "activation of apoptosis" among its other names
- `CL:0002139` (2 mentions) - the report calls it "brain microvascular endothelial cells"; CL calls it **endothelial cell of vascular tree**, and lists "vascular endothelial cell" among its other names
- `UBERON:0001016` (1 mention) - the report calls it "Body system:** Nervous system"; UBERON calls it **nervous system**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0006915` - called "Apoptosis", "Cellular processes:** **Apoptosis", "apoptotic process"
