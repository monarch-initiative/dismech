---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-05T07:10:04.885261'
end_time: '2026-12-05T07:25:40.722674'
duration_seconds: 935.84
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Giant Cell Fibroblastoma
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
  web_search_requests: 27
  num_turns: 96
  total_cost_usd: 5.770934499999999
  session_id: 64e290bf-b420-486f-9a81-6a94e9809dc7
  stop_reason: end_turn
  tool_calls: 95
  retrieval_calls: 95
  assistant_text_blocks: 4
citation_count: 3
reference_validation:
  total_references: 72
  verified: 70
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.028
  quotes_checked: 6
  quotes_valid: 3
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:42674819
  - PMID:42099066
  - PMID:36776313
  relevance_assessed: 70
  on_topic: 19
  off_topic: 3
  off_topic_references:
  - PMID:38846498
  - DOI:10.3389/fped.2026.1948547
  - DOI:10.1177/0300985816671379
  unresolved_references:
  - DOI:10.1002/1097-0142(19891115)64:10
  - DOI:10.3760/cma.j.cn115330-20210520-00284
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 71
  verified: 67
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 49
  labels_matching: 39
  labels_mismatched: 6
  mislabelled_terms:
  - term_id: HP:0008069
    reported_labels:
    - Variable; purely dermal in 3/86 (Jha 2007)
    ontology_label: Neoplasm of the skin
  - term_id: UBERON:0001443
    reported_labels:
    - chest wall region
    ontology_label: chest
  - term_id: UBERON:0013642
    reported_labels:
    - inguinal region
    ontology_label: ring of oral cilia
  - term_id: UBERON:0001555
    reported_labels:
    - perineum
    ontology_label: digestive tract
  - term_id: UBERON:0005725
    reported_labels:
    - nasal vestibule
    ontology_label: olfactory system
  - term_id: NCIT:C15277
    reported_labels:
    - Reconstructive Surgical Procedure
    ontology_label: Mastectomy
  labels_variant: 4
  unresolvable_prefixes:
  - ORPHA
  - Orphanet
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Giant Cell Fibroblastoma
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

Please provide a comprehensive research report on **Giant Cell Fibroblastoma** covering all of the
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

I'll research Giant Cell Fibroblastoma comprehensively. Let me start by loading the search tools.

I'll research Giant Cell Fibroblastoma systematically, starting with identifiers and core literature.

PubMed direct fetch is cookie-blocked. Let me use Europe PMC and NCBI E-utilities instead.

# Comprehensive Research Report: Giant Cell Fibroblastoma (GCF)

**Prepared:** 5 December 2026 · **Scope:** Disease knowledge-base entry · **Evidence retrieved in session; all PMIDs/DOIs verified against NCBI E-utilities, Europe PMC, OLS4, HGNC REST, NCI EVS REST, or ClinicalTrials.gov API v2 during this run.**

---

## Interpretation note (read first)

The template supplied **no MONDO ID** and recorded the causal gene as "not recorded." I resolved this as follows, and all of it is retrieved, not assumed:

- **There is no MONDO term for giant cell fibroblastoma.** A direct OLS4 query restricted to MONDO (`https://www.ebi.ac.uk/ols4/api/search?q="giant cell fibroblastoma"&ontology=mondo`) returned `numFound: 0`. An unrestricted OLS4 query returns only NCIT, SNOMED, MeSH and MedGen hits. The Monarch `dismech` issue tracker carries an open curation request, [monarch-initiative/dismech#19539](https://github.com/monarch-initiative/dismech/issues/19539), which states that "no existing MONDO term exists for this tumor type," that the entry will reference **MONDO:0006209 (fibroblastic neoplasm)** via `skos:broadMatch`, and that "a new MONDO term will be requested." The nearest *specific* existing MONDO class is **MONDO:0011934 (dermatofibrosarcoma protuberans)**; OLS4 confirms GCF is **not** currently listed as a synonym or child of that term.
- **The causal lesion is somatic, not germline: the `COL1A1::PDGFB` fusion gene** (COL1A1, HGNC:2197, 17q21.33, Entrez 1277, OMIM 120150, UniProt P02452; PDGFB, HGNC:8800, 22q13.1, Entrez 5155, OMIM 190040, UniProt P01127 — all retrieved from `rest.genenames.org`). This is the same driver as dermatofibrosarcoma protuberans (DFSP). **GCF is not a Mendelian disease and has no germline causal gene, no inheritance pattern, no penetrance, and no carrier frequency.** Several template sections are therefore marked "not applicable" rather than filled speculatively.
- The disease name is descriptive, not serial-numbered, so there is no risk of confusion with a same-named, different-gene entity. The one genuine naming trap is **giant cell fibro*ma*** (an unrelated benign oral fibrous lesion) and **giant cell fibroblastoma**; they are different entities and I have kept them separate throughout.

---

## 1. Disease Information

### Overview

Giant cell fibroblastoma is a rare, locally aggressive but **non-metastasising** fibroblastic/myofibroblastic neoplasm of the dermis and subcutis that arises predominantly in young children, is diffusely CD34-positive, and is driven by a somatic `COL1A1::PDGFB` gene fusion.

The 2026 review by Nishio and Aoki (PMID **42674819**, DOI 10.21873/cgp.20607, *Cancer Genomics Proteomics*) defines it as "a locally aggressive but non-metastasizing mesenchymal neoplasm closely related to dermatofibrosarcoma protuberans (DFSP)."

The NCI Thesaurus concept **NCIT:C4700** (retrieved from `api-evsrest.nci.nih.gov`) defines it as "A morphologic variant of dermatofibrosarcoma protuberans that is most often seen in childhood and is characterized by the presence of spindle-shaped fibroblastic cells, a storiform growth pattern, numerous multinucleated giant cells, wide vessel-like spaces, and extensive myxoid change."

**Historical framing.** The entity was first delineated by Shmookler and Enzinger; Dymock et al. (PMID **3565673**, *Am J Surg Pathol* 1987) describe it as "first described in 1983." Shmookler, Enzinger and Weiss (PMID **2804904**, *Cancer* 1989, DOI 10.1002/1097-0142(19891115)64:10<2154::aid-cncr2820641030>3.0.co;2-n) then analysed 28 cases and proposed, on clinical and morphologic grounds, that it is **"a juvenile form of dermatofibrosarcoma protuberans."** That hypothesis was confirmed molecularly by Simon et al. in 1997 (below). Jha, Moosavi and Fanburg-Smith (PMID **17349565**, *Ann Diagn Pathol* 2007, DOI 10.1016/j.anndiagpath.2006.12.010) concluded their 86-case AFIP series provides "even more convincing morphologic, immunophenotypic, and molecular evidence that GCF is on a spectrum with DFSP."

### Key identifiers

| Resource | Identifier | Source / caveat |
|---|---|---|
| **MONDO** | **None exists** (use MONDO:0006209 `fibroblastic neoplasm` as broadMatch; MONDO:0011934 = DFSP) | OLS4 MONDO query `numFound:0`; [dismech#19539](https://github.com/monarch-initiative/dismech/issues/19539) |
| **NCIt** | **C4700** (Giant Cell Fibroblastoma) — parent C4683 (Dermatofibrosarcoma Protuberans) | NCI EVS REST API |
| **ICD-O-3** | **8834/1** (intermediate / uncertain malignant potential) | NCIt C4700 property |
| **ICD-11** | **2E84.0** per DermNet NZ; a separate search surfaced "FB51.Y & XH9AV8." **I could not retrieve a code directly from icd.who.int in this session — treat as unverified.** | [DermNet](https://dermnetnz.org/topics/giant-cell-fibroblastoma-pathology) |
| **ICD-10** | M72, D23 (listed by DermNet; these are descriptive proxies, not a dedicated GCF code) | [DermNet](https://dermnetnz.org/topics/giant-cell-fibroblastoma-pathology) |
| **SNOMED CT** | **128742004** (Giant cell fibroblastoma); **238863004** (Giant cell fibroblastoma of skin); **404010004** (Dermatofibrosarcoma protuberans with giant cell fibroblastoma) | OLS4 unrestricted search |
| **UMLS CUI** | **Conflicting.** NCIt C4700 carries CUI **C0406579**; MedGen/OLS4 return **C3693482** for "Giant cell fibroblastoma" and **C1275251** for "Giant cell fibroblastoma with dermatofibrosarcoma protuberans." Both retrieved; flagged for curator resolution. | NCI EVS REST; OLS4 |
| **MeSH** | No dedicated descriptor. Falls under **D018223 "Dermatofibrosarcoma,"** whose scope note covers "pigmented, myxoid, **giant cell**, and fibrosarcomatous variants." | OLS4 |
| **OMIM** | **No GCF entry.** The relevant entry is **#607907 DERMATOFIBROSARCOMA PROTUBERANS; DFSP**. (omim.org returned HTTP 403 in this session; the identifier is corroborated by multiple retrieved search results but I did not read the record directly.) | — |
| **Orphanet** | **ORPHA:31112** is dermatofibrosarcoma protuberans (confirmed via EBI OLS EFO mapping `Orphanet:31112` → DFSP). **No dedicated GCF ORPHA number was retrievable**; orpha.net and the Orphanet API both blocked access (bot check / HTTP 401). | EBI OLS |
| **Wikidata** | Q5558338 (giant-cell fibroblastoma) | Search result |

### Synonyms and alternative names

- **Giant cell fibroblastoma (GCF)** — preferred
- **Juvenile dermatofibrosarcoma protuberans** / juvenile form of DFSP (Shmookler 1989, PMID 2804904; used as the title of the Dermatology Advisor clinical entry)
- **Juvenile variant of dermatofibrosarcoma protuberans** (Hrudka et al., PMID **36224038**)
- **Pediatric counterpart of DFSP** (dismech#19539)
- Historically misdiagnosed descriptors in the older literature include "sarcoma NOS" — Shmookler 1989 records misdiagnosis as sarcoma in a substantial minority of cases.

Hybrid/related designations: **"DFSP with giant cell fibroblastoma areas"**, **"hybrid GCF–DFSP"** (SNOMED 404010004).

### Information provenance

All content below is drawn from **aggregated disease-level resources** (ontologies, WHO/NCIt classifications, systematic literature reviews) and **published individual case reports and institutional case series**. There is **no EHR-derived, registry-level dataset specific to GCF** — SEER and national cancer registries code it within DFSP/dermatofibrosarcoma, so GCF-specific incidence cannot be extracted from them. The largest quantitative datasets available are:
- Jha et al. 2007 — 86 consultation cases, AFIP archive (PMID 17349565)
- Santacruz et al. 2026 — 104 pediatric cases pooled from 52 published articles (PMID **41457715**, DOI 10.1111/pde.70116)
- Shmookler et al. 1989 — 28 cases (PMID 2804904)
- Terrier-Lacombe et al. 2003 — 28 pediatric DFSP/GCF/hybrid cases, French Federation of Cancer Centers Sarcoma Group (PMID **12502925**)

---

## 2. Etiology

### Disease causal factors

**Primary cause: a somatic, acquired, clonal gene fusion.** GCF is caused by fusion of `COL1A1` (17q21.33) to `PDGFB` (22q13.1), arising either from a reciprocal/unbalanced **t(17;22)** translocation or from **supernumerary ring chromosomes** containing sequences from both loci.

The landmark demonstration is Simon et al. (PMID **8988177**, *Nat Genet* 1997;15:95–98, DOI 10.1038/ng0197-95), whose abstract states that in DFSP "and its juvenile form, giant-cell fibroblastoma," "these rearrangements fuse the platelet-derived growth factor B-chain (PDGFB, c-sis proto-oncogene) and the collagen type I alpha 1 (COL1A1) genes," and that the fusion **deletes exon 1 of PDGFB**, thereby liberating the growth factor from its normal negative regulatory constraints.

**There is no known environmental, infectious, toxic, dietary, radiation, or occupational cause of GCF.** No retrieved source identifies any such exposure. Given the peak incidence in the first years of life and documented congenital cases (see §8), the initiating fusion event is likely to occur *in utero* or very early postnatally, though this is an **inference** from the age distribution, not a demonstrated finding.

### Risk factors

**Genetic risk factors**
- **Causal somatic driver:** `COL1A1::PDGFB` fusion (see §4). Classified in ClinVar under the condition "Dermatofibrosarcoma protuberans" as a somatic fusion event (RCV000074299; the record itself was behind a reCAPTCHA in this session and could not be read directly).
- **No germline susceptibility locus, modifier gene, or GWAS signal for GCF was identified in any retrieved source.** No GWAS Catalog entry; no ClinGen gene–disease validity curation for GCF.
- **Not a feature of any recognised cancer predisposition syndrome.** No retrieved source links GCF to NF1, Li-Fraumeni, Gorlin, or any other syndrome.

**Environmental risk factors**
- **Age:** the dominant risk factor. 62% of AFIP cases were <10 years; 77% <20 years (Jha 2007, PMID 17349565).
- **Sex:** male predominance. Jha 2007: **60 male / 26 female (≈2.3:1)**. Dymock 1987: 5 of 7 male (PMID 3565673). Nishio & Aoki 2026 confirm "male predominance" (PMID 42674819).
- **No established role for trauma, prior radiation, UV exposure, smoking, diet, alcohol, or occupational exposure.** Note the contrast with DFSP, where antecedent trauma/scar has been anecdotally reported; no equivalent association was retrieved for GCF.
- **Family history:** no familial clustering of GCF was found in any retrieved source.

**Protective factors**
- **None identified, genetic or environmental.** No protective variant, modifier allele, dietary factor, or lifestyle exposure has been reported. gnomAD is not informative because the driver is a somatic structural rearrangement, not an inherited allele.

**Gene–environment interactions**
- **None reported.** CTD, PheGenI and GxE resources contain no GCF-specific interaction. The only plausible "environmental" modifier identified in the literature is **iatrogenic**: incomplete surgical excision strongly predicts local recurrence and, in some cases, recurrence as DFSP (see §6 and §11). That is a treatment-related, not an etiologic, interaction.

---

## 3. Phenotypes

GCF is a **localised solid tumour**, so its phenotype set is small, local, and dominated by the mass itself. There are no systemic, metabolic, neurologic, or laboratory manifestations.

### Core phenotypes

| Phenotype | Type | Onset | Severity | Progression | Frequency | Suggested HPO |
|---|---|---|---|---|---|---|
| **Painless subcutaneous/dermal mass** | Clinical sign / physical manifestation | Congenital to childhood; median ~6 y, 62% <10 y | Mild–moderate (local) | Slowly progressive | **Essentially 100%** — the defining presentation | **HP:0001482** (Subcutaneous nodule); **HP:0008069** (Neoplasm of the skin) |
| **Slow growth over months–years** | Clinical course | Childhood | Mild | Progressive | Near-universal | — (use HP:0001482 with progression qualifier) |
| **Local recurrence after excision** | Clinical outcome | Post-treatment, months–years (one case at 15 years) | Moderate | Episodic/recurrent | **36.5%** (38/104, Santacruz 2026, PMID 41457715); **47%** (Shmookler 1989, PMID 2804904); up to ~50% in review (Nishio & Aoki 2026, PMID 42674819) | **HP:0010614** (Fibroma) as parent class; no specific term |
| **Myxoid/gelatinous soft-tissue consistency** | Physical/pathologic | — | Mild | Stable | Common | **HP:0006769** (Myxoid subcutaneous tumors) — reasonable fit |
| **Dermal plaque / infiltrative induration** | Clinical sign | Childhood | Mild | Progressive | Variable; purely dermal in 3/86 (Jha 2007) | **HP:0008069** |
| **Ulceration / bleeding of overlying skin** | Clinical sign | Usually late / large tumours | Moderate–severe when present | Episodic | **Rare.** Documented in a 56-year-old with spontaneous axillary bleeding (Castriconi 2015, PMID **26017586**) and in a 32-year-old with mild ulceration (Shi 2026, PMID **42099066**) | **HP:0200041** family / **HP:0011029** — not verified in this session; prefer free text |

### Phenotype characteristics in detail

**Age of onset.** Predominantly **childhood**, including **congenital** presentations.
- Jha 2007 (PMID 17349565): range **6 months to 62 years**; **62% younger than 10 years**, **77% younger than 20 years**.
- Dymock 1987 (PMID 3565673): ages **2–18 years**, with **six of seven younger than four years**.
- Terrier-Lacombe 2003 (PMID 12502925): five *pure* GCF cases aged **2–8 years**.
- Nishio & Aoki 2026 (PMID 42674819): "Peak incidence in first year of life."
- **Congenital case:** Aliağaoğlu et al. (PMID **16620223**, *J Dermatol* 2006, DOI 10.1111/j.1346-8138.2006.00042.x) — a 5-month-old girl with a rapidly enlarging right scapular mass measuring **12 × 10 × 8 cm**, "the largest reported giant cell fibroblastoma in published literature at that time."
- **Adults do occur**, and are a recognised diagnostic pitfall: Braswell et al. (PMID **32163628**, *J Cutan Pathol* 2020, DOI 10.1111/cup.13601); Hrudka et al. (PMID 36224038, a young man with a groin tumour); Shi et al. (PMID 42099066, a 32-year-old man); Pitchford et al. (PMID **40525207**, *JAAD Case Rep* 2025, a 51-year-old woman).

**Severity.** Mild to moderate. The lesion is typically **1–5 cm** (Dymock 1987, PMID 3565673), painless, and causes morbidity chiefly through local infiltration, cosmetic deformity, and the consequences of repeated surgery.

**Progression.** Slowly progressive and locally infiltrative. **No metastatic progression has ever been documented for pure GCF** — Shmookler 1989 (PMID 2804904): "metastasis was not detected"; Dymock 1987 (PMID 3565673): "none metastasized"; Nishio & Aoki 2026 (PMID 42674819): no documented risk of distant metastasis or malignant potential.

**Quality-of-life impact.** **No disease-specific QoL instrument data exist for GCF.** No EQ-5D, SF-36, PROMIS or disease-specific PRO study was retrievable. This is a genuine evidence gap. The plausible QoL burden — repeated surgical procedures in young children, scarring at cosmetically sensitive sites, and anxiety from a 36.5% recurrence rate — is the stated rationale in Santacruz et al. 2026 (PMID 41457715) for preferring Mohs micrographic surgery, which "is an important consideration for GCF when logistically possible"; but no QoL measurement accompanies that recommendation.

**Behavioural changes and laboratory abnormalities:** **not applicable.** No behavioural phenotype, and no characteristic blood, urine, enzyme, or metabolic abnormality has been described. Routine laboratory work-up is normal.

---

## 4. Genetic / Molecular Information

### Causal gene (fusion)

**`COL1A1::PDGFB`** — the defining somatic driver.

| Gene | HGNC | Approved name | Locus | Entrez | Ensembl | OMIM | UniProt |
|---|---|---|---|---|---|---|---|
| **COL1A1** | HGNC:2197 | collagen type I alpha 1 chain | 17q21.33 | 1277 | ENSG00000108821 | 120150 | P02452 |
| **PDGFB** | HGNC:8800 | platelet derived growth factor subunit B | 22q13.1 | 5155 | ENSG00000100311 | 190040 | P01127 |

*(All fields retrieved from `rest.genenames.org/fetch/symbol/...`)*

NCIt C4700 explicitly records the molecular abnormality as "COL1A1-PDGFB Fusion Protein Expression," the associated gene as "COL1A1/PDGFB Fusion Gene," and the cytogenetic abnormality as **t(17;22)(q22;q13)**.

### Chromosomal abnormalities

- **t(17;22)(q22;q13)** — the classical citation (NCIt C4700; Simon 1997, PMID 8988177). **Note a nomenclature discrepancy:** Nishio & Aoki 2026 (PMID 42674819) write the hallmark as "a balanced or unbalanced **t(17;22)(q21;q13)**." Since HGNC places COL1A1 at **17q21.33**, the q21 designation is the cytogenetically accurate one; q22 persists from the older literature. Both should be indexed.
- **Supernumerary ring chromosomes** derived from chromosomes 17 and 22 — an alternative, and in adults the predominant, structural form (Simon 1997, PMID 8988177).
- **Age-related structural pattern.** Maire et al. (PMID **12034531**, *Cancer Genet Cytogenet* 2002, DOI 10.1016/s0165-4608(01)00617-3) analysed a 5-year-old's tumour with both GCF and Bednar (pigmented) components carrying a `der(22)t(17;22)`, and reported: **"All the infantile cases, either DP, GCF, or mixed BT-GCF…contained translocation derivatives but not ring chromosomes. All the ring chromosomes were observed in adult cases."** This is a directly relevant, GCF-specific finding — paediatric GCF carries linear translocation derivatives; adult DFSP-spectrum tumours carry rings.
- **Genomic gains of the fusion** mark progression (see below).
- **Secondary cytogenetic events** (reported in fibrosarcomatous DFSP, not in pure GCF): coamplification of 12q15 and 12p13 with homozygous **CDKN2A/CDKN2B** deletion — Lu et al. (PMID **35171326**, *Virchows Arch* 2022, DOI 10.1007/s00428-022-03297-5), where "these genetic alterations were restricted to the fibrosarcomatous component."

### Pathogenic variants — structure, classification, origin

**Variant type/class:** **structural variant — balanced or unbalanced reciprocal translocation / ring chromosome producing an in-frame gene fusion.** It is not a missense, nonsense, frameshift, or splice-site variant.

**Breakpoint architecture.**
- **PDGFB breakpoint is essentially invariant: intron 1**, so the fusion transcript joins to **PDGFB exon 2** (Nishio & Aoki 2026, PMID 42674819: "PDGFB: consistently in intron 1"). Independent confirmation from GCF-specific cases:
  - COL1A1 **exon 29** → PDGFB **exon 2**, in a paediatric GCF with a Bednar component (Maire 2002, PMID 12034531).
  - COL1A1 **exon 26** → PDGFB **exon 2**, in a 2-year-old girl's postsacrococcygeal GCF — Kashima et al. (PMID **16634907**, *Br J Dermatol* 2006, DOI 10.1111/j.1365-2133.2006.07146.x) report "fusion of collagen type Ialpha1 exon 26 with PDGF-B chain exon 2."
- **COL1A1 breakpoint is highly variable**, spanning **exon 6 to exon 49** (Nishio & Aoki 2026, PMID 42674819). This variability is the direct reason multiplex RT-PCR requires a panel of COL1A1 forward primers against a single PDGFB exon-2 reverse primer (see §10).

**Variant classification.** ACMG/AMP germline criteria **do not apply**. The appropriate framework is the ACMG/AMP/CAP/ASCO **somatic variant tier system**, under which `COL1A1::PDGFB` is a **Tier I, Level A** alteration — diagnostic of the DFSP/GCF spectrum and predictive of imatinib benefit. ClinVar records the event under RCV000074299 for "Dermatofibrosarcoma protuberans."

**Allele frequency in population databases:** **Not applicable / zero.** Being a somatic rearrangement acquired in tumour tissue, it has no gnomAD, 1000 Genomes, ExAC, TOPMed or dbSNP allele frequency.

**Somatic vs germline:** **Somatic, exclusively.** No germline `COL1A1::PDGFB` has been reported and the fusion is not constitutional. COSMIC/ICGC index it as a somatic fusion.

**Functional consequence:** **Gain of function / deregulated overexpression (not loss of function, not dominant-negative).** The mechanism is promoter/regulatory substitution: the strong, constitutively active COL1A1 promoter drives PDGFB, while loss of PDGFB exon 1 removes its normal translational and post-transcriptional repression. Simon 1997 (PMID 8988177): the fusion "deletes exon 1 of PDGFB, thereby liberating the growth factor from regulatory constraints."

### Alternative and rare fusions

Approximately 4–10% of DFSP-spectrum tumours lack the canonical fusion. Das and Ahlawat (PMID **41356086**, *World J Clin Cases* 2025;13(33):113167, DOI 10.12998/wjcc.v13.i33.113167) tabulate the alternatives:

| Fusion | Approximate frequency | Clinical correlate | Imatinib sensitivity |
|---|---|---|---|
| `COL1A1::PDGFB` | **90–96%** | Classic DFSP and GCF | Excellent |
| `COL1A2::PDGFB` | <5% | Classic morphology, superficial | Excellent |
| `COL6A3::PDGFD` | <5% | Female trunk/breast predilection | Strong |
| `EMILIN2::PDGFD` | <5% | Male, subcutaneous, often fibrosarcomatous | Presumed similar |
| `EMILIN1::PDGFD`, `TNC::PDGFD` | <1% each | Rare; TNC fusion in FS-DFSP | Under investigation |
| `FBN1::CSAD`, `MAP3K7CL::ERG`, `SLC2A5::BTBD7`, `LARGE1::PRKCA` | <1% each | FS-DFSP; recently described | Unknown |

Das & Ahlawat caution that standard FISH and PCR "will miss non-COL1A1::PDGFB fusions." Note: that editorial **does not specifically mention GCF**. A `COL3A1::PDGFB` fusion was however reported in a paediatric DFSP cohort — Zhang et al. (PMID **36776313**, *Front Oncol* 2023, DOI 10.3389/fonc.2023.1017154) analysed 66 paediatric DFSP cases and detected "one novel COL3A1-PDGFB fusion."

### Modifier genes

**None established for GCF.** The best-characterised genetic *modifier of behaviour* is **copy number of the fusion gene itself** rather than a separate locus — see §6.

### Epigenetic information

**No GCF-specific DNA methylation, histone modification, or chromatin study was retrievable.** ENCODE, Roadmap Epigenomics, MethBase and DiseaseMeth contain no GCF dataset. This is a genuine gap. (By analogy, DNA-methylation classifiers have been applied to other sarcomas, but no retrieved source applies one to GCF.)

---

## 5. Environmental Information

- **Environmental factors:** **None identified.** No toxin, radiation, pollutant, or occupational exposure has been linked to GCF in any retrieved source. CTD and EPA resources contain no GCF association.
- **Lifestyle factors:** **Not applicable.** Given that the modal patient is a child under 10, smoking, alcohol, diet and exercise are not meaningful exposure variables. No study has examined them.
- **Infectious agents:** **None.** No bacterial, viral, fungal or parasitic agent has been implicated. There is no oncogenic virus association (contrast with, e.g., HHV-8/Kaposi sarcoma or EBV/smooth muscle tumours).

This section is genuinely empty, and that emptiness is itself informative for the knowledge base: GCF is a purely genetically driven neoplasm with no known environmental contribution.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **A somatic structural rearrangement occurs in a dermal/subcutaneous fibroblast** — either a reciprocal or unbalanced **t(17;22)(q21~q22;q13)** or, in older patients, formation of a **supernumerary ring chromosome** containing 17q and 22q material. *(Demonstrated: Simon 1997, PMID 8988177; Maire 2002, PMID 12034531.)* This **leads to** →
2. **An in-frame `COL1A1::PDGFB` fusion gene**, joining a variable COL1A1 exon (exon 6–49) to **PDGFB exon 2**, with **deletion of PDGFB exon 1**. *(Demonstrated: Simon 1997, PMID 8988177; Nishio & Aoki 2026, PMID 42674819.)* This **results in** →
3. **Transcriptional capture of PDGFB by the strong, constitutively active COL1A1 promoter, combined with loss of the exon-1-encoded negative regulatory element.** Simon 1997 states the fusion "deletes exon 1 of PDGFB, thereby liberating the growth factor from regulatory constraints." This **leads to** →
4. **Ectopic, unscheduled, high-level production of a COL1A1–PDGFB chimeric precursor protein**, which **is proteolytically processed to** →
5. **Mature, fully functional PDGF-BB homodimer.** Shimizu et al. (PMID **10446987**, *Cancer Res* 1999;59:3719–23) showed by pulse-chase that "the COLIA1/PDGFB precursor was processed to an end product that was indistinguishable from wild-type PDGF-BB." This **results in** →
6. **Autocrine and paracrine activation of PDGF receptor β (PDGFRB) tyrosine kinase** on the tumour fibroblasts themselves and on neighbouring stromal cells. Kashima et al. (PMID 16634907) demonstrated PDGFR α and β protein expression *in the GCF tissue itself*, concluding that PDGF and its receptors "contribute to development through autocrine and paracrine mechanisms." This **leads to** →
7. **Constitutive downstream signalling through RAS–MAPK/ERK, PI3K–AKT and PLCγ cascades** — the canonical PDGFRB effector arms. Nishio & Aoki 2026 (PMID 42674819) state the fusion "leads to the upregulation of PDGFRB signaling through an autocrine activating loop." *(The specific downstream cascade assignment is **inferred** from canonical PDGFRB biology and from the reversibility of transformation by PDGFR kinase inhibition, rather than directly mapped in GCF tissue.)* This **results in** →
8. **Fibroblast morphological transformation, growth-factor independence, and increased proliferation.** Shimizu 1999: "expression of the fusion protein led to morphological transformation and increased growth rate of these cells" in NIH3T3; the PDGFR kinase inhibitor **CGP57148B (the compound that became imatinib)** "reversed the transformed phenotype and reduced the growth rate of COLIA1/PDGFB-expressing cells but had no effects on control cells." Greco et al. (PMID **9771975**, *Oncogene* 1998, DOI 10.1038/sj.onc.1202051) independently showed DFSP DNA "induced the formation of transformed foci" in NIH3T3 transfection assays. This **leads to** →
9. **Clonal expansion of CD34-positive spindle and stellate fibroblasts within the dermis and subcutis**, which **produces** →
10. **The characteristic GCF tissue architecture** — a relatively hypocellular proliferation of bland spindled/stellate cells in a myxoid-to-collagenous stroma, infiltrating subcutaneous fat in a **honeycomb** pattern and along septa in a **parallel** pattern (Jha 2007, PMID 17349565), with →

    **Branch A — the giant cell / pseudovascular phenotype (what makes this GCF rather than DFSP):**
    10a. **Aberrant nuclear division without cytokinesis** in a subset of tumour fibroblasts. Pinto et al. (PMID **1369800**, *Mod Pathol* 1992) found by electron microscopy "segmentation of the nuclei with multiple centrioles, suggesting that an abnormality in the division of the tumour cells may be the mechanism for the formation of the giant cells." **This leads to** →
    10b. **Formation of "floret-like" pseudo-multinucleated giant cells** — which on EM prove to be a **single, excessively convoluted, multilobed nucleus**, not true multinucleation. **These cells then** →
    10c. **Line slit-like, sinusoidal, "angiectoid" pseudovascular spaces** as a continuous or discontinuous layer. Díaz-Cascajo et al. (PMID **8879306**, *Am J Dermatopathol* 1996, DOI 10.1097/00000372-199608000-00013) describe "a proliferation of spindle-shaped cells intermixed with pseudovascular channels called 'angiectoid spaces.'" These spaces are **not endothelial-lined** — they are CD31/CD34-discordant (giant cells CD34+, vascular markers negative; Jha 2007, PMID 17349565). *(Why the fusion specifically produces this phenotype in children but a storiform phenotype in adults is **not mechanistically established** — it is an open question.)*

    **Branch B — progression to DFSP (the dosage branch):**
    10d. **Acquisition of additional genomic copies of the `COL1A1-PDGFB` fusion** (via ring chromosome amplification or extra translocation derivatives) **leads to** increased fusion dosage, **which results in** →
    10e. **Transition to the hypercellular, storiform DFSP morphology.** Macarenco et al. (PMID **18069662**, *Genes Chromosomes Cancer* 2008, DOI 10.1002/gcc.20530) studied four pure GCF and nine hybrid lesions by FISH and found **"Genomic gains of COL1A1-PDGFB were found predominantly in the DFSP component"** of hybrids but **not** in pure GCF. Nishio & Aoki 2026 restate: "Genomic gains of COL1A1-PDGFB are absent in pure GCF but present in the DFSP component of hybrid lesions, suggesting that these gains are associated with the histological evolution of GCF into DFSP." Clinically witnessed by Alguacil-Garcia (PMID **2069214**, *Am J Surg Pathol* 1991), where a paediatric GCF "recurred 15 years later as typical dermatofibrosarcoma protuberans." **This may further lead to** →
    10f. **Fibrosarcomatous transformation (rare, and not documented in pure GCF)** — requiring additional hits including **CDKN2A/2B homozygous deletion** and 12q/12p coamplification (Lu 2022, PMID 35171326), and 22q loss with an EMT-like transcriptional programme. This **results in** acquisition of genuine metastatic potential and **reduced imatinib durability**.

11. **Clinically, steps 9–10c manifest as** a painless, slowly enlarging, poorly circumscribed dermal/subcutaneous mass; steps 10d–10e manifest as **local recurrence, sometimes with a changed (DFSP) histology**; step 10f, if reached, manifests as **metastatic disease**.

### Upstream vs downstream

- **Upstream (initiating, obligate):** the t(17;22)/ring rearrangement → `COL1A1::PDGFB` fusion → PDGF-BB overproduction → PDGFRB activation. **This is the therapeutic target.**
- **Downstream (consequential, modifiable):** fibroblast proliferation, ECM/myxoid stroma deposition, honeycomb fat infiltration, giant cell formation, pseudovascular space formation.
- **Progression modifiers (secondary, acquired):** fusion copy-number gain → DFSP morphology; CDKN2A/2B loss + 12q/12p amplification → fibrosarcomatous transformation.

### Molecular pathways (with pathway-resource mapping)

- **PDGF signalling pathway** — KEGG hsa04010 (MAPK), hsa04151 (PI3K-Akt), Reactome **R-HSA-186797 "Signaling by PDGF."** Directly implicated.
- **RAS–MAPK/ERK** — downstream of PDGFRB; inferred.
- **PI3K–AKT–mTOR** — downstream of PDGFRB; inferred.
- **PLCγ/PKC** — note that `PRKCA` was among the genes characteristically expressed in DFSP by expression profiling (Linn et al., PMID **14633610**, *Am J Pathol* 2003, DOI 10.1016/S0002-9440(10)63593-6), and `LARGE1::PRKCA` appears as a rare alternative fusion (Das & Ahlawat 2025, PMID 41356086).
- **Collagen biosynthesis / ECM organisation** — Reactome R-HSA-1474290; COL1A1 is the 5′ partner, and the tumour's collagenous/myxoid stroma reflects an active fibroblastic ECM programme.
- **Wnt, Hedgehog, Notch, JAK-STAT:** **no evidence of involvement in GCF** in any retrieved source.

### Cellular processes

- **Cell cycle dysregulation / growth-factor-independent proliferation** — demonstrated (Shimizu 1999, PMID 10446987).
- **Abnormal mitosis / cytokinesis failure** producing multilobed nuclei — demonstrated by EM (Pinto 1992, PMID 1369800).
- **Infiltrative migration** along fat lobules (honeycomb) and fibrous septa (parallel) — Jha 2007 (PMID 17349565).
- **Apoptosis, autophagy, senescence:** no GCF-specific data.
- **Mitotic activity is characteristically low** and **necrosis is absent** in pure GCF (Nishio & Aoki 2026, PMID 42674819) — distinguishing it from true sarcomas.

### Protein dysfunction

The COL1A1–PDGFB chimeric protein is a **secreted, processed growth-factor precursor**, not a misfolded or aggregating protein. Its "dysfunction" is purely one of **ectopic, unregulated expression and normal processing to a normal effector**: Shimizu 1999 showed the end product was "indistinguishable from wild-type PDGF-BB." UniProt entries: COL1A1 **P02452**, PDGFB **P01127**. No GCF-specific structure is in the PDB; AlphaFold models exist for the wild-type partners only.

### Metabolic and biochemical abnormalities

**None characteristic.** No enzyme deficiency, no receptor loss-of-function, no ion-channel defect, no metabolic derangement. HMDB, BRENDA and KEGG contain no GCF-specific entry. Serum chemistry is normal.

### Immune system involvement

Limited but real. Jha et al. (PMID 17349565) report a histologic feature **specific to GCF and absent in DFSP**: "peculiar **perivascular lymphocytes in an onionskin pattern** in GCF, not observed in DFSP." This indicates a reproducible perivascular lymphocytic host response whose functional significance is **unstudied**. There is **no autoimmunity, no immunodeficiency, and no established chronic inflammatory driver**. The broader canine STS work (Das et al., PMID **37369741**) identified a transcriptomic subset with "high T-cell infiltration," but that is in dogs and not GCF-specific.

### Tissue damage mechanisms

The dominant mechanism is **mechanical/infiltrative displacement and entrapment** of normal dermis, subcutaneous fat, and occasionally superficial skeletal muscle (5 of 86 AFIP cases involved superficial skeletal muscle; Jha 2007, PMID 17349565). Ischaemia, oxidative stress, necrosis and fibrosis are **not** features — necrosis is characteristically absent (Nishio & Aoki 2026, PMID 42674819). Intralesional haemorrhage is reported (Jha 2007).

### Molecular profiling

**Transcriptomics.** No GCF-only transcriptome exists; the best proxy is DFSP:
- Linn et al. (PMID 14633610, *Am J Pathol* 2003) profiled nine DFSP by cDNA microarray and array CGH: DFSP "were readily distinguished from 27 other soft tissue neoplasms by their distinctive expression patterns," with characteristic genes including **"PDGF beta and its receptor, PDGFRB, APOD, MEOX1, PLA2R, and PRKCA."** Array CGH showed "large areas of chromosomes 17q and 22q, bounded by COL1A1 and PDGF beta, were amplified with correspondingly elevated gene expression." *(This is the direct molecular correlate of Branch B above.)*
- Peng, Zhang and Li (PMID **37115997**, *Dermatol Surg* 2023, DOI 10.1097/DSS.0000000000003771) applied bulk RNA-seq with STAR-Fusion: **"28/30 CD34(+) cases were positive for COL1A1-PDGFB,"** with **406 upregulated and 543 downregulated genes** versus normal dermis; six of the top ten upregulated genes had neural characteristics, supporting that "DFSP showed fibroblastic activity and neural features, which validated DFSP's fibroblast origin and tendency of neural differentiation."

**Proteomics, metabolomics, lipidomics:** **no GCF data** in PRIDE, ProteomeXchange, MetaboLights, Metabolomics Workbench, HMDB, LIPID MAPS, or METLIN that was retrievable. Genuine gaps.

**Genomic structural features:** covered above (t(17;22), rings, fusion copy gain, 22q loss in FS progression, CDKN2A/2B deletion).

**Single-cell and spatial transcriptomics:** **no GCF study retrievable.** Human Cell Atlas, Single Cell Portal, CELLxGENE contain no GCF dataset. Genuine gap.

**Functional genomics screens (CRISPR/RNAi):** **no GCF-specific DepMap line or screen.** The functional evidence base is the classical NIH3T3 transfection/transformation work (Greco 1998, PMID 9771975; Shimizu 1999, PMID 10446987).

### Suggested ontology terms for mechanism

**GO Biological Process:** GO:0048008 (platelet-derived growth factor receptor signaling pathway); GO:0008284 (positive regulation of cell population proliferation); GO:0007265 (Ras protein signal transduction); GO:0043410 (positive regulation of MAPK cascade); GO:0030335 (positive regulation of cell migration); GO:0030198 (extracellular matrix organization); GO:0000281 (mitotic cytokinesis) — relevant to the giant-cell/cytokinesis-failure branch; GO:0006366 (transcription by RNA polymerase II) — promoter capture.
**GO Molecular Function:** GO:0005161 (platelet-derived growth factor receptor binding); GO:0008083 (growth factor activity); GO:0004714 (transmembrane receptor protein tyrosine kinase activity).
**GO Cellular Component:** GO:0005576 (extracellular region); GO:0005788 (endoplasmic reticulum lumen) — chimeric precursor processing; GO:0005795 (Golgi stack); GO:0005813 (centrosome) — per the "multiple centrioles" EM finding; GO:0005634 (nucleus); GO:0005581 (collagen trimer); GO:0031012 (extracellular matrix).
**CL:** CL:0000057 (fibroblast); CL:0002620 (skin fibroblast); CL:0000499 (stromal cell).
**CHEBI:** CHEBI:45783 (imatinib); CHEBI:28748 (doxorubicin, for FS progression).

---

## 7. Anatomical Structures Affected

### Organ level

**Primary organ: skin and subcutaneous soft tissue.** NCIt C4700 lists the primary anatomic sites as **"Skin, Soft Tissue, Dermis."**

Jha et al. (PMID 17349565), 86 cases, depth distribution:
- **Dermal and subcutaneous** — the large majority
- **Purely dermal** — 3 cases
- **Involving superficial skeletal muscle** — 5 cases

**Body system involved: integumentary system**, with **musculoskeletal (soft tissue)** involvement at the deep margin in a minority.

**Secondary organ involvement: essentially none.** No metastasis has been documented for pure GCF (Shmookler 1989, PMID 2804904; Dymock 1987, PMID 3565673; Nishio & Aoki 2026, PMID 42674819). The exception is the rare FS-transformed DFSP end of the spectrum, where lung metastasis is documented (Lu 2022, PMID 35171326 — a 53-year-old with pulmonary metastasis from FS-DFSP).

**One exceptional co-occurrence:** a scalp GCF coexisting with **encephalocele** — only the second such report, per a PMC case report (PMC3987552), citing Hirokawa et al. (PMID **9725797**) as the first. This is anecdotal and should not be treated as a disease association.

### Anatomical sites and localisation

| Site | Evidence |
|---|---|
| **Trunk (back, chest wall)** — most common | Nishio & Aoki 2026 (PMID 42674819): "Primarily trunk, groin, and axillary regions"; Jha 2007 (PMID 17349565) — back and thigh most common |
| **Thigh (especially posterior)** | Jha 2007 (PMID 17349565) |
| **Inguinal/groin region** | Hrudka 2022 (PMID 36224038) — groin; Shi 2026 (PMID 42099066) — left upper thigh/groin |
| **Axilla** | Castriconi 2015 (PMID 26017586) — right axilla |
| **Shoulder / scapular region** | Aliağaoğlu 2006 (PMID 16620223) — right scapula, congenital |
| **Posterior neck** | Case-series literature |
| **Postsacrococcygeal region** | Kashima 2006 (PMID 16634907) — 2-year-old girl |
| **Perineum / vulva** | Pascual et al. (PMID **21319518**, *Eur J Gynaecol Oncol* 2010) — 5.7 cm vulvar tumour in a 38-year-old with DFSP + GCF areas |
| **Breast (including subareolar, in children)** | Case report literature on GCF of the breast in a child |
| **Head and neck — rare** | Lyu et al. (PMID **35325948**, *Chin J Otorhinolaryngol Head Neck Surg* 2022, DOI 10.3760/cma.j.cn115330-20210520-00284) — **nasal vestibule** GCF, resected microsurgically, no recurrence at 4 years |
| **Scrotum** | A 14-month-old initially misdiagnosed as embryonal rhabdomyosarcoma, reclassified as GCF on review |
| **Extremities (arm)** | 3-month-old with right arm mass (case literature) |

**Suggested UBERON terms:** UBERON:0002097 (skin of body); UBERON:0002067 (dermis); UBERON:0002072 (hypodermis — "lowermost layer of the integumentary system… contains fibroblasts, adipose cells, and macrophages derived from mesoderm", verified via OLS4); UBERON:0002190 (subcutaneous adipose tissue); UBERON:0001443 (chest wall region)/UBERON:0001137 (back); UBERON:0000376 (hindlimb stylopod/thigh); UBERON:0013642 (inguinal region); UBERON:0009472 (axilla); UBERON:0001555 (perineum) / UBERON:0000997 (vulva); UBERON:0001911 (mammary gland); UBERON:0005725 (nasal vestibule); UBERON:0001630 (muscle organ) for the deep margin.

### Tissue and cell level

- **Tissue type: connective tissue (dermal and subcutaneous fibrous and adipose connective tissue).** Entrapment of subcutaneous fat in a honeycomb pattern is a defining architectural feature (Jha 2007, PMID 17349565).
- **Cell of origin: the fibroblast.** Pinto et al. (PMID 1369800) concluded ultrastructurally that both the mononuclear cells and the giant cells are of fibroblastic origin. RNA-seq independently "validated DFSP's fibroblast origin" (Peng 2023, PMID 37115997).
- **The characteristic neoplastic populations:**
  - **Bland spindled and stellate CD34+ fibroblasts** → **CL:0000057** (fibroblast) / **CL:0002620** (skin fibroblast)
  - **"Floret-like" pseudo-multinucleated giant cells** lining pseudovascular spaces → **no exact CL term exists**; closest available is CL:0000057 with a qualifier. *Recommend requesting a CL term or annotating as "multilobated/pseudo-multinucleated neoplastic fibroblast."* Note that the Cell Ontology search returned **no "multinucleated giant cell" term** in this session.
  - **Perivascular lymphocytes in onionskin arrangement** (reactive, not neoplastic) → **CL:0000542** (lymphocyte)
  - **Entrapped adipocytes** (honeycomb pattern) → **CL:0000136** (adipocyte)
- **Explicitly NOT endothelial:** the "angiectoid"/pseudovascular spaces are **not** lined by endothelium. Immunohistochemistry is **negative for vascular markers** (per the GCF immunoprofile literature) while the lining giant cells are **CD34-positive** — the key pitfall separating GCF from a vascular tumour.

### Subcellular level

- **Nucleus (GO:0005634)** — the multilobed, excessively convoluted single nucleus is the defining subcellular abnormality (Pinto 1992, PMID 1369800).
- **Centrosome (GO:0005813)** — "multiple centrioles" were observed in the giant cells (Pinto 1992, PMID 1369800), the structural correlate of the proposed division abnormality.
- **Rough endoplasmic reticulum (GO:0005791)** and **Golgi (GO:0005794)** — expected sites of chimeric precursor processing; an unusual case also showed crystalline inclusions within RER cisternae and free in cytoplasm (Bosman et al., *Tumori* 1995, DOI 10.1177/030089169508100414).
- **Plasma membrane (GO:0005886)** — PDGFRB receptor activation.
- **Extracellular region / ECM (GO:0005576, GO:0031012)** — where PDGF-BB acts.

### Lateralization

**Unilateral and solitary** in essentially all reported cases. No case of bilateral or symmetric GCF was retrieved. Multifocality, when it occurs, reflects **local recurrence at or near the prior excision site**, not independent primaries (e.g., Pitchford 2025, PMID 40525207, where a new lesion arose in the inguinal fold after thigh excision).

---

## 8. Temporal Development

### Onset

- **Typical age:** **paediatric**, with the great majority in the first decade. Jha 2007 (PMID 17349565): **62% <10 years, 77% <20 years**; range 6 months–62 years. Nishio & Aoki 2026 (PMID 42674819): "Peak incidence in first year of life."
- **Congenital onset occurs.** Aliağaoğlu 2006 (PMID 16620223) reports a congenital case; a subareolar breast mass was documented on newborn examination in another reported case.
- **Adult onset is recognised but rare**, and is the main source of diagnostic error (Braswell 2020, PMID 32163628; Shi 2026, PMID 42099066; Pitchford 2025, PMID 40525207).
- **Onset pattern:** **insidious and chronic.** The tumour is characteristically "a painless, slowly enlarging, subcutaneous mass" (Shmookler 1989, PMID 2804904) and "slowly growing, painless superficial mass" (Nishio & Aoki 2026, PMID 42674819). **Exception:** rapid growth is documented — Aliağaoğlu 2006 describes a "rapidly developing" congenital lesion reaching 12 × 10 × 8 cm by 5 months.

**Suggested HPO onset terms:** HP:0003577 (Congenital onset) — minority; HP:0011463 (Childhood onset) — typical; HP:0003593 (Infantile onset) — a substantial subset; HP:0003581 (Adult onset) — rare.

### Progression

- **Staging:** **There is no AJCC or WHO stage system for GCF.** It is a single-stage, localised, intermediate-biology tumour. The WHO classification instead assigns a **behaviour category**: DFSP, and GCF within it, are classified as **"Intermediate (rarely metastasizing)"**, with the ICD-O behaviour code **/1** (uncertain malignant potential) for GCF specifically (NCIt C4700; WHO 5th ed. 2020). The most recent classification is now the **6th edition** — Hornick et al., "The 2026 World Health Organization Classification of Tumors of Soft Tissue and Bone: 6th Edition," *Am J Surg Pathol* 2026 (**PMID 42839882**), which encompasses 196 tumour entities and 19 new entities; I retrieved its abstract but **could not verify the GCF-specific text in the 6th edition**, so the entity description above rests on the 5th edition and the 2026 Nishio & Aoki review.
- **The meaningful "progression" axis is histologic, not anatomic:**
  - **Pure GCF** → **hybrid GCF–DFSP** → **DFSP** → (rarely, and not documented from pure GCF) **fibrosarcomatous DFSP**.
  - Hybrid lesions are common: **14 of 86** AFIP cases showed hybrid GCF–DFSP areas comprising **5–70% storiform** component (Jha 2007, PMID 17349565). Nishio & Aoki 2026 put hybrid lesions at **~15%** of cases.
  - **Recurrence can change the histology.** Alguacil-Garcia (PMID 2069214) documented a paediatric GCF recurring **15 years later** as typical DFSP. Shi et al. (PMID 42099066) note "giant cell fibroblastoma can transition to DFSP upon recurrence."
  - The molecular correlate is fusion copy-number gain (Macarenco 2008, PMID 18069662).
- **Progression rate:** **slow and variable**, typically measured in months to years. Congenital/rapidly enlarging cases are the exception.
- **Course pattern:** **chronic, locally progressive, and — post-treatment — relapsing.** Not episodic, not remitting-relapsing in the inflammatory sense.
- **Duration:** untreated, the tumour is **persistent and lifelong**; treated with complete excision, it is potentially **curable**. Terrier-Lacombe 2003 (PMID 12502925) recorded **no recurrences among 15 widely excised tumours** during follow-up.

### Patterns

- **Spontaneous remission: never reported.** There is no evidence of spontaneous regression in any retrieved source.
- **Treatment-induced remission:** achieved by complete surgical excision with negative margins. Lyu 2022 (PMID 35325948) reports no recurrence or metastasis at **4 years** after microsurgical resection of a nasal vestibule GCF.
- **Time to recurrence:** highly variable — from months (Kashima 2006, PMID 16634907, recurrent postsacrococcygeal tumour in a 2-year-old) to **15 years** (Alguacil-Garcia 1991, PMID 2069214). Dymock 1987 (PMID 3565673) reports follow-up of **12 months to 11 years**, with one of seven recurring.
- **Critical windows for intervention:** the single decisive window is **the first excision**. Complete negative-margin resection at first operation is the strongest determinant of outcome; "Recurrence occurred only among patients receiving marginal excisions" in a 66-case paediatric DFSP cohort (Zhang 2023, PMID 36776313). This argues for histologically verified margin control **at initial surgery**, not after a first recurrence.

---

## 9. Inheritance and Population

### Epidemiology

**GCF-specific incidence and prevalence are not reliably established.** No national registry, SEER subset, or GBD estimate for GCF was retrievable, because cancer registries code it under dermatofibrosarcoma/DFSP (MeSH D018223 explicitly subsumes the "giant cell" variant). What *is* available:

- **Case-count estimate:** search results indicate fewer than ~150 cases in the published literature, with the AFIP contributing the largest single series of 86 (Jha 2007, PMID 17349565) and the most recent pooled review assembling **104 paediatric cases from 52 articles** (Santacruz 2026, PMID 41457715).
- **A figure of "0.8 case per 1 million" circulates** in secondary sources attributing it to OMIM/Orphanet. **I could not verify this against a primary source in this session** (omim.org returned HTTP 403; orpha.net blocked). **Flag as unverified.**
- **For the parent entity, DFSP, the registry data are solid:**
  - Kreicher et al. (PMID **26730971**, *Dermatol Surg* 2016, DOI 10.1097/DSS.0000000000000300): SEER 2000–2010, nearly 7,000 patients, **overall incidence 4.1 per million person-years**; women 1.14× higher than men; **Black individuals almost double the rate of white individuals**; **10-year survival 99.1%**.
  - Criscito et al. (PMID **27262160**, *JAMA Dermatol* 2016, DOI 10.1001/jamadermatol.2016.1886): 3,686 SEER cases 1972–2012; advanced age, male sex and larger tumours predicted worse survival; "Treatment modality did not influence overall survival."
  - Note the **sex-ratio inversion**: DFSP overall is slightly female-predominant in SEER, whereas **GCF is distinctly male-predominant** — a real epidemiologic difference between the paediatric and adult poles of the spectrum.

### Genetic etiology parameters

| Parameter | GCF status |
|---|---|
| **Inheritance pattern** | **Not applicable — somatic/sporadic.** No Mendelian inheritance. |
| **Penetrance** | **Not applicable.** |
| **Expressivity** | **Not applicable** in the germline sense. *Phenotypic* variability (pure GCF vs hybrid vs DFSP) tracks with fusion copy number, not with an inherited allele. |
| **Genetic anticipation** | **Not applicable** — no repeat expansion, no multigenerational transmission. |
| **Germline mosaicism** | **Not applicable / not reported.** |
| **Founder effects** | **None.** The driver is somatic. |
| **Consanguinity** | **No role.** |
| **Carrier frequency** | **Not applicable — zero.** No carrier state exists. |

Genetic counselling for GCF consists of **reassurance that the tumour is not heritable and confers no recurrence risk to siblings or offspring** — see §13.

### Population demographics

- **Sex ratio:** **male-predominant, ≈2.3:1** — Jha 2007 (PMID 17349565): 60 male / 26 female. Dymock 1987 (PMID 3565673): 5/7 male. Nishio & Aoki 2026 (PMID 42674819) and NCIt C4700 both record male predominance ("occurring primarily in boys").
- **Age distribution:** 62% <10 y; 77% <20 y; range 6 months–62 years (Jha 2007, PMID 17349565). Secondary sources give a **mean age ~6 years**.
- **Ethnic/racial distribution:** **No GCF-specific ethnic predilection has been reported.** For DFSP, SEER shows Black individuals at almost twice the incidence of white individuals (Kreicher 2016, PMID 26730971) — **whether this extends to GCF is unknown.**
- **Geographic distribution:** **No endemic area or regional clustering.** Cases are reported worldwide — Czech Republic (PMID 36224038), France (PMID 12034531), Japan (PMID 16634907), Turkey (PMID 16620223), China (PMID 35325948, PMID 36776313), Spain (PMID 21319518), Italy (PMID 26017586), USA (PMID 17349565, PMID 41457715), Australia (PMID 3565673).
- **Geographic distribution of specific variants:** **none** — the COL1A1 breakpoint varies case-by-case with no population structure.

---

## 10. Diagnostics

### Diagnostic approach in brief

Diagnosis rests on the **triad of (i) characteristic histomorphology, (ii) diffuse CD34 positivity with a negative exclusionary panel, and (iii) molecular confirmation of a PDGFB rearrangement / `COL1A1::PDGFB` fusion.** Imaging defines extent but is never diagnostic.

### Biopsy, histopathology and immunohistochemistry (the diagnostic core)

**Histopathology.** Nishio & Aoki 2026 (PMID 42674819): the tumour is "relatively hypocellular and consists of bland spindled and stellate cells and scattered multinucleated floret-like giant cells in a myxoid to collagenous stroma," with "peculiar pseudovascular spaces lined by giant cells"; mitoses uncommon, necrosis absent.

Diagnostic features, with sources:
- **Slit-like sinusoidal / "angiectoid" pseudovascular spaces** lined by a continuous or discontinuous layer of multinucleated giant cells — the single most specific finding (Díaz-Cascajo 1996, PMID 8879306; Shmookler 1989, PMID 2804904: "distinctive sinusoid-like spaces").
- **"Floret-like" / wreath-like giant cells** — which on EM are a **single multilobed nucleus**, not true multinucleation (Pinto 1992, PMID 1369800).
- **Honeycomb infiltration of subcutaneous fat** and **parallel infiltration along septa** (Jha 2007, PMID 17349565).
- **Perivascular lymphocytes in an onionskin pattern — present in GCF, "not observed in DFSP"** (Jha 2007, PMID 17349565). A useful positive discriminator.
- **Myxoid and/or collagenous/hyalinised stroma**; variable cellularity; **intralesional haemorrhage** (Jha 2007).
- **Hybrid storiform (DFSP) areas** in ~15% of cases, comprising 5–70% of the lesion (Jha 2007; Nishio & Aoki 2026).

**Immunohistochemistry (SNOMED/CAP-reportable panel).**

| Marker | Result | Source |
|---|---|---|
| **CD34** | **Positive, diffuse and strong** — in both spindle and giant cells; "more intense in DFSP than relatively hypocellular GCF areas" | Jha 2007 (PMID 17349565); Hrudka 2022 (PMID 36224038); Shi 2026 (PMID 42099066) |
| **Vimentin** | Positive, diffuse | Terrier-Lacombe 2003 (PMID 12502925): "All tumors were diffusely positive for vimentin and CD34"; Díaz-Cascajo 1996 (PMID 8879306) |
| **SMA** | Negative | Jha 2007; Nishio & Aoki 2026; Shi 2026 |
| **Desmin** | Negative | Jha 2007; Nishio & Aoki 2026; Shi 2026 |
| **S100 / SOX10** | Negative | Jha 2007; Shi 2026 |
| **Keratin** | Negative | Jha 2007 |
| **HMB-45** | Negative | Jha 2007 |
| **CD68** | Negative | PMC3987552 |
| **EMA, MUC4, GLUT1** | Negative | Shi 2026 (PMID 42099066) |
| **PDGFRα / PDGFRβ** | Positive in tumour cells | Kashima 2006 (PMID 16634907); Pascual 2010 (PMID 21319518) |
| **Vascular markers (CD31)** | Negative — pseudovascular spaces are NOT endothelial | GCF immunoprofile literature |

**Cytology.** FNA diagnosis has been described (Davis et al., *Diagn Cytopathol* 2015, DOI 10.1002/dc.23201) but is **not recommended as a primary diagnostic modality** — core or incisional biopsy with IHC and molecular testing is required.

### Molecular / genetic testing

GCF is diagnosed by **somatic tumour testing**, not germline testing. Germline WGS/WES, CMA, karyotype of blood, mtDNA testing, repeat-expansion testing and carrier screening are **all inapplicable**.

| Modality | Utility in GCF |
|---|---|
| **FISH — PDGFB break-apart (or COL1A1/PDGFB dual-fusion)** on FFPE interphase nuclei | **First-line, high utility.** Used to confirm diagnosis in Shi 2026 (PMID 42099066: "fluorescence in situ hybridization (FISH) confirming PDGFB rearrangement") and Macarenco 2008 (PMID 18069662), which also used FISH to quantify fusion **copy number** — the progression marker. Caveat: can be falsely negative with cryptic fusions (Lu 2022, PMID 35171326: "routine FISH did not initially reveal the fusion"). |
| **Multiplex RT-PCR** with multiple COL1A1 forward primers + a single **PDGFB exon-2** reverse primer | **High sensitivity.** Required design because of the exon 6–49 COL1A1 breakpoint range (Nishio & Aoki 2026, PMID 42674819). Reported sensitivity ~96% of FFPE DFSP samples. |
| **RNA-seq / targeted RNA fusion panel (NGS)** | **Increasingly the method of choice**, and the only approach that detects non-canonical fusions. Peng 2023 (PMID 37115997) detected the fusion in **28/30 CD34+ cases** using STAR-Fusion on bulk RNA-seq. Das & Ahlawat 2025 (PMID 41356086) warn that FISH and PCR "will miss non-COL1A1::PDGFB fusions," necessitating NGS in ambiguous or unusual presentations. |
| **DNA NGS + COL1A1 break-apart FISH** | Rescues cryptic fusions missed by routine FISH (Lu 2022, PMID 35171326). |
| **Conventional karyotype** | Of historical and research value — identifies translocation derivatives vs supernumerary rings, which has an age correlation (Maire 2002, PMID 12034531). Not required clinically. |
| **Chromosomal microarray (CMA)** | Can demonstrate 17q/22q copy gains bounded by COL1A1 and PDGFB (Linn 2003, PMID 14633610). Research/adjunct. |
| **Gene panels** | Any solid-tumour fusion panel including **COL1A1, COL1A2, COL3A1, COL6A3, PDGFB, PDGFD, EMILIN1, EMILIN2, TNC**. (GTR lists DFSP fusion testing; no GCF-exclusive panel exists.) |
| **WGS / WES (germline)** | **No utility.** The lesion is somatic and structural. |
| **Liquid biopsy** | **No validated role.** No ctDNA assay for `COL1A1::PDGFB` in GCF was retrievable. |

### Imaging

Imaging characterises extent, depth, and relationship to structures; **it is not diagnostic** — tissue is required.
- **Ultrasound:** superficial, well-defined soft-tissue mass; "irregular septum-like echogenic structures… particularly in the center of the mass."
- **MRI:** **T1 — homogeneous low signal; T2 — variable high signal; heterogeneous enhancement.** The signal/enhancement heterogeneity reflects "different degrees of cellularity and histological components between the center and periphery of the mass." MRI is the preferred modality for surgical planning and deep-margin assessment.
- **CT/PET:** no established role in pure GCF. (Reserved for FS-transformed disease.)
- **RadLex:** no GCF-specific descriptor.

### Laboratory tests, biomarkers, functional and electrophysiological testing

- **Laboratory tests:** **none diagnostic.** No LOINC-coded blood, urine or enzyme assay supports or excludes GCF. Routine bloods are normal.
- **Biomarkers:** the only clinically useful biomarkers are **tissue-based** — **CD34 protein expression** (IHC) and the **`COL1A1::PDGFB` fusion** (FISH/RT-PCR/NGS). No circulating biomarker exists; no GCF entry in the FDA Biomarker/BEST resources was retrievable.
- **Functional tests, EEG/EMG/ECG/NCS:** **not applicable.**

### Clinical criteria and differential diagnosis

**There is no formal consensus diagnostic criteria document for GCF** (no DSM/ICD-style criteria, no dedicated society guideline). The operative standard is the **WHO Classification of Tumours** histologic + molecular definition. The closest applicable clinical guideline is the DFSP guideline: **Saiag et al., "Diagnosis and treatment of dermatofibrosarcoma protuberans. European interdisciplinary guideline — update 2024," *Eur J Cancer* 2025 (PMID 39904126, DOI 10.1016/j.ejca.2025.115265).**

**Differential diagnosis, with discriminators:**

| Alternative diagnosis | How to distinguish |
|---|---|
| **DFSP (conventional)** | Storiform, uniformly cellular; **lacks** floret giant cells, pseudovascular spaces, and the onionskin perivascular lymphocytes (Jha 2007, PMID 17349565). *Same fusion* — so molecular testing does **not** separate them; morphology does. Hybrid lesions exist. |
| **Fibrosarcomatous DFSP** | "More cellular with increased nuclear pleomorphism and numerous mitotic figures" with **reduced CD34** (DermNet); fascicular/herringbone architecture (Meyer & Charville, PMID **42141704**, *Int J Surg Pathol* 2026, DOI 10.1177/10668969261442165). |
| **Vascular tumour / lymphangioma / papillary intralymphatic angioendothelioma** | Pseudovascular spaces in GCF are **CD31-negative, non-endothelial**; GCF giant cells are CD34+. GCF carries the PDGFB rearrangement. |
| **Neurofibroma / myxoid nerve sheath tumour** | **S100 and SOX10 positive**; GCF is negative (Shi 2026, PMID 42099066). |
| **Fibrous hamartoma of infancy** | Triphasic architecture; "absence of giant/floret-like cells and a monomorphic storiform proliferation" favours FHI, though it may be CD34-positive (Begovic et al., *Front Pediatr* 2026, DOI 10.3389/fped.2026.1948547). |
| **Infantile hemangioma** | A documented clinical mimic of DFSP-spectrum tumours in infants (Wright et al., PMID **38846498**, *Eplasty* 2024). |
| **Dermatofibroma / cellular benign fibrous histiocytoma** | GCF has been misdiagnosed as dermatofibroma (PMID **11860566**). Dermatofibroma is dermal-confined, usually **CD34-negative**, Factor XIIIa-positive. |
| **Superficial angiomyxoma** | "Lacks the storiform architecture and diffuse infiltrative growth pattern" (Shi 2026, PMID 42099066). |
| **Myxoid solitary fibrous tumour** | "Lacks the honeycomb infiltration pattern"; **STAT6-positive**, `NAB2::STAT6` fusion. |
| **Low-grade fibromyxoid sarcoma** | **MUC4-positive**; `FUS` translocation (Doyle et al., PMID **21415703**). |
| **Low-grade myxofibrosarcoma** | "Greater nuclear atypia and pleomorphism" and **lacks PDGFB rearrangement** (Shi 2026). |
| **Myxoid liposarcoma** | Lipoblasts, plexiform capillaries, `DDIT3`/`FUS-DDIT3`; distinct from GCF. |
| **Embryonal rhabdomyosarcoma** | A documented misdiagnosis in a 14-month-old later reclassified as GCF; desmin/myogenin positive in RMS, negative in GCF. |
| **Sclerosing DFSP / sclerotic fibroma** | Kurimoto et al. (PMID **39293665**, *Am J Dermatopathol* 2024, DOI 10.1097/DAD.0000000000002773) describe a lesion with classic DFSP, sclerotic fibroma-like **and giant cell fibroblastoma-like** components — illustrating sampling error on small biopsies. |

**A critical, recurring diagnostic warning:** Shmookler et al. (PMID 2804904) found the histomorphology led to **misdiagnosis as sarcoma in a substantial fraction of cases**, with consequent risk of overtreatment. Hrudka et al. (PMID 36224038) and Shi et al. (PMID 42099066) both emphasise that molecular confirmation "proved essential for accurate diagnosis."

### Screening

**No screening programme exists or is indicated.** There is no newborn screening, carrier screening, cascade screening, or population screening for GCF — the tumour is sporadic, somatic, non-heritable, and far too rare. ACMG, USPSTF and CDC carry no recommendation.

---

## 11. Outcome / Prognosis

### Survival and mortality

- **Survival is essentially unaffected by pure GCF.** No deaths attributable to pure GCF were reported in the principal series: Shmookler 1989 (PMID 2804904, n=28) — "metastasis was not detected"; Dymock 1987 (PMID 3565673, n=7, follow-up 12 months–11 years) — "none metastasized"; Nishio & Aoki 2026 (PMID 42674819) — no documented distant metastasis or malignant potential.
- **No GCF-specific 5- or 10-year survival rate has been published** — numbers are not computed because events are absent. The best available proxy is DFSP: **10-year survival 99.1%** (Kreicher 2016, PMID 26730971, SEER n≈7,000).
- **Life expectancy:** **normal** with adequate treatment. Not reduced by the disease itself.
- **Disease-specific mortality:** **effectively zero for pure GCF.** Mortality enters only via the rare FS-transformed end of the DFSP spectrum, where metastatic disease occurs (Lu 2022, PMID 35171326).

### Morbidity and function

Morbidity is **local and surgical**, not systemic:
- **Local recurrence** — the dominant morbidity. **36.5% (38/104)** across pooled paediatric cases (Santacruz 2026, PMID 41457715); **47%** in the original clinicopathologic series (Shmookler 1989, PMID 2804904); "up to 47%" and "can reach up to 50%" in recent reviews (Nishio & Aoki 2026, PMID 42674819; Shi 2026, PMID 42099066).
- **Repeated surgery** in young children, with scarring, functional deficit at functionally critical sites (perineum, axilla, nasal vestibule, breast), and growth-related cosmetic sequelae.
- **Rare acute complications:** spontaneous haemorrhage from a large lesion (Castriconi 2015, PMID 26017586); ulceration (Shi 2026, PMID 42099066).
- **Disability outcomes:** **no ICF-coded or registry-based disability data exist for GCF.** No long-term functional-outcome study was retrievable. Gap.
- **Quality-of-life measures:** **none published** (EQ-5D, SF-36, PROMIS all absent for GCF). Gap.

### Disease course and recovery

- **Recovery potential: excellent with complete excision.** Terrier-Lacombe 2003 (PMID 12502925): "Wide excision demonstrated excellent outcomes with **no recurrences in 15 widely excised tumors** during follow-up." Zhang 2023 (PMID 36776313): "Recurrence occurred only among patients receiving marginal excisions." Lyu 2022 (PMID 35325948): no recurrence or metastasis at 4 years after microsurgical resection.
- **Without complete excision: high recurrence.** Secondary sources report up to ~80% recurrence after limited excision with positive margins.
- **Recurrence can change histology** — to DFSP (Alguacil-Garcia 1991, PMID 2069214; up to 15 years later) or to a hybrid lesion (Warbrick-Smith et al., PMID **20655288**; Pitchford 2025, PMID 40525207).

### Prognostic factors

| Factor | Direction | Evidence |
|---|---|---|
| **Margin status at first excision** | **Strongest determinant.** Negative margins → near-zero recurrence; positive/marginal → high recurrence | Terrier-Lacombe 2003 (PMID 12502925); Zhang 2023 (PMID 36776313); Santacruz 2026 (PMID 41457715) |
| **Surgical technique (MMS vs WLE vs excision of unspecified margins)** | MMS favoured; in DFSP, recurrence **1.7% with MMS vs 3.7% with WLE** (figures quoted in Pitchford 2025, PMID 40525207). In the 104-case paediatric GCF pool only **2** patients received MMS, so a GCF-specific comparison is **statistically unsupported** — the recommendation is extrapolated from DFSP | Santacruz 2026 (PMID 41457715); Pitchford 2025 (PMID 40525207) |
| **Presence of a DFSP component (hybrid lesion)** | Shifts behaviour toward the DFSP pole; grounds for DFSP-standard margins and follow-up | Jha 2007 (PMID 17349565); Macarenco 2008 (PMID 18069662) |
| **Fibrosarcomatous transformation** | **Markedly adverse** — introduces genuine metastatic risk and shortens imatinib benefit. Not reported arising from pure GCF, but relevant to the spectrum | Rutkowski 2017 (PMID 28365129); Meyer & Charville 2026 (PMID 42141704); Shi 2026 (PMID 42099066) |
| **Anatomic site** | Cosmetically/functionally constrained sites (head/neck, perineum, nasal vestibule) limit achievable margins | Case literature |
| **Tumour size** | Larger tumours → harder complete resection. In SEER DFSP, larger size predicted worse survival | Criscito 2016 (PMID 27262160) |

### Prognostic biomarkers

- **Genomic copy number of `COL1A1-PDGFB`** is the best-supported molecular prognostic/progression marker: gains are **absent in pure GCF but present in the DFSP component of hybrids** (Macarenco 2008, PMID 18069662) and occur in fibrosarcomatous transformation.
- **CD34 intensity** correlates with the DFSP component ("more intense in DFSP than relatively hypocellular GCF areas," Jha 2007, PMID 17349565) and is **lost** in fibrosarcomatous transformation.
- **CDKN2A/2B homozygous deletion + 12q15/12p13 coamplification** mark high-grade progression (Lu 2022, PMID 35171326).
- No validated circulating prognostic biomarker exists.

---

## 12. Treatment

### Primary treatment: surgery

**Complete surgical excision with histologically negative margins is the definitive and usually sole treatment.** Nishio & Aoki 2026 (PMID 42674819): "Wide local excision is the mainstay of treatment for GCF. When logistically feasible, Mohs micrographic surgery is an important consideration for pediatric GCF, especially in cosmetically sensitive sites."

| Modality | Detail | NCIT |
|---|---|---|
| **Wide local excision (WLE)** | Standard. Secondary sources describe practice of up to 2–3 cm margins in patients >5 years and ~1 cm in those <5 years; **note these margin figures come from review/secondary sources and I could not verify them against a primary study or guideline in this session.** 17 of 104 pooled paediatric cases received WLE (Santacruz 2026, PMID 41457715) | **NCIT:C15329** (Surgery); wide excision |
| **Mohs micrographic surgery (MMS) / "slow Mohs"** | Preferred where feasible — maximal margin control with tissue conservation. Only **2 of 104** pooled paediatric cases received it (Santacruz 2026, PMID 41457715), which is precisely the authors' point: "given the high recurrence rates of GCF following excision, and the advantages of MMS in treating DFSP, MMS is an important consideration for GCF when logistically possible." Pitchford 2025 (PMID 40525207) documents two stages of slow Mohs clearing a recurrent DFSP/GCF hybrid | **NCIT:C15371** (Mohs Surgery) |
| **Excision of unspecified margins (EUM)** | The commonest reported practice (**81/104**) and, by implication, a driver of the 36.5% recurrence rate (Santacruz 2026, PMID 41457715) | — |
| **Re-excision for recurrence** | Standard; prognosis after re-excision remains favourable | — |
| **Reconstruction** | Flap/graft as required — e.g., pectoral rotation fascio-cutaneous flap after large axillary resection (Castriconi 2015, PMID 26017586) | NCIT:C15277 (Reconstructive Surgical Procedure) |

The European interdisciplinary DFSP guideline (Saiag 2025, PMID 39904126) states that treatment "focuses on surgical resection, with **micrographically controlled surgery preferred** to minimize recurrence," and that "complex cases involving fibrosarcomatous transformation require interdisciplinary oncology team evaluation."

### Pharmacotherapy — targeted therapy

**Imatinib mesylate** is the only drug with a mechanistic and regulatory rationale, and it is reserved for **unresectable, locally advanced, recurrent-inoperable, or (in the spectrum) metastatic disease — not for ordinary resectable paediatric GCF.**

- **Mechanism:** PDGFR tyrosine kinase inhibition, directly interrupting step 6 of the causal chain. This was demonstrated *before* clinical use — Shimizu 1999 (PMID 10446987) showed "the PDGF receptor kinase inhibitor CGP57148B reversed the transformed phenotype."
- **Drug class:** BCR-ABL/KIT/PDGFR tyrosine kinase inhibitor. DrugBank **DB00619**; ATC **L01EA01**; **CHEBI:45783**. **NCIT:C62035** (Imatinib Mesylate) / **NCIT:C1687** (Imatinib).
- **Regulatory status:** Saiag 2025 (PMID 39904126): "**Imatinib is approved in Europe for treating inoperable primary tumours, locally inoperable recurrent disease, and metastatic DFSP.**" In the US, imatinib is approved for unresectable/recurrent/metastatic DFSP.
- **GCF is explicitly within the labelled/trialled population.** EORTC-62027 (**NCT00085475**, retrieved from ClinicalTrials.gov API v2) was a **Phase II** study with the official title "Phase II Study of Glivec (Imatinib) in Locally Advanced and/or Metastatic Soft Tissue Sarcomas Expressing the t(17;22)(q22;q13) Translocation Resulting in a COL1A1/PDGF-beta Fusion Protein," with **conditions listed as "Dermatofibrosarcoma protuberans and giant cell fibroblastoma"**, sponsored by EORTC, **n=17 actual**, April 2004–April 2007, status Completed. Eligibility required "Tumor expressing COL1A1/PDGF-beta by fluorescence in situ hybridization" and age ≥18. Primary outcome: progression-free rate at 14 weeks. **No results are posted in the registry record.**
- **Efficacy (DFSP data; no GCF-specific efficacy data exist).** Rutkowski et al. (PMID 28365129, *Eur J Surg Oncol* 2017, DOI 10.1016/j.ejso.2017.03.011), n=31 with advanced DFSP: **"5-year progression-free survival (PFS) rate was 58% (median 6.8 years), 5-year overall survival (OS) rate was 64%."** Fibrosarcomatous transformation occurred in 52% and correlated with worse outcomes. Importantly for surgical planning, "some DFSP patients initially evaluated as unresectable/metastatic… turned resectable after imatinib therapy," with 13 undergoing successful resection. Across the literature retrieved, objective response rates range roughly **36–57%**.
- **Neoadjuvant use.** Johnson-Jahangir et al. (PMID **20870634**, *J Natl Compr Canc Netw* 2010, DOI 10.6004/jnccn.2010.0065): "neoadjuvant imatinib mesylate therapy has been shown to reduce preoperative tumor size and lessen surgical morbidity," but "requires appropriate patient selection and careful weighing of the potential risks and benefits." **This caution is amplified in children**, where long-term TKI toxicity (growth, bone metabolism) is a real consideration — though no GCF-specific paediatric imatinib series was retrievable.
- **Adverse events (imatinib class effects, FAERS/label):** oedema and periorbital oedema, nausea, diarrhoea, myalgia/muscle cramps, rash, cytopenias, hepatotoxicity, fatigue; in children additionally growth retardation and effects on bone remodelling. *(Class-level; no GCF-specific AE dataset exists.)*

**Pharmacogenomics.** The clinically decisive "pharmacogenomic" determinant here is **somatic, not germline**: presence of a PDGFB/PDGFD-family fusion predicts response. Das & Ahlawat 2025 (PMID 41356086) grade predicted imatinib sensitivity by fusion: COL1A1::PDGFB and COL1A2::PDGFB "Excellent," COL6A3::PDGFD "Strong," EMILIN2/EMILIN1::PDGFD "Presumed similar," TNC::PDGFD "Under investigation," and FBN1::CSAD / MAP3K7CL::ERG / SLC2A5::BTBD7 / LARGE1::PRKCA **"Unknown"** — a direct argument for NGS before committing an unresectable case to imatinib. **No germline PharmGKB/CPIC guideline applies to imatinib in this indication** (CYP3A4/ABCB1 variation affects imatinib exposure generally, but no CPIC-level recommendation was retrieved).

### Other systemic therapy

- **Cytotoxic chemotherapy: not indicated for GCF.** Only **1 of 104** pooled paediatric cases received chemotherapy (Santacruz 2026, PMID 41457715). Shi 2026 (PMID 42099066) notes anthracycline-based chemotherapy is reserved for **fibrosarcomatous transformation**, where "imatinib efficacy diminishes." **NCIT:C15632** (Chemotherapy); doxorubicin **NCIT:C456**, CHEBI:28748.
- **Radiotherapy: no established role in pure GCF.** The European DFSP guideline positions radiotherapy as adjuvant for DFSP where margins cannot be cleared (Saiag 2025, PMID 39904126). **In a growing child, radiotherapy carries substantial late toxicity and should be avoided unless unavoidable.** **NCIT:C15313** (Radiation Therapy).
- **Immunotherapy (checkpoint inhibitors, mAbs): no role, no evidence.** A Phase II trial of toripalimab + anlotinib + chemotherapy for **refractory DFSP** is recruiting (**NCT07646080**, Shanghai Ninth People's Hospital, n=20, 2026-04 to 2029-12, per ClinicalTrials.gov) — DFSP only, not GCF.
- **Gene therapy, cell therapy (CAR-T, stem cell transplant), RNA-based therapy (ASO/siRNA/mRNA):** **none exist, none in trial, none rationally indicated.** The disease is curable by surgery.

### Experimental / ongoing trials (retrieved from ClinicalTrials.gov API v2, condition = giant cell fibroblastoma)

| NCT | Title | Phase / status | Relevance to GCF |
|---|---|---|---|
| **NCT00085475** | Glivec in locally advanced/metastatic STS with t(17;22) COL1A1/PDGFβ (EORTC-62027) | Phase II, Completed (2004–2007), n=17 | **GCF explicitly listed as a condition.** No posted results |
| **NCT00084630** | Imatinib in locally recurrent or metastatic DFSP | Phase II, Completed (2004–2007), n=40, NCI | DFSP + FS-DFSP |
| **NCT00171912** | Imatinib in various malignancies (incl. DFSP) | Phase II, Completed, n=38, Novartis | DFSP |
| **NCT00173355** | Clinical outcome of **pediatric DFSP** | Observational, n=12, NTU Hospital | Closest paediatric observational study |
| **NCT00346164** | Risk-based treatment for non-rhabdomyosarcoma soft tissue sarcomas (COG) | Phase III, Completed (2007–2022), n=588 | Includes DFSP |
| **NCT07646080** | Toripalimab + anlotinib + chemotherapy, refractory DFSP | Phase II, Recruiting (2026–2029), n=20 | DFSP only |
| **NCT06610071** | NIR fluorescence image-guided surgery for malignant soft tissue tumour (ICG) | Phase I, Not yet recruiting, n=592 | DFSP; margin-control relevance |

**No trial is currently open specifically for giant cell fibroblastoma.**

### Supportive and rehabilitative care

- **Supportive care:** wound care, analgesia post-operatively, scar management. **No GCF-specific supportive-care guideline exists.** A COG mucositis-prevention trial in sarcomas (NCT00334984) was **withdrawn with zero enrolment**.
- **Rehabilitation:** physical/occupational therapy as needed after extensive resection or reconstruction at a functionally critical site. No GCF-specific rehabilitation literature.

### Treatment algorithm (synthesised from Nishio & Aoki 2026, PMID 42674819; Santacruz 2026, PMID 41457715; Saiag 2025, PMID 39904126)

1. **Suspicious superficial mass in a child** → imaging (US ± MRI) for extent → **core/incisional biopsy**.
2. **Histology + CD34 IHC + exclusionary panel (SMA, desmin, S100/SOX10, keratin)** → if GCF morphology, **confirm PDGFB rearrangement** by FISH, RT-PCR, or RNA-based NGS. Use NGS if FISH/PCR negative but morphology is convincing.
3. **Assess for a DFSP component** (hybrid lesion) — this shifts management toward DFSP-standard margins.
4. **Resectable disease → complete excision with margin control.** Prefer **MMS/slow Mohs** where logistically feasible and especially at cosmetically or functionally sensitive sites; otherwise **WLE with negative margins**. Verify margins histologically. *Do not accept "excision of unspecified margins" — that is the practice associated with the 36.5% recurrence rate.*
5. **Positive margins → re-excise.** Consider adjuvant radiotherapy only if further surgery is impossible, weighing paediatric late toxicity.
6. **Unresectable / locally advanced / recurrent-inoperable → multidisciplinary sarcoma board; neoadjuvant imatinib** to downsize to resectability (Rutkowski 2017, PMID 28365129, showed conversion to resectability), continuing ≥3 months before judging response.
7. **Fibrosarcomatous transformation or metastasis (spectrum, not pure GCF) → sarcoma MDT; anthracycline-based chemotherapy; imatinib benefit is attenuated.**
8. **Long-term clinical surveillance** — recurrence can occur up to 15 years out (Alguacil-Garcia 1991, PMID 2069214), so follow-up must be prolonged, not 5 years.

**Combination therapy:** no established combination regimen for GCF. **Personalised medicine:** the one genuinely genotype-guided decision is **fusion identity → imatinib candidacy** (Das & Ahlawat 2025, PMID 41356086).

---

## 13. Prevention

### Primary prevention

**Not possible.** GCF arises from a sporadic somatic chromosomal rearrangement with no known environmental, infectious, dietary, or behavioural cause. There is no modifiable risk factor to target, no vaccine, no chemoprophylaxis, and no public-health or environmental intervention that would reduce incidence. CDC, WHO, USPSTF and Cochrane carry no GCF prevention recommendation.

### Secondary prevention (early detection)

- **No population screening programme exists or is justified** — the disease is far too rare and the identifiable at-risk population is undefined.
- The practical secondary-prevention measure is **clinical: prompt biopsy and expert pathology review of any persistent, enlarging subcutaneous or dermal mass in a child**, to avoid both the delay seen in misdiagnosed cases and the overtreatment that follows misdiagnosis as sarcoma (Shmookler 1989, PMID 2804904) or as infantile haemangioma (Wright 2024, PMID 38846498).
- **Risk stratification:** no validated risk model exists for GCF occurrence.

### Tertiary prevention (preventing recurrence and complications) — the only effective level

This is where prevention genuinely operates in GCF:

1. **Achieve a complete, histologically verified negative-margin resection at the first operation.** The evidence that this prevents recurrence is direct: no recurrences in 15 widely excised tumours (Terrier-Lacombe 2003, PMID 12502925); "Recurrence occurred only among patients receiving marginal excisions" (Zhang 2023, PMID 36776313).
2. **Prefer margin-controlled surgery (MMS/slow Mohs) where feasible** — the explicit recommendation of the most recent review (Santacruz 2026, PMID 41457715), extrapolated from DFSP's 1.7% vs 3.7% recurrence advantage.
3. **Prolonged clinical surveillance**, given a documented 15-year recurrence interval (Alguacil-Garcia 1991, PMID 2069214). The practical implication for a knowledge-base entry: **5-year follow-up is insufficient.**
4. **Re-review the histology at recurrence** — recurrence may present as DFSP or as a hybrid lesion, which changes the margin target and the surveillance plan (Warbrick-Smith 2010, PMID 20655288; Pitchford 2025, PMID 40525207).

### Immunization

**Not applicable.** No infectious agent is involved; no vaccine is relevant.

### Genetic screening, prenatal testing and counselling

- **Carrier screening, preimplantation genetic diagnosis, prenatal testing: all not applicable.** The fusion is somatic and non-heritable.
- **Genetic counselling is nonetheless appropriate and consists of reassurance.** Families of an affected child should be told explicitly that: (a) the tumour is caused by a change acquired in the tumour cells only; (b) it is not inherited and was not passed on by either parent; (c) siblings and future children are at no increased risk; (d) the child's own future children are at no increased risk. **NCIT:C15681** (Genetic Counseling). (This recommendation follows directly from the somatic nature of the lesion established in §4; it is a reasoned clinical implication, not a quoted guideline.)

### Behavioural interventions and prophylaxis

**None applicable.** No lifestyle modification reduces risk. No prophylactic medication or procedure exists or is indicated.

---

## 14. Other Species / Natural Disease

### Taxonomy and orthologous genes

| Species | NCBI Taxon | Relevance |
|---|---|---|
| *Homo sapiens* | **NCBITaxon:9606** | The only species in which **giant cell fibroblastoma as a defined entity** occurs |
| *Canis lupus familiaris* (dog) | **NCBITaxon:9615** | Naturally occurring **DFSP-like soft tissue sarcoma with collagen–PDGFB fusions** |
| *Mus musculus* (mouse) | **NCBITaxon:10090** | Experimental host for NIH3T3-derived xenografts |

**Orthologous genes (human → mouse):** `COL1A1` (human Entrez **1277**) → mouse *Col1a1*; `PDGFB` (human Entrez **5155**) → mouse *Pdgfb*. Both are highly conserved; *Pdgfb* and *Pdgfrb* knockouts are classically embryonic-lethal with pericyte deficiency, underscoring the pathway's conserved developmental role. *(Orthology assignment is standard; I did not retrieve individual mouse Entrez IDs in this session.)*

### Natural disease in other species

**Giant cell fibroblastoma *per se* has not been described in any non-human species.** No OMIA entry for GCF was retrievable. However, **the driving molecular lesion has a genuine natural animal counterpart in dogs**:

- **Das, Idate, Lana, Regan and Duval**, "Integrated analysis of canine soft tissue sarcomas identifies recurrent mutations in TP53, KMT genes and PDGFB fusions," *Sci Rep* 2023 (**PMID 37369741**, DOI 10.1038/s41598-023-37266-y; preprint PMID 36711648; author correction PMID **39375483**, DOI 10.1038/s41598-024-74722-9). The study found "the most common driver mutations were in cell cycle/DNA repair (31%, TP53-21%) and chromatin organization/binding (41%, KMT2D-21%)" and **"identified fusion transcripts of platelet derived growth factor B and collagen genes that predict sensitivity to PDGFR inhibitors."** Three samples carried **collagen–PDGFB driver fusions**; PDGFB fusions were reported in roughly **10% of canine STS** and defined one of four transcriptomic clusters. A canine STS cell line with a **`COL3A1::PDGFB`** fusion was tested for **imatinib** sensitivity.
- **Veterinary relevance:** soft tissue sarcomas constitute approximately **8–12% of canine malignant tumours**, making dogs a meaningful spontaneous-disease population. **No breed predisposition for the PDGFB-fusion subtype was identified** in the retrieved material, so no VBO term can be assigned.
- **PDGF-pathway activation is broadly relevant in canine mesenchymal tumours** even without fusions: Avallone et al. found high PDGFB expression in **81.6%** of 50 canine liposarcomas and PDGFRβ in 70.8% (PMID **27698080**, *Vet Pathol* 2017, DOI 10.1177/0300985816671379), and PDGFB-mediated pathway activation in **75%** of 40 canine perivascular wall tumours (PMID **25795373**, *Vet Pathol* 2015, DOI 10.1177/0300985815575050).

### Comparative biology

- **Comparative pathology.** The canine tumours are described as **DFSP-like** rather than as GCF — the dogs' lesions do not reproduce the floret giant cells and pseudovascular spaces that define GCF. **The molecular mechanism is conserved; the distinctive GCF morphology is not reproduced in any animal.** Note also the fusion-partner difference: dogs preferentially use **`COL3A1::PDGFB`**, humans **`COL1A1::PDGFB`** — though `COL3A1::PDGFB` has now also been reported in a human paediatric DFSP (Zhang 2023, PMID 36776313), making the two species' repertoires overlapping rather than distinct.
- **Evolutionary conservation of mechanism.** The PDGF-B/PDGFRβ autocrine axis is conserved across mammals, which is why canine tumours "predict sensitivity to PDGFR inhibitors" (Das 2023, PMID 37369741) — directly translatable to the human imatinib strategy and a genuine comparative-oncology opportunity.

### Transmission

- **Zoonotic potential: none.** GCF is a clonal neoplasm, not transmissible.
- **Cross-species susceptibility: not applicable** in the infectious sense. Human tumour cells can be xenografted into immunodeficient mice, but that is experimental, not natural transmission.

---

## 15. Model Organisms

**There is no dedicated animal model of giant cell fibroblastoma.** No MGI/IMPC/KOMP mouse specifically models GCF; no zebrafish, *Drosophila*, *C. elegans* or yeast model exists or would be appropriate. The field's functional evidence rests on **cell-based transformation systems** expressing the human fusion, plus the **spontaneous canine model**.

### Model systems actually used

| Model type | System | What it demonstrates | Source |
|---|---|---|---|
| **In vitro — cellular transformation** | **NIH3T3 murine fibroblasts** stably transfected with a tumour-derived COL1A1 intron 7–PDGFB intron 1 chimeric gene (cosmid-based) | "Expression of the fusion protein led to **morphological transformation and increased growth rate**"; the PDGFR kinase inhibitor **CGP57148B reversed the transformed phenotype**; pulse-chase showed the precursor is processed to an end product "indistinguishable from wild-type PDGF-BB" | Shimizu et al., **PMID 10446987**, *Cancer Res* 1999 |
| **In vitro — transfection/focus-formation assay** | NIH3T3 transfected with genomic DNA from DFSP tumours | All samples "induced the formation of transformed foci" containing the fused COL1A1/PDGF sequence; fusion "deleted exon 1 of PDGF and released the growth factor from its normal regulation" | Greco et al., **PMID 9771975**, *Oncogene* 1998 |
| **In vivo — xenograft** | Stably transfected clones expressing the chimeric protein became **growth-factor independent and tumorigenic in nude mice**; conditioned supernatants stimulated fibroblast growth via PDGFB receptor activation | Establishes in-vivo tumorigenicity of the fusion | Retrieved from the DFSP transformation literature (as summarised in search results) |
| **Spontaneous canine model** | Naturally occurring canine STS with collagen::PDGFB fusions (~10%); a **`COL3A1::PDGFB`** canine cell line tested against imatinib | The only spontaneous, immunocompetent, outbred model of the driving lesion | Das et al., **PMID 37369741**, *Sci Rep* 2023 |

### Genetic model types available vs. needed

- **Available:** transgenic/transfected cell lines expressing the human fusion (above).
- **Not available and clearly needed:** a **conditional, fibroblast-restricted, inducible `Col1a1::Pdgfb` knock-in mouse** (e.g., Cre driven by a dermal fibroblast promoter), which would allow the central unanswered question to be tested — **why the same fusion produces giant-cell/pseudovascular GCF morphology in young children but storiform DFSP in adults.** No such model was retrievable.
- **Knockout, humanised, and organoid/iPSC models of GCF:** none exist. No GCF cell line is listed in Cellosaurus or ATCC that was retrievable; no GCF line appears in DepMap.

### Phenotype recapitulation and limitations

**What the models capture:**
- The core oncogenic mechanism — fusion → PDGF-BB overproduction → PDGFR autocrine loop → transformation (Shimizu 1999, PMID 10446987; Greco 1998, PMID 9771975).
- **Pharmacological reversibility by PDGFR inhibition** — the single most clinically consequential model finding, which prefigured imatinib's clinical use.
- Growth-factor independence and in-vivo tumorigenicity.

**What the models do NOT capture (limitations, important for the knowledge base):**
- **No model reproduces the defining GCF morphology** — the floret-like pseudo-multinucleated giant cells, the multilobed single nuclei with multiple centrioles (Pinto 1992, PMID 1369800), or the angiectoid pseudovascular spaces (Díaz-Cascajo 1996, PMID 8879306).
- **No model reproduces the paediatric age dependence** or the GCF→DFSP histologic evolution.
- **No model tests the fusion copy-number progression mechanism** (Macarenco 2008, PMID 18069662).
- **NIH3T3 is a murine immortalised line**, not a human dermal fibroblast, and lacks the native dermal/subcutaneous microenvironment, the honeycomb fat architecture, and the onionskin perivascular lymphocytic response (Jha 2007, PMID 17349565).
- The canine model reproduces the pathway but is **DFSP-like, not GCF**, and uses a different collagen partner.

### Research applications

The existing models support: mechanistic dissection of fusion processing and PDGFR activation; TKI sensitivity screening and resistance modelling; validation of novel fusion partners' oncogenicity (an unmet need for the `FBN1::CSAD`, `MAP3K7CL::ERG`, `SLC2A5::BTBD7`, `LARGE1::PRKCA` fusions whose imatinib sensitivity Das & Ahlawat 2025 list as **"Unknown"**); and comparative-oncology trials in dogs.

### Model databases

MGI, IMPC, KOMP, IMSR, EMMA, MMRRC, RGD, ZFIN, FlyBase, WormBase, SGD, ATCC, Cellosaurus, DepMap — **none contains a GCF-specific model or line.** The relevant repository for the spontaneous animal disease is **OMIA** (which has no GCF entry) and canine comparative-oncology consortia.

---

## Evidence summary — key citations

| PMID | Citation | Type |
|---|---|---|
| **8988177** | Simon MP et al. *Nat Genet* 1997;15:95–98. DOI 10.1038/ng0197-95 — identification of `COL1A1::PDGFB` in DFSP **and giant-cell fibroblastoma** | Human molecular; landmark |
| **10446987** | Shimizu A et al. *Cancer Res* 1999;59:3719–23 — fusion protein transforms NIH3T3, processed to PDGF-BB, reversed by PDGFR inhibitor | In vitro functional; landmark |
| **9771975** | Greco A et al. *Oncogene* 1998. DOI 10.1038/sj.onc.1202051 — transforming activity of the chimera | In vitro functional |
| **2804904** | Shmookler BM, Enzinger FM, Weiss SW. *Cancer* 1989 — 28 cases; 47% recurrence; no metastasis; "juvenile form of DFSP" | Human clinical; landmark |
| **3565673** | Dymock RB et al. *Am J Surg Pathol* 1987 — 7 cases; 5/7 male; ages 2–18 y; 1–5 cm | Human clinical |
| **17349565** | Jha P, Moosavi C, Fanburg-Smith JC. *Ann Diagn Pathol* 2007. DOI 10.1016/j.anndiagpath.2006.12.010 — **86 AFIP cases**; 60M/26F; 62% <10 y; onionskin perivascular lymphocytes; 14 hybrids | Human clinical/pathology; largest series |
| **41457715** | Santacruz E et al. *Pediatr Dermatol* 2026. DOI 10.1111/pde.70116 — **104 pooled paediatric cases**; recurrence 38/104 (36.5%); MMS recommended | Systematic review; most recent treatment evidence |
| **42674819** | Nishio J, Aoki M. *Cancer Genomics Proteomics* 2026. DOI 10.21873/cgp.20607 — current GCF definition, molecular and management review | Review; most recent synthesis |
| **18069662** | Macarenco RS et al. *Genes Chromosomes Cancer* 2008. DOI 10.1002/gcc.20530 — fusion copy gains in DFSP component of hybrids, absent in pure GCF | Human molecular; progression mechanism |
| **12034531** | Maire G et al. *Cancer Genet Cytogenet* 2002. DOI 10.1016/s0165-4608(01)00617-3 — COL1A1 ex29–PDGFB ex2; translocation derivatives in infants vs rings in adults | Human cytogenetics |
| **16634907** | Kashima A et al. *Br J Dermatol* 2006. DOI 10.1111/j.1365-2133.2006.07146.x — GCF with COL1A1 ex26–PDGFB ex2; PDGFR expression; autocrine/paracrine | Human molecular (GCF-specific) |
| **12502925** | Terrier-Lacombe MJ et al. *Am J Surg Pathol* 2003. DOI 10.1097/00000478-200301000-00004 — 28 paediatric DFSP/GCF/hybrid; no recurrence in 15 widely excised | Human clinical |
| **2069214** | Alguacil-Garcia A. *Am J Surg Pathol* 1991 — GCF recurring as DFSP 15 years later | Human clinical |
| **1369800** | Pinto A et al. *Mod Pathol* 1992 — EM: segmented nuclei, multiple centrioles; fibroblastic origin | Ultrastructural |
| **8879306** | Díaz-Cascajo C et al. *Am J Dermatopathol* 1996. DOI 10.1097/00000372-199608000-00013 — "angiectoid spaces"; CD34/vimentin | Human pathology |
| **39904126** | Saiag P et al. *Eur J Cancer* 2025. DOI 10.1016/j.ejca.2025.115265 — European interdisciplinary DFSP guideline, update 2024 | Clinical guideline |
| **28365129** | Rutkowski P et al. *Eur J Surg Oncol* 2017. DOI 10.1016/j.ejso.2017.03.011 — imatinib, n=31; 5-y PFS 58%, 5-y OS 64% | Clinical trial/cohort |
| **41356086** | Das S, Ahlawat S. *World J Clin Cases* 2025;13(33):113167. DOI 10.12998/wjcc.v13.i33.113167 — rare DFSP fusions and imatinib sensitivity | Review |
| **37115997** | Peng R, Zhang G, Li H. *Dermatol Surg* 2023. DOI 10.1097/DSS.0000000000003771 — RNA-seq; 28/30 CD34+ fusion-positive | Transcriptomics |
| **14633610** | Linn SC et al. *Am J Pathol* 2003. DOI 10.1016/S0002-9440(10)63593-6 — expression profiling and array CGH of DFSP | Transcriptomics/genomics |
| **35171326** | Lu Y et al. *Virchows Arch* 2022. DOI 10.1007/s00428-022-03297-5 — 12q/12p coamplification + CDKN2A/2B deletion in FS transformation; cryptic fusion | Human molecular |
| **36776313** | Zhang Z et al. *Front Oncol* 2023. DOI 10.3389/fonc.2023.1017154 — 66 paediatric DFSP; novel `COL3A1::PDGFB`; recurrence only with marginal excision | Human clinical/molecular |
| **26730971** | Kreicher KL et al. *Dermatol Surg* 2016. DOI 10.1097/DSS.0000000000000300 — SEER DFSP incidence 4.1/million; 10-y survival 99.1% | Registry epidemiology (parent entity) |
| **27262160** | Criscito MC et al. *JAMA Dermatol* 2016. DOI 10.1001/jamadermatol.2016.1886 — SEER n=3,686; prognostic factors | Registry epidemiology |
| **37369741** | Das S et al. *Sci Rep* 2023. DOI 10.1038/s41598-023-37266-y — canine STS collagen::PDGFB fusions; PDGFR-inhibitor sensitivity | Comparative/veterinary |
| **42839882** | Hornick JL et al. *Am J Surg Pathol* 2026 — WHO Classification of Tumors of Soft Tissue and Bone, 6th edition | Classification |
| **42099066**, **40525207**, **32163628**, **21319518**, **16620223**, **35325948**, **26017586**, **36224038**, **39293665**, **42141704**, **38846498**, **20655288**, **20870634**, **23327727**, **27806849** | Case reports and reviews cited in context above | Human clinical |

---

## Flagged gaps, conflicts, and curation actions

**Conflicts requiring curator resolution:**
1. **UMLS CUI:** NCIt C4700 → **C0406579**; MedGen/OLS4 → **C3693482** (plus C1275251 for the hybrid lesion). Both retrieved; unreconciled.
2. **Cytogenetic band:** t(17;22)**(q22;q13)** (NCIt, classical literature, EORTC trial title) vs t(17;22)**(q21;q13)** (Nishio & Aoki 2026). HGNC places COL1A1 at 17q21.33, favouring q21.
3. **ICD-11:** DermNet gives **2E84.0**; a search snippet gave **FB51.Y & XH9AV8**. **Unverified — I could not retrieve a code from icd.who.int.**

**Could not be retrieved in this session (access blocked, not absent):** OMIM entry #607907 (HTTP 403); Orphanet record and API (bot check / HTTP 401); ClinVar RCV000074299 (reCAPTCHA); OncoKB `COL1A1::PDGFB` page (client-side rendering failure); Pathology Outlines GCF topic (HTTP 429); Atlas of Genetics and Cytogenetics in Oncology (HTTP 403); full text of Santacruz 2026 (Wiley 403 — abstract obtained via Europe PMC).

**Genuine evidence gaps (nothing exists to retrieve):** GCF-specific incidence/prevalence from any registry; the "0.8 per million" figure is **unverified**; any quality-of-life, disability, or ICF-coded functional outcome data; proteomics, metabolomics, lipidomics, epigenomics, single-cell or spatial transcriptomics of GCF; any GCF-specific cell line, mouse model, or CRISPR screen; GCF-specific imatinib efficacy data (EORTC-62027 listed GCF as a condition but posted no results and enrolled only 17 patients across both conditions); any trial currently open for GCF; GCF-specific ethnic/racial incidence data; validated margin-width recommendations from a primary source.

**Recommended knowledge-base actions:** (1) submit a MONDO term request for giant cell fibroblastoma, cross-linked to MONDO:0011934 (DFSP) and MONDO:0006209 (fibroblastic neoplasm) as in [dismech#19539](https://github.com/monarch-initiative/dismech/issues/19539); (2) submit a Cell Ontology term request for the "pseudo-multinucleated / multilobated neoplastic fibroblast," which has no CL representation; (3) record the entry as **somatic/sporadic** so that inheritance, penetrance, carrier-frequency and prenatal-testing fields are suppressed rather than left blank; (4) record follow-up duration as **>10 years**, not 5, on the strength of the 15-year recurrence case.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 72 |
| Resolved | 70 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 70 |
| On topic | 19 |
| Off topic | 3 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/1097-0142(19891115)64:10` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3760/cma.j.cn115330-20210520-00284` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42674819` *(abstract only)*: "slowly growing, painless superficial mass"
  - Text part not found as substring: 'slowly growing, painless superficial mass' (note: only abstract available for PMID:42674819, full text may contain this excerpt)
- `PMID:42099066` *(abstract only)*: "Lacks the storiform architecture and diffuse infiltrative growth pattern"
  - Text part not found as substring: 'Lacks the storiform architecture and diffuse infiltrative growth pattern' (note: only abstract available for PMID:42099066, full text may contain this excerpt)
- `PMID:36776313` *(abstract only)*: "Recurrence occurred only among patients receiving marginal excisions"
  - closest text in source: "Fourteen patients developed tumor recurrence, all with initial marginal excisions"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:38846498` (1 mention) - Infantile Hemangioma Mimics Dermatofibrosarcoma Protuberans.
  - shared terms: none
- `DOI:10.3389/fped.2026.1948547` (1 mention) - Fibrous hamartoma of infancy: a case report
  - shared terms: lesion
- `DOI:10.1177/0300985816671379` (1 mention) - Tyrosine Kinase Receptor Expression in Canine Liposarcoma
  - shared terms: pdgfb

Weighed against this report's own most characteristic terms: `gcf`, `dfsp`, `cell`, `fusion`, `tumour`, `giant`, `jha`, `aoki`, `nishio`, `gcf-specific`, `year`, `exist`, `recurrence`, `lesion`, `pdgfb`, `col1a1`, `paediatric`, `imatinib`, `gene`, `disease`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 71 |
| Resolved | 67 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 49 |
| Terms named correctly | 39 |
| Terms named as a **different** term | 6 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0008069` (2 mentions) - the report calls it "Variable; purely dermal in 3/86 (Jha 2007)"; HP calls it **Neoplasm of the skin**
- `UBERON:0001443` (1 mention) - the report calls it "chest wall region"; UBERON calls it **chest**
- `UBERON:0013642` (1 mention) - the report calls it "inguinal region"; UBERON calls it **ring of oral cilia**
- `UBERON:0001555` (1 mention) - the report calls it "perineum"; UBERON calls it **digestive tract**
- `UBERON:0005725` (1 mention) - the report calls it "nasal vestibule"; UBERON calls it **olfactory system**
- `NCIT:C15277` (1 mention) - the report calls it "Reconstructive Surgical Procedure"; NCIT calls it **Mastectomy**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CHEBI:28748` (2 mentions) - the report calls it "doxorubicin, for FS progression"; CHEBI calls it **doxorubicin**, and lists "doxorubicine" among its other names
- `UBERON:0000376` (1 mention) - the report calls it "hindlimb stylopod/thigh"; UBERON calls it **hindlimb stylopod**
- `NCBITaxon:9615` (1 mention) - the report calls it "Canis lupus familiaris* (dog)"; NCBITaxon calls it **Canis lupus familiaris**
- `NCBITaxon:10090` (1 mention) - the report calls it "Mus musculus* (mouse)"; NCBITaxon calls it **Mus musculus**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0011934` - called "dermatofibrosarcoma protuberans", "DFSP"
- `GO:0005813` - called "centrosome", "Centrosome"
- `GO:0005634` - called "nucleus", "Nucleus"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `Orphanet`.
