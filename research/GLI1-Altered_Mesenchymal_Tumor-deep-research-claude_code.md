---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-30T00:18:46.132568'
end_time: '2026-12-30T00:35:52.321920'
duration_seconds: 1026.19
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: GLI1-Altered Mesenchymal Tumor
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: not recorded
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
  web_search_requests: 7
  num_turns: 97
  total_cost_usd: 6.281397499999997
  session_id: 3f50a6f2-738f-4a28-9c65-8714c7b699d7
  stop_reason: end_turn
  tool_calls: 96
  retrieval_calls: 96
  assistant_text_blocks: 2
citation_count: 38
reference_validation:
  total_references: 50
  verified: 49
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.02
  relevance_assessed: 49
  on_topic: 41
  unresolved_references:
  - DOI:10.14670/HH-25-123
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 66
  verified: 41
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 35
  labels_matching: 34
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0100063
    reported_labels:
    - EBI OLS4
    ontology_label: Pericytoma with t(7;12)
  not_configured: 24
  not_configured_terms:
  - EXT_ID:38934567
  - EXT_ID:43239652
  - DOID:0080896
  - UMLS:C5907818
  - EXT_ID:42439222
  - EXT_ID:40813503
  - EXT_ID:38275873
  - MGI:95727
  - RGD:621673
  - EXT_ID:43162033
  - EXT_ID:42538637
  - EXT_ID:37992966
  - EXT_ID:29309307
  - EXT_ID:15111311
  - EXT_ID:27101025
  - EXT_ID:36395474
  - EXT_ID:36693363
  - EXT_ID:37940743
  - EXT_ID:31934916
  - EXT_ID:40674752
  - EXT_ID:37345250
  - EXT_ID:31931637
  - EXT_ID:32132020
  - EXT_ID:34779913
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** GLI1-Altered Mesenchymal Tumor
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **GLI1-Altered Mesenchymal Tumor** covering all of the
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

I'll research this entity now, starting with broad searches across primary literature and ontology resources.

**Interpretation note:** No MONDO ID or causal gene was supplied in the template. I researched the entity **GLI1-altered mesenchymal tumor** — the molecularly defined soft-tissue/visceral neoplasm driven by **somatic alterations of *GLI1*** (GLI family zinc finger 1; `HGNC:4317 (GLI1)`; 12q13.3; NCBI Gene 2735; Ensembl ENSG00000111087; UniProt P08151; OMIM 165220) — not a germline Mendelian disorder. The closest MONDO term I could retrieve is `MONDO:0100063 (Pericytoma with t(7;12))`, which cross-references `NCIT:C202896 (GLI1-Altered Soft Tissue Tumor)`; no MONDO term bearing the name "GLI1-altered mesenchymal tumor" exists in the current MONDO release I queried.

---

# GLI1-Altered Mesenchymal Tumor: Comprehensive Research Report

---

## 1. Disease Information

### Overview

GLI1-altered mesenchymal tumor is a recently delineated, molecularly defined group of mesenchymal neoplasms of **uncertain differentiation**, unified by oncogenic activation of the transcription factor *GLI1* — either by **gene fusion** (most commonly *ACTB::GLI1*, *MALAT1::GLI1*, *PTCH1::GLI1*) or by **gene amplification** at 12q13.3, typically co-amplified with *CDK4* and *MDM2*. Saoud et al. define it directly: *"GLI1-altered mesenchymal tumor is a recently described distinct pathologic entity with an established risk of malignancy, being defined molecularly by either GLI1 gene fusions or amplifications"* ([Saoud et al., Am J Surg Pathol 2024;48(10):1302-1317, PMID 38934567](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38934567); DOI 10.1097/PAS.0000000000002272).

The entity was assembled historically out of several separately named lesions:

| Historical entity | Defining alteration | Key reference |
|---|---|---|
| Pericytoma with t(7;12) | *ACTB-GLI1* | Dahlén et al. 2004, PMID 15111311 |
| Plexiform fibromyxoma (subset) | *MALAT1-GLI1* | Spans et al. 2016, PMID 27101025 |
| Gastroblastoma | *MALAT1-GLI1* | Graham et al. 2017, PMID 28731043 |
| "Malignant epithelioid neoplasm with GLI1 rearrangement" | *ACTB/MALAT1/PTCH1-GLI1* | Antonescu et al. 2018, PMID 29309307 |
| GLI1-amplified soft tissue neoplasm | 12q13.3 amplicon | Agaram et al. 2019, PMID 31189998 |
| "Distinctive nested glomoid neoplasm" | *GLI1* fusion/amplification | Papke et al. 2023, PMID 36395474 |

DNA methylation profiling now supports treating these as one epigenetic family: *"Unsupervised hierarchical clustering of DNA methylomes demonstrated that 28 (of 30) GLI1-altered tumors and 2 cases of plexiform fibromyxoma lacking molecular confirmation formed a distinct cluster, irrespective of anatomic site, morphology, or immunoprofile"* ([Homsi et al., Am J Surg Pathol 2026, PMID 43239652](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:43239652); DOI 10.1097/PAS.0000000000002659).

### Key identifiers

| Resource | Identifier | Notes |
|---|---|---|
| MONDO | `MONDO:0100063 (Pericytoma with t(7;12))` | Definition cites PMID 15111311; xrefs DOID:0080896, NCIT:C202896, UMLS:C5907818, MedGen 1854549. Retrieved from EBI OLS4. |
| NCIt | `NCIT:C202896 (GLI1-Altered Soft Tissue Tumor)` | *"A rare mesenchymal neoplasm of uncertain histogenesis that arises from soft tissue and viscera… characterized by nests and sheets of neoplastic epithelioid cells… and GLI1 gene rearrangement."* |
| NCIt (site-specific) | `NCIT:C202897 (Head and Neck GLI1-Altered Soft Tissue Tumor)`; `NCIT:C202898 (Tongue GLI1-Altered Soft Tissue Tumor)` | Retrieved from OLS4 |
| UMLS/MedGen | C5907818 (pericytoma with t(7;12)); C5908848; C5908849 | Retrieved from OLS4 |
| OMIM | **No tumor-entity MIM.** Gene MIM 165220 (*GLI1*) | Retrieved via genenames.org REST |
| Orphanet | Not retrieved — I could not identify an ORPHA code for this entity in this session |
| ICD-O / ICD-10 / ICD-11 | **No assigned code.** Zhong et al. state the WHO 5th-edition head-and-neck volume *"does not provide clear indications regarding biological behavior, nor is there an associated ICD coding"* ([Zhong et al., Front Oncol 2025;15:1484206, PMID 39995845](https://pmc.ncbi.nlm.nih.gov/articles/PMC11847683/)) |
| MeSH | No dedicated descriptor retrieved; indexed under *GLI1* / soft tissue neoplasm terms |
| HGNC (causal gene) | `HGNC:4317 (GLI1)` |

### WHO classification status

- **WHO Classification of Head and Neck Tumours, 5th ed. (2022/2023):** included as an emerging entity under "tumours of uncertain differentiation." Jo & Demicco describe *"an emerging group of GLI1-altered mesenchymal tumors, including tumors having GLI1 rearrangement (~2/3 of cases; most commonly ACTB-GLI1) and GLI1 amplification (~1/3)"* with ~40% of reported cases arising in the head and neck ([Jo VY, Demicco EG, Head Neck Pathol 2022;16(1):87–100, PMID 35312984](https://pmc.ncbi.nlm.nih.gov/articles/PMC9018918/)).
- **WHO Classification of Digestive System Tumours, 6th ed. (released 2026):** gastroblastoma has been subsumed into this group — *"the most recent 6th edition of WHO Classification of Digestive System Tumours has subsumed gastroblastoma"* (PMID 43239652). The 6th-edition digestive volume release in 2026 is confirmed by Wu et al. (PMID 43119363).
- **WHO soft tissue volume:** formal recognition is pending/upcoming — see the review title *"GLI1-Altered neoplasms: … with formal recognition in the upcoming WHO Classification of soft tissue tumors"* ([Rivas-Hernández et al., Histol Histopathol 2026, PMID 42439222](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42439222); DOI 10.14670/HH-25-123).

### Synonyms / alternative names

GLI1-altered soft tissue tumour; GLI1-altered mesenchymal neoplasm; **GLI1-altered mesenchymal tumor with malignant potential** (proposed by Kerr et al., PMID 37992966); GLI1-rearranged epithelioid mesenchymal neoplasm; **GLI1-rearranged enteric tumor** (gastrointestinal subset; PMID 39851545); **distinctive nested glomoid neoplasm** (indolent subset; PMID 36395474); pericytoma with t(7;12); malignant epithelioid neoplasm with GLI1 rearrangement; gastroblastoma and plexiform fibromyxoma (now shown to fall within the epigenetic spectrum).

### Nature of the evidence base

All information is **aggregated disease-level evidence derived from pathology-consultation case series and case reports**, not from EHR cohorts or population registries. The largest single series is 38 cases with a pooled survival analysis of 83 (PMID 38934567); the largest literature aggregation I retrieved is 90 published cases (PMID 39995845). There is **no registry, no SEER code, and no population-based dataset** for this entity.

---

## 2. Etiology

### Disease causal factors

The **sole established cause is a somatic genomic alteration that deregulates *GLI1* expression**, placing the cell under constitutive GLI1-driven transcription independent of upstream Hedgehog ligand/receptor control. Two mechanisms are recognized:

1. **GLI1 gene fusion** — the 5′ regulatory/promoter region of a highly or ubiquitously expressed partner gene replaces the 5′ end of *GLI1*. Dahlén et al. state the inferred mechanism explicitly: *"The DNA-binding zinc finger domains of GLI were retained in the fusion transcripts and it is likely that the replacement of the promoter region of GLI with that of the ubiquitously expressed ACTB gene leads to deregulation of GLI expression and its downstream target genes"* (PMID 15111311).
2. **GLI1 amplification** at 12q13.3 — *"GLI1 amplification, often associated with co-amplifications of CDK4 and MDM2 genes, may represent an alternative genetic mechanism of GLI1 oncogenic activation akin to GLI1 fusions"* (Agaram et al., Mod Pathol 2019, PMID 31189998).

A third, upstream route has been reported once: an **inactivating *PTCH1* mutation** producing a tumor that clustered with the GLI1-altered group by RNA expression and methylation — *"Another case had an inactivating PTCH1 mutation… confirming that they form one entity, including neoplasms with PTCH1 mutations"* ([Hiemcke-Jiwa et al., Virchows Arch 2025, PMID 40813503](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40813503); DOI 10.1007/s00428-025-04211-5). The same series reported a *PTBP1::GLI2* fusion and *GLI2* amplification, extending the family to GLI2.

### Risk factors

- **Genetic (somatic, causal):** *GLI1* fusion or amplification; see §4.
- **Genetic (germline/susceptibility):** **None identified.** I found no reported germline predisposition syndrome, no familial clustering, and no GWAS susceptibility loci for this tumor. No case in any series I retrieved was attributed to a cancer predisposition syndrome.
- **Environmental / lifestyle / occupational:** **No identified risk factors.** No series retrieved (PMIDs 15111311, 29309307, 31189998, 31934916, 36395474, 37992966, 38934567, 42538637) reports tobacco, alcohol, radiation, chemical, or occupational associations.
- **Age/sex:** see §9. Sex ratios vary by molecular subtype and anatomic subset and no consistent predisposition is established.
- **Infectious agents:** none implicated.

### Protective factors

**None known.** No protective genetic variants, dietary, or lifestyle factors have been reported for this entity; gnomAD-type allele-frequency reasoning does not apply because the driver alterations are somatic.

### Gene–environment interactions

**No data.** I retrieved no CTD, PheGenI, or GxE evidence specific to GLI1-altered mesenchymal tumors.

---

## 3. Phenotypes

This is a localized solid tumor; "phenotypes" are the clinical manifestations of a mass and of metastasis, not a constitutional syndrome. There are **no HPO-annotated disease–phenotype associations** for this entity (it is not an OMIM/Orphanet Mendelian disease).

### Presenting manifestations

| Manifestation | Type | Detail & evidence | Suggested term |
|---|---|---|---|
| Slowly enlarging painless soft tissue / mucosal mass | Clinical sign | The dominant presentation across all series; tongue mass is the single most common presentation in head and neck disease (Xu et al. 2020, PMID 31934916; Janjic et al. 2025) | `HP:0031459 (Soft tissue neoplasm)`; `HP:0100648 (Neoplasm of the tongue)` |
| Very long symptom duration before diagnosis | Characteristic | Kerr et al.: *"Several patients had tumors of longstanding duration (>10 years)"* (PMID 37992966). Janjic et al. describe a 39-year-old man with a lingual mass *"present since age 12"* | — |
| Speech impairment, tongue biting | Clinical sign | Janjic et al. 2025 case: *"mild speech impairment and occasional tongue biting, but no pain or weight loss"* ([J Otorhinolaryngol Hear Balanc Med 2025;6(1):2](https://www.mdpi.com/2504-463X/6/1/2); DOI 10.3390/ohbm6010002) | — |
| Proptosis, eye pain, ocular motility restriction | Clinical sign | Orbital GLI1-amplified tumor in a 54-year-old woman (Godse et al., Orbit 2024;43(5), PMID 37345250) | — |
| Large abdominal/pelvic mass | Clinical sign | Ovarian tumors 12–20 cm (Bakkar et al., Int J Gynecol Pathol 2025, PMID 40674752); a 16.5 cm ovarian mass in an 11-year-old (PMID 30085941) | — |
| Incidental pleural/pulmonary nodule | Clinical sign | 2.4 × 2.1 cm right upper lobe pleural nodule found on staging imaging (PMID 41035732); pleural-based paraspinal mass with rib scalloping (PMID 41888999) | — |
| Cutaneous/subcutaneous nodule | Physical manifestation | Scalp (3), gluteal (2), inguinal (1), supraclavicular (1), index finger (1) among 8 superficial cases (Del Papa et al., Histopathology 2026, PMID 42538637) | — |
| Distant metastasis (lung most common) | Clinical course | *"47% (9/19 cases) with distant metastasis developed lung metastases"* (Zhong et al. 2025, PMID 39995845) | `HP:0100242 (Sarcoma)`; `HP:0030448 (Soft tissue sarcoma)` for the malignant end of the spectrum |

### Phenotype characteristics

- **Age of onset:** overwhelmingly **adult**, but the full reported range spans **congenital to 82 years**. Papke et al. report *"median age at presentation was 41.5 years (range: congenital to 74 y)"* (PMID 36395474); Liu et al. report median 31 y, range 1.3–75 y (PMID 34779913); Hiemcke-Jiwa et al. 15–82 y (PMID 40813503).
- **Severity:** **variable** — genuinely bimodal between indolent (nested glomoid phenotype, no metastases in Papke's 20-case series) and frankly malignant (16% disease-specific mortality in GLI1-amplified tumors, PMID 38934567).
- **Progression:** **slowly progressive**, often over years to decades; late recurrence is characteristic. Bakkar et al. describe recurrences *"at 7, 9, and 13 yrs"* after primary ovarian resection (PMID 40674752). Prall et al. report a jejunal *MALAT1-GLI1* tumor that *"recurred multiple times in liver, soft tissue, and lung over the course of 26 years, the longest reported follow-up for a GLI1 fusion-associated tumor"* (PMID 31931637).
- **Frequency among affected individuals:** a mass is universal (100%); metastasis 19–44% depending on cohort and molecular subtype (see §11).

### Quality of life

**No disease-specific QoL data exist.** I found no EQ-5D, SF-36, PROMIS, or any patient-reported-outcome study for this entity. Functional impact is inferable only from site: tongue resection affects speech and swallowing (Janjic et al. performed a median glossectomy); orbital disease affects vision (Godse et al. report post-operative recovery of visual acuity).

---

## 4. Genetic / Molecular Information

### Causal gene

**`HGNC:4317 (GLI1)`** — "GLI family zinc finger 1," 12q13.3, protein-coding, Ensembl ENSG00000111087, NCBI Gene 2735, UniProt P08151, OMIM 165220, previous symbol *GLI*, aliases *GLI*, *PAPA8*, *PPD1* (genenames.org REST; NCBI Gene esummary). The NCBI Gene summary reads: *"This gene encodes a member of the Kruppel family of zinc finger proteins. The encoded transcription factor is activated by the sonic hedgehog signal transduction cascade and regulates stem cell proliferation."*

A minority of cases are driven by the paralogue **GLI2** (fusion or amplification) or by upstream **PTCH1** inactivation (PMID 40813503).

### Pathogenic alterations — fusions

| Fusion partner | Partner locus / notes | Frequency | Evidence |
|---|---|---|---|
| ***ACTB*** | 7p22; t(7;12) | Most common. 66% (42/64) of fusion-positive published cases (PMID 39995845); 40% (6/15) in Saoud's rearranged cohort (PMID 38934567); 15/16 in Kerr's series (PMID 37992966) | PMIDs 15111311, 22575261, 26980027, 31567194, 32132020, 37992966 |
| ***MALAT1*** | 11q13; lncRNA; t(11;12)(q11;q13) | Second most common; 33% (5/15) in Saoud's cohort | PMIDs 27101025, 28731043, 31931637, 38934567 |
| ***PTCH1*** | 9q22 | Third; associated with higher metastatic risk in pooled review (3/6 recurred/metastasized, PMID 39995845) | PMIDs 29309307, 34655412, 40674752 |
| ***TUBA1A*** | 12q13 | Novel, 2025–2026; 3 cases | PMIDs 43162033, 42538637 |
| ***NCOR2*** | 12q24 | Novel, 2026; 4 cases plus one pleural case with *NCOR2* exon 7::*GLI1* exon 6 | PMIDs 43162033, 41035732 |
| ***MRTFA*** (MKL1) | — | 1/15 (7%) in Saoud cohort | PMID 38934567 |
| ***HNRNPA1*, *NEAT1*, *TXNIP*** | — | 1 each in Papke's series | PMID 36395474 |
| ***PAMR1*** | — | 1 high-grade uterine sarcoma | PMID 36222065 |
| *FOXO4*, *APOD*, *DERA*, *SYT*, *DDIT3*, *KDM2B* | — | Rare/single reports listed in the pooled review | PMIDs 34655412, 39995845 |
| ***PTBP1::GLI2*** | — | 1 case (GLI2, not GLI1) | PMID 40813503 |

**Fusion architecture.** Panagopoulos et al. characterized the transcript precisely: *"RT-PCR and Sanger sequencing detected an ACTB-GLI1 fragment in which exon 2 of ACTB was fused to exon 6 of GLI1… coded for a putative ACTB-GLI1 protein in which the first 41 amino acid (aa) of ACTB replaced the first 177 aa of GLI1"* (PMID 32132020). Breakpoints vary slightly between reports: *ACTB* exon 3 :: *GLI1* exon 6 (PMID 39851545) and *ACTB* exon 3 :: *GLI1* exon 5 (Janjic et al. 2025). All reported fusions retain the GLI1 zinc-finger DNA-binding region (PMID 15111311).

**Functional consequence — gain of function.** Spans et al. demonstrated functionally that *"the truncated GLI1 protein is overexpressed and retains its capacity to transcriptionally activate its target genes"* (in vitro evidence, PMID 27101025). Prall et al. reported a tumor that *"expressed a truncated constitutively active GLI1 protein and GLI1 targets that were detectable by immunohistochemistry"* (PMID 31931637). Graham et al. showed the gastroblastoma fusion *"is predicted to encode a protein that includes the zinc finger domains of GLI1 and results in overexpression of GLI1 protein and activation of the Sonic Hedgehog pathway"* (PMID 28731043).

### Pathogenic alterations — amplification

Agaram et al.: *"FISH showed GLI1 (12q13.3) gene amplification in all 10 cases, with co-amplification of CDK4 (12q14.1) in nine (90%) and MDM2 (12q15) in eight (80%) cases"* (PMID 31189998). Saoud et al. add *STAT6* (12q13.3) and *HMGA2* (12q14.3) as co-amplified genes, and define the discriminating amplicon architecture: *"GLI1-amplified mesenchymal tumors exhibit mostly a single amplicon at the 12q13-15 locus, compared with dedifferentiated liposarcoma, which showed a 2-peak amplification centered around CDK4 (12q14.1) and MDM2 (12q15)"* (PMID 38934567). *DDIT3* (12q13.3) break-apart FISH has been used as a **surrogate** for the 12q13.3 amplicon (Godse et al., PMID 37345250).

### Variant classification, population frequency, origin

- **ACMG/AMP classification does not apply** — these are **somatic structural/copy-number drivers**, not germline sequence variants. They are not classified in ClinVar as pathogenic/LP germline variants.
- **Allele frequency in population databases: not applicable** (somatic). No gnomAD/1000 Genomes frequency exists for a somatic fusion.
- **Somatic vs germline:** **all reported driver alterations are somatic.** No germline *GLI1* fusion or amplification has been reported in this entity.

### Co-occurring somatic mutations and mutational burden

*"Genomically, both groups had overall low mutation burdens, with rare TP53 mutations seen only in GLI1-amplified tumors"* (PMID 38934567); the PMC full text gives **TP53 mutations in ~20% of amplified tumors** and tumor mutational burden **<10 mut/Mb** in both groups. One outlier, a high-grade jejunal tumor, had *"a relatively high tumor mutation burden for a sarcoma"* (PMID 31931637). A gastric submucosal neoplasm with *CTNNB1* mutation showing GLI1 overexpression has also been reported (PMID 40248085).

### Modifier genes

**None established.** *CDK4*/*MDM2*/*STAT6*/*HMGA2* co-amplification is a passenger consequence of amplicon geometry rather than a proven disease modifier, though it correlates with the more aggressive amplified phenotype (PMID 38934567).

### Epigenetic information

GLI1-altered tumors carry a **shared, site-independent DNA methylation signature**. Homsi et al. (30 cases, including 3 gastroblastomas and 1 plexiform fibromyxoma) report the clustering quoted in §1, and the key caveat: *"While DNA methylation distinguishes GLI1-altered mesenchymal tumors from most of their mimics, this tool may be unhelpful if the differential includes dedifferentiated liposarcoma with GLI1 coamplification"* (PMID 43239652). Hiemcke-Jiwa et al. independently found that *"By RNA expression and DNA methylation profiling, the cases formed a cluster"* (PMID 40813503). No locus-specific methylation or histone-modification data for this entity were retrieved.

### Chromosomal abnormalities

- **t(7;12)(p21-22;q13-15)** — the original pericytoma translocation (Dahlén et al., PMID 15111311); refined as t(7;12)(p22;q13) with an unbalanced der(7)t(7;12) and der(12)t(1;12)(q12;q13) in one case (PMID 32132020). Also reported in bone (PMID 22575261) and as the sole abnormality in a pediatric gastric pericytoma (PMID 26980027).
- **t(11;12)(q11;q13)** — *MALAT1-GLI1* in plexiform fibromyxoma (PMID 27101025).
- **12q13-15 amplification** — single-amplicon pattern (PMID 38934567).
- **Recurrent whole-chromosome/arm gains** — Kerr et al.: *"We also identified recurrent cytogenetic gains (1q, 5, 7, 8, 12, 12q13.2-ter, 21, and X)"* (PMID 37992966).

---

## 5. Environmental Information

- **Environmental factors:** **none identified.** No toxin, radiation, pollution, or occupational exposure has been linked to GLI1-altered mesenchymal tumors in any retrieved source.
- **Lifestyle factors:** **none identified.** No smoking, diet, alcohol, or exercise association reported.
- **Infectious agents:** **not applicable.** No pathogen has been implicated.

One incidental observation: the pleural case of Bahajjaj et al. arose in a patient under treatment for primary colorectal adenocarcinoma (PMID 41035732), but this is reported as a coincidental synchronous finding, not a causal or therapy-related association.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **A somatic genomic event occurs in a mesenchymal progenitor cell** — either a balanced/unbalanced translocation juxtaposing a constitutively active promoter (*ACTB*, *MALAT1*, *PTCH1*, *TUBA1A*, *NCOR2*, *MRTFA*, others) upstream of 3′ *GLI1*, or focal high-level amplification of the 12q13.3 locus (PMIDs 15111311, 31189998). The cell of origin is **not established**; Agaimy et al. state plainly that *"their line of differentiation remains uncertain"* (PMID 43162033).
2. **This leads to loss of the GLI1 N-terminal regulatory module (fusion route).** The fusion replaces the first 177 amino acids of GLI1 (PMID 32132020). Mapping that boundary onto the UniProt P08151 feature table — SNAG domain aa 1–20, SUFU-interaction region aa 120–124 — **implies** that the fusion protein lacks both the SNAG domain and the N-terminal SUFU-binding site while retaining all five C2H2 zinc fingers (aa 235–387) and the C-terminal transactivation region. *This domain-level inference is mine from two retrieved sources, not a directly quoted experimental finding.*
3. **Loss of SUFU binding results in escape from cytoplasmic sequestration and from regulated degradation.** In the normal pathway, *"SUFU directly binds the GLI proteins in the absence of HH stimulation and thereby prevents their translocation to the nucleus"* ([Sabol et al., Int J Mol Sci 2018;19(9):2562, PMID 30158435](https://pmc.ncbi.nlm.nih.gov/articles/PMC6163343/)); Reactome encodes these steps as R-HSA-5610723 ("GLI proteins bind SUFU"), R-HSA-5635843 ("GLI translocates to the nucleus"), and R-HSA-5635855 ("Phosphorylated GLI proteins bind SPOP:CUL3:RBX1"). Sabol et al. note that *"amino acid changes in one or both degrons stabilize GLI1 protein and rapidly accelerates tumor formation."*
4. **In parallel (amplification route), gene dosage alone raises GLI1 output.** *"GLI1-amplified tumors had a significantly higher GLI1 mRNA expression compared with GLI1-rearranged tumors"* (PMID 38934567) — human tumor evidence.
5. **Both routes result in ligand-independent, SMO-independent constitutive GLI1 transcriptional activity.** This is the key branch point for therapy: the lesion sits **downstream** of PTCH1 and SMO, so ligand/receptor-level control is bypassed. Spans et al. demonstrated the truncated protein *"retains its capacity to transcriptionally activate its target genes"* (in vitro, PMID 27101025).
6. **Constitutive GLI1 leads to transactivation of Hedgehog target genes** via binding of the 5′-GACCACCCA-3′ consensus (UniProt P08151; Reactome R-HSA-5635851 "GLI proteins bind promoters of Hh responsive genes to promote transcription"). Target programs catalogued by Sabol et al. include *"proliferation and differentiation (Cyclin D1/2, Cyclin E, E2F1, N-MYC, FOXM1, PDGFRα), cell survival (BCL2), self-renewal (SOX2, NANOG, BMI1), angiogenesis (VEGF, CYR61, ANG1/2), epithelial–mesenchymal transition (EMT) (SNAIL1, ZEB1, ZEB2, TWIST2, MMP9)."*
7. **GLI1 also drives its own and PTCH1's transcription** — a positive autoregulatory loop (Reactome R-HSA-5635846) plus the normally restraining PTCH1 negative-feedback loop (R-HSA-5635848) which is now futile because the lesion is downstream. Antonescu et al. invoke exactly this: *"tumors with GLI1 oncogenic activation, and subsequent PTCH1 overexpression"* (PMID 29309307).
8. **Target-gene output results in autonomous mesenchymal cell proliferation and a florid angiogenic response.** The histologic signature of the tumor — nests of uniform cells wrapped in a *"rich capillary network"* (PMID 38934567) / *"delicate, arborizing vascular network"* (PMID 31934916) — is the morphologic read-out of GLI1-driven angiogenic transcription (VEGF, ANG1/2, CYR61). *The link between the angiogenic target genes and this specific histology is a mechanistic inference, not a demonstrated experiment in this tumor type.*
9. **Proliferation produces a slowly expanding multinodular mass**, clinically a painless lump that may persist >10 years before diagnosis (PMID 37992966).
10. **Branch A — indolent course:** tumors with low mitotic rate, no necrosis, small size, and typically a fusion driver remain localized; the nested glomoid subset showed *"no distant metastases or died of disease as yet"* at median 6.4 years (PMID 36395474).
11. **Branch B — malignant progression:** EMT/invasion programs plus acquired secondary events (TP53 mutation in ~20% of amplified tumors; CDK4/MDM2 co-amplification abrogating RB and p53 control) lead to vascular invasion — *"Tumor protrusion into vascular spaces was common"* (PMID 31934916) — hematogenous dissemination, and **lung-predominant metastasis** (47% of metastatic cases; PMID 39995845). *The causal attribution of branch B to TP53/CDK4/MDM2 is inferred from co-occurrence, not from functional experiments in this tumor.*
12. **Branch C — amplified subtype biology:** co-amplification of CDK4 (cyclin-dependent kinase) and MDM2 (p53 E3 ligase) **results in** simultaneous loss of two tumor-suppressor brakes alongside maximal GLI1 dosage, which **leads to** the significantly worse survival documented in the pooled analysis (PMID 38934567).

### Molecular pathways

- **Hedgehog/GLI (SHH) signaling** — `GO:0007224 (smoothened signaling pathway)`; `GO:0008589 (regulation of smoothened signaling pathway)`. Reactome: R-HSA-5610723, R-HSA-5635841 (GLI proteins are phosphorylated), R-HSA-5635842 (ULK3 phosphorylates GLI), R-HSA-5635843, R-HSA-5635846, R-HSA-5635848, R-HSA-5635851, R-HSA-5635855. Graham et al. confirmed pathway activation experimentally: *"Pathway analysis revealed activation of the Sonic hedgehog pathway in gastroblastoma and gene expression profiling showed that gastroblastomas grouped together and were most similar to Sonic hedgehog-type medulloblastomas"* (PMID 28731043).
- **Transcriptional activation** — `GO:0045944 (positive regulation of transcription by RNA polymerase II)`; `GO:0045893 (positive regulation of DNA-templated transcription)`; `GO:0001228 (DNA-binding transcription activator activity, RNA polymerase II-specific)`; `GO:0043565 (sequence-specific DNA binding)`; `GO:0003677 (DNA binding)`.
- **Wnt crosstalk** — `GO:0090090 (negative regulation of canonical Wnt signaling pathway)` is a curated GLI1 annotation (UniProt P08151); one reported gastric tumor combined *CTNNB1* mutation with GLI1 overexpression (PMID 40248085).
- **Non-canonical GLI1 inputs** (from general GLI biology, not demonstrated in this tumor): RAS, PI3K/AKT, EGFR–MEK/ERK, TNFα/mTOR–S6K1 (Ser84 phosphorylation), PKC, and NF-κB routes all converge on GLI1 (PMID 30158435).

### Cellular processes

Cell-cycle entry and proliferation (cyclin D/E, E2F1), apoptosis evasion (BCL2), stem/progenitor self-renewal (SOX2, NANOG, BMI1), angiogenesis (VEGF, ANG1/2), and EMT (SNAIL1, ZEB1/2, TWIST2, MMP9) — all catalogued as GLI target programs by Sabol et al. (PMID 30158435).

### Protein dysfunction

**Gain of function via N-terminal truncation plus overexpression.** GLI1 (UniProt P08151, 1106 aa) is described as *"a key effector of the smoothened signaling pathway"* that *"acts exclusively as a transcriptional activator"* — unlike GLI2/GLI3, *"GLI1… lacks the amino-terminal repressor domain and acts as a pathway activator"* (PMID 30158435). Retained in all fusions: C2H2 zinc fingers 1–5 (aa 235–260, 268–295, 301–325, 331–356, 362–387) and DNA-contact regions (283–291, 345–350, 375–381). No misfolding or aggregation mechanism is involved.

### Metabolic changes, immune involvement, tissue damage, biochemical abnormalities

- **Metabolic:** no metabolomic or metabolic-pathway data retrieved for this entity.
- **Immune:** no autoimmune or immunodeficiency mechanism. Younes & Mejbel note only a therapeutic possibility: *"Immunotherapy has emerged as a potential treatment alternative, particularly in cases where tumors express significant levels of PD-1/PD-L1 immune checkpoint proteins"* (PMID 39851545).
- **Tissue damage:** by mass effect, local infiltration (*"an infiltrative multinodular growth pattern"*, PMID 34779913), vascular invasion, and metastatic replacement — not oxidative stress, ischemia, or fibrosis.
- **Biochemical:** no enzyme deficiency, receptor, or ion-channel defect. The defect is transcriptional.

### Molecular profiling

- **Transcriptomics:** targeted and whole-transcriptome RNA sequencing is the primary discovery modality (PMIDs 28731043, 29309307, 31189998, 37992966). GLI1 mRNA is higher in amplified than rearranged tumors (PMID 38934567); the cases cluster together at RNA level (PMID 40813503).
- **Epigenomics:** shared methylation class (PMID 43239652) — the strongest current evidence for entity unity.
- **Proteomics / metabolomics / lipidomics:** **no published data** for this entity.
- **Single-cell, spatial transcriptomics, multi-omics integration, CRISPR/RNAi functional screens:** **no published data specific to GLI1-altered mesenchymal tumors** were retrieved. This is a genuine gap.

### Cell types and subcellular compartments

- Cell types: tumor cells are epithelioid/ovoid/short-spindled with a frequent **perivascular** disposition; Dahlén et al. described *"a perivascular proliferation of monomorphic short spindle cells that stained positively for smooth muscle actin and laminin and that showed pericytic features by electron microscopy"* — `CL:0000669 (pericyte)` as the historically proposed (but not confirmed) lineage. Papke et al. found *"perivascular proliferation of tumor cells… in 16 tumors (89%)"* (PMID 36395474).
- Subcellular: `GO:0005634 (nucleus)`, `GO:0005737 (cytoplasm)`, `GO:0005829 (cytosol)`, `GO:1990788 (GLI-SUFU complex)`; UniProt also lists cell projection/cilium. Immunohistochemically, the staining compartment differs by mechanism — *"GLI1-amplified tumors exhibited a moderate/strong predominantly nuclear staining, compared to a moderate, patchy, and predominantly cytoplasmic GLI1 positivity in GLI1-fusion tumors"* (Machado et al., Virchows Arch 2024, PMID 37940743).

---

## 7. Anatomical Structures Affected

### Organ level

**Primary sites — essentially any soft tissue or viscus.** Reported distributions:

| Series | Distribution |
|---|---|
| Zhong 2025 pooled (n=90) | Head and neck 33% (30/90); limbs (esp. thigh); stomach; intestine; ovary; uterus; lung; kidney; bone; pleura (first case) |
| Saoud 2024 amplified (n=23) | Lower extremity 9, head/neck 6, upper extremity 4; **acral 35%** |
| Saoud 2024 rearranged (n=15) | GI tract 5, thigh 4, paravertebral soft tissue 2 |
| Homsi 2026 (n=30) | Extremity 12, visceral 7, head and neck 6, deep central 3, trunk 1, **CNS 1** |
| Xu 2020 head/neck (n=11) | Tongue 8 of 11 |
| Janjic 2025 head/neck review (n=32) | Tongue 23 (72%), neck 3, submandibular gland, floor of mouth, soft palate, palatine tonsil, oropharynx |
| Kerr 2024 (n=16) | Soft tissue 9; epidural 1, vertebra 1, tongue 1, hard palate 1, liver 1 |
| Del Papa 2026 superficial (n=8) | Scalp 3, gluteal 2, inguinal 1, supraclavicular 1, index finger 1 |

UBERON terms for the recurring sites: `UBERON:0001723 (tongue)`, `UBERON:0000945 (stomach)`, `UBERON:0000992 (ovary)`, `UBERON:0000977 (pleura)` / `UBERON:0003390 (mesothelium of pleural cavity)`, `UBERON:0002048 (lung)` (metastatic site), `UBERON:0002384 (connective tissue)`.

**Secondary (metastatic) involvement:** lung (dominant), lymph nodes, bone, liver, brain, intestine, soft tissue (PMID 39995845). Antonescu et al.: *"3 patients in this series developed metastatic disease to either lymph nodes or lung"* (PMID 29309307). Kerr et al.: *"Half demonstrated distant metastases (lungs, bone, or soft tissue)"* (PMID 37992966).

**Body systems:** musculoskeletal/soft tissue (predominant), digestive, respiratory/pleural, female reproductive, integumentary, nervous system/CNS (rare), skeletal.

### Tissue and cell level

Connective/soft tissue of any depth — deep soft tissue, subcutis, submucosa, dermis. Papke et al.: *"10 tumors (62%) arose in deep soft tissue and 6 (38%) arose primarily in the subcutis."* Cell of origin unresolved; candidate `CL:0000669 (pericyte)` by ultrastructure in the original pericytoma cases (PMID 15111311) but contradicted immunophenotypically by Antonescu et al.: *"Although the tumors showed some resemblance to pericytic/glomus tumors or myoepithelial tumors, the immunoprofile was not supportive of either lineage"* (PMID 29309307).

### Subcellular level

`GO:0005634 (nucleus)` (site of pathogenic GLI1 transcription factor action), `GO:0005737 (cytoplasm)`, `GO:1990788 (GLI-SUFU complex)` (the regulatory complex lost in fusion-driven disease).

### Localization and lateralization

Solitary and **unilateral/unifocal** in essentially all reported cases; multifocality reflects metastasis rather than multicentric origin. Ovarian cases were *"unilateral FIGO stage I tumors"* (PMID 40674752).

---

## 8. Temporal Development

### Onset

- **Age:** predominantly **adult-onset**; median 40–42 years overall (PMID 39995845: median 40; PMID 38934567: 42 y rearranged, 52 y amplified). Range **congenital to 82 years** (PMIDs 36395474, 40813503).
- **Pattern:** **insidious and chronic.** Masses are frequently present for years before diagnosis — *"Several patients had tumors of longstanding duration (>10 years)"* (PMID 37992966); one lingual tumor had been present for 27 years before resection (Janjic et al. 2025).

### Progression

- **Staging:** **no entity-specific staging system exists.** No AJCC category or WHO grade is assigned. Risk is assessed by histologic surrogates (below). Gynecologic cases have been staged by FIGO (PMID 40674752).
- **Rate:** **slow and variable.** Median progression-free survival in the pooled analysis: **25 months (GLI1-amplified) vs 77 months (GLI1-rearranged)** (PMID 38934567).
- **Course:** localized and stable for years, then — in a substantial minority — late locoregional recurrence and/or distant metastasis. Bakkar et al.: recurrences at 7, 9, and 13 years (PMID 40674752); Kerr et al. 2019 reported two bone tumors that *"developed metastases years after diagnosis"* (PMID 31567194).
- **Duration:** chronic; disease can be managed over decades — Prall et al.'s 26-year course (PMID 31931637); Younes & Mejbel note survival *"from 3 to 26 years"* for enteric tumors (PMID 39851545).

### Patterns

- **Remission:** **treatment-induced only** (complete surgical excision). No spontaneous regression reported.
- **Critical periods:** the operative window — complete resection with negative margins is the only intervention shown to produce durable disease-free status (PMIDs 43162033, 41888999, 39995845). Given late recurrences at 7–13 years, the surveillance "critical period" extends at least a decade.

---

## 9. Inheritance and Population

### Epidemiology

**No incidence or prevalence estimate exists.** This entity has no SEER code, no registry, and no population-based study. The only quantitative anchor is cumulative case counts in the literature:

- *"only 90 cases documented in the English literature to date"* (Zhong et al. 2025, PMID 39995845)
- 83 cases in the pooled survival analysis (Saoud et al. 2024, PMID 38934567)
- 32 head-and-neck cases (Janjic et al. 2025)

Rivas-Hernández et al. and Zhong et al. both characterize it as a **rare** category. Any prevalence figure I might quote would be fabricated; none is retrievable.

### For genetic etiology

- **Inheritance pattern:** **not heritable.** The driver alterations are somatic; there is no Mendelian transmission, no AD/AR/X-linked/mitochondrial pattern.
- **Penetrance, expressivity, anticipation, germline mosaicism, founder effects, consanguinity, carrier frequency:** **all not applicable** — no germline basis has been described, so none of these concepts has data or meaning for this entity.

### Population demographics

| Parameter | Finding | Source |
|---|---|---|
| Median age (overall) | 40 years | PMID 39995845 |
| Median age, GLI1-rearranged | 42 years | PMID 38934567 |
| Median age, GLI1-amplified | 52 years | PMID 38934567 |
| Sex, overall | *"No significant gender predisposition"* | PMID 39995845 |
| Sex, GLI1-rearranged | 67% male | PMID 38934567 |
| Sex, GLI1-amplified | 57% female | PMID 38934567 |
| Sex, head and neck | M:F 2.7:1 (Xu); 25M:7F (Janjic review) | PMIDs 31934916; Janjic 2025 |
| Sex, superficial/cutaneous | 7 men : 1 woman | PMID 42538637 |
| Sex, nested glomoid subset | 11 F : 9 M | PMID 36395474 |
| Sex, enteric subset | *"almost equal sex distribution"* | PMID 39851545 |

- **Ethnicity:** **no ethnic predilection reported.** Cases come from North American, European (German, Czech, Belgian, Swiss), East Asian (Chinese, Japanese, Taiwanese), South Asian (Pakistani), Turkish, Singaporean, and Australian series, suggesting worldwide occurrence without a known geographic concentration.
- **Geographic distribution of variants:** none reported; fusion-partner distribution appears consistent across continents.
- **Age distribution:** broad unimodal adult peak in the 3rd–6th decades with a pediatric tail (youngest cases 1.3 years, PMID 34779913; congenital, PMID 36395474; 9 years, PMID 26980027; 11 years, PMID 30085941).

---

## 10. Diagnostics

### Clinical tests

- **Laboratory tests / circulating biomarkers:** **none.** There is no blood, urine, or serum biomarker for this tumor. Diagnosis is entirely tissue-based.
- **Imaging:** nonspecific. CT shows *"a heterogeneously enhancing right pleural-based lesion"* with *"scalloping of the right sixth rib"*; MRI shows a *"multilobulated, pleural-based paraspinal mass"* (Lizwan et al., Thorac Cancer 2026;17(7):e70271, PMID 41888999). In the tongue, MRI demonstrated *"multiple internal serpiginous structures demonstrating flow-voids"* with early arterial enhancement and partial venous washout — mimicking an arteriovenous malformation (Janjic et al. 2025). Imaging cannot establish the diagnosis.
- **Functional tests / electrophysiology:** not applicable.
- **Biopsy and histopathology — the diagnostic foundation.** Characteristic features (PMIDs 31934916, 36395474, 37992966, 38934567, 39995845): multinodular/plexiform growth; nests, cords, trabeculae, and sheets of **monomorphic ovoid-to-epithelioid cells** with clear or eosinophilic cytoplasm, fine chromatin, small nucleoli; nests invested by a **delicate arborizing capillary network**; thick fibrous septa separating lobules; variable myxoid stroma; frequent protrusion of tumor into endothelial-lined vascular spaces; mitoses usually low (0–8/2 mm²) but up to ≥15/10 HPF in a minority; necrosis uncommon.

### Immunohistochemistry

**No lineage-specific marker exists**; the profile is a pattern, not a signature. Jo & Demicco: *"The immunophenotype is inconsistent and non-specific; S-100 is most likely to be positive (60%) and there is variable staining for SMA, CD99, EMA, and keratin"* (PMID 35312984).

| Marker | GLI1-amplified | GLI1-rearranged | Source |
|---|---|---|---|
| **CD56** | 100% | 100% | PMID 38934567 (PMC text); 5/5 in PMID 37992966 |
| **CD10** | 86% | 75% | PMID 38934567 |
| **S100** | 31% | 23% (but 7/13 in Kerr; "all except 2" in Antonescu) | PMIDs 38934567, 37992966, 29309307 |
| **SMA** | 31% | 31% | PMID 38934567 |
| **MDM2 / CDK4** | 93–100% positive | negative | PMID 38934567 |
| **STAT6** | 50% | 0% | PMID 38934567 |
| **p16** | strong in all amplified | none of fused | PMID 37940743 |
| **SOX10/GFAP** | — | 7/7 and 4/4 in the *TUBA1A*/*NCOR2* subset | PMID 43162033 |
| **SF-1** | — | 6/6 in ovarian PTCH1::GLI1 tumors | PMID 40674752 |
| Typically negative | AE1/AE3 (mostly), synaptophysin, chromogranin, CD34, desmin, calretinin, WT-1, TTF1, β-catenin, INSM1 | | PMIDs 36395474, 39995845 |

**GLI1 immunohistochemistry is the key screening adjunct.** Parrack et al. (23 GLI1-altered tumors vs 249 mimics): sensitivity **91.3%**, specificity **98.0%**; *"19 of 22 showed nuclear and cytoplasmic staining, while 3 showed nuclear staining only"*; conclusion: GLI1 IHC *"may be a useful diagnostic adjunct for mesenchymal neoplasms with GLI1 alterations"* (PMID 36693363). Machado et al. independently report **92% sensitivity / 90.8% specificity**, with the important caveat that mimics stain too — GLI1 reactivity occurred in intimal sarcoma (3/3) and WDLPS/DDLPS (22/25) — and that **GLI1 + p16 together give 100% sensitivity and 93% specificity for GLI1-amplified tumors** (PMID 37940743).

### Genetic / molecular testing (required for diagnosis)

Rivas-Hernández et al. emphasize that *"molecular confirmation through sequencing or fluorescence hybridization is required for diagnosis"* (PMID 42439222).

| Modality | Utility |
|---|---|
| **Targeted RNA sequencing / fusion panels** | **First-line**; detects the fusion and names the partner (PMIDs 29309307, 31189998, 37992966, 38738521). Critically, panels designed for fusions **miss amplification** — Kerr et al.: *"The assays used did not capture cases defined by GLI1 amplification"* (PMID 37992966) |
| **GLI1 break-apart FISH** | Detects rearrangement; also reveals amplification signal patterns (PMIDs 27101025, 28731043, 31189998) |
| **GLI1 / CDK4 / MDM2 amplification FISH** | Identifies the amplified subtype; *DDIT3* break-apart FISH has been used as a 12q13.3 surrogate (PMID 37345250) |
| **Targeted exome / DNA NGS** | Confirms co-amplification and detects *TP53*, *PTCH1*, *CTNNB1* events (PMIDs 31189998, 38934567, 40813503) |
| **DNA methylation profiling** | Classifies ambiguous cases into the shared GLI1 methylation class; **cannot** separate from DDLPS with GLI1 co-amplification (PMID 43239652) |
| **RT-PCR / Sanger** | Confirms a known fusion breakpoint (PMIDs 26980027, 32132020) |
| WGS / WES / CMA / karyotype | Not standard of care; karyotype historically defined t(7;12) (PMIDs 15111311, 22575261, 32132020) |
| **mtDNA testing, repeat-expansion testing, newborn/carrier screening** | **Not applicable** |

### Omics-based diagnostics

RNA-seq and methylation profiling as above. **Liquid biopsy: no published data** for this entity.

### Clinical criteria and differential diagnosis

There are **no formal consensus diagnostic criteria**; diagnosis = compatible morphology + supportive IHC (CD56±S100±CD10) + demonstrated *GLI1* alteration.

**Differential diagnosis** (PMIDs 36693363, 38275873, 39851545, 39995845, 41888999):

| Mimic | Distinguishing feature |
|---|---|
| **Dedifferentiated liposarcoma** | Also *MDM2/CDK4* ± *GLI1* co-amplified; distinguished by **two-peak amplicon** (CDK4 and MDM2) vs single 12q13-15 peak, well-differentiated liposarcoma component; **methylation profiling fails here** (PMIDs 38934567, 43239652) |
| **Glomus tumor** | Diffuse SMA/caldesmon; *NOTCH* fusions |
| **Well-differentiated neuroendocrine tumor** | Diffuse synaptophysin/chromogranin/INSM1 — note CD56 and SSTR2A can be positive in GLI1 tumors (PMID 39720383) |
| **Synovial sarcoma** | *SS18* rearrangement; diffuse keratin in spindle component (PMID 41888999) |
| **Mesothelioma** | Calretinin, WT-1, D2-40 positive |
| **Myoepithelial tumor** | *EWSR1* rearrangement; keratin/EMA/SOX10 pattern |
| **Ewing sarcoma / round cell sarcomas** | *EWSR1-FLI1*; CD99 diffuse membranous |
| **Ectomesenchymal chondromyxoid tumor** | GFAP/S100; *RREB1-MKL2* |
| **Intimal sarcoma** | GLI1 IHC positive but *MDM2* amplified (PMID 37940743) |
| **Pseudoendocrine sarcoma** | Overlapping epithelioid nested morphology (PMID 39851545) |
| **Sex cord-stromal tumors / low-grade endometrioid stromal sarcoma** (ovarian cases) | These were the **initial incorrect diagnoses** in all 3 ovarian cases (PMID 40674752) |
| **Arteriovenous malformation** (on imaging) | Flow-voids mimic (Janjic 2025) |

### Screening

**No screening program exists and none is indicated** — the disease is sporadic, somatic, and extremely rare. Newborn screening, carrier screening, and cascade testing are **not applicable**.

---

## 11. Outcome / Prognosis

### Survival and mortality

The single best dataset is the pooled analysis of 83 cases (Saoud et al., PMID 38934567):

| Outcome | GLI1-amplified | GLI1-rearranged |
|---|---|---|
| Died of disease | **16%** | **1.7%** |
| Metastasis | 44% | 34% |
| Median progression-free survival | **25 months** | **77 months** |
| Overall survival difference | **p = 0.0035** (significantly worse for amplified) | |

*"Survival pooled analysis of current and published cases (n=83) showed a worse overall survival in GLI1-amplified patients, with 16% succumbing to disease compared with 1.7% in the GLI1-rearranged group. Despite comparable progression rates, GLI1-amplified tumors had a shorter median progression-free survival compared with GLI1-rearranged tumors (25 mo vs. 77 mo)"* (PMID 38934567).

Other cohorts:

- Zhong et al. literature review (n=64 with follow-up): recurrence/metastasis **42%** (27/64); local recurrence 20%; distant metastasis 30%; **disease-specific mortality 3%** (2/64, both uterine) (PMID 39995845).
- Jo & Demicco (WHO 5th ed. summary): *"a significant risk of metastasis (~20%)"* (PMID 35312984).
- Kerr et al.: of 8 patients with follow-up, *"half were disease free. Half demonstrated distant metastases"* (PMID 37992966).
- Papke et al. (nested glomoid subset, n=10 with follow-up, median 6.4 y): 3 local recurrences, *"None developed distant metastases or died of disease as yet"* (PMID 36395474).
- Younes & Mejbel (enteric subset): *"Approximately 38% of patients experienced locoregional recurrence or distant metastasis"*; survival 3–26 years (PMID 39851545).
- Hiemcke-Jiwa et al.: the three GLI-amplified patients *"died within 3-27 months"* while the three fusion/PTCH1 patients remained disease-free at 25–31 months (PMID 40813503).

**No 5-year or 10-year survival rate has been formally calculated**, and no life-expectancy or population mortality-rate figure exists.

### Morbidity and function

No GBD, ICF, or disability data exist. Morbidity is site-dependent (glossectomy → speech/swallowing; orbital surgery → vision; thoracotomy/VATS; oophorectomy). **No quality-of-life instrument has been applied to this population.**

### Complications

Local recurrence; distant metastasis (lung 47% of metastatic cases, plus lymph node, bone, liver, brain, intestine, soft tissue — PMID 39995845); perioperative morbidity; organ-specific compression (proptosis, airway/speech, bowel).

### Recovery potential

Complete excision with negative margins is compatible with long-term disease-free survival — most reported patients are disease-free at last follow-up (PMIDs 36395474, 41888999, 42538637, 43162033). However, cure cannot be declared early: late recurrence at 7–13 years is documented (PMID 40674752), and even cytologically bland tumors metastasize — Kerr et al. warn that *"Given the possibility for metastasis and disease progression, even in cytologically bland, nested tumors, close clinical surveillance, akin to that for sarcoma management, may be indicated"* (PMID 37992966).

### Prognostic factors

**Molecular:**
- **GLI1 amplification > GLI1 rearrangement** for adverse outcome (PMID 38934567); independently supported by PMID 40813503.
- *PTCH1::GLI1* fusion flagged as higher risk — 3/6 cases recurred or metastasized (PMID 39995845).
- *TP53* mutation occurs only in the amplified group (PMID 38934567).

**Histologic (validated on univariate analysis):** *"Univariate analysis showed that traditional histologic predictors of malignancy (mitotic count ≥4/10 high-power fields, presence of necrosis, and tumor size ≥5 cm) are associated with worse prognosis among GLI1-altered mesenchymal tumors"* (PMID 38934567). Concordant figures from the literature review: among 12 cases with >5 mitoses/10 HPF, 83% (10/12) recurred or metastasized; among 15 with necrosis, 67% (10/15) did (PMID 39995845). Younes & Mejbel use a ≥6 cm threshold for enteric tumors (PMID 39851545).

**Anatomic:** extra-lingual / non-head-and-neck location is associated with more aggressive behavior (PMIDs 39995845; Janjic 2025).

**Prognostic biomarkers:** none beyond the molecular/histologic features above; no validated protein or circulating biomarker.

---

## 12. Treatment

### Overall strategy

**Complete surgical resection is the only established treatment.** `NCIT:C158758 (Resection)`. Zhong et al.: *"Most GLI1-altered mesenchymal tumors demonstrate an indolent clinical course following complete surgical resection"* (PMID 39995845). Agaimy et al.: *"Local excision was the treatment in all cases"* with favorable follow-up (PMID 43162033). Younes & Mejbel: *"Surgical resection followed by surveillance CT of the abdomen and pelvis remains the primary standard of care"* (PMID 39851545).

There are **no treatment guidelines, no NCCN pathway, and no prospective trial** for this entity.

### Surgical and interventional

- Wide local excision with negative margins; site-specific approaches include median glossectomy (Janjic 2025), combined transorbital/endoscopic endonasal resection (Godse et al., PMID 37345250), and VATS wedge resection for pleural disease (PMIDs 41035732, 41888999).
- Repeat surgery for recurrence is documented and compatible with long-term survival (PMID 40674752).

### Radiotherapy

`NCIT:C15313 (Radiation Therapy)` — used adjuvantly in selected cases; Godse et al. report *"adjuvant radiation therapy (60 Gy in 30 fractions)"* for an orbital GLI1-amplified tumor, with no recurrence at 6 months (PMID 37345250). Two of the 32 head-and-neck cases received adjuvant radiotherapy/chemotherapy (Janjic 2025). **No efficacy data.**

### Pharmacotherapy / chemotherapy

Conventional sarcoma chemotherapy has been used in metastatic disease with **generally poor documented response**. In Janjic et al.'s head-and-neck review, *"two cases attempted chemotherapy initially (ineffective) before surgical resection."* Bakkar et al. report one ovarian patient who received chemotherapy and radiotherapy and remained alive without disease at 13.6 years, and another who received *"chemotherapy, immunotherapy, and tyrosine kinase inhibitor-targeted therapy"* and was alive with disease at 7.9 years (PMID 40674752). **No response rates, regimens-by-protocol, or comparative data exist.**

**Pharmacogenomics:** no PharmGKB/CPIC guidance applies to this entity.

### Targeted therapy — the central mechanistic problem

Because GLI1 is activated **downstream of SMO**, SMO antagonists are mechanistically predicted to fail:

- Lizwan et al. state it directly: *"Currently, no clinical trial specifically targets the ACTB-GLI1 fusion protein"* and standard hedgehog inhibitors *"remain unlikely to suppress GLI1-driven transcription"* (PMID 41888999).
- Younes & Mejbel: *"The GLI1 protein may develop resistance to SMO inhibitors, potentially limiting their therapeutic efficacy"* (PMID 39851545).
- The contrasting early optimism came from Antonescu et al., who proposed that *"tumors with GLI1 oncogenic activation, and subsequent PTCH1 overexpression, might be sensitive to sonic hedgehog pathway inhibitors"* (PMID 29309307) — an untested hypothesis.

Approved SMO inhibitors (upstream agents, **no evidence in this tumor**): vismodegib `CHEBI:66903 (vismodegib)`, sonidegib `CHEBI:90863 (sonidegib)`.

**GLI-directed (rather than SMO-directed) agents** are the mechanistically rational class, but all evidence is preclinical and from other tumor models (reviewed by Sabol et al., PMID 30158435):
- **GANT61** — *"impairs GLI1-DNA binding"*, causes apoptosis, G1/S arrest, and double-strand breaks.
- **Arsenic trioxide** `CHEBI:759843 (arsenic trioxide)` / `CHEBI:30621 (diarsenic trioxide)` — proposed to act by direct binding, blocking ciliary transport, or *"replacing the zinc ion in the GLI zinc finger proteins, rendering them inactive."*
- **Glabrescione B** — *"inhibition of GLI1/DNA binding."*

**None of these has been tested in GLI1-altered mesenchymal tumors.**

**CDK4/MDM2-directed therapy** is a rational option specifically for the GLI1-**amplified** subtype, given co-amplification: Lavernia et al. argue *"the discovery of coamplifications of MDM2 with CDK4 and GLI1 offers new therapeutic targets in neoplasms with MDM2/CDK4 amplification"* ([Cancers 2024;16(2):432, PMID 38275873](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38275873)). **No clinical data in this entity.**

**Antiangiogenic TKI:** a single reported PTCH1-GLI1 ovarian tumor had prolonged disease stability on **pazopanib**, interpreted as a nonspecific antiangiogenic effect rather than pathway inhibition.

**Immunotherapy:** proposed only speculatively where PD-1/PD-L1 is expressed (PMID 39851545).

### Advanced therapeutics

**Gene therapy, cell therapy (CAR-T), and RNA-based therapies: none reported, none in development** for this entity.

### Experimental treatments / clinical trials

I queried ClinicalTrials.gov (v2 API, 25 GLI1-related studies retrieved) and found **no trial enrolling GLI1-altered mesenchymal tumors or sarcomas**. All retrieved GLI1-related interventional trials target basal cell carcinoma, medulloblastoma, glioblastoma, pancreatic, prostate, esophageal cancers, or AML with SMO inhibitors (vismodegib, sonidegib/LDE225, glasdegib/PF-04449913, TAK-441, BMS-833923, LY2940680) or itraconazole. The practical recommendation in the literature is referral to centers with early-phase basket trials or molecular tumor boards.

### Supportive care and rehabilitation

Site-specific: speech and swallowing therapy after glossectomy, ophthalmologic rehabilitation after orbital surgery, standard oncologic supportive care. **No entity-specific protocols.**

### Surveillance

Janjic et al. recommend *"(1) minimum 2-year imaging follow-up, then 3-year clinical follow-up; (2) consideration of extended monitoring for tumors with features suggesting malignancy (location outside tongue, necrosis, 'pericytoma with t(7;12)' histology)."* Kerr et al. recommend surveillance *"akin to that for sarcoma management"* (PMID 37992966). Given documented 13- and 26-year recurrences, long-term follow-up is warranted.

---

## 13. Prevention

**No prevention is possible or indicated for this entity.** Because the driver is a sporadic somatic genomic event with no identified environmental, infectious, lifestyle, or heritable contributor, every prevention category below is empty of evidence:

- **Primary prevention:** none. No modifiable risk factor is known.
- **Secondary prevention (screening):** no population screening; the disease is too rare and has no precursor lesion or biomarker. Early detection is opportunistic (a persistent soft-tissue mass should be biopsied).
- **Tertiary prevention:** the only effective measure — **complete margin-negative resection** plus structured long-term surveillance to detect recurrence/metastasis early. Histologic risk stratification (mitoses ≥4/10 HPF, necrosis, size ≥5 cm; PMID 38934567) and molecular subtype (amplified vs rearranged) should drive surveillance intensity.
- **Immunization:** not applicable.
- **Genetic screening / counseling / prenatal testing / PGD:** **not applicable** — alterations are somatic, so there is no reproductive risk to convey and no cascade testing indication. Genetic counseling is not required for an affected patient's relatives on current evidence.
- **Behavioral interventions, public health, environmental interventions, prophylaxis:** no applicable evidence.

---

## 14. Other Species / Natural Disease

### Taxonomy and orthologous genes

Retrieved from the Alliance of Genome Resources ortholog service for `HGNC:4317 (GLI1)`:

| Species | NCBI Taxon | Gene | Database ID |
|---|---|---|---|
| `NCBITaxon:10090 (Mus musculus)` | 10090 | *Gli1* | MGI:95727 |
| `NCBITaxon:10116 (Rattus norvegicus)` | 10116 | *Gli1* | RGD:621673 |
| `NCBITaxon:7955 (Danio rerio)` | 7955 | *gli1* | ZFIN:ZDB-GENE-030321-1 |
| `NCBITaxon:8355 (Xenopus laevis)` | 8355 | *gli1.L*, *gli1.S* | Xenbase XB-GENE-17336681, XB-GENE-864895 |
| `NCBITaxon:8364 (Xenopus tropicalis)` | 8364 | *gli1* | Xenbase XB-GENE-482644 |
| `NCBITaxon:7227 (Drosophila melanogaster)` | 7227 | *ci* (cubitus interruptus) | FB:FBgn0004859 |
| `NCBITaxon:6239 (Caenorhabditis elegans)` | 6239 | *tra-1* | WB:WBGene00006604 |

Orthology confidence is highest for mouse and rat; the invertebrate orthologs (*ci*, *tra-1*) are deep-ancestry zinc-finger relatives.

### Natural disease in other species

**None.** A targeted search of **OMIA** (Online Mendelian Inheritance in Animals) for *GLI1* returned **"No phene records found"** across all species. I found no report of a naturally occurring GLI1-altered mesenchymal tumor in companion animals, livestock, or wildlife, and therefore no veterinary relevance and no VBO breed associations.

### Comparative biology

The Hedgehog–GLI axis is **deeply evolutionarily conserved** — from *Drosophila* Cubitus interruptus through vertebrate GLI1/2/3 — which is why fly and zebrafish genetics established the pathway logic that explains this human tumor. However, **comparative pathology data for the tumor itself do not exist**: the fusion mechanism (promoter swap onto a vertebrate-specific *GLI1* 3′ region) has no described animal counterpart.

### Transmission

**Not applicable** — no zoonotic potential, no cross-species susceptibility; this is a non-transmissible somatic neoplasm.

---

## 15. Model Organisms

**This is the single largest evidence gap for this entity.** I found **no published cell line, organoid, xenograft, PDX, or genetically engineered animal model of GLI1-altered mesenchymal tumor**. Targeted Europe PMC searching for GLI1 fusion + cell line/xenograft/patient-derived/mesenchymal returned only review articles, not model descriptions.

### What does exist

**In vitro functional evidence (human cells, transfection-based):**
- Spans et al. demonstrated in transfected cells that *"the truncated GLI1 protein is overexpressed and retains its capacity to transcriptionally activate its target genes"* (PMID 27101025) — the closest thing to a functional model of the fusion oncoprotein.
- Nakashima et al. showed in dental pulp cells that *"Gli1 induces a nearly 50-fold increase in activity of a luciferase reporter containing Gli DNA binding sites"* (PMID 12385751) — a GLI1 transactivation readout usable for inhibitor screening.

**Germline Gli1 mouse models (developmental, not tumor models):**
- *Gli1^zfd* null mice: *"mice homozygous for a Gli1(zfd) mutation… are viable and appear normal"*, and *"Gli1 and Gli2, but not Gli1 and Gli3, have extensive overlapping functions that are likely downstream of SHH signaling"* ([Park HL, Bai C, Platt KA, et al., Development 2000;127(8):1593–1605, PMID 10725236](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Mouse%20Gli1%20mutants%20are%20viable%22); DOI 10.1242/dev.127.8.1593). Gli1/Gli2 double mutants show spinal cord, lung, and limb defects.
- This is important negative information for modeling: **loss of Gli1 is dispensable in mice**, so a knockout is irrelevant here — the human disease is a **gain-of-function**, requiring a knock-in fusion allele or conditional overexpression model, which **has not been built**.

### Model resources that would be the starting points

- **MGI:95727** (*Gli1*, mouse) — Mouse Genome Informatics; alleles and phenotype annotations.
- **RGD:621673** (*Gli1*, rat); **ZFIN:ZDB-GENE-030321-1** (*gli1*, zebrafish, where *gli1/detour* mutants are classical Hh-pathway tools); **FB:FBgn0004859** (*ci*, Drosophila).
- IMPC/KOMP/IMSR for existing *Gli1* alleles; Cellosaurus for any future GLI1-fusion line.

### What a model would need to recapitulate, and current limitations

| Required feature | Status |
|---|---|
| Expression of a truncated GLI1 (loss of aa 1–177) under a strong constitutive promoter in a mesenchymal progenitor | **Not built** |
| Multinodular nested epithelioid morphology with capillary network | Not recapitulated anywhere |
| 12q13-15 single-amplicon co-amplification (GLI1+CDK4+MDM2) | Not modeled; would require synteny-aware engineering |
| Lung-tropic metastasis and the amplified-vs-rearranged outcome split | Not modeled |
| Test bed for GLI-directed drugs (GANT61, arsenic trioxide, glabrescione B) | **Absent** — this is the practical reason no therapeutic development has occurred |

**Research applications currently possible without a model:** ex vivo tumor methylation and RNA profiling of banked cases; reporter-based GLI1 transactivation assays for candidate inhibitors; and comparative epigenomic classification (PMIDs 40813503, 43239652).

---

## Summary of evidence quality and key gaps

**Strong (multiple independent human cohorts):** the molecular definition (GLI1 fusion/amplification); the histologic phenotype; GLI1 IHC performance characteristics; the amplified-versus-rearranged prognostic split; the shared methylation class; surgery as the mainstay.

**Moderate (single series or pooled retrospective review):** exact metastasis rates; histologic risk thresholds; site distribution; fusion-partner frequency hierarchy.

**Absent or very weak — flagged explicitly:**
- No incidence/prevalence estimate; no registry.
- No ICD-O/ICD-11 code; no MONDO term under the current name.
- No HPO-annotated phenotype set; no QoL data.
- No prospective trial, no approved targeted therapy, no response-rate data.
- No proteomic, metabolomic, lipidomic, single-cell, spatial, or CRISPR-screen data.
- **No animal, xenograft, organoid, or cell-line model of the disease.**
- No naturally occurring animal counterpart (OMIA: no GLI1 records).
- Cell of origin remains undefined — *"their line of differentiation remains uncertain"* (PMID 43162033).

---

## Sources

- [Saoud C, et al. Am J Surg Pathol 2024;48(10):1302-1317. PMID 38934567](https://pmc.ncbi.nlm.nih.gov/articles/PMC12150273/)
- [Homsi H, et al. Am J Surg Pathol 2026. PMID 43239652](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:43239652)
- [Agaimy A, et al. Am J Surg Pathol 2026. PMID 43162033](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:43162033)
- [Del Papa J, et al. Histopathology 2026. PMID 42538637](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42538637)
- [Rivas-Hernández R, et al. Histol Histopathol 2026. PMID 42439222](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42439222)
- [Kerr DA, et al. Mod Pathol 2024;37(2):100386. PMID 37992966](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37992966)
- [Antonescu CR, et al. Am J Surg Pathol 2018;42(4):553-560. PMID 29309307](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:29309307)
- [Agaram NP, et al. Mod Pathol 2019. PMID 31189998](https://www.nature.com/articles/s41379-019-0293-x)
- [Dahlén A, et al. Am J Pathol 2004. PMID 15111311](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:15111311)
- [Spans L, et al. J Pathol 2016. PMID 27101025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:27101025)
- [Graham RP, et al. Mod Pathol 2017. PMID 28731043](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=gastroblastoma%20AND%20GLI1%20AND%20fusion&resultType=core&format=json)
- [Papke DJ, et al. Am J Surg Pathol 2023. PMID 36395474](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:36395474)
- [Parrack PH, et al. Am J Surg Pathol 2023. PMID 36693363](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:36693363)
- [Machado I, et al. Virchows Arch 2024. PMID 37940743](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37940743)
- [Xu B, et al. Am J Surg Pathol 2020. PMID 31934916](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31934916)
- [Hiemcke-Jiwa LS, et al. Virchows Arch 2025. PMID 40813503](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40813503)
- [Zhong Y, et al. Front Oncol 2025;15:1484206. PMID 39995845](https://pmc.ncbi.nlm.nih.gov/articles/PMC11847683/)
- [Jo VY, Demicco EG. Head Neck Pathol 2022;16(1):87-100. PMID 35312984](https://pmc.ncbi.nlm.nih.gov/articles/PMC9018918/)
- [Younes AI, Mejbel HA. Cells 2025;14(2):118. PMID 39851545](https://www.mdpi.com/2073-4409/14/2/118)
- [Lizwan M, et al. Thorac Cancer 2026;17(7):e70271. PMID 41888999](https://pmc.ncbi.nlm.nih.gov/articles/PMC13070735/)
- [Bahajjaj SIBZA, et al. J Surg Case Rep 2025. PMID 41035732](https://pmc.ncbi.nlm.nih.gov/articles/PMC12481683/)
- [Janjic O, et al. J Otorhinolaryngol Hear Balanc Med 2025;6(1):2](https://www.mdpi.com/2504-463X/6/1/2)
- [Bakkar R, et al. Int J Gynecol Pathol 2025. PMID 40674752](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40674752)
- [Godse NR, et al. Orbit 2024;43(5). PMID 37345250](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37345250)
- [Lavernia J, et al. Cancers 2024;16(2):432. PMID 38275873](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38275873)
- [Prall OWJ, et al. Int J Surg Pathol 2020. PMID 31931637](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31931637)
- [Panagopoulos I, et al. Anticancer Res 2020;40(3):1239-1245. PMID 32132020](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32132020)
- [Liu J, et al. Virchows Arch 2022. PMID 34779913](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:34779913)
- [Sabol M, et al. Int J Mol Sci 2018;19(9):2562. PMID 30158435](https://pmc.ncbi.nlm.nih.gov/articles/PMC6163343/)
- [Park HL, et al. Development 2000;127(8):1593-1605. PMID 10725236](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Mouse%20Gli1%20mutants%20are%20viable%22)
- [UniProt P08151 (GLI1_HUMAN)](https://rest.uniprot.org/uniprotkb/P08151.json)
- [HGNC:4317 GLI1 (genenames.org)](https://rest.genenames.org/fetch/symbol/GLI1)
- [MONDO:0100063 (EBI OLS4)](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0100063)
- [Reactome ContentService — GLI pathway reactions](https://reactome.org/ContentService/search/query?query=GLI%20proteins%20bind%20promoters&species=Homo%20sapiens)
- [Alliance of Genome Resources — GLI1 orthologs](https://www.alliancegenome.org/api/gene/HGNC:4317/orthologs)
- [OMIA advanced search, GLI1 — no phene records](https://www.omia.org/results/?search_type=advanced&gene_symbol=GLI1)
- [ClinicalTrials.gov API v2 — GLI1 query](https://clinicaltrials.gov/api/v2/studies?query.term=GLI1)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 50 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 49 |
| On topic | 41 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.14670/HH-25-123` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 66 |
| Resolved | 41 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 24 |
| Terms whose name was checked | 35 |
| Terms named correctly | 34 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0100063` (3 mentions) - the report calls it "EBI OLS4"; MONDO calls it **Pericytoma with t(7;12)**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:38934567` (2 mentions)
- `EXT_ID:43239652` (3 mentions)
- `DOID:0080896` (1 mention)
- `UMLS:C5907818` (1 mention)
- `EXT_ID:42439222` (3 mentions)
- `EXT_ID:40813503` (3 mentions)
- `EXT_ID:38275873` (3 mentions)
- `MGI:95727` (2 mentions), reported as "Gli1"
- `RGD:621673` (2 mentions), reported as "Gli1"
- `EXT_ID:43162033` (2 mentions)
- `EXT_ID:42538637` (2 mentions)
- `EXT_ID:37992966` (2 mentions)
- `EXT_ID:29309307` (2 mentions)
- `EXT_ID:15111311` (2 mentions)
- `EXT_ID:27101025` (2 mentions)
- `EXT_ID:36395474` (2 mentions)
- `EXT_ID:36693363` (2 mentions)
- `EXT_ID:37940743` (2 mentions)
- `EXT_ID:31934916` (2 mentions)
- `EXT_ID:40674752` (2 mentions)
- `EXT_ID:37345250` (2 mentions)
- `EXT_ID:31931637` (2 mentions)
- `EXT_ID:32132020` (2 mentions)
- `EXT_ID:34779913` (2 mentions)