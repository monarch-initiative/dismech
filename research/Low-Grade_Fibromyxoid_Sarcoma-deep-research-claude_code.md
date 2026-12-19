---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-04T18:40:10.800093'
end_time: '2026-12-04T18:56:03.976238'
duration_seconds: 953.18
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Low-Grade Fibromyxoid Sarcoma
  mondo_id: MONDO:0006272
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
  web_search_requests: 20
  num_turns: 90
  total_cost_usd: 5.499958499999997
  session_id: 201d71f5-5e1f-4a9d-a0d7-fcdda0743d89
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 89
  retrieval_calls: 86
  assistant_text_blocks: 6
citation_count: 85
reference_validation:
  total_references: 73
  verified: 73
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 29
  quotes_valid: 19
  quotes_unsupported: 10
  unsupported_quote_references:
  - PMID:21406083
  - PMID:38347522
  - DOI:10.1186/s13000-024-01458-5
  - PMC:PMC10842611
  - PMID:24441665
  - PMID:11023096
  - PMID:21921785
  - PMID:36074249
  - PMID:40273917
  quotes_not_checkable: 4
  relevance_assessed: 73
  on_topic: 50
  off_topic: 1
  off_topic_references:
  - PMID:24242870
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 34
  verified: 32
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 31
  labels_matching: 18
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0006272
    reported_labels:
    - if available
    - low grade fibromyxoid sarcoma
    - OLS4/EBI
    ontology_label: low grade fibromyxoid sarcoma
  - term_id: NCIT:C45202
    reported_labels:
    - Low Grade Fibromyxoid Sarcoma
    - OLS4/EBI
    ontology_label: Low Grade Fibromyxoid Sarcoma
  - term_id: UBERON:0000376
    reported_labels:
    - hindlimb stylopod ("the part of the hindlimb between pelvis and the knee")
    - hindlimb stylopod (thigh)
    ontology_label: hindlimb stylopod
  labels_variant: 10
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Low-Grade Fibromyxoid Sarcoma
- **MONDO ID:** MONDO:0006272 (if available)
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

Please provide a comprehensive research report on **Low-Grade Fibromyxoid Sarcoma** covering all of the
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

I'll research this systematically. Let me start by loading the search tools.

I'll research Low-Grade Fibromyxoid Sarcoma systematically, starting with identifiers and core biology.

Let me fetch the key sources in parallel.

PubMed's HTML is blocked; I'll use the NCBI E-utilities API instead.

Bash is restricted here; I'll route E-utilities through WebFetch.

**Interpretation note:** The template lists "Causal gene(s): not recorded." I researched MONDO:0006272 (low grade fibromyxoid sarcoma) as a **somatically driven fusion-gene sarcoma**, whose defining lesion is the **FUS::CREB3L2 fusion** (variant: FUS::CREB3L1). This is a neoplasm, not a Mendelian disorder — so "inheritance," "penetrance," "carrier frequency," and "prevention/screening" sections are addressed as not-applicable-with-explanation rather than forced. Several resources (Orphanet, Radiopaedia, PathologyOutlines, Atlas of Genetics) were blocked or rate-limited during this session; those gaps are flagged inline.

---

# Low-Grade Fibromyxoid Sarcoma (MONDO:0006272) — Comprehensive Disease Report

---

## 1. Disease Information

### Overview

Low-grade fibromyxoid sarcoma (LGFMS) is a rare malignant fibroblastic soft-tissue tumour whose defining molecular lesion is a **FUS::CREB3L2 gene fusion** (gene symbols FUS and CREB3L2), generated by the balanced translocation t(7;16)(q33;p11); a minority of cases carry the variant **FUS::CREB3L1** fusion from t(11;16) ([MONDO:0006272 via OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0006272); [NCIT:C45202](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?obo_id=NCIT:C45202)).

Its central clinical paradox — deceptively bland histology with genuine, often very late, metastatic capacity — was recognised in the founding description. Evans coined the name in 1987 for "two deceptively benign-appearing, unclassifiable but very similar fibromyxoid sarcomas characterized histologically by bland, innocuous-appearing fibroblastic cells and a swirling, whorled growth pattern" (Evans HL, *Am J Clin Pathol*. 1987;88(5):615-9; [PMID 3673943](https://pubmed.ncbi.nlm.nih.gov/3673943/), DOI 10.1093/ajcp/88.5.615).

The NCI Thesaurus definition is: *"A low-grade, late-metastasizing variant of fibrosarcoma characterized by alternating fibrous and myxoid areas and a whorling growth pattern,"* with neoplastic cells displaying spindle morphology without significant nuclear abnormalities, ~40% of cases featuring collagen rosettes ([NCIT:C45202](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?obo_id=NCIT:C45202)).

### Key Identifiers (retrieved)

| Resource | Identifier |
|---|---|
| **MONDO** | **MONDO:0006272** (low grade fibromyxoid sarcoma) |
| MONDO (rosette variant) | MONDO:0006273 (LGFMS with giant collagen rosettes) |
| NCIT | C45202 |
| UMLS CUI | C1275282 |
| SNOMED CT | 404088004 |
| MedGen | 224814 |
| GARD | 0024355 |
| OncoTree | LGFMS |
| ICD-9 | 171.9 |
| ICD-O-3 (morphology) | **8811/3** (WHO Classification of Soft Tissue and Bone Tumours, 5th ed., 2020) |

Source for MONDO cross-references: [OLS4 MONDO record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0006272). ICD-O code from [WHO Classification of Tumours, 5th ed. material](https://aaot.org.ar/_docs/pdfs/who-classification.pdf).

**Related NCIT concepts retrieved** ([OLS4 search](https://www.ebi.ac.uk/ols4/api/search?q=fibromyxoid%20sarcoma&ontology=mondo,ncit,hp,doid&rows=20)):
- NCIT:C45210 — Classical Low Grade Fibromyxoid Sarcoma
- NCIT:C45203 — Low Grade Fibromyxoid Sarcoma with Giant Collagen Rosettes
- NCIT:C188970 — Childhood Low Grade Fibromyxoid Sarcoma
- NCIT:C223914 — Metastatic Low Grade Fibromyxoid Sarcoma
- NCIT:C223918 — Recurrent Low Grade Fibromyxoid Sarcoma
- NCIT:C45206 — t(7;16)(q33;p11)
- NCIT:C45207 — FUS-CREB3L2 Fusion Protein Expression
- NCIT:C45208 — FUS-CREB3L1 Fusion Protein Expression
- NCIT:C99283 — FUS/CREB3L2 Fusion Gene
- NCIT:C95481 — CREB3L2 wt Allele

**Not retrieved in this session:** OMIM has no disease entry for LGFMS that I could retrieve (only the component genes, below). My ICD-11 search returned only the generic code **2B5F.2** ("Sarcoma, not elsewhere classified of other specified sites") and did not surface a dedicated LGFMS ICD-11 entity ([findacode ICD-11 MMS 2B5F.2](https://www.findacode.com/icd-11/code-1132023553.html)); the WHO ICD-11 browser API returned HTTP 404. **Orphanet** could not be retrieved — the orpha.net page returned only a connection-verification interstitial, and the OLS4 ORDO endpoint returned 404. The MONDO record notes the term carries the "rare" and "gard_rare" subset tags, which implies an Orphanet/GARD linkage I could not confirm directly. MeSH ID not retrieved.

### Synonyms and alternative names

- Low-grade fibromyxoid sarcoma / Low grade fibromyxoid sarcoma (MONDO exact synonyms)
- **Evans tumour / Evans' tumor** (eponym, after the 1987 original description; used widely in the superficial-LGFMS literature, e.g. [Superficial Low-grade Fibromyxoid Sarcoma (Evans Tumor)](https://www.researchgate.net/publication/276962236_Superficial_Low-grade_Fibromyxoid_Sarcoma_Evans_Tumor))
- **Hyalinizing spindle cell tumour with giant rosettes (HSCTGR / HSCT)** — formerly a separate entity, now accepted as part of the same spectrum (Folpe et al., [PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/))
- LGFMS (standard abbreviation); OncoTree code LGFMS

### Information provenance

The evidence base is **aggregated disease-level**, not EHR/individual-patient-derived. It consists of (i) institutional pathology-referral case series (Evans, Folpe, Doyle/Hornick, Ronen), (ii) national sarcoma registries — NETSARC+ (France), Danish western-region registry, CWS (German-speaking paediatric group), (iii) multi-institution retrospective cohorts (Ultra-Rare Sarcoma Working Group), and (iv) a 2026 systematic review pooling published cases. The last is explicitly literature-aggregated: 773 patients, of whom 769 came from the literature and 4 were institutional (Krebbekx et al., [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)). This matters for interpretation — published-case pooling over-represents unusual sites and under-represents uneventful cases.

---

## 2. Etiology

### Disease causal factors

**Primary cause: a somatic chromosomal translocation.** LGFMS is a *translocation-driven* sarcoma. The initiating and defining event is somatic fusion of *FUS* (16p11.2) to *CREB3L2* (7q33), producing a chimeric transcription factor. Panagopoulos et al. established specificity: among 59 tumours analysed, "12 were FUS/CREB3L2-positive, all of which were diagnosed … as being LGFMS," with fusion breakpoints invariably in **exons 6 or 7 of FUS and exon 5 of CREB3L2** (Panagopoulos I, Storlazzi CT, Fletcher CDM, Fletcher JA, Nascimento A, Domanski HA, et al. "The chimeric FUS/CREB3l2 gene is specific for low-grade fibromyxoid sarcoma." *Genes Chromosomes Cancer*. 2004;40(3):218-28; [PMID 15139001](https://pubmed.ncbi.nlm.nih.gov/15139001/)).

Mertens et al. quantified the incidence of the fusion within histologically confirmed LGFMS: *"Reverse transcriptase-polymerase chain reaction analysis disclosed a FUS/CREB3L2 fusion transcript in 22 of the 23 (96%) cases that remained classified as LGFMS after the histologic re-evaluation … whereas none of the cases that were classified as other tumor types was fusion-positive."* In one tumour, FUS was fused to CREB3L1 instead. Their conclusion: *"virtually all LGFMS are characterized by a chimeric FUS/CREB3L2 gene, and … rare cases may display a variant FUS/CREB3L1 fusion"* (Mertens F, Fletcher CDM, Antonescu CR, et al. *Lab Invest*. 2005;85(3):408-15; [PMID 15640831](https://pubmed.ncbi.nlm.nih.gov/15640831/), DOI 10.1038/labinvest.3700230).

**No infectious or mechanistic (non-genetic) cause is established.** No pathogen, dietary factor, or metabolic defect has been implicated.

### Risk factors

**Genetic risk factors.** There are no established germline susceptibility loci, GWAS hits, modifier genes, or population susceptibility variants for LGFMS. The causal lesion is somatic. Two recent case reports describe co-occurrence with germline cancer-predisposition syndromes, and these are **single-case associations, not established risk factors**:

- **Tatton-Brown-Rahman syndrome** (germline *DNMT3A* c.1904G>A, p.Arg635Gln) co-occurring with LGFMS — reported as the first such co-occurrence (Diniz Guerra Braz L, Gomes R, Carvalho de Macedo F, et al. *BMC Pediatr*. 2026; [PMID 42393583](https://pubmed.ncbi.nlm.nih.gov/42393583/), DOI 10.1186/s12887-026-07205-7).
- **Multiple endocrine neoplasia type 1** with intrathoracic LGFMS ([PMC10781903](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10781903/)).

A patient-facing pathology resource states the consensus plainly: LGFMS "is typically caused by a genetic change that develops in tumor cells during a person's lifetime and is not inherited" ([MyPathologyReport](https://www.mypathologyreport.ca/diagnosis-library/low-grade-fibromyxoid-sarcoma/)).

**Environmental risk factors.** The only recurring environmental association in the retrieved literature is **prior therapeutic ionising radiation**, documented as case reports of radiation-induced LGFMS:

- Laryngeal LGFMS arising 27 months after radiotherapy for laryngeal squamous cell carcinoma in a 70-year-old (Chivchibashi DL, Pavlov P, Tzaneva M, Sapundzhiev N, Davidov G. *Folia Med (Plovdiv)*. 2021;63(3):433-437; [PMID 34196151](https://pubmed.ncbi.nlm.nih.gov/34196151/), DOI 10.3897/folmed.53.e56150). The authors note explicitly that "neither incidence nor causes and risk factors for laryngeal LGFMS have been clarified so far."
- Chest-wall LGFMS nine years after radiotherapy for breast carcinoma ([PMC4812097](https://pmc.ncbi.nlm.nih.gov/articles/PMC4812097/)).

**No established association** with: smoking, alcohol, diet, occupational chemical exposure, obesity, or trauma. One retrieved case had prior trauma, but the trauma preceded the radiotherapy that is the more plausible exposure, so it does not support trauma as an independent factor.

**Age and sex.** These behave as demographic descriptors rather than risk factors. Sex distribution is essentially 1:1 — 389/773 (50%) female in the largest pooled series (Krebbekx et al., [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)); 33 female / 40 male in Folpe et al. ([PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)). Age is centred on young-to-middle adulthood (median 35 years) with a substantial paediatric tail.

### Protective factors

**No genetic or environmental protective factors have been identified.** No protective alleles, dietary factors, or exposures reducing LGFMS risk appear in the retrieved literature. This is expected for a tumour driven by a single stochastic somatic translocation of unknown proximate cause.

The only modifiable factor that improves *outcome* (not risk of occurrence) is **complete surgical resection with negative margins** — see §11.

### Gene–environment interactions

**No gene–environment interaction data were retrievable for LGFMS.** The radiation-induced cases raise the biologically plausible hypothesis that ionising radiation-induced DNA double-strand breaks could generate the t(7;16) rearrangement — and FUS protein is itself annotated as promoting "homologous recombination during DNA double-strand break repair" ([UniProt P35637](https://rest.uniprot.org/uniprotkb/P35637.txt)) — but **this linkage is inferred, not demonstrated**; no study in the retrieved literature tested whether radiation-associated LGFMS carries the canonical fusion at a different rate or with different breakpoints.

---

## 3. Phenotypes

LGFMS is a localised neoplasm; its "phenotype" is a tumour mass and its site-specific consequences, rather than a multisystem syndrome. HPO coverage is accordingly coarse.

### Primary clinical phenotype: deep soft-tissue mass

| Attribute | Finding | Source |
|---|---|---|
| **Type** | Physical manifestation / clinical sign (palpable mass) | — |
| **Frequency** | Essentially 100% of symptomatic cases | — |
| **Depth** | Deep-seated in **80%** (475/598); superficial in 8% | Krebbekx [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/) |
| **Size** | Median **6.1 cm** (IQR 3.8–10.0) pooled; Folpe series 1–23 cm, median 4.5 cm | Krebbekx; Folpe [PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/) |
| **Growth** | Slow growth 27% (69/257); rapid growth only 9% (24/257) | Krebbekx |
| **Progression** | Slowly progressive / indolent | Krebbekx |
| **Onset age** | Median 35 y (IQR 21–49; range neonatal to 97 y) | Krebbekx |

**Suggested HPO terms** (verified in HPO via [OLS4](https://www.ebi.ac.uk/ols4/api/search?q=soft%20tissue%20sarcoma&ontology=hp&rows=20)):
- **HP:0030448** — Soft tissue sarcoma ("A type of sarcoma that develops from soft tissues like fat, muscle, nerves, fibrous tissues, blood vessels, or deep skin tissues") — *the best-fitting term*
- **HP:0100244** — Fibrosarcoma ("A fibroblastic sarcoma is a malignant tumor derived from fibrous connective tissue and characterized by immature proliferating fibroblasts or undifferentiated anaplastic spindle cells")
- **HP:0100242** — Sarcoma (parent term)
- **HP:6000840** — Localized soft-tissue swelling on extremity (for the presenting sign in extremity disease)

*No LGFMS-specific HPO term exists.* The HPO search returned no "fibromyxoid" term.

### Pain

- **Painless** in 75/257 (29%); **painful** in 48/257 (19%); remainder unrecorded (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)). The WHO 5th-edition text states LGFMS "typically present as a painless deep soft tissue mass" ([WHO 5th ed. material](https://aaot.org.ar/_docs/pdfs/who-classification.pdf)).
- Severity: mild-to-moderate when present; **variable**.

### Prolonged pre-diagnostic duration

- Median symptom duration before diagnosis **1 year** (IQR 0.5–4.0), **maximum 34 years** (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)).
- Independently corroborated: "In 15 cases, the tumor was present > 1 year before diagnosis" (Folpe, [PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)).
- This is a diagnostically important phenotype: a mass present for years does **not** exclude malignancy here.

### Site-specific phenotypes

Because LGFMS can arise almost anywhere, presenting phenotype varies with location. Retrieved examples:
- **Mediastinal/thoracic** — may be asymptomatic and incidentally discovered ([PMC7851906](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7851906/)); a paediatric thoracic case presented with **mediastinal mass syndrome** ([PMC9247646](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9247646/)).
- **Laryngeal** — reported, exceptionally rare (Chivchibashi et al., [PMID 34196151](https://pubmed.ncbi.nlm.nih.gov/34196151/)).
- **Head and neck** — 4 new cases plus 20 previously reported among >400 total LGFMS; sites: posterior cervical spine, facial skin, mandible, larynx (Cowan ML, et al. *Head Neck Pathol*. 2015;10(2):161-166; [PMID 26276044](https://pubmed.ncbi.nlm.nih.gov/26276044/), DOI 10.1007/s12105-015-0647-8).
- **Dural / intracranial** — "Low-grade fibromyxoid tumor of the dura: A new entity?" (*Surg Neurol Int*. 2024; [PMID 38344090](https://pubmed.ncbi.nlm.nih.gov/38344090/)).
- **Pleural, paediatric** — primary pleural LGFMS in a 4-year-old with molecular confirmation ([PMID 38179169](https://pubmed.ncbi.nlm.nih.gov/38179169/)).
- **Retroperitoneal, vulvar, breast, jejunal mesentery, floor of mouth, tibia** — all documented as individual reports in the retrieved PubMed set.

### Metastatic phenotype (late)

- Lung metastases **11%** (62/545), median **4.0 years** to event (IQR 0.0–11.3); other distant metastases 10% (54/545), median 2.3 years (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)).
- Evans's 1993 series: "Distant metastasis occurred in seven cases, chiefly to the lungs" (of 12 cases) ([PMID 8333558](https://pubmed.ncbi.nlm.nih.gov/8333558/)).
- Reported metastatic sites across the literature: **lung, pleura, bone, liver**; one CWS paediatric patient had "lesions in the lung, back muscles, and thigh" (Scheer M, Vokuhl C, Veit-Friedrich I, et al. *Pediatr Blood Cancer*. 2020;67(2):e28009; [PMID 31736251](https://pubmed.ncbi.nlm.nih.gov/31736251/)).
- Suggested HPO: **HP:0030448** (with "Neoplasm of the lung" as a site annotation — *note: I did not retrieve/verify a specific HPO lung-neoplasm ID in this session, so I am not asserting one*).

### Laboratory abnormalities

**None specific.** No diagnostic blood, urine, or enzyme abnormality for LGFMS appeared in any retrieved source. There is no circulating biomarker. Diagnosis rests entirely on tissue morphology, immunohistochemistry, and molecular genetics (§10).

### Behavioural phenotypes

**Not applicable.** No behavioural or neuropsychiatric phenotype is associated with LGFMS.

### Quality-of-life impact

**This is a genuine evidence gap.** I found **no** LGFMS-specific EQ-5D, SF-36, PROMIS, or disease-specific QoL study in the retrieved literature. What can be stated from retrieved data as proxies for functional burden:

- **Repeat surgery burden**: 9% of patients (n=51) had multiple recurrences; **one patient had 17 recurrences** (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)). Evans's 1993 series reported local recurrence "from one to numerous times" ([PMID 8333558](https://pubmed.ncbi.nlm.nih.gov/8333558/)).
- **Unplanned ("WHOOPS") resection burden**: 32% (n=101) of patients underwent inadvertent resection without prior oncological planning, and re-excision was then needed (Krebbekx).
- **Surgical complications**: 3% (n=25) (Krebbekx).
- **Decades-long surveillance burden**: recommended biannual MRI for 5 years then annual MRI to 10 years (Krebbekx), with recurrences documented up to 30 years post-surgery — an open-ended psychological and logistical load.

---

## 4. Genetic / Molecular Information

### Causal genes

| | **FUS** | **CREB3L2** |
|---|---|---|
| Approved name | FUS DNA/RNA binding protein | cAMP responsive element binding protein 3 like 2 |
| **HGNC ID** | **HGNC:4010** | **HGNC:23720** |
| Location | **16p11.2** | **7q33** |
| NCBI Gene ID | 2521 | 64764 |
| Ensembl | ENSG00000089280 | ENSG00000182158 |
| **OMIM** | **137070** | **608834** |
| UniProt | **P35637** | **Q70SY1** |
| Aliases | TLS, FUS1, hnRNP-P2, HNRNPP2 | **BBF2H7**, TCAG_1951439 |

Sources: [HGNC REST — FUS](https://rest.genenames.org/fetch/symbol/FUS); [HGNC REST — CREB3L2](https://rest.genenames.org/fetch/symbol/CREB3L2).

**Variant partner gene:** *CREB3L1* (in FUS::CREB3L1, t(11;16)). **Related but distinct:** *EWSR1::CREB3L1* defines most pure sclerosing epithelioid fibrosarcoma (SEF) rather than LGFMS (§4, below).

### The pathogenic lesion

- **Variant class:** **Structural — balanced reciprocal chromosomal translocation producing an in-frame gene fusion.** Not a point mutation.
- **Cytogenetics:** t(7;16)(q33;p11) — also written t(7;16)(q32-34;p11) in some series (Mertens et al., [PMID 15640831](https://pubmed.ncbi.nlm.nih.gov/15640831/)).
- **Breakpoints:** "always in exons 6 or 7 of *FUS* and exon 5 of *CREB3L2*" (Panagopoulos et al., [PMID 15139001](https://pubmed.ncbi.nlm.nih.gov/15139001/)).
- **Origin:** **Somatic**, confined to tumour cells. **Not germline.** No ClinVar germline pathogenic classification applies to this fusion; **it is a COSMIC/somatic-catalogue entity, not an ACMG/AMP germline-variant-classification entity.** Allele frequency in gnomAD/1000 Genomes/TOPMed is therefore **not applicable** — a somatic fusion has no population allele frequency.
- **Functional consequence:** **Gain of function / neomorphic.** The fusion creates a constitutively active, aberrantly regulated chimeric transcription factor (see §6).

### Fusion frequency — note the discordance between study designs

| Study / setting | FUS::CREB3L2 detection rate |
|---|---|
| Mertens 2005, expert-reviewed LGFMS, RT-PCR | **22/23 (96%)** ([PMID 15640831](https://pubmed.ncbi.nlm.nih.gov/15640831/)) |
| Krebbekx 2026, pooled literature (incl. older/partially tested cases) | FUS alterations 83% (263/318 tested); **FUS::CREB3L2 specifically 47%** (148/318); EWSR1 rearrangement 8% (24/318) ([PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)) |
| Rose 2011, 23 cases | 50% by RT-PCR, **81.8% by FISH** — FISH more sensitive ([PMID 21406083](https://pubmed.ncbi.nlm.nih.gov/21406083/)) |
| Maretty-Nielsen 2013, Danish registry (1979–2010, many archival) | FUS break-apart in only **21.4%** ([PMID 23818812](https://pubmed.ncbi.nlm.nih.gov/23818812/)) |

**Interpretation:** the fusion is near-universal in *histologically confirmed, prospectively tested, well-preserved* LGFMS (~96%). Lower rates in pooled/registry series reflect RNA degradation in archival material, assay choice (RT-PCR misses variant breakpoints that FISH break-apart detects), and incomplete testing — not true fusion-negative biology. Rose et al. found that despite younger fusion-positive patients having larger tumours, "no correlation emerged between translocation status and short-to-medium term clinical outcomes" ([PMID 21406083](https://pubmed.ncbi.nlm.nih.gov/21406083/)).

### Chromosomal abnormalities beyond the translocation

- **Supernumerary ring chromosomes.** A characteristic alternative structural route to the same fusion. Search-retrieved summary from the Atlas of Genetics and Cytogenetics in Oncology states t(7;16)(q33;p11) is present in approximately two-thirds of cases and **~25% show a supernumerary ring chromosome**, with FISH showing the rings consist mainly of chromosome 7 material plus a smaller piece of chromosome 16 ([Atlas of Genetics and Cytogenetics in Oncology: LGFMS](https://atlasgeneticsoncology.org/solid-tumor/5185/soft-tissues-low-grade-fibromyxoid-sarcoma)). **Caveat:** the Atlas page itself returned HTTP 403 when I attempted direct retrieval; these figures come from the search engine's extraction of that page and I was unable to verify them against the primary page. A documented ring-chromosome case: Chien YC, Károlyi K, Kovács I. *Ann Clin Lab Sci*. 2016;46(1):90-6 ([PMID 26927350](https://pubmed.ncbi.nlm.nih.gov/26927350/)) — paravertebral LGFMS, initially misdiagnosed as neurofibroma, with "an uncommon unbalanced FUS gene rearrangement with supernumerary ring chromosome." Ring chromosomes as the defining feature were noted early ([PMID 11106828](https://pubmed.ncbi.nlm.nih.gov/11106828)).
- **Recurrent microdeletions at the breakpoints and 7q gain.** SNP array analysis "detected recurrent microdeletions in association with the t(7;16) chromosomal breakpoints and **gain of 7q in cases with ring chromosomes**" (Möller E, Hornick JL, Magnusson L, Veerla S, Domanski HA, Mertens F. *Clin Cancer Res*. 2011;17(9):2646-56; [PMID 21536545](https://pubmed.ncbi.nlm.nih.gov/21536545/), DOI 10.1158/1078-0432.CCR-11-0145).
- **Otherwise genomically simple.** LGFMS is a "simple-karyotype" fusion sarcoma; no recurrent aneuploidy burden was reported.

### Secondary / co-occurring somatic mutations

Reported but **not recurrent or validated** — a single NGS case report of MUC4-diffusely-positive LGFMS found **MET** and **EGFR** copy-number amplification, a **KMT2B** missense variant (exon 28, c.6488T>A, p.F2163Y) and a **RET** missense variant (exon 20, c.3338A>G, p.D1113G); the authors state this is "the first to report the mutation of KMT2B gene in MUC4 diffusely positive low-grade fibromyxoid sarcoma" (Zhang L, Luo L, Liu C, Li Z. *Diagn Pathol*. 2024;19:30; [PMID 38347522](https://pubmed.ncbi.nlm.nih.gov/38347522/), DOI 10.1186/s13000-024-01458-5). **n=1; treat as hypothesis-generating only.**

### Modifier genes

**None identified.** No genetic modifier of LGFMS severity, progression rate, or metastatic propensity was found in the retrieved literature.

### Epigenetic information

- **LGFMS has a distinctive, reproducible DNA methylation signature.** The DKFZ sarcoma methylation classifier (trained on 4,377 methylation profiles, covering 62 soft-tissue and bone tumour entities) classifies LGFMS with high accuracy; an AJSP 2024 utility assessment reported the classifier "gave a high match with all three low-grade fibromyxoid sarcomas, and matches were specific" ([Assessment of the Utility of the Sarcoma DNA Methylation Classifier in Surgical Pathology, PMC10842611](https://pmc.ncbi.nlm.nih.gov/articles/PMC10842611/)).
- **Methylation separates LGFMS from mimics.** "DNA methylation analysis further showed that YAP1::KMT2A-rearranged sarcomas formed a distinct cluster, which was clearly separate from both conventional SEF and low-grade fibromyxoid sarcoma (LGFMS)" (Warmke LM, Ameline B, Fritchie KJ, et al. *Virchows Arch*. 2025;486(3):457-477; [PMID 39641785](https://pubmed.ncbi.nlm.nih.gov/39641785/), DOI 10.1007/s00428-024-03995-2).
- **No LGFMS-specific histone-modification or chromatin-accessibility dataset** was retrievable (no ENCODE/Roadmap LGFMS entry found). The *KMT2B* variant above hints at chromatin-regulator involvement but is unreplicated.

### Transcriptomic signature

Möller et al. defined the LGFMS expression programme and derived the field's most useful diagnostic marker from it ([PMID 21536545](https://pubmed.ncbi.nlm.nih.gov/21536545/)):
- *"Gene expression analysis clearly distinguished LGFMS from morphologically similar tumors and **MUC4** was identified as a potential diagnostic marker for LGFMS by gene expression and IHC analysis."*
- *"**FOXL1** was identified as the top upregulated gene in LGFMS and **CD24** was upregulated in both LGFMS tumors and FUS-CREB3L2 expressing cells."*
- *"FUS-CREB3L2 was capable of **activating transcription from CD24 regulatory sequences in luciferase assays**, suggesting an important role for the upregulation of this gene in LGFMS."*

This is the key causal-chain link between fusion and phenotype: the fusion protein directly drives a transcriptional programme, of which MUC4 and CD24 upregulation are the measurable outputs.

---

## 5. Environmental Information

- **Environmental factors:** The only documented contributor is **prior therapeutic ionising radiation**, supported by case reports only (latency 27 months to 9 years) — Chivchibashi et al. ([PMID 34196151](https://pubmed.ncbi.nlm.nih.gov/34196151/)); chest-wall case 9 years post-breast-RT ([PMC4812097](https://pmc.ncbi.nlm.nih.gov/articles/PMC4812097/)). No toxin, pollutant, or occupational exposure has been linked. No CTD/TOXNET entry specific to LGFMS was found.
- **Lifestyle factors:** **None established.** No retrieved evidence links smoking, alcohol, diet, physical activity, or body habitus to LGFMS risk.
- **Infectious agents:** **Not applicable.** No viral, bacterial, fungal or parasitic agent is implicated in LGFMS. (This contrasts with, e.g., EBV-associated smooth muscle tumours or HHV-8/Kaposi sarcoma, where such links exist.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain: from translocation to clinical tumour

1. **A somatic double-strand break occurs in intron 6/7 of *FUS* (16p11.2) and in intron 4/5 of *CREB3L2* (7q33) within a mesenchymal/fibroblastic precursor cell, and misrepair joins them** → **leads to** an in-frame chimeric gene, *FUS::CREB3L2*, in which the FUS N-terminal low-complexity/transactivation domain replaces the CREB3L2 N-terminus while retaining the CREB3L2 transmembrane anchor and bZIP DNA-binding domain. *[Demonstrated: breakpoints mapped by Panagopoulos et al., [PMID 15139001](https://pubmed.ncbi.nlm.nih.gov/15139001/). The initiating DNA-damage event itself is inferred, not observed.]* Alternative route: the same fusion is generated within a **supernumerary ring chromosome** composed of chr7 plus chr16 material ([Atlas](https://atlasgeneticsoncology.org/solid-tumor/5185/soft-tissues-low-grade-fibromyxoid-sarcoma); case: [PMID 26927350](https://pubmed.ncbi.nlm.nih.gov/26927350/)). **This is the branch point for cytogenetic presentation — both branches converge on the same fusion protein.**

2. **The chimeric protein is expressed and, because CREB3L2's type-II single-pass transmembrane anchor is retained, inserts into the endoplasmic reticulum membrane** → **results in** an ER-membrane-tethered transcription factor carrying an intrinsically disordered, aggregation-prone FUS low-complexity region on its cytoplasmic face. *[Protein architecture from [UniProt Q70SY1](https://rest.uniprot.org/uniprotkb/Q70SY1.txt) (ER membrane, type II single-pass; bZIP aa 294-357; S1P recognition motif aa 427-430) and [UniProt P35637](https://rest.uniprot.org/uniprotkb/P35637.txt) (FUS low-complexity glycine-rich regions, self-oligomerisation via N-terminus).]*

3. **The FUS low-complexity region drives aberrant liquid–liquid phase separation (LLPS) of the fusion protein in the plane of the ER membrane** → **leads to** de novo remodelling of the ER itself. *[Demonstrated in living cells by super-resolution long-time imaging: Wang X, Jiang A, Meng Q, et al. "Aberrant phase separation drives membranous organelle remodeling and tumorigenesis." *Mol Cell*. 2025;85(9):1852-1867.e10; [PMID 40273917](https://pubmed.ncbi.nlm.nih.gov/40273917/), DOI 10.1016/j.molcel.2025.04.001. The study showed three IDR-rich integral transmembrane fusion proteins "can lead to de novo remodeling of their located membranous organelles."]*

4. **Accumulating, phase-separated FUS-CREB3L2 causes spontaneous ER stress** → **results in** hijacking of the **XBP1 (IRE1) arm of the unfolded protein response**. *[Demonstrated — Wang et al. 2025: accumulating FUS-CREB3L2 causes "spontaneous ER stress to hijack the X-box-binding protein 1 (XBP1) pathway."]* GO: **GO:0030968** (endoplasmic reticulum unfolded protein response).

5. **The ER-membrane-anchored fusion is cleaved — by the normal CREB3L2 regulated intramembrane proteolysis route (Golgi transport, then S1P and S2P cleavage) — releasing the N-terminal bZIP transactivation fragment, which translocates to the nucleus** → **leads to** autonomous transduction of the signal from ER membrane to nucleus. *[The cleavage machinery is the documented physiological CREB3L2 mechanism ([UniProt Q70SY1](https://rest.uniprot.org/uniprotkb/Q70SY1.txt)). That FUS-CREB3L2 "transduces its tumorigenic signals and aberrant LLPS effects from the ER membrane into the nucleus **autonomously**" is the specific demonstrated claim of Wang et al. 2025 — "autonomously" implying escape from normal ER-stress-gated control. Earlier transfection work (Panagopoulos I, Möller E, Dahlén A, et al. *Genes Chromosomes Cancer*. 2007;46(2):181-191; [PMID 17117415](https://pubmed.ncbi.nlm.nih.gov/17117415/)) characterised the transcriptional activity and subcellular localisation of full-length and truncated CREB3L2 and FUS/CREB3L2 constructs in NIH3T3 and HEK-293 cells.]*

6. **The nuclear fragment, now bearing FUS's strong transactivation domain fused to CREB3L2's bZIP DNA-binding domain, binds CRE-like elements and activates a neomorphic transcriptional programme** → **leads to** de novo activation of "hundreds of LGFMS-specific genes … compared with CREB3L2, thus **sufficiently reprogramming the cells into an LGFMS-like status**" *[Demonstrated: Wang et al. 2025, [PMID 40273917](https://pubmed.ncbi.nlm.nih.gov/40273917/)]*. Identified targets include **MUC4**, **FOXL1** (top upregulated gene) and **CD24**, with direct transactivation of CD24 regulatory sequences confirmed by luciferase assay *[Demonstrated: Möller et al., [PMID 21536545](https://pubmed.ncbi.nlm.nih.gov/21536545/)]*.

7. **The reprogrammed fibroblast acquires a distinctive secretory/matrix phenotype**, producing alternating heavily collagenised hypocellular zones and myxoid nodules, with a curvilinear vascular pattern → **results in** the characteristic histology. *[The morphology is robustly documented (Evans [PMID 8333558](https://pubmed.ncbi.nlm.nih.gov/8333558/); Folpe [PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/); WHO 5th ed.). **The mechanistic link from the transcriptional programme to this specific matrix architecture is inferred, not demonstrated** — no study has shown which fusion target genes produce the fibrous/myxoid alternation. A plausible and partially supported hypothesis arises from CREB3L2's physiological role in collagen secretion (step 8).]*

8. **Mechanistic branch — subverted collagen secretion machinery.** Wild-type CREB3L2/BBF2H7 physiologically activates **SEC23A**, the COPII coat component required for ER-to-Golgi transport of cartilage/collagen matrix proteins. In *Bbf2h7*−/− mice this pathway fails, producing "abnormally expanded ER, containing aggregated type II collagen (Col2) and cartilage oligomeric matrix protein (COMP)"; reintroducing Sec23a "totally restored" impaired transport and secretion (Saito A, Hino S, Murakami T, et al. *Nat Cell Biol*. 2009;11(10):1197-204; [PMID 19767744](https://pubmed.ncbi.nlm.nih.gov/19767744/), DOI 10.1038/ncb1962). **Inference:** that a fusion retaining CREB3L2's bZIP domain but bearing a foreign, dysregulated transactivation domain would deregulate collagen-secretory output in a fibroblast is biologically coherent with LGFMS's collagen-rich, rosette-forming matrix — **but this specific causal step has not been experimentally demonstrated in LGFMS.** I flag it clearly as hypothesis.

9. **Over years to decades, a subset of tumours acquire increased cellularity, epithelioid morphology and sclerosis — SEF-like progression** → **leads to** more aggressive behaviour and metastasis. *[Demonstrated at the molecular level: "All five LGFMS cases progressing to SEF retained FUS-CREB3L2 fusion transcripts" (Arbajian E, Puls F, Magnusson L, et al. *Am J Surg Pathol*. 2014;38(6):801-8; [PMID 24441665](https://pubmed.ncbi.nlm.nih.gov/24441665/), DOI 10.1097/PAS.0000000000000158) — i.e. progression occurs **on the same fusion background**, so the secondary drivers of progression are unidentified. Ki-67 rises in metastatic versus primary lesions ([PMC2662323](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2662323/)).]*

10. **Tumour cells seed distant sites, with marked latency** → **results in** metastases most often to lung, and also pleura, bone and liver, with median time ~4.0 years for lung but a very long tail — recurrences documented up to **30 years** (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)) and deaths from 3 to 42 years after presentation (Evans 2011, [PMID 21921785](https://pubmed.ncbi.nlm.nih.gov/21921785/)). *[**The mechanism of this extreme dormancy is entirely unexplained** — no retrieved study addresses why LGFMS metastases emerge after decades. This is the single largest mechanistic gap in the field.]*

### Checklist coverage

**Molecular pathways.** The dominant pathway is the **ER unfolded protein response / regulated intramembrane proteolysis (RIP) axis**, specifically the **XBP1/IRE1 arm** hijacked by the fusion (Wang 2025). GO terms verified via [OLS4](https://www.ebi.ac.uk/ols4/api/search?q=endoplasmic%20reticulum%20unfolded%20protein%20response&ontology=go&rows=10): **GO:0030968** (ER unfolded protein response), **GO:0036500** (ATF6-mediated UPR), **GO:1900103** (positive regulation of ER UPR). Notably, **canonical growth-factor cascades (Wnt, MAPK, mTOR, PI3K-AKT) are NOT the established drivers** of LGFMS — no retrieved evidence implicates them. This is mechanistically important: it explains why kinase-directed agents have performed modestly (§12).

**Cellular processes.** Aberrant **liquid–liquid phase separation**; **membranous organelle (ER) remodelling**; **ER stress**; **transcriptional reprogramming / loss of fibroblast identity**; **extracellular matrix overproduction**. Proliferation is notably *low* — Ki-67 generally <5% (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)); mitoses >5/50 HPF in only 5/73 (7%) (Folpe, [PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)). **Apoptosis, autophagy and cell-cycle dysregulation are not documented LGFMS mechanisms** in the retrieved literature.

**Protein dysfunction.** Neomorphic **gain of function** via domain swap: FUS's intrinsically disordered, oligomerisation-competent N-terminus (normally serving transcription/splicing coupling, RNA transport and DNA repair — [UniProt P35637](https://rest.uniprot.org/uniprotkb/P35637.txt)) is placed upstream of CREB3L2's ER anchor and bZIP domain ([UniProt Q70SY1](https://rest.uniprot.org/uniprotkb/Q70SY1.txt)). The result is not misfolding or loss of function but **mislocalised, dysregulated, phase-separating transcriptional activity**. *Note:* FUS is pleiotropically oncogenic/pathogenic — the same gene fuses to *DDIT3* in myxoid liposarcoma, *ERG* in AML t(16;21), *ATF1* in angiomatoid fibrous histiocytoma, and carries germline mutations in ALS6 and essential tremor type 4 ([UniProt P35637](https://rest.uniprot.org/uniprotkb/P35637.txt)). The partner, not FUS, confers lineage specificity.

**Metabolic changes.** **No LGFMS-specific metabolomic or energy-metabolism alteration was retrievable.** No MetaboLights/HMDB/Metabolomics Workbench LGFMS dataset was found. Reporting this as unknown rather than speculating.

**Immune system involvement.** **Minimal retrieved evidence.** LGFMS is not an autoimmune or immunodeficiency-associated disease. The only retrieved immune-relevant work is the MIRAS project (NCT03967834), "Multimodal Immune Characterization of RAre Soft Tissue Sarcoma," which includes low-grade fibromyxoid variants and is recruiting ([ClinicalTrials.gov API](https://clinicaltrials.gov/api/v2/studies?query.cond=fibromyxoid+sarcoma)); and the clinical observation that immune checkpoint inhibitors produced "prolonged stable disease" without quantified response in the Ultra-Rare Sarcoma Working Group series (Giani C, et al. *ESMO Open*. 2024;9(9):103689; [PMID 39265219](https://pubmed.ncbi.nlm.nih.gov/39265219/)).

**Tissue damage mechanisms.** Damage is **mass effect and local infiltration**, not oxidative stress/ischaemia/necrosis. Necrosis is uncommon — 6/73 (8%) in Folpe's series ([PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)); when present it is notable enough to warrant case reports ([PMID 25437654](https://pubmed.ncbi.nlm.nih.gov/25437654/), [PMID 37905642](https://pubmed.ncbi.nlm.nih.gov/37905642/)).

**Biochemical abnormalities.** No enzyme deficiency, receptor defect or ion-channel defect. The "biochemical lesion" is the chimeric transcription factor itself.

**Molecular profiling summary.**
- *Transcriptomics:* defined and diagnostic — MUC4↑, FOXL1↑ (top gene), CD24↑ (Möller, [PMID 21536545](https://pubmed.ncbi.nlm.nih.gov/21536545/)); hundreds of LGFMS-specific genes activated by the fusion (Wang 2025, [PMID 40273917](https://pubmed.ncbi.nlm.nih.gov/40273917/)).
- *Proteomics:* no LGFMS-specific PRIDE/ProteomeXchange dataset retrieved. MUC4 protein overexpression is established by IHC (§10) rather than by proteomic profiling.
- *Metabolomics / lipidomics:* **no data retrieved.**
- *Epigenomics:* distinctive methylation class (above).
- *Genomic structural features:* t(7;16)/t(11;16), supernumerary rings, breakpoint microdeletions, 7q gain.
- *Single-cell / spatial transcriptomics:* **no LGFMS single-cell or spatial dataset was retrievable** in this session.
- *Functional genomics screens:* **no DepMap/CRISPR screen for LGFMS** — unsurprising, since Cellosaurus holds only one LGFMS cell line (§15). The one retrieved functional screening activity is the "feasibility of high-throughput drug screening" demonstrated in NCC-LGFMS1-C1 (Yoshimatsu Y, Noguchi R, Sin Y, et al. *Hum Cell*. 2021;34(6):1919-1928; [PMID 34535876](https://pubmed.ncbi.nlm.nih.gov/34535876/), DOI 10.1007/s13577-021-00612-1).

**Cell types involved.** The cell of origin is a **fibroblast** or fibroblastic mesenchymal precursor. WHO 5th ed. notes LGFMS "typically express only vimentin, consistent with fibroblastic differentiation." Verified Cell Ontology term: **CL:0000057 — fibroblast** ([OLS4](https://www.ebi.ac.uk/ols4/api/search?q=fibroblast&ontology=cl&rows=15)), defined as secreting "an extracellular matrix rich in collagen and other macromolecules." For superficial cases, **CL:0002620 — skin fibroblast** may apply.

---

## 7. Anatomical Structures Affected

### Organ level

**Primary site** is deep soft tissue, not a parenchymal organ. Distribution from the pooled analysis of 773 cases (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)):

| Site | Proportion |
|---|---|
| **Lower extremity** | **43%** (n=334) — **thigh alone 23%** (n=177) |
| Upper extremity | 18% (n=138) |
| Pelvis / sacrum / buttock | 15% (n=117) |
| Thorax | 12% (n=91) |
| Abdomen | 12% (n=95) |
| **Deep-seated (overall)** | **80%** (475/598) |
| Superficial | 8% |

Folpe's independent series concurs: tumours "occurred predominantly in the trunk and lower extremities in both the deep (66 cases) and superficial (7 cases) soft tissues" ([PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)).

**Secondary organ involvement** (metastatic): **lung** (most common), **pleura**, **bone**, **liver**. Lung metastases 11% of 545 with follow-up (Krebbekx). Evans 1993: metastasis "chiefly to the lungs" ([PMID 8333558](https://pubmed.ncbi.nlm.nih.gov/8333558/)).

**Unusual primary sites documented** (each by case report): larynx, mediastinum, pleura, dura, retroperitoneum, breast, vulva, jejunal mesentery, floor of mouth, tibia, scrotum/inguinal region, abdominal wall, internal abdominal oblique muscle, paravertebral region.

**Body systems involved:** musculoskeletal/connective tissue (primary); respiratory (metastatic); less commonly hepatobiliary, skeletal, and — by site of origin — the head and neck, thoracic, and genitourinary regions.

### Verified UBERON terms

| UBERON ID | Label | Relevance |
|---|---|---|
| **UBERON:0000376** | hindlimb stylopod ("the part of the hindlimb between pelvis and the knee") | **thigh — the single most common site (23%)** |
| UBERON:0002072 | hypodermis | superficial LGFMS (subcutis) |
| UBERON:0002190 | subcutaneous adipose tissue | superficial LGFMS |
| UBERON:0011818 | superficial fascia | depth boundary defining "superficial" LGFMS |
| **UBERON:0002048** | lung | most common metastatic site |
| **UBERON:0000977** | pleura | documented metastatic and rare primary site |

Verified via OLS4: [thigh/hindlimb](https://www.ebi.ac.uk/ols4/api/search?q=thigh&ontology=uberon&rows=10); [subcutaneous tissue](https://www.ebi.ac.uk/ols4/api/search?q=subcutaneous%20tissue&ontology=uberon&rows=10); [lung](https://www.ebi.ac.uk/ols4/api/search?q=lung&ontology=uberon&exact=true&rows=5); [pleura](https://www.ebi.ac.uk/ols4/api/search?q=pleura&ontology=uberon&exact=true&rows=5).

### Tissue and cell level

- **Tissue type:** connective tissue — specifically fibrous connective tissue and its myxoid (glycosaminoglycan-rich) variant. Not epithelial, not muscle, not nervous.
- **Cell population:** **fibroblast (CL:0000057)**, bland spindled and stellate in morphology.
- **Matrix:** alternating heavily collagenised hypocellular zones and more cellular myxoid nodules, with prominent **curvilinear vasculature** (Cowan et al., [PMID 26276044](https://pubmed.ncbi.nlm.nih.gov/26276044/)); **giant collagen rosettes** (acellular hyaline collagenous nodules ringed by epithelioid cells) in a substantial minority — 22/73 (30%) in Folpe's series ([PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)); the NCIT definition states ~40% ([NCIT:C45202](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?obo_id=NCIT:C45202)).

### Subcellular level

The mechanistically central compartment is the **endoplasmic reticulum membrane**, where the FUS-CREB3L2 protein resides and drives organelle remodelling (Wang 2025, [PMID 40273917](https://pubmed.ncbi.nlm.nih.gov/40273917/)), followed by the **Golgi apparatus** (site of S1P/S2P cleavage) and the **nucleus** (site of the released bZIP fragment's action) ([UniProt Q70SY1](https://rest.uniprot.org/uniprotkb/Q70SY1.txt)). The diagnostic MUC4 staining is **cytoplasmic** and granular (Doyle et al., [PMID 21415703](https://pubmed.ncbi.nlm.nih.gov/21415703/)), consistent with a secretory-pathway-loaded cell.

*Suggested GO Cellular Component terms, by inference from the above: endoplasmic reticulum membrane, Golgi apparatus, nucleus. **I did not retrieve and verify specific GO CC identifiers for these in this session**, so I am not asserting IDs.*

### Localisation and lateralisation

**Unilateral and solitary.** LGFMS presents as a single mass; no bilateral or symmetric pattern is described. Multifocality, when it occurs, represents recurrence or metastasis rather than synchronous primaries. Depth is the clinically meaningful localisation axis (deep 80% vs superficial 8%), because superficial tumours appear to behave better (§11).

---

## 8. Temporal Development

### Onset

- **Typical age:** young-to-middle adult. Median **35 years** (IQR 21–49) across 773 pooled cases, with range **neonatal to 97 years** (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)). Folpe: 3–78 years, median 34 ([PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)).
- **Paediatric fraction is substantial:** 14/73 (19%) under 18 years in Folpe's series — the authors concluded "LGFMS may occur more often in the pediatric population … than previously thought" ([PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)). In the superficial subtype the paediatric skew is stronger still: 35% children (≤18 y), 22% young adults 18–30 y (Ronen S, Ko JS, Rubin BP, et al. *J Cutan Pathol*. 2023;50(2):147-154; [PMID 36074249](https://pubmed.ncbi.nlm.nih.gov/36074249/), DOI 10.1111/cup.14325). The CWS paediatric cohort had median age **10.9 years** ([PMID 31736251](https://pubmed.ncbi.nlm.nih.gov/31736251/)).
- **Onset pattern: insidious and chronic.** Median 1 year of symptoms before diagnosis, maximum 34 years (Krebbekx). Not congenital in the classical sense, though neonatal cases exist.

### Progression

- **Staging:** LGFMS is staged by the AJCC soft-tissue sarcoma system by size, depth and grade rather than by a disease-specific stage scheme. In the CWS paediatric trials, **T-stage and resection margin significantly influenced outcomes**, with the authors advising "special caution is advisable in T2 tumors" ([PMID 31736251](https://pubmed.ncbi.nlm.nih.gov/31736251/)). ESMO guidance for low-grade sarcoma stratifies adjuvant decisions by size (>5 cm vs <5 cm) and depth ([ESMO–EURACAN CPG](https://www.annalsofoncology.org/article/S0923-7534(21)02184-0/fulltext)).
- **Progression rate: slow, but with a long and dangerous tail.** Median time to first recurrence **3.1 years** (IQR 1.3–7); local recurrence median 2.8 years; lung metastasis median 4.0 years (IQR 0.0–11.3 — note the wide IQR); **latest recurrence reported 30 years post-surgery** (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)).
- **Course pattern: chronic, progressive, relapsing.** 9% of patients (n=51) experienced multiple recurrences; one had **17**.
- **Duration: lifelong risk.** Evans's long-follow-up series documented deaths from tumour "after 3 to 42 years (median, 15 y)" ([PMID 21921785](https://pubmed.ncbi.nlm.nih.gov/21921785/)).

### The follow-up-duration artefact — a critical interpretive point

Short-follow-up and long-follow-up series tell *opposite* stories about the same disease, and this is the most important temporal feature of LGFMS:

| Series | Median follow-up | Local recurrence | Metastasis | Death of disease |
|---|---|---|---|---|
| Folpe 2000 ([PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)) | **24 months** | 5/54 | 3/54 | 1/54 |
| Krebbekx 2026 ([PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)) | **3.0 years** | 19% | 21% | 5% |
| NETSARC+ ([PMID 38008029](https://pubmed.ncbi.nlm.nih.gov/38008029/)) | 57.1 months | 4.4% (whole cohort) | 4% at diagnosis (LGFMS) | 12/294 |
| Evans 2011 ([PMID 21921785](https://pubmed.ncbi.nlm.nih.gov/21921785/)) | **up to 70 years** | — | — | **14/33 died of tumour, 3–42 y** |

**Any prognostic statement about LGFMS must be qualified by follow-up duration.** Short-term series systematically understate lethality.

### Remission and critical periods

- **Remission is treatment-induced only** — achieved by complete surgical resection. No spontaneous regression is described. Maretty-Nielsen et al. concluded bluntly: *"To date the only treatment resulting in disease-free periods is surgery"* ([PMID 23818812](https://pubmed.ncbi.nlm.nih.gov/23818812/)).
- **The critical intervention window is the first operation.** This is the single most actionable temporal fact in the disease: 32% of patients in the pooled series underwent an unplanned "WHOOPS" resection without prior oncological planning, and 47% (95/201) were initially misdiagnosed (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)). Because R1 margins roughly **triple** local recurrence (24% vs 9%, p<0.001), correct diagnosis *before* the first excision is where outcome is determined. Re-excision can rescue margins — R0 was achieved in 25/29 (86%) of re-excisions — but the ideal is to avoid the situation.
- **Surveillance window:** recommended biannual MRI for 5 years, then annual MRI through 10 years, "with patient education at discharge" (Krebbekx). Given recurrences at 30 years and deaths at 42 years, 10 years of imaging is a pragmatic compromise, not a biological safe point — hence the emphasis on patient education.

---

## 9. Inheritance and Population

### Epidemiology

- **Incidence: 0.18 per million per year**, representing **0.6% of all soft-tissue sarcomas** — from a population-based registry of western Denmark covering 1979–2010 (Maretty-Nielsen K, Baerentzen S, Keller J, Dyrop HB, Safwat A. "Low-Grade Fibromyxoid Sarcoma: Incidence, Treatment Strategy of Metastases, and Clinical Significance of the FUS Gene." *Sarcoma*. 2013;2013:256280; [PMID 23818812](https://pubmed.ncbi.nlm.nih.gov/23818812/), DOI 10.1155/2013/256280). That is **0.018 per 100,000 per year**. This appears to be the only formal population-based incidence estimate; the authors note "the incidence of this rare type of sarcoma has not previously been reported, probably because of the difficulty concerning the diagnosis."
- **Likely underestimate.** Given a 47% initial-misdiagnosis rate (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)), and that MUC4 IHC only became available after 2011, historical incidence is plausibly understated. Retrieved sources state the incidence "might have been underestimated due to their propensity of mimicking other soft tissue tumors."
- **Prevalence:** **not retrievable.** No prevalence figure for LGFMS was found in Orphanet (inaccessible), GBD, or the retrieved literature. For an indolent tumour with long survival, prevalence would substantially exceed annual incidence, but I will not estimate it.
- **Absolute case numbers give a sense of scale:** NETSARC+, a *national* French registry, accrued **330 cases (257 LGFMS + 73 SEF) over 13 years** ([PMID 38008029](https://pubmed.ncbi.nlm.nih.gov/38008029/)). The entire world literature 1987–2025 yields 773 pooled cases (Krebbekx).

### Genetic etiology — inheritance parameters

**Not applicable.** LGFMS is a **somatic, sporadic neoplasm**, not a heritable Mendelian condition. Specifically:

| Parameter | Status |
|---|---|
| Inheritance pattern | **N/A** — somatic fusion, not transmitted |
| Penetrance | **N/A** |
| Expressivity | **N/A** |
| Genetic anticipation | **N/A** (no repeat expansion involved) |
| Germline mosaicism | **N/A** |
| Founder effects | **None reported**; no population-specific variant |
| Consanguinity | **No role reported** |
| Carrier frequency | **N/A** — a somatic translocation has no carriers |

Two single case reports place LGFMS in a germline-syndrome context (DNMT3A/Tatton-Brown-Rahman, [PMID 42393583](https://pubmed.ncbi.nlm.nih.gov/42393583/); MEN1, [PMC10781903](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10781903/)), but these do not establish heritability of LGFMS and should not be presented as such.

### Population demographics

- **Sex ratio ≈ 1:1.** 50% female (389/773) pooled (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)); 33F:40M in Folpe ([PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)). The superficial subtype showed a modest female excess (9M:14F) in a single series (Ronen, [PMID 36074249](https://pubmed.ncbi.nlm.nih.gov/36074249/)) — likely chance at that sample size. YAP1::KMT2A-rearranged mimics had M:F 1.4:1 ([PMID 39641785](https://pubmed.ncbi.nlm.nih.gov/39641785/)).
- **Age distribution:** median 35 y, IQR 21–49, range neonatal–97 y; roughly one-fifth of cases in adolescents/children.
- **Ethnic/geographic predilection: none identified.** Cases are reported from Europe, North America, East Asia, South America and elsewhere in the retrieved literature with no evidence of population clustering. **No geographic distribution of specific variants** has been reported — consistent with a stochastic somatic event.

---

## 10. Diagnostics

### The central diagnostic problem

LGFMS's defining diagnostic hazard is that it looks benign. **47% (95/201) of patients were initially misdiagnosed** (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)). Evans named it for exactly this reason in 1987 ([PMID 3673943](https://pubmed.ncbi.nlm.nih.gov/3673943/)). Diagnosis therefore rests on a **triad**: morphology + MUC4 immunohistochemistry + molecular confirmation of FUS/CREB3L2 rearrangement.

### Laboratory tests and biomarkers

**There are no blood or urine tests, no serum biomarkers, and no circulating biomarkers for LGFMS.** No FDA-listed biomarker exists. Diagnosis is entirely tissue-based. Liquid biopsy: **no LGFMS-specific ctDNA or liquid-biopsy application was retrievable** — plausible in principle for a fusion-defined tumour, but unreported.

### Biopsy and histopathology

**Gross/microscopic.** Alternating heavily collagenised hypocellular fibrous zones and more cellular myxoid nodules; bland spindled and stellate cells with a whorled/swirling growth pattern; prominent curvilinear vasculature; variable giant collagen rosettes.

**Quantified histological features** (Folpe et al., 73 cases, [PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)):

| Feature | Frequency |
|---|---|
| Epithelioid areas | 33/73 (**45%**) |
| Rosettes | 22/73 (**30%**) |
| Hypercellularity | 12/73 (16%) |
| Nuclear enlargement/hyperchromatism | 7/73 (10%) |
| Necrosis | 6/73 (8%) |
| Mitoses >5/50 HPF | 5/73 (7%) |

**Ki-67:** generally **<5%** (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)).

**Critical caveat on FNA:** fine-needle aspiration is unreliable. Domanski et al. reviewed eight cases: "Unequivocal sarcoma was diagnosed in two aspirates… In three cases, the diagnosis was inconclusive… while three were **erroneously diagnosed as benign** spindle cell lesions." Their conclusion: *"There were no cytomorphological findings in FNAC to allow for a clear cut separation of LGFMS from other spindle cell or myxoid lesions… Surgical (incisional or excisional) biopsy or, alternatively, examination of RT-PCR for the FUS/CREB3L or FUS/CREB3L1 fusion transcripts may be necessary to obtain a correct diagnosis"* (Domanski HA, Mertens F, Panagopoulos I, Akerman M. *Cytopathology*. 2009;20(5):304-14; [PMID 18637810](https://pubmed.ncbi.nlm.nih.gov/18637810/), DOI 10.1111/j.1365-2303.2008.00587.x). Core-needle biopsy was also problematic — diagnosis suggested in only 3 of 6 CNBs. The pooled review concurs: "FNA frequently produced non-diagnostic or misleading results" (Krebbekx).

### Immunohistochemistry

**MUC4 is the single most useful marker.** Doyle LA, Möller E, Dal Cin P, Fletcher CDM, Mertens F, Hornick JL. "MUC4 is a highly sensitive and specific marker for low-grade fibromyxoid sarcoma." *Am J Surg Pathol*. 2011;35(5):733-41 ([PMID 21415703](https://pubmed.ncbi.nlm.nih.gov/21415703/)). Across 309 soft-tissue tumours:

> *"All 49 LGFMS cases (100%) showed cytoplasmic staining for MUC4, which was usually diffuse and intense."*

> *"MUC4 is a highly sensitive and quite specific immunohistochemical marker for LGFMS, and can be helpful to distinguish this tumor type from histologic mimics."*

Among comparators, only 6/20 monophasic synovial sarcomas stained; other tumour types were negative. Independently confirmed in the pooled analysis at **96%** positivity (243/428 tested) (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)), in superficial LGFMS at **16/16** (Ronen, [PMID 36074249](https://pubmed.ncbi.nlm.nih.gov/36074249/)), and in head/neck LGFMS at **4/4** (Cowan, [PMID 26276044](https://pubmed.ncbi.nlm.nih.gov/26276044/)).

**MUC4 specificity caveat — important and increasingly so.** MUC4 is *not* LGFMS-exclusive. It is also expressed in sclerosing epithelioid fibrosarcoma (32/41, 78% — Doyle LA, Wang WL, Dal Cin P, et al. *Am J Surg Pathol*. 2012;36(10):1444-51; [PMID 22982887](https://pubmed.ncbi.nlm.nih.gov/22982887/)), a subset of synovial sarcoma, ossifying fibromyxoid tumour, myoepithelial carcinoma, epithelioid GIST, and — newly described — **MUC4-positive fibroblastoma**, a benign-behaving entity with APC inactivation and *no* FUS/EWSR1 rearrangement (Repetto F, Odintsov I, Sholl LM, Hornick JL, Anderson WJ. *Am J Surg Pathol*. 2025;49(11):1125-1132; [PMID 40548388](https://pubmed.ncbi.nlm.nih.gov/40548388/), DOI 10.1097/PAS.0000000000002441; further series [PMID 42133362](https://pubmed.ncbi.nlm.nih.gov/42133362/)). One retrieved source summarises MUC4 as having "~100% sensitivity and 70% specificity." **MUC4 positivity therefore requires molecular confirmation, not substitution for it.**

**Other markers:** Vimentin positive in 46% (198/428) tested (Krebbekx) — WHO notes LGFMS "typically express only vimentin." **S100 uniformly negative**; Bcl-2 positive (2/2); SMA/EMA variable (Ronen, [PMID 36074249](https://pubmed.ncbi.nlm.nih.gov/36074249/)). Head/neck series: p63 2/4, EMA 1/4; negative for p40, CD34, β-catenin, cytokeratin, actin, S100 (Cowan, [PMID 26276044](https://pubmed.ncbi.nlm.nih.gov/26276044/)). β-catenin negativity is now specifically useful for excluding MUC4-positive fibroblastoma, which shows aberrant *nuclear* β-catenin ([PMID 40548388](https://pubmed.ncbi.nlm.nih.gov/40548388/)).

### Imaging

**MRI is the primary modality.** Retrieved descriptions (from [Radiopaedia's LGFMS article](https://radiopaedia.org/articles/low-grade-fibromyxoid-sarcoma?lang=us) and the myxoid-tumour imaging literature — **note: the Radiopaedia page returned HTTP 402 on direct fetch, so these come from search-engine extraction and I could not verify them against the primary page**):

- Mixed fibrous and myxoid signal: **low T1, high T2**, heterogeneous post-contrast enhancement.
- The **fibrous component is low signal on both T1 and T2**; the **myxoid component is high T2**.
- A **gyriform / striated / laminated** pattern of signal and enhancement is characteristic.
- Peritumoral oedema and a "split fat sign" are reported in a substantial number of cases.

**For surveillance**, MRI is also the recommended modality: biannual for 5 years, then annual to 10 years (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)). CWS recommended long-term follow-up with **whole-body imaging** in children ([PMID 31736251](https://pubmed.ncbi.nlm.nih.gov/31736251/)). Chest imaging is implied by the lung-dominant metastatic pattern.

**Functional tests, electrophysiology (EEG/EMG/ECG/NCS), PET:** no LGFMS-specific role was retrieved. The low Ki-67 would predict limited FDG avidity, but **I found no study reporting PET performance in LGFMS** — stated as a gap rather than inferred.

### Genetic testing

**Recommended approach:** confirm a *FUS* (or *EWSR1*) rearrangement and, where possible, identify the specific fusion partner.

| Method | Utility | Evidence |
|---|---|---|
| **FISH (FUS break-apart)** | **High sensitivity; first-line.** 81.8% positive vs 50% by RT-PCR in the same cohort — FISH detects variant breakpoints RT-PCR primers miss, and detects unbalanced/ring rearrangements | Rose et al. [PMID 21406083](https://pubmed.ncbi.nlm.nih.gov/21406083/); ring case [PMID 26927350](https://pubmed.ncbi.nlm.nih.gov/26927350/) |
| **RT-PCR** | Specific, identifies exact fusion; vulnerable to RNA degradation in archival/FFPE material and to variant breakpoints | Panagopoulos [PMID 15139001](https://pubmed.ncbi.nlm.nih.gov/15139001/); Mertens [PMID 15640831](https://pubmed.ncbi.nlm.nih.gov/15640831/) |
| **Targeted NGS / RNA fusion panel** | Increasingly first-line; detects FUS::CREB3L2, FUS::CREB3L1, EWSR1::CREB3L1, YAP1::KMT2A and reclassifies descriptive diagnoses into defined entities. "Genetic testing by NGS represents a very useful tool for the differential diagnosis of LGFMS from its mimics" | [PMC10824949](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824949/) (vulvar LGFMS missed morphologically, found by comprehensive NGS); [PMID 38347522](https://pubmed.ncbi.nlm.nih.gov/38347522/) |
| **Karyotyping** | Historically how t(7;16) and ring chromosomes were found; now largely superseded | [PMID 11106828](https://pubmed.ncbi.nlm.nih.gov/11106828) |
| **DNA methylation profiling** | Emerging adjunct; LGFMS is a well-separated methylation class and the DKFZ classifier matches it with high confidence | [PMC10842611](https://pmc.ncbi.nlm.nih.gov/articles/PMC10842611/); [PMID 39641785](https://pubmed.ncbi.nlm.nih.gov/39641785/) |

**WGS / WES / chromosomal microarray / mitochondrial DNA testing / repeat expansion testing:** **not indicated.** LGFMS is defined by a fusion detectable on targeted assays; CMA would miss a balanced translocation; mtDNA and repeat-expansion testing are irrelevant to this disease. **Germline gene panels are not indicated** absent an independent syndromic indication.

An NHS Genomic Medicine Service test directory entry exists for LGFMS ([South East Genomics](https://southeastgenomics.nhs.uk/tool/low-grade-fibromyxoid-sarcoma/)), indicating routine clinical availability of fusion testing.

### Clinical criteria

There is no DSM/ICD-style criteria set. Diagnosis is **pathological**, made by a specialist sarcoma pathologist, ideally at a reference centre, integrating morphology + MUC4 + molecular confirmation. The pooled review found "diagnostic confirmation using MUC4 immunopositivity and/or FUS-CREB3L2 fusion reported in 93% of studies."

### Differential diagnosis

| Mimic | Distinguishing features |
|---|---|
| **Sclerosing epithelioid fibrosarcoma (SEF)** | MUC4+ (78%), but usually **EWSR1::CREB3L1** rather than FUS::CREB3L2; FUS rearranged in only **2/22 (9%)** of pure SEF (Wang WL, Evans HL, Meis JM, et al. *Mod Pathol*. 2012;25(6):846-53; [PMID 22388756](https://pubmed.ncbi.nlm.nih.gov/22388756/)). More aggressive (§11). Arbajian: "EWSR1 and CREB3L1 rearrangements are predominant over FUS and CREB3L2 rearrangements in pure SEF" ([PMID 24441665](https://pubmed.ncbi.nlm.nih.gov/24441665/)) |
| **MUC4-positive fibroblastoma** *(new 2025/2026 entity)* | MUC4+ **and** aberrant nuclear β-catenin; **APC inactivation 7/8 (88%)**, 6 biallelic; "no rearrangements involving FUS or EWSR1 were identified"; benign behaviour ([PMID 40548388](https://pubmed.ncbi.nlm.nih.gov/40548388/), [PMID 42133362](https://pubmed.ncbi.nlm.nih.gov/42133362/)) |
| **YAP1::KMT2A-rearranged sarcoma** | LGFMS/SEF-like morphology but "all tested cases were negative for MUC4"; distinct methylation cluster; more aggressive (metastasis 50%) ([PMID 31913156](https://pubmed.ncbi.nlm.nih.gov/31913156/), [PMID 39641785](https://pubmed.ncbi.nlm.nih.gov/39641785/)) |
| **Monophasic synovial sarcoma** | MUC4+ in 6/20; distinguished by SS18 rearrangement ([PMID 21415703](https://pubmed.ncbi.nlm.nih.gov/21415703/)) |
| **Neurofibroma** | S100+; LGFMS S100−. A documented real-world misdiagnosis ([PMID 26927350](https://pubmed.ncbi.nlm.nih.gov/26927350/)) |
| **Cellular myxoma, low-grade myxofibrosarcoma, perineurioma, desmoid-type fibromatosis, benign spindle cell lesions** | Cited across the retrieved literature as the practical mimics; resolved by MUC4 + fusion testing |

### Screening

**No screening programme exists or is justified.** Incidence of 0.18/million makes population screening infeasible; there is no asymptomatic detectable phase, no biomarker, and no germline predisposition to cascade-test. Newborn screening, carrier screening and cascade screening are all **not applicable**.

---

## 11. Outcome / Prognosis

### Survival and mortality — read with follow-up duration in mind

**Short/intermediate follow-up:**
- Pooled 773 cases, median follow-up **3.0 years** (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)): NED 55% (422), alive with disease 10% (79), **dead of disease 5% (41)**, dead of other causes 0.5% (4).
- NETSARC+, median follow-up 57.1 months, 294 analysable (239 LGFMS, 32 SEF, 23 hybrid): **12/294 died**; **50-month OS 93% for LGFMS vs 81% for SEF** (p=0.05); median EFS **136 months LGFMS vs 32 months SEF** (p<0.0001); post-relapse median OS 77 months for both (Blay JY, et al. *Eur J Cancer*. 2024;196:113454; [PMID 38008029](https://pubmed.ncbi.nlm.nih.gov/38008029/), DOI 10.1016/j.ejca.2023.113454).
- Paediatric CWS cohort (n=31): **5-year EFS 71%, local-relapse-free survival 76%, OS 100%** ([PMID 31736251](https://pubmed.ncbi.nlm.nih.gov/31736251/)).

**Long follow-up — a materially worse picture:**
- Evans's 33-case series with follow-up to **70 years**: *"Fourteen patients died of tumor after 3 to 42 years (median, 15 y). Nineteen patients were alive at last follow-up of 5½ to 70 years (median, 13 y), 6 with tumor and 13 without"* ([PMID 21921785](https://pubmed.ncbi.nlm.nih.gov/21921785/)). That is **42% disease-specific mortality**.
- Evans's 1993 series of 12: nine local recurrences, seven distant metastases ([PMID 8333558](https://pubmed.ncbi.nlm.nih.gov/8333558/)).

**Reconciling these.** Folpe offered the most plausible explanation for better outcomes in his own series: *"The better prognosis reflected in this study compared with previous ones might reflect the fact that all were initially diagnosed as sarcomas and treated with aggressive surgery. The fact that the only three patients to develop metastatic disease were patients whose LGFMS or HSCT was identified retrospectively supports this concept"* ([PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)). So part of the apparent improvement is real (correct upfront diagnosis → adequate surgery), and part is follow-up truncation. Both matter.

**Life expectancy:** not formally reported. Most patients are long-term survivors, but a substantial minority die of disease after a decade or more.

### Morbidity and function

- **Local recurrence 19%** (143/545), median 2.8 years; **multiple recurrences in 9%**, maximum 17 in one patient (Krebbekx).
- **Metastasis ~21%** overall in the pooled series (lung 11%, other distant 10%).
- **Surgical complications 3%** (n=25).
- **Disability outcomes / ICF-coded functional data: not retrievable.** No LGFMS disability study exists in the retrieved literature.
- **Quality-of-life measures: not retrievable** — no EQ-5D, SF-36 or PROMIS data specific to LGFMS (see §3).

### Prognostic factors

**Resection margin is the dominant, reproducible prognostic factor.** From the pooled analysis (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)):

| Outcome | R0 | R1 | p |
|---|---|---|---|
| Overall survival | **96%** | 89% | 0.02 |
| Local recurrence | **9%** | 24% | **<0.001** |
| Lung metastasis | 4% | 6% | 0.42 (ns) |
| Distant metastasis | 5% | 6% | 0.81 (ns) |
| 5-year RFS | **78%** | 57% | — |
| 10-year RFS | **64%** | 52% | — |
| 15-year RFS | 29% | 25% | — |
| RFS hazard ratio | — | **1.68 (95% CI 1.05–2.70)** | 0.03 |

Two things stand out. First, margins drive **local control and overall survival** but **not** metastasis (p=0.42, p=0.81) — suggesting metastatic propensity is determined by tumour biology established before surgery, not by surgical completeness. Second, the **R0 advantage erodes with time** (78% vs 57% at 5 years; 29% vs 25% at 15 years) — consistent with LGFMS's decades-long relapse tail.

**Other prognostic factors:**
- **Histological subtype within the spectrum.** SEF and hybrid histology carry worse outcomes: in a 2026 single-centre series of 20 patients, "Distant metastases developed in three (15%), **all with SEF or hybrid histology**" (Castanheira B, Soldin I, Vieira J, et al. *Front Oncol*. 2026;16:1943496; [PMID 42959078](https://pubmed.ncbi.nlm.nih.gov/42959078/), DOI 10.3389/fonc.2026.1943496).
- **T-stage** (paediatric): "special caution is advisable in T2 tumors" ([PMID 31736251](https://pubmed.ncbi.nlm.nih.gov/31736251/)).
- **Depth/superficiality:** in 23 superficial LGFMS with median 61 months follow-up, "none developed recurrence or documented metastases" — the authors concluded superficial LGFMS has "potentially improved prognosis compared to deep-seated variants" (Ronen, [PMID 36074249](https://pubmed.ncbi.nlm.nih.gov/36074249/)). **Caveat: 61 months is short for this disease.**
- **High-grade areas do NOT worsen short-term outcome.** Folpe: "The presence of focal areas of intermediate- to high-grade sarcoma does not portend a worse outcome in the short term" ([PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)). This is counterintuitive and worth flagging for a knowledge base — note "in the short term."
- **Fusion status is NOT prognostic.** Rose et al. found "no correlation emerged between translocation status and short-to-medium term clinical outcomes" ([PMID 21406083](https://pubmed.ncbi.nlm.nih.gov/21406083/)); Maretty-Nielsen similarly found no significant correlation between FUS rearrangement and outcome ([PMID 23818812](https://pubmed.ncbi.nlm.nih.gov/23818812/)). FUS/CREB3L2 is **diagnostic, not prognostic.**
- **Possible ring-chromosome effect:** "More frequent tumor recurrence was reported in cases with supernumerary ring chromosome than t(7;16)" ([Atlas of Genetics](https://atlasgeneticsoncology.org/solid-tumor/5185/soft-tissues-low-grade-fibromyxoid-sarcoma)) — *unverified; page returned 403, and this appears to be a low-n observation.*
- **Rising Ki-67 in metastases** is described as marking progression ([PMC2662323](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2662323/)).

### Prognostic biomarkers

**No validated molecular prognostic biomarker exists for LGFMS.** MUC4 and FUS::CREB3L2 are diagnostic only. The best-performing predictors remain clinicopathological: margin status, histological subtype (LGFMS vs hybrid vs SEF), tumour depth and size.

---

## 12. Treatment

### Treatment algorithm

**Surgery is the only treatment that cures.** Maretty-Nielsen et al.: *"To date the only treatment resulting in disease-free periods is surgery"* ([PMID 23818812](https://pubmed.ncbi.nlm.nih.gov/23818812/)). Everything else is adjunctive or palliative.

Practical pathway synthesised from the retrieved evidence:

1. **Imaging (MRI) + core/incisional biopsy before any excision** — never FNA alone ([PMID 18637810](https://pubmed.ncbi.nlm.nih.gov/18637810/)); never unplanned excision (32% "WHOOPS" rate, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)).
2. **Diagnosis at a sarcoma reference centre** with MUC4 IHC + FUS/EWSR1 molecular testing.
3. **Wide local excision aiming at R0 margins** (NCIT:C94441). Performed in **98%** of pooled cases; R0 achieved in 66% of those with recorded margins (Krebbekx).
4. **Re-excision if R1/R2** — achieved R0 in 25/29 (86%) of attempts (Krebbekx).
5. **Consider radiotherapy selectively** — not routine.
6. **Long-term surveillance** — biannual MRI ×5 y, then annual to 10 y, plus patient education; whole-body imaging in children.
7. **Systemic therapy only for unresectable/metastatic disease** — with realistic expectations.

### Surgical and interventional

- **Wide local excision** — **NCIT:C94441** ("A surgical procedure in which normal tissue is cut out in addition to the lesion or tumor"), verified via [OLS4](https://www.ebi.ac.uk/ols4/api/search?q=wide%20local%20excision&ontology=ncit&rows=8). This is the standard of care and the determinant of outcome (§11). ESMO: "Surgery is the standard treatment for all patients with adult-type, localized soft tissue sarcomas… through wide excision" ([ESMO–EURACAN–GENTURIS CPG](https://www.annalsofoncology.org/article/S0923-7534(21)02184-0/fulltext)).
- **Metastasectomy** is implied by the lung-dominant pattern but no LGFMS-specific metastasectomy outcome data were retrieved.

### Radiotherapy

- Used as **adjuvant in only 10%** (n=79) of pooled cases, with **"limited benefit"** (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)).
- ESMO guidance for low-grade STS generally: RT "is added in selected cases in the case of low-grade, superficial, >5 cm, and low-grade, deep, <5 cm soft tissue sarcoma. In the case of low-grade, deep, >5 cm soft tissue sarcoma, radiation therapy should be discussed in a multidisciplinary fashion, considering the anatomical site and the related expected sequelae versus the histological aggressiveness." Preoperative dose "50 Gy in 1.8-2 Gy fractions" ([ESMO CPG](https://www.annalsofoncology.org/article/S0923-7534(21)02184-0/fulltext)).
- **Note the tension:** radiotherapy is itself a documented cause of LGFMS (§2), which is a real consideration in young patients facing decades of survivorship.

### Pharmacotherapy

**Adjuvant chemotherapy is not effective.** Used in only 6% (n=49) of pooled cases, with **"minimal efficacy"** (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)).

**For advanced disease**, the definitive dataset is the Ultra-Rare Sarcoma Working Group retrospective study (Giani C, et al. *ESMO Open*. 2024;9(9):103689; [PMID 39265219](https://pubmed.ncbi.nlm.nih.gov/39265219/), DOI 10.1016/j.esmoop.2024.103689) — 101 patients (32 LGFMS, 50 SEF, 19 hybrid):

| | LGFMS | SEF |
|---|---|---|
| Median PFS-1 | 28.7 mo | 11.8 mo |
| **Median OS** | **145.8 mo** | **41.9 mo** |
| **mPFS-2, pazopanib** | **19.5 mo** | 7.7 mo |
| mPFS-2, gemcitabine-based | 6.9 mo | 9.7 mo |
| mPFS-2, anthracyclines | 3.5 mo | 5.5 mo |

Trabectedin, ifosfamide, oral cyclophosphamide and immune checkpoint inhibitors showed "occasional responses" and "prolonged stable disease" without quantified response rates. The authors' conclusion: *"Systemic agents have modest efficacy, informing future trials of novel agents for these tumours."*

**Drug-by-drug, with NCIT terms:**

| Agent | NCIT | Class / MoA | LGFMS evidence |
|---|---|---|---|
| **Pazopanib** | **NCIT:C74547** (also C60779 pazopanib hydrochloride; C160105 pazopanib regimen) | Multi-targeted receptor tyrosine kinase inhibitor, anti-angiogenic | **Best retrieved signal:** mPFS-2 19.5 mo in LGFMS ([PMID 39265219](https://pubmed.ncbi.nlm.nih.gov/39265219/)). One patient on 4th-line pazopanib continued 8 years with stable disease as best response ([In Vivo, Chamberlain et al.](https://doi.org/10.21873/invivo.11766)) |
| **Trabectedin** | **NCIT:C1691** (C160134 regimen; C203755 doxorubicin/trabectedin regimen) | Marine alkaloid; "interferes with the transcription-coupled nucleotide excision repair machinery to induce lethal DNA strand breaks" | **Conflicting.** Maretty-Nielsen: "The best response to chemotherapy was short-term stabilization of disease progression, seen with Trabectedin" ([PMID 23818812](https://pubmed.ncbi.nlm.nih.gov/23818812/)). But the 2024 URSWG study reported **no responses** to trabectedin. One case: 17.5 months stable disease in 3rd line |
| **Doxorubicin / anthracyclines** | **NCIT:C456** | Topoisomerase II inhibitor; DNA intercalator | Poorest performer in LGFMS — mPFS-2 **3.5 months** ([PMID 39265219](https://pubmed.ncbi.nlm.nih.gov/39265219/)) |
| Gemcitabine-based | — | Nucleoside analogue | mPFS-2 6.9 mo in LGFMS |
| Ifosfamide, oral cyclophosphamide | — | Alkylating agents | "Occasional responses," unquantified |
| Checkpoint inhibitors | — | Immunotherapy | "Prolonged stable disease," unquantified |

NCIT identifiers verified via OLS4: [pazopanib](https://www.ebi.ac.uk/ols4/api/search?q=pazopanib&ontology=ncit&rows=5), [trabectedin](https://www.ebi.ac.uk/ols4/api/search?q=trabectedin&ontology=ncit&rows=5), [doxorubicin](https://www.ebi.ac.uk/ols4/api/search?q=doxorubicin&ontology=ncit&rows=5).

**Overall systemic-therapy assessment** from the retrieved literature: "Conventional systemic therapies have limited efficacy in LGFMS with no significant difference in median time from presentation to death compared to those treated without systemic treatment for recurrent or advanced disease" ([Chamberlain et al., In Vivo](https://doi.org/10.21873/invivo.11766)).

### Pharmacogenomics

**No LGFMS-specific pharmacogenomic data retrieved.** No PharmGKB/CPIC guideline addresses LGFMS. Standard pharmacogenomic considerations for the constituent drugs (e.g. anthracycline cardiotoxicity risk alleles) are not LGFMS-specific and I did not retrieve them in this session.

### Advanced therapeutics

- **Targeted therapy against the fusion itself: none exists.** This is the central unmet need. A chimeric transcription factor is a classically undruggable target. The 2025 phase-separation work ([PMID 40273917](https://pubmed.ncbi.nlm.nih.gov/40273917/)) opens a conceptually new angle — targeting the LLPS behaviour or the hijacked XBP1 pathway rather than the protein's active site — but **no therapeutic agent based on this has been reported.**
- **Gene therapy, RNA-based therapy (ASO/siRNA/mRNA):** **none reported for LGFMS.**
- **Cell therapy:** one retrieved phase 1 trial of **GD2-specific CAR-T cells** in GD2-positive metastatic melanoma "and other solid cancers" appeared in the LGFMS-adjacent search (*J Immunother Cancer*. 2024; [PMID 38754916](https://pubmed.ncbi.nlm.nih.gov/38754916/)) — **I did not confirm that LGFMS patients were enrolled**, so this should not be presented as LGFMS evidence.

### Experimental treatments / clinical trials

Retrieved from the [ClinicalTrials.gov API](https://clinicaltrials.gov/api/v2/studies?query.cond=fibromyxoid+sarcoma) (trials listing fibromyxoid sarcoma among eligible conditions — most are basket trials, none LGFMS-specific):

| NCT | Title | Phase | Status | Intervention |
|---|---|---|---|---|
| **NCT07089992** | A Study of Pembrolizumab in People With Ultra-Rare Sarcomas | 2 | **Recruiting** | Pembrolizumab |
| **NCT06239272** | NRSTS2021 — risk-adapted study, maintenance pazopanib, limited-margin dose-escalated RT, selinexor | 1/2 | **Recruiting** | Pazopanib, selinexor, proton RT, ifosfamide, doxorubicin |
| **NCT03967834** | MIRAS — Multimodal Immune Characterization of RAre Soft Tissue Sarcoma | N/A | **Recruiting** | Observational immune profiling (explicitly includes low-grade fibromyxoid variants) |
| NCT02834013 | Nivolumab and Ipilimumab in Treating Patients With Rare Tumors | 2 | Active, not recruiting | Nivolumab + ipilimumab |
| NCT05266196 | Rollover protocol — LSD1 inhibitor seclidemstat (SP-2577) | 1/2 | Unknown | Seclidemstat |
| NCT02180867 | RT ± chemotherapy or pazopanib before surgery in NRSTS | 2/3 | Completed | RT, pazopanib, doxorubicin, ifosfamide |
| NCT03600649 | SP-2577 in relapsed/refractory Ewing or Ewing-related sarcomas | 1 | Unknown | Seclidemstat ± cyclophosphamide/topotecan |

### Supportive and rehabilitative care

**No LGFMS-specific supportive-care or rehabilitation literature was retrievable.** Needs follow from site and surgical extent (e.g. extremity function after wide excision of a thigh mass) and would be managed per general sarcoma rehabilitation practice. Flagging as a genuine gap rather than extrapolating.

### Personalised medicine

Currently limited to **diagnostic** precision — correctly separating LGFMS from SEF, hybrid tumours, YAP1::KMT2A sarcomas and MUC4-positive fibroblastoma, since these carry materially different prognoses and surveillance intensities. The NGS literature frames this as "transforming descriptive histopathological interpretations into genetically defined sarcoma entities" ([Next-Generation Sequencing Refines Diagnosis and Expands Precision Medicine Opportunities in Soft Tissue Sarcomas](https://www.mdpi.com/1422-0067/27/16/7201)). **There is no genotype-guided treatment selection in LGFMS.**

---

## 13. Prevention

### Primary prevention

**Not possible.** LGFMS arises from a sporadic somatic translocation with no identified modifiable cause. There is no vaccination, no risk-factor modification, and no behavioural intervention that reduces incidence. The one partial exception is a general oncology principle rather than an LGFMS-specific measure: **minimising unnecessary therapeutic ionising radiation**, given the documented radiation-induced cases ([PMID 34196151](https://pubmed.ncbi.nlm.nih.gov/34196151/); [PMC4812097](https://pmc.ncbi.nlm.nih.gov/articles/PMC4812097/)). Even this is weak — these are case reports, and the clinical benefit of indicated radiotherapy vastly exceeds this risk.

### Secondary prevention (early detection)

**No population screening is possible or justified** (incidence 0.18/million; no biomarker; no detectable preclinical phase). 

However, the retrieved evidence supports a *clinical-practice* form of secondary prevention with a large effect size: **ensuring correct diagnosis before the first operation.** Given that 47% are initially misdiagnosed and 32% undergo unplanned resection (Krebbekx, [PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/)), and that R1 margins triple local recurrence and significantly reduce OS, the highest-yield preventive intervention is **referral of any deep soft-tissue mass — including long-standing, painless, slow-growing ones — to a sarcoma centre for imaging and core biopsy before excision.** The long pre-diagnostic interval (median 1 year, max 34 years) means clinical suspicion must not be lowered by chronicity.

### Tertiary prevention (preventing complications in those with disease)

This is where prevention genuinely applies:
- **R0 resection** at first operation — the single most effective tertiary-preventive measure (§11).
- **Re-excision after inadequate margins** — achieved R0 in 86% of attempts (Krebbekx).
- **Structured long-term surveillance:** biannual MRI for 5 years, then annual MRI through 10 years (Krebbekx); whole-body imaging in paediatric patients (CWS, [PMID 31736251](https://pubmed.ncbi.nlm.nih.gov/31736251/)); multiple authors emphasise "prolonged radiological follow-up."
- **Patient education at discharge** — explicitly recommended by Krebbekx et al., and rationally so: with recurrences at 30 years and tumour deaths at 42 years, the patient will outlive any formal surveillance protocol and must know to report new masses or symptoms indefinitely.

### Immunization, genetic screening, counselling, public health, prophylaxis

- **Immunization:** not applicable.
- **Genetic screening / carrier screening / PGD / prenatal testing:** **not applicable** — somatic, non-heritable.
- **Genetic counselling:** **not routinely indicated for LGFMS itself.** Counselling would be driven by an independent germline finding (e.g. the DNMT3A/TBRS or MEN1 case reports, [PMID 42393583](https://pubmed.ncbi.nlm.nih.gov/42393583/); [PMC10781903](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10781903/)), not by the LGFMS diagnosis.
- **Risk stratification for prevention:** not applicable (no at-risk population identifiable in advance). Risk stratification *after* diagnosis is prognostic, not preventive (§11).
- **Public health / environmental interventions:** none applicable.
- **Prophylaxis:** no preventive medication or procedure exists.

---

## 14. Other Species / Natural Disease

**This section is almost entirely a negative result, and I want to be explicit about that rather than fill it.**

- **Taxonomy:** The only species with documented naturally occurring LGFMS is **Homo sapiens (NCBI:txid9606)**.
- **Natural disease in other species: none found.** My OMIA search for "fibromyxoid" returned **no matching entries** across 6,166 phene records ([OMIA search](https://omia.org/results/?search_type=advanced&gb_species_name=&search_term=fibromyxoid)). No naturally occurring FUS::CREB3L2-driven sarcoma in dogs, cats, horses, cattle or wildlife was retrievable. A ScienceDirect "veterinary science" topic page for LGFMS exists but, on inspection of the retrieved content, describes human disease rather than animal cases.
- **Breed / VBO identifiers:** **not applicable** — no breed predisposition exists because no animal disease is documented.
- **Veterinary relevance:** **none established.**
- **Orthologous genes:** Orthologues of *FUS* and *CREB3L2* exist across vertebrates — functional mouse work on *Bbf2h7* (the Creb3l2 orthologue) is central to understanding the gene's normal biology ([PMID 19767744](https://pubmed.ncbi.nlm.nih.gov/19767744/), §15). **However, I was unable to retrieve specific NCBI Gene IDs for the mouse/rat/zebrafish orthologues in this session** (the NCBI Gene web pages returned a reCAPTCHA interstitial), so I am not stating orthologue IDs.
- **Comparative pathology:** no cross-species comparison is possible absent naturally occurring animal disease.
- **Evolutionary conservation of mechanism:** the *CREB3L2/BBF2H7* → *SEC23A* → collagen-secretion axis is conserved and functionally demonstrated in mouse ([PMID 19767744](https://pubmed.ncbi.nlm.nih.gov/19767744/)); the UPR machinery it operates within (GO:0030968) is deeply conserved across eukaryotes. But the *oncogenic fusion* is a human somatic accident, not a conserved disease mechanism.
- **Zoonotic potential / cross-species susceptibility:** **not applicable** — LGFMS is a non-transmissible neoplasm with no infectious component.

---

## 15. Model Organisms

**The modelling landscape for LGFMS is strikingly thin, and this is itself a significant finding for a knowledge base.** The Yoshimatsu et al. paper states the problem directly: *"Presently, the role of FUS-CREB3L2 gene fusions in the unique features of LGFMS is not clear, and there is no modality to improve the clinical outcomes of patients with LGFMS… Patient-derived cancer cell lines are critical tools for cancer research. However, no cell line has been established for LGFMS"* (as of 2021) ([PMID 34535876](https://pubmed.ncbi.nlm.nih.gov/34535876/)).

### Cellular models

**NCC-LGFMS1-C1 — the only LGFMS cell line.**
- **Cellosaurus accession: CVCL_B0W9** ([Cellosaurus search](https://www.cellosaurus.org/search?query=fibromyxoid+sarcoma) — a query for "fibromyxoid sarcoma" returns exactly **one** cell line; a query for "LGFMS" returns zero hits).
- Citation: Yoshimatsu Y, Noguchi R, Sin Y, et al. "Establishment and characterization of NCC-LGFMS1-C1: a novel patient-derived cell line of low-grade fibromyxoid sarcoma." *Hum Cell*. 2021;34(6):1919-1928 ([PMID 34535876](https://pubmed.ncbi.nlm.nih.gov/34535876/), DOI 10.1007/s13577-021-00612-1).
- **Characteristics (verbatim from abstract):** *"The cells, named NCC-LGFMS1-C1, possessed the same fusion genes as their original tumor and visible copy number variations. The cells had a fibroblastic appearance, formed spheroids when they were seeded in a low-attachment dish, and exhibited constant growth and invasion. Additionally, we demonstrated the feasibility of high-throughput drug screening using these cells."*
- **Model type:** patient-derived, in vitro, human. **Applications:** drug screening, fusion-function studies, invasion assays.
- **Phenotype recapitulation:** retains the defining fusion and fibroblastic morphology — the key genotype-phenotype features. **Limitations:** a single line cannot represent inter-tumour heterogeneity; 2D/spheroid culture does not reproduce the alternating fibrous/myxoid matrix architecture, the stromal/vascular context, or — critically — the **decades-long dormancy and late metastasis** that define the clinical disease. No LGFMS organoid, PDX or iPSC model was retrievable.

**Heterologous expression systems** (the main historical workhorses):
- **NIH3T3 and HEK-293** transfected with "constructs containing full-length and truncated versions of CREB3L2 and FUS/CREB3L2," used to analyse transcriptional activity and subcellular localisation (Panagopoulos I, Möller E, Dahlén A, et al. *Genes Chromosomes Cancer*. 2007;46(2):181-191; [PMID 17117415](https://pubmed.ncbi.nlm.nih.gov/17117415/), DOI 10.1002/gcc.20395).
- **Cells stably expressing FUS-CREB3L2**, profiled by expression array against primary tumours; used to show CD24 upregulation and direct CD24 transactivation by luciferase assay (Möller et al., [PMID 21536545](https://pubmed.ncbi.nlm.nih.gov/21536545/)).
- **Live-cell super-resolution imaging systems** expressing FUS-CREB3L2, used to demonstrate LLPS-driven ER remodelling, XBP1 hijacking and de novo activation of hundreds of LGFMS-specific genes — sufficient to "reprogram the cells into an LGFMS-like status" (Wang et al., *Mol Cell*. 2025; [PMID 40273917](https://pubmed.ncbi.nlm.nih.gov/40273917/)). **This is currently the most mechanistically informative model system in the field.**

### Mammalian genetic models

**There is no FUS::CREB3L2 transgenic, knock-in or conditional mouse model of LGFMS in the retrieved literature.** My targeted search for LGFMS animal models returned only 7 PubMed records, none describing an in vivo LGFMS model. **No xenograft study of NCC-LGFMS1-C1 was retrieved.** No MGI/IMPC/KOMP LGFMS model was found.

**The one highly informative mouse is a *gene-function* model, not a disease model:**

**Bbf2h7 (Creb3l2) knockout mouse** — Saito A, Hino S, Murakami T, et al. "Regulation of endoplasmic reticulum stress response by a BBF2H7-mediated Sec23a pathway is essential for chondrogenesis." *Nat Cell Biol*. 2009;11(10):1197-204 ([PMID 19767744](https://pubmed.ncbi.nlm.nih.gov/19767744/), DOI 10.1038/ncb1962).
- **Model type:** constitutive knockout, *Mus musculus*.
- **Phenotype:** *Bbf2h7*−/− mice exhibited severe "chondrodysplasia and died by suffocation shortly after birth"; cartilage showed structural disorganisation and "abnormally expanded ER, containing aggregated type II collagen (Col2) and cartilage oligomeric matrix protein (COMP)."
- **Mechanistic rescue:** "when Sec23a was introduced to *Bbf2h7*−/− chondrocytes, the impaired transport and secretion of cartilage matrix proteins was totally restored."
- **What it models:** the *loss-of-function* biology of the wild-type partner gene — ER-to-Golgi collagen secretion via SEC23A. **What it does NOT model:** LGFMS. The fusion is a gain-of-function/neomorphic event in fibroblasts, not a loss of CREB3L2 in chondrocytes. **I flag the connection to LGFMS pathogenesis as inference** (see §6, step 8) — it establishes that CREB3L2 governs collagen secretory output, which is suggestive given LGFMS's collagen-rich matrix, but no experiment has tested this link in LGFMS.

Context for the gene family: BBF2H7 belongs to the OASIS family of ER-stress transducers — "membrane-bound bZIP transcription factors include OASIS, BBF2H7, CREBH, CREB4 and Luman" — which share structure but show "differences in activating stimuli and tissue distribution [that] indicate specialized functions" (Saito A. *Anat Sci Int*. 2014;89(1):11-20; [PMID 24242870](https://pubmed.ncbi.nlm.nih.gov/24242870/)).

### Invertebrate, zebrafish, yeast models

**None found.** No *Drosophila*, *C. elegans*, zebrafish or yeast model of LGFMS or FUS::CREB3L2 was retrievable.

### Induced models

**None found** — no drug-induced, surgically induced, or radiation-induced animal model of LGFMS, despite radiation being the one documented human environmental association.

### Model resources

- **Cellosaurus:** CVCL_B0W9 (NCC-LGFMS1-C1) — the sole entry.
- **MGI / RGD / ZFIN / FlyBase / WormBase / IMSR / EMMA / MMRRC:** no LGFMS disease model entries retrieved. MGI would hold the *Bbf2h7/Creb3l2* knockout allele as a gene-function model.
- **DepMap:** no LGFMS line in the retrieved search.

### Summary of the modelling gap

For a knowledge base, the honest summary is: **LGFMS has one cell line, no animal model, no xenograft, and no functional genomics screen.** The mechanistic advances of the last two years (phase separation, XBP1 hijacking, methylation class definition) came from heterologous expression systems and primary-tumour profiling, not from disease models. The questions that most need models — why metastasis is delayed by decades, what drives SEF-like progression on an unchanged fusion background, and whether the LLPS mechanism is druggable — are precisely the ones current models cannot address.

---

## Appendix: Consolidated ontology term suggestions

| Domain | Term | ID | Verified |
|---|---|---|---|
| Disease | low grade fibromyxoid sarcoma | **MONDO:0006272** | ✔ OLS4 |
| Disease (variant) | LGFMS with giant collagen rosettes | MONDO:0006273 | ✔ OLS4 |
| Disease | Low Grade Fibromyxoid Sarcoma | NCIT:C45202 | ✔ OLS4 |
| Disease (paediatric) | Childhood LGFMS | NCIT:C188970 | ✔ OLS4 |
| Disease (metastatic) | Metastatic LGFMS | NCIT:C223914 | ✔ OLS4 |
| Disease (recurrent) | Recurrent LGFMS | NCIT:C223918 | ✔ OLS4 |
| Cytogenetic | t(7;16)(q33;p11) | NCIT:C45206 | ✔ OLS4 |
| Molecular | FUS-CREB3L2 Fusion Protein Expression | NCIT:C45207 | ✔ OLS4 |
| Molecular | FUS-CREB3L1 Fusion Protein Expression | NCIT:C45208 | ✔ OLS4 |
| Molecular | FUS/CREB3L2 Fusion Gene | NCIT:C99283 | ✔ OLS4 |
| Phenotype | Soft tissue sarcoma | **HP:0030448** | ✔ OLS4 |
| Phenotype | Fibrosarcoma | HP:0100244 | ✔ OLS4 |
| Phenotype | Sarcoma | HP:0100242 | ✔ OLS4 |
| Phenotype | Localized soft-tissue swelling on extremity | HP:6000840 | ✔ OLS4 |
| Cell type | fibroblast | **CL:0000057** | ✔ OLS4 |
| Cell type | skin fibroblast (superficial LGFMS) | CL:0002620 | ✔ OLS4 |
| Anatomy | hindlimb stylopod (thigh) | UBERON:0000376 | ✔ OLS4 |
| Anatomy | hypodermis | UBERON:0002072 | ✔ OLS4 |
| Anatomy | subcutaneous adipose tissue | UBERON:0002190 | ✔ OLS4 |
| Anatomy | superficial fascia | UBERON:0011818 | ✔ OLS4 |
| Anatomy | lung | UBERON:0002048 | ✔ OLS4 |
| Anatomy | pleura | UBERON:0000977 | ✔ OLS4 |
| Process | ER unfolded protein response | **GO:0030968** | ✔ OLS4 |
| Process | ATF6-mediated unfolded protein response | GO:0036500 | ✔ OLS4 |
| Process | positive regulation of ER UPR | GO:1900103 | ✔ OLS4 |
| Gene | FUS | HGNC:4010 / NCBI 2521 / OMIM 137070 / UniProt P35637 | ✔ HGNC, UniProt |
| Gene | CREB3L2 | HGNC:23720 / NCBI 64764 / OMIM 608834 / UniProt Q70SY1 | ✔ HGNC, UniProt |
| Intervention | Wide Local Excision | NCIT:C94441 | ✔ OLS4 |
| Intervention | Pazopanib | NCIT:C74547 | ✔ OLS4 |
| Intervention | Trabectedin | NCIT:C1691 | ✔ OLS4 |
| Intervention | Doxorubicin | NCIT:C456 | ✔ OLS4 |
| Cell line | NCC-LGFMS1-C1 | CVCL_B0W9 | ✔ Cellosaurus |

**Not retrieved / unresolved:** Orphanet ORPHA number (site inaccessible), MeSH descriptor ID, a dedicated ICD-11 entity code, GO Cellular Component IDs for ER membrane/Golgi/nucleus, CHEBI identifiers (no disease-defining chemical entity applies to LGFMS), and NCBI Gene IDs for non-human *FUS*/*CREB3L2* orthologues.

---

## Sources

- [MONDO:0006272 — OLS4/EBI](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0006272)
- [NCIT:C45202 — OLS4/EBI](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?obo_id=NCIT:C45202)
- [Krebbekx GGJ et al., *Cancers* 2026;18(3):364 — PMID 41681837](https://pubmed.ncbi.nlm.nih.gov/41681837/) · [PMC12896792](https://pmc.ncbi.nlm.nih.gov/articles/PMC12896792/)
- [Evans HL, *Am J Clin Pathol* 1987 — PMID 3673943](https://pubmed.ncbi.nlm.nih.gov/3673943/)
- [Evans HL, *Am J Surg Pathol* 1993 — PMID 8333558](https://pubmed.ncbi.nlm.nih.gov/8333558/)
- [Evans HL, *Am J Surg Pathol* 2011 — PMID 21921785](https://pubmed.ncbi.nlm.nih.gov/21921785/)
- [Folpe AL et al., *Am J Surg Pathol* 2000 — PMID 11023096](https://pubmed.ncbi.nlm.nih.gov/11023096/)
- [Panagopoulos I et al., *Genes Chromosomes Cancer* 2004 — PMID 15139001](https://pubmed.ncbi.nlm.nih.gov/15139001/)
- [Mertens F et al., *Lab Invest* 2005 — PMID 15640831](https://pubmed.ncbi.nlm.nih.gov/15640831/)
- [Panagopoulos I et al., *Genes Chromosomes Cancer* 2007 — PMID 17117415](https://pubmed.ncbi.nlm.nih.gov/17117415/)
- [Domanski HA et al., *Cytopathology* 2009 — PMID 18637810](https://pubmed.ncbi.nlm.nih.gov/18637810/)
- [Saito A et al., *Nat Cell Biol* 2009 — PMID 19767744](https://pubmed.ncbi.nlm.nih.gov/19767744/)
- [Doyle LA et al., *Am J Surg Pathol* 2011 — PMID 21415703](https://pubmed.ncbi.nlm.nih.gov/21415703/)
- [Möller E et al., *Clin Cancer Res* 2011 — PMID 21536545](https://pubmed.ncbi.nlm.nih.gov/21536545/)
- [Rose B et al., *J Orthop Surg Res* 2011 — PMID 21406083](https://pubmed.ncbi.nlm.nih.gov/21406083/)
- [Wang WL et al., *Mod Pathol* 2012 — PMID 22388756](https://pubmed.ncbi.nlm.nih.gov/22388756/)
- [Doyle LA et al., *Am J Surg Pathol* 2012 — PMID 22982887](https://pubmed.ncbi.nlm.nih.gov/22982887/)
- [Maretty-Nielsen K et al., *Sarcoma* 2013 — PMID 23818812](https://pubmed.ncbi.nlm.nih.gov/23818812/)
- [Arbajian E et al., *Am J Surg Pathol* 2014 — PMID 24441665](https://pubmed.ncbi.nlm.nih.gov/24441665/)
- [Saito A, *Anat Sci Int* 2014 — PMID 24242870](https://pubmed.ncbi.nlm.nih.gov/24242870/)
- [Cowan ML et al., *Head Neck Pathol* 2015 — PMID 26276044](https://pubmed.ncbi.nlm.nih.gov/26276044/)
- [Chien YC et al., *Ann Clin Lab Sci* 2016 — PMID 26927350](https://pubmed.ncbi.nlm.nih.gov/26927350/)
- [Scheer M et al., *Pediatr Blood Cancer* 2020 — PMID 31736251](https://pubmed.ncbi.nlm.nih.gov/31736251/)
- [Puls F et al., *Am J Surg Pathol* 2020 — PMID 31913156](https://pubmed.ncbi.nlm.nih.gov/31913156/)
- [Chivchibashi DL et al., *Folia Med* 2021 — PMID 34196151](https://pubmed.ncbi.nlm.nih.gov/34196151/)
- [Yoshimatsu Y et al., *Hum Cell* 2021 — PMID 34535876](https://pubmed.ncbi.nlm.nih.gov/34535876/)
- [Ronen S et al., *J Cutan Pathol* 2023 — PMID 36074249](https://pubmed.ncbi.nlm.nih.gov/36074249/) · [PMC10091772](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091772/)
- [Blay JY et al., *Eur J Cancer* 2024;196:113454 — PMID 38008029](https://pubmed.ncbi.nlm.nih.gov/38008029/) · [EJC fulltext](https://www.ejcancer.com/article/S0959-8049(23)00756-6/fulltext)
- [Giani C et al., *ESMO Open* 2024;9(9):103689 — PMID 39265219](https://pubmed.ncbi.nlm.nih.gov/39265219/) · [PMC11416581](https://pmc.ncbi.nlm.nih.gov/articles/PMC11416581)
- [Zhang L et al., *Diagn Pathol* 2024 — PMID 38347522](https://pubmed.ncbi.nlm.nih.gov/38347522/) · [PMC10860237](https://pmc.ncbi.nlm.nih.gov/articles/PMC10860237/)
- [Wang X et al., *Mol Cell* 2025;85(9):1852-1867 — PMID 40273917](https://pubmed.ncbi.nlm.nih.gov/40273917/) · [Cell fulltext](https://www.cell.com/molecular-cell/fulltext/S1097-2765(25)00304-1?rss=yes)
- [Warmke LM et al., *Virchows Arch* 2025 — PMID 39641785](https://pubmed.ncbi.nlm.nih.gov/39641785/)
- [Repetto F et al., *Am J Surg Pathol* 2025 — PMID 40548388](https://pubmed.ncbi.nlm.nih.gov/40548388/)
- [Castanheira B et al., *Front Oncol* 2026 — PMID 42959078](https://pubmed.ncbi.nlm.nih.gov/42959078/) · [PMC13716661](https://pmc.ncbi.nlm.nih.gov/articles/PMC13716661)
- [Diniz Guerra Braz L et al., *BMC Pediatr* 2026 — PMID 42393583](https://pubmed.ncbi.nlm.nih.gov/42393583/)
- [Sarcoma DNA Methylation Classifier utility, *Am J Surg Pathol* 2024 — PMC10842611](https://pmc.ncbi.nlm.nih.gov/articles/PMC10842611/)
- [Comprehensive NGS reveals vulvar LGFMS missed by morphology — PMC10824949](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824949/)
- [HGNC REST — FUS](https://rest.genenames.org/fetch/symbol/FUS) · [HGNC REST — CREB3L2](https://rest.genenames.org/fetch/symbol/CREB3L2)
- [UniProt P35637 (FUS)](https://rest.uniprot.org/uniprotkb/P35637.txt) · [UniProt Q70SY1 (CREB3L2)](https://rest.uniprot.org/uniprotkb/Q70SY1.txt)
- [Cellosaurus — fibromyxoid sarcoma cell lines](https://www.cellosaurus.org/search?query=fibromyxoid+sarcoma)
- [ClinicalTrials.gov API — fibromyxoid sarcoma studies](https://clinicaltrials.gov/api/v2/studies?query.cond=fibromyxoid+sarcoma)
- [ESMO–EURACAN–GENTURIS Soft tissue and visceral sarcomas CPG, *Ann Oncol*](https://www.annalsofoncology.org/article/S0923-7534(21)02184-0/fulltext)
- [WHO Classification of Tumours, 5th ed. — soft tissue and bone](https://aaot.org.ar/_docs/pdfs/who-classification.pdf)
- [Atlas of Genetics and Cytogenetics in Oncology — LGFMS](https://atlasgeneticsoncology.org/solid-tumor/5185/soft-tissues-low-grade-fibromyxoid-sarcoma) *(page returned 403; cited via search extraction only)*
- [Radiopaedia — Low-grade fibromyxoid sarcoma](https://radiopaedia.org/articles/low-grade-fibromyxoid-sarcoma?lang=us) *(page returned 402; cited via search extraction only)*
- [Chamberlain F et al., *In Vivo* — LGFMS treatment outcomes and efficacy of chemotherapy](https://doi.org/10.21873/invivo.11766)
- [OMIA search — fibromyxoid (no entries)](https://omia.org/results/?search_type=advanced&gb_species_name=&search_term=fibromyxoid)
- [NHS South East Genomics — LGFMS test entry](https://southeastgenomics.nhs.uk/tool/low-grade-fibromyxoid-sarcoma/)
- [MyPathologyReport — Low-Grade Fibromyxoid Sarcoma](https://www.mypathologyreport.ca/diagnosis-library/low-grade-fibromyxoid-sarcoma/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 73 |
| Resolved | 73 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 29 |
| Quoted claims found in source | 19 |
| Quoted claims **not** found in source | 10 |
| Quoted claims with nothing to check against | 4 |
| References weighed for topical relevance | 73 |
| On topic | 50 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

8 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:21406083`: "no correlation emerged between translocation status and short-to-medium term clinical outcomes"
  - closest text in source: "We conclude therefore that RT-PCR and FISH analysis for the FUS-CREB3L2 gene rearrangement are useful tools for confirming the diagnosis of LGFMS, but have no role in predicting the clinical outcome in the short and medium-term for such cases"
- `PMID:38347522` *(abstract only)*: "the first to report the mutation of KMT2B gene in MUC4 diffusely positive low-grade fibromyxoid sarcoma"
  - closest text in source: "BACKGROUND: Low-grade Fibromyxoid Sarcoma(LGFM)is a rare fibrosarcoma, which mainly occurs in young people and is mostly seen in the trunk and limbs"
- `DOI:10.1186/s13000-024-01458-5` *(abstract only)*: "the first to report the mutation of KMT2B gene in MUC4 diffusely positive low-grade fibromyxoid sarcoma"
  - closest text in source: "Abstract Background Low-grade Fibromyxoid Sarcoma(LGFM)is a rare fibrosarcoma, which mainly occurs in young people and is mostly seen in the trunk and limbs"
- `PMC:PMC10842611` *(abstract only)*: "gave a high match with all three low-grade fibromyxoid sarcomas, and matches were specific"
  - closest text in source: "The classifier had high sensitivity and specificity for fusion sarcomas: Ewing, synovial, CIC -rearranged, and BCOR -rearranged"
- `PMID:24441665` *(abstract only)*: "All five LGFMS cases progressing to SEF retained FUS-CREB3L2 fusion transcripts"
  - closest text in source: "All 5 cases of LGFMS with progression to SEF morphology or hybrid features had FUS-CREB3L2 fusion transcripts"
- `PMID:11023096` *(abstract only)*: "LGFMS may occur more often in the pediatric population … than previously thought"
  - closest text in source: "LGFMS may occur more often in the pediatric population and show a much wider histologic spectrum than previously thought"
- `PMID:21921785` *(abstract only)*: "after 3 to 42 years (median, 15 y)"
  - closest text in source: "Fourteen patients died of tumor after 3 (this patient's tumor became dedifferentiated) to 42 years (median, 15 y)"
- `PMID:36074249` *(abstract only)*: "potentially improved prognosis compared to deep-seated variants"
  - closest text in source: "CONCLUSIONS: Compared to conventional deep-seated counterparts, superficial LGFMS is more likely to occur in the extremities of children and young adults and may have a better clinical outcome"
- `PMID:21406083`: "no correlation emerged between translocation status and short-to-medium term clinical outcomes"
  - closest text in source: "We conclude therefore that RT-PCR and FISH analysis for the FUS-CREB3L2 gene rearrangement are useful tools for confirming the diagnosis of LGFMS, but have no role in predicting the clinical outcome in the short and medium-term for such cases"
- `PMID:40273917` *(abstract only)*: "reprogram the cells into an LGFMS-like status"
  - closest text in source: "We further reveal the underlying mechanisms of how FUS-CREB3L2 transduces its tumorigenic signals and aberrant LLPS effects from the ER membrane into the nucleus autonomously, which activates hundreds of LGFMS-specific genes de novo compared with CREB3L2, thus sufficiently reprogramming the cells into an LGFMS-like status."

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:24242870` (4 mentions) - Physiological functions of endoplasmic reticulum stress transducer OASIS in central nervous system.
  - shared terms: cell, tissue

Weighed against this report's own most characteristic terms: `lgfm`, `sarcoma`, `krebbekx`, `fus`, `fusion`, `tumour`, `gene`, `creb3l2`, `year`, `disease`, `cell`, `fibromyxoid`, `serie`, `patient`, `variant`, `low-grade`, `tissue`, `diagnosis`, `pooled`, `documented`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1093/ajcp/88.5.615`: "two deceptively benign-appearing, unclassifiable but very similar fibromyxoid sarcomas characterized histologically by bland, innocuous-appearing fibroblastic cells and a swirling, whorled growth pattern"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1007/s00428-024-03995-2`: "DNA methylation analysis further showed that YAP1::KMT2A-rearranged sarcomas formed a distinct cluster, which was clearly separate from both conventional SEF and low-grade fibromyxoid sarcoma (LGFMS)"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1097/PAS.0000000000000158`: "All five LGFMS cases progressing to SEF retained FUS-CREB3L2 fusion transcripts"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.21873/invivo.11766`: "Conventional systemic therapies have limited efficacy in LGFMS with no significant difference in median time from presentation to death compared to those treated without systemic treatment for recurrent or advanced disease"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 34 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 31 |
| Terms named correctly | 18 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 10 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0006272` (10 mentions) - the report calls it "if available", "low grade fibromyxoid sarcoma", "OLS4/EBI"; MONDO calls it **low grade fibromyxoid sarcoma**
- `NCIT:C45202` (9 mentions) - the report calls it "Low Grade Fibromyxoid Sarcoma", "OLS4/EBI"; NCIT calls it **Low Grade Fibromyxoid Sarcoma**
- `UBERON:0000376` (2 mentions) - the report calls it "hindlimb stylopod ("the part of the hindlimb between pelvis and the knee")", "hindlimb stylopod (thigh)"; UBERON calls it **hindlimb stylopod**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0006273` (2 mentions) - the report calls it "LGFMS with giant collagen rosettes"; MONDO calls it **low grade fibromyxoid sarcoma with giant collagen rosettes**
- `NCIT:C188970` (2 mentions) - the report calls it "Childhood Low Grade Fibromyxoid Sarcoma", "Childhood LGFMS"; NCIT calls it **Childhood Low Grade Fibromyxoid Sarcoma**
- `NCIT:C223914` (2 mentions) - the report calls it "Metastatic Low Grade Fibromyxoid Sarcoma", "Metastatic LGFMS"; NCIT calls it **Metastatic Low Grade Fibromyxoid Sarcoma**
- `NCIT:C223918` (2 mentions) - the report calls it "Recurrent Low Grade Fibromyxoid Sarcoma", "Recurrent LGFMS"; NCIT calls it **Recurrent Low Grade Fibromyxoid Sarcoma**
- `GO:0030968` (4 mentions) - the report calls it "ER unfolded protein response"; GO calls it **endoplasmic reticulum unfolded protein response**, and lists "ER unfolded protein response" among its other names
- `GO:1900103` (2 mentions) - the report calls it "positive regulation of ER UPR"; GO calls it **positive regulation of endoplasmic reticulum unfolded protein response**, and lists "positive regulation of erUPR" among its other names
- `CL:0000057` (3 mentions) - the report calls it "fibroblast", "Cell population:** **fibroblast"; CL calls it **fibroblast**
- `CL:0002620` (2 mentions) - the report calls it "skin fibroblast** may apply", "skin fibroblast (superficial LGFMS)"; CL calls it **skin fibroblast**
- `NCIT:C94441` (3 mentions) - the report calls it "Wide local excision aiming at R0 margins", "Wide Local Excision"; NCIT calls it **Wide Local Excision**
- `NCIT:C456` (2 mentions) - the report calls it "Doxorubicin / anthracyclines", "Doxorubicin"; NCIT calls it **Doxorubicin**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0006272` - called "if available", "low grade fibromyxoid sarcoma", "OLS4/EBI"
- `NCIT:C45202` - called "Low Grade Fibromyxoid Sarcoma", "OLS4/EBI"
- `NCIT:C188970` - called "Childhood Low Grade Fibromyxoid Sarcoma", "Childhood LGFMS"
- `NCIT:C223914` - called "Metastatic Low Grade Fibromyxoid Sarcoma", "Metastatic LGFMS"
- `NCIT:C223918` - called "Recurrent Low Grade Fibromyxoid Sarcoma", "Recurrent LGFMS"
- `CL:0000057` - called "fibroblast", "Cell population:** **fibroblast"
- `CL:0002620` - called "skin fibroblast** may apply", "skin fibroblast (superficial LGFMS)"
- `UBERON:0000376` - called "hindlimb stylopod ("the part of the hindlimb between pelvis and the knee")", "hindlimb stylopod (thigh)"
- `NCIT:C94441` - called "Wide local excision aiming at R0 margins", "Wide Local Excision"
- `NCIT:C456` - called "Doxorubicin / anthracyclines", "Doxorubicin"
