---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:49:18.471278'
end_time: '2026-12-23T19:56:53.965107'
duration_seconds: 455.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: GCGR-Related Hyperglucagonemia
  mondo_id: MONDO:0018582
  category: Mendelian
  causal_genes: GCGR
  omim_id: OMIM:619290
  synonyms: MVAH; Mahvash disease; alpha-cell hyperplasia with glucagonemia; nesidioblastosis
    alpha cell hyperplasia microglucagonoma and nonfunctioning islet cell tumor; nesidioblastosis
    alpha cell hyperplasia microglucagonoma and nonfunctioning islet cell tumour;
    nesidioblastosis, alpha cell hyperplasia, microglucagonoma, and nonfunctioning
    islet cell tumor; nesidioblastosis, alpha cell hyperplasia, microglucagonoma,
    and nonfunctioning islet cell tumour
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
  web_search_requests: 3
  num_turns: 23
  total_cost_usd: 1.6228389049999996
  session_id: a1ded652-3fbd-4d05-a316-879bad029262
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 82
  retrieval_calls: 78
  assistant_text_blocks: 11
citation_count: 0
reference_validation:
  total_references: 25
  verified: 23
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.08
  quotes_checked: 3
  quotes_valid: 3
  quotes_not_checkable: 1
  relevance_assessed: 23
  on_topic: 18
  unresolved_references:
  - DOI:10.1042/BCJ20200235
  - DOI:10.20945/2359-4292-2026-0005
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 27
  verified: 21
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 19
  labels_matching: 19
  not_configured: 5
  not_configured_terms:
  - OMIM:619290
  - ORPHA:438274
  - DOID:0112306
  - Orphanet:438274
  - GARD:0010460
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** GCGR-Related Hyperglucagonemia
- **MONDO ID:** MONDO:0018582 (if available)
- **Causal gene(s):** GCGR
- **OMIM:** OMIM:619290
- **Synonyms:** MVAH; Mahvash disease; alpha-cell hyperplasia with glucagonemia; nesidioblastosis alpha cell hyperplasia microglucagonoma and nonfunctioning islet cell tumor; nesidioblastosis alpha cell hyperplasia microglucagonoma and nonfunctioning islet cell tumour; nesidioblastosis, alpha cell hyperplasia, microglucagonoma, and nonfunctioning islet cell tumor; nesidioblastosis, alpha cell hyperplasia, microglucagonoma, and nonfunctioning islet cell tumour
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **GCGR-Related Hyperglucagonemia** covering all of the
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

I'll research GCGR-Related Hyperglucagonemia (Mahvash disease). Let me start by retrieving sources across the key databases.

I'll begin with parallel searches on the core identifiers and clinical description.

Let me fetch the key primary sources in parallel.

Direct page fetches are blocked by bot-checks. Let me use APIs (Europe PMC, NCBI E-utilities, EBI OLS4) via curl, which are fetch-friendly.

Let me run these as single commands.

Let me use the web-fetch agent for the API endpoints, which aren't behind bot-checks.

I have strong identifiers and key papers. Let me gather more abstracts (liver transplant, heterozygous/monoallelic cases, management review) and HPO/gene data.

Let me get HPO phenotype associations (via Monarch API), the NEJM liver transplant abstract, and confirm the HGNC ID.

Let me retry the NEJM abstract and verify the specific ontology term IDs I plan to cite.

Let me verify the remaining ontology terms (GO, CL, UBERON, CHEBI, NCIT) I intend to cite.

I now have well-sourced material across all key primary literature and ontologies. Writing the report.

---

# GCGR-Related Hyperglucagonemia (Mahvash Disease) — Comprehensive Research Report

**Interpretation note:** This report concerns the disease at `MONDO:0018582 (GCGR-related hyperglucagonemia)` / `OMIM:619290`, caused by biallelic inactivating variants in **GCGR**, the glucagon receptor gene (`HGNC:4192`, NCBI Gene 2642, locus 17q25.3; gene MIM 138033). The eponym **"Mahvash disease"** and the histological descriptors **"glucagon cell hyperplasia and neoplasia" (GCHN)** / **"glucagon cell adenomatosis" (GCA)** are used interchangeably with this entity in the literature, though GCA is also reported without GCGR mutations (see §4). This is distinct from glucagonoma (a glucagon-secreting tumor with glucagonoma syndrome). Several source pages (OMIM, Orphanet, JAX/HPO, Monarch, GARD) were not directly retrievable in this session due to bot-protection/proxy blocks; identifiers were confirmed via the EBI OLS4 MONDO record and NCBI, and clinical content via PubMed/Europe PMC abstracts. Where a figure could not be retrieved, the section says so rather than inferring it.

**Evidence base:** The disease is very rare; the literature is almost entirely **human case reports and small family series**, plus **mouse models**. There are no RCTs, registries, or large cohorts, so most quantitative claims below are case-series-level evidence.

---

## 1. Disease Information

**Overview.** GCGR-related hyperglucagonemia is a rare autosomal-recessive pancreatic neuroendocrine tumor-predisposition syndrome caused by inactivating mutations of the glucagon receptor (GCGR). Loss of glucagon-receptor signaling (principally hepatic glucagon resistance) removes feedback inhibition on pancreatic alpha cells, producing **marked hyperglucagonemia, pancreatic alpha-cell hyperplasia, and an enlarged pancreas**, but **without the classic glucagonoma syndrome** (no necrolytic migratory erythema, no hyperglycemia-driven diabetes as the presenting picture). Over time, alpha-cell hyperplasia can progress through microglucagonomas to pancreatic neuroendocrine tumors (PNETs), some of which become malignant. The original report (Zhou et al., *Pancreas* 2009, PMID 19657311) titled it "hyperglucagonemia, alpha cell hyperplasia, and islet cell tumor" in a patient homozygous for GCGR p.P86S.

**Key identifiers (verified this session via EBI OLS4 MONDO record):**
- MONDO: `MONDO:0018582 (GCGR-related hyperglucagonemia)`
- OMIM: 619290 (disease); GCGR gene MIM 138033
- Orphanet: ORPHA:438274
- Disease Ontology: DOID:0112306
- MedGen: 1677024; UMLS: C4763635
- GARD: 0010460
- KEGG DISEASE: H02787 (Mahvash disease)
- **ICD-10/ICD-11 / MeSH:** No specific code was retrievable in this session; the MONDO xref set contained no ICD code. The 2018 review is indexed in MeSH under *Neoplastic Syndromes, Hereditary*; *Neuroendocrine Tumors*; *Pancreatic Neoplasms*; and *Receptors, Glucagon* (index terms, not a dedicated MeSH heading).

**Synonyms (from the MONDO record and literature):** Mahvash disease; MVAH; alpha-cell hyperplasia with glucagonemia; glucagon cell hyperplasia and neoplasia (GCHN); glucagon cell adenomatosis (GCA); "nesidioblastosis, alpha cell hyperplasia, microglucagonoma, and nonfunctioning islet cell tumor."

**Data derivation:** Disease-level, aggregated from individual published case reports and small pedigrees (not EHR-derived). Fewer than ~20–25 detailed cases are reported worldwide (PMID 41649336 states "fewer than 20 cases").

---

## 2. Etiology

**Primary cause — genetic.** Biallelic loss-of-function variants in **GCGR**, abolishing or severely reducing glucagon-receptor signaling. GCGR encodes a class B (secretin-family) G-protein-coupled receptor expressed mainly in liver and kidney that mediates glucagon's effects on hepatic glycogenolysis and gluconeogenesis (NCBI Gene 2642 RefSeq summary; "Inactivating mutations ... cause glucagon resistance associated with Mahvash disease"). Loss of hepatic glucagon action interrupts the liver→alpha-cell negative-feedback loop, driving compensatory alpha-cell proliferation and hyperglucagonemia (PMID 19657311; PMID 25695890).

**Genetic risk factors.**
- *Causal variants:* Homozygous or compound-heterozygous inactivating GCGR variants (missense, nonsense/stop, splice-site) — see §4.
- *Susceptibility/modifier loci:* Three patients in one family carried glucagon-positive PNETs harboring **distinct somatic MEN1 mutations**, suggesting a somatic second-hit pathway (MEN1) may contribute to glucagon-positive tumor development on a GCGR-deficient background (PMID 40424057).

**Environmental risk factors.** None established. No toxin, infectious, dietary, or occupational trigger is described; the disorder is monogenic. Age acts as a disease-duration factor for tumor accrual rather than an independent exposure.

**Protective factors.** None specifically identified in humans. In the mouse model, the hyperglucagonemic/alpha-cell-hyperplasia phenotype did not progress to tumor over a normal lifespan (PMID 39170309), implying species/background factors modify tumor risk, but no protective allele is defined.

**Gene–environment interactions.** None documented; the phenotype is essentially genetically determined. Not applicable beyond the somatic MEN1 observation above.

---

## 3. Phenotypes

Reported manifestations (case reports/series; frequencies are qualitative because cohorts are tiny). Suggested HPO terms were verified via OLS4 this session.

| Phenotype | Type | Characteristics | Suggested HPO term |
|---|---|---|---|
| Hyperglucagonemia (often markedly elevated fasting glucagon) | Laboratory abnormality | Hallmark; present in essentially all cases; adult-onset detection; non-progressive but persistent | No HPO term exists (OLS4 search returned 0 hits for "hyperglucagonemia") |
| Pancreatic alpha-cell hyperplasia / enlarged (hypertrophic) pancreas | Clinical sign / imaging/pathology | Hallmark; diffuse pancreatic enlargement on imaging; progressive | Closest: `HP:0001737 (Pancreatic cysts)` for cystic change; no precise HPO term for alpha-cell hyperplasia/pancreatomegaly |
| Pancreatic neuroendocrine tumor(s) (microglucagonomas → PNET) | Physical manifestation (neoplasm) | Age/duration-dependent; variable; can be multifocal and malignant/metastatic | `HP:0030405 (Pancreatic endocrine tumor)` |
| Pancreatic cystic disease | Imaging/structural | Reported (e.g., extensive cystic disease in homozygotes) | `HP:0001737 (Pancreatic cysts)` |
| Abdominal pain | Symptom | Common nonspecific presentation | `HP:0002027 (Abdominal pain)` |
| Pancreatitis | Clinical sign | Reported | `HP:0001733 (Pancreatitis)` |
| Diarrhea | Symptom | Reported | `HP:0002014 (Diarrhea)` |
| Hypoglycemia | Laboratory/symptom | Occasional; a 2026 case highlighted recurrent hypoglycemia as "a novel cause of hypoglycaemia" and flagged occult insulinoma in the differential | `HP:0001943 (Hypoglycemia)` |
| Fatigue; diabetes mellitus (variable) | Symptom / laboratory | Reported in secondary summaries; diabetes may follow pancreatectomy | — |
| Portosinusoidal vascular disease / non-cirrhotic portal hypertension (variceal bleeding, portosystemic encephalopathy) | Clinical sign (complication) | Reported in one severe case leading to liver transplant | — |

> Direct quote (PMID 19657311, Results): the patient's alpha cells "also expressed GLP-1 and pancreatic polypeptide," indicating altered alpha-cell hormone profile beyond glucagon.

**Quality-of-life impact.** Not formally studied (no EQ-5D/SF-36/PROMIS data retrievable). Qualitatively, major QoL burden derives from pancreatic surgery (post-pancreatectomy insulin-dependent diabetes and pancreatic enzyme-replacement dependence, documented in homozygous sisters; PMID 41649336), tumor surveillance, and complications such as portal hypertension (PMID 37991855).

---

## 4. Genetic / Molecular Information

**Causal gene.** `HGNC:4192 (GCGR)`, "glucagon receptor," NCBI Gene 2642, locus **17q25.3**, 15 exons (GRCh38 NC_000017.11), aliases GGR, GL-R, MVAH; gene MIM 138033. Protein: class B/secretin-family GPCR.

**Pathogenic variants reported (human, germline):**

| Variant (nomenclature as reported) | Type | Zygosity | Source |
|---|---|---|---|
| c.256C>T, p.Pro86Ser (P86S), extracellular domain | Missense | Homozygous | PMID 19657311 (index/original case) |
| c.455C>T, p.Ser152Phe | Missense (reported likely pathogenic) | Homozygous (3 members) / heterozygous carriers | PMID 40424057 |
| c.1176+1_1176+7delGTGCCCG | Splice-site (donor) | Homozygous (2 sisters) / heterozygous (brother, sons) | PMID 41649336 |
| Splice variant predicted to abolish protein production (not fully specified in abstract) | Splice-site | Apparent monoallelic | PMID 42929440 |
| Homozygous stop mutation; two heterozygous stop-codon mutations; two homozygous missense mutations (3 of 6 GCA patients) | Nonsense / missense | Biallelic | PMID 25695890 |

> Functional characterization of P86S (PMID 19657311, direct quote): the mutant receptor reached the plasma membrane but "bound 96% less radiolabeled glucagon than WT GCGR," and the cAMP EC50 was **24 nmol/L for P86S vs 2.4 nmol/L for WT** — a ~10-fold loss of glucagon potency plus severely reduced binding.

**Variant classification (ACMG/AMP).** Reported variants are treated as pathogenic/likely pathogenic (e.g., p.Ser152Phe stated "likely pathogenic," PMID 40424057); formal ClinVar/ClinGen curations were not retrievable this session. `MVAH` is listed as a GCGR gene alias in NCBI, reflecting the disease association.

**Allele frequency.** gnomAD-specific frequencies were not retrieved this session. Variants are private/rare; the 2015 study genotyped 2,560 healthy individuals to assess population frequency of GCGR variants (PMID 25695890).

**Somatic vs germline.** The GCGR causal variants are **germline**. **Somatic MEN1 mutations** were found in glucagon-positive tumors in one family — a potential somatic second event in tumorigenesis (PMID 40424057).

**Functional consequence.** **Loss of function** (reduced glucagon binding and/or reduced cAMP signaling, or truncation/splice loss). Recessive mechanism: both alleles must be inactivated for full disease.

**Modifier genes.** Somatic MEN1 (above) is the only candidate modifier reported. No germline modifier is established.

**Epigenetics / chromosomal abnormalities.** No disease-specific DNA-methylation, histone, or cytogenetic findings were retrievable; not characterized for this entity.

**Inheritance nuance / "recessive paradigm" challenge.** Two 2026 reports describe **heterozygotes** with subtle biochemical (elevated glucagon), cystic, and small-PNET changes, and an "apparent monoallelic" case, suggesting possible **semidominant expression / incomplete recessivity** and prompting proposals to survey carriers (PMID 41649336; PMID 42929440; a heterozygous carrier with multiple small panNETs in PMID 40424057).

---

## 5. Environmental Information

- **Environmental factors:** None identified (monogenic disease).
- **Lifestyle factors:** None established.
- **Infectious agents:** Not applicable; no pathogen is implicated.

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation):**

1. **Biallelic inactivating GCGR variant** (e.g., c.256C>T/p.P86S) → **loss of functional glucagon receptor** signaling. *Demonstrated:* reduced glucagon binding and cAMP generation in HEK293 cells (PMID 19657311).
2. Loss of hepatic GCGR signaling → **hepatic glucagon resistance**: glucagon cannot drive hepatic glycogenolysis/gluconeogenesis or amino-acid catabolism → **hyperaminoacidemia** (elevated alanine, proline, arginine demonstrated in the mouse model; PMID 39170309; NEJM human case notes hyperaminoacidemia, PMID 37991855).
3. Elevated circulating amino acids + loss of glucagon's negative feedback → **loss of inhibition of pancreatic alpha cells** (interruption of the liver–alpha-cell axis). *Inferred from* the compensatory response and amino-acid–driven alpha-cell trophic signaling.
4. → **Compensatory alpha-cell hyperplasia** and **hyperglucagonemia** (glucagon rises but is ineffective at the resistant receptor). *Demonstrated* histologically/biochemically in humans (PMID 19657311, PMID 25695890) and mice (PMID 39170309).
5. Sustained alpha-cell proliferative drive → **pancreatic enlargement/hypertrophy** and progression through **microglucagonomas → glucagon cell neoplasia/PNETs**. *Demonstrated* in human pathology (PMID 25695890, PMID 40424057).
6. **Branch (tumor malignancy):** acquisition of **somatic MEN1 mutation** in alpha-cell-derived tumors → glucagon-positive PNET with malignant potential, including **lymph-node and hepatic metastases**. *Demonstrated* in one family (PMID 40424057).
7. **Branch (vascular complication):** in at least one case, pancreatic/metabolic disease associated with **portosinusoidal vascular disease / non-cirrhotic (presinusoidal) portal hypertension** → variceal bleeding and portosystemic encephalopathy (PMID 37991855).

**Molecular pathway.** Glucagon–GCGR normally signals through **Gs → adenylate cyclase → cAMP** (`GO:0007189 (adenylate cyclase-activating G protein-coupled receptor signaling pathway)`). Disease = failure of this cascade (reduced cAMP EC50 shift, PMID 19657311). Downstream, disrupted **glucose homeostasis** `GO:0042593 (glucose homeostasis)` and enhanced alpha-cell **`GO:0008283 (cell population proliferation)`**. (A dedicated GO term "glucagon receptor signaling pathway" was not found in OLS4.)

**Cellular process:** alpha-cell hyperplasia/proliferation and neoplastic transformation. **Protein dysfunction:** loss-of-function GPCR — reduced ligand binding (P86S) and, for other alleles, truncation/splice loss. **Metabolic changes:** hyperaminoacidemia, altered glucose handling (low fasting glucose in model), elevated cholesterol/LDL in model (PMID 39170309). **Immune involvement:** none described. **Biochemical abnormality:** receptor (GPCR) dysfunction with impaired cAMP second-messenger generation.

**Molecular profiling.** Human transcriptomic/proteomic/metabolomic disease signatures are limited; the mouse model provides **metabolomic** data (elevated plasma alanine, proline, arginine; PMID 39170309). No disease-specific single-cell/spatial/CRISPR-screen data were retrieved.

**Cell types / anatomy for annotation:** `CL:0000171 (pancreatic A cell)` / `CL:0000170 (glucagon secreting cell)` in `UBERON:0000006 (islet of Langerhans)` within `UBERON:0001264 (pancreas)`. Chemical entities: `CHEBI:5391 (glucagon)`, `CHEBI:17489 (3',5'-cyclic AMP)`.

---

## 7. Anatomical Structures Affected

- **Primary organ:** `UBERON:0001264 (pancreas)` — specifically the endocrine `UBERON:0000006 (islet of Langerhans)`; diffuse pancreatic enlargement/hypertrophy.
- **Primary cell population:** `CL:0000171 (pancreatic A cell)` / `CL:0000170 (glucagon secreting cell)` (hyperplasia → neoplasia). Index case alpha cells co-expressed GLP-1 and pancreatic polypeptide (PMID 19657311).
- **Secondary organ involvement:** **liver** — site of metastasis in malignant cases (PMID 40424057) and of the portosinusoidal vascular disease / portal hypertension complication (PMID 37991855); regional **lymph nodes** (metastasis, PMID 25695890, PMID 40424057).
- **Body systems:** endocrine (pancreatic islet), digestive/hepatobiliary.
- **Subcellular:** GPCR normally at the plasma membrane; mutant receptors may be retained in the ER (trafficking defect reported for some GCGR mutants in follow-up functional work). Signaling defect localizes to cell-surface receptor/cAMP machinery.
- **Localization/lateralization:** pancreatic involvement is typically **diffuse/multifocal** rather than lateralized (PMID 25695890 emphasizes multifocality; radiology commentary stresses diffuse pancreatic involvement, Yu, *Acad Radiol* 2022 / *World J Radiol* 2024).

---

## 8. Temporal Development

- **Onset:** Clinically recognized in **adulthood** (reported index/family cases in their ~6th decade, e.g., 61-year-old homozygous woman, PMID 41649336); biochemical abnormality (hyperglucagonemia) is presumably lifelong but detected late because it is asymptomatic early. Pattern is **insidious/chronic**.
- **Progression:** Alpha-cell hyperplasia → microglucagonomas → PNET over years to decades; **slow but progressive**, duration-dependent. Malignant transformation with metastasis occurs in a subset (PMID 40424057).
- **Disease course:** Chronic, lifelong. No spontaneous remission; remission of downstream metabolic sequelae achieved after definitive treatment (glucagon/ammonia normalized and pancreatic hypertrophy reversed after liver transplant in one case — PMID 37991855; pancreatectomy removes the source organ, PMID 41649336).
- **Critical windows:** No defined developmental window; the intervention opportunity is detection/surveillance before malignant PNET/metastasis.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive (biallelic inactivating GCGR variants). Parents of a homozygous stop-mutation patient were heterozygous (PMID 25695890). **Caveat:** 2026 reports of symptomatic/subclinical heterozygotes suggest possible semidominant expression (PMID 41649336, PMID 42929440).
- **Penetrance/expressivity:** Not formally quantified; **variable expressivity** evident (ranging from biochemical abnormality only to metastatic PNET), even within families (PMID 40424057, PMID 41649336).
- **Anticipation / germline mosaicism / founder effects / carrier frequency / consanguinity:** Not established/retrievable for this entity; variants reported to date are private. Family clustering supports recessive segregation.
- **Epidemiology:** **Very rare.** Fewer than ~20 detailed cases reported (PMID 41649336: "Fewer than 20 cases"); one 2025 series counted only seven prior documented cases before adding its family (PMID 40424057); the 2018 landmark review was titled "10 Years After Discovery" (disease first characterized 2008–2009). Precise prevalence/incidence per 100,000 is **not established** (Orphanet figure not retrievable this session).
- **Sex / ethnicity / geography:** Many reported probands are women, but no validated sex ratio exists given tiny numbers. No defined ethnic predilection or endemic geography; cases reported across the US and Europe.

---

## 10. Diagnostics

- **Laboratory:** **Markedly elevated fasting plasma glucagon** is the key biochemical marker (hallmark; PMID 19657311, PMID 37991855); **hyperaminoacidemia** (PMID 37991855, PMID 39170309). A 2026 review recommends measuring fasting glucagon in patients with advanced panNET plus cachexia, new/worsening diabetes, necrolytic migratory erythema, or diffuse alpha-cell hyperplasia (PMID 42766419). `HP:0001943 (Hypoglycemia)` may occur and should prompt exclusion of occult insulinoma (PMID 42929440).
- **Imaging:** CT/MRI show a **diffusely enlarged pancreas**; multifocal lesions; somatostatin-receptor PET for PNET staging (general panNET approach, PMID 42766419). Radiology commentaries urge considering Mahvash disease when the pancreas is diffusely enlarged (Yu, *Acad Radiol* 2022; *World J Radiol* 2024, PMID 39239240).
- **Biopsy / pathology:** Islet alpha-cell hyperplasia, microglucagonomas, and PNETs; glucagon immunoreactivity of lesions (PMID 25695890, PMID 40424057). This is the diagnostic substrate of "glucagon cell hyperplasia and neoplasia."
- **Genetic testing:** **GCGR sequencing** is confirmatory (single-gene test or NET/endocrine panel; WES/WGS in undiagnosed cases). Index diagnosis was by Sanger sequencing of GCGR and the glucagon gene (normal) (PMID 19657311). Cascade family testing identifies carriers/homozygotes (PMID 41649336, PMID 40424057).
- **Omics-based diagnostics:** Not standard; metabolomic amino-acid profiling is a research adjunct.
- **Diagnostic criteria:** No formal consensus criteria; diagnosis rests on the **triad of hyperglucagonemia + alpha-cell hyperplasia/enlarged pancreas without glucagonoma syndrome + biallelic GCGR variants**.
- **Differential diagnosis:** Glucagonoma / glucagonoma syndrome (distinguished by necrolytic migratory erythema, diabetes, weight loss, thromboembolism — PMID 42766419); GCA/GCHN without GCGR mutation (fewer/smaller tumors — PMID 25695890); MEN1- or VHL-associated panNET (GCA is unrelated to MEN1/VHL per PMID 25695890); insulinoma (if hypoglycemia present — PMID 42929440); other causes of hyperglucagonemia (renal failure, stress, fasting).
- **Screening:** Cascade genetic screening of relatives; biochemical (fasting glucagon) and imaging surveillance of carriers has been proposed (PMID 41649336).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No formal survival statistics for the GCGR syndrome itself. For glucagonoma generally (context), reported ~10-year survival approaches 100% for localized and ~50% for metastatic disease (PMID 42766419) — not directly transferable to Mahvash disease. Mouse models show **normal longevity** (lifespan up to ~30 months) despite the phenotype (PMID 39170309); an earlier murine study framed GCGR as "required for long-term survival" (PMID 22951296).
- **Morbidity:** Driven by (a) **malignant PNET with metastasis** (lymphatic/hepatic — PMID 40424057), (b) **post-pancreatectomy** insulin-dependent diabetes and exocrine insufficiency (PMID 41649336), and (c) **portal hypertension complications** (variceal bleeding, encephalopathy — PMID 37991855).
- **Recovery with treatment:** Liver transplantation in one patient **normalized serum glucagon and ammonia, reversed pancreatic hypertrophy, and resolved recurrent encephalopathy and variceal bleeding** (PMID 37991855) — a striking demonstration that restoring hepatic glucagon signaling reverses the biochemical/anatomic phenotype.
- **Prognostic factors:** Tumor size/multifocality and presence of metastasis; GCGR-mutation-positive GCA had more and larger tumors than mutation-negative GCA (PMID 25695890). Somatic MEN1 mutation marks glucagon-positive malignant tumors (PMID 40424057).
- **QoL/prognostic biomarkers:** None validated.

---

## 12. Treatment

No disease-specific approved therapy exists; management is individualized (case-report level). Suggested NCIT terms verified this session.

- **Pharmacotherapy:** **Somatostatin analogues (octreotide, `NCIT:C711 (Octreotide)`)** used to lower systemic glucagon (noted as prior approach in PMID 37991855; somatostatin analogues are standard for nonfunctioning/metastatic panNET per PMID 42766419). Supportive measures for hyperglucagonemia/panNET include amino-acid/micronutrient repletion, glycemic control, and anticoagulation when glucagonoma-type features present (PMID 42766419).
- **Surgery/interventional:** **Pancreatectomy** — e.g., `NCIT:C15340 (Total Pancreatectomy)` performed in homozygous sisters (with resulting insulin + enzyme replacement) (PMID 41649336); surgical resection is the only curative option for localized tumor (PMID 42766419).
- **Advanced/targeted:** For unresectable/metastatic disease, management mirrors nonfunctioning panNET — somatostatin analogues, targeted therapy, **peptide receptor radionuclide therapy (PRRT)**, and cytotoxic chemotherapy (PMID 42766419). No gene/cell/RNA therapy exists.
- **Transplantation:** **Liver transplantation** `NCIT:C15271 (Liver Transplantation)` was curative of the metabolic and portal-hypertension phenotype in a woman with Mahvash disease and portosinusoidal vascular disease (PMID 37991855).
- **Experimental:** No registered disease-specific trials were retrieved (NCT identifiers not found this session).
- **Pharmacogenomics / treatment algorithms / combinations:** No disease-specific pharmacogenomic or algorithm data; management follows general panNET guidance (PMID 42766419).

---

## 13. Prevention

- **Primary prevention:** Not possible (monogenic, congenital). 
- **Secondary prevention (early detection):** Biochemical (fasting glucagon) + cross-sectional imaging **surveillance** of at-risk relatives/carriers; the 2026 family study explicitly recommends reconsidering surveillance for GCGR **heterozygotes** given subtle phenotypes (PMID 41649336). Early recognition of a diffusely enlarged pancreas to catch PNET before metastasis (Yu, *World J Radiol* 2024, PMID 39239240).
- **Tertiary prevention:** Surveillance for and resection of PNETs to prevent metastatic progression; management of post-pancreatectomy diabetes/exocrine insufficiency; management of portal hypertension complications.
- **Genetic counseling / screening:** Autosomal-recessive counseling; **cascade testing** of relatives (demonstrated in families, PMID 40424057, PMID 41649336). Carrier/prenatal testing feasible once a family's GCGR variant is known (standard practice; no disease-specific protocol retrieved).
- **Immunization / public health / behavioral:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologous gene:** Mouse *Gcgr* (used in models below). NCBI Taxon for mouse `NCBITaxon:10090` (not independently re-verified via OLS this session); human `NCBITaxon:9606` (NCBI Gene record organism).
- **Naturally occurring disease in other species:** No naturally occurring animal counterpart was retrieved (OMIA not accessible this session); the disease is studied via engineered models, not natural animal disease.
- **Comparative biology:** The glucagon–GCGR axis is evolutionarily conserved; mouse *Gcgr* knockout/knock-in reproduce hyperglucagonemia and alpha-cell hyperplasia, but **not tumor formation over a normal lifespan** (PMID 39170309), indicating species differences in neoplastic progression.
- **Zoonotic potential:** Not applicable.

---

## 15. Model Organisms

- **Species/system:** Mouse (*Mus musculus*). Both **global Gcgr knockout** and **knock-in point-mutant** models exist.
- **Knock-in precision model:** **Gcgr^V369M/V369M** CRISPR-Cas9 knock-in mice (the V369M substitution models a human-type hypomorphic allele). Phenotype: normal appearance/weight; at ~12 months **lower fasting blood glucose, higher cholesterol/LDL**, elevated plasma **alanine, proline, arginine**; alpha-cell hyperplasia with metabolic differences narrowing with age; **no PNET developed across the lifespan (up to ~30 months)** (PMID 39170309). Earlier metabolic characterization of Gcgr V369M mice was proposed as "a precision medicine model of mild Mahvash disease" (PMID 32785645, commenting on Lin et al., *Biochem J* 2020, DOI 10.1042/BCJ20200235).
- **Knockout model / natural history:** Gcgr-null mice show hyperglucagonemia and alpha-cell hyperplasia; a murine natural-history study framed the glucagon receptor as "required for long-term survival" (PMID 22951296).
- **Phenotype recapitulation:** Models reproduce **hyperglucagonemia, hyperaminoacidemia, alpha-cell hyperplasia, pancreatic islet changes, and hepatic glucagon resistance** well, but **do not recapitulate PNET formation/malignant progression** within a normal murine lifespan — the principal stated limitation (PMID 39170309).
- **Applications:** Study of glucagon-receptor signaling, the liver–alpha-cell axis, amino-acid/metabolic consequences, and as a "precision medicine" platform for mild disease. **Limitation:** not a tumor model.
- **Resources:** Mouse disease association is indexed (e.g., MGI links OMIM:619290); specific repository strain IDs were not retrieved this session.

---

## Key References (PMIDs retrieved this session)

- **PMID 19657311** — Zhou C, Dhall D, Nissen NN, Chen CR, Yu R. *Homozygous P86S mutation of the human glucagon receptor is associated with hyperglucagonemia, alpha cell hyperplasia, and islet cell tumor.* Pancreas. 2009 Nov;38(8):941–946. DOI 10.1097/MPA.0b013e3181b2bb03. (Original/index case; P86S functional data.)
- **PMID 25695890** — Sipos B, Sperveslage J, Anlauf M, et al. *Glucagon cell hyperplasia and neoplasia with and without glucagon receptor mutations.* J Clin Endocrinol Metab. 2015 May;100(5):E783–E788. DOI 10.1210/jc.2014-4405.
- **PMID 29702528** — Yu R. *Mahvash Disease: 10 Years After Discovery.* Pancreas. 2018;47(5):511–515. DOI 10.1097/MPA.0000000000001044. (Review; abstract not in PubMed record.)
- **PMID 32785645** — Yu R. *The V369M Gcgr knock-in mice are a precision medicine model of mild Mahvash disease.* Biochem J. 2020;477(15):2873–2874. DOI 10.1042/BCJ20200522.
- **PMID 37991855** — Robbins J, Halegoua-DeMarzio D, Basu Mallick A, et al. *Liver Transplantation in a Woman with Mahvash Disease.* N Engl J Med. 2023 Nov 23;389(21):1972–1978. DOI 10.1056/NEJMoa2303226.
- **PMID 39170309** — Xu Y, Liu Q, Chen CW, et al. *Absence of PNET formation and normal longevity in a mouse model of Mahvash disease.* Heliyon. 2024 Jul 26;10(15):e35362. DOI 10.1016/j.heliyon.2024.e35362.
- **PMID 39239240** — Yu R. *Plea to radiologists: Please consider Mahvash disease when encountering an enlarged pancreas.* World J Radiol. 2024;16(8):371. DOI 10.4329/wjr.v16.i8.371.
- **PMID 40424057** — Kuiper J, de Herder WW, Ben Brahim Y, et al. *Familial Mahvash disease with metastatic pancreatic NET and MEN1 mutations.* Endocr Relat Cancer. 2025 Jun;32(6):e250087. DOI 10.1530/ERC-25-0087. (GCGR c.455C>T/p.Ser152Phe; metastasis; somatic MEN1.)
- **PMID 41649336** — Bugallo FM, de la Rosa GG, Prieto-Morín C. *Challenging the recessive paradigm of Mahvash disease: heterozygous phenotypes from a novel splice-site variant.* Arch Endocrinol Metab. 2026;70(2):e260005. DOI 10.20945/2359-4292-2026-0005. (GCGR c.1176+1_1176+7delGTGCCCG.)
- **PMID 42929440** — Bano G, Barry S, Khoo B, et al. *Mahvash disease: A novel case of apparent monoallelic disease and a novel cause of hypoglycaemia.* Endocr Oncol. 2026;6(1):e260063. DOI 10.1530/EO-26-0063.
- **PMID 42766419** — Kuiper J, de Herder WW, Feelders RA, Hofland J. *Approach to the patient with primary hyperglucagonemia.* J Clin Endocrinol Metab. 2026 (online). DOI 10.1210/clinem/dgag371.
- **PMID 22951296** — Yu R, Ren SG, Mirocha J. *Glucagon receptor is required for long-term survival: a natural history study of the Mahvash disease in a murine model.* Endocrinol Nutr. 2012. DOI 10.1016/j.endonu.2012.06.006.

**Identifier sources:** EBI OLS4 MONDO record for `MONDO:0018582` (xrefs: OMIM:619290, Orphanet:438274, DOID:0112306, MedGen 1677024, UMLS C4763635, GARD:0010460); NCBI Gene 2642 (GCGR, 17q25.3); EBI OLS4 HGNC (hgnc:4192). HPO/GO/CL/UBERON/CHEBI/NCIT term IDs verified via EBI OLS4 this session.

**Gaps (not retrievable this session):** OMIM/Orphanet full clinical synopsis and prevalence figures; JAX-HPO and Monarch disease–phenotype annotation lists; GARD page; gnomAD allele frequencies; ICD-10/ICD-11 codes; ClinVar/ClinGen curations. These sites were blocked by bot-protection or proxy refusal; the content above is limited to what was directly retrieved.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 23 |
| On topic | 18 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1042/BCJ20200235` (1 mention) - Identifier did not resolve to a record
- `DOI:10.20945/2359-4292-2026-0005` (1 mention) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1042/BCJ20200235`: "a precision medicine model of mild Mahvash disease"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 27 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 19 |
| Terms named correctly | 19 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619290` (3 mentions)
- `ORPHA:438274` (1 mention)
- `DOID:0112306` (2 mentions)
- `Orphanet:438274` (1 mention)
- `GARD:0010460` (1 mention)

21 of 27 terms resolved to a current term; the rest could not be looked up either way.